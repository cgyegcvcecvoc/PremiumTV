# Live-event pre-publish gate

- **Playlist:** `/home/runner/work/PremiumTV/PremiumTV/playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T03:32:49Z
- **Entries / fixtures:** 48 / 21
- **Working:** 30
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 18 (403: 0, 404/410: 3, other: 15, retired: 0)
- **Publishable fixtures:** 18
- **Refused fixtures (no working feed):** 3

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Gonzaga vs. Cornell | College Football | 1 |
| Virginia Cavaliers vs. Duke Blue Devils | College Football | 1 |
| Baltimore Ravens vs. Cincinnati Bengals | American Football | 3 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA] Los Angeles Lakers vs New Orleans Pelicans \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA] Los Angeles Lakers vs New Orleans Pelicans (MP66) | dropped_other | 200 | html page, not a stream |
| Oklahoma City Thunder vs. Miami Heat | [NBA] Miami Heat vs Oklahoma City Thunder \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Oklahoma City Thunder vs. Miami Heat | [NBA] Miami Heat vs Oklahoma City Thunder (MP66) | dropped_other | 200 | html page, not a stream |
| Phoenix Suns vs. New York Knicks | [NBA] New York Knicks vs Phoenix Suns \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Phoenix Suns vs. New York Knicks | [NBA] New York Knicks vs Phoenix Suns (MP66) | dropped_other | 200 | html page, not a stream |
| Sacramento Kings vs. Brooklyn Nets | [NBA] Brooklyn Nets vs Sacramento Kings \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Gonzaga vs. Cornell | [NCAA Men] Gonzaga vs Cornell (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Virginia Cavaliers vs. Duke Blue Devils | [NCAA Women] Virginia Cavaliers vs Duke Blue Devils (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Baltimore Ravens vs. Cincinnati Bengals | [NFL] Baltimore Ravens vs Cincinnati Bengals \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Baltimore Ravens vs. Cincinnati Bengals | [NFL] Baltimore Ravens vs Cincinnati Bengals (MP66) | dropped_other | 200 | html page, not a stream |
| Baltimore Ravens vs. Cincinnati Bengals | [NFL] Cincinnati Bengals vs Baltimore Ravens (iSTRMEAST) | dropped_404 | 200 | playlist only, HTTP 404 |
| Calgary Flames vs. Winnipeg Jets | [NHL] Winnipeg Jets vs Calgary Flames \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Calgary Flames vs. Winnipeg Jets | [NHL] Winnipeg Jets vs Calgary Flames (MP66) | dropped_other | 200 | html page, not a stream |
| Colorado Avalanche vs. Utah Mammoth | [NHL] Colorado Avalanche vs Utah Mammoth \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Colorado Avalanche vs. Utah Mammoth | [NHL] Colorado Avalanche vs Utah Mammoth (MP66) | dropped_other | 200 | html page, not a stream |
| Dallas Stars vs. New York Rangers | [NHL] New York Rangers vs Dallas Stars \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Dallas Stars vs. New York Rangers | [NHL] New York Rangers vs Dallas Stars (MP66) | dropped_other | 200 | html page, not a stream |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
