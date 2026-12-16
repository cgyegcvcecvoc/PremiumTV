#!/usr/bin/env python3
"""Per-source verification rates and the three-strike demotion rule.

Every checked scrape already records, for each source, how many of its links
were confirmed working, dead, or left unverified, and how many could not be
checked because the host was throttling or the network failed (``throttled``).
This module turns those raw counts into one honest number per source - the
verification rate ``working / probed``, where ``probed`` counts only links
that produced a verdict about the channel, never throttled ones. It applies
the policy the work order asks for:

    A source whose verification rate stays under 10% for three consecutive
    runs is demoted to ``"enabled": false`` in the root ``sources.json``, with
    the reason recorded.

The root ``sources.json`` is the one demotion target: it is the hand-configured
source list, and it holds every source the policy is meant to judge. The
discovery-promoted ``playlists/discovery/approved-sources.json`` belongs to
``scripts/discover.py`` and is never written here.

The rule only ever touches sources it has judged. A source with no history, a
run where the source was not fetched, or fewer than ``MIN_ENTRIES`` probed
links in a run is never demoted: three bad numbers are evidence, a missing
number is not. Demotion is idempotent - an entry that is already disabled is
left exactly as it is, so re-running the tool never rewrites a decision a
human made.

Sub-commands (the shared options come *before* the sub-command, like
``scripts/schedule_guard.py``):

    python scripts/source_verification.py check
    python scripts/source_verification.py --fail-on-pending check
    python scripts/source_verification.py apply
    python scripts/source_verification.py probe-pluto --sample 5

``check`` prints the table and never writes. It exits 0 when nothing is due;
add ``--fail-on-pending`` to make a due demotion fail the step. ``apply``
writes the demotions into root ``sources.json``. ``probe-pluto`` is the live
diagnosis for the ``pluto-us`` source (see below); it needs the network, and
every test here runs offline.

Why pluto-us needs its own probe
--------------------------------
On 2026-12-10 the ``pluto-us`` source reported 458 entries, 0 working and 458
unverified - a 0% rate that usually means refused requests, not 458 dead
channels. It is refused: the upstream file embeds a signed Pluto stitcher
URL per channel, and that JWT has a 24-hour life while the file itself is
regenerated weekly (commits 2026-11-23, 11-30, 12-07 at ~04:57 UTC). Measured
on 2026-12-12, every URL answered::

    HTTP 401 {"status_code":401,"message":"JWT verification fails"}

The JWT in the checked-in playlist was issued 2026-12-07T04:56:30Z and expired
2026-12-08T04:56:30Z, so for six days of every seven nothing in that file can
verify whatever headers the probe sends. The fix is not a header: Pluto's own
lineup API (``https://api.pluto.tv/v2/channels``) lists each channel's
stitcher URL without a JWT, and that URL answers 200 once the device query
parameters are present (``deviceModel``, ``deviceMake``, ``deviceVersion``,
``deviceType``, ``appName``, ``appVersion``). ``probe-pluto`` proves that
against the live service; ``pluto_stream_url`` is the pure function behind it,
so the URL shape is testable offline.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_HISTORY = ROOT / "playlists" / "run-history.jsonl"
DEFAULT_SOURCES = ROOT / "sources.json"

# The policy. A rate under 10% is "never verifies"; three runs in a row is a
# pattern; fewer than 10 probed links in a run cannot establish a rate.
THRESHOLD = 0.10
STRIKES = 3
MIN_ENTRIES = 10

# A source that was not fetched has no verification evidence at all. Its
# statuses must end a streak rather than count as a 0% run.
UNPROBED_STATUSES = frozenset({"not_configured", "missing", "disabled"})

# The Pluto importer owns the lineup URL, the device query and the URL rewrite.
# They are re-exported here so ``probe-pluto`` and the tests keep one entry
# point, and so the scraper and this tool can never disagree about the shape.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pluto import pluto_stream_url  # noqa: E402  (local module: one URL shape for scraper and probe)
import pluto as pluto_source  # noqa: E402


# --------------------------------------------------------------------------- #
# Rates
# --------------------------------------------------------------------------- #
def probed_total(stats: dict) -> int:
    """How many links a source actually probed in one run.

    ``alive + dead + unverified`` is the set that can judge a source. The
    ``throttled`` bucket (rate limits, 5xx answers, timeouts, DNS/TLS and
    connection failures) is evidence about the network, not about the
    channels, so it is never counted here. Older history entries carry no
    ``throttled`` key; their ``unverified`` count already holds everything.

    A source that only fetched (no check) reports zeros, so fall back to the
    unique link count before giving up on the run - but never when a check
    bucket exists: a source whose links were all throttled probed nothing.
    """
    buckets = ("alive", "dead", "unverified")
    if any(key in stats for key in (*buckets, "throttled")):
        return sum(int(stats.get(key) or 0) for key in buckets)
    return int(stats.get("unique") or stats.get("found") or 0)


def verification_rate(stats: dict) -> float | None:
    """``working / probed`` for one source in one run, or None without data."""
    total = probed_total(stats)
    if total <= 0:
        return None
    working = int(stats.get("alive") or 0)
    return round(working / total, 3)


def source_snapshot(stats: dict, run_id: str = "") -> dict:
    """The per-source block status.json publishes for one run."""
    total = probed_total(stats)
    working = int(stats.get("alive") or 0)
    return {
        "run_id": run_id,
        "entries": int(stats.get("found") or 0),
        "unique": int(stats.get("unique") or 0),
        "working": working,
        "dead": int(stats.get("dead") or 0),
        "unverified": int(stats.get("unverified") or 0),
        "throttled": int(stats.get("throttled") or 0),
        "probed": total,
        "rate": round(working / total, 3) if total > 0 else None,
    }


# --------------------------------------------------------------------------- #
# History
# --------------------------------------------------------------------------- #
def parse_iso(value: str) -> dt.datetime | None:
    text = str(value or "").strip().replace("Z", "+00:00")
    if not text:
        return None
    try:
        moment = dt.datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=dt.timezone.utc)


def load_history(path: Path = DEFAULT_HISTORY) -> list[dict]:
    """Checked runs that carry per-source counts, oldest first.

    A run that did not check links (``--no-check``) proves nothing about a
    source, so it is dropped here rather than counted as a 0% run.
    """
    path = Path(path)
    if not path.is_file():
        return []
    runs: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(entry, dict) or not entry.get("checked"):
            continue
        if not isinstance(entry.get("sources"), dict):
            continue
        runs.append(entry)
    runs.sort(key=lambda run: str(run.get("started_utc") or ""))
    return runs


def latest_sources(history: list[dict]) -> tuple[dict, str]:
    """The per-source counts and run id of the newest checked run."""
    if not history:
        return {}, ""
    newest = history[-1]
    return dict(newest.get("sources") or {}), str(newest.get("run_id") or "")


# --------------------------------------------------------------------------- #
# The rule
# --------------------------------------------------------------------------- #
def judge_source(name: str, runs: list[dict], threshold: float = THRESHOLD,
                 strikes: int = STRIKES, min_entries: int = MIN_ENTRIES,
                 since: str = "") -> dict:
    """Decide whether one source has failed ``strikes`` runs in a row.

    Walks backwards from the newest run. The walk stops at the first run that
    cannot judge this source - the source is missing, was not fetched, or
    probed too few links - because a gap means we cannot see the streak.

    ``since`` drops runs that started before it. A source that changes how it
    is imported starts a new streak: failures of the old pipeline are evidence
    about code that no longer runs, and counting them would let one weak first
    run re-disable the source on a stale verdict.
    """
    cutoff = parse_iso(since) if since else None
    if cutoff is not None:
        runs = [run for run in runs
                if (parse_iso(run.get("started_utc")) or cutoff - dt.timedelta(seconds=1)) >= cutoff]
    evidence: list[dict] = []
    stop = f"no verified run since {since}" if since else "history exhausted"
    for run in reversed(runs):
        stats = (run.get("sources") or {}).get(name)
        if not isinstance(stats, dict):
            stop = "source absent from an earlier run"
            break
        status = str(stats.get("status") or "")
        if status in UNPROBED_STATUSES:
            stop = f"source was {status} in {run.get('run_id')}"
            break
        total = probed_total(stats)
        if total < min_entries:
            stop = (f"only {total} probed link(s) in {run.get('run_id')} "
                    f"(minimum {min_entries})")
            break
        working = int(stats.get("alive") or 0)
        rate = round(working / total, 3)
        evidence.append({
            "run_id": str(run.get("run_id") or ""),
            "started_utc": str(run.get("started_utc") or ""),
            "working": working,
            "probed": total,
            "rate": rate,
        })
        if rate >= threshold:
            stop = f"{rate:.1%} in {run.get('run_id')} is at or above {threshold:.0%}"
            break
        if len(evidence) >= strikes:
            stop = f"{strikes} consecutive runs under {threshold:.0%}"
            break

    enough = len(evidence) >= strikes and all(e["rate"] < threshold for e in evidence)
    newest_ok = bool(evidence) and evidence[0]["rate"] >= threshold
    if enough:
        state = "pending"
    elif newest_ok or len(evidence) >= strikes:
        # A run at or above the threshold ends the streak: either the newest
        # run is healthy, or the walk found a passing run inside the window.
        state = "keeping"
    else:
        state = "insufficient-history"
    rates = ", ".join(
        f"{e['working']}/{e['probed']} ({e['rate']:.1%}) {e['run_id']}" for e in evidence
    )
    if state == "pending":
        reason = (f"Verification rate under {threshold:.0%} for {strikes} consecutive "
                  f"runs: {rates}.")
    elif state == "keeping":
        reason = (f"Verification rate is at or above {threshold:.0%} in the newest "
                  f"run: {rates}.")
    else:
        reason = f"Not enough verified history to judge this source: {stop}."
    return {
        "name": name,
        "state": state,
        "evidence": evidence,
        "reason": reason,
        "stop": stop,
    }


def judge(history: list[dict], approved: dict, threshold: float = THRESHOLD,
          strikes: int = STRIKES, min_entries: int = MIN_ENTRIES) -> list[dict]:
    """Judge every source the source document lists."""
    verdicts = []
    for entry in approved.get("sources") or []:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get("name") or "")
        if not name:
            continue
        verdict = judge_source(name, history, threshold, strikes, min_entries,
                               str(entry.get("verification_since_utc") or ""))
        if entry.get("enabled") is False:
            verdict["state"] = "disabled"
            verdict["reason"] = f"Already disabled; left untouched. {verdict['reason']}"
        verdicts.append(verdict)
    return verdicts


# --------------------------------------------------------------------------- #
# Applying a demotion
# --------------------------------------------------------------------------- #
def utc_now(stamp: str = "") -> str:
    moment = parse_iso(stamp) if stamp else dt.datetime.now(dt.timezone.utc)
    moment = moment or dt.datetime.now(dt.timezone.utc)
    return moment.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def apply_demotions(document: dict, verdicts: list[dict], now: str = "",
                    threshold: float = THRESHOLD, strikes: int = STRIKES) -> tuple[dict, list[str]]:
    """Disable every source with a pending verdict. Returns (document, names).

    Only ``pending`` sources change, and an entry that is already disabled is
    skipped, so a second call is a no-op and a human decision is never undone.
    """
    stamp = now or utc_now()
    pending = {v["name"]: v for v in verdicts if v.get("state") == "pending"}
    changed: list[str] = []
    for entry in document.get("sources") or []:
        if not isinstance(entry, dict):
            continue
        verdict = pending.get(str(entry.get("name") or ""))
        if verdict is None or entry.get("enabled") is False:
            continue
        entry["enabled"] = False
        entry["disabled_by"] = "source-verification"
        entry["disabled_utc"] = stamp
        entry["disabled_reason"] = verdict["reason"]
        entry["verification"] = {
            "threshold": threshold,
            "strikes": strikes,
            "evidence": verdict["evidence"],
        }
        changed.append(verdict["name"])
    if changed:
        document["updated_utc"] = stamp
    return document, changed


def render_table(verdicts: list[dict]) -> str:
    lines = [
        "| Source | State | Last rates (working/probed) | Why |",
        "|---|---|---|---|",
    ]
    for verdict in verdicts:
        rates = "; ".join(
            f"{e['working']}/{e['probed']} ({e['rate']:.1%})"
            for e in verdict["evidence"]
        ) or "-"
        lines.append(
            f"| {verdict['name']} | {verdict['state']} | {rates} | "
            f"{verdict['reason'].replace('|', '/')} |"
        )
    return "\n".join(lines)


def load_json(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# pluto-us diagnosis
# --------------------------------------------------------------------------- #
def probe_pluto(sample: int = 5, timeout: float = 20.0) -> int:
    """Live check of the pluto-us importer; see scripts/pluto.py.

    Kept as a thin delegate so ``probe-pluto`` and ``pluto.py --probe`` cannot
    drift: one implementation fetches the master, a variant and a segment.
    """
    return pluto_source.probe(sample, timeout)


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def cmd_check(args: argparse.Namespace) -> int:
    history = load_history(Path(args.history))
    document = load_json(Path(args.sources))
    verdicts = judge(history, document, args.threshold, args.strikes, args.min_entries)
    print(render_table(verdicts))
    pending = [v["name"] for v in verdicts if v["state"] == "pending"]
    print()
    print(f"[sources] {len(history)} checked run(s); "
          f"{len(pending)} demotion(s) due: {', '.join(pending) if pending else 'none'}")
    if args.json_path:
        payload = {"runs": len(history), "pending": pending, "verdicts": verdicts}
        text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
        if args.json_path == "-":
            print(text, end="")
        else:
            Path(args.json_path).write_text(text, encoding="utf-8")
    return 1 if (pending and args.fail_on_pending) else 0


def demote_in(path: Path, history: list[dict], args: argparse.Namespace) -> list[str]:
    """Judge the source document against the history and write its demotions.

    Root ``sources.json`` is the one target: the same rule, the same evidence
    block and the same idempotency apply to every entry it lists, and no other
    file is touched.
    """
    if not path.exists():
        return []
    document = load_json(path)
    verdicts = judge(history, document, args.threshold, args.strikes, args.min_entries)
    document, changed = apply_demotions(document, verdicts, args.now, args.threshold, args.strikes)
    if changed:
        path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(render_table(verdicts))
    print()
    return changed


def cmd_apply(args: argparse.Namespace) -> int:
    history = load_history(Path(args.history))
    changed = demote_in(Path(args.sources), history, args)
    print(f"[sources] demoted {len(changed)} source(s): {', '.join(changed) if changed else 'none'}")
    return 0


def cmd_probe_pluto(args: argparse.Namespace) -> int:
    return probe_pluto(args.sample, args.timeout)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--history", default=str(DEFAULT_HISTORY))
    parser.add_argument("--sources", default=str(DEFAULT_SOURCES),
                        help="source document to judge and demote (default: sources.json)")
    parser.add_argument("--threshold", type=float, default=THRESHOLD,
                        help="verification rate below which a run counts as failing")
    parser.add_argument("--strikes", type=int, default=STRIKES,
                        help="consecutive failing runs that demote a source")
    parser.add_argument("--min-entries", type=int, default=MIN_ENTRIES,
                        help="probed links a run needs before it can judge a source")
    parser.add_argument("--json", dest="json_path", default="",
                        help="write the verdicts here, or - for stdout")
    parser.add_argument("--now", default="", help="fixed timestamp for a reproducible apply")
    parser.add_argument("--fail-on-pending", action="store_true",
                        help="check: exit 1 when a demotion is due")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="report rates and pending demotions; never writes")
    sub.add_parser("apply", help="write the demotions into sources.json")
    probe = sub.add_parser("probe-pluto", help="live diagnosis of the pluto-us source")
    probe.add_argument("--sample", type=int, default=5)
    probe.add_argument("--timeout", type=float, default=20.0)

    args = parser.parse_args(argv)
    handlers = {"check": cmd_check, "apply": cmd_apply, "probe-pluto": cmd_probe_pluto}
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
