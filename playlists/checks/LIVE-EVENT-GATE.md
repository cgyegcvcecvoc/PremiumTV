# Live-event pre-publish gate

- **Playlist:** `/home/runner/work/PremiumTV/PremiumTV/playlists/PremiumTV.m3u`
- **Run:** 2027-01-01T15:32:41Z
- **Entries / fixtures:** 10 / 10
- **Working:** 9
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 1 (403: 0, 404/410: 0, other: 0, retired: 1)
- **Publishable fixtures:** 9
- **Refused fixtures (no working feed):** 1

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| New Orleans Pelicans vs. Los Angeles Lakers | NBA Basketball | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| New Orleans Pelicans vs. Los Angeles Lakers | [NBA Basketball] New Orleans Pelicans vs Los Angeles Lakers 2 (FAWA) | dropped_retired | 0 | retired after a previous dead probe |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
- Event URLs with a signed or expiring query token are withheld without probing: they rot before the next scheduled scrape publishes.
