# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-12-11T23:19:46Z
- **Entries / fixtures:** 1 / 0
- **Working:** 1
- **Non-matchup event feeds:** 1 (1 working)
- **Dropped:** 0 (403: 0, 404/410: 0, other: 0, retired: 0)
- **Publishable fixtures:** 0
- **Refused fixtures (no working feed):** 0

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Tennis ATP] Tennis ATP Next Gen Finals (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

No live-event entry was dropped; every entry had a working feed.

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
- Confirmed 403/404/410 hashes are retired permanently and are withheld without probing if a later scrape re-adds the URL.
