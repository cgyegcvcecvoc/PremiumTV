#!/usr/bin/env python3
"""Measure whether each configured source pulls its weight.

A source is only worth importing if it carries something the published corpus
would otherwise lose, and if the links it carries actually answer. Those are two
different questions, and the repository had no single command that answered both
for the sources already configured (``discover.py`` measures *candidates*,
``health_report.py`` reports on one scraper run, ``link_check.py`` checks links).

This audit reads the cached copy of every enabled source, the same way the
scraper does (including ``include_groups`` / ``exclude_groups``), and reports:

* **entries / unique** - what the file lists, after the source's own filters;
* **published** - unique addresses already in ``playlists/PremiumTV_all.m3u``,
  i.e. links that survived the scrape's checks and deduplication;
* **exclusive** - of those, the addresses no other configured source carries.
  This is the marginal contribution: the published feeds that would disappear
  if this source were removed. It is the strongest offline signal there is;
* **excl. name** - the same test on normalised channel names, so a source that
  only re-hosts a channel under a new address is not credited as coverage;
* **probe** - an optional deep sample (master -> variant -> media segment) using
  the same verifier as ``link_check.py``, because a link can be published and
  still be dead at the provider.

Why not "new to the corpus" alone: the corpus is the *output*, so every source's
surviving links are in it by construction. Comparing a source with the union it
helped build says nothing. Subtracting the source (and asking which addresses no
sibling also carries) is what shows redundancy.

The verdict is deliberately conservative and explainable:

    distinct      owns published feeds no other source carries
    redundant     publishes feeds, but siblings also carry them
    overlapping   nothing it lists is published at all
    pending       newly configured; its sample plays but no run has published it yet
    unchecked     no cached copy in this checkout

Health is reported separately from contribution: a deep probe run from one
machine cannot tell a dead provider from a geo-blocked one, so `health` is
advisory evidence about the sample, never the reason a source is called bad.

Usage:

    python scripts/source_audit.py
    python scripts/source_audit.py --probe 8
    python scripts/source_audit.py --probe 8 --markdown playlists/checks/SOURCE-AUDIT.md
    python scripts/source_audit.py --json /tmp/source-audit.json

Exit status is 0 for a completed audit. A weak source is a finding, not a build
failure: the daily scrape and link check are what remove links, not this report.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import link_check  # noqa: E402  (the same deep verifier the daily check uses)
import scraper  # noqa: E402  (the same parser and group filters the scrape uses)

CORPUS = ROOT / "playlists" / "PremiumTV_all.m3u"
SOURCES_DIR = ROOT / "playlists" / "sources"

# Words that describe a feed, not a channel: stripping them lets "WGAL 8 (NBC)"
# and "WGAL 8 (720p)" compare equal, and keeps quality markers out of names.
NOISE = re.compile(
    r"\b(1080p|1080i|720p|576p|480p|4k|uhd|fhd|hd|sd|backup|backups|geo[- ]?blocked|"
    r"east|west|usa|us|uk|ca|au|live|channel)\b", re.IGNORECASE)
PARENS = re.compile(r"\([^)]*\)")


def normalize_name(name: str) -> str:
    """A comparison key for a channel name, not a display name."""
    value = PARENS.sub(" ", str(name or "").lower())
    value = NOISE.sub(" ", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return " ".join(value.split())


def corpus_index(path: Path = CORPUS) -> tuple[set[str], set[str]]:
    """Published URLs and normalised channel names."""
    urls: set[str] = set()
    names: set[str] = set()
    if not path.is_file():
        return urls, names
    parsed, _epg = scraper.parse_m3u(
        path.read_text(encoding="utf-8", errors="replace"), "corpus")
    for channel in parsed:
        if channel.url:
            urls.add(channel.url)
        key = normalize_name(channel.name)
        if key:
            names.add(key)
    return urls, names


def source_path(src: dict, sources_dir: Path = SOURCES_DIR) -> Path | None:
    """The cached copy the scraper would read, or None when this checkout has none."""
    local = src.get("local_path")
    if local and (ROOT / local).is_file():
        return ROOT / local
    guess = sources_dir / f"{src.get('name', '')}.m3u"
    return guess if guess.is_file() else None


def load_source_channels(src: dict, sources_dir: Path = SOURCES_DIR):
    """Parse a source exactly as the scrape does, then apply its group filters.

    Returns ``(channels, path, removed, groups)``. A source with no cached copy
    returns ``([], None, 0, [])`` so the audit can name it instead of silently
    treating it as empty.
    """
    path = source_path(src, sources_dir)
    if path is None:
        return [], None, 0, []
    channels, _epg = scraper.parse_m3u(
        path.read_text(encoding="utf-8", errors="replace"), src.get("name", "?"))
    channels, removed, groups = scraper.filter_source_groups(channels, src)
    return channels, path, removed, groups


def keys_of(channels) -> tuple[set[str], set[str]]:
    """The URL and normalised-name keys a source offers."""
    urls = {channel.url for channel in channels if channel.url}
    names = {normalize_name(channel.name) for channel in channels if channel.name}
    names.discard("")
    return urls, names


def owners(by_source: dict[str, tuple[set[str], set[str]]]) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """Map each address and name to the sources that carry it."""
    url_owners: dict[str, set[str]] = {}
    name_owners: dict[str, set[str]] = {}
    for name, (urls, names) in by_source.items():
        for url in urls:
            url_owners.setdefault(url, set()).add(name)
        for key in names:
            name_owners.setdefault(key, set()).add(name)
    return url_owners, name_owners


def measure(urls: set[str], names: set[str], corpus_urls: set[str], corpus_names: set[str],
            url_owners: dict[str, set[str]], name_owners: dict[str, set[str]],
            source: str) -> dict:
    """Contribution of one source, with its siblings subtracted."""
    published = urls & corpus_urls
    exclusive = {url for url in published if url_owners.get(url) == {source}}
    exclusive_names = {key for key in names
                       if key in corpus_names and name_owners.get(key) == {source}}
    return {
        "unique": len(urls),
        "published": len(published),
        "exclusive": len(exclusive),
        "exclusive_names": len(exclusive_names),
        "unpublished": len(urls - corpus_urls),
        "names": len(names),
        "_urls": urls,
        "_names": names,
    }


def verdict(row: dict, probe: dict | None = None) -> tuple[str, str]:
    """A conservative, explainable judgement of one source's contribution."""
    if row.get("entries") is None:
        return "unchecked", "no cached copy in this checkout"
    if not row["entries"]:
        return "overlapping", "lists no channels after its filters"

    working = (probe or {}).get("statuses", {}).get("working", 0)
    if not row["published"] and working:
        return "pending", ("newly configured: its sample plays, but nothing is in the "
                           "published playlist until the next scrape")

    if row["exclusive"] >= 5 or (row["published"] and row["exclusive"] / row["published"] >= 0.5):
        return "distinct", (f"sole published source for {row['exclusive']} of its "
                            f"{row['published']} live address(es)")
    if row["published"]:
        return "redundant", (f"{row['published']} live address(es), all also carried "
                             f"by a sibling source")
    if row["unique"]:
        return "overlapping", (f"none of its {row['unique']} address(es) is in the "
                               f"published playlist")
    return "overlapping", "lists no usable address"


