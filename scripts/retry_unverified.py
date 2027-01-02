#!/usr/bin/env python3
"""Run a paced deep retry for the unverified links in one scrape report.

The retry reads only the report, the active quarantine list and the published
playlist.  It deep-probes each selected URL with ``link_check.verify_link`` and
writes an evidence JSON (plus a short Markdown report).  It never edits a
playlist: a working result is recorded, an unverified result stays unverified,
and nothing is published from this pass.

Priority hosts (default: ``jmp2.uk``, then ``epg.provider.plex.tv``) get their
own paced lanes.  ``jmp2.uk`` is paced to its measured five requests per ten
seconds with a 10.6-second window (2.12 seconds per slot) and starts with its
``plu-`` and ``rok-`` links before ``stvp-``.  ``epg.provider.plex.tv`` gets
one request every 1.6 seconds.  Other hosts use the normal per-host limiter.

The default cap is 1,200 new ``jmp2.uk`` probes (about 50 minutes with
deep-fetch latency).  The rest of the ``jmp2.uk`` links are recorded as
unprobed and stay unverified.  Rerun with ``--resume`` to continue from the
evidence file (or its ``.partial.json`` checkpoint).

    python3 scripts/retry_unverified.py
    python3 scripts/retry_unverified.py --resume
    python3 scripts/retry_unverified.py --report playlists/report.json --run-id 20270101T163655Z-3101
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import contextlib
import datetime as dt
import json
import os
import re
import sys
import threading
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import link_check  # noqa: E402
import scraper  # noqa: E402

DEFAULT_REPORT = "playlists/report.json"
DEFAULT_PLAYLIST = "playlists/PremiumTV.m3u"
DEFAULT_PRIORITY_HOSTS = ("jmp2.uk", "epg.provider.plex.tv")
DEFAULT_PREFIX_ORDER = ("plu", "rok", "stvp")
DEFAULT_PREFIX_HOST = "jmp2.uk"
# Measured pacing: jmp2.uk answers HTTP 429 after about five requests per ten
# seconds, so leave a small margin; epg.provider.plex.tv handled 12 spaced
# requests at 1.6s without a 429, while a burst got 429 for every row.
DEFAULT_RATE_LIMITS = {
    "jmp2.uk": (5, 10.6),
    "epg.provider.plex.tv": (1, 1.6),
}
DEFAULT_MAX_PROBES = {"jmp2.uk": 1200}
DEFAULT_PRIORITY_WORKERS = 12
DEFAULT_WORKERS = 16
DEFAULT_PER_HOST_WORKERS = 4
DEFAULT_TIMEOUT = 8.0
DEFAULT_RETRIES = 1
STATUS_FIELDS = ("working", "offline", "blocked", "unreachable", "unsupported", "invalid")
CHECKPOINT_EVERY = 200


def log(message: str) -> None:
    print(message, flush=True)


def _now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except (OSError, ValueError):
        return str(path)


def _resolve_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def _hostname(url: str) -> str:
    try:
        return (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def _url_prefix(url: str) -> str:
    try:
        path = urllib.parse.urlsplit(url).path.lstrip("/")
    except ValueError:
        return ""
    return path.split("-", 1)[0].lower() if "-" in path else ""


def parse_csv(value: str) -> tuple[str, ...]:
    return tuple(part.strip() for part in str(value or "").split(",") if part.strip())


def parse_caps(values: list[str] | None) -> dict[str, int]:
    caps = dict(DEFAULT_MAX_PROBES)
    for value in values or []:
        host, sep, raw = str(value).partition("=")
        if not sep or not host.strip():
            raise ValueError(f"invalid --max-probes value: {value!r} (use host=count)")
        try:
            count = int(raw)
        except ValueError as exc:
            raise ValueError(f"invalid --max-probes count: {value!r}") from exc
        if count < 0:
            raise ValueError(f"--max-probes count must be >= 0: {value!r}")
        if count == 0:
            caps.pop(host.strip().lower(), None)
        else:
            caps[host.strip().lower()] = count
    return caps


def parse_rates(values: list[str] | None) -> dict[str, tuple[int, float]]:
    rates = dict(DEFAULT_RATE_LIMITS)
    for value in values or []:
        host, sep, raw = str(value).partition("=")
        req, slash, window = raw.partition("/")
        if not sep or not host.strip() or not slash:
            raise ValueError(f"invalid --host-rate value: {value!r} (use host=requests/window)")
        try:
            requests = int(req)
            seconds = float(window)
        except ValueError as exc:
            raise ValueError(f"invalid --host-rate value: {value!r}") from exc
        if requests <= 0 or seconds <= 0:
            raise ValueError(f"--host-rate requests and window must be positive: {value!r}")
        rates[host.strip().lower()] = (requests, seconds)
    return rates


def load_quarantine(path: Path) -> dict:
    if not path.is_file():
        return {}
    return scraper.load_quarantine(path, 7.0)


def load_published_urls(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    channels, _ = scraper.parse_m3u(
        path.read_text(encoding="utf-8", errors="replace"), path.name)
    return {channel.url.strip() for channel in channels if channel.url}


def load_scope(report: dict, quarantine: dict) -> tuple[list[tuple[str, dict]], int]:
    """Return (unique rows, total row count) after active quarantine evidence."""
    seen: set[str] = set()
    rows: list[tuple[str, dict]] = []
    total_rows = 0
    for entry in report.get("unverified") or []:
        if not isinstance(entry, dict):
            continue
        url = str(entry.get("url") or "").strip()
        if not url or url in quarantine:
            continue
        total_rows += 1
        if url in seen:
            continue
        seen.add(url)
        rows.append((url, entry))
    return rows, total_rows


def sort_host_rows(host: str, rows: list[tuple[str, dict]],
                   prefix_order: tuple[str, ...],
                   prefix_host: str = DEFAULT_PREFIX_HOST) -> list[tuple[str, dict]]:
    rank = {prefix.lower(): index for index, prefix in enumerate(prefix_order)}

    def key(item: tuple[str, dict]):
        url = item[0]
        if host == prefix_host:
            return (rank.get(_url_prefix(url), len(rank)), url)
        return (0, url)

    return sorted(rows, key=key)


def group_rows(rows: list[tuple[str, dict]], priority_hosts: tuple[str, ...],
               prefix_order: tuple[str, ...] = DEFAULT_PREFIX_ORDER,
               prefix_host: str = DEFAULT_PREFIX_HOST) -> list[tuple[str, list[tuple[str, dict]]]]:
    grouped: dict[str, list[tuple[str, dict]]] = collections.defaultdict(list)
    for url, entry in rows:
        grouped[_hostname(url)].append((url, entry))
    ordered_hosts = [host.lower() for host in priority_hosts if host.lower() in grouped]
    for host in sorted(grouped, key=lambda name: (-len(grouped[name]), name)):
        if host not in ordered_hosts:
            ordered_hosts.append(host)
    return [(host, sort_host_rows(host, grouped[host], prefix_order, prefix_host))
            for host in ordered_hosts]


def plan_probes(groups: list[tuple[str, list[tuple[str, dict]]]],
                caps: dict[str, int], already: set[str] | None = None
                ) -> tuple[list[tuple[str, list[tuple[str, dict]]]], dict[str, int]]:
    """Apply per-host caps to URLs not already probed; return (planned, unprobed)."""
    already = already or set()
    planned: list[tuple[str, list[tuple[str, dict]]]] = []
    unprobed: dict[str, int] = {}
    for host, rows in groups:
        remaining = [(url, entry) for url, entry in rows if url not in already]
        cap = caps.get(host)
        if cap is not None and len(remaining) > cap:
            unprobed[host] = len(remaining) - cap
            remaining = remaining[:cap]
        if remaining:
            planned.append((host, remaining))
    return planned, unprobed


class PacedHostLimiter(scraper.HostLimiter):
    """Host limiter with the retry pass's own measured host rates."""

    def __init__(self, per_host_workers: int, *,
                 rate_limits: dict[str, tuple[int, float]] | None = None,
                 clock=None, sleeper=None):
        super().__init__(per_host_workers, clock=clock, sleeper=sleeper, run_budgets={})
        self._retry_rate_limits = dict(
            DEFAULT_RATE_LIMITS if rate_limits is None else rate_limits)

    def _rate_limit_for_key(self, key: str):
        host = self._host_from_key(key)
        for suffix, limit in self._retry_rate_limits.items():
            if host == suffix or host.endswith("." + suffix):
                return limit
        return None


