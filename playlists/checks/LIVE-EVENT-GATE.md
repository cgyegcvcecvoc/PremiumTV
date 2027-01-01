# Live-event pre-publish gate

- **Playlist:** `/workspace/chats/cfec6d90c2099bc04a98543f/playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T00:31:15Z
- **Entries / fixtures:** 21 / 14
- **Working:** 7
- **Non-matchup event feeds:** 1 (0 working)
- **Dropped:** 14 (403: 0, 404/410: 9, other: 5, retired: 0)
- **Publishable fixtures:** 7
- **Refused fixtures (no working feed):** 7

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Florida Gators vs. Nebraska Cornhuskers | College Football | 1 |
| Nebraska vs. Florida | College Football | 1 |
| Latvia U20 vs. Switzerland U20 | Hockey World Cup U20 | 1 |
| UCLA vs. Southern Methodist | College Football | 1 |
| Appalachian State vs. Troy | College Football | 1 |
| Maine Black Bears vs. Vermont Catamounts | College Football | 1 |
| Latvia U20 vs. Switzerland U20 | World Junior Ice Hockey Championships | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Florida Gators vs. Nebraska Cornhuskers | [CFB] Florida Gators vs Nebraska Cornhuskers \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Nebraska vs. Florida | [CFB] Nebraska vs Florida (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Latvia U20 vs. Switzerland U20 | [Hockey World Cup U20] Latvia U20 vs Switzerland U20 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Charlotte Hornets vs. San Antonio Spurs | [NBA Basketball] Charlotte Hornets vs San Antonio Spurs (FAWA) | dropped_404 | 404 | HTTP 404 |
| Charlotte Hornets vs. San Antonio Spurs | [NBA] Charlotte Hornets vs San Antonio Spurs (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Charlotte Hornets vs. San Antonio Spurs | [NBA] San Antonio Spurs vs Charlotte Hornets \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| UCLA vs. Southern Methodist | [NCAA American Football] UCLA vs Southern Methodist (FAWA) | dropped_404 | 404 | HTTP 404 |
| Appalachian State vs. Troy | [NCAA Men] Appalachian State vs Troy (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Maine Black Bears vs. Vermont Catamounts | [NCAA Women] Maine Black Bears vs Vermont Catamounts (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Carolina Hurricanes vs. Detroit Red Wings | [NHL] Carolina Hurricanes vs Detroit Red Wings \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Columbus Blue Jackets vs. Washington Capitals | [NHL] Washington Capitals vs Columbus Blue Jackets \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Tampa Bay Lightning vs. Montreal Canadiens | [NHL] Montreal Canadiens vs Tampa Bay Lightning \| English (STRMGATE) | dropped_other | 0 | signed or expiring URL |
| Latvia U20 vs. Switzerland U20 | [World Junior Ice Hockey Championships] Latvia U20 vs Switzerland U20 (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Boxing] Mafia Boxing Ratiba ya Vitasa (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 14 | 5665 |
| playlists/live/USA.m3u | 14 | 5665 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