def health(probe: dict | None) -> tuple[str, str]:
    """How the sample answered *from this host* - never a verdict on the source."""
    if not probe or not probe.get("sample"):
        return "not probed", "run with --probe N for a sample"
    statuses = probe["statuses"]
    working = statuses.get("working", 0)
    sample = probe["sample"]
    ratio = working / sample
    detail = f"{working}/{sample} sampled feeds produced media here"
    if ratio >= 0.8:
        return "ok", detail
    if ratio >= 0.5:
        return "partial", detail
    if working:
        return "weak", detail
    return "failing", detail + "; geo-blocking or this host cannot reach it"


def probe_sample(channels, count: int, timeout: float, workers: int) -> dict:
    """Deep-check an evenly spaced sample of a source's unique feeds."""
    if count <= 0 or not channels:
        return {"sample": 0, "statuses": {}}
    unique: dict[str, object] = {}
    for channel in channels:
        if channel.url:
            unique.setdefault(channel.url, channel)
    feeds = list(unique.values())
    step = max(1, len(feeds) // count)
    picks = feeds[::step][:count]
    limiter = scraper.HostLimiter(4)
    statuses: dict[str, int] = {}
    failures = []
    with cf.ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = {
            pool.submit(link_check.verify_link, channel, timeout, 0, True, limiter): channel
            for channel in picks
        }
        for future in cf.as_completed(futures):
            channel = futures[future]
            try:
                result = future.result()
                status = "dead" if result.get("status") == "offline" else result.get("status", "unreachable")
            except Exception:  # verify_link never raises; a bug here must not stop the audit
                status = "error"
            statuses[status] = statuses.get(status, 0) + 1
            if status != "working":
                failures.append({"name": channel.name, "status": status})
    return {"sample": len(picks), "statuses": statuses, "failures": failures[:5]}


def run_audit(sources: list[dict], corpus_urls: set[str], corpus_names: set[str],
              probe: int = 0, timeout: float = 8.0, workers: int = 16) -> list[dict]:
    """Measure every source, in configured order."""
    parsed: dict[str, list] = {}
    loaded: dict[str, dict] = {}
    by_source: dict[str, tuple[set[str], set[str]]] = {}
    rows: list[dict] = []

    for src in sources:
        name = src.get("name", "?")
        channels, path, removed, groups = load_source_channels(src)
        loaded[name] = {"removed": removed, "groups": groups,
                        "path": str(path.relative_to(ROOT)) if path else ""}
        if path is None:
            rows.append({"name": name, "type": src.get("type", ""), "entries": None,
                         "unique": 0, "published": 0, "exclusive": 0,
                         "exclusive_names": 0, "unpublished": 0, "names": 0, **loaded[name]})
            continue
        parsed[name] = channels
        by_source[name] = keys_of(channels)
        rows.append({"name": name, "type": src.get("type", ""), "entries": len(channels),
                     **loaded[name]})

    url_owners, name_owners = owners(by_source)
    for row in rows:
        if row["name"] not in by_source:
            continue
        urls, names = by_source[row["name"]]
        row.update(measure(urls, names, corpus_urls, corpus_names,
                           url_owners, name_owners, row["name"]))

    if probe:
        for row in rows:
            if row["name"] in parsed:
                row["probe"] = probe_sample(parsed[row["name"]], probe, timeout, workers)

    for row in rows:
        name, why = verdict(row, row.get("probe"))
        row["verdict"] = name
        row["why"] = why
        row["health"], row["health_why"] = health(row.get("probe"))
    return rows


def table(rows: list[dict]) -> str:
    """A plain-text table that reads the same in a terminal and a report."""
    lines = [f"{'source':22} {'ent':>6} {'uniq':>6} {'pub':>6} {'excl':>6} {'exname':>7} "
             f"{'health':>12}  verdict"]
    for row in rows:
        probe = row.get("probe") or {}
        statuses = probe.get("statuses") or {}
        sample = probe.get("sample") or 0
        probed = (f"{row['health']} {statuses.get('working', 0)}/{sample}" if sample
                  else "not probed")
        entries = row.get("entries")
        lines.append(
            f"{row['name'][:22]:22} {entries if entries is not None else '-':>6} "
            f"{row['unique']:>6} {row['published']:>6} {row['exclusive']:>6} "
            f"{row['exclusive_names']:>7} {probed:>12}  "
            f"{row['verdict']}: {row['why']}")
    return "\n".join(lines)


def markdown(rows: list[dict], title: str) -> str:
    """A Markdown report for the docs or playlists/checks directory."""
    out = [f"# {title}", "",
           "Generated by `python scripts/source_audit.py`. `pub` counts this source's",
           "unique addresses that are in `playlists/PremiumTV_all.m3u`; `excl` counts the",
           "ones **no sibling source also carries** - the feeds the playlist would lose if",
           "this source were removed. `exname` is the same test on normalised channel names.",
           "`health` is a deep sample (`master -> variant -> media segment`) run from the",
           "machine that ran the audit. Geo-blocked providers look failing from the wrong",
           "region, so health is evidence about the sample, never a verdict on the source.", "",
           "| source | entries | unique | pub | excl | exname | health | verdict |",
           "| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |"]
    for row in rows:
        probe = row.get("probe") or {}
        statuses = probe.get("statuses") or {}
        sample = probe.get("sample") or 0
        probed = (f"{row['health']} ({statuses.get('working', 0)}/{sample})" if sample
                  else "not probed")
        entries = row.get("entries")
        out.append(f"| `{row['name']}` | {entries if entries is not None else '—'} | {row['unique']} | "
                   f"{row['published']} | {row['exclusive']} | {row['exclusive_names']} | "
                   f"{probed} | **{row['verdict']}** — {row['why']} |")
    return "\n".join(out) + "\n"


def public_rows(rows: list[dict]) -> list[dict]:
    """Rows without the private comparison sets, for JSON output."""
    return [{key: value for key, value in row.items() if not key.startswith("_")}
            for row in rows]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--sources", default=str(ROOT / "sources.json"),
                        help="sources.json to read (default: the repository's)")
    parser.add_argument("--corpus", default=str(CORPUS),
                        help="published playlist to compare against")
    parser.add_argument("--probe", type=int, default=0, metavar="N",
                        help="deep-check N evenly spaced feeds per source (0 = counts only)")
    parser.add_argument("--timeout", type=float, default=8.0, help="per-feed timeout in seconds")
    parser.add_argument("--workers", type=int, default=16, help="concurrent sample checks")
    parser.add_argument("--json", metavar="PATH", help="write the machine-readable result here")
    parser.add_argument("--markdown", metavar="PATH", help="write a Markdown report here")
    parser.add_argument("--title", default="Source audit", help="Markdown report title")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    config = json.loads(Path(args.sources).read_text(encoding="utf-8"))
    sources = [src for src in config.get("sources", [])
               if src.get("enabled", True) and not src.get("url_env")]
    corpus_path = Path(args.corpus)
    corpus_urls, corpus_names = corpus_index(corpus_path)
    rows = run_audit(sources, corpus_urls, corpus_names,
                     probe=args.probe, timeout=args.timeout, workers=args.workers)
    label = corpus_path.relative_to(ROOT) if ROOT in corpus_path.parents else corpus_path
    print(f"corpus: {len(corpus_urls)} unique addresses, {len(corpus_names)} channel names ({label})")
    print(table(rows))
    if args.json:
        Path(args.json).write_text(json.dumps(public_rows(rows), indent=1), encoding="utf-8")
        print(f"\nwrote {args.json}")
    if args.markdown:
        Path(args.markdown).write_text(markdown(public_rows(rows), args.title), encoding="utf-8")
        print(f"wrote {args.markdown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
