# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-23T13:38:01Z
- **Entries / fixtures:** 5 / 5
- **Working:** 0
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 5 (403: 0, 404/410: 5, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 5

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Brooklyn Nets vs. Portland Trail Blazers | NBA Basketball | 1 |
| Charlotte Hornets vs. Philadelphia 76ers | NBA Basketball | 1 |
| Miami Heat vs. Chicago Bulls | NBA Basketball | 1 |
| New Orleans Pelicans vs. Memphis Grizzlies | NBA Basketball | 1 |
| Orlando Magic vs. Sacramento Kings | NBA Basketball | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Brooklyn Nets vs. Portland Trail Blazers | [NBA Basketball] Brooklyn Nets vs Portland Trail Blazers 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Charlotte Hornets vs. Philadelphia 76ers | [NBA Basketball] Charlotte Hornets vs Philadelphia 76ers 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Miami Heat vs. Chicago Bulls | [NBA Basketball] Miami Heat vs Chicago Bulls 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| New Orleans Pelicans vs. Memphis Grizzlies | [NBA Basketball] New Orleans Pelicans vs Memphis Grizzlies 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Orlando Magic vs. Sacramento Kings | [NBA Basketball] Orlando Magic vs Sacramento Kings 1 (FAWA) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/live/USA.m3u | 5 | 4373 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
