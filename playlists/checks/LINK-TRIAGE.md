# Link triage

- **Run:** `20261221T120730Z-3060` — 11:29 PM overnight recheck
- **Started:** 2026-12-21T12:07:30Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 2768
- **Still served by another link of the same station:** 502 links
- **Dead links whose station is not published:** 2266 links across 2188 stations
- **Lost stations with untried replacement candidates in the pool:** 52

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1047 |
| `plex-live` | 445 |
| `free-tv` | 325 |
| `aria-plus` | 228 |
| `samsung-tv-plus` | 167 |
| `openstream` | 116 |
| `BDIX-IPTV` | 107 |
| `tdtchannels` | 74 |
| `m3upt` | 69 |
| `doms9` | 66 |
| `xtemus` | 50 |
| `matthuisman-mjh` | 26 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1773 |
| html page, not a stream | 218 |
| quarantined: playlist only, HTTP 403 | 195 |
| quarantined: HTTP 404 | 140 |
| HTTP 400 | 123 |
| quarantined: variant HTTP 404 | 49 |
| quarantined: playlist only, HTTP 404 | 49 |
| quarantined: empty HLS playlist | 38 |
| quarantined: playlist only, HTTP 400 | 25 |
| quarantined: connection refused | 22 |
| HTTP 451 | 17 |
| quarantined: html page, not a stream | 16 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 6492
- **Already retained in the published playlist by the grace window:** 1074 links
- **Station still published under another link:** 2119 links
- **Station not published (at risk when grace expires):** 4373 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 403 | 1982 |
| HTTP 429 | 1678 |
| TimeoutError | 1549 |
| gaierror | 380 |
| HTTP 401 | 265 |
| ConnectionRefusedError | 228 |
| OSError | 105 |
| SSLError | 94 |
| HTTP 503 | 56 |
| RemoteDisconnected | 33 |
| HTTP 502 | 31 |
| HTTP 504 | 22 |

### Unverified by source

