# Source audit — 2026-12-30

This audit re-measures every enabled source against the published corpus and
deep-probes a sample of each source's feeds. It follows the Order A link-triage
work for issue #210 and the release cut to 1.1.48. No source was added,
demoted or disabled by this pass; the table and the discovery status below are
the record of what is currently tried, kept and dropped.

Command: `python3 scripts/source_audit.py --probe 6 --workers 16`

Corpus at measurement: **31,923 unique addresses / 17,037 channel names** in
`playlists/PremiumTV_all.m3u` (scrape run `20261230T141443Z-3623`).

## How each source is judged

`scripts/source_audit.py` reads each source's cached copy the way the scraper
does (including `include_groups` / `exclude_groups`) and subtracts its siblings:

- **entries / unique** — what the source lists and how many distinct addresses
  it carries after its own filters.
- **pub** — this source's unique addresses that are in
  `playlists/PremiumTV_all.m3u`.
- **excl** — of those, the addresses **no other configured source carries**.
  This is the feeds the published playlist would lose if the source were
  removed.
- **exname** — the same test on normalised channel names, so a source that only
  re-hosts a channel under a new address is not credited as coverage.
- **health** — a deep sample (master → variant → media segment) of six feeds
  per source, from this probe host. It is evidence about the sample, never a
  verdict on the provider: geo-blocked providers fail from the wrong region.

## The table

| source | entries | unique | pub | excl | exname | health | verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `local-channels` | 5 | 5 | 5 | 5 | 5 | ok (5/5) | **distinct** — sole published source for 5 of its 5 live address(es) |
| `priority-channels` | 24 | 24 | 24 | 14 | 2 | ok (5/6) | **distinct** — sole published source for 14 of its 24 live address(es) |
| `ae-networks` | 51 | 51 | 51 | 19 | 16 | ok (6/6) | **distinct** — sole published source for 19 of its 51 live address(es) |
| `curated-channels` | 1205 | 1205 | 1205 | 1138 | 3 | ok (6/6) | **distinct** — sole published source for 1138 of its 1205 live address(es) |
| `aria` | 266 | 260 | 260 | 0 | 0 | ok (6/6) | **redundant** — 260 live address(es), all also carried by a sibling source |
| `aria-plus` | 2061 | 2006 | 2006 | 1629 | 749 | weak (2/6) | **distinct** — sole published source for 1629 of its 2006 live address(es) |
| `doms9` | 235 | 235 | 235 | 120 | 80 | ok (5/6) | **distinct** — sole published source for 120 of its 235 live address(es) |
| `xtemus` | 112 | 112 | 112 | 112 | 42 | weak (2/6) | **distinct** — sole published source for 112 of its 112 live address(es) |
| `iptv-org` | 11201 | 11201 | 11201 | 5304 | 4378 | partial (3/6) | **distinct** — sole published source for 5304 of its 11201 live address(es) |
| `free-tv` | 2202 | 2178 | 2178 | 1373 | 781 | weak (2/6) | **distinct** — sole published source for 1373 of its 2178 live address(es) |
| `pluto-us` | 472 | 472 | 472 | 472 | 79 | ok (6/6) | **distinct** — sole published source for 472 of its 472 live address(es) |
| `aria-overseas` | 41 | 41 | 41 | 20 | 3 | ok (6/6) | **distinct** — sole published source for 20 of its 41 live address(es) |
| `vbskycn-iptv` | 287 | 285 | 285 | 279 | 20 | ok (6/6) | **distinct** — sole published source for 279 of its 285 live address(es) |
| `m3upt` | 472 | 471 | 471 | 376 | 318 | ok (5/6) | **distinct** — sole published source for 376 of its 471 live address(es) |
| `tdtchannels` | 575 | 575 | 575 | 299 | 209 | weak (1/6) | **distinct** — sole published source for 299 of its 575 live address(es) |
| `nexonic-iptv` | 6437 | 6437 | 6437 | 1512 | 365 | ok (6/6) | **distinct** — sole published source for 1512 of its 6437 live address(es) |
| `samsung-tv-plus` | 5170 | 5170 | 5170 | 5114 | 1058 | ok (5/6) | **distinct** — sole published source for 5114 of its 5170 live address(es) |
| `plex-live` | 2876 | 2876 | 2876 | 2876 | 113 | failing (0/6) | **distinct** — sole published source for 2876 of its 2876 live address(es) |
| `roku-channel` | 267 | 267 | 267 | 263 | 64 | ok (6/6) | **distinct** — sole published source for 263 of its 267 live address(es) |
| `tubi-live` | 177 | 177 | 177 | 174 | 14 | partial (3/6) | **distinct** — sole published source for 174 of its 177 live address(es) |
| `localnow` | 542 | 542 | 542 | 542 | 363 | ok (6/6) | **distinct** — sole published source for 542 of its 542 live address(es) |
| `vizio-watchfree` | 482 | 478 | 478 | 478 | 94 | ok (6/6) | **distinct** — sole published source for 478 of its 478 live address(es) |
| `lg-channels` | 207 | 189 | 189 | 183 | 31 | ok (6/6) | **distinct** — sole published source for 183 of its 189 live address(es) |
| `iptv-com` | 1215 | 1215 | 1215 | 6 | 0 | partial (3/6) | **distinct** — sole published source for 6 of its 1215 live address(es) |

