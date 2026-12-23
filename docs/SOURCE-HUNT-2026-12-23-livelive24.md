# Source hunt — 2026-12-23 (livelive24.com, trial of embed pages)

## Why this pass

`livelive24.com` publishes `tv.json`, a JSON array of channel records whose
`url` fields are HTML embed pages rather than streams. The trial measured the
one thing that matters for the live-TV backup embed work: is the catalogue
real, do the pages load, and can this site's player pages be framed by the
web player at all. Nothing here enters `sources.json` or an M3U playlist —
the scraper only handles streams, and these pages expose none directly.

Everything below was measured on **2026-12-23 ~11:27–11:35 UTC** from a GitHub
Actions runner on this repository's own branch (the agent sandbox cannot reach
non-GitHub hosts directly), using plain `curl` plus a static HTML pass.

## The catalogue: `https://livelive24.com/tv.json`

| Measurement (2026-12-23) | Value |
|---|---:|
| HTTP status | 200 |
| Size | 124,080 bytes |
| **Entries** | **437** |
| Keys per entry | `channel_name`, `image`, `url`, `country`, `category` |
| Entries whose `url` carries `id=` | 436 (435 unique ids) |
| Entries pointing off `livelive24.com` | 1 (Sky News → `hesgoaler.com/tv/usa/skynews.html`) |

Countries: USA 24, United Kingdom 44, Italy 28, France 27, Greece 22, Qatar
17, Poland 17, Turkey 14, Portugal 14, Serbia 15, Malaysia 15, Spain 13,
Germany 13, Netherlands 12, Canada 12, Albania 12, Russia 12, Croatia 11,
New Zealand 10, Romania 10, Argentina 10, UAE 10, Norway 9, Bulgaria 9,
Brazil 8, Australia 8, Ireland/… and the rest under 7 each (35 countries in
total). Categories: **Sports 394**, General 39, News 3, Entertainment 1.

### Mislabels found in the catalogue

- **`"NHL Network USA"` carries `id=NFLNETWORK`.** The display name says NHL,
  the id says NFL Network; one of the two is wrong and the page itself cannot
  settle it (the player is JavaScript). Any embed wired from this record is
  keyed by the **id** (`NFLNETWORK`), and the ambiguity is recorded here and
  in the PR rather than silently picked.
- **`id=skysportsaction` is used twice**: `"Sky Sports NFL"` (country
  published as `USA`) and `"Sky Sports Action"` (country `United Kingdom`).
  Same page for both, and the first record's country is wrong — Sky Sports
  NFL is a UK channel.

## The embed pages (three required ids + four US-relevant extras)

URL shape: `https://livelive24.com/live24tv.html?id=<id>`.

| id | HTTP | Bytes | `X-Frame-Options` | CSP / `frame-ancestors` | `<iframe>` in page | Direct `.m3u8` in page |
|---|---:|---:|---|---|---|---|
| `NFLREDZONE` | 200 | 3,525 | none | none | yes (`#player`, `src` set by JS) | none |
| `NFLNETWORK` | 200 | 3,525 | none | none | yes | none |
| `CBSSPORTSNETWORK` | 200 | 3,525 | none | none | yes | none |
| `skysportsaction` | 200 | 3,525 | none | none | yes | none |
| `beINSPORTSUS` | 200 | 3,525 | none | none | yes | none |
| `USANETEAST` | 200 | 3,525 | none | none | yes | none |
| `ESPNDEPORTES` | 200 | 3,525 | none | none | yes | none |

- **Pages load:** 7/7 sampled. Every sampled page is the **same byte-length
  shell** (3,525 bytes) — the only thing that differs between ids is what the
  inline script resolves, so the shell is expected to hold for all 437
  records (that is an inference from the sample, not a claim that all 437 were
  fetched).
- **Frameable:** 7/7. No `X-Frame-Options`, no CSP header, therefore no
  `frame-ancestors` restriction on any sampled response. The page's own inner
  `<iframe id="player">` is `sandbox="allow-scripts allow-same-origin
  allow-forms allow-modals"` — that sandbox applies to the frame the page
  builds, not to framing the page itself.
- **Direct `.m3u8`:** 0/7. The HTML contains no stream URL at all. The inline
  script sets `iframe.src = '//wideiptv.top/player/' + <id>`, so the inner
  player URL for a sampled id is e.g.
  `https://wideiptv.top/player/NFLREDZONE`. That inner player was not probed
  for headers in this pass; the web player frames the **outer** page, and the
  inner frame is the provider's own business inside it.
- The shell also loads one third-party tag (`bvtpk.com/tag.min.js`) and has
  two commented-out pop-under script tags. The active tag runs as provider
  content inside the iframe — the standing rule in
  `playlists/vod/EMBEDS.md` (only add HTTPS providers you have checked)
  applies.

## Verdict

**Usable as an embed-page source for live-TV backup channels; not usable as
a stream source.** The catalogue is real and reachable (437 records), the
player pages load and are frameable, and no page exposes a direct stream the
scraper could verify — which is exactly why the seven sampled frameable
records are written to `playlists/embed-candidates.json` for the embed-channel
work instead of into `sources.json` or any playlist.

## What changed

- `playlists/embed-candidates.json` — the seven sampled frameable records
  (`channel_name`, `url`, `country`, `category`, `frameable`).
- No playlist, no `sources.json`, no scrape configuration.
