# Live-event pre-publish gate

- **Playlist:** `/home/runner/work/PremiumTV/PremiumTV/playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T17:08:32Z
- **Entries / fixtures:** 6 / 6
- **Working:** 5
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 1 (403: 0, 404/410: 1, other: 0, retired: 0)
- **Publishable fixtures:** 5
- **Refused fixtures (no working feed):** 1

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Al Nassr vs. Al Hilal | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Al Nassr vs. Al Hilal | [Saudi Premier League] Al Nassr vs Al Hilal (FAWA) | dropped_404 | 404 | HTTP 404 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
