# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-10T22:30:08Z
- **Entries / fixtures:** 10 / 7
- **Working:** 1
- **Non-matchup event feeds:** 3 (1 working)
- **Dropped:** 9 (403: 0, 404/410: 9, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 7

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| South Africa W vs. India W | Cricket | 1 |
| Petrojet vs. Pyramids | Soccer | 1 |
| Hungary W vs. Spain W | Handball EHF Euro Women | 1 |
| Chennaiyin vs. Churchill Brothers | Soccer | 1 |
| Al Faisaly vs. Al Khaleej | Soccer | 1 |
| Kairat Almaty vs. Univ Craiova | Soccer | 1 |
| France U17 vs. Italy U17 | World Cup U17 | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| South Africa W vs. India W | [Cricket] South Africa W vs India W (FAWA) | dropped_404 | 404 | HTTP 404 |
| Petrojet vs. Pyramids | [Egypt Premier League] Petrojet vs Pyramids (FAWA) | dropped_404 | 404 | HTTP 404 |
| Hungary W vs. Spain W | [Handball EHF Euro Women] Hungary W vs Spain W (FAWA) | dropped_404 | 404 | HTTP 404 |
| Chennaiyin vs. Churchill Brothers | [India ISL League] Chennaiyin vs Churchill Brothers (FAWA) | dropped_404 | 404 | HTTP 404 |
| Al Faisaly vs. Al Khaleej | [Saudi Premier League] Al Faisaly vs Al Khaleej (FAWA) | dropped_404 | 404 | HTTP 404 |
| Kairat Almaty vs. Univ Craiova | [UEFA Conference League] Kairat Almaty vs Univ Craiova (FAWA) | dropped_404 | 404 | HTTP 404 |
| France U17 vs. Italy U17 | [World Cup U17] France U17 vs Italy U17 (FAWA) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Golf] Golf Mauritius Open (FAWA) | dropped_404 | 404 | HTTP 404 |
| [Horse Racing] Horse Racing 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| [Tennis ATP] Tennis ATP Next Gen Finals (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 9 | 4326 |
| playlists/live/USA.m3u | 9 | 4326 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
