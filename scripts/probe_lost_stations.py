#!/usr/bin/env python3
"""Probe new lost-station candidates and restore or drop them.

`scripts/triage_links.py` writes `LINK-TRIAGE.md` and its companion
`link-triage.json`. This script reads that JSON, finds candidate links whose
URL is not in `playlists/checks/link-triage-decisions.json` yet, deep-probes
them, restores the ones that play, and records the result in the ledger.

A working candidate is:
* added to `playlists/sources/curated-channels.m3u`;
* removed from active quarantine entries;
* published in `playlists/PremiumTV.m3u`, its country playlist, the category
  slices and the A&E playlist when it belongs there;
* recorded in the ledger as ``restored``.

Derived data is refreshed with `build_categories.py`, `build_site_data.py`,
`triage_links.py` and `verify_playlists.py --require-shelf`. A failed candidate
is recorded as ``dropped``.

Existing ledger rows and already-probed URLs are left alone, so the script can
run again after every new triage report. Transient failures (unreachable,
blocked, checker error) are retried one by one after the first parallel pass.

    python3 scripts/probe_lost_stations.py
    python3 scripts/probe_lost_stations.py --dry-run
    python3 scripts/probe_lost_stations.py --triage playlists/checks/LINK-TRIAGE.md
    python3 scripts/probe_lost_stations.py --workers 12 --timeout 12 --retries 2
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import copy
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import categorize  # noqa: E402
import link_check  # noqa: E402
import rebuild_playlists  # noqa: E402
import scraper  # noqa: E402

DEFAULT_TRIAGE = "playlists/checks/link-triage.json"
DEFAULT_LEDGER = "playlists/checks/link-triage-decisions.json"
RETRY_STATUSES = {"unreachable", "blocked", "error"}
RESTORED_REASON = ("Deep probe played HLS segments; restored to "
                   "curated-channels.m3u and published.")


def log(msg: str) -> None:
    print(msg, flush=True)


def resolve_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def resolve_triage_json(value: str) -> Path:
    """Find the JSON data behind LINK-TRIAGE.md when a Markdown path is given."""
    path = resolve_path(value)
    if path.suffix.lower() != ".md":
        return path
    for candidate in (path.with_suffix(".json"),
                      path.with_name(path.stem.lower() + ".json")):
        if candidate.is_file():
            return candidate
    return path.with_suffix(".json")


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def existing_urls_by_key(ledger: dict) -> dict[str, set[str]]:
    known: dict[str, set[str]] = {}
    for entry in ledger.get("decisions") or []:
        if not isinstance(entry, dict):
            continue
        key = str(entry.get("key") or "")
        urls = {str(candidate.get("url") or "")
                for candidate in entry.get("candidates") or []
                if isinstance(candidate, dict)}
        known.setdefault(key, set()).update(url for url in urls if url)
        restored = str(entry.get("restored_url") or "").strip()
        if restored:
            known[key].add(restored)
    return known


def find_pending(summary: dict, ledger: dict) -> list[dict]:
    """Return lost-station rows with candidate URLs not probed in the ledger."""
    known = existing_urls_by_key(ledger)
    pending = []
    for row in summary.get("lost_stations") or []:
        candidates = [str(url).strip() for url in row.get("candidates") or [] if str(url).strip()]
        if not candidates:
            continue
        key = str(row.get("key") or "")
        new_urls = []
        for url in candidates:
            if url not in known.get(key, set()) and url not in new_urls:
                new_urls.append(url)
        if new_urls:
            pending.append({"row": row, "urls": new_urls})
    return pending


def default_probe(channel, timeout: float, retries: int, limiter) -> dict:
    return link_check.verify_link(channel, timeout, retries, deep=True,
                                  host_limiter=limiter)


def _probe_one(url: str, row: dict, probe_fn, timeout: float, retries: int,
               limiter, result_log) -> dict:
    channel = scraper.Channel(name=str(row.get("name") or ""), url=url,
                              source="triage", attrs={})
    try:
        result = probe_fn(channel, timeout, retries, limiter)
    except Exception as exc:  # noqa: BLE001 - one bad probe must not stop the run
        result = {"status": "error", "reason": f"{type(exc).__name__}: {exc}"}
    result = dict(result or {})
    result_log(str(result.get("status") or "unchecked"),
               str(result.get("reason") or ""), url)
    return result


def probe_candidates(pending: list[dict], probe_fn=None, workers: int = 12,
                     per_host: int = 4, timeout: float = 12.0, retries: int = 2,
                     retry_delay: float = 1.2, retry_transient: bool = True,
                     logger=log) -> dict[str, dict]:
    """Deep-probe every unique URL in ``pending``; returns url -> result."""
    probe_fn = probe_fn or default_probe
    unique: dict[str, dict] = {}
    for item in pending:
        for url in item["urls"]:
            unique.setdefault(url, item["row"])
    results: dict[str, dict] = {}
    limiter = scraper.HostLimiter(max(1, per_host))

    def record(status: str, reason: str, url: str) -> None:
        logger(f"[probe] {status} | {reason[:90]} | {url[:120]}")

    with cf.ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = {
            pool.submit(_probe_one, url, row, probe_fn, timeout, retries,
                        limiter, record): url
            for url, row in unique.items()
        }
        for future in cf.as_completed(futures):
            url = futures[future]
            results[url] = future.result()

    if retry_transient:
        retry_urls = [url for url, result in results.items()
                      if result.get("status") in RETRY_STATUSES]
        if retry_urls:
            logger(f"[probe] retrying {len(retry_urls)} transient result(s) one by one")
            slow_limiter = scraper.HostLimiter(1)
            for url in retry_urls:
                if retry_delay > 0:
                    time.sleep(retry_delay)
                results[url] = _probe_one(url, unique[url], probe_fn, timeout,
                                          retries, slow_limiter, record)
    return results


# --------------------------------------------------------------------------- #
# Restoring a working candidate
# --------------------------------------------------------------------------- #
def _now_strings() -> tuple[str, str]:
    now = dt.datetime.now(dt.timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        local = now.astimezone(ZoneInfo("America/New_York"))
    except Exception:  # noqa: BLE001
        local = now
    return now.strftime("%Y-%m-%d %H:%M UTC"), local.strftime("%Y-%m-%d %I:%M %p %Z")


def _stamp_from_text(text: str) -> tuple[str, str] | None:
    match = re.search(r"(\d{4}-\d\d-\d\d \d\d:\d\d UTC) \(([^)]+)\)", text or "")
    if not match:
        return None
    return match.group(1), match.group(2)


def _clone_channel(channel, url: str | None = None):
    return scraper.Channel(
        channel.name,
        channel.url if url is None else url,
        channel.source,
        dict(channel.attrs),
        list(channel.extra),
        "alive",
        "",
        list(getattr(channel, "source_aliases", []) or []),
    )


def find_channel_metadata(root: Path, row: dict, working_url: str):
    """Find the best channel metadata for a restored candidate URL."""
    key = str(row.get("key") or categorize.channel_key(
        str(row.get("name") or ""), str(row.get("country") or "")))
    pools = []
    all_path = root / "playlists" / "PremiumTV_all.m3u"
    if all_path.is_file():
        pools.append(all_path)
    sources_dir = root / "playlists" / "sources"
    if sources_dir.is_dir():
        pools.extend(sorted(sources_dir.glob("*.m3u")))

    key_match = None
    for path in pools:
        try:
            channels, _ = scraper.parse_m3u(path.read_text(encoding="utf-8", errors="replace"),
                                            path.name)
        except (OSError, ValueError):
            continue
        for channel in channels:
            if channel.url == working_url:
                return _clone_channel(channel, working_url)
            if key_match is None and categorize.channel_key(channel.name, channel.country) == key:
                key_match = channel
    if key_match is not None:
        return _clone_channel(key_match, working_url)

    # Fallback: build an entry from the triage row and the last report's group.
    group = "Other"
    report_path = root / "playlists" / "report.json"
    if report_path.is_file():
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            report = {}
        for entry in report.get("dead") or []:
            if not isinstance(entry, dict):
                continue
            if (entry.get("url") == row.get("dead_url")
                    or (entry.get("name") == row.get("name")
                        and entry.get("country") == row.get("country"))):
                group = str(entry.get("group") or group)
                break
    attrs = {
        "tvg-country": str(row.get("country") or ""),
        "group-title": group,
        "tvg-name": str(row.get("name") or ""),
    }
    return scraper.Channel(str(row.get("name") or ""), working_url,
                           "curated-channels", attrs)


def add_to_curated_source(root: Path, channel) -> bool:
    path = root / "playlists" / "sources" / "curated-channels.m3u"
    if path.is_file():
        text = path.read_text(encoding="utf-8")
    else:
        text = ("#EXTM3U\n"
                "# Curated channels added by hand where the open-web lists carried a single working feed.\n")
    if channel.url in {line.strip() for line in text.splitlines()}:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip("\n") + "\n" + channel.to_m3u() + "\n", encoding="utf-8")
    return True


def clear_quarantine(root: Path, urls: set[str]) -> list[str]:
    path = root / "playlists" / "checks" / "quarantine.json"
    if not path.is_file() or not urls:
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    entries = data.get("entries")
    if not isinstance(entries, dict):
        return []
    wanted = set(urls)
    wanted_normalized = {urllib.parse.unquote(url) for url in urls}
    removed = [url for url in entries
               if url in wanted or urllib.parse.unquote(url) in wanted_normalized]
    for url in removed:
        entries.pop(url, None)
    if removed:
        data["count"] = len(entries)
        data["updated_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        path.write_text(json.dumps(data, indent=2, ensure_ascii=True) + "\n",
                        encoding="utf-8")
    return removed


def assert_header_count(path: Path, pattern: str, label: str) -> int:
    """Check a written playlist's header count against its parsed channels."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    header = lines[1] if len(lines) > 1 else ""
    match = re.search(pattern, header)
    channels, _ = scraper.parse_m3u(text, path.name)
    # The sanctioned end-of-support notice is a message, not a channel: the
    # legacy USA feed carries it, and its count must stay out of the header.
    real_channels = [channel for channel in channels
                     if not categorize.is_app_notice(channel)]
    if not match:
        raise RuntimeError(f"{label} header has no channel count: {path}")
    stated = int(match.group(1))
    if stated != len(real_channels):
        raise RuntimeError(
            f"{label} header says {stated} channels, but {path} holds "
            f"{len(real_channels)} channels")
    return stated


