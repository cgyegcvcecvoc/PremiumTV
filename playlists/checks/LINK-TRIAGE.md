# Link triage

- **Run:** `20261225T193328Z-3072` — 9:41 AM recheck (catch-up +4h 51m)
- **Started:** 2026-12-25T19:33:28Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 4804
- **Still served by another link of the same station:** 743 links (including 2 restored feeds published under another country key)
- **Dead links whose station is not published:** 4061 links across 3820 stations
- **Lost stations with untried replacement candidates in the pool:** 86

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 2303 |
| `plex-live` | 504 |
| `free-tv` | 428 |
| `aria-plus` | 334 |
| `openstream` | 293 |
| `xtemus` | 174 |
| `BDIX-IPTV` | 173 |
| `samsung-tv-plus` | 168 |
| `matthuisman-mjh` | 103 |
| `tdtchannels` | 98 |
| `m3upt` | 83 |
| `aria` | 46 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1797 |
| quarantined: connection refused | 1501 |
| quarantined: playlist only, HTTP 403 | 390 |
| html page, not a stream | 337 |
| quarantined: variant HTTP 404 | 152 |
| HTTP 400 | 126 |
| quarantined: HTTP 404 | 92 |
| quarantined: playlist only, HTTP 404 | 89 |
| quarantined: empty HLS playlist | 81 |
| quarantined: playlist only, HTTP 400 | 35 |
| HTTP 458 | 31 |
| HTTP 451 | 19 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 5441
- **Already retained in the published playlist by the grace window:** 1204 links
- **Station still published under another link:** 1983 links
- **Station not published (at risk when grace expires):** 3458 links

### Unverified by reason

| Reason | Links |
|---|---:|
| TimeoutError | 1503 |
| HTTP 403 | 1475 |
| HTTP 429 | 1307 |
| gaierror | 353 |
| HTTP 401 | 224 |
| ConnectionRefusedError | 221 |
| SSLError | 98 |
| HTTP 503 | 74 |
| HTTP 502 | 52 |
| RemoteDisconnected | 36 |
| OSError | 20 |
| HTTP 500 | 18 |

### Unverified by source

| Source | Links |
|---|---:|
| `iptv-org` | 1749 |
| `aria-plus` | 1213 |
| `curated-channels` | 894 |
| `free-tv` | 455 |
| `plex-live` | 422 |
| `samsung-tv-plus` | 200 |
| `tubi-live` | 139 |
| `israel-tv-plus` | 56 |
| `openstream` | 49 |
| `aria` | 38 |
| `matthuisman-mjh` | 37 |
| `tdtchannels` | 35 |

## Lost stations to triage

These stations lost their last published link in this run and have an
untried URL for the same channel in the archive or a local source copy.
Check the candidate with `scripts/update_m3u.py` or restore it in its
source; publish it only after it plays.