def default_probe(channel: scraper.Channel, timeout: float, retries: int,
                  limiter: scraper.HostLimiter) -> dict:
    return link_check.verify_link(channel, timeout, retries, deep=True,
                                  host_limiter=limiter)


def _probe_one(url: str, entry: dict, probe_fn, timeout: float, retries: int,
               limiter: scraper.HostLimiter) -> dict:
    channel = scraper.Channel(
        name=str(entry.get("name") or ""),
        url=url,
        source=str(entry.get("source") or "triage"),
        attrs={},
    )
    try:
        result = probe_fn(channel, timeout, retries, limiter)
    except Exception as exc:  # noqa: BLE001 - one bad probe must not stop the pass
        result = {"status": "unreachable", "reason": f"checker error: {type(exc).__name__}"}
    return result if isinstance(result, dict) else {"status": str(result), "reason": ""}


def compact_result(url: str, entry: dict, raw: dict) -> dict:
    return {
        "name": str(raw.get("name") or entry.get("name") or ""),
        "status": str(raw.get("status") or "unreachable"),
        "reason": str(raw.get("reason") or ""),
        "http_status": int(raw.get("http_status") or 0),
        "kind": str(raw.get("kind") or ""),
        "segment_ok": raw.get("segment_ok"),
        "elapsed": float(raw.get("elapsed") or 0.0),
        "source": str(entry.get("source") or ""),
        "country": str(entry.get("country") or ""),
    }


