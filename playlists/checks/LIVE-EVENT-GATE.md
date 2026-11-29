# Live-event pre-publish gate

- **Playlist:** `/workspace/chats/0d7f1c913e0d75c420e80cb0/playlists/PremiumTV.m3u`
- **Run:** 2026-11-29T15:21:59Z
- **Entries / fixtures:** 23 / 13
- **Working:** 9
- **Non-matchup event feeds:** 10 (9 working)
- **Dropped:** 14 (403: 0, 404/410: 1, other: 13, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 13

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Carolina Hurricanes vs. Ottawa Senators | NHL Hockey | 1 |
| Colorado Avalanche vs. San Jose Sharks | NHL Hockey | 1 |
| Dallas Stars vs. Utah Mammoth | NHL Hockey | 1 |
| Detroit Red Wings vs. Nashville Predators | NHL Hockey | 1 |
| Florida Panthers vs. Tampa Bay Lightning | NHL Hockey | 1 |
| Los Angeles Kings vs. Anaheim Ducks | NHL Hockey | 1 |
| New Jersey Devils vs. Winnipeg Jets | NHL Hockey | 1 |
| New York Rangers vs. Calgary Flames | NHL Hockey | 1 |
| Philadelphia Flyers vs. New York Islanders | NHL Hockey | 1 |
| Pittsburgh Penguins vs. Toronto Maple Leafs | NHL Hockey | 1 |
| Seattle Kraken vs. Edmonton Oilers | NHL Hockey | 1 |
| St Louis Blues vs. Washington Capitals | NHL Hockey | 1 |
| Vegas Golden Knights vs. Montreal Canadiens | NHL Hockey | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Carolina Hurricanes vs. Ottawa Senators | [NHL Hockey] Carolina Hurricanes vs Ottawa Senators (FAWA) | dropped_other | 200 | empty HLS playlist |
| Colorado Avalanche vs. San Jose Sharks | [NHL Hockey] Colorado Avalanche vs San Jose Sharks (FAWA) | dropped_other | 200 | empty HLS playlist |
| Dallas Stars vs. Utah Mammoth | [NHL Hockey] Dallas Stars vs Utah Mammoth (FAWA) | dropped_other | 200 | empty HLS playlist |
| Detroit Red Wings vs. Nashville Predators | [NHL Hockey] Detroit Red Wings vs Nashville Predators (FAWA) | dropped_other | 200 | empty HLS playlist |
| Florida Panthers vs. Tampa Bay Lightning | [NHL Hockey] Florida Panthers vs Tampa Bay Lightning (FAWA) | dropped_other | 200 | empty HLS playlist |
| Los Angeles Kings vs. Anaheim Ducks | [NHL Hockey] Los Angeles Kings vs Anaheim Ducks (FAWA) | dropped_other | 200 | empty HLS playlist |
| New Jersey Devils vs. Winnipeg Jets | [NHL Hockey] New Jersey Devils vs Winnipeg Jets (FAWA) | dropped_other | 200 | empty HLS playlist |
| New York Rangers vs. Calgary Flames | [NHL Hockey] New York Rangers vs Calgary Flames (FAWA) | dropped_other | 200 | empty HLS playlist |
| Philadelphia Flyers vs. New York Islanders | [NHL Hockey] Philadelphia Flyers vs New York Islanders (FAWA) | dropped_other | 200 | empty HLS playlist |
| Pittsburgh Penguins vs. Toronto Maple Leafs | [NHL Hockey] Pittsburgh Penguins vs Toronto Maple Leafs (FAWA) | dropped_other | 200 | empty HLS playlist |
| Seattle Kraken vs. Edmonton Oilers | [NHL Hockey] Seattle Kraken vs Edmonton Oilers (FAWA) | dropped_other | 200 | empty HLS playlist |
| St Louis Blues vs. Washington Capitals | [NHL Hockey] St Louis Blues vs Washington Capitals (FAWA) | dropped_other | 200 | empty HLS playlist |
| Vegas Golden Knights vs. Montreal Canadiens | [NHL Hockey] Vegas Golden Knights vs Montreal Canadiens (FAWA) | dropped_other | 200 | empty HLS playlist |

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Darts] Darts Players Championship Finals (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Formula 1] Formula 1 2026 - Qatar GP (iSTRMEAST) | working | 200 | hls, segment ok (65536 bytes) |
| [Golf PGA] Golf BMW Australian PGA Championship (FAWA) | dropped_404 | 404 | HTTP 404 |
| [NBA] Indiana Pacers at Chicago Bulls (SPRTSPASS) | working | 200 | hls, segment ok (65536 bytes) |
| [NBA] Oklahoma City Thunder at Milwaukee Bucks (SPRTSPASS) | working | 200 | hls, segment ok (65536 bytes) |
| [NBA] Orlando Magic at Washington Wizards (SPRTSPASS) | working | 200 | hls, segment ok (65536 bytes) |
| [NBA] Philadelphia 76ers at Houston Rockets (SPRTSPASS) | working | 200 | hls, segment ok (65536 bytes) |
| [NFL] NFL Network (iSTRMEAST) | working | 200 | hls, segment ok (65536 bytes) |
| [Snooker] Snooker UK Championshipe 1 (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Snooker] Snooker UK Championshipe 2 (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/categories/Sports.m3u | 14 | 658 |
| playlists/countries/USA.m3u | 14 | 3831 |
| playlists/live/USA.m3u | 14 | 3831 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
