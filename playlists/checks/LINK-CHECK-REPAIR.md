# Deep link check - archives and category shelf

- **Run:** confirmed-dead repair for verify (`20261223T132602Z-2539`)
- **Started:** 2026-12-23T13:26:02Z  |  **Finished:** 2026-12-23T13:27:25Z  |  **Duration:** 83.9s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 5636 from 5645 playlist entries in 23 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 4442 | 78.7% | answered with playable media |
| offline | 745 | 13.2% | confirmed dead - removed when patching |
| unreachable | 400 | 7.1% | timeout or server error - kept, may recover |
| blocked | 58 | 1.0% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/Priority_Channels.m3u` | 15 | 13 | 1 | 0 | 1 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 1 | 13 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 165 | 91 | 64 | 7 | 3 | 0 |
| `playlists/countries/Bolivia.m3u` | 84 | 43 | 41 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 30 | 38 | 0 | 1 | 0 |
| `playlists/countries/Cameroon.m3u` | 11 | 6 | 5 | 0 | 0 | 0 |
| `playlists/countries/Colombia.m3u` | 139 | 68 | 64 | 0 | 7 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 60 | 27 | 32 | 0 | 1 | 0 |
| `playlists/countries/Croatia.m3u` | 15 | 8 | 6 | 1 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 11 | 6 | 4 | 0 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 230 | 132 | 89 | 9 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 70 | 35 | 35 | 0 | 0 | 0 |
| `playlists/countries/El_Salvador.m3u` | 23 | 13 | 10 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 94 | 47 | 47 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 35 | 8 | 27 | 0 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 75 | 33 | 41 | 0 | 1 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 13 | 9 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 17 | 8 | 9 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 35 | 18 | 16 | 1 | 0 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 5 | 6 | 0 | 0 | 0 |
| `playlists/countries/Senegal.m3u` | 8 | 5 | 3 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 64 | 35 | 27 | 0 | 2 | 0 |
| `playlists/live/USA.m3u` | 4378 | 3797 | 158 | 382 | 41 | 0 |

## Patches applied

- Removed **745** confirmed-dead links across **23** playlists (working ratio 78.7%).
  - `Priority_Channels.m3u`: -1 (15 -> 14)
  - `Arab_World.m3u`: -13 (14 -> 1)
  - `Argentina.m3u`: -64 (165 -> 101)
  - `Bolivia.m3u`: -41 (84 -> 43)
  - `Bulgaria.m3u`: -38 (69 -> 31)
  - `Cameroon.m3u`: -5 (11 -> 6)
  - `Colombia.m3u`: -64 (139 -> 75)
  - `Costa_Rica.m3u`: -32 (60 -> 28)
  - `Croatia.m3u`: -6 (15 -> 9)
  - `Denmark.m3u`: -4 (11 -> 7)
  - `Dominican_Republic.m3u`: -89 (230 -> 141)
  - `Ecuador.m3u`: -35 (70 -> 35)
  - `El_Salvador.m3u`: -10 (23 -> 13)
  - `Greece.m3u`: -47 (94 -> 47)
  - `Guatemala.m3u`: -27 (35 -> 8)
  - `Pakistan.m3u`: -41 (75 -> 34)
  - `Palestine.m3u`: -9 (22 -> 13)
  - `Panama.m3u`: -9 (17 -> 8)
  - `Paraguay.m3u`: -16 (35 -> 19)
  - `Rwanda.m3u`: -6 (11 -> 5)
  - `Senegal.m3u`: -3 (8 -> 5)
  - `Venezuela.m3u`: -27 (64 -> 37)
  - `USA.m3u`: -158 (4378 -> 4220)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `epg.provider.plex.tv` | 0 | 351 |
| `213.91.179.28:8000` | 32 | 0 |
| `138.121.15.230:9002` | 25 | 0 |
| `190.181.61.93:8000` | 22 | 0 |
| `fox.hostlagarto.com:8081` | 18 | 0 |
| `186.33.57.100:8000` | 17 | 0 |
| `ss2.tvrdomi.com:1936` | 15 | 0 |
| `149.100.11.252:8000` | 13 | 0 |
| `online.godstands.tv:5443` | 12 | 0 |
| `vodzong.mjunoon.tv:8087` | 11 | 0 |
| `vivo.solumedia.com:19360` | 10 | 0 |
| `38.134.250.110:8000` | 10 | 0 |
| `4.30.180.36:8420` | 10 | 0 |
| `190.60.41.52:25000` | 9 | 0 |
| `45.171.64.30:6060` | 8 | 0 |
| `eu1.servers10.com:8081` | 8 | 0 |
| `cloudvideo.servers10.com:8081` | 8 | 0 |
| `cdn4.mjunoon.tv:8087` | 8 | 0 |
| `s.emisoras.tv:8081` | 7 | 0 |
| `168.196.127.137:6001` | 7 | 0 |
| `103.86.132.58:9981` | 7 | 0 |
| `181.78.8.199:8000` | 6 | 0 |
| `181.78.12.119:16123` | 6 | 0 |
| `181.78.211.244:8005` | 6 | 0 |
| `live.amelbatv.co:81` | 6 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Nicktoons Arabia (1080i) | connection refused | `http://85.237.89.159:3342/ar-s/OSN-Nick-Toons-HD/index.m3u8` |
| Abu Dhabi TV | connection refused | `http://149.100.11.252:8000/play/a00m/index.m3u8` |
| MBC | connection refused | `http://149.100.11.252:8000/play/a02a/index.m3u8` |
| MBC 3 | connection refused | `http://149.100.11.252:8000/play/a028/index.m3u8` |
| MBC 4 | connection refused | `http://149.100.11.252:8000/play/a027/index.m3u8` |
| MBC 5 | connection refused | `http://149.100.11.252:8000/play/a026/index.m3u8` |
| America Sports (1080p) | connection refused | `http://200.50.155.180:8010/play/a0h0d/index.m3u8` |
| TyC Sports USA | connection refused | `http://45.170.130.224:8000/play/a020/index.m3u8` |
| CNM Noticias (720p) | connection refused | `https://vivo.solumedia.com:19360/moreno953/moreno953.m3u8` |
| Disney Jr. Latin America (1080p) | connection refused | `http://190.14.10.19:16000/play/a02d/index.m3u8` |
| Disney Jr. Latin America North HD (1080p) | connection refused | `http://181.78.14.26:4000/play/a073/index.m3u8` |
| Entel Gol+ (1080p) | connection refused | `http://186.33.57.100:8000/play/a2il/index.m3u8` |
| CEACOM TV (1080p) [Not 24/7] | connection refused | `https://eu1.servers10.com:8081/ceacom/index.m3u8` |
| Asi es mi Pueblo TV (720p) | connection refused | `http://190.181.61.93:8000/play/a00g/index.m3u8` |
| Delta TV | connection refused | `https://st.deltaboliviainstitucion.org:3778/hybrid/play.m3u8` |
| RTP (1080p) | connection refused | `http://190.181.61.93:8000/play/a00n/index.m3u8` |
| Max Sport 1 (720p) | connection refused | `http://213.91.179.28:8000/play/a0as` |
| Max Sport 2 (720p) | connection refused | `http://213.91.179.28:8000/play/a0at` |
| Max Sport 3 (720p) | connection refused | `http://213.91.179.28:8000/play/a0ar` |
| Max Sport 4 | connection refused | `http://213.91.179.28:8000/play/a05n` |
| Vivacom Arena | connection refused | `http://213.91.179.28:8000/play/a053` |
| CRTV Sports and Entertainment SD (360p) | connection refused | `https://live1.acangroup.org:1929/publiclive/crtv_sport/playlist.m3u8` |
| Balafon TV [Geo-blocked] | connection refused | `https://broadcasting-channels.com:9044/hls/test.m3u8` |
| CRTV News (1080p) | connection refused | `https://live1.acangroup.org:1929/publiclive/crtv_news/playlist.m3u8` |
| For You TV | connection refused | `https://stream.az-multimedia.com:3325/live/foryoutvlive.m3u8` |
