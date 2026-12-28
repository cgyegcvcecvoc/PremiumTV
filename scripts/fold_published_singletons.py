#!/usr/bin/env python3
"""Fold one-channel categories in already-published derived playlists.

The scraper runs ``categorize.fold_singleton_groups`` while it builds each
playlist. When the taxonomy changes after a publish, the checked-in country
lists, ``playlists/AE_Channels.m3u`` and ``playlists/Priority_Channels.m3u``
need the same fold again without a full scrape. This tool applies that one rule
to the files on disk:

* read each derived playlist and keep its header and title lines exactly;
* fold one-channel groups with ``categorize.fold_singleton_groups`` (curated
  shelves stay, mapped labels move to their parent shelf, unmapped labels go to
  the Other bucket);
* if anything moved, re-order with ``categorize.order_channels`` and write the
  file back with the same channels, names and URLs.

``playlists/live/USA.m3u`` is not a target: it is mirrored from
``playlists/countries/USA.m3u`` by ``scripts/legacy_sunset.py``.

    python3 scripts/fold_published_singletons.py
    python3 scripts/fold_published_singletons.py --check
    python3 scripts/fold_published_singletons.py --dry-run
    python3 scripts/fold_published_singletons.py playlists/countries/USA.m3u

Exit code with ``--check`` is 1 when a playlist would change.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import categorize  # noqa: E402
import scraper  # noqa: E402

PLAYLISTS = ROOT / "playlists"


def log(msg: str) -> None:
    print(msg, flush=True)


def relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def default_playlists(out_dir: Path = PLAYLISTS) -> list[Path]:
    """The derived playlists this tool folds: A&E, Priority and every country list."""
    targets = [out_dir / "AE_Channels.m3u", out_dir / "Priority_Channels.m3u"]
    targets += sorted((out_dir / "countries").glob("*.m3u"))
    return [path for path in targets if path.is_file()]


def split_preamble(text: str) -> tuple[list[str], str]:
    """Comment lines before the first #EXTINF, and the rest of the playlist."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("#EXTINF"):
            return lines[:index], "\n".join(lines[index:])
    return lines, ""


def fold_text(text: str, path: Path = Path("playlist.m3u")) -> tuple[str, list[tuple[str, str]]]:
    """Return the folded playlist text and the moves, or (text, []) when none."""
    preamble, body = split_preamble(text)
    if not body:
        return text, []
    channels, _ = scraper.parse_m3u(body, path.stem)
    moved = categorize.fold_singleton_groups(channels)
    if not moved:
        return text, []
    ordered = categorize.order_channels(channels)
    lines = list(preamble) + [channel.to_m3u() for channel in ordered]
    return "\n".join(lines) + "\n", moved


def fold_file(path: Path, *, write: bool = True) -> dict:
    """Fold one playlist file, write it when changed, and return a report."""
    text = path.read_text(encoding="utf-8", errors="replace")
    updated, moved = fold_text(text, path)
    changed = updated != text
    if changed and write:
        path.write_text(updated, encoding="utf-8")
    return {
        "file": relative(path),
        "path": path,
        "entries": text.count("#EXTINF"),
        "moves": moved,
        "changed": changed,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*",
                        help="specific playlists to fold (default: AE_Channels.m3u, Priority_Channels.m3u and countries/*.m3u)")
    parser.add_argument("--check", action="store_true",
                        help="write nothing; exit 1 when a playlist is not folded")
    parser.add_argument("--dry-run", action="store_true",
                        help="report what would move without writing")
    args = parser.parse_args(argv)

    if args.files:
        targets = [Path(item) for item in args.files]
    else:
        targets = default_playlists()
    if not targets:
        log("[fold] ERROR: no derived playlists found")
        return 1
    missing = [path for path in targets if not path.is_file()]
    if missing:
        for path in missing:
            log(f"[fold] ERROR: missing playlist {relative(path)}")
        return 1

    write = not (args.check or args.dry_run)
    reports = [fold_file(path, write=write) for path in targets]
    changed = [report for report in reports if report["changed"]]
    for report in changed:
        moves = ", ".join(f"{src} -> {dst}" for src, dst in report["moves"])
        verb = "would move" if not write else "moved"
        log(f"[fold] {report['file']}: {verb} {len(report['moves'])} "
            f"({moves[:240]}{'...' if len(moves) > 240 else ''})")
    log(f"[fold] checked {len(reports)} playlist(s); changed {len(changed)}; "
        f"moves {sum(len(report['moves']) for report in reports)}")
    if args.check and changed:
        for report in changed:
            log(f"[fold] stale: {report['file']} (run scripts/fold_published_singletons.py)")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
