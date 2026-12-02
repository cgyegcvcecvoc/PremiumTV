# Source audit — 2026-12-01

Follow-up to the source measurements taken on 2026-11-30 (captured under
[`playlists/checks/audit-2026-11-30/`](../playlists/checks/audit-2026-11-30/),
which holds the fetched copies of each measured playlist and the analysis
scripts run against them). This file records what the audit found, and what
changed because of it.

## Three defects found and fixed in this pass

### 1. The iptv-org fallback chain was entirely dead

The `index.m3u` iptv-org publishes does **not** exist on the repository's
`master` branch — there is no `index.m3u` there (GitHub Contents API returns
404 for `master` and for `streams/index.m3u`). The file Pages serves lives on
the **`gh-pages`** branch (blob sha `1aa1f0014c2da887a72a08fce78766b6ce7b3544`,
2,676,598 bytes, 11,590 `#EXTINF`, header advertises
`x-tvg-url="https://epg.kanya.io/us/guide.xml.gz"`).

So the configured `github` fallback (`repo iptv-org/iptv`, `path index.m3u`,
`ref master`) and all three mirrors (`cdn.jsdelivr.net/gh/…@master`,
`raw.gitmirror.com/…/master/…`, `raw.githubusercontent.com/…/master/…`)
could only ever 404. The 2026-11-29 scrape run reported the source `ok`
(11,589 entries) because the Pages primary worked — but if Pages had not
answered, the "trusted backup for the Pages address" would not have.

**Fix (sources.json):** primary unchanged (it is the address iptv-org
publishes); `github.ref` → `gh-pages`; all three mirrors repointed to
`gh-pages`. Verified byte-identical via the blob fetch before the change.

### 2. Discovery-promoted sources had no explicit `ref`

The scraper defaults a missing `github.ref` to `main`
(`github.get("ref") or "main"`). Two of the four approved sources were broken
by that default:

- `iprtl/m3u` (Pluto.m3u) — the default branch is `live`; `main` does not
  exist ("No commit found for the ref main"). Fixed to `"ref": "live"`.
- `dor2500/israel-tv-plus` — default branch is `master`; a `main` branch also
  exists but carries a **different, larger file** (97,851 B vs 83,691 B), so
  the fallback would silently serve different content. Fixed to
  `"ref": "master"`.
- `Mrbotrx/VIP-m3u-playlist` (main) and `SajadTroy/openstream` (main) are
  correct as-is; both now carry an explicit `"ref": "main"` so a future
  default-branch rename cannot silently break them.

The discovery engine itself (`scripts/discover.py`) already writes an explicit
`ref` for candidates it promotes; these four entries predate that rule.

### 3. Discovery approvals were verified against live upstream

| source | pushed (upstream) | file | EXTINF |
| --- | --- | --- | --- |
| Mrbotrx/VIP-m3u-playlist (`Vip playlists/vip_kbpro.m3u8`) | 2026-12-01 | 51,380 B | 236 (97× `cdn.pishow.tv`, rest ncare.live / ottlive.co.in / aynaott.com / zillarbarta.com — third-party restreams) |
| dor2500/israel-tv-plus (`playlist-tv.m3u`, master) | 2026-12-01 | 83,691 B | 270 (69× d1zqtf09wb8nt5.cloudfront, 39× jmp2.uk, 16× r.il.cdn-redge.media) |
| iprtl/m3u (`Pluto.m3u`, live) | 2026-12-01 | 451,056 B | 856 (401× jmp2.uk) |
| SajadTroy/openstream (`index.m3u`, main) | 2026-10-29 | 1,038,350 B | 5,428 (939× pluto.tv stitched + 112 service-stitcher) |

Nothing was promoted or demoted in this pass.

## Overlap of each measured source against the published corpus

Measured 2026-11-30 against `playlists/PremiumTV_all.m3u` (26,025 unique URLs);
exact-URL match, so **rotating-token sources look 100% "new" even when every
channel is already carried**. pluto-us's 459 "new" entries are all the same
stitcher host with fresh JWTs; plex-live's 2,180 likewise (`epg.provider.plex.tv`
signed URLs). Those are not new channels.