def run_probes(planned: list[tuple[str, list[tuple[str, dict]]]],
               *, probe_fn=None, priority_hosts: tuple[str, ...] = DEFAULT_PRIORITY_HOSTS,
               workers: int = DEFAULT_WORKERS,
               priority_workers: int = DEFAULT_PRIORITY_WORKERS,
               per_host_workers: int = DEFAULT_PER_HOST_WORKERS,
               timeout: float = DEFAULT_TIMEOUT, retries: int = DEFAULT_RETRIES,
               rate_limits: dict[str, tuple[int, float]] | None = None,
               results: dict[str, dict] | None = None,
               on_result=None, logger=log) -> dict[str, dict]:
    """Deep-probe every planned URL into ``results``; return that mapping."""
    probe_fn = probe_fn or default_probe
    limiter = PacedHostLimiter(per_host_workers, rate_limits=rate_limits)
    priority = {host.lower() for host in priority_hosts}
    priority_planned = [(host, rows) for host, rows in planned if host in priority]
    other_planned = [(host, rows) for host, rows in planned if host not in priority]
    entries = {url: entry for _host, rows in planned for url, entry in rows}
    total = len(entries)
    if results is None:
        results = {}
    lock = threading.Lock()
    done = 0
    started = time.time()

    def submit(executor, url):
        entry = entries[url]
        return executor.submit(_probe_one, url, entry, probe_fn, timeout, retries, limiter)

    futures = {}
    with contextlib.ExitStack() as stack:
        priority_pools = {}
        for host, _rows in priority_planned:
            priority_pools[host] = stack.enter_context(
                cf.ThreadPoolExecutor(max_workers=max(1, priority_workers),
                                      thread_name_prefix=f"retry-{host}"))
        other_pool = None
        if other_planned:
            other_pool = stack.enter_context(
                cf.ThreadPoolExecutor(max_workers=max(1, workers),
                                      thread_name_prefix="retry-other"))
        # Priority lanes start first; each host gets its own worker pool so a
        # paced host cannot starve the other hosts in the shared queue.
        for host, rows in priority_planned:
            for url, _entry in rows:
                futures[submit(priority_pools[host], url)] = url
        if other_pool is not None:
            for _host, rows in other_planned:
                for url, _entry in rows:
                    futures[submit(other_pool, url)] = url

        for future in cf.as_completed(futures):
            url = futures[future]
            try:
                raw = future.result()
            except Exception as exc:  # noqa: BLE001 - never lose the whole pass
                raw = {"status": "unreachable",
                       "reason": f"checker error: {type(exc).__name__}"}
            row = compact_result(url, entries[url], raw)
            with lock:
                results[url] = row
                done += 1
                current_done = done
            if current_done % 100 == 0 or current_done == total:
                elapsed = time.time() - started
                logger(f"[retry] {current_done}/{total} probed ({elapsed:.0f}s) "
                       f"last={_hostname(url) or 'unknown'} {row['status']}")
            if on_result:
                on_result(url, row, current_done, total)
    return results


