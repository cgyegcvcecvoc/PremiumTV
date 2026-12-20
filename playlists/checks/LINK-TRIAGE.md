# Link triage

- **Run:** `20261220T182852Z-3059` — 9:41 AM recheck (catch-up +3h 47m)
- **Started:** 2026-12-20T18:28:52Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 2966
- **Still served by another link of the same station:** 555 links
- **Dead links whose station is not published:** 2411 links across 2333 stations
- **Lost stations with untried replacement candidates in the pool:** 68

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1051 |
| `plex-live` | 559 |
| `free-tv` | 330 |
| `aria-plus` | 262 |
| `samsung-tv-plus` | 167 |
| `openstream` | 136 |
| `BDIX-IPTV` | 111 |
| `doms9` | 84 |
| `m3upt` | 74 |
| `tdtchannels` | 72 |
| `xtemus` | 50 |
| `matthuisman-mjh` | 26 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1905 |
| html page, not a stream | 223 |
| quarantined: playlist only, HTTP 403 | 195 |
| quarantined: HTTP 404 | 149 |
| HTTP 400 | 130 |
| quarantined: variant HTTP 404 | 50 |
| quarantined: playlist only, HTTP 404 | 49 |
| quarantined: empty HLS playlist | 38 |
| HTTP 458 | 36 |
| quarantined: playlist only, HTTP 400 | 25 |
| quarantined: connection refused | 24 |
| HTTP 451 | 17 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 6710
- **Already retained in the published playlist by the grace window:** 1202 links
- **Station still published under another link:** 2322 links
- **Station not published (at risk when grace expires):** 4388 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 403 | 2245 |
| TimeoutError | 1651 |
| HTTP 429 | 1332 |
| gaierror | 414 |
| ConnectionRefusedError | 336 |
| HTTP 401 | 271 |
| OSError | 134 |
| SSLError | 99 |
| HTTP 503 | 75 |
| RemoteDisconnected | 37 |
| HTTP 502 | 26 |
| HTTP 504 | 22 |

### Unverified by source

| Source | Links |
|---|---:|
| `iptv-org` | 2095 |
| `aria-plus` | 1247 |
| `plex-live` | 1190 |
| `doms9` | 464 |
| `free-tv` | 460 |
| `BDIX-IPTV` | 422 |
| `samsung-tv-plus` | 206 |
| `xtemus` | 155 |
| `tubi-live` | 139 |
| `openstream` | 57 |
| `israel-tv-plus` | 56 |
| `tdtchannels` | 55 |

## Lost stations to triage

These stations lost their last published link in this run and have an
untried URL for the same channel in the archive or a local source copy.
Check the candidate with `scripts/update_m3u.py` or restore it in its
source; publish it only after it plays.

| Station | Source | Dead reason | Candidate link |
|---|---|---|---|
| ספורט 1 HD (Sport 1) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport1/index.m3u8?token=a3e626b772bc92d4cd6366899cf3feef538d8520&expires=1797377276` |
| ספורט 2 HD (Sport 2) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport2/index.m3u8?token=3719dd15d952518edef15b655231973f3ca6d1b2&expires=1797377288` |
| ספורט 3 HD (Sport 3) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport3/index.m3u8?token=bab605aabd6136bd1044f2ac83acb9db7ce7f055&expires=1797377299` |
| ספורט 4 FHD (Sport 4) | `israel-tv-plus` | HTTP 404 | `https://2lacasaba.site/yessport4/index.m3u8?token=eb34ebcc97a29d59d55d97605c5934d29999f11f&expires=1797377304` |
| [Bundesliga] Freiburg vs VfB Stuttgart | Main Feed (FUTBOLX) | `doms9` | HTTP 404 | `https://ji.futbolx.ryzn.pro/frei/index.m3u8?token=6bbdb844a1e6e46e6d36c02df4191eaca8200c85-cff617ed76020d81f9f06cb273642920-1797793207-1797778507&remote=209.6.179.197` |
| JOJ Šport | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20%C5%A0port` |
| Nascar (1080p) [Geo-blocked] | `openstream` | HTTP 404 | `https://amg00115-amg00115c1-freelivesports-emea-11215.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00115-nascar-nascar-freelivesportsemea/playlist.m3u8?channel_name=NASCAR&content_genre=Drag%20Racing%2CMotor%20Racing%2CMotorsport%2CRacing%2CSport&ic=IAB17%2CIAB17-1&rating=PG&language=US&provider=FreeLiveSports&us_privacy=[US_PRIVACY]&gdpr=[GDPR]&gdpr_consent=[CONSENT_STRING]&coppa=0&content_livestream=1&p=sportstribal&url=[REF]&lmt=[LAT]&did=[DEVICE_ID]` |
| TSN 1 | `doms9` | HTTP 404 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177344&extension=ts&play_token=JDlCTu4oGk` |
| TSN 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177345&extension=ts&play_token=lO0NWNKhxQ` |
| TSN 3 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177346&extension=ts&play_token=iQ4hjatmX6` |
| TVM Sport+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1055766&extension=ts&play_token=Zjn3rCkJXB` |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` |
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` |
| Nova M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=110831&extension=ts&play_token=9CK54D3c1U` |
| NR SR | `aria-plus` | quarantined: html page, not a stream (failed the deep check 2x, last 2026-12-18T12:50:30Z) | `https://sktv.mxnticek.eu/new/stream.php?ch=NR%20SR` |
| NRK 3/NRK Super | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247416&extension=ts&play_token=Jeggh7r4L9` |
| One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450746&extension=ts&play_token=nbfX7IVu0m` |
| Parliament TV | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301957&extension=ts&play_token=ZuqGvOjvMU` |
| Pink M | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=161987&extension=ts&play_token=fxDqR1gSUt` |
| Prva | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1600471&extension=ts&play_token=PiLQLd9ls9` |
| Smash | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450730&extension=ts&play_token=zG1pZ4KihJ` |
| TV 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247421&extension=ts&play_token=Xb5nKEjfRM` |
| TV 3+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=557422&extension=ts&play_token=DcI8Baa9f8` |
| TV Vijesti | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162082&extension=ts&play_token=br1FSIQQBd` |
| TV6 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=247439&extension=ts&play_token=CQ0l56v3iJ` |
| TVCG 1 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162080&extension=ts&play_token=nuxqIxEjN2` |
| TVCG 2 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=162081&extension=ts&play_token=9cYB0Y4GuY` |
| TVM+ | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301960&extension=ts&play_token=Rz5DvvHYWR` |
| Virgin Media One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=79944&extension=ts&play_token=n1uYnwFWko` |
| Virgin Media Two | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=79943&extension=ts&play_token=YTUh7jaIoo` |
| Xejk | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301955&extension=ts&play_token=HdYadLPqv0` |
| BBC First | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=176826&extension=ts&play_token=AxUFSBlRvW` |
| CS Film | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Film` |
| JOJ Cinema | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Cinema` |
| Paranormal Files | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0` |
| Frisson TV | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177289&extension=ts&play_token=QtAZI5MJdO` |

… and 28 more in `link-triage.json`.