| Source | Links |
|---|---:|
| `iptv-org` | 2082 |
| `plex-live` | 1540 |
| `aria-plus` | 1281 |
| `free-tv` | 471 |
| `doms9` | 238 |
| `samsung-tv-plus` | 206 |
| `xtemus` | 155 |
| `tubi-live` | 139 |
| `openstream` | 82 |
| `israel-tv-plus` | 58 |
| `tdtchannels` | 53 |
| `aria` | 52 |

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
| CCTV-5+ | `BDIX-IPTV` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-18T12:50:30Z) | `https://php.jdshipin.com/TVOD/iptv.php?id=cctv5p` | dropped |
| JOJ Šport | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20%C5%A0port` | dropped |
| [NFL] Lions @ Vikings | Main Feed (FUTBOLX) | `doms9` | HTTP 404 | `https://ji.futbolx.ryzn.pro/lions/index.m3u8?token=2221322d8e2fecbd08e43606e8383fc96de0e250-5aa49ded2899cb8fd768f6cc2a9c9cf9-1797829206-1797814506&remote=209.6.179.197` | dropped |
| TSN 1 | `doms9` | HTTP 404 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177344&extension=ts&play_token=JDlCTu4oGk` | dropped |
| TSN 2 | `doms9` | HTTP 404 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177345&extension=ts&play_token=lO0NWNKhxQ` | dropped |
| PBS Kids | `xtemus` | HTTP 404 | `https://2-fss-2.streamhoster.com/pl_140/amlst:200914-1298290/playlist.m3u8` | dropped |
| Вистел | `free-tv` | HTTP 404 | `http://tvorbis.hugo.mk:1935/live/orbis/index.m3u8` | dropped |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| HRT 3 | `free-tv` | HTTP 404 | `https://webtvstream.bhtelecom.ba/hrt3.m3u8` | dropped |
| IRIB Amoozesh | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/amouzesh/live/playlist.m3u8` | dropped |
| IRIB Mostanad | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/mostanad/live/playlist.m3u8` | dropped |
| IRIB Namayesh | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/namayesh/live/playlist.m3u8` | dropped |
| IRIB Nasim | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/nasim/live/playlist.m3u8` | dropped |
| IRIB Ofogh | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/ofogh/live/playlist.m3u8` | dropped |
| IRIB Omid | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/omid/live/playlist.m3u8` | dropped |
| IRIB Tamasha | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/hdtest/live/playlist.m3u8` | dropped |
| IRIB TV4 | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/tv4/live/playlist.m3u8` | dropped |
| IRIB Varzesh (Backup) | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/varzesh/live/playlist.m3u8` | dropped |
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| Markíza TN Live | `aria-plus` | html page, not a stream | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| NR SR | `curated-channels` | deep check: offline (html page, not a stream) | `https://sktv.mxnticek.eu/new/stream.php?ch=NR%20SR` | restored |
| RTP Memória | `m3upt` | quarantined: empty response (failed the deep check 1x, last 2026-12-17T13:08:45Z) | `https://streaming-live.rtp.pt/liverepeater/smil:rtpmem.smil/playlist.m3u8` | dropped |
| TVM Ⓢ Ⓨ | `free-tv` | html page, not a stream | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=301960&extension=ts&play_token=Rz5DvvHYWR` | dropped |
| TGRT Haber (720p) | `iptv-org` | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2026-12-15T01:43:18Z) | `https://b01c02nl.mediatriple.net/videoonlylive/mtsxxkzwwuqtglive/broadcast_5fe4598be8e5d.smil/playlist.m3u8` | dropped |
| CS Film | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Film` | dropped |
| JOJ Cinema | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Cinema` | dropped |
| ServusTV (576p) | `iptv-org` | HTTP 441 | `https://rbmn-live.akamaized.net/hls/live/2002825/geoSTVATweb/master.m3u8` | dropped |
| Paranormal Files | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0` | dropped |
| IRIB Quran | `aria-plus` | HTTP 404 | `https://ncdn.telewebion.ir/quran/live/playlist.m3u8` | dropped |
| Hot Wheels Action | `vizio-watchfree` | HTTP 400 | `https://api-ott-mat-bf.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=918&partner=vizio_syndication&device_id=%7bADID%7d&us_privacy=%7bUSPRIVACY%7d&lmt=%7bLMT%7d&ifa_type=%7bIFATYPE%7d&app_bundle=%7bAPP_BUNDLE%7d&app_name=%7bAPP_NAME%7d&app_store_url=%7bAPP_STORE_URL%7d&app_domain=%7bDOMAIN%7d&device_height=%7bHEIGHT%7d&device_width=%7bWIDTH%7d&device_make=%7bDEVICE_MAKE%7d&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQzNjExNDg4MTB9` | dropped |
| CETV-3 | `iptv-org` | html page, not a stream | `http://38.75.136.137:98/gslb/dsdqpub/cetv3.m3u8?auth=testpub` | dropped |
| Paravision | `iptv-org` | quarantined: HTTP 404 (failed the deep check 1x, last 2026-12-15T01:43:18Z) | `http://45.170.130.224:8000/play/a032/index.m3u8?hls` | dropped |
| SUR TV Itapua | `iptv-org` | quarantined: HTTP 404 (failed the deep check 1x, last 2026-12-15T01:43:18Z) | `http://45.170.130.224:8000/play/a036/index.m3u8?hls` | dropped |
| Life+Style | `plex-live` | HTTP 404 | `http://aox.p13.pro/play/live.php?mac=00:1A:79:C6:E1:17&stream=2263675&extension=ts` | dropped |

… and 12 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 88 — 4 restored, 84 dropped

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
| RTP Memória | `m3upt` | dropped | Dropped: candidate failed deep probe (empty response). |
| TGRT Haber (720p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| ServusTV (576p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (variant HTTP 404). |
| IRIB Quran | `aria-plus` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| STV Ⓖ | `free-tv` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| +tdp | `tdtchannels` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La 1 Canarias (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La 1 Catalunya (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| TVE Internacional Europa | `tdtchannels` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
