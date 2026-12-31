#!/usr/bin/env python3
"""File viewer channel reports that are waiting in the report service queue.

The report service (``report/worker.js``) normally creates the GitHub issue
itself with the repository secret ``GITHUB_TOKEN``. When that secret is not
set, it stores each report in its D1 queue instead of rejecting it. This job
runs every ten minutes from ``.github/workflows/channel-report-file.yml`` and
turns each queued report into the same labelled issue using the workflow's
built-in token:

1. reads ``GET /queue`` from the report service;
2. reads the open and recent channel-report issues for the repository;
3. skips a feed that already has an open issue, and a closed issue that was
   fixed within ``--reopen-days``;
4. otherwise creates one issue with the title, body and hidden block the
   service rendered, so ``scripts/report_intake.py`` reads it unchanged.

    python scripts/report_queue.py                # report only (no writes)
    python scripts/report_queue.py --apply        # create the missing issues
    python scripts/report_queue.py --apply --json-out report-queue.json

``GITHUB_TOKEN`` (or ``GH_TOKEN``) is required for the API; in Actions the
built-in token is enough. ``REPORT_QUEUE_URL`` overrides the queue endpoint.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report_intake  # noqa: E402

DEFAULT_QUEUE = "https://premiumtv-reports-ceecjc.freebuff.site/queue"
DEFAULT_REPO = report_intake.DEFAULT_REPO
ISSUE_LABEL = report_intake.REPORT_LABEL
REOPEN_DAYS = 30


def log(message: str) -> None:
    print(message, flush=True)


def fetch_queue(url: str, timeout: float = 20.0) -> list[dict]:
    """Read every queued report page; duplicate fingerprints are collapsed."""
    cleaned: list[dict] = []
    seen: set[str] = set()
    offset = 0
    for _ in range(25):
        separator = "&" if "?" in url else "?"
        request = urllib.request.Request(
            f"{url}{separator}limit=200&offset={offset}",
            headers={
                "Accept": "application/json",
                "User-Agent": "PremiumTV-Report-Filer/1.0",
            },
        )
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8", "replace") or "{}")
        if not isinstance(payload, dict) or payload.get("ok") is not True:
            raise ValueError("the report queue did not answer ok")
        reports = payload.get("reports")
        if not isinstance(reports, list):
            raise ValueError("the report queue has no reports list")
        raw_count = 0
        for item in reports:
            raw_count += 1
            if not isinstance(item, dict):
                continue
            fingerprint = str(item.get("fingerprint") or "").strip()
            title = str(item.get("title") or "").strip()
            body = str(item.get("body") or "").strip()
            if not fingerprint or not title or not body or fingerprint in seen:
                continue
            seen.add(fingerprint)
            cleaned.append({
                "fingerprint": fingerprint,
                "title": title,
                "body": body,
                "channel": str(item.get("channel") or ""),
                "url": str(item.get("url") or ""),
                "sightings": int(item.get("sightings") or 1),
                "lastSeen": str(item.get("lastSeen") or ""),
            })
        has_more = payload.get("hasMore")
        if not isinstance(has_more, bool):
            total = payload.get("total")
            has_more = isinstance(total, int) and offset + raw_count < total
        if not has_more or raw_count == 0:
            break
        offset += raw_count
    return cleaned


def marker_for(fingerprint: str) -> str:
    return f"<!-- premiumtv-fingerprint:{fingerprint} -->"


def issue_has_fingerprint(issue: dict, fingerprint: str) -> bool:
    body = str(issue.get("body") or "")
    return marker_for(fingerprint) in body or f'"fingerprint":"{fingerprint}"' in body


def matching_issue(issues: list[dict], fingerprint: str) -> dict | None:
    for issue in issues:
        if isinstance(issue, dict) and "pull_request" not in issue and issue_has_fingerprint(issue, fingerprint):
            return issue
    return None


def parse_time(value: str) -> datetime | None:
    raw = str(value or "").strip()
    if not raw:
        return None
    try:
        return datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return None


def classify(report: dict, issues: list[dict], now: datetime, reopen_days: int = REOPEN_DAYS) -> tuple[str, dict | None, str]:
    """Decide what to do with one queued report.

    Returns ``(action, issue, reason)`` where action is ``create``,
    ``duplicate`` (an open issue already tracks the feed) or ``resolved``
    (closed by the fix inside the reopen window).
    """
    issue = matching_issue(issues, report["fingerprint"])
    if issue is None:
        return "create", None, "no matching issue yet"
    number = int(issue.get("number") or 0)
    state = str(issue.get("state") or "").lower()
    if state == "open":
        return "duplicate", issue, f"an open issue already covers this feed (#{number})"
    closed_at = parse_time(issue.get("closed_at"))
    # Compare the report's own last sighting with the closure, not the time
    # this job happens to run. A row that sat in the queue through a fix (or
    # was closed after the report) must never file a second issue just because
    # the calendar moved past the reopen window.
    reported_at = parse_time(report.get("lastSeen") or report.get("reportedAt") or "") or now
    if closed_at is not None and closed_at.tzinfo is not None and reported_at.tzinfo is not None:
        age = (reported_at - closed_at).total_seconds()
        if age < reopen_days * 86400:
            return "resolved", issue, f"closed by the fix within {reopen_days} days (#{number})"
    return "create", issue, f"previous issue #{number} is older than {reopen_days} days"


def list_report_issues(repo: str, limit: int = 500) -> tuple[bool, list | dict | None]:
    """All labelled or titled report issues, open and closed, newest first."""
    per_page = 100
    capped = max(1, min(limit, 500))
    pages = max(1, (capped + per_page - 1) // per_page)
    merged: dict[int, dict] = {}
    for page in range(1, pages + 1):
        ok, payload = report_intake.api(
            "GET",
            f"/repos/{repo}/issues?labels={ISSUE_LABEL}&state=all&per_page={per_page}&page={page}&sort=created&direction=desc",
            repo=repo,
        )
        if not ok or not isinstance(payload, list):
            return False, payload if payload is not None else {"message": "GitHub refused the issue list"}
        if not payload:
            break
        for issue in payload:
            if isinstance(issue, dict) and "pull_request" not in issue:
                number = int(issue.get("number") or 0)
                if number:
                    merged.setdefault(number, issue)
        if len(payload) < per_page:
            break

    # A first report on a fresh repository may have been filed unlabelled.
    # Search titles too so a queued report cannot open a second issue for it.
    query = urllib.parse.quote(f'repo:{repo} is:issue in:title "[Channel report]"')
    for page in range(1, pages + 1):
        ok, found = report_intake.api(
            "GET",
            f"/search/issues?q={query}&per_page={per_page}&page={page}",
            repo=repo,
        )
        if not ok or not isinstance(found, dict):
            log(f"Could not search report titles: {found}")
            break
        items = found.get("items")
        if not isinstance(items, list):
            break
        for issue in items:
            if isinstance(issue, dict) and "pull_request" not in issue:
                number = int(issue.get("number") or 0)
                if number and number not in merged:
                    merged[number] = issue
        if len(items) < per_page:
            break

    return True, sorted(merged.values(), key=lambda issue: int(issue.get("number") or 0), reverse=True)


def create_issue(repo: str, report: dict) -> tuple[bool, dict | list | None]:
    """Create one labelled issue from a queued report."""
    body = {"title": report["title"], "body": report["body"], "labels": [ISSUE_LABEL]}
    ok, payload = report_intake.api("POST", f"/repos/{repo}/issues", body, repo=repo)
    if not ok and isinstance(payload, dict) and "label" in str(payload.get("message") or "").lower():
        # A fresh repository may not have the label yet; create it and retry
        # WITH the label so the intake and the next run's dedupe can see it.
        report_intake.ensure_label(repo, ISSUE_LABEL)
        ok, payload = report_intake.api("POST", f"/repos/{repo}/issues", body, repo=repo)
    if not ok:
        return False, payload
    # Some repositories silently drop an unknown label instead of answering 422.
    labels = payload.get("labels") if isinstance(payload, dict) else None
    if isinstance(payload, dict) and isinstance(labels, list) and not labels:
        number = int(payload.get("number") or 0)
        report_intake.ensure_label(repo, ISSUE_LABEL)
        report_intake.add_label(repo, number, ISSUE_LABEL)
    return True, payload


def empty_summary() -> dict:
    return {"queued": 0, "created": 0, "duplicates": 0, "resolved": 0, "errors": 0, "items": []}


def file_reports(
    reports: list[dict],
    repo: str,
    *,
    apply: bool = False,
    issues: list[dict] | None = None,
    now: datetime | None = None,
    reopen_days: int = REOPEN_DAYS,
) -> dict:
    """Turn queued reports into issues (or count what a dry run would do)."""
    summary = empty_summary()
    summary["queued"] = len(reports)
    current = now or datetime.now(timezone.utc)
    known = list(issues or [])
    for report in reports:
        action, issue, reason = classify(report, known, current, reopen_days)
        channel = report.get("channel") or report["fingerprint"]
        item = {"fingerprint": report["fingerprint"], "channel": report.get("channel", ""), "action": action, "reason": reason}
        if action == "duplicate":
            summary["duplicates"] += 1
            if issue is not None:
                item["issue"] = int(issue.get("number") or 0)
            log(f"{channel}: already filed — {reason}")
        elif action == "resolved":
            summary["resolved"] += 1
            if issue is not None:
                item["issue"] = int(issue.get("number") or 0)
            log(f"{channel}: already fixed — {reason}")
        elif not apply:
            summary["created"] += 1
            log(f"{channel}: would file — {reason}")
        else:
            ok, created = create_issue(repo, report)
            if ok:
                summary["created"] += 1
                if isinstance(created, dict):
                    item["issue"] = int(created.get("number") or 0)
                    if created.get("html_url"):
                        item["url"] = str(created["html_url"])
                    known.insert(0, created)
                log(f"{channel}: filed #{item.get('issue', 0)}")
            else:
                summary["errors"] += 1
                item["error"] = created
                log(f"{channel}: could not file — {created}")
        summary["items"].append(item)
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="create the GitHub issues (default: report only)")
    parser.add_argument("--queue", default=os.environ.get("REPORT_QUEUE_URL") or DEFAULT_QUEUE)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--reopen-days", type=int, default=int(os.environ.get("REPORT_REOPEN_DAYS") or REOPEN_DAYS))
    parser.add_argument("--timeout", type=float, default=20.0)
    parser.add_argument("--json-out", default="", help="write the run summary here")
    args = parser.parse_args(argv)

    if not report_intake.token():
        log("GITHUB_TOKEN (or GH_TOKEN) is required.")
        return 2
    try:
        reports = fetch_queue(args.queue, timeout=args.timeout)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as error:
        log(f"Could not read the report queue: {error}")
        return 2

    if not reports:
        log("0 queued channel reports")
        summary = empty_summary()
    else:
        ok, issues = list_report_issues(args.repo, args.limit)
        if not ok:
            log(f"Could not list channel-report issues: {issues}")
            return 2
        summary = file_reports(
            reports,
            args.repo,
            apply=args.apply,
            issues=issues if isinstance(issues, list) else [],
            reopen_days=args.reopen_days,
        )
        log(json.dumps({key: value for key, value in summary.items() if key != "items"}, sort_keys=True))

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
