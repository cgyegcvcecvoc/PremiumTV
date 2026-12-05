# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-05T15:48:56Z
- **Entries / fixtures:** 6 / 3
- **Working:** 4
- **Non-matchup event feeds:** 3 (3 working)
- **Dropped:** 2 (403: 0, 404/410: 2, other: 0, retired: 0)
- **Publishable fixtures:** 1
- **Refused fixtures (no working feed):** 2

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Deportivo vs. Racing Santander | Soccer | 1 |
| Alanyaspor vs. Amed SFK | TUR 1 | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Deportivo vs. Racing Santander | [La Liga] Deportivo vs Racing Santander \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |
| Alanyaspor vs. Amed SFK | [TUR 1] Alanyaspor vs Amed SFK \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Formula 1] Formula 1 2026 - United Arab Emirates GP (iSTRMEAST) | working | 200 | hls, segment ok (65536 bytes) |
| [Formula 1 GP] Formula 1 GP Abudhabi 1 (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Golf] Nedbank Golf Challenge (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 2 | 4055 |
| playlists/live/USA.m3u | 2 | 4100 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
