#!/usr/bin/env python3
"""Turn viewer channel reports into fixed channels, then close them.

The report service (``report/worker.js``) files one GitHub issue per broken
feed. A report is only useful if something reads it: this job does. On every
run it:

1. lists the open issues labelled ``channel-report``;
2. reads the machine-readable block the service put in the body;
3. looks the channel up in the *published* playlist and deep-probes its feeds
   (and, if needed, the URL the viewer reported);
4. closes the issue once a published feed plays, adding ``verified-working``;
5. otherwise labels it ``needs-source`` and leaves it open for the next scrape
   or channel hunt to fill in.

Nothing is created or edited except issue state and labels. The daily scrape
publishes the replacement feeds; this job is what tells the viewer it is fixed.

    python scripts/report_intake.py                    # report only (no writes)
    python scripts/report_intake.py --apply            # comment, label, close
    python scripts/report_intake.py --apply --limit 25

``GITHUB_TOKEN`` (or ``GH_TOKEN``) is required for the API; in Actions the
built-in token is enough. ``GITHUB_REPOSITORY`` defaults to this repository.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import link_check  # noqa: E402
import scraper  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PLAYLIST = ROOT / "playlists" / "PremiumTV.m3u"
DEFAULT_REPO = "cgyegcvcecvoc/PremiumTV"
REPORT_LABEL = "channel-report"
NEEDS_LABEL = "needs-source"
FIXED_LABEL = "verified-working"
API = "https://api.github.com"
BLOCK = re.compile(r"<!--\s*premiumtv-report\s*(\{.*?\})\s*-->", re.DOTALL)
NON_ALNUM = re.compile(r"[^a-z0-9]+")

# A report that describes a feed dying after a while is not proven fixed by a
# short probe of the same URL. The player already watched it fail; the intake
# keeps those issues open until a *different* published feed answers.
SESSION_FAULT = re.compile(
    r"(stall|stopp|froze|frozen|freeze|after \d+ ?min|minutes|buffer|timed out|timeout|"
    r"cuts? out|dropped|drop out|ended|no signal)",
    re.IGNORECASE,
)

LABELS = {
    REPORT_LABEL: ("1d76db", "A channel or feed reported from the PremiumTV player"),
    NEEDS_LABEL: ("d93f0b", "Reported feed is dead; a working source is needed"),
    FIXED_LABEL: ("0e8a16", "A published feed was verified working after the report"),
}


def log(message: str) -> None:
    print(message, flush=True)


def normalize(value: str) -> str:
    return NON_ALNUM.sub("", (value or "").lower())


def same_channel(reported: str, published: str) -> bool:
    """Whether a published entry is the channel the viewer reported.

    Exact normalized names always match. A prefix matches as well, because the
    playlist names local stations with their market ("WGAL 8 (NBC) - Lancaster
    PA (720p)") while a viewer reports just "WGAL". The four-character floor
    keeps "CBS" from matching every CBS affiliate.
    """
    left, right = normalize(reported), normalize(published)
    if not left or not right:
        return False
    if left == right:
        return True
    if len(left) < 4:
        return False
    return right.startswith(left) or left.startswith(right)


def parse_report_body(body: str) -> dict | None:
    """Read the block the report service writes; ignore anything malformed."""
    match = BLOCK.search(body or "")
    if not match:
        return None
    try:
        report = json.loads(match.group(1))
    except json.JSONDecodeError:
        return None
    if not isinstance(report, dict):
        return None
    channel = str(report.get("channel") or "").strip()
    if not channel:
        return None
    return {
        "channel": channel,
        "group": str(report.get("group") or ""),
        "url": str(report.get("url") or ""),
        "error": str(report.get("error") or ""),
        "server": str(report.get("server") or ""),
        "platform": str(report.get("platform") or ""),
        "app": str(report.get("app") or ""),
        "reported": str(report.get("reported") or ""),
        "fingerprint": str(report.get("fingerprint") or ""),
    }


def published_feeds(playlist_text: str, channel: str, source: str = "published") -> list[scraper.Channel]:
    channels, _ = scraper.parse_m3u(playlist_text, source)
    return [item for item in channels if same_channel(channel, item.name)]


def reported_feed(report: dict) -> scraper.Channel:
    return scraper.Channel(
        name=report["channel"],
        url=report.get("url") or "",
        source="report",
        attrs={"group-title": report.get("group") or ""},
    )


def evaluate(report: dict, feeds: list[scraper.Channel], probe) -> dict:
    """Decide whether the report is fixed.

    ``probe`` is injected so the decision is testable without a network: it
    takes a Channel and returns a ``link_check.verify_link`` result dict.

    A session-length fault ("it stops after ten minutes") is only resolved by
    a *different* published feed that plays. The same URL answering a five
    second probe says nothing about the failure the viewer actually saw.
    """
    reported_url = (report.get("url") or "").strip()
    session_fault = bool(SESSION_FAULT.search(report.get("error") or ""))
    evidence = []
    same_feed_plays = False
    for feed in feeds:
        result = probe(feed)
        status = str(result.get("status") or "unknown")
        evidence.append({"url": feed.url, "name": feed.name, "status": status, "reason": result.get("reason", "")})
        if status != "working":
            continue
        if session_fault and reported_url and feed.url.strip() == reported_url:
            same_feed_plays = True
            continue
        return {"resolved": True, "evidence": evidence, "reason": "a published feed plays"}
    if not feeds and reported_url:
        result = probe(reported_feed(report))
        status = str(result.get("status") or "unknown")
        evidence.append(
            {"url": reported_url, "name": report["channel"], "status": status, "reason": result.get("reason", "")}
        )
        if status == "working" and not session_fault:
            return {"resolved": True, "evidence": evidence, "reason": "the reported feed plays again"}
    reason = "no published feed plays yet" if feeds else "the channel has no published feed yet"
    if same_feed_plays:
        reason = "the same feed still drops mid-session; a second source is needed"
    return {"resolved": False, "evidence": evidence, "reason": reason}


# --------------------------------------------------------------------------- #
# GitHub
# --------------------------------------------------------------------------- #
def token() -> str:
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""


def api(method: str, path: str, body: dict | None = None, repo: str = DEFAULT_REPO) -> tuple[bool, dict | list | None]:
    request = urllib.request.Request(
        f"{API}{path}",
        method=method,
        headers={
            "Authorization": f"Bearer {token()}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "PremiumTV-Report-Intake/1.0",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
        },
        data=None if body is None else json.dumps(body).encode("utf-8"),
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read().decode("utf-8", "replace")
            return True, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8", "replace")
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            payload = {"message": raw}
        return False, payload
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return False, {"message": str(error)}


def unique_issues(groups: list[list[dict]]) -> list[dict]:
    """Merge issue lists by number, keeping the first copy of each."""
    seen: set[int] = set()
    merged: list[dict] = []
    for group in groups:
        for issue in group:
            number = int(issue.get("number") or 0)
            if not number or number in seen or "pull_request" in issue:
                continue
            seen.add(number)
            merged.append(issue)
    return merged


class IntakeApiError(RuntimeError):
    """Raised when no issue-listing path succeeds (never a false-green empty run)."""


def list_open_reports(repo: str, limit: int) -> list[dict]:
    page_size = max(1, min(limit, 100))
    ok, payload = api(
        "GET",
        f"/repos/{repo}/issues?labels={REPORT_LABEL}&state=open&per_page={page_size}&sort=created",
        repo=repo,
    )
    labelled = payload if ok and isinstance(payload, list) else []
    if not ok or not isinstance(payload, list):
        log(f"Could not list labelled reports: {payload}")

    # A first report on a fresh repository may have been filed before the
    # worker could create the label. The title search catches it, so it is
    # still verified, labelled and closed instead of being invisible.
    query = urllib.parse.quote(f'repo:{repo} is:issue is:open in:title "[Channel report]"')
    found_ok, found = api("GET", f"/search/issues?q={query}&per_page={page_size}", repo=repo)
    search_valid = found_ok and isinstance(found, dict) and isinstance(found.get("items"), list)
    titled = found.get("items", []) if search_valid else []
    if not search_valid:
        log(f"Could not search report titles: {found}")
        # Actions' GITHUB_TOKEN is often denied the Search API (403). Listing
        # this repository's open issues needs no Search scope and still finds
        # an unlabelled "[Channel report]" issue.
        all_ok, all_open = api(
            "GET", f"/repos/{repo}/issues?state=open&per_page={page_size}&sort=created", repo=repo,
        )
        if all_ok and isinstance(all_open, list):
            titled = [
                issue for issue in all_open
                if isinstance(issue, dict)
                and "[channel report]" in str(issue.get("title") or "").lower()
            ]
        elif not ok:
            raise IntakeApiError(
                f"could not list open issues (labels: {payload}; search: {found}; open: {all_open})"
            )

    return unique_issues([labelled, titled])


def ensure_label(repo: str, name: str) -> bool:
    color, description = LABELS[name]
    ok, _ = api("POST", f"/repos/{repo}/labels", {"name": name, "color": color, "description": description}, repo=repo)
    return ok


def add_label(repo: str, number: int, name: str) -> bool:
    ok, _ = api("POST", f"/repos/{repo}/issues/{number}/labels", {"labels": [name]}, repo=repo)
    if not ok:
        ensure_label(repo, name)
        ok, _ = api("POST", f"/repos/{repo}/issues/{number}/labels", {"labels": [name]}, repo=repo)
    return ok


def comment(repo: str, number: int, body: str) -> bool:
    ok, _ = api("POST", f"/repos/{repo}/issues/{number}/comments", {"body": body}, repo=repo)
    return ok


def close_issue(repo: str, number: int) -> bool:
    ok, _ = api("PATCH", f"/repos/{repo}/issues/{number}", {"state": "closed", "state_reason": "completed"}, repo=repo)
    return ok


def issue_labels(issue: dict) -> set[str]:
    return {str(label.get("name")) for label in issue.get("labels", []) if isinstance(label, dict)}


def md_code(value: object) -> str:
    """Inline code span matching report/worker.js: no links, HTML or @mentions."""
    text = re.sub(r"\s*\r?\n\s*", " ", str(value or "")).strip()
    if not text:
        return ""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(1, longest + 1)
    return f"{fence} {text} {fence}"


def evidence_lines(evidence: list[dict]) -> list[str]:
    lines = []
    for item in evidence[:6]:
        detail = f" — {item['reason']}" if item.get("reason") else ""
        lines.append(f"- {md_code(item['url'])} — **{item['status']}**{detail}")
    if len(evidence) > 6:
        lines.append(f"- …and {len(evidence) - 6} more")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="comment, label and close issues (default: report only)")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO)
    parser.add_argument("--playlist", default=str(DEFAULT_PLAYLIST))
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--json-out", default="", help="write the run summary here")
    args = parser.parse_args(argv)

    if not token():
        log("GITHUB_TOKEN (or GH_TOKEN) is required.")
        return 2
    playlist = Path(args.playlist)
    try:
        playlist_text = playlist.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        log(f"Could not read {playlist}: {error}")
        return 2

    summary: dict = {"checked": 0, "resolved": 0, "open": 0, "skipped": 0, "issues": []}

    def write_summary() -> None:
        if args.json_out:
            Path(args.json_out).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    try:
        issues = list_open_reports(args.repo, args.limit)
    except IntakeApiError as error:
        log(f"Could not read channel reports: {error}")
        summary["error"] = str(error)
        write_summary()
        return 2
    log(f"{len(issues)} open channel report(s)")
    # Parse once per run rather than re-reading the ~20k-entry M3U per issue.
    all_channels, _ = scraper.parse_m3u(playlist_text, "published")
    errors: list[dict] = []

    def record(action: str, number: int, ok: bool) -> None:
        if not ok:
            errors.append({"issue": number, "action": action})
            log(f"#{number}: GitHub {action} failed")

    def probe(channel: scraper.Channel) -> dict:
        return link_check.verify_link(channel, timeout=args.timeout, retries=0, deep=True)

    for issue in issues:
        number = int(issue.get("number") or 0)
        report = parse_report_body(str(issue.get("body") or ""))
        if not number or not report:
            summary["skipped"] += 1
            log(f"#{number}: no machine-readable report block; skipped")
            continue
        summary["checked"] += 1
        feeds = [item for item in all_channels if same_channel(report["channel"], item.name)]
        outcome = evaluate(report, feeds, probe)
        entry = {
            "issue": number,
            "channel": report["channel"],
            "resolved": outcome["resolved"],
            "reason": outcome["reason"],
            "evidence": outcome["evidence"],
        }
        summary["issues"].append(entry)
        labels = issue_labels(issue)
        log(f"#{number} {report['channel']}: {'fixed' if outcome['resolved'] else 'still broken'} — {outcome['reason']}")

        if not args.apply:
            summary["resolved" if outcome["resolved"] else "open"] += 1
            continue

        if outcome["resolved"]:
            summary["resolved"] += 1
            if FIXED_LABEL not in labels:
                record("label", number, add_label(args.repo, number, FIXED_LABEL))
            record(
                "comment", number, comment(
                    args.repo,
                    number,
                    "\n".join(
                        [
                            "### Fixed in the published playlist",
                            "",
                            f"**Channel:** {md_code(report['channel'])} now has a feed that played end to end "
                            "(HLS variant plus a real media segment).",
                            "",
                            *evidence_lines(outcome["evidence"]),
                            "",
                            f"_Checked {playlist.name} automatically. Closing — the viewer does not need to report this again._",
                        ]
                    ),
                ),
            )
            record("close", number, close_issue(args.repo, number))
        else:
            summary["open"] += 1
            if NEEDS_LABEL not in labels:
                record("label", number, add_label(args.repo, number, NEEDS_LABEL))
                record(
                    "comment", number, comment(
                        args.repo,
                        number,
                        "\n".join(
                            [
                                "### Waiting for a working source",
                                "",
                                f"**Channel:** {md_code(report['channel'])} — {outcome['reason']}",
                                "",
                                *evidence_lines(outcome["evidence"]),
                                "",
                                "_This issue stays open; the next scrape or channel hunt adds a verified feed, and this job closes it once one plays._",
                            ]
                        ),
                    ),
                )

    if errors:
        summary["errors"] = errors
    log(json.dumps({k: v for k, v in summary.items() if k != "issues"}, sort_keys=True))
    write_summary()
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
