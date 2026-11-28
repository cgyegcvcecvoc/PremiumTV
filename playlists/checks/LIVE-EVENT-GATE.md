# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u`
- **Run:** 2026-11-28T15:41:38Z
- **Entries / fixtures:** 7 / 3
- **Working:** 7
- **Non-matchup event feeds:** 3 (3 working)
- **Dropped:** 0 (403: 0, 404/410: 0, other: 0)
- **Publishable fixtures:** 3
- **Refused fixtures (no working feed):** 0

## Non-matchup event feeds

| Feed | Outcome | HTTP | Reason |
|---|---|---:|---|
| [Darts] Darts Players Championship Finals (FAWA) | working | 200 | hls, segment ok (65536 bytes) |
| [Formula 1] Formula 1 2026 - Qatar GP (iSTRMEAST) | working | 200 | hls, segment ok (65536 bytes) |
| [Golf LPGA] Golf LPGA Andalucia Costa del Sol (FAWA) | working | 200 | hls, segment ok (65536 bytes) |

No live-event entry was dropped; every entry had a working feed.

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- 403 and 404/410 are counted separately because they are conclusive; other probe failures are also withheld rather than published unverified.
