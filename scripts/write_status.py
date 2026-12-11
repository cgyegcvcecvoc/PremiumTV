#!/usr/bin/env python3
"""Write playlists/status.json: the small per-run health snapshot.

The scrape already writes plenty of diagnostics (report.json, STATUS.md,
run-history.jsonl, checks/verify.json). status.json is the one small, stable
document everything else can point at without parsing the big report - the
README badges read it after each refresh:

    python scripts/write_status.py                    # after verify_playlists.py
    python scripts/write_status.py --out /path/to/playlists

Fields:

    schema_version    1
    generated_utc     when this snapshot was written
    run               id / label / status / finished_utc of the scrape
    channels          published / working / unique counts + "(Backup N)" feeds
    sources           total, counts by status, and the status per source
    verify            playlists checked, with issues, pass rate, checked time
                      (null until checks/verify.json exists)

Inputs are only read. A missing report.json yields nulls so a crashed run
still publishes an honest snapshot; unreadable JSON fails loudly instead of
masking a broken run. The backup count uses scripts/audit_backups.py's own
playlist reader and "(Backup N)" pattern so both reports agree by definition.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_backups  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_VERSION = 1


def load_json(path: Path) -> dict | None:
    """Read a JSON document, or None when it does not exist yet."""
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def backup_count(playlist: Path) -> int | None:
    """Number of published entries named "(Backup N)", or None if not published."""
    if not playlist.exists():
        return None
    _, entries = audit_backups.read_playlist(playlist)
    return sum(1 for entry in entries if audit_backups.BACKUP_RE.match(entry["name"]))


def verify_block(verify: dict | None) -> dict | None:
    if not verify:
        return None
    totals = verify.get("totals") or {}
    checked = totals.get("playlists")
    issues = totals.get("playlists_with_issues")
    checked = checked if isinstance(checked, int) else 0
    issues = issues if isinstance(issues, int) else 0
    pass_rate = round((checked - issues) / checked, 3) if checked else None
    return {
        "checked_utc": verify.get("generated_utc"),
        "playlists": checked,
        "with_issues": issues,
        "pass_rate": pass_rate,
    }


def sources_block(report: dict | None) -> dict:
    raw = (report or {}).get("sources") or {}
    detail = {
        str(name): str((info or {}).get("status") or "unknown")
        for name, info in raw.items()
        if isinstance(info, dict)
    }
    counts = collections.Counter(detail.values())
    return {
        "total": len(detail),
        "counts": dict(sorted(counts.items())),
        "detail": dict(sorted(detail.items())),
    }


def build_status(out_dir: Path) -> dict:
    report = load_json(out_dir / "report.json")
    verify = load_json(out_dir / "checks" / "verify.json")
    run = None
    channels = None
    if report:
        run = {
            "id": report.get("run_id"),
            "label": report.get("label"),
            "status": report.get("status"),
            "finished_utc": report.get("finished_utc_iso"),
        }
        channels = {
            "published": report.get("published"),
            "working": report.get("working"),
            "unique": report.get("total_unique"),
            "backups": backup_count(out_dir / "PremiumTV.m3u"),
        }
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "run": run,
        "channels": channels,
        "sources": sources_block(report),
        "verify": verify_block(verify),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=str(ROOT / "playlists"),
                        help="playlists directory to read and write (default: %(default)s)")
    args = parser.parse_args(argv)
    out_dir = Path(args.out)
    try:
        status = build_status(out_dir)
    except json.JSONDecodeError as exc:
        print(f"[status] ERROR: unreadable JSON next to {out_dir}: {exc}", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "status.json").write_text(
        json.dumps(status, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    run = status.get("run") or {}
    channels = status.get("channels") or {}
    verify = status.get("verify")
    print(
        f"[status] {out_dir / 'status.json'} | run={run.get('status') or 'n/a'} | "
        f"published={channels.get('published') if channels else 'n/a'} | "
        f"backups={channels.get('backups') if channels else 'n/a'} | "
        f"verify_pass_rate={verify['pass_rate'] if verify else 'n/a'}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