| Station | Source | Dead reason | Candidate link | Decision |
|---|---|---|---|---|
| ספורט 1 HD (Sport 1) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport1/index.m3u8?token=a3e626b772bc92d4cd6366899cf3feef538d8520&expires=1797377276` | dropped |
| ספורט 2 HD (Sport 2) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport2/index.m3u8?token=3719dd15d952518edef15b655231973f3ca6d1b2&expires=1797377288` | dropped |
| ספורט 3 HD (Sport 3) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport3/index.m3u8?token=bab605aabd6136bd1044f2ac83acb9db7ce7f055&expires=1797377299` | dropped |
| ספורט 4 FHD (Sport 4) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport4/index.m3u8?token=eb34ebcc97a29d59d55d97605c5934d29999f11f&expires=1797377304` | dropped |
| CCTV-Billiards (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/ystq.m3u8?auth=testpub` | dropped |
| CCTV-Golf & Tennis (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/gefwq.m3u8?auth=testpub` | dropped |
| CCTV-Storm Football (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/fyzq.m3u8?auth=testpub` | dropped |
| JOJ Šport | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20%C5%A0port` | dropped |
| TVM Sport+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1055766&extension=ts&play_token=Zjn3rCkJXB` | dropped |
| CCTV-Health (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/wsjk.m3u8?auth=testpub` | dropped |
| CCTV-Women's Fashion SD (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/nxss.m3u8?auth=testpub` | dropped |
| CBS (Eastern Feed) | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/cbs/index.m3u8?token=test` | dropped |
| NBC (Eastern Feed) | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/nbc/index.m3u8?token=test` | dropped |
| Telemundo | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/wnjudt/index.m3u8?token=test` | dropped |
| Anibox | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=1fac8b353644c226b9b4120f289afa86&time=1771648802` | dropped |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| JEI TV | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=jei_jenung_540&sid=0U5gGVD8MUVHzIdG1JINTEXBzFPw1TS9XkiLqQM0&secret=8aabea762716b38bbc4b6c6fa0bbe509&time=1771648766` | dropped |
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| Nova M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=110831&extension=ts&play_token=9CK54D3c1U` | dropped |
| NRK 3/NRK Super | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247416&extension=ts&play_token=Jeggh7r4L9` | dropped |
| One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450746&extension=ts&play_token=nbfX7IVu0m` | dropped |
| Parliament TV | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301957&extension=ts&play_token=ZuqGvOjvMU` | dropped |
| Pink M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=161987&extension=ts&play_token=fxDqR1gSUt` | dropped |
| Prva | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1600471&extension=ts&play_token=PiLQLd9ls9` | dropped |
| Sky Atlantic | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177654&extension=ts&play_token=wAewzgUq9E` | dropped |
| Sky Uno | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177743&extension=ts&play_token=Z68UBOMXTr` | dropped |
| Smash | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450730&extension=ts&play_token=zG1pZ4KihJ` | dropped |
| Stryk TV | `free-tv` | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-23T13:21:21Z) | `https://FFFFFFF110156200.tvustream.com/ryfy.m3u8` | dropped |
| Tooniverse | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=tooniverse_540&sid=1UJHEirDzlX6b0U2JY7vH7DGkPolJyz1eb9pjKwU&secret=47b667ee1999652cb92cf9cb73c4e654&time=1771648662` | dropped |
| TV 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247421&extension=ts&play_token=Xb5nKEjfRM` | dropped |
| TV 3+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=557422&extension=ts&play_token=DcI8Baa9f8` | dropped |
| TV Vijesti | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162082&extension=ts&play_token=br1FSIQQBd` | dropped |
| TV6 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247439&extension=ts&play_token=CQ0l56v3iJ` | dropped |
| TV8 | `aria` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `https://hlslive-web-gcdn-skycdn-it.akamaized.net/TACT/11223/tv8web/master.m3u8?hdnts=st=1764666351~exp=1829466206~acl=/*~hmac=b0e9165b6c55027903ad103c8219f363d8765eb300c0d9a339e9767fc3509556` | dropped |
| TVCG 1 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162080&extension=ts&play_token=nuxqIxEjN2` | dropped |
| TVCG 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162081&extension=ts&play_token=9cYB0Y4GuY` | dropped |

… and 46 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 145 — 15 restored, 130 dropped

Kept in `playlists/checks/link-triage-decisions.json` so an accepted
drop stays on record across later runs.

| Station | Source | Decision | Detail |
|---|---|---|---|
| Jalsha Movies | `BDIX-IPTV` | dropped | Dropped: candidate failed deep probe (connection refused). |
| BBC First | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| CS Film | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| CS History | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| CS Mystery | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Frisson TV | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| ICI Explora | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| JOJ 24 | `aria-plus` | dropped | Dropped: candidate failed deep probe (html page, not a stream). |
| JOJ Cinema | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| JOJ Family | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| JOJ Plus | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| JOJ Šport | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| MA tv | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Markíza TN Live | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Mediaset Italia | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Mediaset TGCOM 24 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Nova M | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| NR SR | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| NRK 3/NRK Super | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| NTV (CJON-DT) | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| One | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Parliament TV | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Pink M | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Prva | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| RTÈ Kids Jr | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Smash | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TSN 1 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TSN 3 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TSN 4 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TV 2 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TV 3+ | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TV Vijesti | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TV6 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TVCG 1 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TVCG 2 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TVM Sport+ | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| TVM+ | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Univision Canada | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Virgin Media One | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Xejk | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| ČT sport Plus | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| [Italy Serie A] Atalanta vs Napoli 2 (FAWA) | `doms9` | dropped | Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| [Spanish La Liga] Deportivo la Coruna vs Real Madrid 2 (FAWA) | `doms9` | dropped | Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| TSN 2 | `doms9` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| KBS 1TV | `free-tv` | dropped | Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| CETV-3 | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Paravision | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| SUR TV Itapua | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| TV Camara (Paraguay) (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| ספורט 1 HD (Sport 1) | `israel-tv-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 2 HD (Sport 2) | `israel-tv-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 3 HD (Sport 3) | `israel-tv-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 4 FHD (Sport 4) | `israel-tv-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Nascar (1080p) [Geo-blocked] | `openstream` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Life+Style | `plex-live` | dropped | Dropped: candidate failed deep probe (dns lookup failed). |
| Cortes de Castilla y León | `tdtchannels` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| Miami TV Fashion | `tdtchannels` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Combat War Channel | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| FreeTV Drama | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| FreeTV Estelar | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| GrowthDay Network | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Hot Wheels Action | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| Paranormal Files | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| STVR :24 | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Virgin Media Two | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| CCTV-5+ | `BDIX-IPTV` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| [NFL] Lions @ Vikings | Main Feed (FUTBOLX) | `doms9` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| PBS Kids | `xtemus` | dropped | Dropped: candidate failed deep probe (empty HLS playlist). |
| Вистел | `free-tv` | dropped | Dropped: candidate failed deep probe (connection refused). |
| HRT 3 | `free-tv` | dropped | Dropped: candidate failed deep probe (variant HTTP 403). |
| IRIB Amoozesh | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Mostanad | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Namayesh | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Nasim | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Ofogh | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Omid | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Tamasha | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB TV4 | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Varzesh (Backup) | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| RTP Memória | `m3upt` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| TGRT Haber (720p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| ServusTV (576p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| IRIB Quran | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| STV Ⓖ | `free-tv` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| +tdp | `tdtchannels` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La 1 Canarias (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La 1 Catalunya (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| TVE Internacional Europa | `tdtchannels` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| CCTV-Billiards (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| CCTV-Golf & Tennis (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| CCTV-Storm Football (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Major League Cricket | `BDIX-IPTV` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| CCTV-Health (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| CCTV-Women's Fashion SD (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Food Network | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| CBS (Eastern Feed) | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| NBC (Eastern Feed) | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Anibox | `aria` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| JEI TV | `aria` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| NSTV (720p) | `openstream` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Sky Atlantic | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Sky Uno | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Stryk TV | `free-tv` | dropped | Dropped: candidate failed deep probe (dns lookup failed). |
| Telemadrid | `free-tv` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Tooniverse | `aria` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| TV8 | `aria` | dropped | Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| tvN Show | `aria` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| ABC (Eastern feed) | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| PixL TV (720p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| TeleXitos | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Unimás | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| CCTV-Storm Theater (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| CCTV-The First Theater (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| HBO Hits | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Colors Super (396p) | `iptv-org` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Sony One | Series Comedia | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| CCTV-Storm Music (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Sony One | Hits Acción | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | Hits Comedia | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| CBC News Quebec | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Crime 360 | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| FilmRise Action | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | Action Hits | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | Comedy Hits | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | Comedy TV | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | FAVES | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One | Thriller TV | `plex-live` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| CCTV-Weapon & Technology (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Parvasi TV (720p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| CCTV-Culture of Quality SD (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Xinjiang TV 5 | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Xinjiang TV 8 | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Novelisima (1080p) | `iptv-org` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| CCTV-World Geography SD (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Cricket Gold | `matthuisman-mjh` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Escape to the Country | `matthuisman-mjh` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Ghost Hunters | `matthuisman-mjh` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| KOLD Tucson AZ | `localnow` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 404). |
| CCTV-Nostalgia Theater (1080p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (connection refused). |
| TV Florida USA PT | `tdtchannels` | dropped | Dropped: candidate failed deep probe (playlist only, connection refused). |
| 12TV Alicante | `tdtchannels` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Futsalmafer.tv | `tdtchannels` | dropped | Dropped: candidate failed deep probe (connection refused). |
| Telemundo | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| NRK 1 | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| WTAP Parkersburg WV | `localnow` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 404). |