| source | entries | unique | in corpus | genuinely new |
| --- | ---: | ---: | ---: | ---: |
| aria / aria-plus / aria-overseas | 228 / 2034 / 42 | 216 / 1977 / 42 | all | 0 |
| free-tv | 2181 | 2162 | 2162 | 0 |
| nexonic-iptv | 4458 | 4458 | 4458 | 0 |
| samsung-tv-plus | 2668 | 2668 | 2668 | 0 |
| pluto-us | 459 | 459 | 0 (by URL) | 0 by channel |
| plex-live | 2180 | 2180 | 0 (by URL) | 0 by channel |
| roku-channel | 254 | 254 | 251 | 3 |
| tubi-live | 181 | 181 | 174 | 7 |
| doms9 (TV.m3u8) | 509 | 507 | 138 | 369 |
| doms9-events (events.m3u8) | 333 | 331 | 4 | 327 |
| vbskycn-iptv | 361 | 359 | 285 | 74 |
| m3upt | 947 | 941 | 156 | 785 (mostly panels) |

## Decisions taken

### doms9 — keep as configured; events stay on the live-events gate

`doms9` (US cable lineup, `M3U8/TV.m3u8`) stays enabled. Its 369 "new" URLs sit
on known restream CDNs (`65.envivosenhd.beer:443` ×43, `edge2.candyshop.st` ×32,
`cdnlivetv.tv` ×31, `khala.futvivosk.com` ×31, two raw IPs ×47 combined, …) —
the same class of host the source has always carried, and the 2026-11-29 scrape
checked every link in it like any other source. `doms9-events` is deliberately
not merged into the channel list; it feeds the **live-events** path, where the
`live_event_gate` (`scripts/live_event_gate.py`) re-probes every recognized
event feed on each run and retires ones that answer 403/404/410. That gate is
already applied to every source, doms9-events included — routing it anywhere
else would either bypass the gate or duplicate it. No config change.

### vbskycn-iptv — already configured and enabled; the CI scrape is the check

The outstanding question was whether vbskycn's unencoded new URLs (74) meet the
bar for inclusion. The source is already in `sources.json`, enabled, and its
notes say plainly that it is a deep backstop for CCTV/provincial networks no
other source carries, with every non-HTTPS link "probed like every other
stream" in the regular scrape. That is the requested bar: inclusion **behind
the standing link check**, not ahead of it.

An in-sandbox probe of the 74 new URLs was attempted (most are
`120.76.248.139` and Chinese broadcaster CDNs) and returned 0/74 — but this
sandbox can only reach github.com, codeload.github.com, api.github.com,
registry.npmjs.org, pypi.org and files.pythonhosted.org, so that number says
nothing about the sources. The 2026-11-29 scrape (run `20261129T215608Z-2991`)
recorded this source `ok`; whether the newer URLs survive is decided by the
next CI scrape's link check, exactly like every other source. No change.

### m3upt — keep its official groups; exclude the replay panels

Measured 2026-11-30 by `group-title`:

| group | entries | new to corpus | content |
| --- | ---: | ---: | --- |
| TV | 159 | 3 | official broadcaster streams |
| Rádios | 85 | 85 | official stations |
| Beachcam | 194 | 194 | official coastal cams |
| O Planeta Vivo | 6 | 6 | RTP documentary strand |
| 100 ou Mais | 3 | 3 | RTP documentary strand |
| DRM test | 6 | 0 | DRM test cards |
| PCNELID | 217 | 217 | dated series/TV replays (pirated panel) |
| Eixo do Mal | 215 | 215 | dated series/TV replays (pirated panel) |
| IEGCQT | 62 | 62 | dated series replays, `S14E…` pattern |

The TV-group-only `include_groups` became an `exclude_groups` of
`["PCNELID", "Eixo do Mal", "IEGCQT", "DRM test"]`. The replay-panel groups are
weekly dated rebroadcasts on opaque hosts — not official broadcaster content,
and not the "official Portuguese streams" the source was added for. The rest
(official radio, beach cams, RTP documentaries) now ship, per the 2026-11-30
decision. Net effect: 947 → 447 entries considered, of which ~288 are new to
the corpus (vs 3 new under the old filter), all official.

`tests/test_release_1121.py` and `tests/test_scraper.py` were updated to pin
the new filter.

## Notes on the wider run

- Last completed scrape (`20261129T215608Z-2991`, 2026-11-29 21:56–22:04Z,
  outcome WARNING): 36,303 input entries, 26,043 unique URLs, 16,654 working,
  3,156 dead, 6,233 unverified, 178 country playlists. Every configured source
  reported `ok`; the 6,233 unverified (pluto-us 458/458, plex-live and
  aria-plus heavy) are a token-rotation property of those feeds, which is why
  plex-live/pluto-us cannot be judged by this audit's exact-URL overlap.
- EPG check (`20261128T154114Z-3509`): 529 guides across 178 playlists; the
  upstream working share of non-self guides is 100.0% (83 empty, 237 offline,
  209 ok — own-repo guides excluded).
- StepDaddyLiveHD remains out of scope (self-hosted proxy, piracy-adjacent).
