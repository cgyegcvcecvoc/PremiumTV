# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-29T14:56:06Z
- **Entries / fixtures:** 10 / 7
- **Working:** 8
- **Non-matchup event feeds:** 3 (3 working)
- **Dropped:** 2 (403: 0, 404/410: 2, other: 0, retired: 0)
- **Publishable fixtures:** 5
- **Refused fixtures (no working feed):** 2

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Al Bukiryah vs. Al Najma | Soccer | 1 |
| Al Okhdood vs. Al Orubah | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Al Bukiryah vs. Al Najma | [Saudi Division 1] Al Bukiryah vs Al Najma (FAWA) | dropped_404 | 404 | HTTP 404 |
| Al Okhdood vs. Al Orubah | [Saudi Division 1] Al Okhdood vs Al Orubah (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Alpine Skiing] Alpine Skiing World Cup Austria (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Alpine Skiing] Alpine Skiing World Cup Italy (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Darts] Darts PDC World Championship (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 2 | 5329 |
| playlists/live/USA.m3u | 2 | 5329 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
