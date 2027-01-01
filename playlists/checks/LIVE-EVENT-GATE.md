# Live-event pre-publish gate

- **Playlist:** `/home/runner/work/PremiumTV/PremiumTV/playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T04:36:15Z
- **Entries / fixtures:** 34 / 17
- **Working:** 14
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 20 (403: 0, 404/410: 9, other: 10, retired: 1)
- **Publishable fixtures:** 11
- **Refused fixtures (no working feed):** 6

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Baylor Bears vs. Missouri Tigers | College Football | 1 |
| Missouri vs. Baylor | College Football | 2 |
| New Orleans Pelicans vs. Los Angeles Lakers | NBA Basketball | 3 |
| Vanderbilt Commodores vs. Arkansas Razorbacks | College Football | 1 |
| Baltimore Ravens vs. Cincinnati Bengals | American Football | 2 |
| USA U20 vs. Sweden U20 | World Junior Ice Hockey Championships | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Baylor Bears vs. Missouri Tigers | [CFB] Baylor Bears vs Missouri Tigers \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Missouri vs. Baylor | [CFB] Missouri vs Baylor (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Missouri vs. Baylor | [NCAA American Football] Missouri vs Baylor (FAWA) | dropped_404 | 404 | HTTP 404 |
| USA U20 vs. Sweden U20 | [Hockey World Cup U20] USA U20 vs Sweden U20 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA Basketball] New Orleans Pelicans vs Los Angeles Lakers 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA Basketball] New Orleans Pelicans vs Los Angeles Lakers 2 (FAWA) | dropped_404 | 200 | playlist only, HTTP 404 |
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA] Los Angeles Lakers vs New Orleans Pelicans \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Oklahoma City Thunder vs. Miami Heat | [NBA Basketball] Oklahoma City Thunder vs Miami Heat 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Oklahoma City Thunder vs. Miami Heat | [NBA] Miami Heat vs Oklahoma City Thunder \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Phoenix Suns vs. New York Knicks | [NBA] New York Knicks vs Phoenix Suns \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Phoenix Suns vs. New York Knicks | [NBA] New York Knicks vs Phoenix Suns (MP66) | dropped_other | 200 | html page, not a stream |
| Sacramento Kings vs. Brooklyn Nets | [NBA Basketball] Sacramento Kings vs Brooklyn Nets 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Vanderbilt Commodores vs. Arkansas Razorbacks | [NCAA Women] Vanderbilt Commodores vs Arkansas Razorbacks (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Baltimore Ravens vs. Cincinnati Bengals | [NFL] Baltimore Ravens vs Cincinnati Bengals \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Baltimore Ravens vs. Cincinnati Bengals | [NFL] Cincinnati Bengals vs Baltimore Ravens (iSTRMEAST) | dropped_retired | 0 | retired after a previous dead probe |
| Dallas Stars vs. New York Rangers | [NHL] New York Rangers vs Dallas Stars \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Dallas Stars vs. New York Rangers | [NHL] New York Rangers vs Dallas Stars (MP66) | dropped_other | 200 | html page, not a stream |
| Calgary Flames vs. Winnipeg Jets | [NHL] Winnipeg Jets vs Calgary Flames \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Calgary Flames vs. Winnipeg Jets | [NHL] Winnipeg Jets vs Calgary Flames (MP66) | dropped_other | 200 | html page, not a stream |
| USA U20 vs. Sweden U20 | [World Junior Ice Hockey Championships] USA U20 vs Sweden U20 (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