def _status_of(row) -> str:
    if isinstance(row, dict):
        return str(row.get("status") or "unreachable")
    return str(row or "unreachable")


def build_summary(*, report: dict, scope_rows: list[tuple[str, dict]],
                  total_rows: int, results: dict[str, dict],
                  published_urls: set[str], caps: dict[str, int],
                  rate_limits: dict[str, tuple[int, float]],
                  priority_hosts: tuple[str, ...], prefix_order: tuple[str, ...],
                  prefix_host: str, workers: int, priority_workers: int,
                  per_host_workers: int, timeout: float, retries: int,
                  started_utc: str, finished_utc: str, duration_seconds: float,
                  complete: bool = True, slice_started_utc: str = "",
                  slice_finished_utc: str = "", slice_duration_seconds: float = 0.0,
                  slice_probed: int | None = None) -> dict:
    scope_urls = [url for url, _entry in scope_rows]
    entry_by_url = dict(scope_rows)
    statuses = collections.Counter()
    host_statuses: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    published_statuses = collections.Counter()
    published_offline = []
    working_not_published = 0
    for url, row in results.items():
        status = _status_of(row)
        statuses[status] += 1
        host = _hostname(url)
        host_statuses[host][status] += 1
        is_published = url in published_urls
        published_statuses[f"{status}|{'published' if is_published else 'not_published'}"] += 1
        if status == "offline" and is_published:
            entry = entry_by_url.get(url) or {}
            published_offline.append({
                "name": (row.get("name") if isinstance(row, dict) else "") or entry.get("name") or "",
                "url": url,
                "reason": (row.get("reason") if isinstance(row, dict) else "") or "",
                "source": (row.get("source") if isinstance(row, dict) else "") or entry.get("source") or "",
            })
        if status == "working" and not is_published:
            working_not_published += 1

    def ordered_status_counts(counter: collections.Counter) -> dict[str, int]:
        keys = list(STATUS_FIELDS) + sorted(key for key in counter if key not in STATUS_FIELDS)
        return {key: int(counter.get(key, 0)) for key in keys}

    top_hosts = {}
    for host, counter in sorted(host_statuses.items(),
                                key=lambda item: (-sum(item[1].values()), item[0]))[:25]:
        top_hosts[host] = {
            "probed": sum(counter.values()),
            "statuses": ordered_status_counts(counter),
        }
    unprobed_hosts = collections.Counter(
        _hostname(url) for url in scope_urls if url not in results)
    remaining_statuses = sum(statuses.get(key, 0)
                             for key in ("blocked", "unreachable", "unsupported"))
    unprobed_count = len(scope_urls) - len(results)
    status_fields = ordered_status_counts(statuses)
    pacing = {}
    for host, (requests, window) in sorted(rate_limits.items()):
        pacing[host] = {
            "requests": requests,
            "window_seconds": window,
            "slot_seconds": round(window / requests, 3),
        }
    unprobed_jmp2 = int(unprobed_hosts.get("jmp2.uk", 0))
    jmp2_cap = int(caps.get("jmp2.uk") or 0)
    jmp2_slot = (rate_limits.get("jmp2.uk", (0, 0.0))[1]
                 / rate_limits.get("jmp2.uk", (1, 0.0))[0])
    jmp2_slices = ((unprobed_jmp2 + jmp2_cap - 1) // jmp2_cap
                   if unprobed_jmp2 and jmp2_cap else 0)
    jmp2_estimate = unprobed_jmp2 * jmp2_slot if unprobed_jmp2 and jmp2_slot else 0.0
    remaining_plan = {
        "unprobed_jmp2": unprobed_jmp2,
        "jmp2_slice_cap": jmp2_cap,
        "jmp2_slices_remaining": jmp2_slices,
        "jmp2_slot_seconds": round(jmp2_slot, 3),
        "estimated_jmp2_seconds_at_slot": round(jmp2_estimate, 1),
        "estimated_jmp2_hours_at_slot": round(jmp2_estimate / 3600.0, 2),
    }
    jmp2_scope = [url for url in scope_urls if _hostname(url) == "jmp2.uk"]
    jmp2_counter = host_statuses.get("jmp2.uk", collections.Counter())
    jmp2_probed = sum(jmp2_counter.values())
    jmp2_prefixes: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for url, row in results.items():
        if _hostname(url) == "jmp2.uk":
            jmp2_prefixes[_url_prefix(url) or "other"][_status_of(row)] += 1
    prefix_index = {prefix.lower(): index for index, prefix in enumerate(prefix_order)}
    by_prefix = {
        prefix: ordered_status_counts(counter)
        for prefix, counter in sorted(
            jmp2_prefixes.items(),
            key=lambda item: (prefix_index.get(item[0].lower(), len(prefix_index)), item[0]))
    }
    jmp2_rate = rate_limits.get("jmp2.uk")
    jmp2_paced = {}
    if jmp2_scope:
        jmp2_paced = {
            "updated_utc": finished_utc,
            "target_urls": len(jmp2_scope),
            "probed": jmp2_probed,
            "working": int(jmp2_counter.get("working", 0)),
            "offline": int(jmp2_counter.get("offline", 0)),
            "blocked": int(jmp2_counter.get("blocked", 0)),
            "unreachable": int(jmp2_counter.get("unreachable", 0)),
            "unsupported": int(jmp2_counter.get("unsupported", 0)),
            "unprobed_remaining": unprobed_jmp2,
            "by_prefix": by_prefix,
            "pace": ({"requests": jmp2_rate[0], "window_seconds": jmp2_rate[1],
                      "slot_seconds": round(jmp2_rate[1] / jmp2_rate[0], 3)}
                     if jmp2_rate else {}),
            "prefix_order": list(prefix_order),
        }
    caps_text = ", ".join(f"{host}={count:,}" for host, count in sorted(caps.items())) or "none"
    probe_desc = (
        "link_check.verify_link deep=True (HLS variant and media segment); "
        f"timeout={timeout:g}s; retries={retries}; priority lanes "
        f"{', '.join(priority_hosts)} (paced, {priority_workers} workers each); "
        f"other hosts {workers} workers, {per_host_workers} per host; "
        f"slice caps {caps_text}; prefix order {', '.join(prefix_order)}; "
        "no playlist writes"
    )
    probed_this_slice = len(results) if slice_probed is None else int(slice_probed)
    summary = {
        "run_id": str(report.get("run_id") or ""),
        "report_label": str(report.get("label") or ""),
        "report_started_utc": str(report.get("started_utc_iso") or report.get("started_utc") or ""),
        "updated_utc": finished_utc,
        "started_utc": started_utc,
        "finished_utc": finished_utc,
        "duration_seconds": round(duration_seconds, 1),
        "slice_probed": probed_this_slice,
        "last_slice": {
            "started_utc": slice_started_utc or started_utc,
            "finished_utc": slice_finished_utc or finished_utc,
            "duration_seconds": round(slice_duration_seconds, 1),
            "probed": probed_this_slice,
        },
        "remaining_plan": remaining_plan,
        "jmp2_paced_reprobe": jmp2_paced,
        "probe": probe_desc,
        "unverified_rows_in_report": int(total_rows),
        "unique_urls_in_scope": len(scope_urls),
        "unique_urls_probed": len(results),
        "unique_urls_not_probed": unprobed_count,
        "unverified_remaining": unprobed_count + remaining_statuses,
        "unverified_remaining_probed": remaining_statuses,
        "statuses": status_fields,
        "published_statuses": dict(sorted(published_statuses.items())),
        "working_not_published": working_not_published,
        "top_hosts": top_hosts,
        "unprobed_hosts": {host: count for host, count in
                           sorted(unprobed_hosts.items(), key=lambda item: (-item[1], item[0]))
                           if count},
        "priority_hosts": list(priority_hosts),
        "prefix_order": list(prefix_order),
        "prefix_host": prefix_host,
        "caps": dict(caps),
        "pacing": pacing,
        "workers": workers,
        "priority_workers": priority_workers,
        "per_host_workers": per_host_workers,
        "timeout": timeout,
        "retries": retries,
        "published_offline": published_offline,
        "ready_to_restore": [],
        "playlist_action": "None. No playlist was changed and no unverified link was published.",
        "complete": unprobed_count == 0 and complete,
    }
    return summary


