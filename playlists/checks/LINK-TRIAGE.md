# Link triage

- **Run:** `20261229T175739Z-3242` — 3:07 AM daily scrape (catch-up +9h 49m)
- **Started:** 2026-12-29T17:57:39Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 4058
- **Also confirmed dead by active quarantine evidence (moved out of the report's unverified list):** 236 links
- **Confirmed-dead links in this triage:** 4294
- **Still served by another link of the same station:** 775 links
- **Dead links whose station is not published:** 3519 links across 3387 stations
- **Lost stations with untried replacement candidates in the pool:** 82

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1970 |
| `plex-live` | 711 |
| `free-tv` | 352 |
| `aria-plus` | 332 |
| `openstream` | 216 |
| `BDIX-IPTV` | 187 |
| `samsung-tv-plus` | 162 |
| `tdtchannels` | 89 |
| `m3upt` | 74 |
| `xtemus` | 51 |
| `aria` | 41 |
| `doms9` | 28 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1977 |
| quarantined: connection refused | 1468 |
| html page, not a stream | 216 |
| quarantined: playlist only, HTTP 403 | 188 |
| HTTP 400 | 116 |
| quarantined: HTTP 404 | 51 |
| quarantined: variant HTTP 404 | 44 |
| HTTP 458 | 43 |
| quarantined: empty HLS playlist | 41 |
| quarantined: playlist only, HTTP 400 | 25 |
| quarantined: playlist only, HTTP 404 | 22 |
| HTTP 451 | 15 |

## Unverified links (work these with retries)

- **Unverified links after quarantine evidence:** 10611
- **Already retained in the published playlist by the grace window:** 4645 links
- **Station still published under another link:** 6372 links
- **Station not published (at risk when grace expires):** 4239 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 429 | 6466 |
| TimeoutError | 1497 |
| HTTP 403 | 1482 |
| gaierror | 350 |
| ConnectionRefusedError | 204 |
| HTTP 401 | 191 |
| OSError | 103 |
| SSLError | 93 |
| HTTP 503 | 66 |
| HTTP 502 | 38 |
| RemoteDisconnected | 37 |
| HTTP 500 | 18 |

### Unverified by source

| Source | Links |
|---|---:|
| `samsung-tv-plus` | 4235 |
| `iptv-org` | 2563 |
| `aria-plus` | 1138 |
| `plex-live` | 910 |
| `free-tv` | 475 |
| `tubi-live` | 238 |
| `roku-channel` | 197 |
| `matthuisman-mjh` | 160 |
| `xtemus` | 155 |
| `doms9` | 116 |
| `israel-tv-plus` | 69 |
| `openstream` | 65 |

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
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| Nova M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=110831&extension=ts&play_token=9CK54D3c1U` | dropped |
| NRK 1 | `curated-channels` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247417&extension=ts&play_token=r9LHGnkQCC` | restored |
| NRK 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247418&extension=ts&play_token=u15ZC0RK4Z` | dropped |
| NRK 3/NRK Super | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247416&extension=ts&play_token=Jeggh7r4L9` | dropped |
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

… and 42 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 3650 — 27 restored, 3623 dropped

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
| ICI Explora | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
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
| TSN 2 | `doms9` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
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
| PBS Kids | `xtemus` | restored | Deep probe played HLS segments; restored from the unverified re-probe and published. |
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
| WTAP Parkersburg WV | `localnow` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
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
| Adventure Sports TV (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arryadia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AS3 Sport TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AUTOMOTORSPORT HD | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Awapa Sports TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Azteca Deportes | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BAND Sports | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| beIN SPORTS 2 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BEK Sports West (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bicolor+ Premium 2 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTN TV (Rwanda) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 2 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 3 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 4 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 5 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 6 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 7 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 8 SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport SK | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-16 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Claro Sports (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [CLUB FRIENDLY] Operário MS vs Londrina | English (STRMGATE) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Combate (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CRTV Sports and Entertainment SD (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| D Sport | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DSports Uruguay Premium (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Canal del Futbol (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El-Heddaf TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPN 2 Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPN 6 Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPN 7 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPN Deportes | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPN Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ESPNU | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eurosport 1 Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eurosport 1 Germany | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eurosport 1 Turkiye (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eurosport 2 Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FightBox Rossiya | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Five Stars Sports | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FOX (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FOX Central Guatemala (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FOX Central Nicaragua (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FOX Central Pamana (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Sports 501 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Sports 502 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Sports HD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FS1 | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Futbol (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUTV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Golf Channel | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Horse Racing] Horse Racing 1 (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Horse Racing] Horse Racing 2 (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTV Sports (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Int. Table Soccer Federation | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kozoom TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KSA Sports 1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net Sport (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Max Sport 1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Max Sport 2 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Max Sport 3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Max Sport 4 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MEGOGO Sport | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Meridiano TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Milan TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ON Sports+ (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ON Sports HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ovacion TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima Sport 1 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima Sport 2 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima Sport 3 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima Sport 4 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RUSH Sports (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Saudi Division 1] Al Bukiryah vs Al Najma (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Saudi Division 1] Al Okhdood vs Al Orubah (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Setanta Sports+ Georgia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKY SPORTS | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sky Sports 2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 1 (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 1 (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 2 (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 2 (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 3 Hindi (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 3 Hindi (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 4 Tamil (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 4 Telugu (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 5 (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 5 (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sport 1 (Slovakia) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sport 2 (Slovakia) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sport Extra (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sportsnet New York | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Sports Select 2 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Tanzania Ligi Kuu Bara] Kagera Sugar vs Pamba (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tigo Sports (Honduras) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tivibu Spor (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TJK TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT Sports Premium ArgentinaHD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tour Spot TV (1280p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TUDN | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TUDN (Mexico) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Sport | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Sport | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVJ Sports (Jamaica) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TyC Sports USA | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [UAE League] Al Sharjah vs Al Nasr (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [UAE League] United FC vs Khorfakkan (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Sports | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vinh Long TV 4 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vinx TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vivacom Arena | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Volleyball (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV Plus (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV6 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Willow (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Win+ Futbol (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Win Sports | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| YES | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Agro TV (Turkiye) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bajo Techo TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BamBarBia.TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC Lifestyle | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beach TV Florida & Alabama (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beach TV Key West & Florida Keys (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beach TV Myrtle Beach & The Grand Strand (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beach TV Panama City (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beauty ON (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Biznet Adventure (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Biznet Lifestyle (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caccia e Pesca (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-12 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-17 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CEACOM TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNM Noticias (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Costa Rica Channel (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DMAX (Italy) HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DMAX (Spain) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DMAX (Turkiye) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Donna Shopping Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Extra ProNews (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fashion Finds (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FashionTV (India) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Guide Love TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HANDICAP TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HGTV Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hogar TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Home+ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kaloopy TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kitchen TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KNOV-CD 41.1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lao SV TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Okhota i rybalka (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ON Style TV | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Productiva TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| QVC (Germany) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| QVC (Italy) (540p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Reality UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red Interior TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTG int. | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Senales TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SOS Docteur TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tanzania Safari Channel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teletur (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TLC Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TLC Latin America Brazil (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TLC (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Travel+Adventure HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Travel Mix 4K (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Travel XP Bangla | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVAgro (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN Style (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| U Travel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vkus (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WIMN-TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bravo TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC 1 [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC West (San Diego) (1080p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC WTVJ (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemundo Internacional (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemundo Internacional Central America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| USA Network Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC Sports Philadelphia | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boomerang Reborn | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Classics | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Asia Vietnam (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network CEE Bulgary | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network HD+ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Latin America Brazil (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Latin America North Atlantic (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Latin America South Atlantic (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Latin America South Pacific (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network (Pakistan) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network/Toomani Extras | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network (Turkiye) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network (United Kingdom) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoonito Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoonito Latin America Brazil (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoonito (United Kingdom) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Jr. Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Jr. Latin America North HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Jr. Latin America South (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dreiko TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Free Stuff (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Geekdot | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JapanimTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lenz Animation | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lost Cartoon Treasures (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NickOnline Bob Esponja (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NickOnline HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tiguerito TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Time (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toonami Aftermath (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toonami Aftermath Movies (540p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toonami Aftermath Radio (480p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toonami Aftermath West (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KET Louisville KY (WKMJ-TV) (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KET2 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Kids Eastern/Central (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 13 Entretención | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 13 Prime | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Хуго 2 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Київ 24 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 360 TV (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4 Fun TV Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4 You Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4E | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 5tv (608p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Небеса ТВ7 Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 8 TV Cadiz (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A-Plus TV | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| À Punt TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aan TV | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AB Channel | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Abc Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Abu Dhabi TV | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ada TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ADtv Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AGR FM TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aguila TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aigaio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ajyal TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Ghad Plus | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Madina (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Qamar TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Rasheed | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alsacias Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Amigos TV Chiquimula | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antena 3 Internacional (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antena Seis TV (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antenna 3 Veneto Nord Est | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Anzoategui TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ARB | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ARB Gunes | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aris 24 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aristanis SuperTv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arte Network Orler | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aunar | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Azteca 7 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Azteca Uno | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| B+ TV (480p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| B15 Fresnillo (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| B15 Zacatecas (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baan Baan TV 73 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bajai TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BAND | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Basilicata 1 Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Belarus-4 Vitebsk (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Binh Thuan TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boca Chica TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boing | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bruno Masi TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BVC | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CAD TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cadena TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CalaAction (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CalaWeather (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CalaWesterns (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caldera Vision (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Can Tho TV 3 | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 11 de la Costa (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Chiquimula (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Esquipulas (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 La Rioja (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 3 Tacural | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 Catalunya (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 Mallorca (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 Tenerife | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 TV Cozumel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 7 Salta (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 7 Talanga Vision (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 79 La Costa (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 79 Mar del Plata | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 79 Puan (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 79 Santa Clara del Mar (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 79 Villa Maza | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 8 C&C Producciones | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 9 Resistencia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 99 Miramar | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Action | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Catorce | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Congreso | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal DTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Latino 54 (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Multivision (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Sete (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Vive | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CanalCosta Huelva (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canale 10 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Capital TV HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caracol | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cascara TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Catatumbo TV (406p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Catve FM (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Catve Master TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Catve2 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC TV8 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-13 | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CDN (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Center TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel-16 (406p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Choice (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cine.AR | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Citizen TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CityTV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ciudad TV Resistencia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CK 1 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CLTV 36 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNC Pereira (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNC Tulua (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colome TV (614p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ConecTV Brasil (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Coral TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Corazon TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Correa Radiovision (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Corrientes TV (352p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmos Tv (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Coto Brus TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CromTV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cuatro | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cubavisión Internacional | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cubavisión Internacional | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cúla4 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cultura Fast (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CV Vision TV (288p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CVM (Jamaica) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dac TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dajto | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dak Lak TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Decima TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Delta Evros | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Delta TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DELTA TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Delta TV Canal 50 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DeltaTV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deportes13 Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DeporTV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Digital Vision 63 (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney TV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| dk4 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DMAX | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DMAX | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dnipro TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Doma | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DR 1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DR 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DR Ramasjang | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DTV Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Duta TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| è Tv Umbria | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Egnatia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Elias Pina TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Enfoque Digital TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Entella Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Epiloges TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Epirus TV1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Epsilon TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ERi-TV 1 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ERT 1 Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ERT 2 Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ERT 3 Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Estepona Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ETV Manisa (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Extra Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FDF | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fehervar TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fórmula Noticias | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Foro TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Frii | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Frikanalen (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Futura | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FX | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Garuda TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gazi TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GH Television (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Global Televisión | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Globo Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Globoplay Novelas (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gnomi TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Golden Plus (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GS Channel | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gyöngyös TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO 2 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hechos Ecuador (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hegyvidék TV (Buda TV) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLAJ-DTV (352p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLCT-DTV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hola TV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hollywood | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| iCC+ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Imperial TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| InPlus Pakistan | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Inter TV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Intuitiva TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| iON TV UK | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ionian TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Iquique TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Aflak (Lorestan) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Baran | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Fars | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Ghazvin | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Isfahan | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Kerman | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Kurdistan | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Sahand | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Salamat | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Sepehr | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Tabarestan (Mazandaran) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Tehran | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB West Azarbayjan | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Islita TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Italia 7 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Italia 8 Prestige | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Italia Channel | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jalsha Bangla BD | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JBN TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jimani TV (360p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JNN (Jamaica) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jogja TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| K2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 4 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 5 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal S | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanali 7 Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanizsa TV (400p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kantipur TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kapos TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KCTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kecskemeti TV (416p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Komaromi Televizio (400p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kos TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kriti 1 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La 2 (Catalunya) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La 5 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Descarga TV [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Exitosa TV Riberalta (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Otra | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Popular TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Red 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Reina TV (360p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Sexta | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La TR3 Marsala (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Trois | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Latina Televisión | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Latina TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Laura Dave Media TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Le Cronache Lucane Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Le Cronache TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lepanto TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life TV | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lila TV Pencahue (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Love in Venice | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lóverseny közvetítés | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lucania Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lychnos | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M»Net Info | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Maray TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Markíza International | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Matrix Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC 1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC 3 | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC 4 | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC 5 | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Action | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Max | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MDL (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mediterranea Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Medjugorje Tv Puglia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Meltem TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mesogeios TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MI Turno TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mimusica Popular | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Minformo Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MiTv Canal 20 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MO Channel | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MorroTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MotorTrend | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mtavari Arkhi | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mun TV | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Music Reload | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MVM NoticiasⓈ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nagorik HD | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEA | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nea TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Neox Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nevis Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Notisur TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova Era TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova International | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NOVA Krimi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Novoe televidenie (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV Europe | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nuka TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nuova Tv 2 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nuvola Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Occidental TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Öppna Kanalen Skövde | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ora Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oroszlanyi Varosi Televizio (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oviedo TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ozdi Varosi TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Palestine Today | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Palestinian Satellite Channel | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamenti közvetítés | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pella | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pella TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peravia Vision (480p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pershyi (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pervyy Muzykal'nyy BY Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Planeta Channel [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Polsat Games | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pop Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Primavera 15 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Primitivos TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Public Sénat | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Punt 3 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Punto TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Puruwa TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raat Din | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radar Tasikmalaya TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rai Südtirol  (Local) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rajeen TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCG 3 Saltillo | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCG TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCN | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCN HD 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RDE Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RedADvenir TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RedeTV! Parana (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Regional TV Yaguaron (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Reload Play (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Reportero TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Republica TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rete 7 Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rete Veneta | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RETV (Jamaica) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| REY TV Canal 39 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RN Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Roma Tv 82 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Romana TV Canal 42 (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTÉ One +1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTÉ2 +1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTL TVI | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTLup (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTN Napoli | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTP Mundo | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTS (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV 2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Maastricht (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Nuble (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTVA | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Первый Музыкальный RU BY | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rustavi 2 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SABC 1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SABC 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SABC 3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sakuranbo TV (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Samiaki TV (540p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sarapiqui TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SBTV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SCHLAGER DELUXE | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| See | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SenJeunes TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sesta Rete | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sfera-TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shabab FM (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Show Plus | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SIC | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sicardi TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sicilia Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Siglo XXI TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SIPSE TVCUN 8.1 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sistema Michoacano de TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sjonvarp Simans | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Šlágr Muzika Ⓢ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Šlágr Originál Ⓢ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smart TV (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sochi Live (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Solar Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sonovision | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sor TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Space (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SPORTSMAX 2 (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sqirrel Dos | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ST Europe Channel | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sullana TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super TV 55 (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SuperTV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sur TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suwannabhumi Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SX3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Syros TV1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TDI Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TDN Medios (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TDT Multimedia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TDtv (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele 1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Abruzzo (384p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Chiara (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Golfo RTG | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Lacco Ameno | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Mocoa Canal 10 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Occidente | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pavia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pordenone | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Quattro Trieste | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Sirio | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Stabia / Gigli TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Sud Puglia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto 2 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto 24 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Uno (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Venezia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Video Agrigento (T.V.A.) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleAmbiente | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecampione | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleCinco | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecinco (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecine Action | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecolor (480p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecomercio TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecosta (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telefe (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleiblea | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telejato | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleleonessa | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord 10 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord 12 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord 8 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenorte (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRadioStereo Ⓣ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telered Television (576p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRegione | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRegione Live | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRent 7Gold | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telereporter | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleroma 56 Ⓣ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telesud Trapani (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telesystem TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleTusciaSabina 2000 (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleuniverso | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleuniverso (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televen | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televisora de Oriente (406p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telewizja Relax (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tenerife Plus TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG4 +1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Time Television | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNI Canal51 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tooncast | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRG Media | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRT Arabi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRT Avaz | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TUDN | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tuscia Sabina 2000Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tv 12 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Nord | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Øst | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Østjylland | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 24 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 3 | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Argo | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Campane 1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Canindeyu (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Centro HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Copan (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Cosmos (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Dielli (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Eger (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Mar Los Cabos (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Marajoara (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Metropole (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV/Midt-Vest | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Migrante | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Mu (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Ostfold (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Panou (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Pirveli | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Plata (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Rodopi (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sur Canal 14 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sur Canal 9 (620p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Torun (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Yes Italia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Zdravkin (400p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Charlie | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Echo | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Fri | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 La Plata (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Max | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Plus | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV7+ | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV7 Benevento (288p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVA Vicenza (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVD 13 | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVE Bahia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tvm Palermo | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN 14 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN 7 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN Turbo | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVNBN (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVP Dokument | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVP HD | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVP1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVReus (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVU (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Umbria TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UNE TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UniRadio TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Univisión | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Uno Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unsion TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Västmanlands TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VB33 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vega Teve (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Venevisión | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Veo7 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vetta 24 (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Via Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Video Nola | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Video Rola | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Video Star Tv Sicilia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Videotelecarnia | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vidusdaugavas Televizija (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Virgin Media Four | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Virgin Media Three | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vision 3000 (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Voxup (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vuemme Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wattan TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wazobia Max TV Nigeria (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wazobia Max TV Port-Harcourt (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WLTV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WOWOWライブ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wuan+ | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xəzər Xəbər | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xezer TV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XHBZC-TDT (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xplore (714p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtremo Channel (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| YTS Yamagata TV (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Yvii Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zece TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zee Alwan | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZIZ TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zjarr TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZNS-TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zurqui TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aspire | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atlanta Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AVI (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BET West | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Binge (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Extrema TV (United States) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FETV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fort Lauderdale FLTV (Fort Lauderdale FL) (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galavision West (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KNBC-DT1 (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lakewood Channel 8 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Latin Zone TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Little Guyana TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Littleton 8 TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MGM+ Drive In | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mission TV | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MSG | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NCTV79 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NESC | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Overcomers TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sundance | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TED (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Burbank Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Walk TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Hispanic [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Land | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Quisqueya (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVSA Public Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UniMas Mountain (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Universal TV Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UP TV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WGGS-TV 16.1 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WITN22 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 100% NEWS (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 24/7 Canal de Noticias (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 24 Horas (Chile) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 24 News HD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 365 News | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4Dmas Noticias TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 7 Info (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 7 News (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 9 Plus News (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A News (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ABC News Albania Ⓣ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Acustik TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afrik Info TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afrique Media (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afrique54 TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AJ Net News (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Janoub TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Masirah Mubacher (642p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Qahera News | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alghadeer TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ALWifak News TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alzarga TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AnewZ TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Army TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aznews TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Balafon TV [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baraka Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC Brit | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC First | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC Silent Witness New Tricks (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BEK News (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BN Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bulgaria On Air | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cablenoticias (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal N (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal TDC | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Capital TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Carivision (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CDNN 23 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 5 (Ukraine) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| City News HD (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Chile | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNN International Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Corfu Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CRTV News (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cusano News 7 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Didgah TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EAC News TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ecotel TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Egnatia TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ekamra Bharat Odia (400p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Confidencial TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Etna Espresso Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| eTv Marche (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| eTv Rete 7 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Georgia | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| For You TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fresh News (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GloboNews (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gugbang TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Guneydogu TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hebi News Channel (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hermanas Mirabal TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLN Live (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HNN 24x7 (576p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 78 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HRT 4 HD (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Huma Betang TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| I-UA.tv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| i24 News | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ind 24 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Info TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jago News 24 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KBC News (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kyiv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Le Monde en 24h | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Libya Al Ahrar TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lolwe TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ma'an TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mario Pinto TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mas Noticias Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mashriq TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Maya TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Meganoticias Ahora (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mereja TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nablus TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NAN TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News 24 (Albania) (392p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News Hour (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News One (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Norte Informativo TV (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nortevision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova News | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Novorossiya TV (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NPY (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NRT TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Obshchestvennoe Nezavisimoe Televidenie (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oplot TV (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oplot TV Khartsyzsk (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Polsat News | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prensa Latina TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prime News (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pronews TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PSM News | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PTV (Ukraine) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Quantica TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Ancon (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Reporter (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTU (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Russia-24 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sahara 24 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SK 1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sky News Now (AU) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SNN TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sochi24 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suceso TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleMoldova + [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Times Now [Geo-blocked] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TOLOnews (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top News Ⓣ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Turno (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Jadran (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN24 (Dominican Republic) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VIVE TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VNP | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WPLG 10.1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zerouno Tv News | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alter Horror (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Europe Bulgary | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| American Horrors (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atrescine (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AVI Rewind (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AXN Asia Vietnam (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AXN Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Az Cinema (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baiscope TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bollywood HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Box Hits (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| bTV Action | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| bTV Cinema | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| bTV Lady | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-6 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV Kunnamkulam | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Celestial Classic Movies | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| cine.box | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cine+ Classic (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CineLatino (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CinemaWorld Vietnam (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cinemax Asia Vietnam (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CineStar 1 Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CineStar Action Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Claro Cinema (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Cineplex Bollywood | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Cineplex Superhits | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Commedia – Rakuten TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmos Tv SD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| De Pelicula Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| De Pelicula Plus (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| De Pelicula US (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Diema | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Drammatico – Rakuten TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EBC Movie | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ekamra Cinema | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ekamra Manoranjan | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Evrokino (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Family – Rakuten TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Film & Arts (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Film d'azione – Rakuten TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Film Detective | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Film Top – Rakuten TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FILMBOX+ Emotion Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FILMBOX+ Love & Crime Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FILMBOX+ One Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmUA Live | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FMH Movies (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FX Movie Channel | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Groovy TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO 2 Latin America HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Asia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Comedy | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Latino | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Movies | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hi-Yah! | `lg-channels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Illusion+ (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kino Nova | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kino TV HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kinoman (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Klasik (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La7 Cinema (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Laxmi TV Gujarati (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lenz Movie | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Magnificent Movies Network | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Bollywood | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias TV Film (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mix Hollywood (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mosfilm Gold Collection (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Movies Now HD (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nashe Novoe Kino (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Next HD (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| now Baogu Movies | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| now Baogu Superstars | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Patriot (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raj Digital Plus (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten Top Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Asian Cinema Italy (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Action (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Comédie (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Drames (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Famille | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Romance (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Thriller (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV German Cinema (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Films France (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Movies Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Movies Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Wah | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Action (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Channel (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Channel (Chile) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Gold HD | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Utsav Movies | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| START Air (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Studio Universal Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TCM Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TCM Latin America South (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecine Cult | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecine Fun | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecine Premium | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecine Touch | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Movies Polska (1080p) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV 21 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV1000 Russian Kino Global | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tvoye Kino Action | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tvoye Kino Hit | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tvoye Kino Relax | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVS Film Noir Network (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Universal Cinema (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| V Classic TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Viasat Kino (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Movie | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Warner Channel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Warner Channel Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Warner TV (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xumo Free Action Movies | `lg-channels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 1HD Music Television (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 2TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 8XM | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A1 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AE Radio TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ahupa Visual Radio | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Andina RTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arabica TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asharq Radio (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ATN Music (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bandamax (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baraza TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baraza TV Deep House (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baraza TV Relaxing (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bel RTL (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BOX TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BPX TV Radio (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BRIDGE Rock (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caoba TV Radio (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-11 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-15 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Chocolate FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ciudadano Radio (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Claro Musica TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CMC TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Concert Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Conecta TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dance FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV Algorhythm (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV EDM Mainstage (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV House Floor (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV Minimal Tech (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV Techno Warehouse (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dega TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dismar Radio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DSTV (Bulgaria) (614p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| E40 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ecua Stereo Radio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ekamra Musiq | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ellinikos FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euro Indie Music Chart TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fabulosa Estereo 100.5 FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Favorit TV2 (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| First Music Channel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FM Plus TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Folk Klub TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Folk TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fuego TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galaxy TV (Uganda) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GMTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| H!t Music Channel (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Happy Radio TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HEi Now (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hit Mix Music | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HMI PROMZ NEWS (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HMTV (Nigeria) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hype Visual Radio (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Identite Tele Caraibes (548p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Impact TV (Romania) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Infinita TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| INTV Australia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Isango TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Italianissimo (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ivoire Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jalwa TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jazz TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| K100 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KandelaTV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Klape i Tambure TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Fabulosa TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Perla Radio TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Que Buena Atlanta | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LaXitosa Panama (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LiraTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Live99FM (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Love TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Marina TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mas FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias del Corazon (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias TV Classic (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias TV Tropical (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Messatida TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Metropoli Medios TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MGM+ Hits | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Hits (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Popular (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Salsa (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mooz Dance HD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mooz Hits | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mooz Ro! | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Chontales (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Uutiset | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Music Box SD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Music Channel SD (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Music TV Granada (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MusicTop (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nande Portetepe TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NRG 91 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda Valencia TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda Web Radio | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oxigeno TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oxygen Music (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| P2M TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Panik TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pauta (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Play TV (Greece) (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio 3M InBlu | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Aalsmeer TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Alegria 98.5 FM | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Antena Uno Cuenca (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Bonita 106.7 FM La Mana (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Carnaval TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Chiloe (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Clasica TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Coatan Canal 21 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Colmenar 92.5 FM | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Conexion Web TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Contact (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Contemporanea Coihueco (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Cuenca Estereo (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Fantastica 98.9 FM Tulcan (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Frecuencia Uno (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Guaira TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Iglesias (576p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Iglesias Sardegna (576p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Immagine Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Italia Cina Tv | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Master (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Moldova Muzical | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Napoli Emme | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Online EC (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Popular TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio RAM (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Rancagua FM (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Realpolitik (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Ritmo FM (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Rocafuerte TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Roma | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Roma Television | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio San Borja TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio San Cristobal 88.7 FM | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Shanson (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tele Kajou (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Televizija Banovina (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tivù Azzurra | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tropical (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV Basse-Terre (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV Mega (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio UNIACC (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Universal (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Zona 90.3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raj Musix Tamil (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Music TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Retromusica Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rewind TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Reyali (614p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rock TV (North Macedonia) (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rumba TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sharq Radio TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Siembra TV (Dominican Republic) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SpektraTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SR MUSIC | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super Q Panama (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super TV (Romania) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tarima TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Dominicana TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Radio Ercolano | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Radio Orte | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Radio Sciacca | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Zoukla | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleHit (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleMusik Senegal (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TikTok Radio Brasil (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Traditional TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tropi Q 99.7 FM (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia 4 Muzike (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia Retro Hits (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tv Carigso (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Exitos (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Peruanisima (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVUNO (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vantage Xmas | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Villa Elisa Radio TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vision Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Visual Radio (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VM Latino (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VoiceOver Radio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vos y TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wavez FM | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WLNG Radio (410p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WOX TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WVCU-LP (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| YleX (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zerouno Tv Music | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZFM Zoetermeer TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 13eme Rue (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 2x2 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 5 Plus (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 5AAB TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A&E Latin America Brazil (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AbejalesTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Acasa (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Acasa Gold (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afra Series | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aguacate TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alegre TV RD (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alfold TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ANC Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antares Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AP TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bellavision (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bol Entertainment HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bolivia Punto TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTV (Uganda) (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 9 Link (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Chilote (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Womtv (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Chandel TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 8 (Russia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel K (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cibaena TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Citi Channel Online (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ciudades del Ocio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Claro Vision TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTi Entertainment | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel (Italy) HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel Middle East & Africa (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel Southeast Asia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel (United Kingdom) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| E! Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EBC Variety | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Canal Feliz (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Rey | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Falak TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FORT TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fortune TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FX Comedy | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GalaxiATeVe (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gardenias TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gaviota TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Girasol TV (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GlobalWorldTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GO TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gold TV Sat (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Golya TV (480p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Good Idea TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Guaro TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Guinee TV1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hiru TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HOT Comedy | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTV2 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTV3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hum TV SD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hunan Entertainment Channel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IERTBCS Canal 8.2 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Impacto Television (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Inter TV (Venezuela) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| It's Showtime at the Apollo | `lg-channels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ITV3 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kerala Today TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KMCT-TV 39.1 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kora TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Potente Radio TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Tele Tuya (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lara en Redes | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Latele (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lemar TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lifetime Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M Entertainment Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Magic PowerRadio (288p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| +MaisUm (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Malabar Plus (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Malappuram Cable Vision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Drama | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Drama (South Korea) (480p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Metro TV (Argentina) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Metro TV (Honduras) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MiTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Monara TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV (United Kingdom) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nada Es Imposible TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NDTV LANKA (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nortena Tv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| now Chinese Drama Channel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oasis TV (Paraguay) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Omid e Iran TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| One Paschima (400p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PLEX TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Popu TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Power Max Radio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prime Canada TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pronems TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| R&E TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| R Plus | `VIP-m3u-playlist` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Moldova Tineret (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Yguazu TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RadioToppers (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rang Rangoli | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ray TV HD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| .red HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Remonty TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Riku TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Roar KCWX (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ROTV Valencia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SAS TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shamshad TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Channel (Argentina) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Pal | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SRK TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Utsav | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super Cable | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Swantham (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tal TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Talkin Live Classics TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TBC2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Boston (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemas (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleMas (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telerayo (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT (Russia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT (Russia) HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT4 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TR24 Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV-3 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Centro 27.2 HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Nova (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Show Oruro (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Vicosa (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Vitoria (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVCARiB (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVMax (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVS (Dominican Republic) (540p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Univers TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ve Plus (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vinh Long TV 3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| World Entertainment TV 42 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WTV Canal 20 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WWON-TV Channel 48 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| APTN Languages | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBC East | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CityTV East | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CPAC (FR) | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fairchild TV 1 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Global Toronto (CIII-DT) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ICI Tele East | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sardari TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sohail TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleNiños | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toronto 360 TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vision TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watan-e-Maa TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 3ABN Latino (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A&R Canal (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Africa TV3 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ahasa TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ahlou Sunnah TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ahlulbayt TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Bahjah TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Fady TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Horreya TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Jawadain TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alfath Sonnah TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aliento Vision (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alpha Digital (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Amazing Discoveries TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Assirat TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Audaz TV (432p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Avivamiento TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BAMOS TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBS TV (South Korea) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BCN Gospel TV HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bendicion Channel (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bethel Colombia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bhakti Dhara (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTL TV (Kenya) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 30 TV Bethel (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 Viento Recio | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Iglesia Luz y Verdad (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Orbe 21 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal TV Radio Maya TGBA (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Capuchin TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caritas TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CDM Internacional (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Chabiba TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Choluteca TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cielo TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Clergy TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| cLoveworld TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cristo TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CVC (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dios Te Ve (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dios Tv Talanga (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Doxa TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dream TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dunamis TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EBN TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Camino TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Elbeshara GTV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Elevate TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Enlace (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EWTN (United States) Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Exploits TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Expresion TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Extrema TV (Costa Rica) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fajar TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Faro de Santidad TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fe Viviente (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Franchs TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Glas (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Global Buddhist Network (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GNF TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Arabic | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Chinese | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV English | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Hindi | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Punjabi | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Tagalog | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands TV Urdu | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gugudde TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Heaven Bound TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hindu Dharmam (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel Australia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel German (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel Ghana (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hope4Life TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hosanna TV Global | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hosanna TV Hindi | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Huda TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| I Am Channel (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ICTV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Iglesia Del Camino (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Iran Jewish TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ISA TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JCM TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jehova Nissi (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JN 19 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Josue TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kerusso TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KIT-TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KSTV Uganda | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KTO (404p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Voz de Maria (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LBFD RTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LGD Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Light Channel (Germany) (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Living Faith TV (540p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN His Light (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Arabic (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Chinese (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Korean (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Latino (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Romanian (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV South Asia (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LM TV French (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Luz Divina TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Luz Naciente TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MaEzer Semay TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mahimai TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Majestad TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Makkah TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Master Video (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MCN Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mercy and Truth Ministries Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ministerio La Voz De Un Remanente TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MISA TV English (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOF TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOGPA TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOGPA TV Plus | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mohabat TV (United States) (540p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| More Grace TV (410p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Munnaaru | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Muugi TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Naajiya TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nabawi TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nandejara Ne'e TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ndurumeni TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| New Vision TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nour TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Olam Metro TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniel K&Y (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniel Musical (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniel TV Biblia Abierta (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pillar TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Plenitud TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Plovdiv Orthodox TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Poder de Dios TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Presencia Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Quran | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio El Sembrador (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Hogar (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tele Puissance | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tele Wisdom (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV El Arca del Pacto (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Vision de Dios Stereo (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RadioMensaje TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RasoulallahTv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCC TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RIT TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Pendimi (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Saang (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Salvation TV (India) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Santel TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shalom America (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shalom TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sindh TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sion TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SVBC (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SVBC 2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SVBC 3 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SVBC 4 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Taroteame (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TBN Baltia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TBN Inspire | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TBN Pacific | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TDV TV (240p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Vid (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleBendicion (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Islamic Network (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Now Network (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV CRET (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Estrella (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Maanaim (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Mana Argentina (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Universal Ecuador (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Urejesho TV Africa (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Velayat TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vida Nueva TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV Canal 17 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WCLO 50.1 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WELU 8.1 (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WiseHumanTv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| YOUNIB Media TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alb UK TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canaf54 TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel S | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ITV1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ITV2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| U&DaveJaVu | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Adelaide (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Brisbane (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Perth (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTB Perth (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Cineplex (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Cineplex (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney International HD | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Namdhari (404p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News18 Lokmat | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| News18 UP Uttarakhand | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Samachar Plus (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sanskar Web TV (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Satsang Web TV (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Marathi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Max (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Max (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sony SAB (HD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Starnet (480p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VCV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 123TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4 Fun Kids (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Amou Yazid TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Baby Time (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Balapan HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Biznet Kids (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boomerang (France) HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Boomerang (United Kingdom) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bravo! Kids TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BRTV Kaku Childrens Channel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal J (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Classics | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoonito CEE Bulgary | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoonito Latin America | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CBeebies Asia Vietnam (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-14 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Chikitoonz (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dios Te Ve Kids (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Kids Brazil | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Kids Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Kids Latin America Chile (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Kids Latin America Colombia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel (Bulgaria) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel Latin America Center (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel Latin America Mexico (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel Latin America North (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Disney XD | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Duck TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Extrema Kids TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FMH Kids (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fujian Children's Channel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FunBox (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands Kids Club TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands Kids Club TV Arabic | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands Kids Club TV Chinese | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| God Stands Kids Club TV Urdu | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Junior Technologia TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kids Street | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kids Zone | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Logos TV Kids (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lucas & Friends | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net Kids (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Majid Kids | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias TV Toons (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Minimax (Pakistan) (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick/Comedy Central +1 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. Arabia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. (Italy) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon (SD Feed) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon (United Kingdom) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PLUSPLUS | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RING | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TiJi (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia 3 Femije (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 101tv Cadiz (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 16tv Budapest (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 555 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 6 TV Gorlovka (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arabi TV Yecla (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTV (Hungary) (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Budapest Europa Televizio (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cannes Lerins TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 4 (Russia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 7 Ukraine (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 8 (Greece) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cool TV (North Macedonia) (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Drochia TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DTV (Hungary) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Exploris (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Federalna televizija (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hevizi TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HRT 2 HD (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTR TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ideaal TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Imas TV Ciudad Real (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Islandia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal D (Romania) (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Karcag TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lancelot TV Lanzarote (404p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LenTV24 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Light Channel (Romania) (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LINQ TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lokale Omroep Zeewolde (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| mditv (576i) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ML5 TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Moselle TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Motorvision TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| My Ukraina+ | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National TV2 (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Notioi TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova TV Brasov (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NPO 1 HD (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NPO 2 HD (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NPO 3 HD (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NRG 91 TV | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV (Russia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OK Kassel (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OK-TV Ludwigshafen (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OK Weinstrasse Neustadt (432p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Centraal TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Hulst (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Meierijstad (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Ons West Brabant (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oplot 2 (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prima TV (Italy) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PrimAntenna TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pro Arena HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PRO TV HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rai Italia North Americas (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Time HD (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Regio TV Nieuws (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Regio90 TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTEjr [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTP Acores SD (504p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTR-Planeta Asia (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV 1 (Serbia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Arnhem TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Russia-1 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SIXO TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Solovyov Live (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Cherkasy [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Chernihiv [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Chernivtsi [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Dnipro [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Ivano-Frankivsk [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kharkiv [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Khmelnytskyi [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kropyvnytskyi [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kyiv [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Lutsk [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Lviv [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Poltava [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Rivne [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Sumy [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Ternopil [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Vinnytsia (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Zaporizhzhya [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Zhytomyr [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Szolnok TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| T24 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tatai TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TEF Eivissa i Formentera | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele M1 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pegaso Catania (404p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Quattro (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleGohelle | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telekriti (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| teleMonteneve (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord (Italy) (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TelePaks (396p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televallo (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televízia OSEM (360p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televizija E (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Televizija Urslja (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TIS TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tisza TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRK Krug (576p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TTV (Poland) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Budakalasz (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Keszthely (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Liptov (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Lux (Slovakia) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV SE (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Szentendre (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV1 (Lithuania) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV7 Triveneta (562p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV8 (Italy) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV8 (Slovakia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVL (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN Fabula (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN (Poland) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN24 (Poland) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVR La Rioja (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVRS (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVSat (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ViaMatele (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| viaTelePaese (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vision 6 TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XON (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XV TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zalaegerszegi TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Animal Planet (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Animal Planet (United Kingdom) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Channel | `aria` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Familia | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Family (DFC) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Science Latin America (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Theater Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EXC TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| H2 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History 2 Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History (Romania) (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Horizons Wild (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ID | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Investigation Discovery Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nat Geo TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic Finland Ⓖ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic (Mexico) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic Wild (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Italy (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Séries Crime (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| เพราะความหวังของคนไม่มีวันหมดอายุ The Shawshank Redemtion | `xtemus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top Crime | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 11 TV [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Новое телевидение (576p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AKTV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Naeem TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alwesam TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Astha TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Astro Blitar TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atambua TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| aurLife HD (614p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AVA Media (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Badakhshon (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Balikpapan TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bandung TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Batam TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bir TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bread TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cao Bang TV (480p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-1 HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-4 Asia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-4K HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-8K HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Myanmar) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Chaozhou Public Channel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTN (Cambodia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV 9 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV8 HD | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dali TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Davika TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| dTVi | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dubai TV International (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Dushanbe HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Erzurum Web TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fujian Straits TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Guangdong Satellite TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ha Tinh TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLDQ-DTV (406p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLDR-DTV (540p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 77 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jawa Pos TV Jakarta (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jek TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Kediri (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Madiun (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Madura (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Malang (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 3 (1080p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kangba TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kantipur TV SD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kawanua TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Chungbuk (MBC 충북) (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Net (480p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MDTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MGSTV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| My TV (Bangladesh) (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Đồng Nai 1 (360p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NHK Kishou Saigai (360p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV (Bangladesh) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PONTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rajawali TV | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RBTV Jogja (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Riau TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RRI Net (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sampit TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sangaji TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SBT TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Selaparang TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Semerkand TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Simpang5 TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sozcu TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sriwijaya TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star World Middle East (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| STV (Indonesia) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sultra TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TechStorm (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tegar TV Lampung (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tekyemadahi | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Timor TV (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tolo TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Trabzon Buyuksehir Belediyesi TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Maldives | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVKU (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Max TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ViuTVsix | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xiamen Star TV China | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| YOY International (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zee TV Asia Pacific (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A2 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Series Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atreseries Internacional (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Az Corazon (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Balabol (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV Dla Ciebie TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Ficcion (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Memorias TV Series (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mir Seriala (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nevskiy (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Novela Channel (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV-Hit (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Perviy otdel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pes (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Saphire (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Serie Max (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Crime | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Life | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tlnovelas Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVRUS | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Drama | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Channel S UK | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Tamil | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 5TV Corrientes (480p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Abya Yala TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AM Canal | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atacama TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ATB (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aysen TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bolivia TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bolivision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bolivision Santa Cruz (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cadena 103 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cadena A (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cajamarca TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 1 (Colombia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 10 Cordoba | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 12 Valledupar (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 12 Web | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 15 Teleor (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 de Ushuaia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 Mar del Plata (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 Misiones (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 21 TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 (Uruguay) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 Del Pueblo [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 56 Quiero TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 74 San Antonio | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 8 Sincelejo (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 8 Vision TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 9 Litoral (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Calima TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Capital (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Guia ABE (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Libras (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal RCN (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Survision Alerce (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal TV3 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caracol HD2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caracol Internacional (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caracol TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Club TV (Chile) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNC Cajamarca (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Conexion TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV (Bolivia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Duran TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Radar (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| En Vivo TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| F10 HD (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gamavision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gigavision La Paz (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Huila TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IVC (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Juntos TV (Chile) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Chilena TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Latina Podcast (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Locomotion | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mundos Lacustres TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Neo TV (Argentina) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Neox TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Norte TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NZK Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oasis Television (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oli TV (Chile) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda TV (Peru) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Palenque TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Panc TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Panche Television | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PAT (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PI MEDIA TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Plus TLT (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Portuguesa Television (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Primer TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RA Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RB TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red America TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red Rubi (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red TVE Ventanas (432p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Red Uno La Paz (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rede CNT Salvador (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rial TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV (Ecuador) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| San Pedro TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SelvaTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SESC TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TC Television (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleamazonas (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleantioquia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecafe (Colombia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecaribe (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telecentro (Venezuela) (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleCesar (432p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telefe Internacional (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemar | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord (Argentina) (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teve Empresa (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TIV Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Top TV (240p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TransMedia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Trece (Colombia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRT (Venezuela) (410p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV A Folha (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Andes (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Bella Asuncion | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Color Canal 36 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV FANB (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Globo Brasilia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Modelo (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Pantanal MS (360p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Paraense (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Publica Marcos Paz (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Rivera [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sim Cachoeiro (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sim São Mateus (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Universitaria (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVC (Ecuador) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVC-Rio | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVM para ti (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVN Global | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TvOro (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ultra Casanare TV (1080p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unitel (Bolivia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unitel (Bolivia) Cochabamba (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unitel (Bolivia) La Paz (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unitel (Peru) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UPEA TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| USIL TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VC Online (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Via X (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Volver (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| X Level Media (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zaracay TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zona Latina (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 360 RFTV (576p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ame 47 (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antena TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asi Sucede Guanajuato (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Atabal TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aviva TV (288p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Az Mundo (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Barbe TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BD Television (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BestClasicosTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BTV Panama (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 1 (Costa Rica) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 10 (El Salvador) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 11 (Costa Rica) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Bajio (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Campeche (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Chiapas (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Guadalajara (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Michoacan (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Oaxaca (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Puebla (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Tapachula (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 15 El Zamorano [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 (El Salvador) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 28 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 3 (Guatemala) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 3 Impresionante (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 30 Cintalapa (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 32 STO (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 (Costa Rica) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 (Mexico) XET-TDT (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 (El Salvador) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 (Nicaragua) (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 Panadish (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 7 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 7 Boaco (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Visof (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cananga TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CAtv (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Claro Television Dominicana (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ColimdoT TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Del Pueblo TV [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Despierta TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Pituco TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FRATA TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Garabito TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Haina Vision (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hato Del Yaque TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Imagen Universal TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jacal Canal 5 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JPD TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Ruta TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MAS TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Musavision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Naranja TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nim TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nuestra Imagen TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nuevo Mundo TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Palmar TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Panico (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Punta Cana TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Punto TV Digital 40 (360p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Q'hubo TV (410p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raly TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RCG TV 2 (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rocavision TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ruta 66 TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SiTV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sol TV (Guatemala) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SQCS Canal 4 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Super9 TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SVG TV (576p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telavision (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TELE 4 Ojocaliente (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Azul (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Poder TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleDanli (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telefuturo (Dominican Republic) (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemax (Mexico) XEWH-TDT (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemetro (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemetro TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemicro Internacional (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRadioNorte (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telesantodomingo (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleSUR Costa Rica (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleunion (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TEN Canal 10 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Transmedia Television Morelia (614p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Direct 13 (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Guanajuato (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Higuey Digital (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Independencia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Libertad (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Nuevo León Canal 28 (XHMNL-TDT) (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVC Network (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVP Los Mochis (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UDG TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UNAH UTV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Univision Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vea Canal (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vegavision Canal 18 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Viva TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV Canal 32 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Waldivision Internacional | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WOW TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XEJ-TDT (614p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XHZHZ-TDT (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| bTV Comedy | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comedy Central (Italy) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comedy Central (United Kingdom) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Distrito Comedia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fora Tedio TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Komedia (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Laff (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Albarquel | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caxias | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comporta | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Costa de Caparica | Nova Praia | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Costa de Caparica | Tarquínio | Estática | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ericeira | Reef | Pedra Branca | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ferreira do Zêzere | Wake Park | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Foz do Lizandro | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Furadouro | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lisboa | Belém | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lisboa - Cais do Sodré | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Madeira | Jardim do Mar | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Madeira | Paul do Mar | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche | Cantinho da Baia | Estática | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche | Lagide | Cantinho da baía | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche | Supertubos | Estática | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche | SuperTubos | Molhe Leste | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Portimão | Praia do Amado | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Portinho da Arrábida | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Porto | Carneiro | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Porto | Homem do Leme | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Amoreira | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Calada | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Rocha | Estática | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Torre | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia das Moitas | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Praia Osso da Baleia | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ria de Aveiro - Murtosa | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| São João do Estoril | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| São Lourenço | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vagueira | Areão | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Viana do Castelo | Afife | Arda | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A2i Naija (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 15 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-10 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-7 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Colombeia (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Da Vinci Asia Vietnam (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GVision (288p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kentucky Educational Television WKMJ-TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kentucky Educational Television WKPC-TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBS (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| One TV E-School Cambodia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Paighan TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS America (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KETS [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KHET (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KUON-TV (1080p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS WNJT (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele UV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UACJ-TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UMAGTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UNIANDES TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unifranz (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vive (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WPS-TV (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XHUNES-TDT (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zoom (Colombia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afro Magic Channel | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Diplomatico | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-8 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Condavision (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Diaspora TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| El Sonorense (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ev-tele (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hakka TV [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hamaika Telebista (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HarPal Geo (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hora TV (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HRT 3 HD (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jalisco TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kajou TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KRT (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Liceum TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega 2 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTA International (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| One Nation TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Online TV Nusantara (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raizal TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Superscreen TV (412p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Vita | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UCL (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ANTV (Venezuela) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Brevard Government Access TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 9 Congreso de la Republica (576i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Community 12TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Escambia County TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lex TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Assembly TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamentsfernsehen 2 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamentsfernsehen 3 (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBC TV Channel 20 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SGTV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Parliamentary Channel (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Adult Animation | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aussie Treasure Hunters | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Have You Been Paying Attention? | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jamie Oliver | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Ridiculousness | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MTV The Shores | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Emergency | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Renovations | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sons and Daughters | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bangla Vision | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| BBC World | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Biswa Bangla 24 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bollywood | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CCV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Family | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Green Entertainment | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Izzah TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JA TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kalika TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Reggaeton | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Romantica | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nagorik TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NTV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Semillitas TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star Sports 2 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sun Bangla | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TIGO SPORTS | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TNT Sports 1 | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vision (India) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Willow Extra | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aleph Business (1280p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg TV Bulgaria | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Champion TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 76 | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Le Nouveau Manager TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MNTV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pro Business (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Zuraca TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History 2 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Lifetime | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nostalgia (Bulgaria) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nostalgia (Russia) (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Retro (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleNostalgia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVS Retro (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Westerns 4U (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 2M Monde (360p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 3 Stones TV (240p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| A12 TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Maghribia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Masriyah (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CMTv Kenya (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNM TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Diaspora 24 [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GBS TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Great Commission TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GTN TV (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GTV (Ghana) (540p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLC TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kass TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KassouaTV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Luyaa TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mashariki TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MERU TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| My TV Channel (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nice TV Kenya (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Njata TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ogun State TV (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Quest TV (240p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Raia TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTI 1 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Savane TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Seneweb TV [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Speedline TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Sahel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVI África | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| UTV (Kenya) (240p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wazobia Max TV Abuja (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Marcoense FM | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nove3Cinco | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Cascais | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Clube Penafiel | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Linear | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio MEO Music | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Monsanto | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Montemuro | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio NoAr | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Nostalgia FM 🇪🇸 | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Nova 98.9 FM - Porto | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Nova Era | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Orbital | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Portalegre | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Portuense | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional [Alternativa] | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Arouca | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Dance & DJS | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Love Songs | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Oldies | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Portuguesa | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Rock | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio RTP Jazzin' | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio RTP Lusitânia | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio RTP Ópera | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Super FM | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Terra Nova | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Universitária do Minho | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Vale do Minho | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RFPtv - Rádio só Folclore de Portugal tv | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTP Antena 1 Açores | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| QVC Style Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| QVC UK Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sheffield Live TV (360p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Together TV Ⓢ | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Police TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| White Channel (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 7TV Granada | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 7TV Malaga | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 8TV Chiclana | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 8TV La Janda | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Luz Televisión | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Diez TV Andújar | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda Cádiz | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda Cadiz (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Teleonuba (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Z (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Diema Family | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| EmanTv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Green TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Family Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Talanga TV Canal 39 (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telenovisa43 (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| +24 | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al cielo con ella (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cocina (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Conciertos Radio 3 (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cuéntame (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Promesa (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Revuelta (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTVE 70 años (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Senado | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Somos Cine (RTVE) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Beteve (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 10 Emporda (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Shine TV | `matthuisman-mjh` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Turbo Latin America (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fierro a Fondo TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4FUN TV Polonia PL | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La Mega Mundial USA | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Portal Foxmix Chile | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Retro Plus TV Chile | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galicia TV America (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La 2 Canarias (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Bangla | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| San Marino RTV IT | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 Honduras | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| LiveNOW from FOX USA EN | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Noticias RCN Colombia | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| WTV Nicaragua | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 56 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Onda 15 TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 2x2_english | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| 4GTV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eel Channel | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Afortunadas TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Este Canal TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| La 2 Canarias | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Noroeste TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Mogán | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamento de Galicia | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemino (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVG Universo Castelao | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xunta de Galicia | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ServusTV WetterPanorama | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ary Digital | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KTN TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| See TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Waseb TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ETB Eventos 2 GEO | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Oman TV AR | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVE Internacional Asia y Pacífico GEO | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 33 Madrid (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CNC3 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| gayelle | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| IBN | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Synergy TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Trinity TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TTT | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Castilla-La Mancha Radio (CMM) | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TeleToledo | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arabí TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 1 Mar Menor Torre Pacheco | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| De Laredu Lin TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamento de La Rioja | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Espoir TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Popular TV Melilla | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 (Samoa) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Junta General del Principado de Asturias | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Aria (Promo) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alqanat9 TV (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CooTel Nicaragua (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cox Meriden Public Access Channel 15 (Meriden CT) (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Estilo y Vida (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH12 維他命施 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH14 真情部落格 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH15 真情之夜 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH16 葉光明 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH17 大衛鮑森 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH18 國際講員 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH20 恩典時分 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH21 華語講員 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH24 劉三講古 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH27 空中聖經學院 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH28 現代詩歌 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH29 經典音樂河 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH3 真情部落格 短版 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH30 天堂敬拜 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH31 福音佈道音樂會 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH32 特會系列：禱告與轉化 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH33 特會系列：研經培靈 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH38 特會系列：青年特會 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH40 家庭8點檔轉轉發現愛 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH45 卡通 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH47 牧者頻道 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH49 禱告頻道 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH5 共享觀點 短版 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH50 國際講員 中文發音 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH6 親近神 詩歌音樂 (720p) [Not 24/7] | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH7 禱告大軍 信息 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH9 愛+好醫生 短版 (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jai TV – טלוויזיה יהודית וישראלית | `israel-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Los Gipsy Kings | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Cine Español (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi Italy (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi Spain | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers Germany (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers Spain (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers UK (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Rijnmond Extra (1080p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Adventure Earth | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Antiques Road Trip | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arthur | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ax Men | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| beIN SPORTS XTRA | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Breaking Sports News | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bring It! | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Carwow | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS Reloaded | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Counting Cars+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crime 360 | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Duck Dynasty | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FIFA+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Forensic Files | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Forged in Fire | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GB News | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ghost | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gone Fishing | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History & Warfare | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kids | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Let's Make a Deal | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life+Style | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Most Haunted | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Murdoch Mysteries | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OUTflix Proud | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Portlandia | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Private Eyes | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Project Runway | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio-Canada INFO | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Wild | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| River Monsters | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Schitts Creek | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmic Frontiers | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JDS.TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Masha and the Bear | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ma Sorcière Bien-Aimée | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mayday: Catastrophe Aérienne | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gone Fishing | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kids | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life+Style | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Little Women: LA | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Most Haunted | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mountain Men | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Science | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Relic Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Smurf TV | `plex-live` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Stars Central | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Swamp People | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| True Crime Now | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cindie TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cine Friki Latino | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comercio TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Los asesinatos de Midsomer | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Masha y el Oso | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Monstruos De Rio | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Todo Novelas | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comercio TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmic Frontiers | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crimen Y Historia | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL en Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Masha and the Bear | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Merli | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Milenio Television | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The Blacklist | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Arthur | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Christmas Movies by Lifetime | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS Reloaded | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Counting Cars+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Life+Style | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Little Women: LA | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Masha and the Bear | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mountain Men | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OUTflix Proud | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS History | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Science | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pointless | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| POP UP | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Qello Concerts | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rachael Ray Presents | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Relic Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rookie Blue | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| soap | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sparkle Movies - Light & Love | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stars Central | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Survivorman on Plex | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Swamp People | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| The First 48 & Beyond | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Western Bound | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| XITE Hits | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| After the First 48 | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| American Crime Channel | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homeful | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| OUTflix Proud | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| POP | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Swamp People | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wrestling Legends TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hardcore Pawn | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hearties Christmas | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Blacklist | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hardcore Pawn | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homicide Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Inside Outside | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Buen Viaje | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Everyday | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Anime | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Free Movies | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Free Series | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GFN Football TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gone Fishing | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hardcore Pawn | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HauntTV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hell's Kitchen | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| History & Warfare | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homeful | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Homicide Hunter | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Icon Film Channel Christmas Classics | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Iron Chef | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kids | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Crime Scene TV | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Space Live | `samsung-tv-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ADO TV (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ORTB TV (1080i) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTRS TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Spravedliva Bulgariya | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ICI Artv | `curated-channels` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| JoyTV | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| USA Network | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| W Network | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Tele Tchad (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DCH TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kalu TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ecos Canal 57 (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Makina TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RNN DOS (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RNN (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RL PRO TV (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Turbo (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ERT News HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Florencia (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| City Channel HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Prudent Media (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Steelbird Music (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Banten TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bungo TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KTV (Indonesia) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Puja TV Aceh (1080p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Farol do Bugio Norte | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Farol do Bugio Sul | `m3upt` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Venus Media Paraguay | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AFN TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ifilm Farsi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Samarra TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Globus Television | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sportitalia 24 (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sportitalia LIVE24 | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Sportitalia Motori (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star TV (Mongolia) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Star TV | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMusic Channel | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nigbati (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Union TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Venus Media (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Galactica TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| dlaCiebie.tv (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Alba Carolina TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ardeal TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Gorj TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HD365 TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Roman TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Salajeanul INFO (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asharq Discovery (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asharq Documentary (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jojko | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JOJ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Krimi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wau | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Ticino Channel | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| GOD TV USA (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Hala London (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cherniveckiy promin (720p) | `openstream` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV7 Kharkiv (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Algeria Ligue 1] Temouchent vs USM Alger (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Alpine Skiing] Alpine Skiing World Cup Austria (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Alpine Skiing] Alpine Skiing World Cup Italy (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Egypt Premier League] El Gaish vs Ceramica Cleopatra (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Egypt Premier League] Wadi Degla vs Asyut Petroleum (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Hockey Spengler Cup] Ilves vs Davos (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Iraq Stars League] Al Talaba vs Mosul FC (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [Saudi Division 1] Al Wehda vs Jeddah (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [UAE League] Al Ain vs Ajman (FAWA) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Somos TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HTVC Women (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
