# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-31T14:23:11Z
- **Entries / fixtures:** 5 / 4
- **Working:** 0
- **Non-matchup event feeds:** 1 (0 working)
- **Dropped:** 5 (403: 0, 404/410: 5, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 4

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Al Minaa vs. Al Shorta | Iraq Stars League | 1 |
| Al Naft vs. Al Zawraa | Iraq Stars League | 1 |
| Al Buqaa vs. Shabab Al Ordon | Jordan Premier League | 1 |
| Fountain Gate vs. Geita Gold | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Al Minaa vs. Al Shorta | [Iraq Stars League] Al Minaa vs Al Shorta (FAWA) | dropped_404 | 404 | HTTP 404 |
| Al Naft vs. Al Zawraa | [Iraq Stars League] Al Naft vs Al Zawraa (FAWA) | dropped_404 | 404 | HTTP 404 |
| Al Buqaa vs. Shabab Al Ordon | [Jordan Premier League] Al Buqaa vs Shabab Al Ordon (FAWA) | dropped_404 | 404 | HTTP 404 |
| Fountain Gate vs. Geita Gold | [Tanzania Ligi Kuu Bara] Fountain Gate vs Geita Gold (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Darts] Darts PDC World Championship (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 5 | 5538 |
| playlists/live/USA.m3u | 5 | 5538 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