def _md_cell(value) -> str:
    return str("" if value is None else value).replace("|", "\\|").replace("\n", " ")


def render_markdown(summary: dict, out_path: Path) -> str:
    slice_probed = summary.get("slice_probed", summary["unique_urls_probed"])
    lines = [
        "# Paced retry of unverified links",
        "",
        f"- **Run:** `{summary['run_id']}` — {summary.get('report_label') or ''}",
        f"- **Scope:** {summary['unverified_rows_in_report']:,} unverified rows; "
        f"{summary['unique_urls_in_scope']:,} unique URLs after active quarantine.",
        f"- **Probed this slice:** {slice_probed:,}; "
        f"**evidence total:** {summary['unique_urls_probed']:,} of "
        f"{summary['unique_urls_in_scope']:,}; "
        f"**not probed:** {summary['unique_urls_not_probed']:,}.",
        f"- **Complete:** {'yes' if summary.get('complete') else 'no'}.",
        f"- **Probe:** {summary['probe']}.",
        f"- **Playlist action:** {summary['playlist_action']}",
        "",
        "## Plan",
        "",
        "- Start with the priority hosts: "
        + ", ".join(f"`{host}`" for host in summary.get("priority_hosts") or []) + ".",
        "- Priority lanes start first; other hosts run in a separate pool so a paced "
        "lane cannot be starved by the shared queue.",
        "- Pace each priority host with its own limiter: "
        + "; ".join(
            f"`{host}` {rate['requests']} request(s) per {rate['window_seconds']:g}s "
            f"({rate['slot_seconds']:g}s per slot)"
            for host, rate in (summary.get("pacing") or {}).items()) + ".",
        "- Deep-probe with `link_check.verify_link(..., deep=True)`; a 429, timeout, "
        "403 or other inconclusive answer stays unverified.",
        "- Never write a playlist or publish an unverified link. Published links "
        "that return offline are flagged only for a later deep-check patch.",
        "- Cap expensive hosts and keep the unprobed remainder in the evidence file; "
        "run again with `--resume` to continue.",
    ]
    plan = summary.get("remaining_plan") or {}
    if plan.get("unprobed_jmp2"):
        lines.append(
            f"- Remaining plan: {int(plan['unprobed_jmp2']):,} `jmp2.uk` links need "
            f"{int(plan.get('jmp2_slices_remaining') or 0):,} more slice(s) at "
            f"{int(plan.get('jmp2_slice_cap') or 0):,} probes each. The slot pacing alone "
            f"is {float(plan.get('estimated_jmp2_hours_at_slot') or 0):.1f} hours; "
            "deep-fetch latency makes it longer.")
    lines += [
        "",
        "## Outcomes",
        "",
        "| Outcome | Links |",
        "|---|---:|",
    ]
    for key, count in (summary.get("statuses") or {}).items():
        if count or key in STATUS_FIELDS:
            lines.append(f"| {key} | {count:,} |")
    host_count = len(summary.get("top_hosts") or {})
    lines += [
        "",
        f"## Top {host_count} hosts by probed count",
        "",
        "| Host | Probed | Statuses |",
        "|---|---:|---|",
    ]
    for host, data in (summary.get("top_hosts") or {}).items():
        status_text = ", ".join(f"{key}: {value:,}"
                                for key, value in (data.get("statuses") or {}).items()
                                if value)
        lines.append(f"| `{_md_cell(host)}` | {int(data.get('probed') or 0):,} | "
                     f"{_md_cell(status_text)} |")
    unprobed = summary.get("unprobed_hosts") or {}
    if unprobed:
        lines += ["", "## Not probed in this pass (still unverified)", "",
                  "| Host | Unprobed links |", "|---|---:|"]
        for host, count in unprobed.items():
            lines.append(f"| `{_md_cell(host)}` | {int(count):,} |")
    lines += [
        "",
        "## Notes",
        "",
        f"- **Published links confirmed offline:** {len(summary.get('published_offline') or []):,}. "
        "They stay published until a separate deep-check patch; this pass does not delete them.",
        f"- **Working links not published:** {summary.get('working_not_published', 0):,}. "
        "They are evidence only; no working link was published by this pass.",
        f"- **Unverified remaining after this pass:** {summary.get('unverified_remaining', 0):,} "
        f"({summary.get('unverified_remaining_probed', 0):,} probed but not verified + "
        f"{summary.get('unique_urls_not_probed', 0):,} not probed).",
        f"- **Evidence file:** `{_display_path(out_path)}`.",
        "",
    ]
    return "\n".join(lines)


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _load_existing(path: Path, run_id: str = "",
                   scope_urls: set[str] | None = None) -> tuple[dict[str, dict], dict]:
    if not path.is_file():
        return {}, {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}, {}
    if not isinstance(data, dict):
        return {}, {}
    summary = data.get("summary") if isinstance(data.get("summary"), dict) else {}
    stored_run = str(data.get("run_id") or summary.get("run_id") or "")
    if run_id and stored_run != run_id:
        return {}, {}
    rows = data.get("results")
    if not isinstance(rows, dict):
        return {}, {}
    if scope_urls is not None:
        rows = {str(url): row for url, row in rows.items() if str(url) in scope_urls}
    return {str(url): row for url, row in rows.items()}, summary


