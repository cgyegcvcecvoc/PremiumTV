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
CANDIDATE_LIMIT = 3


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


def load_decisions(path: Path) -> list[dict]:
    """Read the committed decision ledger for triaged lost stations."""
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    rows = data.get("decisions") if isinstance(data, dict) else data
    return [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []


def tested_ledger_urls(decisions) -> set[str]:
    """Return candidate and restored URLs already tested in the ledger."""
    tested: set[str] = set()
    for row in decisions or []:
        if not isinstance(row, dict):
            continue
        for candidate in row.get("candidates") or []:
            if isinstance(candidate, dict):
                url = str(candidate.get("url") or "").strip()
            else:
                url = str(candidate or "").strip()
            if url:
                tested.add(url)
        restored = str(row.get("restored_url") or "").strip()
        if restored:
            tested.add(restored)
    return tested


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
    tried.update(tested_ledger_urls(decisions))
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
        "dead_lost_stations_with_candidates": sum(1 for row in lost_rows
                                                   if row["candidates"]),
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


def render_markdown(summary: dict) -> str:
    lines = [
        "# Link triage",
        "",
        f"- **Run:** `{summary['run_id']}` — {summary['label']}",
        f"- **Started:** {summary['started_utc']}",
        f"- **Published playlist compared:** `{summary['published_playlist']}`",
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
    parser.add_argument("--quarantine", default="",
                        help="quarantine evidence JSON (default: checks/quarantine.json next to --report)")
    args = parser.parse_args(argv)

    report_path = Path(args.report)
    if not report_path.is_file():
        log(f"[triage] missing report: {report_path}")
        return 1
    report = json.loads(report_path.read_text(encoding="utf-8"))
    decisions = load_decisions(Path(args.decisions)) if args.decisions else []
    quarantine_path = (Path(args.quarantine) if args.quarantine
                       else report_path.parent / "checks" / "quarantine.json")
    quarantine = (scraper.load_quarantine(quarantine_path, 7.0)
                  if quarantine_path.is_file() else {})
    summary = summarize(report, Path(args.playlist), args.pool or DEFAULT_POOL,
                        decisions=decisions, quarantine=quarantine)
    markdown = render_markdown(summary)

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
