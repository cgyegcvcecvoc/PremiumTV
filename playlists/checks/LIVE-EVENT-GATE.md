# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-30T14:09:52Z
- **Entries / fixtures:** 12 / 10
- **Working:** 0
- **Non-matchup event feeds:** 2 (0 working)
- **Dropped:** 12 (403: 0, 404/410: 12, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 10

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| East Carolina Pirates vs. South Carolina Gamecocks | College Football | 1 |
| Oklahoma State Cowboys vs. Clemson Tigers | College Football | 1 |
| South Carolina vs. East Carolina | College Football | 1 |
| West Ham United vs. Southampton | ENG 2 | 1 |
| Finland U20 vs. USA U20 | Hockey World Cup U20 | 1 |
| Benfica vs. Sporting CP | Soccer | 1 |
| Oklahoma State vs. Clemson | College Football | 1 |
| Sporting CP vs. Benfica | POR 1 | 1 |
| Benfica vs. Sporting Lisbon | Soccer | 1 |
| Finland U20 vs. USA U20 | World Junior Ice Hockey Championships | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| East Carolina Pirates vs. South Carolina Gamecocks | [CFB] East Carolina Pirates vs South Carolina Gamecocks \| English (STRMGATE) | dropped_404 | 410 | HTTP 410 |
| Oklahoma State Cowboys vs. Clemson Tigers | [CFB] Oklahoma State Cowboys vs Clemson Tigers \| English (STRMGATE) | dropped_404 | 410 | HTTP 410 |
| South Carolina vs. East Carolina | [CFB] South Carolina vs East Carolina (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| West Ham United vs. Southampton | [ENG 2] West Ham United vs Southampton \| English (STRMGATE) | dropped_404 | 410 | HTTP 410 |
| Finland U20 vs. USA U20 | [Hockey World Cup U20] Finland U20 vs USA U20 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Benfica vs. Sporting CP | [Liga Portugal Betclic] Benfica vs Sporting CP (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Oklahoma State vs. Clemson | [NCAA American Football] Oklahoma State vs Clemson (FAWA) | dropped_404 | 404 | HTTP 404 |
| Sporting CP vs. Benfica | [POR 1] Sporting CP vs Benfica \| English (STRMGATE) | dropped_404 | 410 | HTTP 410 |
| Benfica vs. Sporting Lisbon | [Portugal Primeira Liga] Benfica vs Sporting Lisbon 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Finland U20 vs. USA U20 | [World Junior Ice Hockey Championships] Finland U20 vs USA U20 (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Darts] Darts PDC World Championship (FAWA) | dropped_404 | 404 | HTTP 404 |
| [MMA Fighting] MMA Oktagon 100 (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 12 | 5642 |
| playlists/live/USA.m3u | 12 | 5642 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
