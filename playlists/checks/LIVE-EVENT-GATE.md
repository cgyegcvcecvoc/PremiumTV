# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T14:53:40Z
- **Entries / fixtures:** 14 / 11
- **Working:** 10
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 4 (403: 0, 404/410: 4, other: 0, retired: 0)
- **Publishable fixtures:** 10
- **Refused fixtures (no working feed):** 1

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Auckland FC vs. Adelaide United | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Auckland FC vs. Adelaide United | [Australia A-League] Auckland FC vs Adelaide United (FAWA) | dropped_404 | 404 | HTTP 404 |
| Phoenix Suns vs. New York Knicks | [NBA Basketball] Phoenix Suns vs New York Knicks 1 (FAWA) | dropped_404 | 404 | HTTP 404 |
| Phoenix Suns vs. New York Knicks | [NBA] Phoenix Suns vs New York Knicks (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |
| Dallas Stars vs. New York Rangers | [NHL] Dallas Stars vs New York Rangers (iSTRMEAST) | dropped_404 | 404 | HTTP 404 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 4 | 5770 |
| playlists/live/USA.m3u | 4 | 5770 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
