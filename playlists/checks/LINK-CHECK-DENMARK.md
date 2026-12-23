# Deep link check - archives and category shelf

- **Run:** denmark confirmed-dead patch (2026-12-23 agent order) (`20261223T172348Z-2557`)
- **Started:** 2026-12-23T17:23:48Z  |  **Finished:** 2026-12-23T17:23:52Z  |  **Duration:** 3.4s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 11 from 11 playlist entries in 1 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 6 | 54.5% | answered with playable media |
| offline | 4 | 36.4% | confirmed dead - removed when patching |
| blocked | 1 | 9.1% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/countries/Denmark.m3u` | 11 | 6 | 4 | 0 | 1 | 0 |

## Patches applied

- Removed **4** confirmed-dead links across **1** playlists (working ratio 54.5%).
  - `Denmark.m3u`: -4 (11 -> 7)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `grevsen.dk` | 4 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| TV 2/Nord | playlist only, dns lookup failed | `http://grevsen.dk/live/catchuptv/catchuptv/14.m3u8` |
| TV 2/Øst | playlist only, dns lookup failed | `http://grevsen.dk/live/catchuptv/catchuptv/16.m3u8` |
| TV 2/Østjylland | playlist only, dns lookup failed | `http://grevsen.dk/live/catchuptv/catchuptv/17.m3u8` |
| TV/Midt-Vest | playlist only, dns lookup failed | `http://grevsen.dk/live/catchuptv/catchuptv/13.m3u8` |
