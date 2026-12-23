# Live-event pre-publish gate

- **Playlist:** `playlists/PremiumTV.m3u` (2026-12-22 scrape gate record)
- **Run:** 2026-12-22T12:58:17Z
- **Entries / fixtures:** 11 / 11
- **Working:** 5
- **Non-matchup event feeds:** 0 (0 working)
- **Dropped:** 6 (403: 0, 404/410: 0, other: 6, retired: 0)
- **Publishable fixtures:** 5
- **Refused fixtures (no working feed):** 6

## Refused fixtures

- **Los Angeles Clippers vs. Denver Nuggets** (`nbabasketball|denvernuggets|losangelesclippers`, NBA Basketball, 1 entry)
- **Los Angeles Lakers vs. Indiana Pacers** (`nbabasketball|indianapacers|losangeleslakers`, NBA Basketball, 1 entry)
- **Florida Panthers vs. St Louis Blues** (`nhlhockey|floridapanthers|stlouisblues`, NHL Hockey, 1 entry)
- **Philadelphia Flyers vs. Columbus Blue Jackets** (`nhlhockey|columbusbluejackets|philadelphiaflyers`, NHL Hockey, 1 entry)
- **Vancouver Canucks vs. Utah Mammoth** (`nhlhockey|utahmammoth|vancouvercanucks`, NHL Hockey, 1 entry)
- **Vegas Golden Knights vs. Carolina Hurricanes** (`nhlhockey|carolinahurricanes|vegasgoldenknights`, NHL Hockey, 1 entry)

## Interpretation

- Every entry was re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe.
- Only `working` feeds are publishable. A fixture with zero working feeds is refused entirely; no entry from it is published.
- The six refused fixtures had offline feeds (empty HLS playlist) at the 2026-12-22T12:58Z scrape; their refusal records come from `playlists/report.json` and are logged here in `live-event-gate.json`.
