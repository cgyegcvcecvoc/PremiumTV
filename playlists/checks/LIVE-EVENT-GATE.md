# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-09T20:44:56Z
- **Entries / fixtures:** 12 / 7
- **Working:** 0
- **Non-matchup event feeds:** 2 (0 working)
- **Dropped:** 12 (403: 0, 404/410: 8, other: 4, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 7

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| West Ham vs. Middlesbrough | Soccer | 1 |
| Aston Villa vs. PSG | Soccer | 1 |
| Barcelona vs. Man City | Soccer | 4 |
| Bayern Munich vs. Slavia Prague | Soccer | 1 |
| Man United vs. RB Leipzig | Soccer | 1 |
| Napoli vs. Club Brugge | Soccer | 1 |
| Roma vs. Sporting | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| West Ham vs. Middlesbrough | [EFL] West Ham vs Middlesbrough \| Main Feed (FUTBOLX) | dropped_other | 0 | TimeoutError |
| Aston Villa vs. PSG | [UCL] Aston Villa vs PSG \| Stream 2 (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Barcelona vs. Man City | [UCL] Barcelona vs Man City \| Main Feed (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Barcelona vs. Man City | [UCL] Barcelona vs Man City \| Stream 2 (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Barcelona vs. Man City | [UCL] Barcelona vs Man City \| Stream 3 (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Barcelona vs. Man City | [UCL] Barcelona vs Man City \| Stream 4 (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Bayern Munich vs. Slavia Prague | [UCL] Bayern Munich vs Slavia Prague \| Main Feed (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Man United vs. RB Leipzig | [UCL] Man United vs RB Leipzig \| Main Feed (FUTBOLX) | dropped_404 | 404 | HTTP 404 |
| Napoli vs. Club Brugge | [UCL] Napoli vs Club Brugge \| Main Feed (FUTBOLX) | dropped_other | 0 | TimeoutError |
| Roma vs. Sporting | [UCL] Roma vs Sporting \| Main Feed (FUTBOLX) | dropped_other | 0 | TimeoutError |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [UCL] Ucl Golazo Show \| Main Feed (FUTBOLX) | dropped_other | 0 | TimeoutError |
| [UEFA Champions League] UEFA Champions League Simulcast (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 12 | 4217 |
| playlists/live/USA.m3u | 12 | 4217 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
