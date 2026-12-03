# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-03T07:17:28Z
- **Entries / fixtures:** 7 / 4
- **Working:** 6
- **Non-matchup event feeds:** 3 (3 working)
- **Dropped:** 1 (403: 1, 404/410: 0, other: 0, retired: 0)
- **Publishable fixtures:** 3
- **Refused fixtures (no working feed):** 1

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Timberwolves vs. Clippers | NBA Basketball | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Timberwolves vs. Clippers | [NBA] Timberwolves vs Clippers \| Main Feed (FUTBOLX) | dropped_403 | 403 | HTTP 403 (auth or geo-block) |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [AEW Wrestling] AEW Dynamite (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Golf] Golf Australian Open (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [NBA] Minnesota Timberwolves at LA Clippers (SPRTSPASS) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 1 | 3940 |
| playlists/live/USA.m3u | 1 | 3991 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
