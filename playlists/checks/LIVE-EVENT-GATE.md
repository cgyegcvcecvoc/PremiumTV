# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-24T13:42:58Z
- **Entries / fixtures:** 9 / 7
- **Working:** 0
- **Non-matchup event feeds:** 2 (0 working)
- **Dropped:** 9 (403: 0, 404/410: 9, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 7

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Crvena Zvezda vs. Baskonia | Basketball Euroleague | 1 |
| Maccabi Tel Aviv vs. Anadolu Efes | Basketball Euroleague | 1 |
| Olimpia Milano vs. Paris | Basketball Euroleague | 1 |
| FAR Rabat vs. Amal Tiznit | Soccer | 1 |
| Air Force vs. UTSA | College Football | 1 |
| Tondela vs. Benfica B | Soccer | 1 |
| Galatasaray vs. Musspor | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Crvena Zvezda vs. Baskonia | [Basketball Euroleague] Crvena Zvezda vs Baskonia (FAWA) | dropped_404 | 404 | HTTP 404 |
| Maccabi Tel Aviv vs. Anadolu Efes | [Basketball Euroleague] Maccabi Tel Aviv vs Anadolu Efes (FAWA) | dropped_404 | 404 | HTTP 404 |
| Olimpia Milano vs. Paris | [Basketball Euroleague] Olimpia Milano vs Paris (FAWA) | dropped_404 | 404 | HTTP 404 |
| FAR Rabat vs. Amal Tiznit | [Morocco Botola Pro] FAR Rabat vs Amal Tiznit (FAWA) | dropped_404 | 404 | HTTP 404 |
| Air Force vs. UTSA | [NCAA American Football] Air Force vs UTSA (FAWA) | dropped_404 | 404 | HTTP 404 |
| Tondela vs. Benfica B | [Portugal Liga 2] Tondela vs Benfica B (FAWA) | dropped_404 | 404 | HTTP 404 |
| Galatasaray vs. Musspor | [Turkey Cup] Galatasaray vs Musspor (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Alpine Skiing] Alpine Skiing World Cup (FAWA) | dropped_404 | 404 | HTTP 404 |
| [Darts] Darts PDC World Championship (FAWA) | dropped_404 | 404 | HTTP 404 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