def _country_playlist_path(root: Path, country: str) -> Path:
    if country == "USA":
        legacy = root / "playlists" / "countries" / "USA.m3u"
        try:
            import legacy_sunset
            if legacy_sunset.is_frozen(legacy):
                return root / "playlists" / "live" / "USA.m3u"
        except Exception:  # noqa: BLE001
            pass
        return legacy
    return root / "playlists" / "countries" / scraper.country_filename(country)


def restore_working_candidates(pending: list[dict], results: dict[str, dict],
                               root: Path = ROOT, run_generators: bool = True,
                               logger=log) -> dict[str, str]:
    """Publish every working candidate and return key -> restored URL."""
    additions = []
    working_urls: set[str] = set()
    for item in pending:
        row = item["row"]
        urls = [url for url in item["urls"]
                if (results.get(url) or {}).get("status") == "working"]
        if not urls:
            continue
        working_urls.update(urls)
        url = urls[0]
        additions.append((row, find_channel_metadata(root, row, url)))
    if not additions:
        return {}

    restored: dict[str, str] = {}
    channels_to_add = []
    for row, channel in additions:
        add_to_curated_source(root, channel)
        channels_to_add.append(channel)
        restored[str(row.get("key") or "")] = channel.url
    removed_quarantine = clear_quarantine(root, working_urls)
    if removed_quarantine:
        logger(f"[probe] cleared {len(removed_quarantine)} quarantine entry(ies)")

    # Main playlist and category slices.
    pub_path = root / "playlists" / "PremiumTV.m3u"
    if pub_path.is_file():
        pub_text = pub_path.read_text(encoding="utf-8")
        lines = pub_text.splitlines()
        header = lines[0] if lines else "#EXTM3U"
        old_title = lines[1] if len(lines) > 1 else ""
        published, _ = scraper.parse_m3u(pub_text, "PremiumTV.m3u")
        existing = {channel.url for channel in published}
        added = [_clone_channel(channel) for channel in channels_to_add
                 if channel.url not in existing]
        combined = published + added
        categorize.fold_singleton_groups(combined)
        ordered = categorize.order_channels(combined)
        utc_s, local_s = _now_strings()
        groups = len(categorize.category_counts(ordered))
        title = (f"# {len(ordered)} channels - categories rebuilt {utc_s} ({local_s}) "
                 f"- lost-station probe restore - {groups} groups")
        pub_path.write_text("\n".join([header, title,
                                       *[channel.to_m3u() for channel in ordered]]) + "\n",
                            encoding="utf-8")
        assert_header_count(pub_path, r"# (\d+) channels", "PremiumTV.m3u")

        categories_dir = root / "playlists" / "categories"
        if categories_dir.is_dir():
            category_stamp = None
            for sample in sorted(categories_dir.glob("*.m3u")):
                try:
                    category_stamp = _stamp_from_text(
                        sample.read_text(encoding="utf-8").splitlines()[1])
                except (OSError, IndexError):
                    category_stamp = None
                if category_stamp:
                    break
            category_stamp = category_stamp or _stamp_from_text(old_title) or (utc_s, local_s)
            rebuild_playlists.write_category_playlists(
                ordered, header, categories_dir, None,
                category_stamp[0], category_stamp[1])
        total_published = len(ordered)
    else:
        total_published = len(channels_to_add)

    # Country playlists and their README counts.
    by_country: dict[str, list] = {}
    for channel in channels_to_add:
        by_country.setdefault(channel.country or "International", []).append(channel)
    country_counts: dict[str, int] = {}
    for country, new_channels in by_country.items():
        path = _country_playlist_path(root, country)
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()
            parsed_channels, _ = scraper.parse_m3u(text, path.name)
            notices = [channel for channel in parsed_channels
                       if categorize.is_app_notice(channel)]
            old_channels = [channel for channel in parsed_channels
                            if not categorize.is_app_notice(channel)]
            have = {channel.url for channel in old_channels}
            combined = old_channels + [_clone_channel(channel) for channel in new_channels
                                       if channel.url not in have]
            categorize.fold_singleton_groups(combined)
            ordered_country = categorize.order_channels(combined)
            title_line = lines[1] if len(lines) > 1 else f"# {country} working channels"
            title_line = re.sub(r"working channels \(\d+\)",
                                f"working channels ({len(ordered_country)})", title_line)
            path.write_text("\n".join([lines[0] if lines else "#EXTM3U", title_line,
                                       *[channel.to_m3u() for channel in notices],
                                       *[channel.to_m3u() for channel in ordered_country]]) + "\n",
                            encoding="utf-8")
            assert_header_count(path, r"working channels \((\d+)\)", path.name)
            country_counts[country] = len(ordered_country)
        else:
            logger(f"[probe] country playlist missing for {country}; skipped country update")
            continue

    readme = root / "playlists" / "countries" / "README.md"
    if readme.is_file() and country_counts:
        text = readme.read_text(encoding="utf-8")
        text = re.sub(r"Total confirmed working channels: \*\*\d+\*\*",
                      f"Total confirmed working channels: **{total_published}**", text, count=1)
        for country, count in country_counts.items():
            text = re.sub(rf"\| {re.escape(country)} \| \d+ \|",
                          f"| {country} | {count} |", text, count=1)
        readme.write_text(text, encoding="utf-8")

    if "USA" in country_counts:
        try:
            import legacy_sunset
            result = legacy_sunset.apply(root=root)
            if not result.get("ok"):
                logger(f"[probe] legacy_sunset apply reported problems: {result.get('problems')}")
        except Exception as exc:  # noqa: BLE001
            logger(f"[probe] legacy_sunset apply failed: {exc}")

    # A&E playlist, when a restored channel belongs there.
    ae_path = root / "playlists" / "AE_Channels.m3u"
    ae_new = [channel for channel in channels_to_add if scraper.is_ae_channel(channel)]
    if ae_path.is_file() and ae_new:
        text = ae_path.read_text(encoding="utf-8")
        lines = text.splitlines()
        parsed_channels, _ = scraper.parse_m3u(text, ae_path.name)
        notices = [channel for channel in parsed_channels
                   if categorize.is_app_notice(channel)]
        old_channels = [channel for channel in parsed_channels
                        if not categorize.is_app_notice(channel)]
        have = {channel.url for channel in old_channels}
        combined = old_channels + [_clone_channel(channel) for channel in ae_new
                                   if channel.url not in have]
        categorize.fold_singleton_groups(combined)
        ordered_ae = categorize.order_channels(combined)
        title_line = lines[1] if len(lines) > 1 else "# A&E and A+E Networks working channels"
        title_line = re.sub(r"working channels \(\d+\)",
                            f"working channels ({len(ordered_ae)})", title_line)
        ae_path.write_text("\n".join([lines[0] if lines else "#EXTM3U", title_line,
                                      *[channel.to_m3u() for channel in notices],
                                      *[channel.to_m3u() for channel in ordered_ae]]) + "\n",
                           encoding="utf-8")
        assert_header_count(ae_path, r"working channels \((\d+)\)", ae_path.name)

    # Update the archive catalogue where it carried the station's dead URL.
    all_path = root / "playlists" / "PremiumTV_all.m3u"
    if all_path.is_file():
        all_text = all_path.read_text(encoding="utf-8")
        changed_all = False
        for row, channel in additions:
            if channel.url in all_text:
                continue
            dead_url = str(row.get("dead_url") or "").strip()
            if dead_url and all_text.count(dead_url) == 1:
                all_text = all_text.replace(dead_url, channel.url)
                changed_all = True
            else:
                lines = all_text.splitlines()
                if lines and not all_text.endswith("\n"):
                    all_text += "\n"
                all_text += channel.to_m3u() + "\n"
                changed_all = True
        if changed_all:
            all_path.write_text(all_text, encoding="utf-8")

    if run_generators:
        try:
            import build_categories
            import build_site_data
            import triage_links
            import verify_playlists
            for module, args in ((build_categories, []),
                                 (build_site_data, []),
                                 (triage_links, []),
                                 (verify_playlists, ["--require-shelf"])):
                code = module.main(args)
                if code not in (0, None):
                    raise RuntimeError(f"{module.__name__} failed with exit code {code}")
            if "USA" in country_counts:
                import build_local_channels
                code = build_local_channels.main([])
                if code not in (0, None):
                    raise RuntimeError(f"build_local_channels failed with exit code {code}")
        except Exception as exc:  # noqa: BLE001
            logger(f"[probe] derived-data refresh failed: {exc}")
            raise

    logger(f"[probe] restored {len(restored)} station(s): "
           + ", ".join(channel.name for _, channel in additions))
    return restored


