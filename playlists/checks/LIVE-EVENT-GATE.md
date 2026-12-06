# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-06T15:52:01Z
- **Entries / fixtures:** 16 / 12
- **Working:** 7
- **Non-matchup event feeds:** 4 (4 working)
- **Dropped:** 9 (403: 0, 404/410: 9, other: 0, retired: 0)
- **Publishable fixtures:** 3
- **Refused fixtures (no working feed):** 9

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Kalamata vs. Levadiakos | Soccer | 1 |
| Elche vs. Osasuna | Soccer | 1 |
| FC Utrecht vs. Ajax Amsterdam | NED 1 | 1 |
| Sarpsborg vs. Brann | Soccer | 1 |
| Pogon Szczecin vs. Gornik Zabrze | Soccer | 1 |
| Orgryte vs. Varberg | Soccer | 1 |
| Eyupspor vs. Genclerbirligi | TUR 1 | 1 |
| Samsunspor vs. Besiktas | TUR 1 | 1 |
| Besiktas vs. Samsunspor | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Kalamata vs. Levadiakos | [Greece Super League] Kalamata vs Levadiakos (FAWA) | dropped_404 | 404 | HTTP 404 |
| Elche vs. Osasuna | [La Liga] Elche vs Osasuna \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |
| FC Utrecht vs. Ajax Amsterdam | [NED 1] FC Utrecht vs Ajax Amsterdam \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |
| Sarpsborg vs. Brann | [Norway Eliteserien] Sarpsborg 08 vs Brann (FAWA) | dropped_404 | 404 | HTTP 404 |
| Pogon Szczecin vs. Gornik Zabrze | [Poland Ekstraklasa] Pogon Szczecin vs Gornik Zabrze (FAWA) | dropped_404 | 404 | HTTP 404 |
| Orgryte vs. Varberg | [Sweden Allsvenskan] Orgryte vs Varberg (FAWA) | dropped_404 | 404 | HTTP 404 |
| Eyupspor vs. Genclerbirligi | [TUR 1] Eyupspor vs Genclerbirligi \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |
| Samsunspor vs. Besiktas | [TUR 1] Samsunspor vs Besiktas \| English (STRMGATE) | dropped_404 | 404 | HTTP 404 |
| Besiktas vs. Samsunspor | [Turkey Super Lig] Besiktas vs Samsunspor (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [F1] Race: Abu Dhabi Grand Prix \| 4k (FUTBOLX) | working | 200 | hls, segment ok (65536 bytes) |
| [F1] Race: Abu Dhabi Grand Prix \| Main Feed (FUTBOLX) | working | 200 | hls, segment ok (65536 bytes) |
| [Formula 1 GP] Formula 1 GP Abu Dhabi 2 (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Rugby SVNS] Rugby SVNS Cape Town (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 9 | 4155 |
| playlists/live/USA.m3u | 9 | 4209 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
