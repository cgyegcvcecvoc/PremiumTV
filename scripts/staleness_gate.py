#!/usr/bin/env python3
"""Refuse to publish when no verified scrape has landed in a long time.

The scheduled scrape publishes `playlists/PremiumTV.m3u` only after a link
check. If the pipeline itself is wedged - a red test in the offline suite, a
GitHub outage, or the schedule guard failing to fire - every scheduled run
fails before it writes a history entry, and nothing in the repository says so:
`STATUS.md`, `run-history.jsonl` and the badges all keep describing the last
run that worked.

This gate is the second, independent safety net. It runs in the scrape
workflow after the scraper and before the commit, and asks:

    "Is the newest successful checked run older than 36 hours?"

That newest run may be this run's own entry in the history: the scraper
appends it before the gate reads the history, and once it records a covering
status, exit code 0 and a completed check, it is real evidence that the
pipeline works today. A failed or unchecked run never counts, so a broken
current run falls back to older successful runs and cannot make itself look
healthy.

If the newest successful checked run is too old, the run does not publish. The
playlist, its categories and the guides stay at their committed version, the
run still commits its diagnostics, and an issue is opened (or commented on) so
a human sees the gap without reading a workflow log. Once a fresh, fully
checked run lands, its own entry proves the pipeline works and publishing
resumes.

Sub-commands (shared options come *before* the sub-command, like
`scripts/schedule_guard.py`):

    python scripts/staleness_gate.py check
    python scripts/staleness_gate.py notify

`check` exits 0 when publishing is allowed and 78 (`EX_CONFIG`) when the corpus
is stale. `notify` files or updates the tracking issue and exits 1 when it could
not do that, so a failure to report is never silent.

Only the Python standard library is used. The run-history reader and the GitHub
API client are reused from `scripts/schedule_guard.py` so the two safety nets
cannot disagree about what a successful run is.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schedule_guard as guard  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_HISTORY = ROOT / "playlists" / "run-history.jsonl"
DEFAULT_REPORT = ROOT / "playlists" / "report.json"
# Publishing is blocked once the newest successful checked run (this run's own
# checked entry included) is this old.
MAX_AGE_HOURS = 36
# EX_CONFIG from sysexits.h: "something was wrong with the configuration", which
# is exactly "the corpus this run would publish is too old to trust".
REFUSED = 78
ISSUE_TITLE = "Scrape publish blocked: no successful run in {hours} hours"

log = guard.log
# Rebound at module level so tests can patch one name.
gh_api = guard.gh_api


def current_run_id(report_path: Path = DEFAULT_REPORT) -> str:
    """The run this workflow is executing, named in the gate's decision."""
    try:
        data = json.loads(Path(report_path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    return str(data.get("run_id") or "") if isinstance(data, dict) else ""


def last_successful_run(history: Path = DEFAULT_HISTORY) -> tuple[dt.datetime, dict] | None:
    """Newest successful, checked run in the history, this run included.

    The current run is eligible on the same terms as any other entry: the
    scraper appends it before the gate runs, and a covering, checked, exit-0
    entry is evidence whether it is this run or an earlier one. Failed,
    unchecked and non-covering entries are filtered out here, so a bad current
    run cannot mask an older good one or pass as healthy.
    """
    best: tuple[dt.datetime, dict] | None = None
    for run in guard.load_run_history(Path(history)):
        if run.get("run_type") == guard.DEEP_CHECK_RUN_TYPE:
            # A deep check records itself in the same history file but does not
            # run this publish gate; it must not mask a stale scrape.
            continue
        if run.get("status") not in guard.COVERING_STATUSES:
            continue
        if run.get("exit_code", 1) != 0 or not run.get("checked"):
            continue
        started = guard.parse_iso(run.get("started_utc", ""))
        if started is None:
            continue
        if best is None or started > best[0]:
            best = (started, run)
    return best


def assess(history: Path = DEFAULT_HISTORY, report: Path = DEFAULT_REPORT,
           max_age_hours: int = MAX_AGE_HOURS,
           now: dt.datetime | None = None) -> dict:
    """Decide whether this run may publish, with the facts behind the answer."""
    now = now or dt.datetime.now(dt.timezone.utc)
    run_id = current_run_id(report)
    found = last_successful_run(history)
    if found is None:
        return {"ok": True, "age_hours": None, "run": None, "current_run_id": run_id,
                "now": now, "detail": "no successful checked run recorded yet; gate open"}
    started, run = found
    age_hours = (now - started).total_seconds() / 3600.0
    ok = age_hours < max_age_hours
    found_id = str(run.get("run_id", "?"))
    label = f"this run {found_id}" if run_id and found_id == run_id else f"last successful run {found_id}"
    detail = (f"{label} started "
              f"{started:%Y-%m-%dT%H:%MZ}, {age_hours:.1f}h ago "
              f"({'within' if ok else 'over'} the {max_age_hours}h limit)")
    return {"ok": ok, "age_hours": age_hours, "run": run, "started": started,
            "current_run_id": run_id, "now": now, "detail": detail}


def issue_title(max_age_hours: int) -> str:
    return ISSUE_TITLE.format(hours=max_age_hours)


def issue_body(result: dict, max_age_hours: int) -> str:
    run = result.get("run") or {}
    started = result.get("started")
    lines = [
        "The scheduled scrape is refusing to publish because its corpus is stale.",
        "",
        f"- Max age allowed: **{max_age_hours}h**",
        f"- Last successful checked run: `{run.get('run_id', '?')}` "
        f"({started:%Y-%m-%dT%H:%MZ}, {result['age_hours']:.1f}h ago)" if started else
        "- Last successful checked run: none recorded",
        f"- This run: `{result.get('current_run_id') or 'unknown'}`",
        "",
        "Nothing was published: the playlists, categories and guides keep the version "
        "already on `main`, and this run's diagnostics were committed.",
        "",
        "What to check:",
        "",
        "1. The last scheduled run of *Scrape playlists* - it usually fails in "
        "*Run offline scraper tests* before the scraper starts, which is why no "
        "history entry appears.",
        "2. The *Schedule guard* workflow - a scheduled guard that cannot dispatch "
        "exits 3 and says why in its job summary.",
        "3. Fix the cause. A fresh successful checked run then counts as its own "
        "evidence, so the next good scrape publishes again.",
        "",
        "Close this issue once a run publishes again.",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #
def cmd_check(args: argparse.Namespace) -> int:
    result = assess(Path(args.history), Path(args.report), args.max_age_hours, parse_now(args.now))
    log(f"[staleness] {result['detail']}")
    if result["ok"]:
        log("[staleness] publishing allowed")
        if args.summary_file:
            Path(args.summary_file).write_text(
                f"## Staleness gate\n\n- **Allowed:** {result['detail']}\n", encoding="utf-8")
        return 0
    log(f"[staleness] REFUSING to publish: the last verified run is older than {args.max_age_hours}h")
    log("[staleness] the playlists keep their committed version; diagnostics are still committed")
    if args.summary_file:
        Path(args.summary_file).write_text(
            "## Staleness gate\n\n"
            f"- **Publish blocked:** {result['detail']}\n"
            f"- **Limit:** {args.max_age_hours}h\n"
            "- The playlists, categories and guides keep their committed version this run.\n"
            "- An issue is filed (or updated) by the next step.\n",
            encoding="utf-8")
    return REFUSED


def cmd_notify(args: argparse.Namespace) -> int:
    result = assess(Path(args.history), Path(args.report), args.max_age_hours, parse_now(args.now))
    repo = args.repo or os.environ.get("GITHUB_REPOSITORY", "")
    token = args.token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if not repo or not token:
        log("[staleness] ERROR cannot file an issue: no repository/token available")
        return 1
    if result["ok"]:
        log(f"[staleness] gate open, no issue needed ({result['detail']})")
        return 0
    title = issue_title(args.max_age_hours)
    body = issue_body(result, args.max_age_hours)
    try:
        existing = gh_api(f"/repos/{repo}/issues?state=open&per_page=100", token)
        number = next((item.get("number") for item in existing
                       if isinstance(item, dict) and item.get("title") == title), None) \
            if isinstance(existing, list) else None
        if number:
            gh_api(f"/repos/{repo}/issues/{number}/comments", token, method="POST",
                   payload={"body": body})
            log(f"[staleness] commented on open issue #{number} ({title})")
        else:
            created = gh_api(f"/repos/{repo}/issues", token, method="POST",
                             payload={"title": title, "body": body})
            log(f"[staleness] opened issue #{created.get('number', '?')} ({title})")
    except urllib.error.HTTPError as exc:
        detail = guard.http_error_detail(exc)
        log(f"[staleness] ERROR filing issue: HTTP {exc.code} {detail}")
        return 1
    except (urllib.error.URLError, OSError, ValueError) as exc:
        log(f"[staleness] ERROR filing issue: {exc}")
        return 1
    return 0


def parse_now(text: str) -> dt.datetime | None:
    moment = guard.parse_iso(text) if text else None
    return moment


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--history", default=str(DEFAULT_HISTORY), help="run-history.jsonl to read")
    ap.add_argument("--report", default=str(DEFAULT_REPORT),
                    help="this run's report.json (its run_id names the current run in the decision)")
    ap.add_argument("--max-age-hours", type=int, default=MAX_AGE_HOURS,
                    help="block publishing when the last successful run is older than this")
    ap.add_argument("--repo", default="", help="owner/repo (default: $GITHUB_REPOSITORY)")
    ap.add_argument("--token", default="", help="API token (default: $GITHUB_TOKEN)")
    ap.add_argument("--summary-file", default=os.environ.get("GITHUB_STEP_SUMMARY", ""),
                    help="write the markdown report here")
    ap.add_argument("--now", default="", help="ISO instant to evaluate at (tests)")
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="exit 0 when publishing is allowed, 78 when stale")
    sub.add_parser("notify", help="file or update the tracking issue for a stale corpus")
    args = ap.parse_args(argv)
    return {"check": cmd_check, "notify": cmd_notify}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