def _decision_reason(results: list[dict], working: bool, restored: bool = False) -> str:
    if restored:
        return RESTORED_REASON
    if working:
        return "Deep probe played HLS segments; ready to restore and publish."
    reasons = [str(item.get("reason") or item.get("status") or "failed")
               for item in results]
    return "Dropped: candidate failed deep probe (" + "; ".join(dict.fromkeys(reasons)) + ")."


def apply_results(ledger: dict, pending: list[dict], results: dict[str, dict],
                  run_id: str = "", now: str | None = None,
                  restored: dict[str, str] | None = None) -> dict:
    """Return a copy of ``ledger`` with the results for new candidates merged in."""
    updated = copy.deepcopy(ledger)
    entries = updated.setdefault("decisions", [])
    by_key = {str(entry.get("key") or ""): entry for entry in entries
              if isinstance(entry, dict)}
    stamp = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    restored = restored or {}

    for item in pending:
        row = item["row"]
        key = str(row.get("key") or "")
        tested = []
        for url in item["urls"]:
            result = results.get(url) or {}
            tested.append({
                "url": url,
                "status": str(result.get("status") or "unchecked"),
                "reason": str(result.get("reason") or ""),
            })
        working = [entry for entry in tested if entry["status"] == "working"]
        restored_url = restored.get(key)
        decision = "restored" if restored_url else ("working" if working else "dropped")
        existing = by_key.get(key)
        if existing is not None:
            old_urls = {str(candidate.get("url") or "")
                        for candidate in existing.get("candidates") or []
                        if isinstance(candidate, dict)}
            existing.setdefault("candidates", [])
            existing["candidates"].extend(entry for entry in tested
                                         if entry["url"] not in old_urls)
            if existing.get("decision") == "restored" and not restored_url:
                pass
            elif restored_url:
                existing["decision"] = "restored"
                existing["restored_url"] = restored_url
                existing["decision_reason"] = _decision_reason(tested, True, restored=True)
            elif working:
                existing["decision"] = "working"
                existing["restored_url"] = working[0]["url"]
                existing["decision_reason"] = _decision_reason(tested, True)
            elif existing.get("decision") == "working":
                pass
            else:
                existing["decision"] = "dropped"
                existing["decision_reason"] = _decision_reason(tested, False)
            if run_id:
                existing["last_triaged_run_id"] = run_id
            continue

        new_entry = {
            "key": key,
            "name": str(row.get("name") or ""),
            "country": str(row.get("country") or ""),
            "source": str(row.get("source") or ""),
            "dead_reason": str(row.get("reason") or ""),
            "dead_url": str(row.get("url") or ""),
            "triage_run_id": run_id,
            "also_in_run_id": None,
            "candidates": tested,
            "decision": decision,
            "decision_reason": _decision_reason(tested, bool(working),
                                                restored=bool(restored_url)),
            "restored_url": restored_url or (working[0]["url"] if working else None),
        }
        entries.append(new_entry)
        by_key[key] = new_entry

    updated["total_stations"] = len(entries)
    updated["restored"] = sum(1 for entry in entries if entry.get("decision") == "restored")
    updated["working"] = sum(1 for entry in entries if entry.get("decision") == "working")
    updated["dropped"] = sum(1 for entry in entries if entry.get("decision") == "dropped")
    updated["updated_utc"] = stamp
    return updated


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--triage", default=DEFAULT_TRIAGE,
                        help="link-triage.json (or LINK-TRIAGE.md next to it)")
    parser.add_argument("--ledger", default=DEFAULT_LEDGER,
                        help="decision ledger JSON to update")
    parser.add_argument("--workers", type=int, default=12, help="parallel probe workers")
    parser.add_argument("--per-host", type=int, default=4, help="parallel probes per host")
    parser.add_argument("--timeout", type=float, default=12.0, help="probe timeout in seconds")
    parser.add_argument("--retries", type=int, default=2, help="retries per probe")
    parser.add_argument("--retry-delay", type=float, default=1.2,
                        help="delay before each sequential transient retry")
    parser.add_argument("--no-retry", action="store_true",
                        help="skip the sequential retry of transient failures")
    parser.add_argument("--dry-run", action="store_true",
                        help="probe and report, but do not restore or write the ledger")
    args = parser.parse_args(argv)

    triage_path = resolve_triage_json(args.triage)
    if not triage_path.is_file():
        log(f"[probe] missing triage JSON: {triage_path}")
        return 1
    try:
        summary = load_json(triage_path)
    except (OSError, ValueError) as exc:
        log(f"[probe] cannot read triage JSON {triage_path}: {exc}")
        return 1
    ledger_path = resolve_path(args.ledger)
    ledger = load_json(ledger_path) if ledger_path.is_file() else {
        "decisions": [], "total_stations": 0, "restored": 0, "working": 0, "dropped": 0,
    }
    pending = find_pending(summary, ledger)
    if not pending:
        log("[probe] no new lost-station candidate links; ledger is up to date")
        return 0
    urls = sum(len(item["urls"]) for item in pending)
    log(f"[probe] {len(pending)} station(s), {urls} new candidate URL(s) from {summary.get('run_id') or triage_path.name}")

    results = probe_candidates(
        pending, workers=args.workers, per_host=args.per_host,
        timeout=args.timeout, retries=args.retries,
        retry_delay=args.retry_delay, retry_transient=not args.no_retry,
    )
    restored_map: dict[str, str] = {}
    if not args.dry_run:
        try:
            restored_map = restore_working_candidates(pending, results)
        except Exception as exc:  # noqa: BLE001
            log(f"[probe] restore failed: {exc}")
            return 1
    updated = apply_results(ledger, pending, results,
                            run_id=str(summary.get("run_id") or ""),
                            restored=restored_map)
    log(f"[probe] recorded {len(pending)} station decision(s); "
        f"ledger totals: {updated['total_stations']} stations, "
        f"{updated['restored']} restored, {updated['working']} working, "
        f"{updated['dropped']} dropped")
    for entry in pending:
        row = entry["row"]
        tested = [results[url] for url in entry["urls"]]
        key = str(row.get("key") or "")
        if key in restored_map:
            status = "restored"
        else:
            status = "working" if any(item.get("status") == "working" for item in tested) else "dropped"
        log(f"[probe] {status}: {row.get('name')}")
    if args.dry_run:
        log("[probe] dry run: no playlists or ledger written")
        return 0
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    log(f"[probe] wrote {ledger_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
