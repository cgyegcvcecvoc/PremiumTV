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
   a browser, geo, codec or DRM report stays open with ``viewer-verification``
   even when the GitHub runner can play the feed, because the runner is not the
   viewer;
5. otherwise labels it ``needs-source`` and leaves it open for the next scrape
   or channel hunt to fill in.

Nothing is created or edited except issue state and labels. The daily scrape
publishes the replacement feeds; this job is what tells the viewer it is fixed.

    python scripts/report_intake.py                    # report only (no writes)
    python scripts/report_intake.py --apply            # comment, label, close
    python scripts/report_intake.py --apply --limit 25 --max-feeds 8 --max-probes 120 --time-budget 600

``GITHUB_TOKEN`` (or ``GH_TOKEN``) is required for the API; in Actions the
built-in token is enough. ``GITHUB_REPOSITORY`` defaults to this repository.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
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
VIEWER_LABEL = "viewer-verification"
API = "https://api.github.com"
TOKEN = re.compile(r"[a-z0-9]+")

# A report that describes a feed dying after a while is not proven fixed by a
# short probe of the same URL. The player already watched it fail; the intake
# keeps those issues open until a *different* published feed answers.
SESSION_FAULT = re.compile(
    r"\b(?:stall\w*|stop\w*|froz\w*|freez\w*|buffer\w*|timed out|timeout|"
    r"cut\w* out|drop\w*|ended|no signal)\b|\bafter \d+ ?min(?:ute)?s?\b",
    re.IGNORECASE,
)

# A GitHub runner is not the viewer. A successful runner probe cannot prove a
# browser-only failure, a country/region restriction, a codec the viewer's box
# lacks, or a DRM refusal is fixed. Keep those reports open even when the
# runner can play the same feed.
BROWSER_HINTS = re.compile(
    r"\b(?:browser|web|mozilla|chrome|chromium|safari|firefox|edg|opr|"
    r"applewebkit|gecko|headlesschrome|premiumtv web)\b",
    re.IGNORECASE,
)
BROWSER_FAULT = re.compile(
    r"\b(?:browser|cors|mixed content|autoplay|media source|mse|native app)\b",
    re.IGNORECASE,
)
GEO_FAULT = re.compile(
    r"\b(?:geo(?:-?block(?:ed|ing)?)?|geoblock|geographic|blackout|country|"
    r"region|territory|location|outside|not available)\b",
    re.IGNORECASE,
)
CODEC_FAULT = re.compile(
    r"\b(?:codec|decode|decoder|demux|mux|unsupported|not supported|format|"
    r"mime|ac-?3|eac-?3|ec-?3|dts|hevc|h\.?265|av1|media source|mse)\b",
    re.IGNORECASE,
)
DRM_FAULT = re.compile(
    r"\b(?:drm|widevine|fairplay|playready|encrypted|encryption|license|"
    r"licence|key system|keyload|protected)\b",
    re.IGNORECASE,
)

LABELS = {
    REPORT_LABEL: ("1d76db", "A channel or feed reported from the PremiumTV player"),
    NEEDS_LABEL: ("d93f0b", "Reported feed is dead; a working source is needed"),
    FIXED_LABEL: ("0e8a16", "A published feed was verified working after the report"),
    VIEWER_LABEL: ("fbca04", "The runner played the feed; only viewer-side verification can confirm the report"),
}

# A run is a bounded sampling of the open reports, not an unbounded crawl of
# every feed. These defaults leave ample room under the workflow's 20-minute
# timeout even when a feed takes the full 12 seconds for each sub-request.
DEFAULT_MAX_FEEDS = 8
DEFAULT_MAX_PROBES = 120
DEFAULT_TIME_BUDGET = 600.0


def log(message: str) -> None:
    print(message, flush=True)


def channel_tokens(value: str) -> list[str]:
    return TOKEN.findall((value or "").lower())


