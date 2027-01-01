# Source audit — 2026-12-31

Command: `python3 scripts/source_audit.py --probe 6 --workers 16`.

Corpus at measurement: 31923 unique addresses, 17037 channel names (playlists/PremiumTV_all.m3u).

The measurements below are the unmodified output of that command, formatted as
Markdown. Every deep sample was 0/N in this restricted-network environment;
health is probe-host evidence, not a verdict that a provider is dead. No source
was added, demoted or disabled by this audit.

## Source measurements

| source | entries | unique | pub | excl | exname | health | verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `local-channels` | 5 | 5 | 5 | 5 | 5 | failing (0/5) | **distinct** — sole published source for 5 of its 5 live address(es) |
| `priority-channels` | 24 | 24 | 24 | 14 | 2 | failing (0/6) | **distinct** — sole published source for 14 of its 24 live address(es) |
| `ae-networks` | 51 | 51 | 51 | 19 | 16 | failing (0/6) | **distinct** — sole published source for 19 of its 51 live address(es) |
| `curated-channels` | 1205 | 1205 | 1205 | 1138 | 3 | failing (0/6) | **distinct** — sole published source for 1138 of its 1205 live address(es) |
| `aria` | 266 | 260 | 260 | 0 | 0 | failing (0/6) | **redundant** — 260 live address(es), all also carried by a sibling source |
| `aria-plus` | 2061 | 2006 | 2006 | 1629 | 749 | failing (0/6) | **distinct** — sole published source for 1629 of its 2006 live address(es) |
| `doms9` | 235 | 235 | 235 | 120 | 80 | failing (0/6) | **distinct** — sole published source for 120 of its 235 live address(es) |
| `xtemus` | 112 | 112 | 112 | 112 | 42 | failing (0/6) | **distinct** — sole published source for 112 of its 112 live address(es) |
| `iptv-org` | 11201 | 11201 | 11201 | 5304 | 4378 | failing (0/6) | **distinct** — sole published source for 5304 of its 11201 live address(es) |
| `free-tv` | 2202 | 2178 | 2178 | 1373 | 781 | failing (0/6) | **distinct** — sole published source for 1373 of its 2178 live address(es) |
| `pluto-us` | 472 | 472 | 472 | 472 | 79 | failing (0/6) | **distinct** — sole published source for 472 of its 472 live address(es) |
| `aria-overseas` | 41 | 41 | 41 | 20 | 3 | failing (0/6) | **distinct** — sole published source for 20 of its 41 live address(es) |
| `vbskycn-iptv` | 287 | 285 | 285 | 279 | 20 | failing (0/6) | **distinct** — sole published source for 279 of its 285 live address(es) |
| `m3upt` | 472 | 471 | 471 | 376 | 318 | failing (0/6) | **distinct** — sole published source for 376 of its 471 live address(es) |
| `tdtchannels` | 575 | 575 | 575 | 299 | 209 | failing (0/6) | **distinct** — sole published source for 299 of its 575 live address(es) |
| `nexonic-iptv` | 6437 | 6437 | 6437 | 1512 | 365 | failing (0/6) | **distinct** — sole published source for 1512 of its 6437 live address(es) |
| `samsung-tv-plus` | 5170 | 5170 | 5170 | 5114 | 1058 | failing (0/6) | **distinct** — sole published source for 5114 of its 5170 live address(es) |
| `plex-live` | 2876 | 2876 | 2876 | 2876 | 113 | failing (0/6) | **distinct** — sole published source for 2876 of its 2876 live address(es) |
| `roku-channel` | 267 | 267 | 267 | 263 | 64 | failing (0/6) | **distinct** — sole published source for 263 of its 267 live address(es) |
| `tubi-live` | 177 | 177 | 177 | 174 | 14 | failing (0/6) | **distinct** — sole published source for 174 of its 177 live address(es) |
| `localnow` | 542 | 542 | 542 | 542 | 363 | failing (0/6) | **distinct** — sole published source for 542 of its 542 live address(es) |
| `vizio-watchfree` | 482 | 478 | 478 | 478 | 94 | failing (0/6) | **distinct** — sole published source for 478 of its 478 live address(es) |
| `lg-channels` | 207 | 189 | 189 | 183 | 31 | failing (0/6) | **distinct** — sole published source for 183 of its 189 live address(es) |
| `iptv-com` | 1215 | 1215 | 1215 | 6 | 0 | failing (0/6) | **distinct** — sole published source for 6 of its 1215 live address(es) |

## Daily audit coverage (2026-12-01 through 2026-12-31)

This index records which dated audit files exist in this checkout. It does not
turn a missing audit into a health measurement. PR #253 is unmerged and its
2026-12-30 file is not copied into this branch.

| Date | Record |
| --- | --- |
| 2026-12-01 | [`SOURCE-AUDIT-2026-12-01.md`](SOURCE-AUDIT-2026-12-01.md) |
| 2026-12-02 | Not recorded in this checkout |
| 2026-12-03 | [`SOURCE-AUDIT-2026-12-03.md`](SOURCE-AUDIT-2026-12-03.md) |
| 2026-12-04 | [`SOURCE-AUDIT-2026-12-04.md`](SOURCE-AUDIT-2026-12-04.md) |
| 2026-12-05 | Not recorded in this checkout |
| 2026-12-06 | Not recorded in this checkout |
| 2026-12-07 | Not recorded in this checkout |
| 2026-12-08 | Not recorded in this checkout |
| 2026-12-09 | Not recorded in this checkout |
| 2026-12-10 | Not recorded in this checkout |
| 2026-12-11 | Not recorded in this checkout |
| 2026-12-12 | Not recorded in this checkout |
| 2026-12-13 | Not recorded in this checkout |
| 2026-12-14 | Not recorded in this checkout |
| 2026-12-15 | Not recorded in this checkout |
| 2026-12-16 | Not recorded in this checkout |
| 2026-12-17 | Not recorded in this checkout |
| 2026-12-18 | Not recorded in this checkout |
| 2026-12-19 | Not recorded in this checkout |
| 2026-12-20 | Not recorded in this checkout |
| 2026-12-21 | Not recorded in this checkout |
| 2026-12-22 | [`SOURCE-AUDIT-2026-12-22.md`](SOURCE-AUDIT-2026-12-22.md) |
| 2026-12-23 | Not recorded in this checkout |
| 2026-12-24 | Not recorded in this checkout |
| 2026-12-25 | Not recorded in this checkout |
| 2026-12-26 | Not recorded in this checkout |
| 2026-12-27 | Not recorded in this checkout |
| 2026-12-28 | Not recorded in this checkout |
| 2026-12-29 | Not recorded in this checkout |
| 2026-12-30 | PR #253 (unmerged; not included in this branch) |
| 2026-12-31 | [`SOURCE-AUDIT-2026-12-31.md`](SOURCE-AUDIT-2026-12-31.md) |
