# Source audit — 2026-12-04

This pass asked two questions of every source already configured: **does it
carry anything the published playlist would lose**, and **does the sample it
contributes actually play**. It also searched for new sources, and for a WGAL
door that is live rather than a stored replay.

The measurement is now a repository tool, not a one-off:
`python scripts/source_audit.py --probe 6` reads each source's cached copy the
way the scraper does (including `include_groups` / `exclude_groups`), subtracts
the siblings, and deep-probes a sample. Reports land in
`playlists/checks/` or any path you pass to `--markdown` / `--json`.

## How a source was judged

The published playlist is the **output**, so "how much of this source is in the
corpus" is tautological — every surviving link is there because the source put
it there. The useful question is marginal:

- **pub** — this source's unique addresses that are in `playlists/PremiumTV_all.m3u`.
- **excl** — of those, the addresses **no other configured source carries**.
  This is what the playlist would lose if the source were removed.
- **exname** — the same test on normalised channel names, so a source that only
  re-hosts a channel at a new address is not credited with coverage.
- **health** — a deep sample (master → variant → media segment) of six feeds per
  source. It is evidence about *that sample from that host*, not a verdict: a
  geo-blocked provider fails from the wrong region while working fine for
  viewers (Pluto and Plex both failed here and both answer in their own region).

Corpus at measurement: **27,610 unique addresses / 16,541 channel names** in
`playlists/PremiumTV_all.m3u`.

## The table

| source | entries | unique | pub | excl | exname | health | verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `local-channels` | 6 | 6 | 5 | 5 | 5 | ok (6/6) | **distinct** — sole published source for 5 of its 5 live address(es) |
| `priority-channels` | 18 | 18 | 18 | 7 | 3 | ok (6/6) | **distinct** — sole published source for 7 of its 18 live address(es) |
| `ae-networks` | 51 | 51 | 51 | 32 | 16 | ok (6/6) | **distinct** — sole published source for 32 of its 51 live address(es) |
| `curated-channels` | 1 | 1 | 1 | 1 | 0 | ok (1/1) | **distinct** — sole published source for 1 of its 1 live address(es) |
| `aria` | 231 | 219 | 219 | 0 | 0 | partial (3/6) | **redundant** — 219 live address(es), all also carried by a sibling source |
| `aria-plus` | 2040 | 1983 | 1983 | 1656 | 753 | weak (1/6) | **distinct** — sole published source for 1656 of its 1983 live address(es) |
| `doms9` | 478 | 478 | 478 | 88 | 19 | weak (2/6) | **distinct** — sole published source for 88 of its 478 live address(es) |
| `doms9-events` | 294 | 294 | 294 | 0 | 0 | failing (0/6) | **redundant** — 294 live address(es), all also carried by a sibling source |
| `xtemus` | 112 | 112 | 112 | 112 | 43 | weak (2/6) | **distinct** — sole published source for 112 of its 112 live address(es) |
| `iptv-org` | 11466 | 11466 | 11466 | 7131 | 5864 | partial (4/6) | **distinct** — sole published source for 7131 of its 11466 live address(es) |
| `free-tv` | 2190 | 2166 | 2166 | 1300 | 731 | partial (3/6) | **distinct** — sole published source for 1300 of its 2166 live address(es) |
| `pluto-us` | 459 | 459 | 459 | 459 | 86 | failing (0/6) | **distinct** — sole published source for 459 of its 459 live address(es) |
| `aria-overseas` | 42 | 42 | 42 | 22 | 4 | ok (6/6) | **distinct** — sole published source for 22 of its 42 live address(es) |
| `vbskycn-iptv` | 319 | 317 | 317 | 313 | 20 | partial (4/6) | **distinct** — sole published source for 313 of its 317 live address(es) |
| `m3upt` | 447 | 447 | 447 | 346 | 312 | partial (4/6) | **distinct** — sole published source for 346 of its 447 live address(es) |
| `tdtchannels` | 576 | 576 | 576 | 332 | 230 | partial (3/6) | **distinct** — sole published source for 332 of its 576 live address(es) |
| `nexonic-iptv` | 4458 | 4458 | 4458 | 692 | 72 | ok (5/6) | **distinct** — sole published source for 692 of its 4458 live address(es) |
| `samsung-tv-plus` | 2690 | 2690 | 2690 | 2680 | 757 | ok (6/6) | **distinct** — sole published source for 2680 of its 2690 live address(es) |
| `plex-live` | 2852 | 2852 | 2852 | 2852 | 273 | ok (6/6) | **distinct** — sole published source for 2852 of its 2852 live address(es) |
| `roku-channel` | 254 | 254 | 254 | 250 | 74 | ok (6/6) | **distinct** — sole published source for 250 of its 254 live address(es) |
| `tubi-live` | 277 | 277 | 277 | 274 | 90 | ok (6/6) | **distinct** — sole published source for 274 of its 277 live address(es) |
| `localnow` | 542 | 542 | 0 | 0 | 5 | ok (6/6) | **pending** — newly configured: its sample plays, but nothing is in the published playlist until the next scrape |
| `vizio-watchfree` | 482 | 478 | 10 | 10 | 8 | ok (6/6) | **distinct** — sole published source for 10 of its 10 live address(es) |
| `lg-channels` | 200 | 182 | 15 | 10 | 3 | ok (6/6) | **distinct** — sole published source for 10 of its 15 live address(es) |