def _default_out(report: dict) -> Path:
    started = str(report.get("started_utc_iso") or report.get("run_id") or "")
    match = re.match(r"(\d{4}-\d{2}-\d{2})", started)
    date = match.group(1) if match else dt.datetime.now(dt.timezone.utc).date().isoformat()
    return ROOT / "playlists" / "checks" / f"link-retry-{date}.json"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--report", default=DEFAULT_REPORT)
    parser.add_argument("--run-id", default="", help="require this report run ID")
    parser.add_argument("--quarantine", default="",
                        help="active quarantine JSON (default: checks/quarantine.json next to report)")
    parser.add_argument("--playlist", default=DEFAULT_PLAYLIST,
                        help="published playlist used only to flag published-offline links")
    parser.add_argument("--out", default="", help="evidence JSON output")
    parser.add_argument("--md", default="", help="Markdown report output ('-' for stdout)")
    parser.add_argument("--priority-hosts", default=",".join(DEFAULT_PRIORITY_HOSTS))
    parser.add_argument("--prefix-order", default=",".join(DEFAULT_PREFIX_ORDER))
    parser.add_argument("--prefix-host", default=DEFAULT_PREFIX_HOST)
    parser.add_argument("--max-probes", action="append", default=None,
                        help="per-host cap host=count (0 removes the cap; repeatable)")
    parser.add_argument("--host-rate", action="append", default=None,
                        help="override pacing host=requests/window (repeatable)")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS)
    parser.add_argument("--priority-workers", type=int, default=DEFAULT_PRIORITY_WORKERS)
    parser.add_argument("--per-host-workers", type=int, default=DEFAULT_PER_HOST_WORKERS)
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument("--retries", type=int, default=DEFAULT_RETRIES)
    parser.add_argument("--resume", action="store_true",
                        help="reuse results from an existing evidence file and probe the rest")
    args = parser.parse_args(argv)

    report_path = _resolve_path(args.report)
    if not report_path.is_file():
        log(f"[retry] missing report: {report_path}")
        return 1
    report = json.loads(report_path.read_text(encoding="utf-8"))
    report_run_id = str(report.get("run_id") or "")
    if args.run_id and report_run_id != args.run_id:
        log(f"[retry] report run is {report_run_id or '(missing)'}, expected {args.run_id}")
        return 2
    quarantine_path = (_resolve_path(args.quarantine) if args.quarantine
                       else report_path.parent / "checks" / "quarantine.json")
    quarantine = load_quarantine(quarantine_path)
    scope_rows, total_rows = load_scope(report, quarantine)
    priority_hosts = parse_csv(args.priority_hosts)
    prefix_order = parse_csv(args.prefix_order)
    try:
        caps = parse_caps(args.max_probes)
        rates = parse_rates(args.host_rate)
    except ValueError as exc:
        log(f"[retry] {exc}")
        return 2
    out_path = _resolve_path(args.out) if args.out else _default_out(report)
    md_path = None
    if args.md:
        md_path = None if args.md == "-" else _resolve_path(args.md)
    elif args.md != "-":
        md_path = out_path.with_suffix(".md")

    partial_path = out_path.with_name(out_path.stem + ".partial" + out_path.suffix)
    existing: dict[str, dict] = {}
    existing_summary: dict = {}
    if args.resume:
        source = (out_path if out_path.is_file()
                  else partial_path if partial_path.is_file() else None)
        if source is not None:
            existing, existing_summary = _load_existing(
                source, report_run_id, {url for url, _entry in scope_rows})
    groups = group_rows(scope_rows, priority_hosts, prefix_order, args.prefix_host)
    planned, capped_unprobed = plan_probes(groups, caps, set(existing))
    planned_total = sum(len(rows) for _host, rows in planned)
    log(f"[retry] run={report_run_id} scope={len(scope_rows)} unique URLs "
        f"({total_rows} rows) | planned={planned_total} | existing={len(existing)}")
    log(f"[retry] priority={', '.join(priority_hosts)}")
    log(f"[retry] pacing=" + ", ".join(
        f"{host} {req}/{win:g}s" for host, (req, win) in sorted(rates.items())))
    if capped_unprobed:
        log("[retry] caps=" + ", ".join(
            f"{host} leaves {count} unprobed" for host, count in sorted(capped_unprobed.items())))
    if planned_total == 0 and not existing:
        log("[retry] nothing to probe")
        return 1

    slice_started_utc = _now_utc()
    slice_started_clock = time.monotonic()
    started_utc = str(existing_summary.get("started_utc") or slice_started_utc)
    base_duration = float(existing_summary.get("duration_seconds") or 0.0)
    published_urls = load_published_urls(_resolve_path(args.playlist))
    results: dict[str, dict] = dict(existing)

    def checkpoint(url: str, row: dict, done: int, total: int) -> None:
        if done % CHECKPOINT_EVERY == 0 and done < total:
            _write_json(partial_path, {
                "run_id": report_run_id,
                "updated_utc": _now_utc(),
                "partial": True,
                "results": results,
            })

    run_probes(
        planned, priority_hosts=priority_hosts, workers=args.workers,
        priority_workers=args.priority_workers, per_host_workers=args.per_host_workers,
        timeout=args.timeout, retries=args.retries, rate_limits=rates,
        results=results, on_result=checkpoint, logger=log)
    slice_finished_utc = _now_utc()
    slice_duration = time.monotonic() - slice_started_clock
    summary = build_summary(
        report=report, scope_rows=scope_rows, total_rows=total_rows,
        results=results, published_urls=published_urls, caps=caps,
        rate_limits=rates, priority_hosts=priority_hosts,
        prefix_order=prefix_order, prefix_host=args.prefix_host,
        workers=args.workers, priority_workers=args.priority_workers,
        per_host_workers=args.per_host_workers, timeout=args.timeout,
        retries=args.retries, started_utc=started_utc,
        finished_utc=slice_finished_utc,
        duration_seconds=base_duration + slice_duration, complete=True,
        slice_started_utc=slice_started_utc, slice_finished_utc=slice_finished_utc,
        slice_duration_seconds=slice_duration, slice_probed=planned_total,
    )
    artifact = {
        "summary": summary,
        "results": results,
    }
    _write_json(out_path, artifact)
    partial_path.unlink(missing_ok=True)
    markdown = render_markdown(summary, out_path)
    if md_path:
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(markdown, encoding="utf-8")
        log(f"[retry] wrote {_display_path(md_path)}")
    elif args.md == "-":
        print(markdown)
    log(f"[retry] wrote {_display_path(out_path)}")
    log(f"[retry] probed={summary['unique_urls_probed']} "
        f"remaining={summary['unverified_remaining']} "
        f"complete={summary['complete']} statuses={summary['statuses']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
