# Link triage

- **Run:** `20261229T155049Z-3072` — 9:41 AM recheck (catch-up +1h 09m)
- **Started:** 2026-12-29T15:50:49Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 4116
- **Still served by another link of the same station:** 656 links
- **Dead links whose station is not published:** 3460 links across 3279 stations
- **Lost stations with untried replacement candidates in the pool:** 82

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1979 |
| `plex-live` | 422 |
| `free-tv` | 364 |
| `aria-plus` | 311 |
| `openstream` | 214 |
| `BDIX-IPTV` | 193 |
| `xtemus` | 174 |
| `samsung-tv-plus` | 163 |
| `tdtchannels` | 89 |
| `m3upt` | 72 |
| `aria` | 37 |
| `nexonic-iptv` | 26 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1684 |
| quarantined: connection refused | 1459 |
| html page, not a stream | 338 |
| quarantined: playlist only, HTTP 403 | 188 |
| HTTP 400 | 116 |
| quarantined: HTTP 404 | 57 |
| quarantined: variant HTTP 404 | 44 |
| quarantined: empty HLS playlist | 41 |
| HTTP 458 | 32 |
| quarantined: playlist only, HTTP 400 | 25 |
| quarantined: playlist only, HTTP 404 | 24 |
| HTTP 451 | 15 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 10715
- **Already retained in the published playlist by the grace window:** 4144 links
- **Station still published under another link:** 6075 links
- **Station not published (at risk when grace expires):** 4640 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 429 | 6563 |
| TimeoutError | 1540 |
| HTTP 403 | 1521 |
| gaierror | 349 |
| ConnectionRefusedError | 205 |
| HTTP 401 | 191 |
| SSLError | 97 |
| HTTP 503 | 64 |
| RemoteDisconnected | 44 |
| OSError | 31 |
| HTTP 502 | 26 |
| HTTP 500 | 18 |

### Unverified by source