## What the audit says

- **Pulling their weight:** every source above except `aria` is `distinct` —
  it owns at least one published address no sibling carries. The largest
  exclusive contributions are `samsung-tv-plus` (5,114), `iptv-org` (5,304),
  `plex-live` (2,876), `aria-plus` (1,629), `nexonic-iptv` (1,512), `free-tv`
  (1,373), `curated-channels` (1,138) and `localnow` (542).
- **Redundant:** `aria` carries 260 live addresses, all also carried by a
  sibling (`aria-plus` / `aria-overseas`). It stays enabled; this audit does
  not authorize disabling it.
- **Thin but distinct:** `local-channels`, `priority-channels` and
  `ae-networks` are small, hand-curated lists with exclusive names;
  `iptv-com` has 1,215 entries but only 6 exclusive addresses and no exclusive
  names, so its value is redundancy rather than new coverage.
- **Health is a probe-host sample:** `plex-live` sampled 0/6 from this VM
  (Plex geo-blocks this host; its published feeds play in their region), and
  `aria-plus`, `free-tv`, `xtemus` (2/6), `tdtchannels` (1/6), `iptv-org`,
  `tubi-live`, `iptv-com` (3/6) are partial or weak here. Treat these as sample
  evidence, not demotion grounds; the last 2026-12-22 audit saw the same
  probe-host limitation.
- **Not audited here:** the three environment-gated feeds (`eja-tv-feed`,
  `stepdaddylivehd-instance`, `dlive-sx-feed`) remain unconfigured (no URL
  secret) and were skipped, as `source_audit.py` intends. Approved discovery
  sources are merged at scrape time and are reported in the next section.

## New sources tried, kept and dropped

No new source was added in this pass (`sources.json` was last changed
2026-12-15). The record below covers the discovery candidates and approved
sources tried since the 2026-12-22 audit, with their latest discovery verdict
and their status in scrape run `20261230T141443Z-3623`.

### Kept (enabled and carrying working feeds)

| source | how it was tried | entries found | alive | dead | unverified | status |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `matthuisman-mjh` | monthly discovery, promoted 2026-12-02 (score 84.2, 11/12 sample working) | 278 | 107 | 8 | 24 | kept |
| `BDIX-IPTV` | monthly discovery, promoted 2026-12-02 (score 79.0, 10/12 sample working) | 1566 | 1332 | 153 | 44 | kept |
| `israel-tv-plus` | monthly discovery, promoted 2026-11-01 (score 84.1, 10/12 sample working) | 497 | 361 | 9 | 69 | kept |
| `VIP-m3u-playlist` | monthly discovery, promoted 2026-11-01 (score 74.3, 11/12 sample working) | 211 | 209 | 1 | 0 | kept |
| `openstream` | monthly discovery, promoted 2026-10-01 (score 88.4, 12/12 sample working) | 5428 | 5024 | 267 | 35 | kept |
| `xN1ckuz/OpenIPTVItaly` | discovery candidate added 2026-12-23 (stale file; 4-working/6-geo-blocked sample) | — | — | — | — | kept as candidate, sampled monthly; not merged until its commits resume |

### Dropped / not promoted

| source | how it was tried | outcome |
| --- | --- | --- |
| `m3u` | monthly discovery, promoted 2026-10-01 (score 88.3) | disabled in `approved-sources.json` |
| `doms9-events` | configured source with three-strike verification failure | disabled in `sources.json` (not fetched) |
| `Fanmingming-Live` | monthly discovery seed | rejected, score 28.4 (last checked 2026-10-01) |
| `YanG-Gather` | monthly discovery seed | rejected, score 16.7, 0/12 sample working |
| `ZeroStreams` | monthly discovery seed | rejected, score 26.4, 0/12 sample working |
| `TVPub` | monthly discovery (GitHub search) | rejected, score 19.5, 0/12 sample working |
| `iptvnator` | monthly discovery (GitHub search) | rejected, score 20.2, only 2 new links, 0/2 working |
| `IPTV_Master` | monthly discovery (GitHub search) | rejected, response is not an M3U playlist |
| `KaiTai-Live` | monthly discovery (GitHub search) | rejected, score 13.3, 1/12 sample working |
| `new` | monthly discovery (GitHub search) | rejected, score 54.5, 25% working sample (needs 30%) |
| `cathode`, `DF_IPTV`, `mrgrify-clean` | earlier discovery runs | rejected (scores 31.5, 37.7, 48.4) |
| `pluto-playlist` | earlier discovery run | rejected, not a playlist |

### Watch / not yet promoted

`Akiraleal-IPTV` (watch, scores 61.1 and 67.9), `Public_Iptv_Channels` (watch,
score 49.0), `TianmuTNT-IPTV` (promote verdict 55.1, not auto-promoted under
the two-per-run cap), `lls-ws.github.io` (promote verdict 72.7, not
auto-promoted) and `dhanytv` (promote verdict 71.3, not auto-promoted) stay out
of the published sources until a later discovery run promotes them and the
daily link check verifies them.
