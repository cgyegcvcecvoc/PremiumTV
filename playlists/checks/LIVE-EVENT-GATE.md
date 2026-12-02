# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-02T02:23:58Z
- **Entries / fixtures:** 1 / 1
- **Working:** 0
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 1 (403: 0, 404/410: 0, other: 1, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 1

## Refused fixtures

| Fixture | Sport | Entries |
|---|---|---:|
| Bayern Munich vs. Hertha Berlin | Soccer | 1 |

## Dropped fixture entries

| Fixture | Feed | Outcome | HTTP | Reason |
|---|---|---|---:|---|
| Bayern Munich vs. Hertha Berlin | [football] Bayern Munich vs Hertha Berlin 1 (SPRTSBITE) | dropped_other | 503 | HTTP 503 |

## Derived playlists synchronized

| Playlist | Removed | Entries left |
|---|---:|---:|
| playlists/countries/USA.m3u | 1 | 3647 |
| playlists/live/USA.m3u | 1 | 3728 |

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
