#!/usr/bin/env python3
"""Probe new lost-station candidates and update the decision ledger.

`scripts/triage_links.py` writes `LINK-TRIAGE.md` and its companion
`link-triage.json`. This script reads that JSON, finds candidate links whose
URL is not in `playlists/checks/link-triage-decisions.json` yet, deep-probes
them, and records the outcome in the ledger.

* A candidate that plays HLS segments is recorded with decision ``working``
  and its URL in ``restored_url``. Restore it to curated-channels.m3u and the
  published lists before calling it restored.
* A candidate that fails the deep probe is recorded with decision ``dropped``.
* Existing ledger rows and already-probed URLs are left alone, so the script
  can run again after every new triage report.

Transient failures (unreachable, blocked, checker error) are retried one by one
after the first parallel pass.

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
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import link_check  # noqa: E402
import scraper  # noqa: E402

DEFAULT_TRIAGE = "playlists/checks/link-triage.json"
DEFAULT_LEDGER = "playlists/checks/link-triage-decisions.json"
RETRY_STATUSES = {"unreachable", "blocked", "error"}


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


def _decision_reason(results: list[dict], working: bool) -> str:
    if working:
        return "Deep probe played HLS segments; ready to restore and publish."
    reasons = [str(item.get("reason") or item.get("status") or "failed")
               for item in results]
    return "Dropped: candidate failed deep probe (" + "; ".join(dict.fromkeys(reasons)) + ")."


def apply_results(ledger: dict, pending: list[dict], results: dict[str, dict],
                  run_id: str = "", now: str | None = None) -> dict:
    """Return a copy of ``ledger`` with the results for new candidates merged in."""
    updated = copy.deepcopy(ledger)
    entries = updated.setdefault("decisions", [])
    by_key = {str(entry.get("key") or ""): entry for entry in entries
              if isinstance(entry, dict)}
    stamp = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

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
        decision = "working" if working else "dropped"
        existing = by_key.get(key)
        if existing is not None:
            old_urls = {str(candidate.get("url") or "")
                        for candidate in existing.get("candidates") or []
                        if isinstance(candidate, dict)}
            existing.setdefault("candidates", [])
            existing["candidates"].extend(entry for entry in tested
                                         if entry["url"] not in old_urls)
            if working:
                if existing.get("decision") != "restored":
                    existing["decision"] = "working"
                    existing["restored_url"] = working[0]["url"]
                    existing["decision_reason"] = _decision_reason(tested, True)
            elif existing.get("decision") != "working":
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
            "decision_reason": _decision_reason(tested, bool(working)),
            "restored_url": working[0]["url"] if working else None,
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
                        help="probe and report, but do not write the ledger")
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
    updated = apply_results(ledger, pending, results,
                            run_id=str(summary.get("run_id") or ""))
    working = [entry for entry in updated["decisions"] if entry.get("decision") == "working"]
    log(f"[probe] recorded {len(pending)} station decision(s); "
        f"ledger totals: {updated['total_stations']} stations, "
        f"{updated['restored']} restored, {updated['working']} working, "
        f"{updated['dropped']} dropped")
    for entry in pending:
        row = entry["row"]
        tested = [results[url] for url in entry["urls"]]
        status = "working" if any(item.get("status") == "working" for item in tested) else "dropped"
        log(f"[probe] {status}: {row.get('name')}")
    if args.dry_run:
        log("[probe] dry run: ledger not written")
        return 0
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    log(f"[probe] wrote {ledger_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
