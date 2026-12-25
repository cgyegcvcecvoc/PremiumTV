# Link triage

- **Run:** `20261225T180545Z-3099` — manual re-scrape (run-scrape.txt)
- **Started:** 2026-12-25T18:05:45Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 4496
- **Still served by another link of the same station:** 682 links (including 2 restored feeds published under another country key)
- **Dead links whose station is not published:** 3814 links across 3585 stations
- **Lost stations with untried replacement candidates in the pool:** 62

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 2286 |
| `free-tv` | 418 |
| `plex-live` | 343 |
| `openstream` | 291 |
| `aria-plus` | 289 |
| `BDIX-IPTV` | 169 |
| `samsung-tv-plus` | 168 |
| `xtemus` | 104 |
| `matthuisman-mjh` | 103 |
| `tdtchannels` | 98 |
| `m3upt` | 83 |
| `aria` | 46 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1620 |
| quarantined: connection refused | 1500 |
| quarantined: playlist only, HTTP 403 | 390 |
| html page, not a stream | 272 |
| quarantined: variant HTTP 404 | 151 |
| HTTP 400 | 121 |
| quarantined: playlist only, HTTP 404 | 90 |
| quarantined: HTTP 404 | 82 |
| quarantined: empty HLS playlist | 81 |
| quarantined: playlist only, HTTP 400 | 35 |
| HTTP 451 | 19 |
| quarantined: dns lookup failed | 18 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 6022
- **Already retained in the published playlist by the grace window:** 1393 links
- **Station still published under another link:** 2291 links
- **Station not published (at risk when grace expires):** 3731 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 429 | 1819 |
| HTTP 403 | 1501 |
| TimeoutError | 1495 |
| gaierror | 356 |
| ConnectionRefusedError | 217 |
| HTTP 401 | 183 |
| SSLError | 95 |
| OSError | 95 |
| HTTP 503 | 76 |
| HTTP 502 | 63 |
| RemoteDisconnected | 34 |
| HTTP 500 | 18 |

### Unverified by source

| Source | Links |
|---|---:|
| `iptv-org` | 1713 |
| `aria-plus` | 1283 |
| `plex-live` | 1054 |
| `curated-channels` | 694 |
| `free-tv` | 467 |
| `samsung-tv-plus` | 200 |
| `tubi-live` | 139 |
| `xtemus` | 103 |
| `israel-tv-plus` | 56 |
| `tdtchannels` | 53 |
| `openstream` | 51 |
| `aria` | 38 |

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
| CCTV-Health (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/wsjk.m3u8?auth=testpub` | dropped |
| CCTV-Women's Fashion SD (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/nxss.m3u8?auth=testpub` | dropped |
| CBS (Eastern Feed) | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/cbs/index.m3u8?token=test` | dropped |
| NBC (Eastern Feed) | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/nbc/index.m3u8?token=test` | dropped |
| Telemundo | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/wnjudt/index.m3u8?token=test` | dropped |
| Anibox | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=1fac8b353644c226b9b4120f289afa86&time=1771648802` | dropped |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| JEI TV | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=jei_jenung_540&sid=0U5gGVD8MUVHzIdG1JINTEXBzFPw1TS9XkiLqQM0&secret=8aabea762716b38bbc4b6c6fa0bbe509&time=1771648766` | dropped |
| JOJ 24 | `aria-plus` | html page, not a stream | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| Sky Atlantic | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177654&extension=ts&play_token=wAewzgUq9E` | dropped |
| Sky Uno | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://main.light-ott.net:80/play/live.php?mac=00:1A:79:1D:12:35&stream=177743&extension=ts&play_token=Z68UBOMXTr` | dropped |
| Stryk TV | `free-tv` | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-23T13:21:21Z) | `https://FFFFFFF110156200.tvustream.com/ryfy.m3u8` | dropped |
| Tooniverse | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=tooniverse_540&sid=1UJHEirDzlX6b0U2JY7vH7DGkPolJyz1eb9pjKwU&secret=47b667ee1999652cb92cf9cb73c4e654&time=1771648662` | dropped |
| TV8 | `aria` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `https://hlslive-web-gcdn-skycdn-it.akamaized.net/TACT/11223/tv8web/master.m3u8?hdnts=st=1764666351~exp=1829466206~acl=/*~hmac=b0e9165b6c55027903ad103c8219f363d8765eb300c0d9a339e9767fc3509556` | dropped |
| tvN Show | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=xtm_540&sid=PFAIITxvW0TtUOE7GDqh12d5WYdLdrMlPprSkxzy&secret=5c986f90b21bf48ab94c72fda0e9a216&time=1771650213` | dropped |
| ABC (Eastern feed) | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/abc/index.m3u8?token=test` | dropped |
| PixL TV (720p) | `iptv-org` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://frndlymsl.akamaized.net/hls/live/2006426/pixlmsl/pixlmsl/playlist.m3u8?hdnts=st=1606053234~exp=3216054041~acl=*~hmac=208d261d9f98d76a5ac30aa2ce51751f88ee50cfc24812b7cbea8b0397489a07` | dropped |
| TeleXitos | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/telex/index.m3u8?token=test` | dropped |
| Unimás | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/wfutdt/index.m3u8?token=test` | dropped |
| CCTV-Storm Theater (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/fyjc.m3u8?auth=testpub` | dropped |
| CCTV-The First Theater (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/dyjc.m3u8?auth=testpub` | dropped |
| CS Film | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Film` | dropped |
| HBO Hits | `aria-plus` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:27:25Z) | `http://4.30.180.36:8420/hbo2/index.m3u8?token=test` | dropped |
| JOJ Cinema | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Cinema` | dropped |
| Paranormal Files | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0` | dropped |
| CCTV-Storm Music (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/fyyy.m3u8?auth=testpub` | dropped |
| Hot Wheels Action | `vizio-watchfree` | HTTP 400 | `https://api-ott-mat-bf.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=918&partner=vizio_syndication&device_id=%7bADID%7d&us_privacy=%7bUSPRIVACY%7d&lmt=%7bLMT%7d&ifa_type=%7bIFATYPE%7d&app_bundle=%7bAPP_BUNDLE%7d&app_name=%7bAPP_NAME%7d&app_store_url=%7bAPP_STORE_URL%7d&app_domain=%7bDOMAIN%7d&device_height=%7bHEIGHT%7d&device_width=%7bWIDTH%7d&device_make=%7bDEVICE_MAKE%7d&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQzNjExNDg4MTB9` | dropped |
| CCTV-Weapon & Technology (1080p) | `iptv-org` | quarantined: connection refused (failed the deep check 2x, last 2026-12-23T13:21:21Z) | `http://38.75.136.137:98/gslb/dsdqpub/gfjs.m3u8?auth=testpub` | dropped |

… and 22 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 143 — 13 restored, 130 dropped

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
| ČT sport Plus | `aria-plus` | dropped | Dropped: candidate failed deep probe (html page, not a stream). |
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