def normalized_name(value: str) -> str:
    return "".join(channel_tokens(value))


def _split_url(url: str):
    try:
        parsed = urllib.parse.urlsplit((url or "").strip())
    except ValueError:
        return None
    if not parsed.scheme or not parsed.netloc:
        return None
    return parsed


def feed_identity(url: str) -> str:
    """The stable part of a feed URL: host, port and path, never the query."""
    value = (url or "").strip()
    parsed = _split_url(value)
    if parsed is None:
        return value.split("?", 1)[0].split("#", 1)[0].strip().lower()
    netloc = parsed.netloc.rsplit("@", 1)[-1].lower()
    return f"{netloc}{parsed.path.rstrip('/')}"


def public_url(url: str) -> str:
    """A feed URL safe to put in a public issue comment."""
    value = (url or "").strip()
    parsed = _split_url(value)
    if parsed is None:
        return value.split("?", 1)[0].split("#", 1)[0]
    netloc = parsed.netloc.rsplit("@", 1)[-1]
    return urllib.parse.urlunsplit((parsed.scheme, netloc, parsed.path, "", ""))


def _bounded_int(value, maximum: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return 0
    return min(maximum, max(0, number))


def parse_report_body(body: str) -> dict | None:
    """Read the block the report service writes; ignore anything malformed.

    The JSON decoder reads one object and ignores the closing comment, so a
    player message containing braces or ``-->`` cannot truncate the block.
    """
    text = body or ""
    for marker in reversed(list(re.finditer(r"<!--\s*premiumtv-report", text))):
        start = text.find("{", marker.end())
        if start < 0:
            continue
        try:
            report, _ = json.JSONDecoder().raw_decode(text[start:])
        except json.JSONDecodeError:
            continue
        if isinstance(report, dict) and str(report.get("channel") or "").strip():
            break
    else:
        return None
    channel = str(report.get("channel") or "").strip()
    return {
        "channel": channel,
        "group": str(report.get("group") or ""),
        "url": str(report.get("url") or ""),
        "error": str(report.get("error") or ""),
        "server": str(report.get("server") or ""),
        "faultKind": str(report.get("faultKind") or "").strip().lower(),
        "playedSeconds": _bounded_int(report.get("playedSeconds"), 86400),
        "stallCount": _bounded_int(report.get("stallCount"), 9999),
        "recoveryPath": str(report.get("recoveryPath") or "").strip(),
        "platform": str(report.get("platform") or ""),
        "app": str(report.get("app") or ""),
        "reported": str(report.get("reported") or ""),
        "fingerprint": str(report.get("fingerprint") or ""),
    }


def matching_feeds(channels: list[scraper.Channel], channel: str) -> list[scraper.Channel]:
    """Published entries for a reported channel, by exact identity only.

    The display name and ``tvg-name`` are compared, plus the call sign after
    ``@`` in ``tvg-id`` (so a report for "WGAL" finds "NBC.us@WGAL" even when
    the display name is "WGAL 8 (NBC) - Lancaster PA (720p)"). There is no
    prefix guessing: "ESPN" must never close an ESPN2 report.
    """
    wanted = normalized_name(channel)
    if not wanted:
        return []
    exact = []
    for item in channels:
        attrs = item.attrs or {}
        tvg_id = str(attrs.get("tvg-id") or "")
        call_sign = tvg_id.rsplit("@", 1)[-1] if "@" in tvg_id else ""
        names = [item.name, str(attrs.get("tvg-name") or ""), call_sign]
        if any(normalized_name(name) == wanted for name in names):
            exact.append(item)
    if not exact:
        return []
    # The guide id also identifies a channel's backup feeds, whose display
    # name may carry "(Backup 1)" while ESPN2 carries a different id.
    ids = {
        str((item.attrs or {}).get("tvg-id") or "").strip()
        for item in exact
    }
    ids.discard("")
    if not ids:
        return exact
    return [
        item
        for item in channels
        if item in exact
        or str((item.attrs or {}).get("tvg-id") or "").strip() in ids
    ]


def published_feeds(playlist_text: str, channel: str, source: str = "published") -> list[scraper.Channel]:
    channels, _ = scraper.parse_m3u(playlist_text, source)
    return matching_feeds(channels, channel)


def reported_feed(report: dict) -> scraper.Channel:
    return scraper.Channel(
        name=report["channel"],
        url=report.get("url") or "",
        source="report",
        attrs={"group-title": report.get("group") or ""},
    )


class ProbeLimit(RuntimeError):
    """A bounded probe run stopped before it could decide the report safely."""


class ReportProbeLimit(ProbeLimit):
    """One report has more feeds than this run's per-report probe cap."""


class RunProbeLimit(ProbeLimit):
    """The whole intake run has spent its probe or time budget."""


class ProbeBudget:
    """Count and time-box the deep probes made by one intake run.

    The deadline is checked before each probe. A probe already in flight can
    still take its own network timeout, but the next one will not start once a
    budget is exhausted.
    """

    def __init__(self, max_probes: int = 0, deadline: float | None = None):
        self.max_probes = max_probes if max_probes and max_probes > 0 else None
        self.deadline = deadline
        self.used = 0

    def run(self, operation):
        if self.max_probes is not None and self.used >= self.max_probes:
            raise RunProbeLimit(f"probe budget of {self.max_probes} is exhausted")
        if self.deadline is not None and time.monotonic() >= self.deadline:
            raise RunProbeLimit("probe time budget is exhausted")
        self.used += 1
        return operation()


def viewer_platform(report: dict) -> str:
    """The player platform, without mistaking a desktop app's webview for a browser."""
    app = str(report.get("app") or "").lower()
    platform = str(report.get("platform") or "")
    if "premiumtv web" in app:
        return "browser"
    if "premiumtv android" in app:
        return "android"
    if "premiumtv macos" in app or "premiumtv mac" in app:
        return "macos"
    if BROWSER_HINTS.search(platform):
        return "browser"
    lowered = platform.lower()
    for name in ("android", "ios", "iphone", "ipad", "macos", "mac os", "macintosh", "windows", "linux"):
        if name in lowered:
            return name
    return "unknown"


def viewer_specific_reasons(report: dict) -> list[str]:
    """Why a runner probe cannot decide this report, in stable detail labels."""
    reasons = []
    if viewer_platform(report) == "browser":
        reasons.append("browser")
    fault = str(report.get("faultKind") or "").strip().lower()
    message = f"{report.get('error') or ''} {fault}"
    if GEO_FAULT.search(message):
        reasons.append("geo")
    # A media fault is a decoder/codec failure on the viewer's device, even if
    # the player did not preserve the codec name in its message.
    if fault == "media" or CODEC_FAULT.search(message):
        reasons.append("codec")
    if DRM_FAULT.search(message):
        reasons.append("drm")
    if BROWSER_FAULT.search(message) and "browser" not in reasons:
        reasons.append("browser")
    return list(dict.fromkeys(reasons))


def report_context_lines(report: dict) -> list[str]:
    """The structured context the players sent, for the issue comments."""
    lines = []
    fault = str(report.get("faultKind") or "").strip().lower()
    if fault and fault != "unknown":
        lines.append(f"- Fault: `{fault}`")
    played = _bounded_int(report.get("playedSeconds"), 86400)
    if played:
        lines.append(f"- Played before the report: {played}s")
    stalls = _bounded_int(report.get("stallCount"), 9999)
    if stalls:
        lines.append(f"- Stalls: {stalls}")
    recovery = str(report.get("recoveryPath") or "").strip()
    if recovery and recovery != "unknown":
        lines.append(f"- Recovery path: `{recovery}`")
    return lines


def evaluate(report: dict, feeds: list[scraper.Channel], probe, max_feeds: int | None = None) -> dict:
    """Decide whether the report is fixed.

    ``probe`` is injected so the decision is testable without a network: it
    takes a Channel and returns a ``link_check.verify_link`` result dict.

    A session-length fault ("it stops after ten minutes") is only resolved by
    a *different* published feed that plays. The same URL answering a five
    second probe says nothing about the failure the viewer actually saw.
    A browser, geo, codec or DRM fault is viewer-specific: even a different
    feed playing on the GitHub runner cannot prove it is fixed.

    ``max_feeds`` bounds the work for one report. If the channel has more
    feeds than the limit and none of the checked feeds proves a fix, the caller
    receives ``ReportProbeLimit`` instead of incorrectly labeling the report as
    needing a source; an unchecked feed may still be the working one.
    """
    reported_url = (report.get("url") or "").strip()
    reported_identity = feed_identity(reported_url)
    fault_kind = str(report.get("faultKind") or "").strip().lower()
    stall_count = _bounded_int(report.get("stallCount"), 9999)
    viewer_reasons = viewer_specific_reasons(report)
    viewer_probe_works = False
    # Structured context wins when a player sent it. The regex remains the
    # fallback for older reports and for a build that could only capture error
    # text. A recorded stall is session evidence even when the final fatal
    # error itself reads like a generic network failure.
    if fault_kind in {"stall", "session"}:
        session_fault = True
    elif fault_kind in {"transient", "media", "permanent"}:
        # A feed that stalled earlier in the session still needs a second
        # source even when its final fatal error looks like a normal network
        # fault.
        session_fault = stall_count > 0
    else:
        session_fault = bool(SESSION_FAULT.search(report.get("error") or "")) or stall_count > 0
    evidence = []
    same_feed_plays = False
    limit = max_feeds if max_feeds and max_feeds > 0 else None
    probed = 0

    def probe_one(feed):
        nonlocal probed
        if limit is not None and probed >= limit:
            raise ReportProbeLimit(f"probe limit of {limit} feeds reached for this report")
        probed += 1
        return probe(feed)

    for feed in feeds:
        result = probe_one(feed)
        status = str(result.get("status") or "unknown")
        evidence.append(
            {
                "url": public_url(feed.url),
                "name": feed.name,
                "status": status,
                "reason": result.get("reason", ""),
            }
        )
        if status != "working":
            continue
        # A runner playing this feed does not reproduce a browser, region,
        # codec or DRM failure on the viewer's device.
        if viewer_reasons:
            viewer_probe_works = True
            continue
        if session_fault and reported_identity and feed_identity(feed.url) == reported_identity:
            same_feed_plays = True
            continue
        return {
            "resolved": True,
            "viewerSpecific": False,
            "viewerReasons": [],
            "evidence": evidence,
            "reason": "a published feed plays",
        }
    if limit is not None and len(feeds) > limit:
        raise ReportProbeLimit(f"probe limit of {limit} feeds reached for this report")
    if not feeds and reported_url:
        result = probe_one(reported_feed(report))
        status = str(result.get("status") or "unknown")
        evidence.append(
            {
                "url": public_url(reported_url),
                "name": report["channel"],
                "status": status,
                "reason": result.get("reason", ""),
            }
        )
        if status == "working" and viewer_reasons:
            viewer_probe_works = True
        elif status == "working" and not session_fault:
            return {
                "resolved": True,
                "viewerSpecific": False,
                "viewerReasons": [],
                "evidence": evidence,
                "reason": "the reported feed plays again",
            }
    if viewer_probe_works:
        detail = ", ".join(viewer_reasons)
        return {
            "resolved": False,
            "viewerSpecific": True,
            "viewerReasons": viewer_reasons,
            "evidence": evidence,
            "reason": (
                "the feed plays in the GitHub runner, but the reported failure is "
                f"viewer-specific ({detail}); a runner probe cannot verify it"
            ),
        }
    reason = "no published feed plays yet" if feeds else "the channel has no published feed yet"
    if same_feed_plays:
        reason = "the same feed still drops mid-session; a second source is needed"
    return {
        "resolved": False,
        "viewerSpecific": False,
        "viewerReasons": viewer_reasons,
        "evidence": evidence,
        "reason": reason,
    }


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


def newest_first(issues: list[dict]) -> list[dict]:
    """Order report issues by newest first, even if an API ignores direction."""
    def key(issue: dict):
        try:
            number = int(issue.get("number") or 0)
        except (TypeError, ValueError):
            number = 0
        return (number, str(issue.get("created_at") or ""))

    return sorted(issues, key=key, reverse=True)


def list_open_reports(repo: str, limit: int) -> list[dict]:
    """Return at most ``limit`` open reports, newest first.

    The limit is a work budget for this run, not an API page size. Both the
    labelled list and the title search are requested newest-first, then merged
    and capped, so a newer report cannot sit behind a page of older ones.
    """
    if limit <= 0:
        return []
    per_page = min(limit, 100)
    ok, payload = api(
        "GET",
        f"/repos/{repo}/issues?labels={REPORT_LABEL}&state=open&per_page={per_page}&sort=created&direction=desc",
        repo=repo,
    )
    labelled = payload if ok and isinstance(payload, list) else []
    if not ok:
        log(f"Could not list labelled reports: {payload}")

    # A first report on a fresh repository may have been filed before the
    # worker could create the label. The title search catches it, so it is
    # still verified, labelled and closed instead of being invisible.
    query = urllib.parse.quote(f'repo:{repo} is:issue is:open in:title "[Channel report]"')
    found_ok, found = api(
        "GET",
        f"/search/issues?q={query}&per_page={per_page}&sort=created&order=desc",
        repo=repo,
    )
    titled = found.get("items", []) if found_ok and isinstance(found, dict) else []
    if found_ok and not isinstance(found, dict):
        log(f"Could not search report titles: {found}")

    # GitHub may return an older search result despite the sort request; the
    # local ordering makes the priority independent of API quirks.
    return newest_first(unique_issues([labelled, titled]))[:limit]


def ensure_label(repo: str, name: str) -> None:
    color, description = LABELS[name]
    api("POST", f"/repos/{repo}/labels", {"name": name, "color": color, "description": description}, repo=repo)


def add_label(repo: str, number: int, name: str) -> bool:
    ok, _ = api("POST", f"/repos/{repo}/issues/{number}/labels", {"labels": [name]}, repo=repo)
    if not ok:
        ensure_label(repo, name)
        ok, _ = api("POST", f"/repos/{repo}/issues/{number}/labels", {"labels": [name]}, repo=repo)
    return ok


def remove_label(repo: str, number: int, name: str) -> bool:
    ok, _ = api(
        "DELETE",
        f"/repos/{repo}/issues/{number}/labels/{urllib.parse.quote(name, safe='')}",
        repo=repo,
    )
    return ok


def comment(repo: str, number: int, body: str) -> bool:
    ok, _ = api("POST", f"/repos/{repo}/issues/{number}/comments", {"body": body}, repo=repo)
    return ok


def close_issue(repo: str, number: int) -> bool:
    ok, _ = api(
        "PATCH",
        f"/repos/{repo}/issues/{number}",
        {"state": "closed", "state_reason": "completed"},
        repo=repo,
    )
    if not ok:
        log(f"#{number}: GitHub did not close the issue; the next run will retry")
    return ok


def issue_labels(issue: dict) -> set[str]:
    return {str(label.get("name")) for label in issue.get("labels", []) if isinstance(label, dict)}


def evidence_lines(evidence: list[dict]) -> list[str]:
    lines = []
    for item in evidence[:6]:
        detail = f" — {item['reason']}" if item.get("reason") else ""
        lines.append(f"- `{item['url']}` — **{item['status']}**{detail}")
    if len(evidence) > 6:
        lines.append(f"- …and {len(evidence) - 6} more")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="comment, label and close issues (default: report only)")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO)
    parser.add_argument("--playlist", default=str(DEFAULT_PLAYLIST))
    parser.add_argument("--limit", type=int, default=50, help="maximum open reports to examine (newest first)")
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument(
        "--max-feeds",
        type=int,
        default=DEFAULT_MAX_FEEDS,
        help="maximum feeds probed for one report, 0 disables the per-report cap",
    )
    parser.add_argument(
        "--max-probes",
        type=int,
        default=DEFAULT_MAX_PROBES,
        help="maximum deep probes in one run, 0 disables the global cap",
    )
    parser.add_argument(
        "--time-budget",
        type=float,
        default=DEFAULT_TIME_BUDGET,
        help="wall-clock seconds allowed for deep probes, 0 disables the deadline",
    )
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
    channels, _ = scraper.parse_m3u(playlist_text, "published")

    issues = list_open_reports(args.repo, args.limit)
    log(f"{len(issues)} open channel report(s), newest first")
    summary = {
        "checked": 0,
        "resolved": 0,
        "closed": 0,
        "open": 0,
        "skipped": 0,
        "deferred": 0,
        "issues": [],
    }
    deadline = time.monotonic() + args.time_budget if args.time_budget > 0 else None
    budget = ProbeBudget(args.max_probes, deadline)

    def probe(channel: scraper.Channel) -> dict:
        return budget.run(
            lambda: link_check.verify_link(channel, timeout=args.timeout, retries=0, deep=True)
        )

    for position, issue in enumerate(issues):
        number = int(issue.get("number") or 0)
        report = parse_report_body(str(issue.get("body") or ""))
        if not number or not report:
            summary["skipped"] += 1
            log(f"#{number}: no machine-readable report block; skipped")
            continue
        feeds = matching_feeds(channels, report["channel"])
        try:
            outcome = evaluate(report, feeds, probe, max_feeds=args.max_feeds)
        except ReportProbeLimit as error:
            summary["deferred"] += 1
            log(f"#{number} {report['channel']}: deferred — {error}")
            continue
        except RunProbeLimit as error:
            remaining = len(issues) - position
            summary["deferred"] += remaining
            log(f"deferred {remaining} report(s) — {error}")
            break
        summary["checked"] += 1
        entry = {
            "issue": number,
            "channel": report["channel"],
            "faultKind": report.get("faultKind") or "unknown",
            "playedSeconds": report.get("playedSeconds") or 0,
            "stallCount": report.get("stallCount") or 0,
            "recoveryPath": report.get("recoveryPath") or "unknown",
            "resolved": outcome["resolved"],
            "viewerSpecific": bool(outcome["viewerSpecific"]),
            "reason": outcome["reason"],
            "evidence": outcome["evidence"],
        }
        summary["issues"].append(entry)
        labels = issue_labels(issue)
        report_context = report_context_lines(report)
        state = (
            "fixed"
            if outcome["resolved"]
            else ("needs viewer verification" if outcome["viewerSpecific"] else "still broken")
        )
        log(f"#{number} {report['channel']}: {state} — {outcome['reason']}")

        if not args.apply:
            summary["resolved" if outcome["resolved"] else "open"] += 1
            continue

        # A report found by the title search may predate the label. Add it so
        # the next run's label query and the worker's duplicate search see it.
        if REPORT_LABEL not in labels:
            if add_label(args.repo, number, REPORT_LABEL):
                labels.add(REPORT_LABEL)
            else:
                log(f"#{number}: could not add the {REPORT_LABEL} label")

        if outcome["resolved"]:
            summary["resolved"] += 1
            for stale in (NEEDS_LABEL, VIEWER_LABEL):
                if stale in labels and not remove_label(args.repo, number, stale):
                    log(f"#{number}: could not remove the stale {stale} label")
            if FIXED_LABEL not in labels:
                if add_label(args.repo, number, FIXED_LABEL):
                    labels.add(FIXED_LABEL)
                else:
                    log(f"#{number}: could not add the {FIXED_LABEL} label")
            closed = close_issue(args.repo, number)
            if closed:
                summary["closed"] += 1
            footer = (
                f"_Checked {playlist.name} automatically. Closing — the viewer does not need to report this again._"
                if closed
                else f"_Checked {playlist.name} automatically. The close request failed; the next run will retry._"
            )
            if not comment(
                args.repo,
                number,
                "\n".join(
                    [
                        "### Fixed in the published playlist",
                        "",
                        f"**{report['channel']}** now has a feed that played end to end "
                        "(HLS variant plus a real media segment).",
                        "",
                        *report_context,
                        *([""] if report_context else []),
                        *evidence_lines(outcome["evidence"]),
                        "",
                        footer,
                    ]
                ),
            ):
                log(f"#{number}: could not comment on the fix")
        else:
            summary["open"] += 1
            if FIXED_LABEL in labels and not remove_label(args.repo, number, FIXED_LABEL):
                log(f"#{number}: could not remove the stale {FIXED_LABEL} label")
            if outcome["viewerSpecific"]:
                # The runner played a published feed, so there is no missing
                # source to hunt. Keep the durable state honest and explain
                # why a green runner probe cannot close the report.
                has_stale_needs = NEEDS_LABEL in labels
                removed_needs = False
                if has_stale_needs:
                    if remove_label(args.repo, number, NEEDS_LABEL):
                        labels.discard(NEEDS_LABEL)
                        removed_needs = True
                    else:
                        log(f"#{number}: could not remove the stale {NEEDS_LABEL} label")
                added_viewer = False
                if VIEWER_LABEL not in labels:
                    if add_label(args.repo, number, VIEWER_LABEL):
                        labels.add(VIEWER_LABEL)
                        added_viewer = True
                    else:
                        log(f"#{number}: could not add the {VIEWER_LABEL} label")
                if added_viewer or removed_needs:
                    if not comment(
                        args.repo,
                        number,
                        "\n".join(
                            [
                                "### Needs viewer verification",
                                "",
                                f"**{report['channel']}** — {outcome['reason']}",
                                "",
                                "The runner probe played a feed, so this is not "
                                "waiting for a replacement source. The failure depends on the "
                                "viewer's browser, region, codec set or DRM environment, which "
                                "the runner cannot reproduce.",
                                "",
                                *report_context,
                                *([""] if report_context else []),
                                *evidence_lines(outcome["evidence"]),
                                "",
                                "_This issue stays open for viewer-side confirmation on the "
                                "affected setup; a new report adds a sighting._",
                            ]
                        ),
                    ):
                        log(f"#{number}: could not comment on viewer verification")
            else:
                if VIEWER_LABEL in labels and not remove_label(args.repo, number, VIEWER_LABEL):
                    log(f"#{number}: could not remove the stale {VIEWER_LABEL} label")
                if NEEDS_LABEL not in labels:
                    if add_label(args.repo, number, NEEDS_LABEL):
                        labels.add(NEEDS_LABEL)
                    else:
                        log(f"#{number}: could not add the {NEEDS_LABEL} label")
                    if not comment(
                        args.repo,
                        number,
                        "\n".join(
                            [
                                "### Waiting for a working source",
                                "",
                                f"**{report['channel']}** — {outcome['reason']}",
                                "",
                                *report_context,
                                *([""] if report_context else []),
                                *evidence_lines(outcome["evidence"]),
                                "",
                                "_This issue stays open; the next scrape or channel hunt adds a verified feed, and this job closes it once one plays._",
                            ]
                        ),
                    ):
                        log(f"#{number}: could not comment on the missing source")

    log(json.dumps({k: v for k, v in summary.items() if k != "issues"}, sort_keys=True))
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