## What the audit says

**Pulling their weight (distinct, and healthy).** `iptv-org` is the backbone:
7,131 of its 11,466 published addresses are the only copy in the playlist, and
4 of 6 sampled feeds played. `aria-plus` (1,656 exclusive), `samsung-tv-plus`
(2,680), `plex-live` (2,852), `free-tv` (1,300), `tubi-live` (274),
`roku-channel` (250), `nexonic-iptv` (692), `m3upt` (346), `tdtchannels` (332),
`vbskycn-iptv` (313) and the curated local/priority/A&E files are all net
additions rather than re-hosts.

**Redundant, but not useless.** `aria` publishes 219 addresses that a sibling
also carries — it is effectively `aria-plus`'s smaller file. `doms9-events`
publishes 294 that siblings carry; it exists for the live-events path, where the
gate re-probes every event feed, so its value is fixture grouping rather than
coverage. Both are kept as resilience, not counted as coverage.

**Thin but distinct.** `xtemus` publishes all 112 of its addresses uniquely, yet
only 2 of 6 sampled feeds produced media here; the source notes already record a
9.8% working rate on the 2026-11-25 run. It earns its place only through
channels nothing else lists, and the daily link check is what keeps it honest.

**Health is regional, not a verdict.** `pluto-us` and `plex-live` failed every
sample from this host while both were 8/8 on an earlier host on the same day.
That is geo-gating, not death. The audit therefore never downgrades a source's
contribution because a probe failed; the separate `health` column says so.

**New sources measured.** Against the same corpus, before configuration:

| candidate | entries | names new to corpus | deep sample | decision |
| --- | ---: | ---: | ---: | --- |
| Local Now (`apsattv.com/localnow.m3u`) | 542 | 371 | 8/8 | **added** |
| Vizio WatchFree+ (`apsattv.com/vizio.m3u`) | 482 | 124 | 8/8 | **added** |
| LG Channels (`lg-playlist-generator`) | 200 | 34 | 8/8 | **added**, with its guide |
| Xumo (`apsattv.com/xumo.m3u`) | 389 | 72 | 8/8 | held back — next candidate, adds US FAST overlap |
| Whale TV+ (`apsattv.com/whaletvplus_all.m3u`) | 360 | 165 | 6/8 | held back — international, weaker sample |
| STIRR (`iptv-org` stream file) | 65 | 16 | 8/8 | held back — 44 of 65 already carried |
| TCL TV+ (`apsattv.com/tcl.m3u`) | 593 | 500 | 3/8 | rejected — names carry a `tcl` suffix and half the sample is dead |

`apsattv.com` is the open multi-provider directory found in this pass; it is the
same class of source as the repository's existing generator sources, not a page
that resolves streams inside a player. Each added list is imported as a file and
every link still goes through the normal scrape check.

## WGAL — the live door

The local source previously carried two WGAL doors: a signed Hearst/Uplynk
CloudFront address and a Local Now (Amagi) address. The Local Now door is a
hyperlocal channel that schedules recent newscasts between live hours, so it was
never proof of a live simulcast.

Reading the player on [wgal.com/nowcast](https://www.wgal.com/nowcast) exposed
the station's own Uplynk **channel** address:

```
https://content.uplynk.com/channel/f5877ccccf92471fb30e7c8dbfff9b36.m3u8
```

It has no signature and no expiry. On 2026-12-04 it answered 200 with a live
master (540p and 720p variants), and a 20-second re-read of the 720p media
playlist advanced `#EXT-X-MEDIA-SEQUENCE` from 0 to 4, carried a fresh
`#EXT-X-PROGRAM-DATE-TIME` (11:43:48Z) and served a 1.38 MB segment. That is a
live linear feed, not a stored replay file.

**What it is, honestly:** the station's live channel. During a newscast it is the
newscast; between newscasts the station itself runs its NOWCAST loop. No public
feed carries NBC primetime or the full 24-hour linear signal for free — that is
a rights boundary, not a missing URL. This is the closest thing to "live WGAL"
that exists publicly, and it is the station's own player output.

`playlists/sources/local-channels.m3u` now lists it **first**, with the signed
syndication address and Local Now behind it. `categorize.split_primary_backups`
folds the three into one channel plus `NBC Backups`; a new test asserts the
unsigned station door leads and that all three keep `NBC.us@WGAL`.

## Repository changes

- `scripts/source_audit.py` — the repeatable measurement, with `tests/test_source_audit.py`.
- `sources.json` — added `localnow`, `vizio-watchfree` and `lg-channels`, each
  with the measured numbers in its note; added the LG guide to `epg_sources.fixed`.
- `playlists/sources/local-channels.m3u` — WGAL's unsigned live channel first.
- Cached copies of the three new sources, so the audit and the scrape have a
  local fallback on the first run.
- No source was removed or disabled on the strength of this host's probe: the
  daily scrape and link check remain the authority for removing links.

The published playlists pick the new and changed sources up on the next scrape;
nothing here hand-edits a generated playlist.
