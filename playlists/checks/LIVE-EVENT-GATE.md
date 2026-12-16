# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-16T02:14:29Z
- **Entries / fixtures:** 5 / 4
- **Working:** 0
- **Non-matchup event feeds:** 1 (0 working)
- **Dropped:** 5 (403: 0, 404/410: 5, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 4

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Melbourne Renegades W vs. Sydney Sixers W | Cricket WBBL | 1 |
| Damac vs. Al Raed | Soccer | 1 |
| Ayutthaya Utd vs. Bangkapi | Thailand Thai League Cup | 1 |
| Prachuap vs. Nakhon Phanom United | Thailand Thai League Cup | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Melbourne Renegades W vs. Sydney Sixers W | [Cricket WBBL] Melbourne Renegades W vs Sydney Sixers W (FAWA) | dropped_404 | 404 | HTTP 404 |
| Damac vs. Al Raed | [Saudi Division 1] Damac vs Al Raed (FAWA) | dropped_404 | 404 | HTTP 404 |
| Ayutthaya Utd vs. Bangkapi | [Thailand Thai League Cup] Ayutthaya Utd vs Bangkapi (FAWA) | dropped_404 | 404 | HTTP 404 |
| Prachuap vs. Nakhon Phanom United | [Thailand Thai League Cup] Prachuap vs Nakhon Phanom United (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Darts] Darts PDC World Championship (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 5 | 4679 |
| playlists/live/USA.m3u | 5 | 4679 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
