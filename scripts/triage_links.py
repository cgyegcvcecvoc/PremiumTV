#!/usr/bin/env python3
"""Triage the link failures of the last checked scrape (issue #210).

The monthly link tally is too big to read as a raw list: the scraper report
carries thousands of confirmed-dead and unverified links. This script turns that
report into a triage sheet that answers the two questions the issue asks:

* **Confirmed dead first.** Which dead links belong to a station that is still
  published under another URL, and which stations were lost? For the lost ones,
  is there an untried candidate link for the same channel in the archive or the
  local source copies? Those are the links to replace rather than drop.
* **Unverified next.** How many unverified links are already retained by the
  grace window, and which reasons dominate the rest so retries can target them?
  Unverified rows whose URL has active quarantine evidence were confirmed dead
  by a later deep check or re-probe; they move to the confirmed-dead section.

It reads only local files and never probes the network. Output is a Markdown
sheet and a JSON document under ``playlists/checks/``.

    python3 scripts/triage_links.py
    python3 scripts/triage_links.py --report playlists/report.json --out-md - --out-json -
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import categorize  # noqa: E402
import scraper  # noqa: E402

DEFAULT_REPORT = "playlists/report.json"
DEFAULT_PLAYLIST = "playlists/PremiumTV.m3u"
DEFAULT_POOL = ("playlists/PremiumTV_all.m3u", "playlists/sources/*.m3u")
DEFAULT_OUT_MD = "playlists/checks/LINK-TRIAGE.md"
DEFAULT_OUT_JSON = "playlists/checks/link-triage.json"
DEFAULT_DECISIONS = "playlists/checks/link-triage-decisions.json"
DEFAULT_RETRY_GLOB = "playlists/checks/link-retry-*.json"
CANDIDATE_LIMIT = 3
ISSUE_210_DEAD_BASELINE = 2993
ISSUE_210_UNVERIFIED_BASELINE = 6561
STATUS_FIELDS = ("working", "offline", "blocked", "unreachable", "unsupported")


def log(msg: str) -> None:
    print(msg, flush=True)


def channel_key(name: str, country: str) -> str:
    return categorize.channel_key(name, country)


def entry_key(entry: dict) -> str:
    return channel_key(str(entry.get("name") or ""), str(entry.get("country") or ""))


def load_published(path: Path) -> tuple[set[str], set[str], set[str]]:
    """Return (channel keys, URLs, station names) in the published playlist."""
    if not path.is_file():
        return set(), set(), set()
    channels, _ = scraper.parse_m3u(path.read_text(encoding="utf-8", errors="replace"), path.name)
    keys, urls, names = set(), set(), set()
    for channel in channels:
        keys.add(channel_key(channel.name, channel.country))
        urls.add(channel.url.strip())
        if channel.name.strip():
            names.add(channel.name.strip())
    return keys, urls, names


def load_pool(patterns) -> dict[str, list[str]]:
    """channel key -> candidate URLs from the archive and local source copies."""
    pool: dict[str, list[str]] = collections.defaultdict(list)
    for pattern in patterns:
        for path in sorted(Path().glob(pattern)) if "*" in pattern else [Path(pattern)]:
            if not path.is_file():
                continue
            try:
                channels, _ = scraper.parse_m3u(
                    path.read_text(encoding="utf-8", errors="replace"), path.name)
            except (OSError, ValueError):
                continue
            for channel in channels:
                key = channel_key(channel.name, channel.country)
                if channel.url and channel.url.strip() not in pool[key]:
                    pool[key].append(channel.url.strip())
    return pool


def load_ledger(path: Path) -> dict:
    """Read a JSON ledger; a bare list is treated as its decisions list."""
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if isinstance(data, dict):
        return data
    if isinstance(data, list):
        return {"decisions": data}
    return {}


def decisions_from_ledger(ledger: dict) -> list[dict]:
    rows = ledger.get("decisions") if isinstance(ledger, dict) else None
    return [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []


def load_decisions(path: Path) -> list[dict]:
    """Read the committed decision ledger for triaged lost stations."""
    return decisions_from_ledger(load_ledger(path))


def load_retry_ledger(path: Path) -> dict:
    """Read a deep-retry ledger; it must carry a summary object."""
    data = load_ledger(path)
    return data if isinstance(data.get("summary"), dict) else {}


def _int(value, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _host_matches(url: str, host: str) -> bool:
    try:
        hostname = (urllib.parse.urlsplit(url).hostname or "").lower()
    except ValueError:
        return False
    return hostname == host or hostname.endswith("." + host)


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except (OSError, ValueError):
        return str(path)


def find_retry_ledger(run_id: str, ledger: dict | None = None,
                      explicit: str = "") -> tuple[dict, str]:
    """Find the deep-retry ledger whose summary matches the report run."""
    run_id = str(run_id or "")
    if not run_id:
        return {}, ""
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit))
    else:
        meta = (ledger or {}).get("unverified_retry")
        if isinstance(meta, dict) and str(meta.get("run_id") or "") == run_id:
            artifact = str(meta.get("artifact") or "").strip()
            if artifact:
                candidates.append(Path(artifact))
        candidates.extend(sorted(Path().glob(DEFAULT_RETRY_GLOB), reverse=True))
        candidates.extend(sorted(ROOT.glob(DEFAULT_RETRY_GLOB), reverse=True))
    seen: set[str] = set()
    for path in candidates:
        resolved = path
        if not resolved.is_file() and not resolved.is_absolute():
            resolved = ROOT / resolved
        key = str(resolved.resolve()) if resolved.exists() else str(resolved)
        if key in seen:
            continue
        seen.add(key)
        data = load_retry_ledger(resolved)
        if not data:
            continue
        if str((data.get("summary") or {}).get("run_id") or "") != run_id:
            if explicit:
                return {}, ""
            continue
        return data, _display_path(resolved)
    return {}, ""


def count_dead_published(dead_urls, playlist: Path) -> int:
    """Count dead report URLs that still appear in published playlists."""
    dead = {str(url or "").strip() for url in dead_urls if str(url or "").strip()}
    if not dead:
        return 0
    paths = [playlist]
    for pattern in ("countries/*.m3u", "live/*.m3u"):
        if playlist.parent.is_dir():
            paths.extend(sorted(playlist.parent.glob(pattern)))
    count = 0
    seen: set[Path] = set()
    for path in paths:
        if path in seen or not path.is_file():
            continue
        seen.add(path)
        try:
            channels, _ = scraper.parse_m3u(
                path.read_text(encoding="utf-8", errors="replace"), path.name)
        except (OSError, ValueError):
            continue
        count += sum(1 for channel in channels
                     if str(channel.url or "").strip() in dead)
    return count


def build_retry_context(report: dict, summary: dict, retry_data: dict,
                        retry_path: str = "", retry_meta: dict | None = None,
                        quarantine: dict | None = None) -> dict:
    """Build the retry summary data rendered after the triage sheet."""
    if not isinstance(retry_data, dict) or not isinstance(retry_data.get("summary"), dict):
        return {}
    retry_summary = retry_data["summary"]
    meta = retry_meta if isinstance(retry_meta, dict) else {}
    meta_run = str(meta.get("run_id") or "")
    if meta_run and meta_run != str(retry_summary.get("run_id") or ""):
        meta = {}
    raw_statuses = (retry_summary.get("statuses")
                    if isinstance(retry_summary.get("statuses"), dict) else {})
    top_hosts = (retry_summary.get("top_hosts")
                 if isinstance(retry_summary.get("top_hosts"), dict) else {})
    top = top_hosts.get("jmp2.uk") if isinstance(top_hosts.get("jmp2.uk"), dict) else {}
    top_statuses = (top.get("statuses")
                    if isinstance(top.get("statuses"), dict) else {})
    status_fields = list(STATUS_FIELDS)
    for key in list(raw_statuses) + list(top_statuses):
        if key not in status_fields:
            status_fields.append(key)
    statuses = {key: _int(raw_statuses.get(key)) for key in status_fields}
    total = sum(statuses.values()) or _int(retry_summary.get("unique_urls_probed"))
    jmp2_statuses = {key: 0 for key in status_fields}
    results = (retry_data.get("results")
               if isinstance(retry_data.get("results"), dict) else {})
    for url, value in results.items():
        status = value.get("status") if isinstance(value, dict) else value
        if status in jmp2_statuses and _host_matches(str(url), "jmp2.uk"):
            jmp2_statuses[status] += 1
    if not any(jmp2_statuses.values()):
        jmp2_statuses = {key: _int(top_statuses.get(key)) for key in status_fields}
    jmp2_probed = sum(jmp2_statuses.values())
    non_jmp2_statuses = {key: max(statuses[key] - jmp2_statuses[key], 0)
                         for key in status_fields}
    non_jmp2_probed = sum(non_jmp2_statuses.values())
    remaining_keys = ("blocked", "unreachable", "unsupported")
    jmp2_remaining = sum(jmp2_statuses[key] for key in remaining_keys)
    non_jmp2_remaining = sum(non_jmp2_statuses[key] for key in remaining_keys)
    probed_remaining = sum(statuses[key] for key in remaining_keys)
    unprobed = max(_int(retry_summary.get("unique_urls_not_probed")), 0)
    scope_total = _int(retry_summary.get("unique_urls_in_scope"), total + unprobed)
    if not unprobed and scope_total > total:
        unprobed = scope_total - total
    if "unverified_remaining" in retry_summary:
        remaining = _int(retry_summary.get("unverified_remaining"),
                         probed_remaining + unprobed)
    else:
        remaining = probed_remaining + unprobed
    unverified_entries = [entry for entry in (report.get("unverified") or [])
                          if isinstance(entry, dict)]
    report_jmp2_rows = sum(
        1 for entry in unverified_entries
        if _host_matches(str(entry.get("url") or ""), "jmp2.uk"))
    deferred_entries = [
        entry for entry in unverified_entries
        if _host_matches(str(entry.get("url") or ""), "jmp2.uk")
        and "per-run probe budget" in str(entry.get("reason") or "")]
    if report_jmp2_rows:
        jmp2_deferred = len(deferred_entries)
    else:
        jmp2_deferred = _int(meta.get("jmp2_budget_deferred_in_report"), jmp2_probed)
    budget_entry = getattr(scraper, "HOST_RUN_BUDGETS", {}).get("jmp2.uk")
    budget = (budget_entry[0] if isinstance(budget_entry, (tuple, list)) and budget_entry
              else 600)
    deferred_reasons = collections.Counter(
        str(entry.get("reason") or "") for entry in deferred_entries)
    deferred_reason = (deferred_reasons.most_common(1)[0][0]
                       if deferred_reasons else "")
    artifact = str(meta.get("artifact") or "").strip() or str(retry_path or "")
    published = retry_data.get("published_offline")
    published_offline = ([row for row in published if isinstance(row, dict)]
                         if isinstance(published, list) else [])
    ready = retry_data.get("ready_to_restore")
    if not isinstance(ready, list):
        ready = meta.get("ready_to_restore") if isinstance(meta.get("ready_to_restore"), list) else []
    ready_to_restore = [row for row in ready if isinstance(row, dict)]
    paced = retry_summary.get("jmp2_paced_reprobe")
    if not isinstance(paced, dict):
        paced = meta.get("jmp2_paced_reprobe")
    jmp2_paced_reprobe = dict(paced) if isinstance(paced, dict) else {}
    dead_urls = {str(entry.get("url") or "").strip()
                 for entry in (report.get("dead") or []) if isinstance(entry, dict)}
    if isinstance(quarantine, dict):
        dead_urls.update(str(url).strip() for url in quarantine)
    published_path = Path(str(summary.get("published_playlist") or DEFAULT_PLAYLIST))
    dead_still_published = count_dead_published(dead_urls, published_path)
    return {
        "run_id": str(retry_summary.get("run_id") or ""),
        "unique_urls_probed": total,
        "unverified_rows_in_report": _int(
            retry_summary.get("unverified_rows_in_report"),
            _int(summary.get("unverified_total"))),
        "statuses": statuses,
        "status_fields": status_fields,
        "jmp2": {"probed": jmp2_probed, "statuses": jmp2_statuses},
        "non_jmp2": {"probed": non_jmp2_probed, "statuses": non_jmp2_statuses},
        "remaining": remaining,
        "probed_remaining": probed_remaining,
        "unprobed": unprobed,
        "scope_total": scope_total,
        "non_jmp2_remaining": non_jmp2_remaining,
        "jmp2_deferred": jmp2_deferred,
        "jmp2_report_rows": report_jmp2_rows or jmp2_probed,
        "deferred_reason": deferred_reason,
        "budget": budget,
        "artifact": artifact,
        "published_offline": published_offline,
        "ready_to_restore": ready_to_restore,
        "jmp2_paced_reprobe": jmp2_paced_reprobe,
        "dead_still_published": dead_still_published,
    }


def summarize(report: dict, playlist: Path, pool_patterns=DEFAULT_POOL,
              decisions=None, quarantine=None) -> dict:
    """Build the triage summary for one scrape report.

    ``quarantine`` maps a URL to its active quarantine entry. An unverified
    report row for a quarantined URL was confirmed dead by a later deep check
    or re-probe, so it is counted with the confirmed-dead links (using the
    quarantine reason) instead of the unverified links.
    """
    report_dead = list(report.get("dead") or [])
    quarantine = quarantine or {}
    quarantine_dead = []
    unverified = []
    for entry in report.get("unverified") or []:
        url = str(entry.get("url") or "").strip()
        evidence = quarantine.get(url)
        if isinstance(evidence, dict):
            moved = dict(entry)
            moved["status"] = "dead"
            moved["reason"] = str(evidence.get("reason") or
                                "served no media on the deep check")
            quarantine_dead.append(moved)
        else:
            unverified.append(entry)
    dead = report_dead + quarantine_dead
    pub_keys, pub_urls, pub_names = load_published(playlist)
    pool = load_pool(pool_patterns)
    decisions = list(decisions or [])
    decision_map = {str(row.get("key") or ""): row for row in decisions if row.get("key")}

    tried = set(pub_urls)
    for entry in dead + unverified:
        tried.add(str(entry.get("url") or "").strip())

    # A restored feed can be published under the country its channel metadata
    # resolves to (for example a report row filed under International that the
    # playlist now carries in UK/USA/Spain). The restored URL is in the
    # published playlist, so its report row is served, not lost.
    restored_keys = {str(row.get("key") or "") for row in decisions
                     if row.get("decision") == "restored"
                     and str(row.get("restored_url") or "").strip() in pub_urls}
    dead_kept = [entry for entry in dead
                 if entry_key(entry) in pub_keys or entry_key(entry) in restored_keys]
    dead_kept_by_restored_url = [entry for entry in dead
                                 if entry_key(entry) not in pub_keys
                                 and entry_key(entry) in restored_keys]
    dead_lost = [entry for entry in dead
                 if entry_key(entry) not in pub_keys and entry_key(entry) not in restored_keys]
    dead_lost_keys = {entry_key(entry) for entry in dead_lost}
    lost_rows = []
    with_candidates = 0
    seen_keys: set[str] = set()
    for entry in dead_lost:
        key = entry_key(entry)
        candidates = [url for url in pool.get(key, [])
                      if url not in tried and url != str(entry.get("url") or "").strip()]
        if candidates:
            with_candidates += 1
        if key in seen_keys:
            continue
        seen_keys.add(key)
        decision = decision_map.get(key) or {}
        lost_rows.append({
            "key": key,
            "name": entry.get("name") or "",
            "country": entry.get("country") or "",
            "source": entry.get("source") or "",
            "reason": entry.get("reason") or "",
            "url": entry.get("url") or "",
            "candidates": candidates[:CANDIDATE_LIMIT],
            "decision": decision.get("decision") or "",
            "decision_reason": decision.get("decision_reason") or "",
        })

    unverified_retained = [entry for entry in unverified
                           if str(entry.get("url") or "").strip() in pub_urls]
    unverified_lost = [entry for entry in unverified
                       if entry_key(entry) not in pub_keys]
    unverified_kept = [entry for entry in unverified
                       if entry_key(entry) in pub_keys]

    def counts_by(entries, field, limit=12):
        counter = collections.Counter(str(entry.get(field) or "") for entry in entries)
        return [{"name": name, "count": count} for name, count in counter.most_common(limit)]

    def reason_head(reason: str) -> str:
        return reason.split(" (", 1)[0]

    return {
        "run_id": report.get("run_id") or "",
        "label": report.get("label") or "",
        "started_utc": report.get("started_utc_iso") or report.get("started_utc") or "",
        "published_playlist": str(playlist),
        "dead_total": len(dead),
        "dead_report_total": len(report_dead),
        "dead_from_quarantine": len(quarantine_dead),
        "unverified_total": len(unverified),
        "dead_kept_by_other_link": len(dead_kept),
        "dead_kept_by_restored_url": len(dead_kept_by_restored_url),
        "dead_lost_entries": len(dead_lost),
        "dead_lost_stations": len(dead_lost_keys),
        "dead_lost_stations_with_candidates": len({entry_key(entry) for entry in dead_lost
                                                   if any(url not in tried for url in pool.get(entry_key(entry), []))}),
        "dead_by_source": counts_by(dead, "source"),
        "dead_by_reason": counts_by([{"reason": reason_head(str(entry.get("reason") or ""))}
                                     for entry in dead], "reason"),
        "unverified_by_source": counts_by(unverified, "source"),
        "unverified_by_reason": counts_by([{"reason": reason_head(str(entry.get("reason") or ""))}
                                           for entry in unverified], "reason"),
        "unverified_retained_urls": len(unverified_retained),
        "unverified_station_kept": len(unverified_kept),
        "unverified_station_lost": len(unverified_lost),
        "lost_stations": lost_rows,
        "lost_stations_with_candidates": with_candidates,
        "decisions_total": len(decisions),
        "decisions_restored": sum(1 for row in decisions
                                  if row.get("decision") == "restored"),
        "decisions_dropped": sum(1 for row in decisions
                                 if row.get("decision") == "dropped"),
        "decisions_working": sum(1 for row in decisions
                                 if row.get("decision") == "working"),
        "decisions": decisions,
    }


def md_cell(value) -> str:
    return str("" if value is None else value).replace("|", "\\|").replace("\n", " ")


def _format_change(change: int) -> str:
    if change < 0:
        return f"−{abs(change):,}"
    if change > 0:
        return f"+{change:,}"
    return "0"


def _format_delta(value: int, baseline: int) -> str:
    if value < baseline:
        return f"{baseline - value:,} below baseline"
    if value > baseline:
        return f"{value - baseline:,} above baseline"
    return "equal to baseline"


def _format_number(value) -> str:
    try:
        return f"{float(value):g}"
    except (TypeError, ValueError):
        return str(value)


def _join_prefixes(prefixes: list[str]) -> str:
    names = [f"`{prefix}-`" for prefix in prefixes]
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


def render_retry_summary(summary: dict, retry: dict) -> list[str]:
    """Render the deep-retry summary that follows the triage decisions."""
    if not retry:
        return []
    run_id = str(summary.get("run_id") or retry.get("run_id") or "")
    statuses = retry.get("statuses") or {}
    jmp2 = retry.get("jmp2") or {}
    non_jmp2 = retry.get("non_jmp2") or {}
    non_statuses = non_jmp2.get("statuses") or {}
    lines = ["", f"## Link-hygiene summary — run {run_id}", ""]
    dead_total = _int(summary.get("dead_total"))
    lines.append(f"- **Checked-run dead links:** {dead_total:,} "
                 f"(issue #210 baseline: {ISSUE_210_DEAD_BASELINE:,}; "
                 f"change {_format_change(dead_total - ISSUE_210_DEAD_BASELINE)}).")
    report_rows = _int(retry.get("unverified_rows_in_report"))
    jmp2_deferred = _int(retry.get("jmp2_deferred"))
    jmp2_report_rows = _int(retry.get("jmp2_report_rows"))
    if jmp2_deferred:
        reason = str(retry.get("deferred_reason") or "")
        reason_text = f" (reason `{reason}`)" if reason else ""
        line = (f"- **Checked-run unverified links:** {report_rows:,}, of which "
                f"{jmp2_deferred:,} are `jmp2.uk` links deferred by the scraper's "
                f"{retry.get('budget')}-probe per-run pacing budget{reason_text}.")
        if jmp2_report_rows and jmp2_report_rows != jmp2_deferred:
            line += (f" The report lists {jmp2_report_rows:,} `jmp2.uk` unverified "
                     "links in total.")
        lines.append(line)
    else:
        lines.append(f"- **Checked-run unverified links:** {report_rows:,}.")
    remaining = _int(retry.get("remaining"))
    total = _int(retry.get("unique_urls_probed"))
    unprobed = _int(retry.get("unprobed"))
    if unprobed:
        scope_total = _int(retry.get("scope_total"), total + unprobed)
        line = (f"- **Unverified remaining after this retry:** {remaining:,} of "
                f"{scope_total:,} in scope ({_int(retry.get('probed_remaining')):,} "
                f"probed but not verified + {unprobed:,} not probed). "
                f"Non-jmp2: {_int(retry.get('non_jmp2_remaining')):,} of "
                f"{_int(non_jmp2.get('probed')):,}.")
    else:
        line = (f"- **Unverified remaining after deep retry:** {remaining:,} of {total:,} "
                f"(issue #210 baseline: {ISSUE_210_UNVERIFIED_BASELINE:,}; "
                f"{_format_delta(remaining, ISSUE_210_UNVERIFIED_BASELINE)}). "
                f"Non-jmp2: {_int(retry.get('non_jmp2_remaining')):,} of "
                f"{_int(non_jmp2.get('probed')):,}.")
    paced = retry.get("jmp2_paced_reprobe")
    if isinstance(paced, dict):
        paced_probed = _int(paced.get("probed"))
        if paced_probed:
            paced_target = _int(paced.get("target_urls"))
            paced_resolved = _int(paced.get("working")) + _int(paced.get("offline"))
            paced_unprobed = _int(paced.get("unprobed_remaining"))
            line += (f" Paced `jmp2.uk` re-probe: {paced_resolved:,} of the "
                     f"{paced_target:,} `jmp2.uk` links left unreachable after the "
                     "first deep retry resolved as working or offline; ")
            if paced_unprobed:
                word = "link remains" if paced_unprobed == 1 else "links remain"
                line += (f"{paced_unprobed:,} `jmp2.uk` {word} unverified "
                         "(not re-probed in this pass).")
            else:
                line += "no `jmp2.uk` links remain unprobed."
    lines.append(line)
    dead_still = _int(retry.get("dead_still_published"))
    playlist = str(summary.get("published_playlist") or DEFAULT_PLAYLIST)
    normalized = playlist.replace("\\", "/")
    if dead_still == 0:
        if normalized == DEFAULT_PLAYLIST or normalized.endswith("/" + DEFAULT_PLAYLIST):
            scope = ("`playlists/PremiumTV.m3u`, `playlists/countries/*.m3u` "
                     "and `playlists/live/*.m3u`")
        else:
            scope = f"`{playlist}`"
        lines.append(f"- **Dead URLs still in published playlists:** 0 in {scope}. "
                     "The checked run already removed every confirmed-dead link, "
                     "so no published entry needed replacement.")
    else:
        lines.append(f"- **Dead URLs still in published playlists:** {dead_still}. "
                     "Repair or remove them before the next run.")
    lost = summary.get("lost_stations") or []
    dropped = sum(1 for row in lost if row.get("decision") == "dropped")
    restored = sum(1 for row in lost if row.get("decision") == "restored")
    other = len(lost) - dropped - restored
    parts = [f"dropped: {dropped}", f"restored: {restored}"]
    if other:
        parts.append(f"other: {other}")
    lines.append(f"- **Lost stations for this run:** {len(lost)} — " + ", ".join(parts) + ".")
    status_fields = retry.get("status_fields") or STATUS_FIELDS
    status_text = ", ".join(f"{_int(statuses.get(key))} {key}" for key in status_fields)
    lines.append(f"- **Deep retry of unverified links:** {total} unique URLs probed with "
                 f"`link_check.verify_link(..., deep=True)` — {status_text}.")
    artifact = str(retry.get("artifact") or "")
    if artifact:
        lines[-1] += f" Compact per-URL statuses: `{artifact}`."
    published = retry.get("published_offline") or []
    if published:
        lines.append(f"- **Published links confirmed offline by the retry:** {len(published)} "
                     "flagged below and queued for the next deep-check patch; retry does not "
                     "delete published unverified links.")
    ready = retry.get("ready_to_restore") or []
    if ready:
        label = ("Working unpublished retry link for a lost station" if len(ready) == 1
                 else "Working unpublished retry links for lost stations")
        for row in ready:
            name = str(row.get("name") or "")
            country = str(row.get("country") or "")
            where = f"{name} ({country})" if country else name
            lines.append(f"- **{label}:** {where} — {row.get('url') or ''} "
                         "(`ready_to_restore` in the retry ledger; publishing waits for "
                         "the next scrape).")
    lines += ["", "### Unverified retry breakdown", "",
              "| Outcome | All probed | Non-jmp2 hosts | jmp2.uk |",
              "|---|---:|---:|---:|"]
    jmp2_statuses = jmp2.get("statuses") or {}
    for key in status_fields:
        lines.append(f"| {key} | {_int(statuses.get(key))} | "
                     f"{_int(non_statuses.get(key))} | {_int(jmp2_statuses.get(key))} |")
    lines.append(f"| **total** | **{total}** | **{_int(non_jmp2.get('probed'))}** | "
                 f"**{_int(jmp2.get('probed'))}** |")
    jmp2_probed = _int(jmp2.get("probed"))
    sentences: list[str] = []
    if jmp2_probed:
        sentences.append("The `jmp2.uk` host answers HTTP 429 after about five requests "
                         "per ten seconds.")
        if isinstance(paced, dict) and _int(paced.get("probed")):
            paced_probed = _int(paced.get("probed"))
            paced_target = _int(paced.get("target_urls"))
            resolved = _int(paced.get("working")) + _int(paced.get("offline"))
            blocked = _int(paced.get("blocked"))
            unreachable = _int(paced.get("unreachable"))
            unprobed = _int(paced.get("unprobed_remaining"))
            prefixes = (paced.get("by_prefix")
                        if isinstance(paced.get("by_prefix"), dict) else {})
            prefix_parts = []
            for prefix, counts in prefixes.items():
                count = (sum(_int(value) for value in counts.values())
                         if isinstance(counts, dict) else _int(counts))
                prefix_parts.append(f"`{prefix}-` {count:,}")
            if len(prefix_parts) > 1:
                prefix_text = ", ".join(prefix_parts[:-1]) + " and " + prefix_parts[-1]
            elif prefix_parts:
                prefix_text = prefix_parts[0]
            else:
                prefix_text = ""
            pace = paced.get("pace") if isinstance(paced.get("pace"), dict) else {}
            pace_text = ""
            if pace:
                requests = _int(pace.get("requests"))
                window = pace.get("window_seconds")
                slot = pace.get("slot_seconds")
                if requests and window is not None and slot is not None:
                    pace_text = (f", {requests} requests per {_format_number(window)} seconds, "
                                 f"{_format_number(slot)} seconds per slot")
            full_prefixes = [str(prefix) for prefix in (paced.get("full_prefixes") or [])
                             if str(prefix)]
            prefix_order = [str(prefix) for prefix in (paced.get("prefix_order") or [])
                            if str(prefix)]
            if not prefix_order:
                prefix_order = [str(prefix) for prefix in prefixes]
            remaining_order = [prefix for prefix in prefix_order
                               if prefix not in full_prefixes]
            strategy = ""
            if full_prefixes and remaining_order:
                stop_below = _int(paced.get("stop_below_remaining"),
                                  ISSUE_210_UNVERIFIED_BASELINE)
                strategy = (f"all {_join_prefixes(full_prefixes)} links first, then "
                            f"{_join_prefixes(remaining_order)} until the total unverified "
                            f"count fell below the {stop_below:,} baseline")
            elif full_prefixes:
                strategy = f"all {_join_prefixes(full_prefixes)} links"
            if strategy:
                links_clause = f" — {strategy}"
            elif prefix_text:
                links_clause = f" ({prefix_text})"
            else:
                links_clause = ""
            sentence = (f"A paced deep re-probe (`link_check.verify_link(deep=True)`{pace_text}) "
                        f"tested {paced_probed:,} of the {paced_target:,} `jmp2.uk` links left "
                        "unreachable after the first deep retry"
                        f"{links_clause}. {resolved:,} resolved as working or offline, "
                        f"{blocked:,} returned blocked and {unreachable:,} stayed unreachable; ")
            if unprobed:
                sentence += (f"{unprobed:,} `jmp2.uk` links were not re-probed in this pass "
                             "and stay unverified.")
            else:
                sentence += "no `jmp2.uk` links remain unprobed."
            sentences.append(sentence)
        else:
            sentences.append(f"A paced re-probe is the scraper's job "
                             f"({retry.get('budget')} probes per run); the burst retry above "
                             f"proves the host limit, not that its {jmp2_probed:,} links are dead.")
    if _int(non_jmp2.get("probed")) or _int(retry.get("non_jmp2_remaining")):
        sentences.append(f"The {_int(retry.get('non_jmp2_remaining')):,} remaining non-jmp2 "
                         f"links are {_int(non_statuses.get('blocked')):,} blocked "
                         "(401/403 geo/auth), "
                         f"{_int(non_statuses.get('unreachable')):,} unreachable "
                         "(timeouts/429/5xx) and "
                         f"{_int(non_statuses.get('unsupported')):,} unsupported schemes, "
                         "all kept under the retention grace.")
    lines += ["", " ".join(sentences)]
    return lines


def render_drop_log(summary: dict, level: str = "###") -> list[str]:
    """Render one drop-log row per lost station with its dead URL and decision."""
    lost = summary.get("lost_stations") or []
    if not lost:
        return []
    lines = [
        "",
        f"{level} Drop log — channel, dead URL, reason (run {summary.get('run_id') or ''})",
        "",
        "Every lost station in this run is listed with the dead URL that failed and the "
        "reason the checked run recorded. The decision is the ledger entry: `dropped` "
        "means no verified working replacement existed in `playlists/sources/` or the "
        "archive, so the station is dropped knowingly; `restored` rows are stations "
        "whose ledger decision is restored.",
        "",
        "| Channel | Dead URL | Reason | Decision |",
        "|---|---|---|---|",
    ]
    for row in lost:
        decision = str(row.get("decision") or "open")
        note = str(row.get("decision_reason") or "")
        if note:
            decision = f"{decision} — {note}"
        lines.append(f"| {md_cell(row.get('name'))} | "
                     f"{md_cell(scraper.safe_url(str(row.get('url') or '')))} | "
                     f"{md_cell(row.get('reason'))} | {md_cell(decision)} |")
    return lines


def render_published_offline(retry: dict) -> list[str]:
    rows = retry.get("published_offline") or []
    if not rows:
        return []
    lines = [
        "",
        "### Published links that returned offline in the deep retry",
        "",
        "These are currently in a published playlist and were unverified in the checked "
        "run. They are logged here with the retry reason and left published for the next "
        "deep-check patch (the retry order is to retry unverified links rather than "
        "delete them).",
        "",
        "| Channel | URL | Reason |",
        "|---|---|---|",
    ]
    for row in rows:
        lines.append(f"| {md_cell(row.get('name'))} | "
                     f"{md_cell(scraper.safe_url(str(row.get('url') or '')))} | "
                     f"{md_cell(row.get('reason'))} |")
    return lines


def render_prior_retry_summary(summary: dict, retry: dict) -> list[str]:
    """Render a historical retry without mixing it into the current run.

    Order A and the current scrape can have different report run IDs.  Keep the
    prior per-URL evidence available, but do not describe its probe coverage or
    probe-time counts as though they belonged to the current report.
    """
    if not retry:
        return []
    run_id = str(retry.get("run_id") or "")
    statuses = retry.get("statuses") or {}
    total = _int(retry.get("unique_urls_probed"))
    status_text = ", ".join(f"{_int(statuses.get(key))} {key}"
                            for key in (retry.get("status_fields") or STATUS_FIELDS))
    lines = [
        "",
        f"## Prior deep retry — run {run_id}",
        "",
        f"- **Retry artifact:** `{_display_path(Path(str(retry.get('artifact') or '')))}`",
        f"- **Probe-time outcomes:** {total:,} unique URLs — {status_text}.",
    ]
    paced = retry.get("jmp2_paced_reprobe") or {}
    if paced:
        probed = _int(paced.get("probed"))
        target = _int(paced.get("target_urls"))
        unprobed = _int(paced.get("unprobed_remaining"))
        lines.append(
            f"- **Paced `jmp2.uk` re-probe:** {probed:,} of {target:,} links "
            f"left unreachable after the first deep retry; {unprobed:,} remain "
            "unprobed and unverified."
        )
    patch = retry.get("post_patch") or {}
    if patch:
        restored = [str(row.get("name") or "") for row in patch.get("restored") or []
                    if isinstance(row, dict) and row.get("name")]
        restored_text = ", ".join(restored) if restored else "none"
        lines += [
            f"- **Later published-offline re-probe:** {patch.get('reprobed_published_offline', 0):,} rows; "
            f"{patch.get('offline_removed', 0):,} conclusive offline rows removed and "
            f"{patch.get('inconclusive_retained', 0):,} inconclusive rows retained.",
            f"- **Current patch:** restored {restored_text}; published playlist now has "
            f"{patch.get('published_after_patch', 0):,} channels.",
        ]
    lines.append(
        f"- **Scope:** this is historical evidence for run `{run_id}`; the current triage "
        f"run is `{summary.get('run_id') or ''}` and is not claimed to have been fully retried."
    )
    return lines


def render_markdown(summary: dict, retry: dict | None = None,
                    prior_retry: dict | None = None) -> str:
    lines = [
        "# Link triage",
        "",
        f"- **Run:** `{summary['run_id']}` — {summary['label']}",
        f"- **Started:** {summary['started_utc']}",
        f"- **Published playlist compared:** `{summary['published_playlist']}`",
    ]
    patch = summary.get("post_patch") or {}
    if patch:
        removed_offline = patch.get("removed_offline", 0)
        if isinstance(removed_offline, list):
            removed_offline = len(removed_offline)
        lines += [
            "",
            "## Order B post-patch",
            "",
            f"- **Published after patch:** {patch.get('published', 0):,} channels "
            f"(checked-run baseline {patch.get('checked_run_published', 0):,}).",
            f"- **Offline removals:** {removed_offline:,} conclusive rows; "
            f"**inconclusive retained:** {patch.get('inconclusive_retained', 0):,}.",
            f"- **New knowing drops:** {patch.get('new_dropped_decisions', 0):,} confirmed-dead "
            "lost stations with no untried replacement candidate.",
        ]
    lines += [
        "",
        "## Confirmed-dead links (fix these first)",
        "",
        f"- **Dead links in the report:** {summary['dead_report_total']}",
        *([f"- **Also confirmed dead by active quarantine evidence (moved out of the "
            f"report's unverified list):** {summary['dead_from_quarantine']} links"]
          if summary.get("dead_from_quarantine") else []),
        f"- **Confirmed-dead links in this triage:** {summary['dead_total']}",
        f"- **Still served by another link of the same station:** "
        f"{summary['dead_kept_by_other_link']} links"
        + (f" (including {summary['dead_kept_by_restored_url']} restored feeds "
           f"published under another country key)"
           if summary.get('dead_kept_by_restored_url') else ""),
        f"- **Dead links whose station is not published:** "
        f"{summary['dead_lost_entries']} links across "
        f"{summary['dead_lost_stations']} stations",
        f"- **Lost stations with untried replacement candidates in the pool:** "
        f"{summary['dead_lost_stations_with_candidates']}",
        "",
        "All confirmed-dead links are already out of the published playlist. The",
        "triage task is the stations in the third line: replace a dead link from the",
        "pool or the sources, or accept the drop knowingly (never silently).",
        "",
        "### Dead by source",
        "",
        "| Source | Dead links |",
        "|---|---:|",
    ]
    for row in summary["dead_by_source"]:
        lines.append(f"| `{row['name']}` | {row['count']} |")
    lines += ["", "### Dead by reason", "", "| Reason | Dead links |", "|---|---:|"]
    for row in summary["dead_by_reason"]:
        lines.append(f"| {row['name']} | {row['count']} |")

    lines += ["", "## Unverified links (work these with retries)", "",
              (f"- **Unverified links after quarantine evidence:** {summary['unverified_total']}"
               if summary.get("dead_from_quarantine") else
               f"- **Unverified links in the report:** {summary['unverified_total']}"),
              f"- **Already retained in the published playlist by the grace window:** "
              f"{summary['unverified_retained_urls']} links",
              f"- **Station still published under another link:** "
              f"{summary['unverified_station_kept']} links",
              f"- **Station not published (at risk when grace expires):** "
              f"{summary['unverified_station_lost']} links",
              "", "### Unverified by reason", "", "| Reason | Links |", "|---|---:|"]
    for row in summary["unverified_by_reason"]:
        lines.append(f"| {row['name']} | {row['count']} |")
    lines += ["", "### Unverified by source", "", "| Source | Links |", "|---|---:|"]
    for row in summary["unverified_by_source"]:
        lines.append(f"| `{row['name']}` | {row['count']} |")

    lines += ["", "## Lost stations to triage", ""]
    candidates = [row for row in summary["lost_stations"] if row["candidates"]]
    if candidates:
        lines += [
            "These stations lost their last published link in this run and have an",
            "untried URL for the same channel in the archive or a local source copy.",
            "Check the candidate with `scripts/update_m3u.py` or restore it in its",
            "source; publish it only after it plays.",
            "",
            "| Station | Source | Dead reason | Candidate link | Decision |",
            "|---|---|---|---|---|",
        ]
        for row in candidates[:40]:
            lines.append(
                f"| {row['name']} | `{row['source']}` | {row['reason']} | "
                f"`{row['candidates'][0]}` | {row.get('decision') or 'open'} |")
        if len(candidates) > 40:
            lines.append("")
            lines.append(f"… and {len(candidates) - 40} more in `link-triage.json`.")
    else:
        lines.append("No lost station has an untried replacement candidate.")

    decisions = summary.get("decisions") or []
    if decisions:
        parts = [f"{summary['decisions_restored']} restored"]
        if summary.get("decisions_working"):
            parts.append(f"{summary['decisions_working']} working")
        parts.append(f"{summary['decisions_dropped']} dropped")
        decision_line = (f"- **Stations decided:** {summary['decisions_total']} — "
                         + ", ".join(parts))
        lines += [
            "",
            "## Recorded triage decisions",
            "",
            decision_line,
            "",
            "Kept in `playlists/checks/link-triage-decisions.json` so an accepted",
            "drop stays on record across later runs.",
            "",
            "| Station | Source | Decision | Detail |",
            "|---|---|---|---|",
        ]
        for row in decisions:
            lines.append(
                f"| {row.get('name', '')} | `{row.get('source', '')}` | "
                f"{row.get('decision', '')} | {row.get('decision_reason', '')} |")
    if retry:
        lines += render_retry_summary(summary, retry)
        lines += render_drop_log(summary, "###")
        lines += render_published_offline(retry)
    else:
        lines += render_drop_log(summary, "##")
    if prior_retry:
        lines += render_prior_retry_summary(summary, prior_retry)
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--report", default=DEFAULT_REPORT, help="scrape report JSON")
    parser.add_argument("--playlist", default=DEFAULT_PLAYLIST, help="published playlist to compare")
    parser.add_argument("--pool", action="append", default=None,
                        help="replacement candidate source (repeatable; default: archive and source copies)")
    parser.add_argument("--out-md", default=DEFAULT_OUT_MD, help="Markdown output ('-' for stdout)")
    parser.add_argument("--out-json", default=DEFAULT_OUT_JSON, help="JSON output ('-' for stdout)")
    parser.add_argument("--decisions", default=DEFAULT_DECISIONS,
                        help="committed decision ledger (default: playlists/checks/link-triage-decisions.json)")
    parser.add_argument("--retry-ledger", default="",
                        help="deep-retry ledger JSON (default: playlists/checks/link-retry-*.json matching the report run)")
    parser.add_argument("--prior-retry-ledger", default="",
                        help="historical retry ledger to render separately (its run ID may differ)")
    parser.add_argument("--quarantine", default="",
                        help="quarantine evidence JSON (default: checks/quarantine.json next to --report)")
    args = parser.parse_args(argv)

    report_path = Path(args.report)
    if not report_path.is_file():
        log(f"[triage] missing report: {report_path}")
        return 1
    report = json.loads(report_path.read_text(encoding="utf-8"))
    ledger = load_ledger(Path(args.decisions)) if args.decisions else {}
    decisions = decisions_from_ledger(ledger)
    quarantine_path = (Path(args.quarantine) if args.quarantine
                       else report_path.parent / "checks" / "quarantine.json")
    quarantine = (scraper.load_quarantine(quarantine_path, 7.0)
                  if quarantine_path.is_file() else {})
    summary = summarize(report, Path(args.playlist), args.pool or DEFAULT_POOL,
                        decisions=decisions, quarantine=quarantine)
    run_id = str(summary.get("run_id") or "")
    retry_data, retry_path = find_retry_ledger(run_id, ledger, args.retry_ledger)
    if args.retry_ledger and not retry_data:
        log(f"[triage] no retry ledger for run {run_id} at {args.retry_ledger}; "
            "retry summary skipped")
    retry_meta = {}
    meta = ledger.get("unverified_retry")
    if isinstance(meta, dict) and run_id and str(meta.get("run_id") or "") == run_id:
        retry_meta = meta
    retry = (build_retry_context(report, summary, retry_data, retry_path,
                                 retry_meta=retry_meta, quarantine=quarantine)
             if retry_data else {})
    prior_retry = {}
    if args.prior_retry_ledger:
        prior_path = Path(args.prior_retry_ledger)
        prior_data = load_retry_ledger(prior_path)
        if not prior_data:
            log(f"[triage] no valid prior retry ledger at {prior_path}")
            return 1
        prior_meta = {}
        prior_run = str((prior_data.get("summary") or {}).get("run_id") or "")
        if isinstance(meta, dict) and str(meta.get("run_id") or "") == prior_run:
            prior_meta = meta
        prior_retry = build_retry_context(report, summary, prior_data, str(prior_path),
                                          retry_meta=prior_meta, quarantine=quarantine)
        prior_retry["post_patch"] = prior_data.get("post_patch") or {}
        summary["prior_retry"] = prior_retry
    if report.get("post_patch"):
        summary["post_patch"] = report["post_patch"]
    markdown = render_markdown(summary, retry=retry, prior_retry=prior_retry)

    if args.out_md == "-":
        print(markdown)
    else:
        out_md = Path(args.out_md)
        out_md.parent.mkdir(parents=True, exist_ok=True)
        out_md.write_text(markdown, encoding="utf-8")
        log(f"[triage] wrote {out_md}")
    if args.out_json == "-":
        print(json.dumps(summary, indent=2))
    else:
        out_json = Path(args.out_json)
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        log(f"[triage] wrote {out_json}")
    log(f"[triage] dead={summary['dead_total']} unverified={summary['unverified_total']} "
        f"lost_stations={summary['dead_lost_stations']} "
        f"with_candidates={summary['dead_lost_stations_with_candidates']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