| Source | Links |
|---|---:|
| `samsung-tv-plus` | 4145 |
| `iptv-org` | 2473 |
| `plex-live` | 1402 |
| `aria-plus` | 1186 |
| `free-tv` | 467 |
| `tubi-live` | 238 |
| `roku-channel` | 195 |
| `doms9` | 88 |
| `openstream` | 69 |
| `israel-tv-plus` | 69 |
| `vbskycn-iptv` | 59 |
| `matthuisman-mjh` | 59 |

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
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| Fem | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=306388&extension=ts&play_token=pxL4YyP3Nj` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| Nova M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=110831&extension=ts&play_token=9CK54D3c1U` | dropped |
| NRK 1 | `curated-channels` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247417&extension=ts&play_token=r9LHGnkQCC` | restored |
| NRK 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247418&extension=ts&play_token=u15ZC0RK4Z` | dropped |
| One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450746&extension=ts&play_token=nbfX7IVu0m` | dropped |
| Parliament TV | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301957&extension=ts&play_token=ZuqGvOjvMU` | dropped |
| Pink M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=161987&extension=ts&play_token=fxDqR1gSUt` | dropped |
| Prva | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1600471&extension=ts&play_token=PiLQLd9ls9` | dropped |
| Sky Arte | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=1167209&extension=ts&play_token=IfXa0tAoqG` | dropped |
| Sky Atlantic | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177654&extension=ts&play_token=wAewzgUq9E` | dropped |
| Sky Uno | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177743&extension=ts&play_token=Z68UBOMXTr` | dropped |
| Smash | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450730&extension=ts&play_token=zG1pZ4KihJ` | dropped |
| Stryk TV | `free-tv` | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-23T13:21:21Z) | `https://FFFFFFF110156200.tvustream.com/ryfy.m3u8` | dropped |
| TV 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247421&extension=ts&play_token=Xb5nKEjfRM` | dropped |
| TV 3+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=557422&extension=ts&play_token=DcI8Baa9f8` | dropped |
| TV Norge | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247427&extension=ts&play_token=p4tHzgUFRf` | dropped |
| TV Vijesti | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162082&extension=ts&play_token=br1FSIQQBd` | dropped |
| TV6 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247439&extension=ts&play_token=CQ0l56v3iJ` | dropped |
| TV8 | `aria` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `https://hlslive-web-gcdn-skycdn-it.akamaized.net/TACT/11223/tv8web/master.m3u8?hdnts=st=1764666351~exp=1829466206~acl=/*~hmac=b0e9165b6c55027903ad103c8219f363d8765eb300c0d9a339e9767fc3509556` | dropped |
| TVCG 1 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162080&extension=ts&play_token=nuxqIxEjN2` | dropped |
| TVCG 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162081&extension=ts&play_token=9cYB0Y4GuY` | dropped |
| TVM+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301960&extension=ts&play_token=Rz5DvvHYWR` | dropped |
| Virgin Media One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=79944&extension=ts&play_token=n1uYnwFWko` | dropped |
| Virgin Media Two | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=79943&extension=ts&play_token=YTUh7jaIoo` | dropped |

… and 42 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 777 — 18 restored, 759 dropped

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
| Fem | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| NRK 2 | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Sky Arte | `aria-plus` | dropped | Dropped: candidate failed deep probe (connection refused). |
| TV Norge | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| Adventure Earth | `plex-live` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| CINEPRIDE | `plex-live` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| COPS | `plex-live` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Documentary+ | `plex-live` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Barbie and Friends | `vizio-watchfree` | dropped | Dropped: candidate failed deep probe (HTTP 400). |
| Aym Sports TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Azteca Deportes Network | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DAZN Rise | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GFN Football TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GFN Football TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Golf Channel (United States) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Marquee Sports Network (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rugby Challenge | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cry Babies | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNBC Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Anime Visión | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Anime Visión Classics | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boomerang | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Club | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 100% Weihnachten - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 100% Weihnachten - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 100% Weihnachten - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4Fangs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 9 канал Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A tu per tu | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ABC TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Acción - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Actionfilme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Actionfilme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Actionfilme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| All the K-Pop Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Archivos Forenses | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Argentina 12 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ATV+ Noticias | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Banaadir TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Barricada TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Blue Sky | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTV Chattogram | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Budakalász Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bulsho TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| C5N Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channels TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Christmas Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cine Feel Good – Verdi TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cines Verdi TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comarca TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comedia - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Congress Channel 1 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Congress Channel 2 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crónica TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV (中視) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Curro Jimenez | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dating hinter Gittern | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dating hinter Gittern | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dating hinter Gittern | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DION | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DW | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Echos du Monde | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Confidencial | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Destape Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El País | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Emoción Atres | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Encuentro Ⓨ Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ErdélyTV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FailArmy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FailArmy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Binge Watch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Crimenes Verdaderos | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Sci-Fi | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Série Populaire | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| France Inter Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Acción | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Banda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Clásico | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Estelar | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Live | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galmudug TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gata Salvaje | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gata Salvaje | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Historias de Corazón | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homeful | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homeful | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Horn Cable TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HRT 4 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IB3 Global Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jubbaland TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 10 Norge Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KBS Korea Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KBS World Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KGS TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KNR1 Ⓨ Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KNR2 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Komödien - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Komödien - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Komödien - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Abeja Maya | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LN+ Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lokal-TV Uddevalla / Fyrbodal-TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mad Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MM Somali TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mongol TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Muz TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MyPadel TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Novelas de Siempre | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV Kenya Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pakapaka Ⓨ Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Películas Top - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Planeta de Cine | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Platos Sucios | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Platos Sucios | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pocoyó | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pontos | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PTS (公視主頻) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PTS Taigi (公視台語台) Ⓨ Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Qello Concerts | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Qello Concerts | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RBC Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Más | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Noticias | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Noticias | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red Bull TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rejo TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Acción | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Ana y los 7 | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Comedia | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Crimen | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Crimen | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Familia | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Familia | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Romance | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sahan TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sangre Fría | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sangre Fría | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SBT | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shabelle TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shark Tank | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smurf TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smurf TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Soap | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sobrévivi | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Somaliland National TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Best Of | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Gli imperdibili | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Serie da Ridere | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Shark Tank | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One The Blacklist | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Soundcity TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Space Live | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Space Live | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Spark TV Luz y Amor | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Studio Uno | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sundom TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TaiwanPlus Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tastemade en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televisión Pública Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Thessalia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TN Todo Noticias Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRM h24 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TTV Main Channel (臺灣電視台) Ⓨ Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2020 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Info | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Un medico in famiglia | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Un Village Francais | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Urbana Tevé | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| wedo amor | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| wedo amor | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Amor Piel Salvaje | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Amor Piel Salvaje | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Western Bound Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wineman | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wineman | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wör TV Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| X-MAS Mix | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ya Que La Vérité La Chaine | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Z Nation | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Z Nation | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zona Investigación | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ABC News (AU) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Africanews Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel News Asia Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channels 24 Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Headlines International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Headlines International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV News Channel (中視新聞台) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews по-русски Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Albania Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews em Português Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Greek | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italian Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FTV News (民視新聞台) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Joy News Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Newsmax en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Newsmax en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sky News (UK) Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVC News Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Stories | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Stories | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Family | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LBA Classics | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Thriller | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Film d’azione | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Film divertenti | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One | Series Thriller | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One | Séries Thriller | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Thriller TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tock Tock Movies | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| เพลงฮิตยุค 2000 | Vol.19 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HOT HITS ต้องร้องตาม | Vol.9 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JUGG CHAWIN | Vol.27 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Azerbaijan Ⓢ Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Colonna Tv Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SONGTOPIA GIRL | Vol.5 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Action HITS | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Action HITS | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Action HITS | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Comedy Hits | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Comedy HITS | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อคอกหัก | Vol.1 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อค·ครบ·รส | Vol.10 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ส่งเพลงนี้ตามจีบเธอ | Vol.11 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| รักพังพังกับใจบางบาง | Vol.12 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| รุ่นใหญ่ใจต้องนิ่ง | Vol.13 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| สิ้นเดือนไม่สิ้นใจ | Vol.14 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อคหมดใจ | Vol.15 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ฝนก็ตก อกก็หัก | Vol.16 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| กอดหมอน นอนเหงา | Vol.17 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| อกหักตั้งแต่ยังไม่ได้คบ | Vol.18 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| คิดถึงหนักมาก | Vol.2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| โตมากับเพลงร็อค | Vol.20 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ฟังตอนไหนก็อิน! | Vol.21 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ถ้าโลกมันกลม ทำไมเธอไม่วนกลับมา | Vol.22 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| เจ็บแบบร็อคร็อค | Vol.23 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ตกลงนี่น้ำฝนหรือน้ำตา | Vol.24 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| เพลงสามัญประจำร้านเหล้า | Vol.25 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| แค่ไปทะเลกับเธอ และฟังเพลงบ้านเราไปด้วยกัน | Vol.26 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ถ้าคนมันใช่...คงมีสักวันที่เราจะวนกลับมาเจอกันอีก | Vol.28 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ฤดูกาลเปลี่ยนไป แต่ใจยังเหมือนเดิม | Vol.29 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| มีนา เมื่อไหร่จะมีใจ | Vol.3 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| อากาศหนาวๆ ส่งเพลงไปจีบสาวให้หายเหงา | Vol.30 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ฟังสบาย สายชิล | Vol.4 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| เลิกกันไปแล้ว ตัดใจไม่ได้สักที | Vol.6 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| สงกรานต์นี้ขอขันเดียวพอ ขันหมาก!! | Vol.7 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ปลุกพลัง หลังหยุดยาว | Vol.8 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Drama Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Drama Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Drama Filme - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Series Gratis | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Drama | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Películas de Drama - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Series | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Comedy TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One | Séries Comédie | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Venevisión Internacional | `roku-channel` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Adventure Earth | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| All My Children | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| All Reality We TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| American Pickers Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beach Bonfire Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Blippi | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bob Ross | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ça c’est drôle | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Campfire Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Carwow | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC Docs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Calgary | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Edmonton | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Manitoba | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News New Brunswick | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Newfoundland & Labrador | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News North | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Nova Scotia | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Ottawa | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News PEI | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Saskatchewan | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Windsor | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CJ ENM K-Food & Travel | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Come Dine With Me | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Conan O'Brien TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS Reloaded | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Corner Gas | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmic Frontiers | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cozy Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crime up Close | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crunchyroll | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV Crime | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV Movies | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV News | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cutlers Court | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Zone | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Divorce Court | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Everyday | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Black TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Canadien | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Classic TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Free Movies | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Horror | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Made In Canada | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Sci-Fi | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise True Crime | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Western | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fresh Movies | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GB News | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gone Fishing | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Island Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Luxe Fireplace Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Naruto | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ocean Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Price is Right | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Property Brothers | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rainy Day Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sailor Moon | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Scare Tactics | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smosh | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SMTOWN | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Spark TV Light & Love | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SportsGrid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Movie Music | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stories by AMC | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Storm Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Strawberry Shortcake | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super Channel Uncovered | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Survivorman on Plex | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tastemade | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Team Liquid | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Asylum | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The First 48 | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Hotel Inspector | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Jack Hanna Channel | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Outer Limits | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Price is Right Drew Carey | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Ringer from Spotify | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Try Guys | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Walking Dead Universe | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Yorkshire Vet | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Three's Company | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Un Si Grand Soleil | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unidentified | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UnXplained Zone | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Winter Vibes | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| World Poker Tour | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xplore | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Outdoor | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZooMoo | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| American Crime Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Artist of the Year | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bewitched | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beyblade | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Carwow | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Headlines International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dhar Mann TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dragons’ Den | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DW | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Emergency 24/7 | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mark Rober TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PICK Monkey Rescue | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Poldark | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sky Sports Classics | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sky Sports Stories | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One Dragons Den | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| True Crime Now | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Info | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| wedo big stories | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| American Crime Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arthur | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bondi Vet | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crime 360 | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Everyday | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ghost | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homicide Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| I Survived… | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Intervention | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Little Women: LA | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Live PD Presents | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mayday: Air Disaster | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Modern Marvels | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Most Haunted | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mountain Men | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mythbusters | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Wild | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Relic Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| River Monsters | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rookie Blue | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smurf TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sparkle Movies - Light & Love | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stars Central | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Undercover Boss | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Western Bound | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asianet News Telugu Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JOJO TV | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News18 Telugu Ⓨ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DeAPlaneta Kids | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toonee | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| True Spark Jump | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| สงครามโทรจัน - เมื่อกรุงทรอยต้องล่มสลายเพราะแอปเปิ้ลลูกเดียว | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ยูเครน - รัสเซีย เหตุการณ์ขัดแย้ง 1,000 ปี | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ชีวิต(ไม่)ลับของอัลเบิร์ต ไอน์สไตน์ (1879 – 1955) | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| สงครามเย็น ปี 1945 - 1991 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม 2001 a Space Odyssey | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 3 ผู้นำฝ่ายอักษะใน WW2 - Hirohito Mussolini Hitler | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Adolf Hitler - ช่วงชีวิตวัยหนุ่ม Part 1 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Benito Mussolini - ลาออกจากครูเพื่อยึดประเทศ | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Charlie Chaplin - ชีวิตที่(ไม่)ตลกของราชาตลก | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Che Guevara จากหมอสู่นักปฏิวัติ | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Communist Leader - รวมผู้นำโลกคอมมิวนิสต์ตอนที่ 1 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Fight Club - มนุษย์ ถูกพิพากษาให้มีเสรีภาพ | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| George Orwell - สู้เผด็จการด้วยปลายปากกา | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hirohito - เส้นทางชีวิตจักรพรรดิและบทบาทในสงครามโลกครั้งที่ 2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hitler Rise to Power - วิธีสร้างอาณาจักรไรซ์ที่ 3 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Joseph Goebbels จอมวางแผนแห่งนาซี | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Karl Marx - ชีวิต อุดมการณ์ และความตาย | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Korean War ปี 1945-1953 สงครามที่ถูกลืม | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Michael Faraday - จากลูกจ้างเย็บหนังสือสู่นักวิทยาศาสตร์ผู้ยิ่งใหญ่ | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nature Moments | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oppenheimer - ชีวิตแสนอาภัพของบิดาปรมาณู | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Podcast เจ้าแห่งการโฆษณาชวนเชื่อ เกิบเบิล | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pol Pot - กำเนิดพลพต และเขมรแดง Part 1/2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pol Pot - อวสานเขมรแดง Part 2/2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Saigo Takamori - The Last True Samurai | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sigmund Freud - ชายผู้ค้นพบจักรวาลแห่งจิตใต้สำนึก | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Space Race - เมื่อนักวิทย์นาซีกลายเป็นผู้ก่อตั้งนาซ่า (1946-1969) | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Taxi Driver(1976) | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Curious Case of Benjamin Button | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Dark Knight - นี่คือหนังซุปเปอร์ฮีโร่ที่ดีที่สุด ? | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Green Mile | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Iran - Iraq War(1979 - 1988) อิหร่านและอิรัก Vol. 1 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Iran - Iraq War(1979-1989) - จุดจบสงครามอิหร่าน อิรัก Vol. 2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tommaso Buscetta - ชายผู้ล้มอาณาจักร Cosa Nostra แห่งซิซิลี | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vietnam War 1858-1975 - สงครามเวียดนาม | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Walter Mitty - วิธีสร้างคุณค่าให้ตัวเอง | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Winston Churchill - ฮีโร่ หรือวายร้าย | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pluto TV Comedias Romanticas | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ATN News | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| beIN SPORTS | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 24 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Network | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Somoy TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Business Network (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crime 360 Canada | `ae-networks` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HAPPY TV | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ฟาร์มทีวี HD | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ถิ่นใต้ IPTV | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Media TV | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| O shopping | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Police TV | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Topline | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| True Shopping | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TrueSelect | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVD Momo | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVD1 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| V2H2 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| V2H8 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| V2H9 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| White Channel | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Yateem TV | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A3 Bikini | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| abc News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arirang | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC World News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBSN | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel News ASIA | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cheddar | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN indonesia | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DW News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Business | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PIX 11 | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RAI News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RT News | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5Monde | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
