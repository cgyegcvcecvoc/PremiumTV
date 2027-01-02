# Link triage

- **Run:** `20270101T163655Z-3101` — 6:23 AM recheck (catch-up +5h 13m)
- **Started:** 2027-01-01T16:36:55Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 2932
- **Also confirmed dead by active quarantine evidence (moved out of the report's unverified list):** 29 links
- **Confirmed-dead links in this triage:** 2961
- **Still served by another link of the same station:** 608 links (including 3 restored feeds published under another country key)
- **Dead links whose station is not published:** 2353 links across 2202 stations
- **Lost stations with untried replacement candidates in the pool:** 56

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1058 |
| `plex-live` | 497 |
| `free-tv` | 373 |
| `aria-plus` | 248 |
| `openstream` | 225 |
| `xtemus` | 175 |
| `BDIX-IPTV` | 131 |
| `matthuisman-mjh` | 90 |
| `m3upt` | 49 |
| `tdtchannels` | 34 |
| `nexonic-iptv` | 30 |
| `doms9` | 14 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1866 |
| html page, not a stream | 338 |
| quarantined: playlist only, HTTP 403 | 172 |
| quarantined: variant HTTP 404 | 119 |
| HTTP 400 | 115 |
| quarantined: empty HLS playlist | 70 |
| quarantined: playlist only, HTTP 404 | 68 |
| quarantined: HTTP 404 | 29 |
| playlist only, HTTP 403 | 18 |
| HTTP 458 | 17 |
| quarantined: variant HTTP 403 | 16 |
| HTTP 451 | 15 |

## Unverified links (work these with retries)

- **Unverified links after quarantine evidence:** 11073
- **Already retained in the published playlist by the grace window:** 5967 links
- **Station still published under another link:** 7359 links
- **Station not published (at risk when grace expires):** 3714 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 429 | 7078 |
| TimeoutError | 1609 |
| HTTP 403 | 1395 |
| gaierror | 346 |
| ConnectionRefusedError | 192 |
| HTTP 401 | 141 |
| SSLError | 87 |
| HTTP 503 | 76 |
| RemoteDisconnected | 29 |
| HTTP 511 | 20 |
| OSError | 17 |
| HTTP 500 | 16 |

### Unverified by source

| Source | Links |
|---|---:|
| `samsung-tv-plus` | 4536 |
| `iptv-org` | 2793 |
| `plex-live` | 1170 |
| `aria-plus` | 1074 |
| `free-tv` | 466 |
| `roku-channel` | 263 |
| `tubi-live` | 139 |
| `matthuisman-mjh` | 98 |
| `BDIX-IPTV` | 87 |
| `openstream` | 73 |
| `israel-tv-plus` | 70 |
| `curated-channels` | 58 |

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
| JOJ Šport | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20%C5%A0port` | dropped |
| TSN 1 | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=904216&extension=ts&play_token=zBlQXQfAjm` | dropped |
| TSN 2 | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=904215&extension=ts&play_token=gy7HJAWzS5` | dropped |
| TSN 4 | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=904213&extension=ts&play_token=OtLoL0OS6R` | dropped |
| Jamaica Travel Channel (720p) | `iptv-org` | HTTP 404 | `https://stream.castr.com/651b2d8bde8119abf5dabf19/live_2e935360c78c11eea7a2615e1a7388f3/index.fmp4.m3u8` | dropped |
| Anibox | `aria` | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=1fac8b353644c226b9b4120f289afa86&time=1771648802` | dropped |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| JEI TV | `aria` | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=jei_jenung_540&sid=0U5gGVD8MUVHzIdG1JINTEXBzFPw1TS9XkiLqQM0&secret=8aabea762716b38bbc4b6c6fa0bbe509&time=1771648766` | dropped |
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| La 1 (Canarias) | `free-tv` | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | `https://rtvelivestream.rtve.es/rtvesec/can/la1_can_main.m3u8` | dropped |
| La 1 (Catalunya) | `free-tv` | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | `https://rtvelivestream.rtve.es/rtvesec/cat/la1_cat_main.m3u8` | dropped |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| NOVA Krimi | `aria-plus` | invalid URL | `http://90.178.86.156:9981\stream\channelid\931381864?ticket=744F49B3383C1A57FCA6E6FA376DEA714FC5D1AF&profile=pass` | dropped |
| Smash | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=450730&extension=ts&play_token=zG1pZ4KihJ` | dropped |
| STVR :24 | `curated-channels` | html page, not a stream | `https://sktv.mxnticek.eu/new/stream.php?ch=STVR%20%3A24` | restored |
| Tooniverse | `aria` | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=tooniverse_540&sid=1UJHEirDzlX6b0U2JY7vH7DGkPolJyz1eb9pjKwU&secret=47b667ee1999652cb92cf9cb73c4e654&time=1771648662` | dropped |
| tvN Show | `aria` | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=xtm_540&sid=PFAIITxvW0TtUOE7GDqh12d5WYdLdrMlPprSkxzy&secret=5c986f90b21bf48ab94c72fda0e9a216&time=1771650213` | dropped |
| Aspire | `aria-plus` | HTTP 404 | `https://streamer.fibernet-tv.com/ASPIRE-219/index.m3u8` | working |
| MGM+ | `aria-plus` | HTTP 404 | `https://tvsen3.aynaott.com/Ah3tLAfA/index.m3u8` | dropped |
| PixL TV (720p) | `iptv-org` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | `https://frndlymsl.akamaized.net/hls/live/2006426/pixlmsl/pixlmsl/playlist.m3u8?hdnts=st=1606053234~exp=3216054041~acl=*~hmac=208d261d9f98d76a5ac30aa2ce51751f88ee50cfc24812b7cbea8b0397489a07` | dropped |
| AMC | `aria-plus` | HTTP 404 | `https://tvsen6.aynaott.com/sdgavberybadfty67/index.m3u8` | dropped |
| CS Film | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Film` | dropped |
| JOJ Cinema | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Cinema` | dropped |
| AXS TV (576p) | `iptv-org` | HTTP 404 | `https://tvsen6.aynaott.com/axs/index.m3u8` | dropped |
| Colors Super (396p) | `curated-channels` | quarantined: playlist only, HTTP 416 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | `https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b` | restored |
| Paranormal Files | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0` | dropped |
| ICI Artv | `curated-channels` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=177265&extension=ts&play_token=AaJHUOReVc` | dropped |
| ICI Explora | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=956223&extension=ts&play_token=1fk1HOz1T8` | dropped |
| JoyTV | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=176839&extension=ts&play_token=T7TrUhHXVS` | dropped |
| Mediaset TGCOM 24 | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=1423379&extension=ts&play_token=Tdyr2PEo2x` | dropped |
| W Network | `aria-plus` | HTTP 458 | `http://cdn98.com:80/play/live.php?mac=00:1A:79:10:A8:B5&stream=176940&extension=ts&play_token=5ZAxvYAdIW` | dropped |
| U&DaveJaVu | `aria-plus` | invalid URL | `http://82.68.56.43:9981\stream\channelid\1021226135?profile=pass` | dropped |
| Parvasi TV (720p) | `iptv-org` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | `https://yuppnimrestreammum.akamaized.net/181224/smil:pravasi.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b` | dropped |

… and 16 more in `link-triage.json`.

## Recorded triage decisions

- **Stations decided:** 3770 — 22 restored, 1 working, 3747 dropped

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
| NOVA Krimi | `aria-plus` | dropped | Dropped: candidate failed deep probe (InvalidURL). |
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
| Aspire | `aria-plus` | working | Deep probe played HLS segments; ready to restore and publish. |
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
| U&DaveJaVu | `aria-plus` | dropped | Dropped: candidate failed deep probe (InvalidURL). |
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
| Jamaica Travel Channel (720p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| ICI Artv | `curated-channels` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| JoyTV | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| W Network | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 458). |
| [CLUB FRIENDLY] Hercílio Luz vs Juventude | English (STRMGATE) | `doms9` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| DAZN 3 | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| MMA TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fox West (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NBC West (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ABC Teleshow (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Best Thriller TV | `BDIX-IPTV` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CalaClassics (Any Caribbean Country) | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cana TV Digital (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Durangaldeko Telebista (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| ENA | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eveo (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| HLCQ-DTV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Ifilm Farsi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| JOJ | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Jojko | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Kalu TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Comedy Dynamics | `samsung-tv-plus` | restored | Restored from the 2026-12-30 deep retry: HLS segment played; published to the main, Canada category and Canada country playlists. |
| Krimi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Mindanow Network (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nayarit Comunica (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| NHK G | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova Action | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova Gold | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Nova Lady | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Resurrection TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| RTRS TV (576p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| SciFi | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Simon (720p) [Geo-blocked] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TapahtumaTV Eveo | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Tay Ninh TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Mais Marica (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Tabalong (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Vinh Long TV 2 | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VinTV | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV10 (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV2 | `nexonic-iptv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Wau | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| FilAmTV Network (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TVS Television Network (480p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Viceland | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Al Masirah (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bharat AtoZ (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Radiola TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Rararadio (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Venus Media (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VIVA Russia (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bonce TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| City Channel HD (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Maxima TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Neo TV (Peru) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Periyar Vision (1080p) | `curated-channels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV 2 Atlantic (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| CTV (Canada) CFTO-DT (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Caribbean Gospel TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fonte TV | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Noursat English (576p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Qatar Television The Holy Quran | `free-tv` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Reality | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Metro TV (India) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Pannon TV (648p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| TV Opoja (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| VTV (Indonesia) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asharq Discovery (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Asharq Documentary (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic | `aria-plus` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| KTV (Indonesia) (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Padang TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 TV Chepes | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telefuturo (Paraguay) (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Cutupu TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Eclipse TV (720p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Balchi TV (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Fernandina Beach Channel (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | `plex-live` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Telemotril (1080p) | `iptv-org` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| Durangaldeko TV | `tdtchannels` | dropped | Dropped: no untried replacement candidate in the archive or source copies. |
| [American Football] Florida Gators at Nebraska Cornhuskers 1 (SPRTSBITE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [American Football] Florida Gators at Nebraska Cornhuskers 2 (SPRTSBITE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| AntenaSport | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| beIN Sports USA | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [CLUB FRIENDLY] Correcaminos UAT vs Atlético de San Luis | English (STRMGATE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [CLUB FRIENDLY] Necaxa vs Querétaro | English (STRMGATE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [CLUB FRIENDLY] Puebla vs Atlante | English (STRMGATE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [CLUB FRIENDLY] Tapatío vs León | English (STRMGATE) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Cricbuzz | `BDIX-IPTV` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [Hockey World Cup U20] Latvia U20 vs Switzerland U20 (FAWA) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [NBA Basketball] Charlotte Hornets vs San Antonio Spurs (FAWA) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| [Saudi Premier League] Al Kholood vs Al Hazem (FAWA) | `doms9` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 3 | `BDIX-IPTV` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Project Runway | `curated-channels` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| NowMedia Television Spanish (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Adinkra TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| AMusic Channel | `nexonic-iptv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Banten TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Bungo TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal 1 Nuble (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal 25 Jundiai (404p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| dlaCiebie.tv (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| ERT Cosmos Cyprus (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Jambi TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| JTV TV | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Kaback TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| KRC TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| NHK G | `aria-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Plava Vinkovačka | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Quang Ngai TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Rei Tv | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| RTC Quarta Rete | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| SAT.1 | `aria-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Soona TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Telebolivar (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TV5 | `aria-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TV5 Finland | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Ucayalina de Television (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Urola Telebista (416p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Viaplay TV | `aria-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Asian Culture TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| VBS TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Vegas Life TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| 13 Siam Thai (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| 92 News HD (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Apostrophe TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Linieros TV (480p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Obozrevatel TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Red TV Lebanon (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| STV Haryana News (576p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CND Film Middle School Channel | `nexonic-iptv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Disney+ Cinema | `aria-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Novosilky TV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Galactica TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Megogo Music | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Melody FM (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Nidae AlIslam Radio (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Radio Romania Oltenia-Craiova (576p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| K7 Keralam Channel (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| KCN Kasargod (576p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Sonce | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CTV 2 | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CTV Toronto | `free-tv` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Heartland | `plex-live` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TVO (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Al Maaref TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Hope Channel Ukraine | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| King TV (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Mision ELTV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Paraiso TV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Plenitude TV (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Radio Tele Sentinel (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| RTN Chicago (480p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Black Sea TV | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Channel 8 (Ukraine) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Prima (Russia) (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Dangal TV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| HSTV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Disney Channel EMEA (576p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Lale | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Crime Scene TV | `plex-live` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Eko TV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| BRTV (Indonesia) (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| SMTV (720p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| IVC Panregional (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Siembra TV (Venezuela) (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TV Sul Bahia (320p) | `openstream` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Family - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Farol do Bugio Norte | `m3upt` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Farol do Bugio Sul | `m3upt` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Nigbati (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CTV Afrique (720p) | `openstream` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Dodoma TV (360p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Baywatch | `samsung-tv-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Hala London (1080p) | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Family - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| 13 สยามไทย | `xtemus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal Donana (720p) [Not 24/7] | `iptv-org` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Cartaya TV | `tdtchannels` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Family - Rakuten TV | `samsung-tv-plus` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal 13 Canarias | `tdtchannels` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Nautical Channel | `tdtchannels` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Urola TB | `tdtchannels` | dropped | Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| ATXN1 (1080p) | `iptv-org` | dropped | Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| ATXN3 (1080p) | `iptv-org` | dropped | Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| ATXN2 (1080p) | `iptv-org` | dropped | Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| STVR :O | `aria-plus` | restored | Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| MGM+ | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| AMC | `aria-plus` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| AXS TV (576p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| Giggle Mug (576p) | `iptv-org` | dropped | Dropped: candidate failed deep probe (HTTP 404). |
| 10 | `matthuisman-mjh` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 7flix | `matthuisman-mjh` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 7mate | `matthuisman-mjh` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Seven | `matthuisman-mjh` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 10 Drama | `matthuisman-mjh` | dropped | Dropped: candidate failed deep probe (playlist only, HTTP 403). |

## Link-hygiene summary — run 20270101T163655Z-3101

- **Checked-run dead links:** 2,961 (issue #210 baseline: 2,993; change −32).
- **Checked-run unverified links:** 11,073, of which 5,827 are `jmp2.uk` links deferred by the scraper's 600-probe per-run pacing budget (reason `HTTP 429 (jmp2.uk per-run probe budget reached; deferred as unverified)`).
- **Unverified remaining after this retry:** 6,852 of 11,063 in scope (2,227 probed but not verified + 4,625 not probed). Non-jmp2: 2,227 of 5,238. Paced `jmp2.uk` re-probe: 1,200 of the 5,825 `jmp2.uk` links left unreachable after the first deep retry resolved as working or offline; 4,625 `jmp2.uk` links remain unverified (not re-probed in this pass).
- **Dead URLs still in published playlists:** 0 in `playlists/PremiumTV.m3u`, `playlists/countries/*.m3u` and `playlists/live/*.m3u`. The checked run already removed every confirmed-dead link, so no published entry needed replacement.
- **Lost stations for this run:** 2202 — dropped: 1764, restored: 2, other: 436.
- **Deep retry of unverified links:** 6438 unique URLs probed with `link_check.verify_link(..., deep=True)` — 2182 working, 2029 offline, 1328 blocked, 883 unreachable, 16 unsupported, 0 invalid. Compact per-URL statuses: `playlists/checks/link-retry-2027-01-01.json`.

### Unverified retry breakdown

| Outcome | All probed | Non-jmp2 hosts | jmp2.uk |
|---|---:|---:|---:|
| working | 2182 | 997 | 1185 |
| offline | 2029 | 2014 | 15 |
| blocked | 1328 | 1328 | 0 |
| unreachable | 883 | 883 | 0 |
| unsupported | 16 | 16 | 0 |
| invalid | 0 | 0 | 0 |
| **total** | **6438** | **5238** | **1200** |

The `jmp2.uk` host answers HTTP 429 after about five requests per ten seconds. A paced deep re-probe (`link_check.verify_link(deep=True)`, 5 requests per 10.6 seconds, 2.12 seconds per slot) tested 1,200 of the 5,825 `jmp2.uk` links left unreachable after the first deep retry (`plu-` 971 and `rok-` 229). 1,200 resolved as working or offline, 0 returned blocked and 0 stayed unreachable; 4,625 `jmp2.uk` links were not re-probed in this pass and stay unverified. The 2,227 remaining non-jmp2 links are 1,328 blocked (401/403 geo/auth), 883 unreachable (timeouts/429/5xx) and 16 unsupported schemes, all kept under the retention grace.

### Drop log — channel, dead URL, reason (run 20270101T163655Z-3101)

Every lost station in this run is listed with the dead URL that failed and the reason the checked run recorded. The decision is the ledger entry: `dropped` means no verified working replacement existed in `playlists/sources/` or the archive, so the station is dropped knowingly; `restored` rows are stations whose ledger decision is restored.

| Channel | Dead URL | Reason | Decision |
|---|---|---|---|
| ספורט 1 HD (Sport 1) | https://2lacasaba.site/yessport1/index.m3u8?token=%5Bredacted%5D&expires=1797377276 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 2 HD (Sport 2) | https://2lacasaba.site/yessport2/index.m3u8?token=%5Bredacted%5D&expires=1797377288 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 3 HD (Sport 3) | https://2lacasaba.site/yessport3/index.m3u8?token=%5Bredacted%5D&expires=1797377299 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| ספורט 4 FHD (Sport 4) | https://2lacasaba.site/yessport4/index.m3u8?token=%5Bredacted%5D&expires=1797377304 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Adventure Sports TV (1080p) | https://d3rl6ns7c3ilda.cloudfront.net/scheduler/scheduleMaster/438.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AUTOMOTORSPORT HD | http://tvh.cyn.cz/stream/channelid/1879523926?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Awapa Sports TV (1080p) [Not 24/7] | https://mgv-awapa.akamaized.net/hls/live/2104282/MGV_CHANNEL15/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| beIN Sports USA | https://tvsen6.aynaott.com/beinsportssftjsfhh/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| BEK Sports West (720p) | https://cdn3.wowza.com/5/ZWQ1K2NYTmpFbGsr/BEK-WOWZA-1/smil:BEKPRIMEW.smil/playlist.m3u8 | HTTP 421 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 2 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport2/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 3 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport3/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 4 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport4/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 5 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport5/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 6 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport6/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 7 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport7/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport 8 SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport8/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal+ Sport SK | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-canal-plus-sport/live_fullhd?offsetSeconds=0 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-16 HD (1080p) | http://74.91.26.218:82/live/cctv16hd.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-5+ | http://cdn5.163189.xyz/163189/cctv5p | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Combate (1080p) | https://stream.ads.ottera.tv/playlist.m3u8?network_id=960 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| [Darts] Darts PDC World Championship (FAWA) | http://193.47.62.55/hls/BSSSA.m3u8 | HTTP 404 | open |
| DAZN 1 | https://iptv.andrew999uk.com/live/USER1/kqgkhy0k2det/1339.ts | HTTP 458 | open |
| DAZN 2 | https://iptv.andrew999uk.com/live/USER1/kqgkhy0k2det/1341.ts | HTTP 458 | open |
| DAZN 3 | https://iptv.andrew999uk.com/live/USER1/kqgkhy0k2det/1343.ts | HTTP 458 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DT Play (720p) | https://stmv1.deportetotal.com.bo/demo/demo/playlist.m3u8 | HTTP 404 | open |
| El-Heddaf TV (1080p) | https://live.elheddaftv.com:8081/elheddaftv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| [English Championship] Millwall vs Wolves 1 (FAWA) | http://193.47.62.50/hls/BSSSAAAAAQQ.m3u8 | HTTP 404 | open |
| [football] Al Nassr vs Al Hilal 1 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-4ab87b33c06f282489ec.m3u8?cdn=1 | HTTP 410 | open |
| [football] Al Nassr vs Al Hilal 2 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-47c4e4b133639a6d2216.m3u8?cdn=1 | HTTP 410 | open |
| [football] Al Nassr vs Al Hilal 3 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-8ab557c57ee72c621ae8.m3u8?cdn=1 | HTTP 410 | open |
| [football] Millwall vs. Wolverhampton Wanderers 1 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-3f58cf87f739c869dc26.m3u8?cdn=1 | HTTP 410 | open |
| [football] Millwall vs. Wolverhampton Wanderers 2 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-afcf2dc11118f6f6c4ce.m3u8?cdn=1 | HTTP 410 | open |
| [football] Neom SC vs Al Ahli 1 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-cd99164d363d4b6726e5.m3u8?cdn=1 | HTTP 410 | open |
| [football] West Bromwich Albion vs. Stoke City 1 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-d828646633327afa96f6.m3u8?cdn=1 | HTTP 410 | open |
| [football] West Bromwich Albion vs. Stoke City 2 (SPRTSBITE) | https://sportsbite.org/selfhost/cdn/s-8d660230bb091c3fd84f.m3u8?cdn=1 | HTTP 410 | open |
| Fox Sports 501 | https://iptv.andrew999uk.com/ts/USER1/kqgkhy0k2det/2450001.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Sports 502 | https://iptv.andrew999uk.com/ts/USER1/kqgkhy0k2det/2460001.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Sports HD | http://45.184.109.10/live/69393EAE6ADBC65A68F942022362A202/1552.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Golf Channel (United States) (576p) | https://tvsen6.aynaott.com/golfchannel/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Int. Table Soccer Federation | https://stream.ads.ottera.tv/playlist.m3u8?network_id=7333 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB 3 (1082p) | https://ncdn.telewebion.ir/tv3/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| JOJ Šport | https://sktv.mxnticek.eu/new/stream.php?ch=JOJ+%C5%A0port | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| M-Net Sport (720p) | http://ares.mnet.mk/hls/mnet-sport.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Marquee Sports Network (576p) | https://tvsen6.aynaott.com/MarqueeSportsNetwork/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Meridiano TV (576p) | http://181.78.8.199:8000/play/a0fr/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NBA AntenaPlay (576p) | https://stream1.antenaplay.ro/promo/nba-meci/playlist.m3u8 | HTTP 404 | open |
| RDS | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44251?play_token=uMMek8nQxo | HTTP 404 | open |
| RDS 2 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44250?play_token=uC6cE8tyDi | HTTP 404 | open |
| Red Bull TV SD (1080p) | https://rbmn-live.akamaized.net/hls/live/590964/BoRB-AT/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RUSH Sports (Any Caribbean Country) | http://1tv41.icu:8080/5ZCJFs/416986/100043 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| San Marino RTV Sport (720p) | https://d2hrvno5bw6tg2.cloudfront.net/smrtv-ch02/smil:ch-02.smil/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| [Saudi Premier League] Abha vs Al Fateh (FAWA) | http://193.47.62.55/hls/BSSSAA.m3u8 | HTTP 404 | open |
| [Saudi Premier League] Al Nassr vs Al Hilal (FAWA) | http://193.47.62.55/hls/BSSSAAAAAQ.m3u8 | live-event gate: HTTP 404 | open |
| Sony Sports Ten 1 (HD Feed) | https://cloudplay-sonyliv.pages.dev/ten1hd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 1 (SD Feed) | https://cloudplay-sonyliv.pages.dev/ten1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 2 (HD Feed) | https://cloudplay-sonyliv.pages.dev/ten2hd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 2 (SD Feed) | https://cloudplay-sonyliv.pages.dev/ten2.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 3 Hindi (HD Feed) | https://cloudplay-sonyliv.pages.dev/ten3hd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 3 Hindi (SD Feed) | https://cloudplay-sonyliv.pages.dev/ten3.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 4 Tamil (SD Feed) | https://cloudplay-sonyliv.pages.dev/ten4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 4 Telugu (HD Feed) | https://cloudplay-sonyliv.pages.dev/ten4hd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 5 (HD Feed) | https://cloudplay-sonyliv.pages.dev/ten5hd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Sports Ten 5 (SD Feed) | https://cloudplay-sonyliv.pages.dev/ten5.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Šport | https://sktv.mxnticek.eu/new/stream.php?ch=%C5%A0port | html page, not a stream | open |
| Sport 1 (Slovakia) | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-sport1-sk/live_fullhd | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sport 2 (Slovakia) | http://rpprod.hbbtv.cdn.cra.cz:8080/hbbTV/cme-sk-sport2-sk/live_fullhd | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sportsnet New York | http://212.102.60.231/SNY/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| [Tanzania Ligi Kuu Bara] Coastal Union vs Mbeya City (FAWA) | http://193.47.62.55/hls/BSSSAAA.m3u8 | HTTP 404 | open |
| Tivibu Spor (1080p) | https://raw.githubusercontent.com/yaskar661-lgtm/stream/refs/heads/main/filbox/tivibusporhd.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TJK TV (1080p) | https://tjktv-live.tjk.org/tjktv.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tour Spot TV (1280p) [Not 24/7] | https://fox.hostlagarto.com:8081/toursporttv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRT Spor Yildiz (1440p) [Geo-blocked] | https://trt.daioncdn.net/trtspor-yildiz/master.m3u8?app=web&platform=trtspor | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TSN 1 | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=904216&extension=ts&play_token=zBlQXQfAjm | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| TSN 2 | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=904215&extension=ts&play_token=gy7HJAWzS5 | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| TSN 4 | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=904213&extension=ts&play_token=OtLoL0OS6R | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| TUDN (Mexico) (1080p) | https://streaming.alwaysdata.net/tudn.php | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Sport | http://212.10.107.47:9981/stream/channelid/135047497?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Sport | http://212.10.107.47:9981/stream/channelid/1613155941?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVA Sports | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44235?play_token=9VpIF41anJ | HTTP 404 | open |
| TVJ Sports (Jamaica) | http://1tv41.icu:8080/5ZCJFs/416986/66077 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Varzesh TV (1082p) | https://ncdn.telewebion.ir/varzesh/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Videoland Sports | http://70.39.201.210/gatt?id=gat%3A%3Avideoland-sport | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VTV Plus (1080p) | http://186.33.57.100:8000/play/a1st/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| YES | https://customer-ujex1meek7koqd9x.cloudflarestream.com/4f0b316cdb0fbb7f8ca93860ed11d38b/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Antena Monden (720p) | https://stream1.antenaplay.ro/live/AntenaMonden/playlist.m3u8 | HTTP 404 | open |
| Aspire TV Life (1080p) | https://uptv-aspiretvlife-klowdtv.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| BamBarBia.TV (720p) [Not 24/7] | http://cdn1.live-tv.od.ua:8081/bbb/bbbtv-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC Lifestyle | https://liveovh010.cda.pl/zkr7GNESGht4_0Wk12c78A/17538736/2782059/enc114/bbclifestylehdraw/bbclifestylehdraw.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Biznet Adventure (1080p) | http://livestream.biznetvideo.net/biznet_adventure/smil:adventure.smil/playlist.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Biznet Lifestyle (1080p) | http://livestream.biznetvideo.net/biznet_lifestyle/smil:lifestyle.smil/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-5f07e9fdf313eb0041bbecda/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-5f07e9fdf313eb0041bbecda/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5f07e9fdf313eb0041bbecda/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Life | https://streamer.fibernet-tv.com/DISCOVERY-LIFE-1209/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| DMAX (Turkiye) (1080p) | https://raw.githubusercontent.com/yaskar661-lgtm/stream/refs/heads/main/filbox/dmaxhd.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Donna Shopping Tv | https://5f22d76e220e1.streamlock.net/fascinotv/fascinotv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Expo Channel (360p) | https://tvsnhlslivetest.akamaized.net/hls/live/2034711/EXPO-MSL4/master.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Fashion Finds (720p) | https://qvc-amd-live.akamaized.net/hls/live/2034113/lsqvc5us/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FashionTV (India) (576p) | https://samitaorigin.tangotv.in/FASHIONTV/SAMITAORIGIN/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Guide Love TV (720p) | https://video1.getstreamhosting.com:1936/8056/8056/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Home+ | https://homeplushls.wns.live/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jamaica Travel Channel (720p) | https://stream-207076.castr.net/651b2d8bde8119abf5dabf19/live_2e935360c78c11eea7a2615e1a7388f3/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| Jordan Tourism (1080p) | https://playlist.fasttvcdn.com/pl/cc0blorawy1ibohhrupraa/Tourism/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Juwelo (Germany) (720p) | https://sdn-global-live-streaming-packager-cache.3qsdn.com/7441/7441_264_live.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Juwelo (Italy) (480p) | https://sdn-global-live-streaming-packager-cache.3qsdn.com/7841/7841_264_live.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Kaloopy TV (1080p) | https://streamingserver000.viewtv.cloud/VIEWTVNETWORK-KALOOPY/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lao SV TV (480p) | https://livefta.malimarcdn.com/ftaedge00/laosvtv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NowMedia Television Spanish (1080p) | https://stream-204968.castr.net/64e0c91d08bff3041638aee3/live_a16fa020f4c411f09ddaa1978319689a/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| ON Style TV | http://dvrfl05.bozztv.com/vch_vchannel10/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| QVC (Italy) (540p) | https://qrg.akamaized.net/hls/live/2017383/lsqvc1it/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| QVC Style (Germany) (540p) | https://qvcde-live.akamaized.net/hls/live/2097104/qby/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| QVC Zwei (540p) | https://qvcde-live.akamaized.net/hls/live/2097104/qps/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Rakuten TV Reality UK (1080p) | https://68f6dfd1f2bd415b9c42f1d383004b69.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6233/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SOS Docteur TV (480p) [Not 24/7] | https://wmoy82n4y2a7-hls-live.5centscdn.com/sostv/live.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tanzania Safari Channel (1080p) | https://stream-134630.castr.net/5fe35eae8c53540cab83659a/live_12bb7dc0590211f1951119e8afeb4224/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telecafe (Russia) (720p) | https://cdn4.skygo.mn/live/disk1/Telecafe/HLSv3-FTA/Telecafe.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Travel+Adventure HD (1080p) | http://77.232.131.211/TravelAdventureHD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Travel Channel | https://streamer.fibernet-tv.com/TRAVEL-1410/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Wedotv Cars | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6b058defe15be785f72934c6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6b058defe15be785f72934c6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-6b058f5ae15be785f72934c8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bravo TV (1080p) | https://redirector.rudo.video/hls-video/c54ac2799874375c81c1672abb700870537c5223/bravo/bravo.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNBC Ⓨ | https://www.youtube.com/c/CNBC/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NBC 1 [Not 24/7] | https://hls2.nbcplus.na/hls/high_nbc1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NBC WTVJ (1080p) | https://nbculocallive.akamaized.net/hls/live/2037498/miami/stream1/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Oxygen True Crimes | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44257?play_token=w1FBEibE6k | HTTP 404 | open |
| Boomerang | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586t2u2x2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Boomerang Reborn | https://twitch-m3u8.bastypro112.workers.dev/boomerangrebornalt/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Classics | https://daiconnect.com/live/hls/tvup/rk-cartoonclassics/578f4b7eb725168349ec0af81b21d388/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Club | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586s20353 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network Latin America South Atlantic (1080p) | http://158.172.217.18:8000/play/a03a/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cartoon Network/Toomani Extras | https://mci01.nive.live/8/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lenz Animation | https://lenz.splus.ir/PLTV/88888888/224/3221227043/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lost Cartoon Treasures (480p) | https://playout.vidiyo.com/api/v1/streams/5102dc262c0f002feeae12cb460b930e92c05996e6aab9a08d48a72b103759df/playlist/480p.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Time (576p) | https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KET Louisville KY (WKMJ-TV) (720p) | https://2-fss-1.streamhoster.com/pl_134/amlst:200914-1282960/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KET2 (720p) | https://2-fss-2.streamhoster.com/pl_140/amlst:200914-1315484/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Kids Eastern/Central (720p) | https://2-fss-2.streamhoster.com/pl_140/amlst:200914-1298290/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6a3b12103c90c489ea1f17e0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Орбис | http://tvorbis.hugo.mk:1935/live/orbis/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (connection refused). |
| 13 Entretención | https://origin.dpsgo.com/ssai/event/BBp0VeP6QtOOlH8nu3bWTg/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 13 Prime | https://origin.dpsgo.com/ssai/event/p4mmBxEzSmKAxY1GusOHrw/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Київ 24 | https://ext.cdn.nashnet.tv/228.0.0.15/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 360 TV (720p) [Not 24/7] | https://turkmedya-live.ercdn.net/tv360/tv360.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 4Fangs | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6a6a83ad7c207c80661b6c1e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Небеса ТВ7 Ⓢ | https://vod.tv7.fi/tv7-ru/tv7-ru.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 9 канал Ⓨ | https://www.youtube.com/@israel9tv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| À Punt TV | https://bcovlive-a.akamaihd.net/8499d938ef904e39b58a4adec2ddeada/eu-west-1/6057955885001/playlist_dvr.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| A7 TV (720p) [Not 24/7] | https://183.giatvcdn.com/ssh101/ssh101/a7tvjarabacoa/playlist.m3u8 | HTTP 404 | open |
| AB Channel | https://tsw.streamingwebtv24.it:1936/abchanneltv/abchanneltv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Abc Tv | https://diretta.arcapuglia.it:8080/live/abctv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ABC TV Ⓨ | https://www.youtube.com/user/canalabctv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ABTV Bariloche | https://videostream.shockmedia.com.ar/hls/abtvbariloche/abtvbariloche.m3u8 | HTTP 404 | open |
| Ada TV | https://yayin1.canlitv.fun/live/kibrisadatv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Adinkra TV (1080p) | https://59d39900ebfb8.streamlock.net/adinkratvny/adinkratvny/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| ADtv Ⓢ | https://playout172.livextend.cloud/liveiframe/_definst_/ngrp:liveartvabr_abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Ghad Plus | https://playlist.fasttvcdn.com/pl/ykvm3f2fhokwxqsurp9xcg/alghad-plus/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Hurra | https://mbnvvideoingest-i.akamaihd.net/hls/live/1004673/MBNV_ALHURRA_MAIN/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Al-Hurra Iraq | https://mbnvvideoingest-i.akamaihd.net/hls/live/1004674/MBNV_ALHURRA_IRAQ/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Al-Rasheed | https://media1.livaat.com/AL-RASHEED-HD/tracks-v1a1/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| All the K-Pop Ⓨ | https://www.youtube.com/c/ALLTHEKPOP/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-656236cc5dbccec83a87b647/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-656236cc5dbccec83a87b647/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Anibox | https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=%5Bredacted%5D&time=1771648802 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Antenna 3 Veneto Nord Est | https://59d7d6f47d7fc.streamlock.net/antennatreveneto/antennatreveneto.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ARB | https://raw.githubusercontent.com/UzunMuhalefet/streams/main/myvideo-az/arb.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ARB Gunes | https://raw.githubusercontent.com/UzunMuhalefet/streams/main/myvideo-az/arb-gunes.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Argentina 12 Ⓨ | https://www.youtube.com/c/IPNoticiasEnVivo/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Aunar | https://5fb24b460df87.streamlock.net/live-cont.ar/mirador/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Banaadir TV Ⓨ | https://www.youtube.com/channel/UC_IzgGt0bVMXBR_Eu6AcqRw/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BAND | https://media.cdntvms.com.br/band_sat/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Banjar TV (720p) [Not 24/7] | https://banjartv.siar.us/banjartv/live/playlist.m3u8 | HTTP 404 | open |
| Barricada TV | https://www.youtube.com/channel/UC6YundoLrEuBJaPp_oEPWaA/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Basilicata 1 Tv | http://77.68.40.210:8888/hls/basilicata1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Belarus-4 Vitebsk (1080p) | https://ngtrk.dc.beltelecom.by/vtv/bt4.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Belros Ⓢ | https://live2.mediacdn.ru/sr1/tro/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Blue Sky | https://www.youtube.com/channel/UCBuEruzW_f-Qpj_sABmuYSg/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Boricua TV (1080p) | https://2-fss-2.streamhoster.com/pl_138/amlst:201284-1347630/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Bouke (504p) | https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/e1ccc6aa/index.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Bragado TV | https://vivo.solumedia.com:19360/bragadato/bragadato.m3u8 | HTTP 404 | open |
| BTV Chattogram | https://tvsen6.aynaott.com/TjGR1cgnhxfhxfgnfgnj/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Budakalász Ⓨ | https://www.youtube.com/tvbudakalasz/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bulsho TV Ⓨ | https://www.youtube.com/@Bulshotv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| C5N Ⓨ | https://www.youtube.com/c/c5n/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CalaAction (Any Caribbean Country) | https://biptv.s.gy/calaaction | HTTP 407 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CalaClassics (Any Caribbean Country) | https://biptv.s.gy/calaclassics | HTTP 407 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CalaWeather (Any Caribbean Country) | https://biptv.s.gy/calaweather | HTTP 407 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CalaWesterns (Any Caribbean Country) | https://biptv.s.gy/calawesterns | HTTP 407 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Camu TV (720p) [Not 24/7] | https://183.giatvcdn.com/ssh101/ssh101/camutv/playlist.m3u8 | HTTP 404 | open |
| Can Tho TV 3 | https://live.canthotv.vn/cs3/tv/chunklist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 1 Nuble (1080p) | https://tls-cl.cdnz.cl/canal21tv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal 10 (720p) | https://5ca3e84a76d30.streamlock.net/tves/videotves/playlist.m3u8 | HTTP 404 | open |
| Canal 13 Esquipulas (720p) | https://tv91.hostingnuclear.com:19360/intercable/intercable.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 25 Jundiai (404p) [Not 24/7] | https://stream01.msolutionbrasil.com.br/hls/canal25/live.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Canal 4 Teleaire | https://stmvideo6.livecastv.com/canal4/canal4/playlist.m3u8 | HTTP 404 | open |
| Canal 4 Tenerife | https://videoserver.tmcreativos.com:19360/hkbpjryheu/hkbpjryheu.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 Santa Fe (240p) | https://stream.arcast.com.ar/c5sf/c5sf/playlist.m3u8 | HTTP 404 | open |
| Canal 9 Bio-Bio Television (1080p) [Not 24/7] | https://unlimited6-cl.dps.live/c9/c9.smil/playlist.m3u8 | HTTP 404 | open |
| Canal+ Action | http://5.231.70.95/CanalActionHDMax/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Nets | https://video.ejeserver.com/live/nets.m3u8 | HTTP 404 | open |
| Canal Once Plus (720p) | https://5e50264bd6766.streamlock.net/canal11ury/videocanal11ury/playlist.m3u8 | HTTP 404 | open |
| Canal Vive | https://tr.live.clarovtrcdn.vtrplay.com/vivehdchi/vxfmt=dp/playlist.m3u8?device_profile=STB_HLS_VCAS_LIVE_HD | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cenovision HD (720p) | https://5790d294af2dc.streamlock.net/cenovision/cenovision/playlist.m3u8 | HTTP 404 | open |
| CGTN Français | https://news.cgtn.com/resource/live/french/cgtn-f.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CGTN Pусский | https://news.cgtn.com/resource/live/russian/cgtn-r.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Channel S UK | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/chsukoff.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channels TV Ⓨ | https://www.youtube.com/@ChannelsTelevision/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cine.AR | https://5fb24b460df87.streamlock.net/live-cont.ar/cinear/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cine Friki Latino | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-686464b519cc2e163e38d165/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-62167144ab2095ca85353ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-62167144ab2095ca85353ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-62167144ab2095ca85353ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cinevision Canal 19 (1080p) [Not 24/7] | https://5790d294af2dc.streamlock.net/tvhdlive/tvhdlive/playlist.m3u8 | HTTP 404 | open |
| Citizen TV | https://citizentv.co.ke/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CLTV 36 (720p) [Not 24/7] | https://live.cltv36.tv:5443/LiveApp/streams/cltvlive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNC Bugavision | https://video.ejeserver.com/live/cncbuga.m3u8 | HTTP 404 | open |
| Comarca TV | https://www.youtube.com/c/ComarcaTV/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Comercio TV | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-686462bf1a2f321847ec0395/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Comercio TV | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-686462bf1a2f321847ec0395/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Congress Channel 1 Ⓨ | https://www.youtube.com/watch?v=x6XVbD7Ln78 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Congress Channel 2 Ⓨ | https://www.youtube.com/watch?v=Lj8OWF6nzcg | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Crimen Y Historia | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-67200026769d5ec4bf51d63e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Crónica TV Ⓨ | https://www.youtube.com/c/cronicatv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CS Mystery | https://sktv.mxnticek.eu/new/stream.php?ch=CS+Mystery | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| CTV (中視) Ⓨ | https://www.youtube.com/c/twctvnews/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Curro Jimenez | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66840707cd6f1d3940941153/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CVM (Jamaica) | http://1tv41.icu:8080/5ZCJFs/416986/66371 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dajto | https://sktv.mxnticek.eu/new/stream.php?ch=Dajto | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Deportes13 Ⓖ | https://redirector.rudo.video/hls-video/ey6283je82983je9823je8jowowiekldk9838274/13d/13d.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DeporTV | https://5fb24b460df87.streamlock.net/live-cont.ar/deportv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DION | https://www.youtube.com/@diontileorash/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney TV | https://wer.hopslan.com/disneyX/index.m3u8 | HTTP 441 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| dk4 | http://212.10.107.47:9981/stream/channelid/1254619829?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| dlaCiebie.tv (1080p) | https://6034e09794f07.streamlock.net/tv/dlaCiebieTv/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Doma | https://sktv.mxnticek.eu/new/stream.php?ch=Doma | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DR 2 | http://212.10.107.47:9981/stream/channelid/20794524?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DR Ramasjang | http://212.10.107.47:9981/stream/channelid/1571785928?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| è Tv Umbria | https://live.ipstream.it/etvumbria/etvumbria.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Echos du Monde | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-685f1784a7111a932d28f1aa/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-618ab2f275913b296fbe56dd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-618ab2f275913b296fbe56dd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-618ab2f275913b296fbe56dd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| El Destape Ⓨ | https://www.youtube.com/c/eldestapetv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Emoción Atres | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-65f0df2a926fdb0e3f8d68b6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Encuentro Ⓨ Ⓖ | https://www.youtube.com/user/encuentro/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Energy (1080p) | https://ncdn.telewebion.ir/baenergy/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Entella Tv | https://5f22d76e220e1.streamlock.net:443/EntellaTV/EntellaTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ErdélyTV Ⓨ | https://www.youtube.com/channel/UCS5t4xWMT6lIZ9tcPROUd5A/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ERi-TV 1 (576p) | https://jmc-live.ercdn.net/eritreatv/eritreatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ERT 2 Ⓖ | https://ert-live.siliconweb.com/bpk-tv/ERT2/default/index.mpd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FailArmy | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5f170d62b898490041b4936e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FDF | https://mdslivehls-i.akamaihd.net/hls/live/571650/fdf/bitrate_1.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Binge Watch | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-65e9d0ad8fe4ef7053c3c871/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Sci-Fi | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-65e9d0ad8fe4ef7053c3c872/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Série Populaire | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-65e9d0ad8fe4ef7053c3c870/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| France Inter Ⓨ | https://www.youtube.com/c/FranceInter/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Frii | https://live-fi.tvkaista.net/frii/live.m3u8?hd=true | quarantined: playlist only, empty segment (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Frikanalen (720p) | https://frikanalen.no/stream/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Futura | http://168.197.104.22/FUTURA/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FX | https://tvh.cyn.cz/stream/channelid/560930701?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galmudug TV Ⓨ | https://www.youtube.com/channel/UCaEZkCJVKUoQNK42y-bC2Uw/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Garuda TV (1080p) | https://hgmtv.com:19360/garudatvlivestreaming/garudatvlivestreaming.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Gazi TV | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/gazibdz.stream/live-orgin/gazibdz.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Global Televisión | http://45.173.72.12:8002/GLOBALTV/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GS Channel | https://rst.saiuzwebnetwork.it:8081/retereggio/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hegyvidék TV (Buda TV) | http://budatv.streaming.aiproduction.hu/playlist.m3u | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hero | https://live-fi.tvkaista.net/hero/live.m3u8?hd=true | HTTP 404 | open |
| HLAJ-DTV (352p) [Not 24/7] | https://wowza.jejumbc.com/live/tv_jejumbc/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Horn Cable TV Ⓨ | https://www.youtube.com/@HornCableTV1/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HR Ⓖ | https://hrhlsde.akamaized.net/hls/live/2024526/hrhlsde/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HRT 1 Ⓖ | https://bpcdnmanprod.nexttv.ht.hr/bpk-tv/HRT1/default/index.mpd | HTTP 404 | open |
| HRT 2 (720p) | https://webtvstream.bhtelecom.ba/hrt2.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HRT 3 | https://webtvstream.bhtelecom.ba/hls9/hrt3_1200.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (variant HTTP 403). |
| HRT 4 Ⓨ | https://www.youtube.com/@HRT_vijesti/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IB3 Global Ⓨ | https://www.youtube.com/c/ib3/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| iCC+ | https://icchls.wns.live/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| iFilm | https://live.presstv.co.uk/hls/ifilmfa.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Ifilm Farsi | https://lenz.splus.ir/PLTV/88888888/224/3221226842/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Imperial TV (720p) | https://tv.centaurychile.com/imperial/streams/EnCyCiwNLsqEQ2kv2852222720686498.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Домашний International | https://cdn4.skygo.mn/live/disk1/Domashni/HLSv3-FTA/Domashni.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| iON TV UK | https://app.ncare.live/live-orgin/iontvuk.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Aflak (Lorestan) | https://lenz.splus.ir/PLTV/88888888/224/3221226675/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Amoozesh | https://lenz.splus.ir/PLTV/88888888/224/3221226151/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Baran | https://lenz.splus.ir/PLTV/88888888/224/3221226902/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Fars | https://lenz.splus.ir/PLTV/88888888/224/3221226701/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Ghazvin | https://lenz.splus.ir/PLTV/88888888/224/3221226888/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Isfahan | https://lenz.splus.ir/PLTV/88888888/224/3221226652/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Kerman | https://lenz.splus.ir/PLTV/88888888/224/3221226856/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Kurdistan | https://lenz.splus.ir/PLTV/88888888/224/3221226647/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Mostanad | https://lenz.splus.ir/PLTV/88888888/224/3221226901/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Namayesh | https://lenz.splus.ir/PLTV/88888888/224/3221226148/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Nasim | https://lenz.splus.ir/PLTV/88888888/224/3221226653/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Ofogh | https://lenz.splus.ir/PLTV/88888888/224/3221226143/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Omid | https://lenz.splus.ir/PLTV/88888888/224/3221226159/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Sahand | https://lenz.splus.ir/PLTV/88888888/224/3221226423/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Salamat | https://lenz.splus.ir/PLTV/88888888/224/3221226152/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Sepehr | https://lenz.splus.ir/PLTV/88888888/224/3221226161/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Tabarestan (Mazandaran) | https://lenz.splus.ir/PLTV/88888888/224/3221226786/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Tamasha | https://lenz.splus.ir/PLTV/88888888/224/3221226879/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Tehran | https://lenz.splus.ir/PLTV/88888888/224/3221226141/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB TV4 | https://lenz.splus.ir/PLTV/88888888/224/3221226140/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB Varzesh (Backup) | https://lenz.splus.ir/PLTV/88888888/224/3221226845/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| IRIB West Azarbayjan | https://lenz.splus.ir/PLTV/88888888/224/3221226800/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Italia 7 | https://5f11919dca3bd.streamlock.net/italia7/italia7/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Italia 8 Prestige | https://5f22d76e220e1.streamlock.net/italia8prestige/italia8prestige/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Italia Channel | https://stream1.aswifi.it/italiachannel/stream/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JBN TV | https://viewhn.com/jbn_live/enlace/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JEI TV | https://live-th10.myjktv.com/watch/live.m3u8?video=jei_jenung_540&sid=0U5gGVD8MUVHzIdG1JINTEXBzFPw1TS9XkiLqQM0&secret=%5Bredacted%5D&time=1771648766 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Jim | https://live-fi.tvkaista.net/jim/live.m3u8?hd=true | HTTP 404 | open |
| JNN (Jamaica) | http://1tv41.icu:8080/5ZCJFs/416986/99566 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jogja TV (720p) [Not 24/7] | https://stream.jogjatv.co.id/jtvlive/stream/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JOJ | https://sktv.mxnticek.eu/new/stream.php?ch=JOJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JOJ 24 | https://sktv.mxnticek.eu/new/stream.php?ch=JOJ+24 | HTTP 404 | dropped — Dropped: candidate failed deep probe (html page, not a stream). |
| JOJ Family | http://tvh.cyn.cz/stream/channelid/1693764695?profile=pass | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| JOJ Plus | https://sktv.mxnticek.eu/new/stream.php?ch=JOJ+Plus | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| JOJG-DTV | https://tv-stream-test.daydreamer-json.cc/fe8bf835820fb530467f75a9cb761504/hevc/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Jojko | https://sktv.mxnticek.eu/new/stream.php?ch=Jojko | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JTV TV | https://61ff3340258d2.streamlock.net/jtv_live/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Kalu TV (1080p) | https://tv.kaludecolombia.com/memfs/d71c0104-4752-4690-bdbf-19aa849da6c4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 10 Norge Ⓨ | https://www.youtube.com/c/Kanal10Norge/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 4 | http://212.10.107.47:9981/stream/channelid/1168159331?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal 5 | http://212.10.107.47:9981/stream/channelid/1116223553?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kanal Hovedstaden (720p) [Not 24/7] | http://khkbh.dk:8080/hls/livestream/index.m3u8 | quarantined: dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Kanali 7 Ⓢ | https://fe.tring.al/delta/105/out/u/1200_1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kantipur TV | https://ktvhdsg.ekantipur.com:8443/high_quality_85840165/hd/kantipurtv/hd_1080/chunks.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Karibena | https://iptv-pe-x-7-g3s-video.egostreaming.pe/karibenatv_685a-pe-a5676-584412/index.fmp4.m3u8 | HTTP 404 | open |
| KBS 1TV | http://mytv.dothome.co.kr/ch/public/1.php | html page, not a stream | dropped — Dropped: candidate failed deep probe (HTTP 403 (auth or geo-block)). |
| KBS Korea Ⓨ | https://www.youtube.com/c/kbsworldtv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KBS World Ⓨ | https://www.youtube.com/@kbsworldtv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KGS TV Ⓨ | https://www.youtube.com/channel/UCiaAZAG_vm6cx3znkIqYErQ/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KNR1 Ⓨ Ⓖ | https://www.youtube.com/@KNRgreenland/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KNR2 Ⓨ | https://www.youtube.com/@nutaarsiassat/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Komlos TV (1080p) [Not 24/7] | https://stream.streaming4u.hu/KomlosTV/tracks-v1a1/mono.m3u8 | HTTP 404 | open |
| KRC TV | https://channels.ad-ug.com/live/ch03/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Krimi | https://sktv.mxnticek.eu/new/stream.php?ch=Krimi | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| La 1 (Canarias) | https://rtvelivestream.rtve.es/rtvesec/can/la1_can_main_dvr.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La 1 (Catalunya) | https://rtvelivestream.rtve.es/rtvesec/cat/la1_cat_main_dvr.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| La Exitosa TV Riberalta (720p) | https://ares.disfrutaenlared.com:1936/exitosa/exitosa/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| La Otra | https://laotra-1-23-secure2.akamaized.net/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| La Trois | http://145.239.5.177/330/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Latina Televisión | http://45.173.72.12:8002/LATINA/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Liv | https://live-fi.tvkaista.net/liv/live.m3u8?hd=true | HTTP 404 | open |
| LN+ Ⓨ | https://www.youtube.com/c/LaNacionMas/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lokal-TV Uddevalla / Fyrbodal-TV Ⓨ | https://www.youtube.com/@LtvuSeTube/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Los asesinatos de Midsomer | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-67f82cc411e2a0ebf4b022d8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Love in Venice | https://59d7d6f47d7fc.streamlock.net/loveinvenice/loveinvenice.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lucania Tv | https://cdn15.streamshow.it/cloud-lucaniatv/lucaniatv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net | https://m3ufilter.media4u.top/live/media4u/media4u/1765.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| M»Net Info | http://ares.mnet.mk/hls/mnet-info.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ma Sorcière Bien-Aimée | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-6adf9051cb8d426c748aed35/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mad Ⓨ | https://www.youtube.com/c/madtvgreece/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-636abc6d4cbc0319a0bd49c0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Markíza International | http://tvh.cyn.cz/stream/channelid/1250511667?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Markíza TN Live | https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza+TN+Live | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Masha and the Bear | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-69a529f77c245b3390e8a4de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Masha and the Bear | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-69a529f77c245b3390e8a4de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Masha y el Oso | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-69a526053eb39481c7edd563/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Matrix Tv | https://5f22d76e220e1.streamlock.net/GrandeItalia/GrandeItalia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mayday: Catastrophe Aérienne | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-693caec5e2cae3f1bc73ae28/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MBC TV Ⓨ | https://www.youtube.com/c/mbctvlive/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MDF.1 (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/mdf1_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Mediterranea Tv | https://stream10.xdevel.com/video1s975675-1403/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Medjugorje Tv Puglia | https://diretta.arcapuglia.it:8080/live/medjugorietv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Merli | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-68645a8619cc2e163e38d161/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Milenio Television | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-65b16e7b115f5ad5450cfdac/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mimusica Popular | http://190.60.32.178:8178/play/a07e/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mindanow Network (1080p) | https://cdn.vegasplus.us/vegas/mmn01/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Minformo Tv | https://5db313b643fd8.streamlock.net:443/MinformoTV/MinformoTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MM Somali TV Ⓨ | https://www.youtube.com/@mmsomalitv/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mongol TV Ⓨ | https://www.youtube.com/c/MONGOLTVnow/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MotorTrend | http://93.49.98.215:55555/Motor%20Trend | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-695d5d279caacd2e64b7a00c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-695d5c1d6e5de3b17595a267/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mtavari Arkhi | https://bozztv.com/36bay2/mtavariarxi/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-656237c55dbccec83a87b649/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-656237c55dbccec83a87b649/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Muz TV Ⓨ | https://www.youtube.com/channel/UCgHYcHd2SuX0ees5q0OWicQ/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MVM NoticiasⓈ | http://dcunilive21-lh.akamaihd.net/i/dclive_1@59479/index_1_av-p.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NASA TV Media | https://ntv2.akamaized.net/hls/live/2013923/NASA-NTV2-HLS/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NewsWorld | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66bfb2e6144c201b8b61c10f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66bfb2e6144c201b8b61c10f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NewsWorld | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-66bfb2e6144c201b8b61c10f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NHK G | https://aria.5x0.org/channeldead.mp4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NHK General TV JOJG-DTV (1080i) | https://tv-stream-test.daydreamer-json.cc/fe8bf835820fb530467f75a9cb761504/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Nova International | http://tvh.cyn.cz/stream/channelid/1406456571?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NOVA Krimi | http://90.178.86.156?ticket=744F49B3383C1A57FCA6E6FA376DEA714FC5D1AF&profile=pass | invalid URL | dropped — Dropped: candidate failed deep probe (InvalidURL). |
| Novelas de Siempre | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-691536d338cb396cc8e5b40a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Novoe televidenie (720p) | https://live.zhanafm.kz:8181/memfs/fd715789-382f-4ec6-b4ba-d8e2fde59c7b.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTV Europe | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTV Kenya Ⓨ | https://www.youtube.com/c/NTVKenyaOnline/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nuova Tv 2 | https://nuovatv.net:8443/tv2/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| OBS TV | https://allanf181.github.io/adaptive-streams/streams/kr/OBSGyeonginTV.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Oireachtas TV Committee Room 1 | https://cr1.oireachtas.ie/hls.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Oireachtas TV Committee Room 2 | https://cr2.oireachtas.ie/hls.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Oireachtas TV Committee Room 3 | https://cr3.oireachtas.ie/hls.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Oireachtas TV Committee Room 4 | https://cr4.oireachtas.ie/hls.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| OK Dessau (1080p) [Not 24/7] | http://58bd5b7a98e04.streamlock.net/medienasa-live/ok-dessau_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| OK Magdeburg (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/ok-magdeburg_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| OK Merseburg-Querfurt (1080p) [Not 24/7] | http://58bd5b7a98e04.streamlock.net/medienasa-live/ok-merseburg_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| OK Salzwedel (1080p) [Not 24/7] | http://58bd5b7a98e04.streamlock.net/medienasa-live/ok-salzwedel_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| OK Stendal (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/ok-stendal_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Öppna Kanalen Skövde | https://edg01-prd-de-ixn.solidtango.com/edge/_c6697zkv_/c6697zkv/manifest.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ora Tv | https://5db313b643fd8.streamlock.net/OraTv/OraTv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Oviedo TV | https://video.wilohosting.com:19360/oviedotv/oviedotv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pakapaka Ⓨ Ⓖ | https://www.youtube.com/user/CanalPakapaka/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Palestinian Satellite Channel | http://149.100.11.252:8000/play/a012/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamenti TAB közvetítés | https://tab.parlament.hu:446/edgelive/smil:mkogytab.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Pitufo TV | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-639ba57d3f4612cc150a5723/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Planeta Channel [Not 24/7] | https://vs20.live.opencaster.com/planetachannel_089eff6d/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Platos Sucios | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-68645c1f1a2f321847ec0391/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Platos Sucios | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-68645c1f1a2f321847ec0391/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| South Park: Kenny Collection | https://jmp2.uk/plu-65df47f428730900089f83ac.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| South Park: Cartman Collection | https://jmp2.uk/plu-65df4934f7f0af0008c32545.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Polsat Games | https://tvh.cyn.cz/stream/channelid/525809616?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pontos | https://www.youtube.com/@PontosTV/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pop Tv | https://stream1.aswifi.it/poptelevision/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PTS (公視主頻) Ⓨ | https://www.youtube.com/channel/UCXgIO9jJVsX5_2ideiSkfvA/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PTS Taigi (公視台語台) Ⓨ Ⓖ | https://www.youtube.com/watch?v=6KlRR_DGhmI | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Public Sénat | https://www.publicsenat.fr/direct | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PUNKTum Fernsehen (1080p) [Not 24/7] | http://58bd5b7a98e04.streamlock.net/medienasa-live/punktum_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Qello Concerts | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-62d7f68fb19cbf65dc7bef7c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Qello Concerts | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-62d7f68fb19cbf65dc7bef7c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| QPVN | https://qpvn.vn/live/qpvn/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| QTV Gambia (720p) [Not 24/7] | https://player.qtv.gm/hls/live.stream.m3u8 | HTTP 404 | open |
| Raat Din | https://playontv.online/raatdinbangla/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-5f90ebc726350a002d40b136/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-5f90ebc726350a002d40b136/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5f90ebc726350a002d40b136/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RAN1 (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/ran1_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RBC Ⓨ | https://www.youtube.com/watch?v=oUdd3CsxYaE | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RBW (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/rbw_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RCG 3 Saltillo | http://wowzacontrol.com:1936/stream56/stream56/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Más | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-685c78a77223639b1ac098a1/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Noticias | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-67e6979de1de65be88aeb39f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RCN Noticias | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-67e6979de1de65be88aeb39f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RDE Tv | https://rst2.saiuzwebnetwork.it:8081/rdetrieste/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Real TV Ⓨ | https://www.youtube.com/channel/UCjpoTfA8TXO6QfAWiAB67eA/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rei Tv | https://5f22d76e220e1.streamlock.net/reitv/reitv/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Rejo TV Ⓨ | https://www.youtube.com/channel/UCf_ntY4qKz0jFV2dRTWselQ/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Reshet 13 | https://d2xg1g9o5vns8m.cloudfront.net/out/v1/0855d703f7d5436fae6a9c7ce8ca5075/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Resurrection TV (720p) | https://1681360479.rsc.cdn77.org/1681360479/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rete Veneta | http://wms.shared.streamshow.it/reteveneta/reteveneta/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Retro vision TV (720p) [Not 24/7] | https://5790d294af2dc.streamlock.net/retrovision/retrovision/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| RETV (Jamaica) | http://1tv41.icu:8080/5ZCJFs/416986/21094 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RFH | https://h056.video-stream-hosting.de/medienasa-live/_definst_/mp4:RFH_high/index.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTC Quarta Rete | https://msh0232.stream.seeweb.it/live/stream00.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| RTC Television (1080p) | https://scl.edge.grupoz.cl/rtcstreaming/live/playlist.m3u8 | HTTP 404 | open |
| RTL | https://stream.rtl.lu/data/live/tele/channel1/playlist.m3u8 | quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTL Tele Letzebuerg (1080p) | https://live-edge.rtl.lu/channel1/smil:channel1/playlist.m3u8 | quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTL TVI | https://tvi-live-hls.akamaized.net/hls/live/2038650/TVI-Live-HLS/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTL ZWEE | https://stream.rtl.lu/data/live/tele/channel2/playlist.m3u8 | quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTP3 | https://streaming-live.rtp.pt/livetvhlsDVR/rtpnHDdvr.smil/playlist.m3u8?DVR= | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTRS plus (576p) [Not 24/7] | https://pluslive.rtrs.tv/plus/plus/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTRS TV (576p) [Not 24/7] | https://uzivo.rtrs.tv/tv/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTVA | https://github.com/aria-channel-unavailable-final.mp4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Ana y los 7 | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66841fb8702b9db9f817725a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Comedia | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66843849a017b7e51aeb28d7/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Crimen | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66840a26cd6f1d3940941155/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Familia | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66843672a017b7e51aeb28d5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Familia | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66840486cd6f1d3940941151/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Romance | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66842f38cd6f1d394094115d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rustavi 2 | http://nue01-edge01.itdc.ge/rustavi2hqnew/mpegts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sahan TV Ⓨ | https://www.youtube.com/channel/UCGn3y_geehf1ZgAlwtbNt2w/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Samiaki TV (540p) [Not 24/7] | http://live.cast-control.eu:1935/samiaki/samiaki/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| San Marino RTV (720p) | https://d2hrvno5bw6tg2.cloudfront.net/smrtv-ch01/smil:ch-01.smil/chunklist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Sangre Fría | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66842aa2cd6f1d3940941159/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sangre Fría | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66842aa2cd6f1d3940941159/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SAT.1 | http://90.183.52.46:4000/play/a03g/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| SBT | http://190.83.85.68/sbt/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SCHLAGER DELUXE | https://sdn-global-live-streaming-packager-cache.3qsdn.com/26658/26658_264_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SciFi | http://vipxtv.net/live/tky8080tky/xiptv8899/403336.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| See | http://212.10.107.47:9981/stream/channelid/1443435740?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Servus TV Ⓖ | https://rbmn-live.akamaized.net/hls/live/2002825/geoSTVATweb/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Sesta Rete | https://stream10.xdevel.com/video0s977089-1792/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shabelle TV Ⓨ | https://www.youtube.com/channel/UCXSorfoPFZbMraJP4XCtDQw/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shark Tank | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6922366b50fe592fd6d5b7ec/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Show Plus | https://glb.bozztv.com/glb/ssh101/showplus/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sicilia Tv | https://stream9.xdevel.com/video0s976441-1226/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sjonvarp Simans | https://m3ufilter.media4u.top/live/media4u/media4u/25229.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-5f12332eeca6a20040b328e5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-5f12332eeca6a20040b328e5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5f12332eeca6a20040b328e5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Šlágr Muzika Ⓢ | https://stream-33.mazana.tv/slagr2.m3u | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Šlágr Originál Ⓢ | https://stream-6.mazana.tv/slagr.m3u | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Smash | http://line.iptvhunt.com:80/play/live.php?mac=00%3A1A%3A79%3A53%3A70%3A7D&stream=450730&extension=ts&play_token=zG1pZ4KihJ | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| Smurf TV | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-639b8d803f4612cc150a5721/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Smurf TV | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-639b8d803f4612cc150a5721/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Soap | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-695d48094ba349f255911f92/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sobrévivi | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6a109c56b05301ef36a6a8e4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Somaliland National TV Ⓨ | https://www.youtube.com/c/SLNTVLIVESTREAM/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Soona TV | https://vs20.live.opencaster.com/soonatv_a1a564a9/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Soundcity TV Ⓨ | https://www.youtube.com/channel/UCGuIbAVY4_O-KOQmLkU0IKQ/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Spark TV Luz y Amor | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6623c03b28a167c6e5b3079a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SPC Canal 15 (1080p) | https://183.giatvcdn.com/giatv/giatv-1762252013SPC/1762252013SPC/playlist.m3u8 | HTTP 404 | open |
| SPORTSMAX 2 (Any Caribbean Country) | http://1tv41.icu:8080/5ZCJFs/416986/119471 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ST Europe Channel | https://5f22d76e220e1.streamlock.net/steuropetv/steuropetv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Star Channel | https://live-fi.tvkaista.net/star-channel/live.m3u8?hd=true | HTTP 404 | open |
| Star Channel Finland | https://live-fi.tvkaista.net/star-channel/live.m3u8?src=freetv | HTTP 404 | open |
| Star TV | https://cdn4.skygo.mn/live/disk1/Star/HLSv3-FTA/Star.m3u8 | HTTP 404 | open |
| Starke Frauen | https://mainstreamstarkefrauen-rakuten.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| STVR :24 | https://sktv.mxnticek.eu/new/stream.php?ch=STVR+%3A24 | html page, not a stream | restored — Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| Sundom TV Ⓨ | https://www.youtube.com/@SundomTV/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SuperTV | https://live.probaj.net/live/mirtv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TaiwanPlus Ⓨ | https://www.youtube.com/watch?v=dZp87qnWelE | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tastemade en Español | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-65cd316a40ab06259e8168a0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele 1 (1080p) | https://tele1-live.ercdn.net/tele1/tele1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Acras | https://5db313b643fd8.streamlock.net/teleacras/teleacras/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Tele Dajabon TV (720p) [Not 24/7] | https://5790d294af2dc.streamlock.net/dajabon/dajabon/playlist.m3u8 | HTTP 404 | open |
| Tele Lacco Ameno | https://rst2.saiuzwebnetwork.it:8081/laccoamenotv/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele MB | https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/d14f1e64/index.m3u8 | HTTP 404 | open |
| Tele Mocoa Canal 10 (720p) | https://live.amelbatv.co:81/telemocoalive/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Occidente | https://stream9.xdevel.com/video0s976532-1292/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pavia | http://wms.shared.streamshow.it:1935/telepavia/telepavia/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pordenone | https://video.wifi4all.it/telepn/telepn.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Quattro Trieste | http://wms.shared.streamshow.it/telequattro/telequattro/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Sirio | https://www.telesirio.it/live/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Stabia / Gigli TV | https://stream3.aswifi.it/giglitv/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Sud Puglia | https://64b16f23efbee.streamlock.net/telesud/telesud/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto | https://600f07e114306.streamlock.net/TT_TELETUTTO/smil:TT.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto 2 | https://600f07e114306.streamlock.net/TT2_TELETUTTO/livestream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Tutto 24 | https://600f07e114306.streamlock.net/TT24_TELETUTTO/livestream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Venezia | https://59d7d6f47d7fc.streamlock.net/televenezia/televenezia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Video Agrigento (T.V.A.) | https://59d7d6f47d7fc.streamlock.net/tva/tva/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele8 Tv | https://57068da1deb21.streamlock.net/teletv8/teletv8/playlist.m3u8 | HTTP 404 | open |
| TeleAmbiente | https://5f22d76e220e1.streamlock.net/teleambiente2024/teleambiente2024/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telebolivar (720p) | https://tvstreaming.albpo.com/memfs/18dd99fc-d98e-41ad-b5e8-03f2d7f98bdb.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Telecampione | https://5f22d76e220e1.streamlock.net/telecampione/telecampione/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telecinco (240p) | https://videohd.live:19360/8016/8016.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleDom | https://iam-profi.ru/hls-live/livepkgr/_definst_/liveevent/td720.m3u8 | quarantined: playlist only, HTTP 304 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Teleiblea | https://64b16f23efbee.streamlock.net/teleiblea/teleiblea/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telejato | https://telejato.liberotratto.com/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telemadrid | https://telemadrid-23-secure2.akamaized.net/master.m3u8 | HTTP 400 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| TeleRadioStereo Ⓣ | https://www.twitch.tv/teleradiostereo | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRegione | https://streaming.softwarecreation.it/TR118/TR118/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRegione Live | https://5f22d76e220e1.streamlock.net/galluralive/galluralive/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleRent 7Gold | https://router.xdevel.com/video0s86-21/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telereporter | https://5f22d76e220e1.streamlock.net/telereporter/telereporter/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Teleroma 56 Ⓣ | https://www.twitch.tv/teleroma_56 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telesambre (504p) | https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/2f00284b/index.m3u8 | HTTP 404 | open |
| Telesud Trapani (720p) [Not 24/7] | http://5cbd3bc28341f.streamlock.net:1935/telesud/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Teleuniverso (480p) [Not 24/7] | https://canalesdominicanos.live/s.php?c=029&f=stream.m3u8 | HTTP 424 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Televisión Pública Ⓨ | https://www.youtube.com/user/TVPublicaArgentina/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Televizija Republike Srpske (RTRS) | https://parh.rtrs.tv/tv/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Telewizja Relax (1080p) | https://srv1.streamingo.pl/memfs/be50f17e-6579-4bdf-86b1-31207aec85b8.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TG4 +1 | https://theariatv.github.io/channel.mp4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Thessalia | https://www.youtube.com/c/thessaliatv1/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Time Television | https://app.ncare.live/live-orgin/timetvusa.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TN Todo Noticias Ⓨ | https://www.youtube.com/c/todonoticias/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tooncast | http://162.207.11.109:9981/stream/channelid/146144282?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tooniverse | https://live-th10.myjktv.com/watch/live.m3u8?video=tooniverse_540&sid=1UJHEirDzlX6b0U2JY7vH7DGkPolJyz1eb9pjKwU&secret=%5Bredacted%5D&time=1771648662 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| TRG Media | https://www.trgmedia.it/hls/livestreamHD.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRM h24 Ⓨ | https://www.youtube.com/user/trmh24/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRT EBA Ilkokul | https://tv-e-okul00.medya.trt.com.tr/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TRT EBA Lise | https://tv-e-okul02.medya.trt.com.tr/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TTV Main Channel (臺灣電視台) Ⓨ Ⓖ | https://www.youtube.com/watch?v=uDqQo8a7Xmk | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 10 San Juan (720p) [Not 24/7] | https://59d39900ebfb8.streamlock.net/tv10sanjuan/tv10sanjuan/playlist.m3u8 | HTTP 404 | open |
| Tv 12 | https://59d7d6f47d7fc.streamlock.net/tv12/tv12/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Nord | http://grevsen.dk/live/catchuptv/catchuptv/14.m3u8 | quarantined: playlist only, dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Øst | http://grevsen.dk/live/catchuptv/catchuptv/16.m3u8 | quarantined: playlist only, dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2/Østjylland | http://grevsen.dk/live/catchuptv/catchuptv/17.m3u8 | quarantined: playlist only, dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 2020 Ⓨ | https://www.youtube.com/@TV2020KIBRIS/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV 24 (720p) | https://turkmedya-live.ercdn.net/tv24/tv24.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Cosmos (720p) | https://videoserver.tmcreativos.com:19360/tvcosmos/tvcosmos.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Eger (1080p) | http://stream.tveger.hu:8010/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Lux | https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/764748cd/index.m3u8 | HTTP 404 | open |
| TV/Midt-Vest | http://grevsen.dk/live/catchuptv/catchuptv/13.m3u8 | quarantined: playlist only, dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Mu (720p) [Not 24/7] | https://e.siar.us/live/tvmu.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Panou (720p) [Not 24/7] | http://tvpanoucom.srfms.com:1935/tvpanoucom/livestream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Pirveli | http://nue01-edge01.itdc.ge/pirvelitv/mpegts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sur Canal 9 (620p) [Not 24/7] | http://tv.ticosmedia.com:1935/TVSUR/TVSUR/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV-U Yamagata (1080i) | https://tv-stream-test.daydreamer-json.cc/stream/1668b5a43560598b385ccf33fd2d5f43/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Yes Italia (720p) | https://stream1.aswifi.it/radioyes/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 | http://212.10.107.47:9981/stream/channelid/688969442?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Charlie | http://212.10.107.47:9981/stream/channelid/491207877?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Echo | http://212.10.107.47:9981/stream/channelid/797996765?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV2 Fri | http://212.10.107.47:9981/stream/channelid/329014965?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 | http://212.10.107.47:9981/stream/channelid/633917802?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Max | http://212.10.107.47:9981/stream/channelid/844841987?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 Plus | http://212.10.107.47:9981/stream/channelid/560194473?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5 | https://live-fi.tvkaista.net/tv5/live.m3u8?hd=true | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TV5 Finland | https://live-fi.tvkaista.net/tv5/live.m3u8?src=freetv | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TV7+ | https://tv7plus.com/hls/tv7_site.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVD 13 | https://sincerecloud.stream/loadbalancer/secure/bVA9EtcKMn-6YPw2gR7YdA/1734988540/hPtgrdyt.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVE Internacional Europe-Asia | https://rtvelivestream-rtveplayplus.rtve.es/rtvesec/int/tvei_eu_main_dvr_1080.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tvm Palermo | https://5db313b643fd8.streamlock.net/tvmpa/tvmpa/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVN | https://tvh.cyn.cz/stream/channelid/1616667038?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| tvN Show | https://live-th10.myjktv.com/watch/live.m3u8?video=xtm_540&sid=PFAIITxvW0TtUOE7GDqh12d5WYdLdrMlPprSkxzy&secret=%5Bredacted%5D&time=1771650213 | quarantined: variant HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| TVP Dokument | https://tvh.cyn.cz/stream/channelid/1984451512?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVP HD | https://tvh.cyn.cz/stream/channelid/21392183?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tweede Kamer: Klompezaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/klompezaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Un Village Francais | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-69a519497c245b3390e8a4d4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-67f45ef989089d917e1b1634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-67f45ef989089d917e1b1634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-67f45ef989089d917e1b1634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unifranz | https://live.enhdtv.com:8081/8192/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Uno Tv | https://stream1.aswifi.it/unotv/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Urbana Tevé | https://www.youtube.com/channel/UCTnbbQUGmWEKeCq9wWoyN0g/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Urola Telebista (416p) | https://5940924978228.streamlock.net/j_Directo2/mp4:j_Directo2/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Vale TV (480p) [Not 24/7] | https://59d39900ebfb8.streamlock.net/valetv_480/valetv_480/playlist.m3u8 | HTTP 404 | open |
| Vasarhelyi Televizio (576p) | https://stream.vasarhelyitelevizio.hu/stream/stream.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Västmanlands TV | https://edg01-prd-se-dcs.solidtango.com/edge/lo9yf4l5/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VB33 | https://live.ipstream.it/vb33/vb33.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Viaplay TV | https://live-fi.tvkaista.net/viaplay-tv/live.m3u8?hd=true | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Video Nola | https://videonola.aswifi.it/videonolaabr/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Video Star Tv Sicilia | https://stream9.xdevel.com/video0s976556-1321/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vidusdaugavas Televizija (576p) | https://straume.vdtv.lv/vdtv2/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VinTV | http://vipxtv.net/live/tky8080tky/xiptv8899/403315.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Virgin Media 1 | https://live-virginmedia.simplestreamcdn.com/s3/rewrite/virgin_one/index.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Virgin Media 2 | https://live-virginmedia.simplestreamcdn.com/s3/rewrite/virgin_two/index.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Virgin Media 3 | https://live-virginmedia.simplestreamcdn.com/s3/rewrite/virgin_three/index.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Virgin Media 4 | https://live-virginmedia.simplestreamcdn.com/s3/rewrite/virgin_four/index.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Vuemme Tv | https://5db313b643fd8.streamlock.net/Vuemme/Vuemme/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wanasah | https://shd-gcp-live.edgenextcdn.net/live/bitmovin-wanasah/13e82ea6232fa647c43b26e8a41f173d/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wau | https://sktv.mxnticek.eu/new/stream.php?ch=Wau | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WDR Fernsehen Aachen (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018019-b/wdrlz_aachen/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Bielefeld (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018026-b/wdrlz_bielefeld/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Bonn (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018021-b/wdrlz_bonn/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Duisburg (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018024-b/wdrlz_duisburg/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Dusseldorf (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018023-b/wdrlz_duesseldorf/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Essen (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018027-b/wdrlz_essen/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Munster (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018025-b/wdrlz_muensterland/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Siegen (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018020-b/wdrlz_siegen/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Wuppertal (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018028-b/wdrlz_wuppertal/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| wedo amor | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-66ea196ac24d95b51b7cd18b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| wedo amor | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-66ea196ac24d95b51b7cd18b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Amor Piel Salvaje | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6880001d015fe7e375a1a0a8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Amor Piel Salvaje | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6880001d015fe7e375a1a0a8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Western Bound Español | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-693ebd85e2cae3f1bc73ae43/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wineman | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-68645f7c1a2f321847ec0393/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wineman | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-68645f7c1a2f321847ec0393/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WLTV | https://5db313b643fd8.streamlock.net/WLTV/WLTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wör TV Ⓨ | https://www.youtube.com/@wor-tvr.f.4461/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WOWOWライブ | [NO PUBLIC STREAM] | invalid URL | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xəzər Xəbər | https://www.xezerxeber.az/stream/index.m3u8 | HTTP 410 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xezer TV | https://raw.githubusercontent.com/UzunMuhalefet/streams/main/myvideo-az/xezer-tv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-621670feab2095ca85353ad4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-621670feab2095ca85353ad4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-621670feab2095ca85353ad4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ya Que La Vérité La Chaine | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-63ae3c6c6d1144b79ce12224/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Yle Teema & Fam | https://live-fi.tvkaista.net/yle-teema-fem/live.m3u8?hd=true | HTTP 404 | open |
| Yvii Tv | https://stream.wired-shop.com/hls/yviitv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Z Nation | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-6760d828ba503b54def4afd2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Zagros TV | https://5a3ed7a72ed4b.streamlock.net/zagrostv/SMIL:myStream.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Zona Investigación | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-65f0dbeb046e6131ecc31843/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Aspire | https://gpuserver3.tier1streams.com/ASPIRE/index.m3u8 | HTTP 404 | working — Deep probe played HLS segments; ready to restore and publish. |
| BET West | http://40.160.24.52/BET_WEST/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Blues TV | https://2-fss-2.streamhoster.com/pl_138/205510-3094608-1/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| CAN TV19 (1080p) | https://cantv.streamguys1.com/cantv/cantv19hls/playlist.m3u8 | HTTP 404 | open |
| CAN TV21 (1080p) | https://cantv.streamguys1.com/cantv/cantv21hls/playlist.m3u8 | HTTP 404 | open |
| CAN TV27 (1080p) | https://cantv.streamguys1.com/cantv/cantv27hls/playlist.m3u8 | HTTP 404 | open |
| CAN TV36 (1080p) | https://cantv.streamguys1.com/cantv/cantv36hls/playlist.m3u8 | HTTP 404 | open |
| Extrema TV (United States) (720p) | http://livestreamcdn.net:1935/ExtremaTV/ExtremaTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FETV | http://40.160.24.52/FETV/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fort Lauderdale FLTV (Fort Lauderdale FL) (720p) | https://cdn3.wowza.com/5/cFh0V0QwUVc4SDl2/fortlauderdale/G1118_002/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galavision West (720p) | http://200.115.120.1:8000/play/ca128/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lakewood Channel 8 (720p) | https://live8fd.lakewood.org/live-2/live/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Little Guyana TV (1080p) | https://video1.getstreamhosting.com:1936/8122/8122/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Littleton 8 TV (1080p) | https://ch8.littletongov.org/live-2/live/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MGM+ | http://40.160.24.52/EPIX/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| MGM+ Drive In | http://40.160.24.52/EPIX_DRIVE-IN/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mohabat TV (540p) | https://5acf9f9415a10.streamlock.net/live_transcoder/ngrp:mohabat.stream_all/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| MSG | http://23.237.104.106:8080/USA_MSG/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NAT TV (1080p) | https://livefta.malimarcdn.com/ftaedge00/nat.sdp/playlist.m3u8 | HTTP 404 | open |
| NBCU Telemundo North East | https://nbcu-telemundonortheast-firetv.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NBCU Telemundo West | https://nbcu-telemundowest-firetv.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NCTV79 (1080p) | https://livestream.telvue.com/nctv791/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NESC | http://23.237.104.106:8080/USA_NESN/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NewsNet (720p) [Not 24/7] | https://2-fss-2.streamhoster.com/pl_138/amlst:201950-1311088/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Orange TV (720p) | http://otv3.ocfl.net:1936/OrangeTV/smil:OrangeTV.smil/playlist.m3u8 | quarantined: playlist only, HTTP 416 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Overcomers TV (720p) | https://glorystartv.live/Overcomers/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Payam-e-Afghan TV (480p) [Not 24/7] | https://g5nl6xx5lpq6-hls-live.5centscdn.com/live1234/2621b29e501b445fabf227b086123b70.sdp/mono.m3u8 | HTTP 404 | open |
| PixL TV (720p) | https://frndlymsl.akamaized.net/hls/live/2006426/pixlmsl/pixlmsl/playlist.m3u8?hdnts=st%3D1606053234~exp%3D3216054041~acl%3D%2A~hmac%3D208d261d9f98d76a5ac30aa2ce51751f88ee50cfc24812b7cbea8b0397489a07 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| RTH-TV1 (1080p) | https://2-fss-2.streamhoster.com/pl_120/amlst:206708-4203440/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Sundance | http://40.160.24.52/SUNDANCE/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TED (1080p) | https://d1b16tvvxk3tnu.cloudfront.net/TED.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Burbank Channel (720p) | https://cdn3.wowza.com/5/djRwZmQvTEJidmZD/burbank/G0240_009/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Land | http://nocable.cc:8080/Darrenshannon76@2.0/Darrenshannon76@2.0/46696 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVSA Public Channel (720p) | https://edge-f.swagit.com/live/sanantoniotx/live-2-a/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UP TV | http://nocable.cc:8080/Darrenshannon76@2.0/Darrenshannon76@2.0/10525 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VBS TV (480p) [Not 24/7] | https://tgn.bozztv.com/vbstvcdn/vbstv/ngrp:vbstv_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Viceland | https://streamer.fibernet-tv.com/VICELAND-1209/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WITN22 (1080p) [Not 24/7] | https://witn.cablecast.tv/live-4/live/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 13 Siam Thai (1080p) | https://live.x2.co.th/live/13livetv-th.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| 30A Lionel Nation | https://30a-tv.com/ln.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 9 Plus News (1080p) | https://stream.ottlive.co.in/9plusnews/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| A News (1080p) | https://raw.githubusercontent.com/yaskar661-lgtm/stream/refs/heads/main/filbox/anewshd.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ABC News | https://abcnews-streams.akamaized.net/hls/live/2023560/abcnewshudson1/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ABC News Albania Ⓣ | https://www.twitch.tv/abcnewsal | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ABC News (AU) Ⓨ | https://www.youtube.com/@abcnewsaustralia/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ACN TV (1080p) | https://cdn.acnlive.net/LiveApp/streams/hold_the_line.m3u8 | quarantined: playlist only, empty segment (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Acustik TV (720p) | https://s5.mexside.net:1936/clientetv/clientetv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Africanews Ⓨ | https://www.youtube.com/africanews/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Afrique54 TV (720p) | https://video1.getstreamhosting.com:1936/8318/8318/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Janoub TV | https://live.alissahost.net/hls/test.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Qahera News | https://bcovlive-a.akamaihd.net/d30cbb3350af4cb7a6e05b9eb1bfd850/eu-west-1/6057955906001/playlist.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AnewZ TV | http://svln.li/anewz.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Apostrophe TV (1080p) | https://ext.cdn.nashnet.tv/228.0.2.165/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Astrahan 24 (720p) | https://streaming.astrakhan.ru/astrakhan24/playlist.m3u8 | HTTP 404 | open |
| Aznews TV (720p) [Not 24/7] | https://edge1.socialsmart.tv/aznews/smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC Brit | https://liveovh010.cda.pl/zkr7GNESGht4_0Wk12c78A/17538736/2782059/enc116/bbcbrithdraw/bbcbrithdraw.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC First | https://liveovh010.cda.pl/zkr7GNESGht4_0Wk12c78A/17538736/2782059/enc113/bbcfirsthdraw/bbcfirsthdraw.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC News Asia Pacific (1080p) | https://cdn4.skygo.mn/live/disk1/BBC_News/HLSv3-FTA/BBC_News.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| BBC Silent Witness New Tricks (720p) | https://aegis-cloudfront-1.tubi.video/d37465d7-dfbc-45cd-98a2-8d47968b5fb5/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BEK News (720p) | https://cdn3.wowza.com/5/ZWQ1K2NYTmpFbGsr/BEK-WOWZA-1/smil:BEKPRIMEeast.smil/playlist.m3u8 | HTTP 421 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bharat AtoZ (720p) | https://live.ekamraott.com/4tv/bharata2z/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BN Channel (720p) | https://flv.intechmedia.net/live/ch112.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal I (1080p) | https://streaming.canal-i.com/canal-i/live/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC News BC (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2110960/cbcnewsbc/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC News Explore (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2110962/cbcexplore/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC News Toronto (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2110961/cbctoronto/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CDNN 23 (1080p) [Not 24/7] | https://cootv.cootel.com.ni:8095/Canal23_CooTel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CGTN Español | https://news.cgtn.com/resource/live/espanol/cgtn-e.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Channel News Asia Ⓨ | https://www.youtube.com/channel/UC83jt4dlz1Gjl58fzQrrKZg/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel8 (720p) | https://live.channel8.com/Channel8-Kurdish/index.fmp4.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Channels 24 Ⓨ | https://www.youtube.com/channelstelevision/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| City News HD (1080p) | http://cdn.citymediagroupreg.com:1935/citynewshd/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Chile | http://138.36.253.13:8008/play/a00k/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Headlines International | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-69b164bc87340e48b7b72247/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNN Headlines International | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-69b164bc87340e48b7b72247/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CTV News Channel (中視新聞台) Ⓨ | https://www.youtube.com/watch?v=TCnaIE_SAtM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cusano News 7 | https://router.xdevel.com/video1s975363-1596/stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| EAC News TV | https://live.eac-news.com/LiveApp/streams/eacnews.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Etna Espresso Channel (720p) | https://5db313b643fd8.streamlock.net/Etnachannelponte/Etnachannelponte/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| eTv Marche (720p) | https://live.ipstream.it/etvmarche/etvmarche.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| eTv Rete 7 (720p) | https://live.ipstream.it/etv/etv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews по-русски Ⓨ | https://www.youtube.com/euronewsru/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Albania Ⓨ | https://www.youtube.com/@EuronewsAlbania/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6245efe9f137de43897ea1ae/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6245efe9f137de43897ea1ae/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch Ⓨ | https://www.youtube.com/euronewsde/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews em Português Ⓨ | https://www.youtube.com/euronewspt/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-60089d97f682a3002c34829d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-60089d97f682a3002c34829d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-60089d97f682a3002c34829d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6245f06793b402a3d1097787/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6245f06793b402a3d1097787/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | https://euronews-live-fra-fr.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6564/bitok/eyJzdGlkIjoiYjA1ZmVmMzAtYjhkZC00Y2E5LThkM2ItMTRkNjE1MjdmYjE0IiwibWt0IjoiZnIiLCJjaCI6NjU2NCwicHRmIjo1fQ==/26032/euronews-fr.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Georgia | http://nue01-edge01.itdc.ge/euronewsgeorgia/mpegts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Greek | https://www.youtube.com/euronewsGreek/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italian Ⓨ | https://www.youtube.com/user/euronewsit/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6245f13093b402a3d1097789/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6245f13093b402a3d1097789/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6245cd154f27f4e9c76d67e9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6245cd154f27f4e9c76d67e9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Europe 1 TV (1080p) | https://raw.githubusercontent.com/Paradise-91/ParaTV/main/streams/misc/europe-1-tv-dm.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Filinfo TV (720p) | https://d3t1ss6x7vm1uz.cloudfront.net/hls/master.m3u8 | HTTP 404 | open |
| FTV News (民視新聞台) Ⓨ | https://www.youtube.com/watch?v=ylYJSBUgaMA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HLN Live (720p) | https://dpg-eventstreams.akamaized.net/hlnlivesrt-xmr/streamx/hlnlivesrt_720p.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 78 | http://70.39.201.210/gatt?id=gat%3A%3Ahoy78 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HRT 4 HD (720p) [Geo-blocked] | https://bpcdnmanprod.nexttv.ht.hr/bpk-tv/HRT4/default/index.mpd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Huma Betang TV (720p) [Not 24/7] | https://v3.siar.us/humabetangtv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| I-UA.tv (1080p) | https://kie2.cdn.i-ua.tv/hlsme/iuatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| i24 News | https://bcovlive-a.akamaihd.net/6e3dd61ac4c34d6f8fb9698b565b9f50/eu-central-1/5377161796001/playlist-all_dvr.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ind 24 (720p) | https://livestream.jswk.online/ind24/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRINN 2 (1080p) | https://ncdn.telewebion.ir/irinn2/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Jago News 24 | https://app.ncare.live/live-orgin/jagonews24.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Joy News Ⓨ | https://www.youtube.com/channel/UChd1DEecCRlxaa0-hvPACCw/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kannur Vision (1080p) | https://stream.logichost.in/kannurvision/live/playlist.m3u8 | HTTP 404 | open |
| KBC News (1080p) | https://stream.ottlive.co.in/kbcnews/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Le Monde en 24h | https://stream.berosat.live/hls/monde24h-tv-index/monde24h-tv-index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Libya Al Ahrar TV (1080p) | https://stream-hls.castr.net/64490fcefe045f1b63012886/live_22d9a1f0c69c11ee9441219c2cc6d61f/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lolwe TV (576p) [Not 24/7] | https://goliveafrica.media:9998/live/62580e144eb43/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mario Pinto TV (720p) [Not 24/7] | https://eu1.servers10.com:8081/8028/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Meganoticias Ahora (1080p) | http://15.204.196.147:22880/MEGANOTICIA-MEGAMEDIA-EE.UU-PROVEEDOR/video.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mereja TV | https://g4wlkqp8l23a-hls-live.5centscdn.com/MerejaTV/955ad3298db330b5ee880c2c9e6f23a0.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Metro Globe Network | https://edge.medcom.id/live-edge/smil:mgnch.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Metro TV (Indonesia) | https://edge.medcom.id/live-edge/smil:metro.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| MTV Uutiset (720p) | https://live.streaming.a2d.tv/asset/20025962.isml/.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nablus TV (720p) [Not 24/7] | http://htvmada.mada.ps:8888/nabluslive/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nachrichten 360 (1080p) [Geo-blocked] | https://cdn-apse1-prod.tsv2.amagi.tv/linear/amg01821-lovetvfast-nachrichten360-samsungde/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NAN TV (720p) | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/nantv.stream/live-orgin/nantv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| News Hour (576p) | https://mumt07.tangotv.in/zHjX9OFlNEWSHOUR/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| News J (720p) [Not 24/7] | https://cdn.pishow.tv/ott/live/1279/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Newsmax en Español | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-688b7f47c8caf40b4a62239f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Newsmax en Español | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-688b7f47c8caf40b4a62239f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NPY (1080p) | https://copacogen.desdeparaguay.net/npy/npy_py_alta/playlist.m3u8?admin=tvaccion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NRT TV (720p) [Not 24/7] | https://media.streambrothers.com:1936/8226/8226/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Obozrevatel TV | https://ext.cdn.nashnet.tv/228.0.0.148/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Oman TV Mubashir (1080p) | https://partwota.cdn.mgmlcdn.com/omlive/smil:omlive.stream.smil/chunklist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Polsat News | https://tvh.cyn.cz/stream/channelid/867587422?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Prime News (1080p) | https://stream.ottlive.co.in/primenews/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PSM News | https://customer-ujex1meek7koqd9x.cloudflarestream.com/21262545317dadfa20dab4f9bd37c7c2/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PTV (Ukraine) (720p) | https://cdn15.live-tv.cloud/ua_infinitas_tv/hrpl-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Red TV Lebanon (1080p) | https://live.kwikmotion.com/redtvlive/redtv.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Reporter TV (576p) | https://cdn.pishow.tv/ott/live/1510/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RT Balkan (1080p) | https://rt-srb.rttv.com/dvr/rtbalkan/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RT Español Ⓖ | https://rt-esp.rttv.com/dvr/rtesp/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Russia-24 HD (1080p) | http://77.232.131.211/Rossiya24/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sahara 24 (1080p) | https://live.saharamedias.net:3317/live/shara24live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sky News Now (AU) | https://i.mjh.nz/sky-news-now.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sky News (UK) Ⓨ | https://www.youtube.com/channel/UCoMdktPbSTixAyNGwb-UYkQ/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SNN TV [Not 24/7] | https://live2.snn.ir/hls/snn2_hd720/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TGRT Haber (360p) [Not 24/7] | https://b01c02nl.mediatriple.net/videoonlylive/mtsxxkzwwuqtglive/broadcast_5fe4598be8e5d.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Times Now [Geo-blocked] | https://pubads.g.doubleclick.net/ssai/event/1mR1QUQ3Tg-VuKfiyjwNuA/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TOLOnews (720p) | https://tgn.bozztv.com/eshgtv-dvrfl05/gin-tolonews/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Top News Ⓣ | https://www.twitch.tv/topnewsal | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Brusque (720p) | https://5ad482a77183d.streamlock.net/rodrigotvbrusque.com.br/5d880199c902eb4a1e8df00d/playlist.m3u8 | HTTP 404 | open |
| TVC News Ⓨ | https://www.youtube.com/tvcnewsnigeria/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UNews (1080p) | https://cdn.catiacast.video/abr/9436b5ab3c1171ab04a59af11951292f/playlist.m3u8 | HTTP 404 | open |
| VBC News (1080p) | https://live.skystream.in/live/vbcthdpza/index.m3u8 | HTTP 404 | open |
| WPLG 10.1 (720p) | https://pubads.g.doubleclick.net/ssai/event/tQD6w9OJQVOobcyV3Dammw/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Zerouno Tv News | https://5f22d76e220e1.streamlock.net/01news/01news/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Alter Horror (1080p) | https://aegis-cloudfront-1.tubi.video/acac036c-181a-413a-a102-cd294c83320d/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AMC | http://41.205.93.154/AMC/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Az Cinema (1080p) | http://15.204.196.147:22880/CABLE-MAGES-AZCINEMA/video.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bollywood HD Russia (576p) | https://xykt-fix.github.io/cinerama_edge01/hls/BOLLYWOOD_RU/Movie009.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CCTV Kunnamkulam | https://96vd9q4kyxq7-hls-live.5centscdn.com/livestream/f25aeb3e9210967d546a077de6e105e4.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Celestial Classic Movies | http://70.39.201.210/gatt?id=gat%3A%3Acccm | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CND Film Middle School Channel | http://live-play.zxstv.com.cn/zhongxuesheng/zhongxuesheng.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Commedia – Rakuten TV | https://b8bc6c4b9be64bd6aeb3b92aa8521ed4.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6184/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CS Film | https://sktv.mxnticek.eu/new/stream.php?ch=CS+Film | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| De Pelicula Plus (1080p) | http://200.115.120.1:8000/play/ca030/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney+ Cinema | http://tv-16ksnd013579.com/20CC2D7/Z4A3KBX/1460681.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Drammatico – Rakuten TV | https://f84e0b1628464fab846160df957f269e.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6094/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| EBC Movie | http://70.39.201.210/gatt?id=gat%3A%3Aebc-movie | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Evrokino (576p) | http://176.118.197.101/Evrokino/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Family – Rakuten TV | https://3315fc3e7276420f895e19cf807dbee1.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6215/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Film & Arts (1080p) | http://200.115.120.1:8000/play/ca131/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Film d'azione – Rakuten TV | https://87f2e2e5e7624e3bad85da1ca2ed31a7.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6067/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Film Detective | https://dai.google.com/linear/hls/event/OYH9J7rZSK2fabKXWAYcfA/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Film Top – Rakuten TV | https://d4a4999341764c67a67e9ec9eb3790ab.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5984/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmUA Live | https://dash2.antik.sk/live/test_film_life_atktv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Comedy | http://40.160.24.58/HBO_COMEDY_SD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Family | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586s2u2x274 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Latino | https://messi.damitv.st/papi/ts/hbolatino-usa/playlist.m3u8 | HTTP 410 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HBO Movies | http://23.237.104.106:8080/USA_HBO_ZONE/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hi-Yah! | https://d6b383jzkrtyn.cloudfront.net/hls/playlist.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| iFilm 2 | https://live.presstv.co.uk/hls/ifilm2.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| iFilm Arabic | https://live.presstv.co.uk/hls/ifilmar.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| iFilm English | https://live.presstv.co.uk/hls/ifilmen.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| iFilm Persian (1080p) | https://ncdn.telewebion.ir/ifilm/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Illusion+ (576p) | http://176.118.197.101/Illuzion+/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JOJ Cinema | https://sktv.mxnticek.eu/new/stream.php?ch=JOJ+Cinema | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Kino TV HD (1080p) | http://176.118.197.101/KinoTvHD/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Klasik (576p) [Not 24/7] | https://178.253.194.105/klasiktv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Laxmi TV Gujarati (576p) | http://27.124.71.27/Sun_Bangla/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lenz Movie | https://lenz.splus.ir/PLTV/88888888/224/3221227021/1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Magnificent Movies Network | https://mmn1.b-cdn.net/hls/MMN-HLS.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mix Hollywood (1080p) | https://ml-pull-hwc.myco.io/MixTV/hls/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mosfilm Gold Collection (576p) | http://31.222.235.15/mosfilm/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Movies Now HD (576p) | http://27.124.71.27/Movies_Now/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Novosilky TV (720p) | https://filmtvgroup.hopto.org:8080/NovosilkiTB/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| now Baogu Movies | http://70.39.201.210/gatt?id=gat%3A%3Anow-baogu-y | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| now Baogu Superstars | http://70.39.201.210/gatt?id=gat%3A%3Anow-superstars-y | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Patriot (720p) | https://stream.smotrim.ru/hls2/static/playlist_4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pocket Films | https://vglivessai.akamaized.net/sg/v1/manifest/611d79b11b77e2f571934fd80ca1413453772ac7/b8ada260-bb81-472b-b7c1-3a79213a84b8/6408f97591ee7861ab0d4839eefdbbee/0.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Rakuten Top Movies UK (1080p) | https://0145451975a64b35866170fd2e8fa486.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5987/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies Germany (1080p) | https://284824cf70404fdfb6ddf9349009c710.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6066/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies Spain (1080p) | https://a9c57ec7ec5e4b7daeacc6316a0bb404.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6069/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Action Movies UK (1080p) | https://54045f0c40fd442c8b06df076aaf1e85.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6065/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Asian Cinema Italy (1080p) | https://asian-cinema-rakuten-tv-it.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6431/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies Germany (1080p) | https://ecac08c9e2214375b907d6825aaf9a01.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6182/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies Spain (1080p) | https://71db867f03ce4d71a29e92155f07ab87.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6180/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Comedy Movies UK (1080p) | https://9be783d652cd4b099cf63e1dc134c4a3.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6181/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies Germany (1080p) | https://968754c2483045c1a9a7f677caec35b6.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6096/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies Spain (1080p) | https://a7089c89d85f453d850c4a1518b43076.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6092/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Drama Movies UK (1080p) | https://fee09fd665814f51b939b6d106cf5f66.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6093/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies Germany (1080p) | https://af230031eeac45f3b78d4f8a13265105.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6209/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies Spain (1080p) | https://b0d59c8c98974e708e5ccb9a27cdfdfc.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6205/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Family Movies UK (1080p) | https://e3207568b726401995c25670faaf32e4.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6203/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Action (720p) | https://01ac9352fbfa4204998783d41f9b1a2e.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6068/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Comédie (720p) | https://cc9f70371e7144e7acae4de8b5832d7a.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6183/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Drames (720p) | https://f396f4db84a54f7bb496b2541477b626.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6095/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Famille | https://b3088e48baab418a9a95dc8110a1b736.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6206/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Romance (720p) | https://9affb6144c4c4cdca25d58908cb55a64.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6195/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Films Thriller (720p) | https://thriller-rakuten-tv-fr.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6479/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV German Cinema (1080p) | https://a5dc66582aa040269fd99d7d7a6ac23b.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6200/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies Germany (1080p) | https://romance-rakuten-tv-de.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6475/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies Spain (1080p) | https://4b95c0f7aa2b4cae80f6515600154151.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6105/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Romance Movies UK (1080p) | https://2c88ed8c4df9479aa0c7138dc42115e2.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6194/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Films France (720p) | https://93ed06eba1ef4cf783b66dc6ea7c4f28.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5986/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Movies Germany (1080p) | https://cbb622b29f5d43b598991f3fa19de291.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5985/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Top Movies Spain (1080p) | https://ff335120300e4742a2b135ee9a9e7df8.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5983/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Thriller | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6683fcdf702b9db9f8177252/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Silk Way Cinema (1080p) [Geo-blocked] | https://stream.qazcdn.net/ex6r514/silkwaycinema/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Sony One \| Series Thriller | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-692235265cbe620c1f9b6bc7/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One \| Séries Thriller | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-69222b5c5cbe620c1f9b6bbd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Star Gold HD | http://maxotts.maxdigitaltv.com/x-media/C103/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| START Air (1080p) | http://176.118.197.101/START_AIR/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tamasha (1080p) | https://ncdn.telewebion.ir/hdtest/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tock Tock Movies | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-6ad2b88c301d72f12e9d1c05/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Top Movies Polska (1080p) | https://top-movies-rakuten-tv-pl.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6059/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVS Film Noir Network (720p) | https://rpn.bozztv.com/trn01/gusa-TVSFilmNoir/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Movie | http://70.39.201.210/gatt?id=gat%3A%3Avideoland-movie | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Warner Channel (1080p) | http://38.250.174.39:8199/play/a03u/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xumo Free Action Movies | https://d6b383jzkrtyn.cloudfront.net/hls/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 1HD Music Television (1080p) | http://176.118.197.101/1HD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| เพลงฮิตยุค 2000 \| Vol.19 | https://youtu.be/mDoQ6cNvcmM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Abdulmajeed Abdullah (1080p) | https://d2hng5r56zpsbw.cloudfront.net/out/v1/9c4c990f44bb4767bb46271f326dd574/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| AE Radio TV (720p) [Not 24/7] | https://tls-cl.cdnz.cl/aeradio/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Andina RTV (720p) | https://live-evg8.tv360.bitel.com.pe/bitel/andinatvSRT/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ATN Music (360p) | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/atnmusic.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AXS TV (576p) | https://tvsen3.aynaott.com/P2fJzfsg/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Bel RTL (1080p) | https://bel-live-hls.akamaized.net/hls/live/2038650/BEL-Live-HLS/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV EDM Mainstage (1080p) | https://mbit1.worldcast.tv/dancetelevisionseven/multibit.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DanceTV Minimal Tech (1080p) | https://mbit1.worldcast.tv/dancetelevisionsix/multibit.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dega TV (720p) [Not 24/7] | https://59d39900ebfb8.streamlock.net/saintlouisltv/saintlouisltv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| E40 (1080p) | https://copacotf.desdeparaguay.net/e40tv/e40tv_py_alta/playlist.m3u8?admin=tvaccion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Farra Play (576p) | https://stream.farra.com.py/live/farra_low.m3u8 | HTTP 404 | open |
| Folk TV (1080p) [Not 24/7] | https://stream.nasatv.com.mk/folktv/hls/folktv_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galactica TV | https://stream.neux.site/memfs/e3f59eec-6b93-45e1-a2ab-c82381c2a9ec.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Galaxy TV (Uganda) (720p) [Not 24/7] | https://stream.castr.com/6463248048d6cd3e143655b2/live_43351ad0f3b411ed81c78fcc31887c54/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Genial TV (720p) | https://v1.tustreaming.cl/genialtv/index.m3u8 | HTTP 404 | open |
| GMTV (1080p) | https://livechannel.mdc.akamaized.net/stitch/livechannel/1341/master1400000.m3u8;session=live_stream_1341 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HEi Now (1080p) | https://copacogen.desdeparaguay.net/heitv/heitv_py_alta/playlist.m3u8?admin=nacion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HMTV (Nigeria) (720p) | https://customer-yzxu6n447dx2x45h.cloudflarestream.com/f255a1e5ef17a8277e15e5f409951e98/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HOT HITS ต้องร้องตาม \| Vol.9 | https://youtu.be/JBlXhmAMY8w | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hype Visual Radio (1080p) | https://streammix.alsolnet.com/hyperadio/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Italianissimo (360p) [Not 24/7] | https://vcp.myplaytv.com/italianissimo/italianissimo/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jazz TV (1080p) [Not 24/7] | https://stream.nasatv.com.mk/jazztv/hls/jazztv_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JUGG CHAWIN \| Vol.27 | https://youtu.be/7nXiO7QpAWE | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| La Que Buena Atlanta | https://streamyes.alsolnet.com/quebuenaatlanta/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LaXitosa Panama (360p) [Not 24/7] | https://stmvideo2.livecastv.com/lax953/lax953/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Love TV (1080p) [Not 24/7] | https://stream.nasatv.com.mk/lovetv/hls/lovetv_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Marina TV (1080p) | https://ffs.gulfsat.com/Marina-TV-HD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Marosvasarhelyi Radio Romania (576p) | https://stream3.srr.ro/live/radio-muresm/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Megogo Music | https://ext.cdn.nashnet.tv/228.0.2.214/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Melody FM (720p) [Not 24/7] | https://cdn3.wowza.com/1/OVRrOWxXUEswS2Yv/eGVxSWZy/hls/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Messatida TV (720p) | https://rtmp.streams.ovh:8081/mtv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MGM+ Hits | http://40.160.24.52/EPIX_2/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mi Musica Hits (720p) | http://38.188.186.47:4000/play/a04n/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mohammed Abdo (1080p) | https://d2ow8h651gs7dx.cloudfront.net/out/v1/371fb663da604e659a2fb99bf89d92d4/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| MTV Azerbaijan Ⓢ Ⓨ | https://www.youtube.com/@MTVAzerbaijan/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MTV Chontales (720p) [Not 24/7] | https://altair.hostingnica.net/hls/mtv_stream/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MusicTop (1080p) | https://stream-gtlc.telecentro.net.ar/hls/musictophls/0/playlist.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nande Portetepe TV | https://video.hostingcaaguazu.com:19360/nandeportetepe/nandeportetepe.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Oxigeno TV (360p) [Not 24/7] | https://vcp.myplaytv.com/oxigenotv/oxigenotv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Plymouth Rock TV (1080p) | https://d30au7974f7qoa.cloudfront.net/scheduler/scheduleMaster/419.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Punjabi Music HD (720p) | https://samitaorigin.tangotv.in/PUNJABIMUSICHD/SAMITAORIGIN/index.m3u8 | HTTP 404 | open |
| Radio 3M InBlu | https://stream.mariatvcdn.com/telemistrettaradio/900bfcc0f9012ea272584fd5ff5281b8.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio America Estereo Guayaquil (360p) | https://video.makrodigital.com/americaestereoguayaquil/americaestereoguayaquil/playlist.m3u8 | HTTP 404 | open |
| Radio Carnaval TV (720p) [Not 24/7] | https://eu1.servers10.com:8081/8116/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Colonna Tv Ⓨ | https://www.youtube.com/radiocolonna/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Conexion Web TV (720p) | https://tuvideoonline.com.ar:3391/live/radioconexionlive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Contact (1080p) | https://contact-live-hls.akamaized.net/hls/live/2038650/CONTACT-Live-HLS/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Iglesias (576p) [Geo-blocked] | http://wms.shared.streamshow.it/visualradio/mp4:visualradio/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Iglesias Sardegna (576p) [Geo-blocked] | https://59d7d6f47d7fc.streamlock.net/visualradio/visualradio/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Italia Cina Tv | https://585b674743bbb.streamlock.net/9054/9054/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Mega TV Amazonia (720p) | https://ares.disfrutaenlared.com:1936/megatv/megatv/playlist.m3u8 | HTTP 404 | open |
| Radio RAM (1080p) | https://1888165924.rsc.cdn77.org/live/RadioRAM/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Rancagua FM (720p) | https://tv.arkeo.cl:1936/radiorancagua/radiorancagua/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Rocafuerte TV (1080p) | https://online.hechosecuador.com:5443/WebRTCApp/streams/Rocafuerte.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Roma | https://585b674743bbb.streamlock.net/9044/9044/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Roma Television | https://5926fc9c7c5b2.streamlock.net/rtfeunawfu/rtfeunawfu/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Romania Antena Satelor (720p) [Not 24/7] | https://stream3.srr.ro/live/antenasatelor/chunklist_w1642210843.m3u8 | HTTP 404 | open |
| Radio Romania Oltenia-Craiova (576p) | https://stream3.srr.ro/live/Radio-Oltenia/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Radio Romania Targu Mures (576p) | https://stream3.srr.ro/live/radio-muresr/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Radio Rumba TV | https://tv.sistemasandinos.org/rumbatv/video.m3u8 | HTTP 404 | open |
| Radio San Borja TV (1080p) | https://stream.mediacorp.pe/srt/3/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Shanson (720p) [Not 24/7] | http://chanson-video.hostingradio.ru:8080/hls/chansonabr/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Tele Kajou (480p) [Not 24/7] | https://59d39900ebfb8.streamlock.net/RadioTelekAJOU/RadioTelekAJOU/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV Basse-Terre (720p) | https://vdo.ssl-stream.com:3412/stream/play.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV Mega (720p) | https://183.giatvcdn.com/ssh101/ssh101/radiotvmega26/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio UNIACC (720p) | https://scl.edge.grupoz.cl/uniaccastream/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radiola TV (1080p) | http://158.172.217.18:8000/play/a01k/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rararadio (720p) | https://58c04fb1d143f.streamlock.net/rararadio/rararadio/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rashid AlMajed (1080p) | https://dphwv2ufgnfsq.cloudfront.net/out/v1/59cd80dfe93a479eb8b4d79bc6f225ca/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Rewind TV (1080p) | https://tls-cl.cdnz.cl/rewindtv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rock TV (North Macedonia) (1080p) [Not 24/7] | https://stream.nasatv.com.mk/rocktv/hls/rocktv_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sharq Radio TV (1080p) | https://59nyqa5elwap-hls-live.5centscdn.com/Sharq/eec89088ee408b80387155272b113256.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SONGTOPIA GIRL \| Vol.5 | https://youtu.be/MYOHOOIvu8M | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One \| Hits Comedia | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-692232ee5cbe620c1f9b6bc5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Stingray Karaoke | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-62f156b1ed056a1db9ef3d67/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-62d7f6904d0067dd4d60d0de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-62d7f6904d0067dd4d60d0de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-62fbf36c1567211fdb82e920/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-62fbf36c1567211fdb82e920/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Radio Orte | https://flash2.xdevel.com/ortetv/ortetv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Radio Sciacca | https://5db313b643fd8.streamlock.net/teleradiosciaccatv/teleradiosciaccatv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleMusik Senegal (720p) | https://58c04fb1d143f.streamlock.net/rezopropartner_1_live/rezopropartner_1_live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TikTok Radio Brasil (1080p) | https://d1bl6tskrpq9ze.cloudfront.net/hls/master.m3u8?ads.xumo_channelId=99992529 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia 4 Muzike (720p) | https://ssh101.bozztv.com/ssh101/rtvarberia4/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia Retro Hits (720p) | https://ssh101.bozztv.com/ssh101/rtvarberiaretro/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tv Carigso (720p) | https://183.giatvcdn.com/ssh101/ssh101/carigsotv2026/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Exitos (720p) | https://streaming.grupomediosdelnorte.com:19360/tvexitos/tvexitos.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vantage Xmas | https://hls.lulzy.eu/vxmas_1080/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Villa Elisa Radio TV (1080p) | https://copacogen.desdeparaguay.net/villaelisatv/villaelisatv/playlist.m3u8?admin=nacion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Visual Radio (576p) [Not 24/7] | http://wms.shared.streamshow.it:1935/visualradio/visualradio/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อคอกหัก \| Vol.1 | https://youtu.be/-SrziWOH4g8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อค·ครบ·รส \| Vol.10 | https://youtu.be/3valCXe7qUI | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ส่งเพลงนี้ตามจีบเธอ \| Vol.11 | https://youtu.be/wC8yJ3kcLW4 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| รักพังพังกับใจบางบาง \| Vol.12 | https://youtu.be/qdjeXp1eREc | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| รุ่นใหญ่ใจต้องนิ่ง \| Vol.13 | https://youtu.be/b1q34OsErpE | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| สิ้นเดือนไม่สิ้นใจ \| Vol.14 | https://youtu.be/Kz6fIHjkYRo | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ร็อคหมดใจ \| Vol.15 | https://youtu.be/C-OHSHAt3Vc | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ฝนก็ตก อกก็หัก \| Vol.16 | https://youtu.be/OIOjxIzTQ5c | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| กอดหมอน นอนเหงา \| Vol.17 | https://youtu.be/YsNR_wDyp4I | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| อกหักตั้งแต่ยังไม่ได้คบ \| Vol.18 | https://youtu.be/WIEDwgoLLr4 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| คิดถึงหนักมาก \| Vol.2 | https://youtu.be/e9TVR3tcdD8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| โตมากับเพลงร็อค \| Vol.20 | https://youtu.be/VVji-Nza4PA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ฟังตอนไหนก็อิน! \| Vol.21 | https://youtu.be/90pEZR-tifE | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ถ้าโลกมันกลม ทำไมเธอไม่วนกลับมา \| Vol.22 | https://youtu.be/5nKtNbxB72o | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| เจ็บแบบร็อคร็อค \| Vol.23 | https://youtu.be/gCZLejSLcVI | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ตกลงนี่น้ำฝนหรือน้ำตา \| Vol.24 | https://youtu.be/dYOcutChEak | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| เพลงสามัญประจำร้านเหล้า \| Vol.25 | https://youtu.be/S2YMZ1xxcOU | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| แค่ไปทะเลกับเธอ และฟังเพลงบ้านเราไปด้วยกัน \| Vol.26 | https://youtu.be/7541AGO9gHU | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ถ้าคนมันใช่...คงมีสักวันที่เราจะวนกลับมาเจอกันอีก \| Vol.28 | https://youtu.be/Uy7BWutTV7A | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ฤดูกาลเปลี่ยนไป แต่ใจยังเหมือนเดิม \| Vol.29 | https://youtu.be/Bjga2ri-MFA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| มีนา เมื่อไหร่จะมีใจ \| Vol.3 | https://youtu.be/CnGAXkjIbTM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| อากาศหนาวๆ ส่งเพลงไปจีบสาวให้หายเหงา \| Vol.30 | https://youtu.be/gi736mHPDow | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ฟังสบาย สายชิล \| Vol.4 | https://youtu.be/p-n6Edw53NY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| เลิกกันไปแล้ว ตัดใจไม่ได้สักที \| Vol.6 | https://youtu.be/3em4PDKQzzY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| สงกรานต์นี้ขอขันเดียวพอ ขันหมาก!! \| Vol.7 | https://youtu.be/kTFsvDN2-XQ | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ปลุกพลัง หลังหยุดยาว \| Vol.8 | https://youtu.be/Fu1dBGA4mBQ | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| YleX (720p) | https://ylestudiolive.akamaized.net/hls/live/2007826/ylestudiolive-YleX/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-66fd3e25216b603e031725fe/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Zerouno Tv Music | https://5f22d76e220e1.streamlock.net/zerounotvmusic/zerounotvmusic/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ZFM Zoetermeer TV (720p) | https://zfmzoetermeer.nl/live/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 2x2 (576p) | http://176.118.197.101/2x2/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 5 Plus (720p) | https://mmtvs.exliatycl.online/5plus/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AbejalesTV (720p) | https://183.giatvcdn.com/giatv/giatv-AbejalesTV/AbejalesTV/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Afra Series | https://afrashls.wns.live/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Antares Television (720p) [Not 24/7] | https://5c3fb01839654.streamlock.net:1963/iptvantares/liveantarestv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bolivia Punto TV (1080p) | https://183.giatvcdn.com/ssh101/ssh101/bolivia2027/chunks.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bonce TV (480p) [Not 24/7] | https://seswa.bonce.tv/hls/bonceswa.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Buja TV (1080p) | https://cfatunwadigital.streamguys1.com/brilatv/brilatv/playlist.m3u8 | HTTP 404 | open |
| Canal TRO + (1080p) [Geo-blocked] | https://liveingesta118.cdnmedia.tv/canaltro2live/smil:troplus.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC Comedy (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2110963/cbccomedy/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Channel 8 (Russia) (576p) | http://45.11.139.43:8555/8kanal/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel K (720p) | https://mmtvs.exliatycl.online/channelk/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| City Channel HD (1080p) | https://live.skystream.in/live/citytv2924/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Colors Super (396p) | https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st%3D1735898689~exp%3D1835898688~acl%3D%2A~hmac%3Df5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b | quarantined: playlist only, HTTP 416 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | restored — Deep probe played HLS segments; restored to curated-channels.m3u and published. |
| CTi Entertainment | http://70.39.201.210/gatt?id=gat%3A%3Acti-yule | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| EBC Variety | http://70.39.201.210/gatt?id=gat%3A%3Aebc-metro | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| El Rey | https://stream.ads.ottera.tv/playlist.m3u8?network_id=1544 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ESTV (420p) | https://cloudfront44.lexanetwork.com:1344/relay01/HDE032.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| FilmRise Series Gratis | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-65e9d0ad8fe4ef7053c3c869/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Drama | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-608b7095a09205002da4f295/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FX Comedy | https://tvh.cyn.cz/stream/channelid/691360825?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Gardenias TV (720p) [Not 24/7] | https://stream.oursnetworktv.com/latin/gardeniasTv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Golya TV (480p) [Geo-blocked] | https://stream.streaming4u.hu/GolyaTV/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Guinee TV1 (1080p) | https://playtv4k.live/live/gtv1/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HOT Comedy | http://str2.iptvhd.ru:8080/HOTCOMEDY/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| It's Showtime at the Apollo | https://d29h829bjuxghm.cloudfront.net/hls/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KCN Kasargod (576p) | https://live.skystream.in/live/kcnksrgod/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| La Tele Tuya (576p) | http://181.78.8.199:8000/play/a0fs/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Latele (1080p) | https://copacotf.desdeparaguay.net/latele/latele_py_alta/playlist.m3u8?admin=tvaccion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lemar TV (720p) | https://tgn.bozztv.com/eshgtv-dvrfl05/gin-lemar/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| M Entertainment Channel (720p) | https://mmtvs.exliatycl.online/mchannel/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Maxima TV | https://maximatv.net/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MBC Drama (South Korea) (480p) [Geo-blocked] | http://mytv.dothome.co.kr/ch/catv/26.php | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Monara TV (720p) [Not 24/7] | https://jk3lz8xklw79-hls-live.5centscdn.com/lpl/d0dbe915091d400bd8ee7f27f0791303.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Namayesh TV (1080p) | https://ncdn.telewebion.ir/namayesh/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Nasim (1080p) | https://ncdn.telewebion.ir/nasim/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NDTV LANKA (1080p) | https://g4wlkqqwl23a-hls-live.5centscdn.com/NDTVLANKA/1ff5fa54d14c3ff6c6bd3918bbb7db5d.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Neo TV (Peru) (720p) | http://bantel-cdn1.iptvperu.tv:1935/btnscrtn/DigitalTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| now Chinese Drama Channel | http://70.39.201.210/gatt?id=gat%3A%3Anow-chinese-drama | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| One Paschima (400p) | https://live.ekamraott.com/onepaschima/onepaschima/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Paranormal Files | https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2CDocumentary%2CGV%2CDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7BWIDTH%7D&ads._fw_player_height=%7BHEIGHT%7D&ads._fw_is_lat=%7BLMT%7D&ads._fw_us_privacy=%7BUSPRIVACY%7D&ads._fw_app_bundle=%7BAPP_BUNDLE%7D&ads._fw_deviceMake=%7BDEVICE_MAKE%7D&ads._fw_device_model=%7BDEVICE_MODEL%7D&ads._fw_devicetype=%7BDEVICE_TYPE%7D&ads.domain=%7BDOMAIN%7D&ads.gpp=%7BGPP%7D&ads.gpp_sid=%7BGPP_SID%7D&ads.appName=%7BAPP_NAME%7D&ads.xumo_ifa=%7BADID%7D&ads.xumo_ifaType=%7BIFATYPE%7D&ads._fw_app_store_url=%7BAPP_STORE_URL%7D&ads.appVersion=%7BAPP_VERSION%7D&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0 | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 400). |
| Pardesi TV | http://stream.pardesitv.online/pardesi/index.m3u8 | HTTP 404 | open |
| PLEX TV (720p) | http://connectiktv.ddns.net:5000/plextv/@plextv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Popu TV (1080p) | http://190.108.83.69:8000/play/a070/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Prime Canada TV (720p) [Not 24/7] | http://cdn27.live247stream.com/primecanada/247/primecanada/stream1/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Public 4K TV HD | http://103.180.240.141:8080/hls/main1/playlist.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Radio Yguazu TV (480p) | https://live.enhdtv.com:8081/radioiguazutv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Remonty TV (1080p) | https://prx-y5cf8.4vod.tv/playout/repl-abr67/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Riku TV (1080p) | https://amixtv.com:8081/rikutv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Runtime Series | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-6684011fcd6f1d394094114d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shamshad TV [Not 24/7] | https://5a1178b42cc03.streamlock.net/shamshadtelevision/shamshadtelevision/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sonce | https://ext.cdn.nashnet.tv/228.0.0.165/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Sony One \| Séries Comédie | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-6922294e5cbe620c1f9b6bbb/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Talkin Live Classics TV (480p) | https://2-fss-1.streamhoster.com/pl_122/206338-3120682-1/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TBC2 (1080p) | https://stream-134630.castr.net/5fe35eae8c53540cab83659a/live_44ed95e05b6d11f18d5d85805abbdd6f/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telerayo (1080p) | https://s.emisoras.tv:8081/telerayo/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TNT (Russia) (576p) | http://176.118.197.101/THT/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TNT (Russia) HD (1080p) | http://45.153.24.78/TNT/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TNT4 (576p) | http://176.118.197.101/TNT4/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TR24 Television (720p) | https://stream.it-innov.com/tr24/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV-3 (576p) | http://176.118.197.101/TB3/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Vitoria (720p) | https://stmv1.srvif.com/tvvitoriamz/tvvitoriamz/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVCARiB (720p) [Not 24/7] | https://cdn.mycloudstream.io/hls/live/broadcast/s6nitpvn/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVMax (1080p) | http://186.33.57.100:8000/play/a27a/index.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Utsav Plus | https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/gb/YuppTV/UtsavPlus.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR 1 Live (720p) | https://wdrfs247.akamaized.net/hls/live/681509/wdr_msl4_fs247/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WTV Canal 20 (1080p) | https://cootv.cootel.com.ni:8095/Canal40_WTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Youtoo America KVVB-LD (1080p) [Not 24/7] | https://2-fss-2.streamhoster.com/pl_138/amlst:201950-1309230/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ZAZ (1080p) | https://cloud.fastchannel.es/mic/manifiest/hls/zaztv/zaztv.m3u8 | quarantined: variant HTTP 400 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Zee Telugu HD (576p) | https://raw.githubusercontent.com/amazeyourself/adaptive-streams/refs/heads/main/streams/in/YuppTV/ZeeTeluguHD.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Zuglo TV (360p) | https://cloudfront44.lexanetwork.com:1344/freerelay/zuglotv.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Adventure Earth | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6533e27abd43e1c8b1865154/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| All Reality We TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6a2063fe51e93d77d9a65e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| American Pickers Channel | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-64879f0908027d8957214048/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| APTN Languages | http://jabawalkies.club:8080/live/K1uWWBmaxJ/Xa1TFucw91/113068.ts | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6598b92d3c32e5b40440d6c2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6598baa010cb8b7793c6b3f8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-666e10bece73ed6023b55a0d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ça c’est drôle | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-668d3ca7164d5df264c08d2b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CBC Docs | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6b0dfa649f74d60f56b042e3/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CBC News Quebec | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69a51ffb7c245b3390e8a4d8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| CINEPRIDE | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-62167144ab2095ca85353ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| COPS | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6ab191a9e7969627826876a8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| COPS Reloaded | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6ad26caa5374a1e72d13462c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Corner Gas | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6685bff32deb7f424133b089/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cosmic Frontiers | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-635c61cc797a33fa4193cc93/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CPAC (FR) | https://bcsecurelivehls-i.akamaihd.net/hls/live/680604/1242843915001_3/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Crime 360 | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69b16eaf8d39e5cd6a10621b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Crime up Close | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69a2005ebccf10670e5e498a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CTV 2 | http://stream.cammonitorplus.net/1731/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CTV Crime | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68826b5fb6b2b3f8bed60009/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CTV News | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6685c1a1b53e3bc0fd169e1d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CTV Toronto | http://stream.cammonitorplus.net/1712/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Deal Zone | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69b16e4187340e48b7b7224d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6245efe9f137de43897ea1ae/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Español | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-60089d97f682a3002c34829d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6245cd154f27f4e9c76d67e9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69d6d67b0b8ab7fff4dc678c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fairchild TV 1 | http://theariatv.github.io/channeldead.mp4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Canadien | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-65ddf33c7e7be0a1106cd1bc/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Horror | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-65ddf33acf4a43f7017f31c3/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Made In Canada | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-65e9d0ad8fe4ef7053c3c873/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise True Crime | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68e037c4c63d8255360a2cd9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-62ffc5cfa6cad6f2991745c2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-621672e42c2627c068e73ad8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GB News | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66be955c8711311880995282/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ICI Artv | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=177265&extension=ts&play_token=AaJHUOReVc | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| ICI Explora | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=956223&extension=ts&play_token=1fk1HOz1T8 | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| ICI Tele East | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44260?play_token=eDVEiMqDN8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JoyTV | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=176839&extension=ts&play_token=T7TrUhHXVS | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| LCN | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44256?play_token=6DdN69hn2N | HTTP 404 | open |
| Mediaset TGCOM 24 | http://line.iptvhunt.com:80/play/live.php?mac=00%3A1A%3A79%3A53%3A70%3A7D&stream=1423379&extension=ts&play_token=Tdyr2PEo2x | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| OUTflix Proud | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66173ae27105ca5aacb0685d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pitufo TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-639ba57d3f4612cc150a5723/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Portlandia | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6a206a3e352a41420ef767a7/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Prise 2 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44252?play_token=aFZFRWgVcg | HTTP 404 | open |
| Private Eyes | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6aa777e8fc710687a8b4db45/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Project Runway | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66a2e57a0b91165254efdb4a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6aa776a1fc710687a8b4db41/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio-Canada INFO | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-65b28dd28f05102bce4a790f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68893b831b1a8359c63cf6ee/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Real Wild | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6a1609442476ab8600b1841c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| River Monsters | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68dcb62667386a41d59918db/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Schitts Creek | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69a51cc47c245b3390e8a4d6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-5f12332eeca6a20040b328e5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sohail TV (1080p) | https://iptv.sohailtv.com/sohail/playlist/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Spark TV Light & Love | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-673d2a870d39ac306d6f2ceb/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SportsGrid | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6490e78518a55242eea95999/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stories by AMC | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6a2073286c6354dc02aa8c97/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Super Channel Uncovered | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-657dee4038169fe9de6571b8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Super Ecran 1 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44247?play_token=i4wk6PCG6b | HTTP 404 | open |
| Super Ecran 2 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44246?play_token=AAGOC4yZir | HTTP 404 | open |
| Super Ecran 3 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44245?play_token=caajUyDBKf | HTTP 404 | open |
| Super Ecran 4 | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44244?play_token=IguMXQN9t8 | HTTP 404 | open |
| Survivorman on Plex | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-65e89d8b982674772f6f1a55/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tastemade | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66311d1a707bae70101ec757/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The First 48 | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69b16d559ce2ee93be911d43/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Hotel Inspector | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68dcb7c667386a41d59918df/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Outer Limits | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-68b0b1d296759568b7f1f042/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Price is Right Drew Carey | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66a2de240b91165254efdb44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Walking Dead Universe | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6a206bac6c6354dc02aa8c95/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Three's Company | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66a2dcfa0b91165254efdb42/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Toon Goggles | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-5eea605574085f0040ddc794/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-66be8cd4871131188099527e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVA East | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44236?play_token=wglhLG8oys | HTTP 404 | open |
| Un Si Grand Soleil | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-67f99397bf750bd4ca333ddb/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unidentified | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6227e0765e753e6288a86f2f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UnXplained Zone | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69b16cbf87340e48b7b72249/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vie | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44233?play_token=ze4v7RSPBi | HTTP 404 | open |
| W Network | http://cdn98.com:80/play/live.php?mac=00%3A1A%3A79%3A10%3AA8%3AB5&stream=176940&extension=ts&play_token=5ZAxvYAdIW | HTTP 458 | dropped — Dropped: candidate failed deep probe (HTTP 458). |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Wedotv Cars | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-6ad29dac5374a1e72d134647/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-621670feab2095ca85353ad4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-666e16f9d91d13cb4c8cbb69/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Outdoor | https://epg.provider.plex.tv/library/parts/647f8d22a2fc3fadb4721685-69b16bdf9ce2ee93be911d41/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Z | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44230?play_token=UyPEqdYrMs | HTTP 404 | open |
| Zeste | http://dsaiiiilllliillsad.cdnip.online:8080/14022026/KioAAlYHfn/44229?play_token=HMhvk9oOuB | HTTP 404 | open |
| Africa TV3 (720p) [Not 24/7] | http://africatv.live.net.sa:1935/live/africatv3/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ahasa TV (1080p) | https://ahasatv.lk/live-stream/rewind-3600.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Jawadain TV (1080p) [Not 24/7] | https://live.aljawadain.org/live/aljawadaintv/playlist.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Alerth Alnabawi Channel (576p) | http://82.212.74.2:8000/live/7307.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Alpha Digital (480p) | https://streamfi-alphatvdgtl1.zettawiseroutes.com:8181/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ashiil TV (480p) | https://wahyu1ptv.pages.dev/AshiilTV-HD.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Audaz TV (432p) [Not 24/7] | https://cloud2.streaminglivehd.com:1936/8264/8264/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Avivamiento TV (1080p) [Not 24/7] | https://s1.abntelevision.com/avivamientoabr/stream/avivamientohd/avivamientohd/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BAMOS TV (1080p) [Not 24/7] | https://video2.getstreamhosting.com:19360/8092/8092.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BTL TV (Kenya) (720p) [Not 24/7] | https://goliveafrica.media:9998/live/638da5440743c/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 Viento Recio | https://stmvideo6.livecastv.com/vientorecio/vientorecio/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Iglesia Luz y Verdad (1080p) | https://stream.oursnetworktv.com/latin/IglesialuzyVerdad/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Capuchin TV | https://goliveafrica.media:9998/live/64227f58b8413/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Chabiba TV (360p) [Not 24/7] | https://endour.net/hls/RUgLAPCbPdF5oPSTX2Hvl/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Clergy TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/650452cf2ddb2/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| cLoveworld TV (480p) | https://live-hls-5rxy.livepush.io/live_cdn/em_LJ5aZjqp0LdiQ/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cristo TV (480p) | https://stream.oursnetworktv.com/latin/CristoTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dios Tv Talanga (1080p) | https://tv.webmedialive.com/unciontv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dream TV (480p) | https://streamfi-dreamtv1.zettawiseroutes.com:8181/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dunamis TV (576p) [Not 24/7] | https://atechgroupuk.site/DTV.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| EBN TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/65d8475d1e6cb/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Elevate TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/64a98a7eac12a/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Exploits TV | https://stream.berosat.live/hls/exploits-tv/exploits-tv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Expresion TV (1080p) | https://ssh101.bozztv.com/ssh101/expresiongrany/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Extrema TV (Costa Rica) (720p) | https://627bb251f23c7.streamlock.net:444/ExtremaTV/ExtremaTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fajar TV (720p) [Not 24/7] | http://122.248.43.242:1935/FAJARTV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fazal TV (1080p) | http://cdn9.live247stream.com/punjabitvcanada/tv/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Fe Viviente (480p) | https://stream.oursnetworktv.com/latin/feVivienteGtm/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Franchs TV (720p) | https://stream.oursnetworktv.com/latin/franchstv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Global Buddhist Network (1080p) | https://github.com/BellezaEmporium/IPTV_Exception/raw/master/channels/us/gbnus.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GNF TV (576p) | https://oqgdrb8my4rm-hls-live.5centscdn.com/GNF02/bcea197d8b00f79cb716c6288a861000.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Gugudde TV (480p) | https://jk3lzqq4lw79-hls-live.5centscdn.com/gugudde/c9a1fdac6e082dd89e7173244f34d7b3.sdp/chunks.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Habib TV (720p) | https://ncdn.telewebion.ir/habib/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Heaven Bound TV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/62580b337c021/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel Australia (1080p) | https://videodelivery.net/9fb3596948ddf463fde0ec4b85625b24/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel German (1080p) | https://customer-x8zydurm357k8j9p.cloudflarestream.com/5b46490d20cdd87fcac238b0027813e0/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel Ghana (480p) | https://videodelivery.net/dfbdca87f2a6291aa4fdc8fe3290769b/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hope Channel Ukraine | https://ext.cdn.nashnet.tv/228.0.0.172/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Hope4Life TV (720p) | http://144.217.14.88/hls/hope4life.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| I Am Channel (576p) | https://61146e7ab7a66.streamlock.net:8089/tes/1/chunklist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ICTV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/659a7f33bed3f/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB Quran | https://lenz.splus.ir/PLTV/88888888/224/3221226144/1.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| ISA TV (1080p) | https://scl.edge.grupoz.cl/isatv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Isaac TV (720p) | https://livecdn.live247stream.com/isaac/tv/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| JCM TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/646c92d07b16c/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jehova Nissi (720p) | https://stream.oursnetworktv.com/latin/nissiGtmH/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JN 19 (720p) | http://187.102.210.46/JN19/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KSTV Uganda | https://live.esteem.africa/kstv/hls/0/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KTO (404p) [Not 24/7] | https://live-kto.akamaized.net/hls/live/2033284/KTO/master.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LBFD RTV (1080p) | https://tnt-television.com/LBFD_RTV/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Living Faith TV (540p) | https://cdn-unified-hls.streamspot.com/ingest1/0b5c0f18e9/playlist.m3u8?origin=1 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN His Light (720p) | https://brightstar-hislight-pull-secure.akamaized.net/brightstarhislight/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Arabic (480p) | https://brightstar-arabic-pull-secure.akamaized.net/brightstararabic/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Chinese (480p) | https://brightstar-chinese-pull-secure.akamaized.net/brightstarchinese/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Korean (480p) | https://brightstar-korean-pull-secure.akamaized.net/brightstarkorean/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Latino (480p) | https://brightstar-latino-pull-secure.akamaized.net/brightstarlatino/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV Romanian (480p) | https://brightstar-romanian-pull-secure.akamaized.net/brightstarromanian/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LLBN TV South Asia (480p) | https://brightstar-southasia-pull-secure.akamaized.net/brightstarsouthasia/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LM TV French (720p) [Not 24/7] | https://video1.getstreamhosting.com:1936/8282/8282/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Maria+Vision Medjugorje (720p) | https://1601580044.rsc.cdn77.org/live/_jcn_/amlst:Italiasette/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| MCN Television (720p) | https://eu1.servers10.com:8081/8338/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOF TV | https://goliveafrica.media:9998/live/6425a6efa15c8/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOGPA TV | https://bk7l2r2nyx53-hls-live.5centscdn.com/ablazetv/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOGPA TV Plus | https://bk7l2r2nyx53-hls-live.5centscdn.com/mogpatvplus/2567a5ec9705eb7ac2c984033e06189d.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mohabat TV (Iran) (540p) | http://204.11.235.251:1935/live_transcoder/ngrp:mohabat.stream_all/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Mohabat TV (United States) (540p) | http://media.mohabat.tv:1935/live_transcoder/ngrp:mohabat.stream_all/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| More Grace TV (410p) [Not 24/7] | https://atechgroupuk.site/ETV.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Munnaaru | https://customer-ujex1meek7koqd9x.cloudflarestream.com/6a46f90ca384c7419efdbef3ff1892a9/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Muugi TV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/62b3ffb71a3d6/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Naajiya TV (720p) | https://www.naajiyatv.com/live/livestream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nandejara Ne'e TV (1080p) | https://copacogen.desdeparaguay.net/nandejaraneetv/nandejaraneetv/playlist.m3u8?admin=tvaccion | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ndurumeni TV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/6389d571d20af/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| New Vision TV (360p) | https://viewmedia7219.bozztv.com/wmedia/viewmedia100/web_027/Stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nour El Shabeb (720p) | https://svs.itworkscdn.net/nour3satlive/livestream/playlist.m3u8 | quarantined: html page, not a stream (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Nour Mariam (576p) | https://svs.itworkscdn.net/nour9satlive/livestream/playlist.m3u8 | quarantined: html page, not a stream (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Noursat English (576p) | https://svs.itworkscdn.net/noursatenglive/noursateng.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Paraiso TV (720p) | https://stream.eleden.com/livewtpm/ngrp:livewtpm_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Pillar TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/627e198474bd1/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Plenitud TV (360p) | https://stream.oursnetworktv.com/latin/PlenitudGtm/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Presencia Television (720p) [Not 24/7] | https://stream.oursnetworktv.com/latin/remaPresencia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Qatar Television The Holy Quran | https://qatartv.akamaized.net/hls/live/20000612/qtvquran/master1080p.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Quran TV (1080p) | https://ncdn.telewebion.ir/quran/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Radio Tele Sentinel (720p) | https://59d39900ebfb8.streamlock.net/radiotelesentinel/radiotelesentinel/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Radio Tele Wisdom (360p) [Not 24/7] | https://59d39900ebfb8.streamlock.net/daniel/daniel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio TV El Arca del Pacto (1080p) | https://video.wilohosting.com:19360/radiotvelarcadelpacto/radiotvelarcadelpacto.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Radio Vision de Dios Stereo (720p) [Not 24/7] | https://live.tvcontrolcp.com:1936/8286/8286/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RadioMensaje TV (720p) | https://eu1.servers10.com:8081/8230/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTN Chicago (480p) | https://651c69fa2ff4e.streamlock.net/3707/live1/chunklist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Saang (720p) | https://samitaorigin.tangotv.in/SAANGTV/SAMITAORIGIN/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shree Hazur Sahibji (720p) | https://samitaorigin.tangotv.in/SHREEHAZURSAHIBJI/SAMITAORIGIN/index.m3u8 | HTTP 404 | open |
| Sindh TV (720p) | https://samitaorigin.tangotv.in/SINDHTV/SAMITAORIGIN/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sion TV (1080p) | https://tv.streamcasthd.com:3536/live/siontvlive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Taroteame (576p) | https://5d2733224ac48.streamlock.net/taroteame/tarot_web/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TBN Inspire | https://livecdn.use1-0004.jwplive.com/live/sites/Yal8cmyO/media/yfFI83Xz/live.isml/.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TDV TV (240p) | https://stream.oursnetworktv.com/latin/TierraDeValientes/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Televida (Chile) (1080p) | https://tls-cl.cdnz.cl/televida/live/playlist.m3u8 | HTTP 404 | open |
| TNE (720p) [Not 24/7] | https://v2.tustreaming.cl/tnetv/index.m3u8 | HTTP 404 | open |
| Urejesho TV Africa (360p) [Not 24/7] | https://goliveafrica.media:9998/live/64a26e4dd21a3/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vida Nueva TV | https://mc.servidor.stream:19360/8240/8240.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AMC Reality | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6a5d4c8fbfb60c398ce03cd7/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-69d6d67b0b8ab7fff4dc678c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Anime | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-65ec577b07060fb76a3916bf/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FilmRise Free Series | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-65e9d0ad8fe4ef7053c3c86e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FUEL TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-62ffc5cfa6cad6f2991745c2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-621672e42c2627c068e73ad8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GFN Football TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-67c247c345ae99120c071586/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Gone Fishing | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68645d7719cc2e163e38d163/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GREAT! Christmas | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6648d6f0a16b3a50177f4dc0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | open |
| Hardcore Pawn | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-65847c56d60830ce4d4f303a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HauntTV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-682dfd3947a628d2f56948cc/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hell's Kitchen | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68dcb9f59beaa3a402966db8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| History & Warfare | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-650b60deb2413c46bf584d86/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Homeful | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-682dfbf4dfc9c452b8f98428/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Homicide Hunter | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6a6cfd2e8f82b5f5c3fc7c35/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Icon Film Channel Christmas Classics | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-656fabcfdbcce28c3a417417/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Iron Chef | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-64d7923c950759afa2523eef/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JAIL | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6ab56a0a177d989ab41dfd53/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-60a9d105d162b9002d05a60c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kids | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-69d57b7d629e24fac06ae529/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Life Down Under | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-67c2496d45ae99120c071588/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Life+Style | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-666e1bc2d91d13cb4c8cbb6f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Little Women: LA | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-69aed745e657bab5f7a9b7f2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MagellanTV Wildest | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-650b5ea1b2413c46bf584d84/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Masha and the Bear | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-69a529f77c245b3390e8a4de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6ad29fe25374a1e72d134649/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mountain Men | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6b189fef64a181a6e9811cef/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MOVIESPHERE | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-606cbf167e9765002c2a6131/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68db66b2475aa6420c85f22a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6a10994ab05301ef36a6a8e2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ninja Warrior | https://amg00654-itv-amg00654c27-rakuten-uk-5295.playouts.now.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| PBS History | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-65721f23b10e9d22a882bde0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Science | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-66469eecdad45e1759c1c06b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| POP UP | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-665e48c419c3bb1f606d86ab/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Q With Tom Power | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6aa776a1fc710687a8b4db41/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Qello Concerts | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-62d7f68fb19cbf65dc7bef7c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-5f90ebc726350a002d40b136/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rachael Ray Presents | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6b186e4ce0427dfa172c4348/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Real Crime Uncovered | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68893b831b1a8359c63cf6ee/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Relic Hunter | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68e032fd8bbd79d66c631ab0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rookie Blue | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-69012324d320237a5a2da1bc/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony One \| Action Hits | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-692111d750fe592fd6d5b7da/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One \| Comedy Hits | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6920d9db5028288613484a78/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One \| Comedy TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6920e0045cbe620c1f9b6bad/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One \| FAVES | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6920df415cbe620c1f9b6bab/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sony One \| Thriller TV | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6920da7250fe592fd6d5b7d3/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Sparkle Movies - Light & Love | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-673d2839d2bcb259fd6b29b0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stars Central | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68645e804051ba2be659baac/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Karaoke | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-62d7f6904d0067dd4d60d0de/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Stingray Naturescape | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-62fbf36c1567211fdb82e920/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| STV (ITV1 Subfeed) | https://csm-e-stv-eb.tls1.yospace.com/csm/extlive/stv01,prd-ml-stv-edi-subs.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Survivorman on Plex | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-65e89d8b982674772f6f1a55/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Swamp People | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6b18a5585516ad63ee8c30df/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The First 48 & Beyond | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6abd525ba9d133322be5f943/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| True Crime Now | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-64e43b37200cd2f67473e0d4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68b74890b5b437bf872b6b72/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Info | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68a799722895f21006e758e4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-68b74a235dc5413c905efd62/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| U&DaveJaVu | http://82.68.56.43?profile=pass | invalid URL | dropped — Dropped: candidate failed deep probe (InvalidURL). |
| Unbeaten | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-67f45ef989089d917e1b1634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| wedo big stories | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-6578ec93eef129f30fb38dfd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ZenLIFE by Stingray | https://epg.provider.plex.tv/library/parts/64305451fc3be5947773c339-66fd3e25216b603e031725fe/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Arthur | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-65a061008b6d8fe79ee1ddc9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-666e10bece73ed6023b55a0d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-5f07e9fdf313eb0041bbecda/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| COPS Reloaded | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6ad270f45374a1e72d134634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | open |
| Deal Or No Deal | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-66855a2a714fe577eb7db920/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Deutsch | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6245efe9f137de43897ea1ae/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Portuguese | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6245cd154f27f4e9c76d67e9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Factual | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-69d6d67b0b8ab7fff4dc678c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6a10994ab05301ef36a6a8e2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS Science | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-66469eecdad45e1759c1c06b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Powder TV | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-62280162c9f485cc7afe8c46/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RACER International | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-5f90ebc726350a002d40b136/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Relic Hunter | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-68e032fd8bbd79d66c631ab0/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Revry | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-5ef11487d33ab9004048a1d9/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SKWAD | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-5f12332eeca6a20040b328e5/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Swamp People | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-6b18a5585516ad63ee8c30df/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRACE UK | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-66be8cd4871131188099527e/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Chefs | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-68b74890b5b437bf872b6b72/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5MONDE Voyage | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-68b74a235dc5413c905efd62/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Unbeaten | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-67f45ef989089d917e1b1634/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Undercover Boss | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-69154308e449c6fdde65a661/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | open |
| Watch it Kid | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-621672612c2627c068e73ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XFC TV | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-621670feab2095ca85353ad4/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Xtreme Caution | https://epg.provider.plex.tv/library/parts/5e20b730f2f8d5003d739db7-666e16f9d91d13cb4c8cbb69/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 10 Peach | https://i.mjh.nz/.r/10peach-nsw.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 2GB Sydney (1080p) | https://2gblive.akamaized.net/hls/live/2033805/2GB/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 3AW Melbourne (1080p) | https://3awlive.akamaized.net/hls/live/2032295/3AW/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 6PR Perth (1080p) | https://6prlive.akamaized.net/hls/live/2033806/6PR/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Adventure Earth | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6533e9b1df3ccc650a965646/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| After the First 48 | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6ad2667e5374a1e72d134626/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| American Crime Channel | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-671ab65359ad9a223f0a5dc3/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Andromeda | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-68db63942be6c4ceb7947b98/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| beIN SPORTS XTRA | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-669994d717c9985deeb74e3b/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bon Voyage | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-666e10bece73ed6023b55a0d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) (720p) [Geo-blocked] | https://9now-livestreams-fhd-t.akamaized.net/u/prod/simulcast/syd/ch9/hls/r1/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Adelaide (720p) [Geo-blocked] | https://9now-livestreams-fhd-t.akamaized.net/u/prod/simulcast/adl/ch9/hls/r1/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Brisbane (720p) [Geo-blocked] | https://9now-livestreams-fhd-t.akamaized.net/u/prod/simulcast/bne/ch9/hls/r1/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Australia) Perth (720p) [Geo-blocked] | https://9now-livestreams-fhd-t.akamaized.net/u/prod/simulcast/per/ch9/hls/r1/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CINEPRIDE | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-62167144ab2095ca85353ad6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cooking Panda | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-5f07e9fdf313eb0041bbecda/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Counting Cars+ | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6ad26abd5374a1e72d134628/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CTB Perth (720p) | https://live.ctbperth.net.au/hls/0/stream.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Deal Or No Deal | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-66855a2a714fe577eb7db920/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eddie's Wonderland | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-618ab2f275913b296fbe56dd/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Français | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6245f06793b402a3d1097787/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Euronews Italiano | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6245f13093b402a3d1097789/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Forged in Fire | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6abd547da9d133322be5f945/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Galxy TV | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-621672e42c2627c068e73ad8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| History & Warfare | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-650b6194c01ccc8eb7956734/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Homicide Hunter | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6a6cfd2e8f82b5f5c3fc7c35/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Journy | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-60a9d105d162b9002d05a60c/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Live PD Presents | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-69ae550d4f342aa128c21ac6/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Machines | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6ad29fe25374a1e72d134649/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Most Haunted | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-692719bf5d6063fc5b96b699/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mountain Men | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6b189fef64a181a6e9811cef/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mutant X | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-68db66b2475aa6420c85f22a/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NEWSMAX | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6abd4743e1b65dffbc995e44/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Super Bowl Champions | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-6a10994ab05301ef36a6a8e2/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| OUTflix Proud | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-66173ae27105ca5aacb0685d/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| POP | https://epg.provider.plex.tv/library/parts/697140a85d851f5e69414688-689658173fb218bcb80deb80/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVSN (1080p) | https://tvsnhlslivetest.akamaized.net/hls/live/2034711/TVSN-MSL4/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 101tv Cadiz (720p) [Geo-blocked] | https://liveingesta318.cdnmedia.tv/101weblive/smil:CADIZ.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ACTV (Belgium) (504p) | https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/4db788c7/index.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Belle Amie (1080p) | http://93.86.254.37:52935/live/web/playlist.m3u8 | HTTP 404 | open |
| Black Sea TV | https://ext.cdn.nashnet.tv/228.0.0.136/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| BLK Regional TV (1080p) | https://58bd5b7a98e04.streamlock.net/medienasa-live/_definst_/mp4:BLKonline_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Channel 4 (Russia) (1080p) | https://river-3-370.rtbcdn.ru/stream/genetta-316.m9.rutube.ru/60Ro5OWl7WWOswbVMQlqFw/1795975765/c6f66b644424c117f41e48062719ceed/576p_stream.m3u8 | HTTP 410 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 7 Ukraine (720p) | http://cdn10.live-tv.od.ua:8081/7tvod/7tvod-abr/7tvod/7tvod/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 8 (Ukraine) | https://ext.cdn.nashnet.tv/228.0.0.138/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Cool TV (North Macedonia) (1080p) [Not 24/7] | https://stream.nasatv.com.mk/cooltv/hls/cooltv_live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DTV (Hungary) (720p) [Not 24/7] | http://cloudfront44.lexanetwork.com:1732/hlsrelay003/hls/livestream.sdp.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Guada TV (720p) [Not 24/7] | https://cloud.streamingconnect.tv/hls/guadatv/guadatv.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Gyongyosi TV (576p) | https://cloudfront41.lexanetwork.com:1344/relay02/livestream005.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| hr-fernsehen (1080p) | https://hrhls.akamaized.net/hls/live/2024525/hrhls/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HRT 2 HD (1080p) [Geo-blocked] | https://bpcdnmanprod.nexttv.ht.hr/bpk-tv/HRT2/default/index.mpd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HTR TV (720p) | https://ms7.mx-cd.net/tv/286-3043214/HTR_Media_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ideaal TV (480p) [Not 24/7] | https://ms2.mx-cd.net/dtv-09/236-2051366/Ideaal_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Imas TV Ciudad Real (1080p) [Not 24/7] | https://secure3.todostreaming.es/live/imastv-livestream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Islandia (720p) | https://cdn15.live-tv.cloud/ua_infinitas_tv/islandiya-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jaszsagi Tersegi TV (440p) | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast007.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Kanal D (Romania) (480p) | https://stream1.kanald.ro/iphone/knd-live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LenTV24 | https://player.smotrim.ru/iframe/stream/live_id/3e95d201-f87d-4ac1-8897-db2c66bb9657 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LINQ TV (480p) | https://ms7.mx-cd.net/dtv-09/246-2090022/Linq_Media_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net HD (720p) | http://ares.mnet.mk/hls/mnet.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mezokovesdi Televizio (360p) | https://cloudfront44.lexanetwork.com:1344/freerelay/mezokovesdvtv.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ML5 TV (480p) | https://ms7.mx-cd.net/dtv-02/204-1147034/3ML_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Motorvision TV (720p) | https://stream.ads.ottera.tv/playlist.m3u8?network_id=535 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Novogodni (1080p) | http://200.234.100.204:8791/channel.m3u | quarantined: playlist only, segment too small (341 bytes) (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NPO 1 HD (720p) [Geo-blocked] | https://bpm.tv.delta.nl/hls/combined/1/mobile.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NPO 2 HD (720p) [Geo-blocked] | https://bpm.tv.delta.nl/hls/combined/2/mobile.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NPO 3 HD (720p) [Geo-blocked] | https://bpm.tv.delta.nl/hls/combined/3/mobile.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTV (Russia) (576p) | http://176.118.197.101/NTV/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| OK Kassel (720p) [Geo-blocked] | https://s.ok54.de/mok-ks/kassel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| OK-TV Ludwigshafen (720p) [Geo-blocked] | https://s.ok54.de/oklu/livestream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| OK Weinstrasse Neustadt (432p) [Geo-blocked] | https://s.ok54.de/okweinstrasse/okweinstrasse/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Centraal TV (480p) [Not 24/7] | https://ms2.mx-cd.net/tv/208-1258878/Omroep_Centraal_GB.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Hulst (720p) [Not 24/7] | https://ms7.mx-cd.net/tv/280-2963002/Omroep_Hulst_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Meierijstad (480p) | https://ms2.mx-cd.net/dtv-09/186-793530/Omroep_Meierij_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Omroep Ons West Brabant (480p) | https://ms2.mx-cd.net/tv/177-710139/Ons_West_Brabant_TV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pobeda (576p) | https://cdn4.skygo.mn/live/disk1/Pobeda/HLSv3-FTA/Pobeda.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Prima TV (Italy) (720p) | https://5db313b643fd8.streamlock.net/PrimaTV/PrimaTV/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PrimAntenna TV (720p) | https://5f22d76e220e1.streamlock.net/primantenna14/primantenna14/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Regio TV Nieuws (1080p) [Not 24/7] | http://highvolume04.streampartner.nl/regiomedia/regiomedia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTS 1 (Serbia) (720p) [Not 24/7] | https://webtvstream.bhtelecom.ba/rts1.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTV Arnhem TV (480p) [Not 24/7] | https://ms2.mx-cd.net/tv/163-669433/RTV_Arnhem.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Rijnstreek TV (720p) [Not 24/7] | https://ms7.mx-cd.net/tv/290-3222276/RTV_Rijnstreek.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTVC Cardedeu (1080p) | https://liveingesta118.cdnmedia.tv/cardedeutvlive/smil:live.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Russia-1 HD (1080p) | http://176.118.197.101/RossiyaHD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Skrypin.ua (1080p) [Not 24/7] | https://open-cdn.lanet.tv/play/skrypin.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Solovyov Live (1080p) | https://stream.smotrim.ru/hls2/solovievlive/playlist_6.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Cherkasy [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspcherkasi-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Chernihiv [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspilnechernigiv-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Chernivtsi [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspilnechernivci-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Dnipro [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspdnipro-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Ivano-Frankivsk [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspfran-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kharkiv [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspharkiv-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Khmelnytskyi [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/susphmel-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kropyvnytskyi [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspkrop-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Kyiv [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspkyiv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Lutsk [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspluc-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Lviv [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/susplviv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Poltava [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/susppoltava-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Rivne [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/susprivne-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Sumy [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspsumi-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Ternopil [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspternopil-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Vinnytsia (1080p) [Geo-blocked] | https://cdn15.live-tv.cloud/suspvin/1080i/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Zaporizhzhya [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspzapor-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Suspilne. Zhytomyr [Geo-blocked] | https://cdn15.live-tv.cloud/suspilne/suspzhito-abr/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tatai TV (1080p) | https://cloudfront44.lexanetwork.com:1344/relay01/broadcast006.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele M1 (720p) [Not 24/7] | https://cdnapisec.kaltura.com/p/1719221/sp/171922100/playManifest/entryId/1_ljzy3evp/format/applehttp/protocol/https/a.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Pegaso Catania (404p) [Not 24/7] | https://flash2.xdevel.com/telepegasocanale812/telepegasocanale812/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele Quattro (720p) | https://59d7d6f47d7fc.streamlock.net/telequattro/telequattro/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleGohelle | https://videas.agglo-lenslievin.fr/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telekriti (720p) [Not 24/7] | https://neon.streams.gr:8081/telekriti/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| teleMonteneve (480p) [Not 24/7] | http://wms.shared.streamshow.it:1935/telemonteneve/telemonteneve/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord (Italy) (576p) [Not 24/7] | https://5db313b643fd8.streamlock.net/Telenord/Telenord/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Televallo (576p) | https://5cbd3bc28341f.streamlock.net:444/televallo/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Television Aranda de Duero (720p) | https://cloud.streamingconnect.tv/hls/telearanda/telearanda.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Televizija E (720p) | https://stream.castr.com/6ab37887230ab3cb17e0e5c6/live_6afb8120b72011f18b96d98dc1bdb4ff/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Televizija Urslja (1080p) [Not 24/7] | http://ott.sgn.net/hls/tvurslja.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TIS TV (720p) | https://cdn10.live-tv.cloud/riood/tisod-abr/riood/tisod720/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tisza TV (576p) [Not 24/7] | https://www.tiszatv.hu/onlinetv/tiszatv_1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Budakalasz (1080p) [Not 24/7] | https://stream.streaming4u.hu/TVBudakalasz/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Liptov (1080p) | http://95.105.255.137:1935/tvturiec/tvliptov.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Lux (Slovakia) (720p) [Not 24/7] | https://stream.tvlux.sk/lux/ngrp:lux.stream_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Panon (648p) | https://stream2.nmih.hu:4102/live.m3u8 | HTTP 404 | open |
| TV Szentendre (1080p) [Geo-blocked] | https://stream.streaming4u.hu/TVSzentendre/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV7 Triveneta (562p) | https://www.gruppotv7.com:8090/hls/ireporter.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV8 (Slovakia) (576p) | http://109.74.145.11:1935/tv8/ngrp:tv8.stream_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVL (720p) [Not 24/7] | https://live.mariatvcdn.com/mariatvcdn/70564e1c6884c007c76f0c128d679eed.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVModum (720p) | https://cdn010.panaccess.com/5677_streams/TVMODUM/index.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TVR La Rioja (360p) [Not 24/7] | https://5924d3ad0efcf.streamlock.net/riojatv/riojatvlive/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVRS (576p) [Not 24/7] | http://wms.shared.streamshow.it:1935/tvrs/tvrs/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vremya (720p) | https://cdn4.skygo.mn/live/disk1/Vremya/HLSv3-FTA/Vremya.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| VTV Mor (360p) | https://cloudfront44.lexanetwork.com:1344/freerelay/morvtv.sdp/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Dortmund (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2018022-b/wdrlz_dortmund/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Fernsehen Köln (720p) [Geo-blocked] | https://wdrlokalzeit.akamaized.net/hls/live/2023550-b/wdrlz_koeln/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| XON (480p) [Not 24/7] | http://ms2.mx-cd.net/tv/EdeTV.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Abzy Dhakad (480p) | https://d2lk5u59tns74c.cloudfront.net/out/v1/4fe6ab07a13543d6bdb2ec63b3e2df44/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Asianet News Telugu Ⓨ | https://www.youtube.com/@AsianetNewsTelugu/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Filamchi Bhojpuri (1080p) | https://epiconvh.akamaized.net/live/filamchi/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HSTV (720p) | https://live.castmaxcloud.com/live/hstv.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Metro TV (India) (1080p) | https://mercury.streambridge.link:8042/telugu/metrotv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Namdhari (404p) [Not 24/7] | https://namdhari.tv/live/sbs1.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| News18 Lokmat | https://nw18live.cdn.jio.com/bpk-tv/News18_Lokmat_NW18_MOB/output01/index.m3u8 | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| News18 Telugu Ⓨ | https://www.youtube.com/@News18Telugu/live | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| News18 UP Uttarakhand | https://nw18live.cdn.jio.com/bpk-tv/News18_UP_Uttarakhand_NW18_MOB/output01/index.m3u8 | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Parvasi TV (720p) | https://yuppnimrestreammum.akamaized.net/181224/smil:pravasi.smil/playlist.m3u8?hdnts=st%3D1735898689~exp%3D1835898688~acl%3D%2A~hmac%3Df5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (variant HTTP 404). |
| Sony Marathi | https://cloudplay-sonyliv.pages.dev/marathi.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Max (HD Feed) | https://cloudplay-sonyliv.pages.dev/maxhd.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony Max (SD Feed) | https://cloudplay-sonyliv.pages.dev/max.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sony SAB (HD Feed) | https://cloudplay-sonyliv.pages.dev/sabhd.m3u8 | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Starnet (480p) | https://5a1178b42cc03.streamlock.net/8220/8220/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VCV (720p) [Not 24/7] | https://5a1178b42cc03.streamlock.net/8210/8210/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Barbie and Friends | https://api-ott-mat-bf.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=100&partner=vizio_syndication&device_id=%7BADID%7D&us_privacy=%7BUSPRIVACY%7D&lmt=%7BLMT%7D&ifa_type=%7BIFATYPE%7D&app_bundle=%7BAPP_BUNDLE%7D&app_name=%7BAPP_NAME%7D&app_store_url=%7BAPP_STORE_URL%7D&app_domain=%7BDOMAIN%7D&device_height=%7BHEIGHT%7D&device_width=%7BWIDTH%7D&device_make=%7BDEVICE_MAKE%7D&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQzNjExNDg4MDl9 | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 400). |
| Biznet Kids (1080p) | http://livestream.biznetvideo.net/biznet_kids/smil:kids.smil/index.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bravo! Kids TV | https://streaming.radiohub.hr/RadioHub_WEB_streaming/BHWUC27pGZ/3.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel | http://212.10.107.47:9981/stream/channelid/875419046?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel | https://webstream.odjezdy.online/CZ/Disney/video.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney Channel EMEA (576p) | http://5.57.74.130/Disney/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Disney International HD (1080p) | http://58.147.140.106:8000/play/a0bi/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Disney XD | https://tvh.cyn.cz/stream/channelid/366863693?profile=pass | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Giggle Mug (576p) | https://tvsen3.aynaott.com/uYpFg3RV/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Hot Wheels Action | https://api-ott-mat-bf.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=918&partner=vizio_syndication&device_id=%7BADID%7D&us_privacy=%7BUSPRIVACY%7D&lmt=%7BLMT%7D&ifa_type=%7BIFATYPE%7D&app_bundle=%7BAPP_BUNDLE%7D&app_name=%7BAPP_NAME%7D&app_store_url=%7BAPP_STORE_URL%7D&app_domain=%7BDOMAIN%7D&device_height=%7BHEIGHT%7D&device_width=%7BWIDTH%7D&device_make=%7BDEVICE_MAKE%7D&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQzNjExNDg4MTB9 | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 400). |
| Lale | https://ext.cdn.nashnet.tv/228.0.0.50/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Logos TV Kids (720p) [Not 24/7] | https://streamer1.streamhost.org/salive/logoskidsH/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lucas & Friends | https://app.viloud.tv/hls/channel/01e3b17a3605b7c0389411ae3d5dfd6e.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| M-Net Kids (720p) | http://ares.mnet.mk/hls/mnet-kids.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nick Jr. | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586s2u2x2b4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nickelodeon | http://45.189.151.7:8000/play/a00n/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nicktoons (Romania) (576p) | http://91.235.165.117:8001/play/a061/index.m3u8 | HTTP 404 | open |
| Pooya TV (1080p) | https://ncdn.telewebion.ir/pooya/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Pooya TV Plus (576p) | https://ncdn.telewebion.ir/javaneh/live/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TG Junior | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | open |
| TG Junior | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TG Junior | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-5f123330eca6a20040b328e8/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TiJi (576p) | https://live-3.otcnet.ru/Tiji/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Toonee | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586s213x2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| True Spark Jump | https://playlist.xtemus.com/play.php?ch=t256y454t415c41586s213y2 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Arberia 3 Femije (720p) | https://ssh101.bozztv.com/ssh101/rtvarberia3/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| VTV (Indonesia) (720p) | https://flv.intechmedia.net/live/ch107.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| สงครามโทรจัน - เมื่อกรุงทรอยต้องล่มสลายเพราะแอปเปิ้ลลูกเดียว | https://youtu.be/JQxe3rv5DPA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ยูเครน - รัสเซีย เหตุการณ์ขัดแย้ง 1,000 ปี | https://youtu.be/IrA4fNgd8Hk | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ชีวิต(ไม่)ลับของอัลเบิร์ต ไอน์สไตน์ (1879 – 1955) | https://youtu.be/8MsZNhxwLs8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| สงครามเย็น ปี 1945 - 1991 | https://youtu.be/0NIom_KOQ-E | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม 2001 a Space Odyssey | https://youtu.be/J1rebYoYrqY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 3 ผู้นำฝ่ายอักษะใน WW2 - Hirohito Mussolini Hitler | https://youtu.be/dPiqpiISXJY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 30A Loomered TV | https://30a-tv.com/loomer.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Adolf Hitler - ช่วงชีวิตวัยหนุ่ม Part 1 | https://youtu.be/nX3DUDN5tXY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Animal Planet Latin America HD (1080p) | http://200.50.155.180:8010/play/animal/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Benito Mussolini - ลาออกจากครูเพื่อยึดประเทศ | https://youtu.be/lpzyhi0pKRw | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CETV-3 | http://38.75.136.137:98/gslb/dsdqpub/cetv3.m3u8?auth=%5Bredacted%5D | html page, not a stream | dropped — Dropped: candidate failed deep probe (connection refused). |
| CGTN Documentary English Ⓢ | https://news.cgtn.com/resource/live/document/cgtn-doc.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Charlie Chaplin - ชีวิตที่(ไม่)ตลกของราชาตลก | https://youtu.be/u3E1lSuDPIw | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Che Guevara จากหมอสู่นักปฏิวัติ | https://youtu.be/JeCpEsY14UM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Communist Leader - รวมผู้นำโลกคอมมิวนิสต์ตอนที่ 1 | https://youtu.be/PAR5n0Ha62g | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Crime Scene TV | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-685f150c593aba51f211823f/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Discovery Familia | http://200.115.120.1:8000/play/ca053 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Family (DFC) | http://nocable.cc:8080/Darrenshannon76@2.0/Darrenshannon76@2.0/57347 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-614e286b2bac097ffd6fd6ab/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-614e286b2bac097ffd6fd6ab/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Documentary+ | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-614e286b2bac097ffd6fd6ab/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eko TV (720p) | https://ext.cdn.nashnet.tv/228.0.1.60/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| EXC TV (720p) [Not 24/7] | https://vcp.myplaytv.com/explosioncreativa/explosioncreativa/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Fight Club - มนุษย์ ถูกพิพากษาให้มีเสรีภาพ | https://youtu.be/jLKRW3pYPkg | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| George Orwell - สู้เผด็จการด้วยปลายปากกา | https://youtu.be/nXeXBLG2sLA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hirohito - เส้นทางชีวิตจักรพรรดิและบทบาทในสงครามโลกครั้งที่ 2 | https://youtu.be/qzT393p6DZg | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hitler Rise to Power - วิธีสร้างอาณาจักรไรซ์ที่ 3 | https://youtu.be/PYtzogoRD3w | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Joseph Goebbels จอมวางแผนแห่งนาซี | https://youtu.be/M9t0NmQjSz0 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Karl Marx - ชีวิต อุดมการณ์ และความตาย | https://youtu.be/y1z-o_RpWCQ | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Korean War ปี 1945-1953 สงครามที่ถูกลืม | https://youtu.be/gBk5Q3KKwUA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Michael Faraday - จากลูกจ้างเย็บหนังสือสู่นักวิทยาศาสตร์ผู้ยิ่งใหญ่ | https://youtu.be/rhOZ4zt7biY | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic | http://nocable.cc:8080/Darrenshannon76@2.0/Darrenshannon76@2.0/46722 | HTTP 444 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic | https://live-fi.tvkaista.net/national-geographic/live.m3u8?hd=true | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| National Geographic Finland Ⓖ | https://live-fi.tvkaista.net/national-geographic/live.m3u8?src=freetv | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nature Moments | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-69a524507c245b3390e8a4dc/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Oppenheimer - ชีวิตแสนอาภัพของบิดาปรมาณู | https://youtu.be/G5-7A7ZpA4g | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Podcast เจ้าแห่งการโฆษณาชวนเชื่อ เกิบเบิล | https://youtu.be/DO-vFMIgjic | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pol Pot - กำเนิดพลพต และเขมรแดง Part 1/2 | https://youtu.be/OC4XM7Lz1u0 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Pol Pot - อวสานเขมรแดง Part 2/2 | https://youtu.be/rb2FT7kXs_o | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Germany (1080p) | https://b6244e915ee04a5aa758e863a55a6a3d.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6217/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Italy (1080p) | https://546609034c0e41d7b5852dd870ddb53b.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6216/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Crime Series Spain (1080p) | https://4ac0fe739f05408abf89ce151aced344.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6220/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Séries Crime (720p) | https://1ffd245e4d30495e9b006502a155479e.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6214/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RT Documentary (1080p) [Geo-blocked] | https://rt-rtd.rttv.com/dvr/rtdoc/playlist.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Saigo Takamori - The Last True Samurai | https://youtu.be/g8IF2HANOgs | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sigmund Freud - ชายผู้ค้นพบจักรวาลแห่งจิตใต้สำนึก | https://youtu.be/DrG8_YtOma4 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Space Race - เมื่อนักวิทย์นาซีกลายเป็นผู้ก่อตั้งนาซ่า (1946-1969) | https://youtu.be/UyW13x1I_28 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Taxi Driver(1976) | https://youtu.be/f7nJd4vBtWg | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Curious Case of Benjamin Button | https://youtu.be/x4bblA2wARA | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Dark Knight - นี่คือหนังซุปเปอร์ฮีโร่ที่ดีที่สุด ? | https://youtu.be/s4hqxRMH3Lw | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม The Green Mile | https://youtu.be/CpoFUBsRwoI | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Iran - Iraq War(1979 - 1988) อิหร่านและอิรัก Vol. 1 | https://youtu.be/AWFean2L34Q | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Iran - Iraq War(1979-1989) - จุดจบสงครามอิหร่าน อิรัก Vol. 2 | https://youtu.be/HrPcFtg8wVQ | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| เพราะความหวังของคนไม่มีวันหมดอายุ The Shawshank Redemtion | https://img.youtube.com/vi/css1RDMDZkA/mqdefault.jpg https://youtu.be/css1RDMDZkA | invalid URL | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tommaso Buscetta - ชายผู้ล้มอาณาจักร Cosa Nostra แห่งซิซิลี | https://youtu.be/JxB3VWoVuw8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vietnam War 1858-1975 - สงครามเวียดนาม | https://youtu.be/LIgKC3Z5P-0 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ค้นหาแง่มุม Walter Mitty - วิธีสร้างคุณค่าให้ตัวเอง | https://youtu.be/w0ggPKRStbM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Winston Churchill - ฮีโร่ หรือวายร้าย | https://youtu.be/nFcbdl1N6MM | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 11 TV [Geo-blocked] | https://live-dangal2.akamaized.net/liveabr/playlist.m3u9 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Новое телевидение (576p) [Not 24/7] | http://serv25.vintera.tv:8081/novoetv/nov_tv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AKTV (1080p) [Not 24/7] | https://akativi.siar.us/live/akativi.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al-Naeem TV | http://37.238.136.61/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Alwesam TV (1080p) | https://stream.addresses-sat.com/Alwesam/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Amouzesh TV (576p) | https://ncdn.telewebion.ir/amouzesh/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Ara TV (720p) | https://ncdn.telewebion.ir/ara/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Astha TV (1080p) | https://hgmtv.com:2020/hls/asthalive/asthalive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Atambua TV (720p) | http://122.248.43.242:1935/ATAMBUATV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AVA Media (1080p) | http://hlspackager.akamaized.net/live/DB/AVA_TV/HLS/AVA_TV-avc1_2500000=10002,mp4a_128000=20000.m3u8 | quarantined: HTTP 400 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bac Ninh TV (720p) | https://stream.thingnet.vn/live/smil:BTV.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Batam TV (480p) [Not 24/7] | http://122.248.43.242:1935/BATAMTV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bir TV (720p) | https://edge.taksimbilisim.com/birtv/bant1/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bread TV (720p) | https://video.bread-tv.com:8091/hls-live24/online/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BRTV (Indonesia) (720p) | https://5bf7b725107e5.streamlock.net/brtv/brtv/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Cao Bang TV (480p) | http://118.107.85.4:1935/live/smil:CRTV.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-1 HD (1080p) | http://69.30.245.50/live/cctv1.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CCTV-4K HD (1080p) | http://198.204.240.250:82/live/cctv4k.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 9 (Myanmar) (720p) | https://mmtvs.exliatycl.online/channel9/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Davika TV (480p) | https://5bf7b725107e5.streamlock.net/davika/davika/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| dTVi | https://e.siar.us/live/dtvi.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Dubai TV International (1080p) | http://185.9.2.18/chid_139/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Erzurum Web TV (720p) | https://win29.yayin.com.tr/erzurumwebtv/erzurumwebtv/iptvdelisi.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Golkhane Tv (720p) | https://ncdn.telewebion.ir/golkhane/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Guangdong Satellite TV [Not 24/7] | https://h5cul1yar48um3t.wcetv.com/hls/gdsatellite.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hang Meas HDTV | http://clive.malisresidences.com:1935/hmcine/_definst_/smil:hmcine.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HLAW-DTV (360p) [Not 24/7] | http://andong.webcasting.co.kr/live/mbc/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HLDQ-DTV (406p) [Not 24/7] | http://61.85.197.53:1935/jtv_live/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 77 | http://70.39.201.210/gatt?id=gat%3A%3Ahoy77 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB 1 (1080p) | https://ncdn.telewebion.ir/tv1/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| IRIB 2 (1080p) | https://ncdn.telewebion.ir/tv2/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| IRIB UHD (2160p) | https://ncdn.telewebion.ir/faratar/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Jibek Joly HD (1080p) | https://stream.qazcdn.net/ex6r514/jjtv/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| JTV (720p) | http://122.248.43.242:1935/JTVSURABAYA/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Madura (480p) [Not 24/7] | http://122.248.43.242:1935/JTVMADURA/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JTV Malang (480p) | http://122.248.43.242:1935/JTVMALANG/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kaifa TV (576p) | http://82.212.74.2:8000/live/7311.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Kanal 3 (1080p) [Not 24/7] | https://live.artidijitalmedya.com/artidijital_kanal3/kanal3/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kantipur TV SD (1080p) | https://ktvhdsg.ekantipur.com:8443/high_quality_85840165/hd/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KTV (Indonesia) (720p) | https://flv.intechmedia.net/live/ch118.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LabbaykTV (720p) | https://ncdn.telewebion.ir/labbayk/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Lotus TV (720p) | https://cdn4.skygo.mn/live/disk1/Lotus/HLSv3-FTA/Lotus.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| MBC Net (480p) [Geo-blocked] | http://mytv.dothome.co.kr/ch/catv/28.php | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MDTV (1080p) | https://wahyu1ptv.pages.dev/MDTV-HD.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MGSTV (360p) [Not 24/7] | https://mgstv.siar.us/live/mgstv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| My TV (Bangladesh) (480p) | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/mytv-up-off.stream/live-orgin/mytv-up-off.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Đồng Nai 1 (360p) [Not 24/7] | http://118.107.85.4:1935/live/smil:DNTV1.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Đồng Nai 2 (576p) [Not 24/7] | http://118.107.85.4:1935/live/smil:DNTV2.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| NHK Kishou Saigai (360p) [Not 24/7] | https://newssimul-stream.nhk.jp/hls/live/2010561/nhknewssimul/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTV (Bangladesh) (720p) | https://tvsen5.aynaott.com/xV4jEKf3D9zc/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Padang TV (720p) [Not 24/7] | http://122.248.43.242:1935/PADANGTV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Palestinetv (720p) | https://ncdn.telewebion.ir/palestine/live/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Puja TV Aceh (1080p) [Not 24/7] | https://pujatv.siar.us/live/pujatv.m3u8 | HTTP 404 | open |
| Razavi TV (720p) | https://ncdn.telewebion.ir/razavi/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RBTV Jogja (1080p) [Not 24/7] | https://official.rbtvjogja.tv/live/mychannel.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Roya TV (720p) | https://ncdn.telewebion.ir/iribu/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RRI Net (1080p) | https://private-streaming.rri.go.id/memfs/6f77c7b5-feb2-4935-9f89-e7e9fca0a54a_output_0.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Salamat TV (576p) | https://ncdn.telewebion.ir/salamat/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Sampit TV (720p) [Not 24/7] | https://sampit-tv.siar.us/live/sampit-tv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sarbedaran TV (720p) | https://ncdn.telewebion.ir/sarbedaran/live/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Selaparang TV (720p) [Not 24/7] | https://selaparangtv.siar.us/live/selaparangtv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sepehr TV (720p) | https://ncdn.telewebion.ir/sepehr/live/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Simpang5 TV (360p) [Not 24/7] | http://122.248.43.242:1935/SIMPANG5TV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SMTV (720p) | https://e.siar.us/live/smtv.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Sozcu TV (1080p) | https://raw.githubusercontent.com/yaskar661-lgtm/stream/refs/heads/main/filbox/szchd.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sriwijaya TV (720p) [Not 24/7] | https://sriwijayatv.siar.us/live/sriwijayatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Star TV (Mongolia) (1080p) | https://cdn4.skygo.mn/live/disk1/Star/DASH-FTA/Star.mpd | HTTP 404 | open |
| STV (Indonesia) (720p) [Not 24/7] | http://122.248.43.242:1935/SAMARINDATV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sultra TV (720p) [Not 24/7] | http://122.248.43.242:1935/SULTRATV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Surau TV | https://wahyu1ptv.pages.dev/SurauTV-HD.m3u8 | quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TechStorm (720p) [Geo-blocked] | https://cdn-telkomsel-01.akamaized.net/Content/HLS/Live/channel(abe4ead2-1a88-4330-9f41-382fcf94bba2)/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tegar TV Lampung (480p) | http://wms.klikhost.com:1935/tegartv/tegartv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tehran TV (1080p) | https://ncdn.telewebion.ir/tehran/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tekyemadahi | https://ncdn.telewebion.ir/tekyemadahi/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TGRT Belgesel TV (576p) [Not 24/7] | https://b01c02nl.mediatriple.net/videoonlylive/mtsxxkzwwuqtglive/broadcast_5fe462afc6a0e.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Timor TV (1080p) | http://122.248.43.242:1935/TIMORTV/_definst_/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tolo TV | https://tgn.bozztv.com/eshgtv-dvrfl05/gin-tolohd/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TRT 3 | https://tv-trt3.live.trt.com.tr/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Maldives | https://customer-ujex1meek7koqd9x.cloudflarestream.com/9e93379c0d46ee588b99263d95bd9c42/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV8 (Turkiye) (1080p) | https://tv8.daioncdn.net/tv8/tv8.m3u8?app=7ddc255a-ef47-4e81-ab14-c0e5f2949788&ce=3 | quarantined: playlist only, HTTP 401 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TVA Nava (720p) | https://ncdn.telewebion.ir/nava/live/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TVKU (720p) | https://tvku.tv/hlsstream/hls/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Videoland Max TV | http://70.39.201.210/gatt?id=gat%3A%3Avideoland-yule | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ViuTVsix | http://70.39.201.210/gatt?id=gat%3A%3Aviutv6 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Workpoint TV (1080p) | https://rumble.com/live-hls-dvr/QK6l2_u7Kds/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| YOY International (576p) | https://gist.githubusercontent.com/iptvonlinetv/8a6b2f12e5e968537378f1245cea02c9/raw/78bf84476f8e24cc8ea9d5ac24855078c61b18db/udp305.575.530:3030.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ZooMoo Asia (1080p) | https://cdn4.skygo.mn/live/disk1/Zoomoo/HLSv3-FTA/Zoomoo.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 5 minut tishiny (1080p) | https://cdn-dvr.ntv.ru/5_minut_tishiny/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Az Corazon (720p) | http://200.115.120.1:8000/play/ca020/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mega Ficcion (1080p) | http://15.204.196.147:22880/MEGAFICCION-MEGAMEDIA-EE.UU-PROVEEDOR/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mir Seriala (576p) | http://176.118.197.101/MirSeriala/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Novela Channel (720p) [Not 24/7] | https://video1.getstreamhosting.com:1936/8284/8284/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Perviy otdel (1080p) | https://cdn-dvr.ntv.ru/Perviy_otdel/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Saphire (1080p) | http://77.232.131.211/Sapfir/manifest.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Serie Max (720p) | https://video1.getstreamhosting.com:1936/8330/8330/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shef (1080p) | https://cdn-dvr.ntv.ru/Shef/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Skoraya pomoshch (1080p) | https://cdn-dvr.ntv.ru/Skoraja_pomosh/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Videoland Drama | http://70.39.201.210/gatt?id=gat%3A%3Avideoland-drama | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Amar Bangla Digital | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/amardigital.stream/playlist.m3u8 | HTTP 404 | open |
| Mon Bangla | http://115.187.41.216:8080/hls/montvbangla/2_1/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| AM Canal | https://streaming.bitsur.cl:3534/live/vdo1102live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Atacama TV | https://v2.tustreaming.cl/atacamatv/tracks-v1a1/mono.ts.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Aysen TV (720p) | https://v1.tustreaming.cl/aysentv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cadena 103 (720p) [Not 24/7] | http://arcast.net:1935/cadena103/cadena103/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cajamarca TV (720p) | https://live-evg8.tv360.bitel.com.pe/bitel/cajamarcatvSRT/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 10 Cordoba | https://stream.arcast.net:4443/canal10/ngrp:canal10_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 15 Teleor (720p) | https://ares.disfrutaenlared.com:1936/activatv/activatv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 de Ushuaia (1080p) | https://nd106.republicaservers.com:4433/hls/c6611/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 2 Misiones (1080p) | https://nd106.republicaservers.com:4433/hls/canal2misioness/index.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 4 (Uruguay) (1080p) | http://186.33.57.100:8000/play/a2s8/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 5 Del Pueblo [Not 24/7] | https://stmv4.voxtvhd.com.br/canal5pueblo/canal5pueblo/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 56 Quiero TV (720p) | http://45.5.118.152:8000/play/a08z/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 74 San Antonio | https://eu1.servers10.com:8081/8050/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 9 Litoral (720p) | https://stream.arcast.live/ahora/ahora/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Calima TV (720p) | https://movil.ejeserver.com/live/calimatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Libras (720p) | https://canallibras-stream.ebc.com.br/mux_video_ts/index-1.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal RCN (1080p) | http://38.134.250.110:8000/play/a00i/index.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Duran TV (480p) [Not 24/7] | https://cloudvideo.servers10.com:8081/8074/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| El Radar (720p) | https://video.ipstream.cl:3459/hybrid/play.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Juntos TV (Chile) (720p) | https://video.juntostvchile.cl:8879/hls/web-jntv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Latina Podcast (720p) | https://redirector.rudo.video/hls-video/plus226/latina4/latina4.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Norte TV (720p) [Not 24/7] | https://ntvcanal7.com.ar:81/dash/stream.mpd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Oasis Television (720p) [Not 24/7] | http://vcp1.myplaytv.com/oasistv/oasistv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Panc TV (720p) [Not 24/7] | https://panel.host-live.com:19360/20004/20004.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Panche Television | https://vs20.live.opencaster.com/panche_3c70d368/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RA Television (720p) | https://183.giatvcdn.com/ssh101/ssh101/ratvbol/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Red America TV (1080p) | https://edge.enhdtv.com/redamerica/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Red Rubi (720p) | https://59d39900ebfb8.streamlock.net/asiesmipueblo/asiesmipueblo/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rede CNT Salvador (576i) | http://168.205.87.198:8555/live/1368/123456/150.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rial TV (720p) | https://5eaccbab48461.streamlock.net:1936/8124/8124/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTV (Ecuador) (720p) [Not 24/7] | https://sv72.ecuaradiotv.net/rtvhd/live/manifest.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| San Pedro TV (1080p) [Not 24/7] | https://iptv.ixfo.com.ar:30443/live/sanpedrotv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SESC TV (1080p) | https://slbps-ml-sambatech.akamaized.net/samba-live/2472/7424/8a00fe7cc36ac263b2c3e9324497d5ff/video/93a9920d-1b24-4c5e-a7d2-63d5489f59b5_index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Somos TV (720p) [Not 24/7] | https://vcp3.myplaytv.com/somostv/somostv/playlist.m3u8 | HTTP 404 | open |
| Telefe Internacional (1080p) | http://200.115.120.1:8000/play/ca016/index.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telefuturo (Paraguay) (1080p) | http://158.172.217.18:8000/play/a0ns/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telemar | https://cloudpro.servidoresdestream.com:8081/8020/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telenord (Argentina) (1080p) [Not 24/7] | http://www.coninfo.net:1935/previsoratv/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TIV Television (720p) | https://videohd.live:19360/8008/8008.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TransMedia (720p) | https://edge.enhdtv.com/8064/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV A Folha (720p) | https://video01.logicahost.com.br/tvafolha/tvafolha/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Andes (720p) [Not 24/7] | https://vcp3.myplaytv.com/tvandes/tvandes/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Bahia (1080i) | http://hls1.sua.tv/live/globotvbahiafhdbr2/s.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Modelo (720p) | https://video09.logicahost.com.br/tvmodelo/tvmodelo/playlist.m3u | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Pantanal MS (360p) [Not 24/7] | https://5a2b083e9f360.streamlock.net/tvpantanal/tvpantanal.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Paraense (720p) | https://video09.logicahost.com.br/tvparaense/tvparaense/playlist.m3u | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Rivera [Not 24/7] | https://movil.ejeserver.com/live/tvrivera.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sim Cachoeiro (720p) | https://5cf4a2c2512a2.streamlock.net/8104/8104/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sim São Mateus (720p) | https://5cf4a2c2512a2.streamlock.net/8236/8236/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Sul Bahia (320p) | https://live.cdn.upx.com/00046/myStream.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| TVC-Rio | https://video05.logicahost.com.br/comunitariario/comunitariario/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ultra Casanare TV (1080p) [Not 24/7] | https://eu1.servers10.com:8081/8072/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| USIL TV (1080p) | https://eu1.servers10.com:8081/8162/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Veo Television | https://movil.ejeserver.com/live/veotv.m3u8 | HTTP 404 | open |
| Zaracay TV (1080p) [Not 24/7] | https://video2.makrodigital.com/zaracay/zaracay/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Antena TV (1080p) | https://5ca9af4645e15.streamlock.net/grd/videogrd/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Asi Sucede Guanajuato (720p) [Not 24/7] | https://stream.oursnetworktv.com/latin/encoder13/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Aviva TV (288p) [Not 24/7] | https://video.misistemareseller.com/atvhonduras/atvhonduras/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Az Mundo (1080p) | http://15.204.142.109:22880/DIRECTV-ARGENTINA-AZMUNDO/INTERNACIONAL/video.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BD Television (720p) | https://stream.oursnetworktv.com/latin/telegtmb/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BTV Panama (720p) [Not 24/7] | https://stream.oursnetworktv.com/latin/btvpanama/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| California Medios TV (720p) | https://s5.mexside.net:1936/medios/medios/playlist.m3u8 | HTTP 404 | open |
| Canal 13 Bajio (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_1c690d40dfb711eeabd66ba1b9ba93a1/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Campeche (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_38c14fb0dfbd11ee8847c303f3096501/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Chiapas (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_55784330f36711ee97a7a19a8448730c/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Guadalajara (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_fa0ed380dfbe11eeabd66ba1b9ba93a1/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Michoacan (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_0424eb20dfbf11ee821911a0b6ba5091/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Oaxaca (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_0bd65ed0dfbf11ee848c53d8a686e201/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Puebla (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_19c1e870dfbf11eeadd41749c3286f4a/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Tapachula (720p) [Not 24/7] | https://stream-207963.castr.net/65313d270e749722b6474684/live_2b589fc0dfbf11ee9ce13534ca2a46c3/index.fmp4.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 15 El Zamorano [Not 24/7] | https://vdo.tecnoservix.stream:3007/live/canal15zamoranolive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 28 (720p) [Not 24/7] | https://stream.castr.com/653d77dcde70014f52ad1e19/live_bf24d4208d8611eeb116dbe87aa63be0/rewind-3600.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 30 Cintalapa (720p) [Not 24/7] | https://rpn3.bozztv.com/ssh101/ssh101/canal30mx/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 32 STO (720p) [Not 24/7] | https://s.emisoras.tv:8081/stocanal32hn/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 (Nicaragua) (480p) [Not 24/7] | http://138.117.4.70:8075/Canal06_CooTel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 6 Panadish (720p) | https://stream.meteorito.cloud:1947/canal6/smil:canal6.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 7 Boaco (1080p) [Not 24/7] | https://cdn.amixtv.com/c7boaco/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Cvision (720p) [Not 24/7] | https://stream.cvision.live/cvision_stream.m3u8 | html page, not a stream | open |
| Canal Visof (720p) | https://stream.oursnetworktv.com/latin/Visof/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 82 | https://service.webvideocore.net/CL1olYogIrDWvwqiIKK7eBmnWbRkKKsu3nqabm9GlX02JOj3CDNXzodJMDEN2dk3/a_bq9clxfbupwg.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Del Pueblo TV [Not 24/7] | https://vdopanel.jlahozconsulting.com:3869/hybrid/play.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Despierta TV (1080p) [Not 24/7] | https://video2.lhdserver.es/despiertatv/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jacal Canal 5 (720p) [Not 24/7] | https://stream.oursnetworktv.com/latin/jacaltv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| LTV (720p) [Not 24/7] | https://5e85d90130e77.streamlock.net/6022/6022/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Multivision Canal 3 (720p) [Not 24/7] | https://stream.digitalgt.com:3136/live/multivisionlive.m3u8 | HTTP 404 | open |
| Musavision (1080p) | https://cnn.hostlagarto.com/musavisiontv/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nuestra Imagen TV (720p) | https://live.tvcontrolcp.com:1936/tvnitelevision/tvnitelevision/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Q'hubo TV (410p) [Not 24/7] | https://5e85d90130e77.streamlock.net/6024/6024/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Raly TV (720p) | https://cloudvideo.servers10.com:8081/8072/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RCG TV 2 (360p) [Not 24/7] | https://5caf24a595d94.streamlock.net:1937/stream56/stream56/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTTV (720p) [Not 24/7] | https://cloudvideo.servers10.com:19360/8212/8212.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Católica Canal 40 (1080p) | https://stream.giostreaming.app/canal40/canal40.m3u8 | HTTP 404 | open |
| Ruta 66 TV (1080p) [Not 24/7] | https://edge.livestreaminggroup.info/ruta66tvlive/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SQCS Canal 4 (1080p) | https://video0.rogohosting.com:19360/4982/4982.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Super9 TV (480p) [Not 24/7] | https://tv.radiohosting.online:1936/TV344/TV344/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SVG TV (576p) [Geo-blocked] | https://customer-1drvoydzrkhpnbh4.cloudflarestream.com/64f76b07446d5d8801c4b9f6192ac79b/manifest/video.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telavision (720p) | https://stream.oursnetworktv.com/latin/telaVision/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TELE 4 Ojocaliente (720p) | https://stream.oursnetworktv.com/latin/encoder53/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telecentro (Dominican Republic) (1080p) | https://live2.telemicro.com.do/abr/live/ref-a-live-telecentrocast-1080p/playlist_dvr.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TeleDanli (720p) [Not 24/7] | https://cloud2.streaminglivehd.com:1936/8224/8224/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telefuturo (Dominican Republic) (480p) [Not 24/7] | https://canalesdominicanos.live/s.php?c=023&f=stream.m3u8 | HTTP 424 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Telever (1080p) [Not 24/7] | https://soportedvb.click:3413/live/televerlive.m3u8 | HTTP 404 | open |
| TEN Canal 10 (720p) [Not 24/7] | https://raw.githubusercontent.com/BellezaEmporium/IPTV_Exception/master/channels/hn/tentv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Transmedia Television Morelia (614p) [Geo-blocked] | http://streamingcws20.com:1935/tmtv/videotmtv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Daja (1080p) | https://stream1.28tv.online/DajaTVCanal48/index.m3u8 | HTTP 404 | open |
| TV Direct 13 (480p) [Not 24/7] | https://oqgdrog4d4rm-hls-live.5centscdn.com/tvdirect/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Florencia (720p) | https://cdn.streamhispanatv.net:3819/live/tvflorecialive.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Guanajuato (720p) | https://stream.oursnetworktv.com/latin/tvguanajuato/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Independencia (1080p) | https://stream.oursnetworktv.com/latin/tvindependencia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV Libertad (720p) | https://stream.oursnetworktv.com/latin/tvlibertad/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVC Network (720p) [Not 24/7] | https://stream.castr.com/643880749cf895435bf8eadf/live_d0b3cf70e24111ed8ed2951b4c7d1b75/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVN (Dominican Republic) (1080p) [Not 24/7] | https://5790d294af2dc.streamlock.net/tvn/tvn/playlist.m3u8 | HTTP 404 | open |
| UDG TV (720p) [Not 24/7] | https://liveos.bytecazt.com/udgtv/streams/cfprivq23akg00a7ke2g_d306m7q9io6g00fsq3cg_.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UNAH UTV (360p) [Not 24/7] | https://live-utv.unah.edu.hn/web/salida.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Viva TV [Not 24/7] | https://cdn.amixtv.com/vivatv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WOW TV (1080p) | https://cdn-edge1.cef-technology.com/wow/wow_tv/playlist.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| XEJ-TDT (614p) | https://stream.oursnetworktv.com/latin/juarez50/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Distrito Comedia (1080p) | http://15.204.142.109:22880/TELEVISA-PROVEEDOR-DISTRITO-COMEDIA/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fora Tedio TV (720p) | https://stmv2.srvif.com/foratedio/foratedio/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Komedia (576p) | http://176.118.197.101/Komediya/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Laff (576p) | https://tvsen3.aynaott.com/UC6a8nsf/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Chat Show Channel (1080p) | https://amg00426-lds-amg00426c11-rakuten-uk-3888.playouts.now.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Albarquel | https://video-auth1.iol.pt/beachcam/bcalbarquel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Boardriders \| Skatepark | https://video-auth1.iol.pt/beachcam/matadouroskate/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Caxias | https://video-auth1.iol.pt/beachcam/caxias/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Comporta | https://video-auth1.iol.pt/beachcam/bccomporta/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Costa de Caparica \| Nova Praia | https://video-auth1.iol.pt/beachcam/bcbarracuda/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Costa de Caparica \| Tarquínio \| Estática | https://video-auth1.iol.pt/beachcam/bctarquinho2/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ericeira \| Reef \| Pedra Branca | https://video-auth1.iol.pt/beachcam/ericeiraspots/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ferreira do Zêzere \| Wake Park | https://video-auth1.iol.pt/beachcam/bccableferreira/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Furadouro | https://video-auth1.iol.pt/beachcam/furadouro/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lisboa \| Belém | https://video-auth1.iol.pt/beachcam/belem/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lisboa - Cais do Sodré | https://video-auth1.iol.pt/beachcam/caisdosodre/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Madeira \| Jardim do Mar | https://video-auth1.iol.pt/beachcam/jardimdomardois/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Madeira \| Paul do Mar | https://video-auth1.iol.pt/beachcam/bcpauldomar2/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Matadouro | https://video-auth1.iol.pt/beachcam/matadouroskatepark/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Peniche \| Cantinho da Baia \| Estática | https://video-auth1.iol.pt/beachcam/bcbalealcantinho/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche \| Lagide \| Cantinho da baía | https://video-auth1.iol.pt/beachcam/lagide/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche \| Supertubos \| Estática | https://video-auth1.iol.pt/beachcam/bcsupertubosfixa/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Peniche \| SuperTubos \| Molhe Leste | https://video-auth1.iol.pt/beachcam/supertubos/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Portimão \| Praia do Amado | https://video-auth1.iol.pt/beachcam/bcamadoportimao/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Portinho da Arrábida | https://video-auth1.iol.pt/beachcam/bcportinho/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Porto \| Carneiro | https://video-auth1.iol.pt/beachcam/bccarneiro/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Porto \| Homem do Leme | https://video-auth1.iol.pt/beachcam/bchomemdoleme/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Amoreira | https://video-auth1.iol.pt/beachcam/bcamoreira/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Calada | https://video-auth1.iol.pt/beachcam/praiadacalada/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Praia da Rocha \| Estática | https://video-auth1.iol.pt/beachcam/bcrochaportimao/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Praia das Moitas | https://video-auth1.iol.pt/beachcam/moitas/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Praia Osso da Baleia | https://video-auth1.iol.pt/beachcam/ossodabaleia/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ria de Aveiro - Murtosa | https://video-auth1.iol.pt/beachcam/murtosa/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| São João do Estoril | https://video-auth1.iol.pt/beachcam/saojoaodoestoril/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| São Lourenço | https://video-auth1.iol.pt/beachcam/saolourenco/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Vagueira \| Areão | https://video-auth1.iol.pt/beachcam/bcareao/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Viana do Castelo \| Afife \| Arda | https://video-auth1.iol.pt/beachcam/bcafife/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| A2i Naija (720p) [Not 24/7] | https://stream.sen-gt.com/A2iNaija/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Alamiya 2 | http://82.212.74.98:8000/live/7815.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Canal 15 (1080p) [Not 24/7] | https://cootv.cootel.com.ni:8095/Canal15_CooTel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Da Vinci Asia Vietnam (1080p) | https://vmttv.dpdns.org/tv360?id=davinci-hd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kentucky Educational Television WKMJ-TV (480p) | https://2-fss-1.streamhoster.com/pl_122/amlst:200914-2942150/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kentucky Educational Television WKPC-TV (480p) | https://2-fss-2.streamhoster.com/pl_132/amlst:200914-1315486/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MCPSS TV (720p) | https://5b200f5268ceb.streamlock.net/MCPSS/MCPSS247.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| PBS KETS [Geo-blocked] | https://ketsdt.lls.pbs.org/out/v1/03c094dbd7874a4a8c3fe9fb10081bdb/index.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KHET (1080p) [Not 24/7] | https://khetdt.lls.pbs.org/out/v1/7ec7903413294b72bb64f83963d8ea9b/index.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS KUON-TV (1080p) [Geo-blocked] | https://kuondt.lls.pbs.org/out/v1/91d8b5ffc5c1453c8a621508a07749a6/index.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBS WNJT (1080p) [Not 24/7] | https://wnjtdt.lls.pbs.org/out/v1/e62efd8d4f92403996425fc389df0ffd/index.m3u8 | empty response | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tele UV [Not 24/7] | https://58fe359775f31.streamlock.net/tvuv/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV UG (1080p) [Not 24/7] | https://5ca3e84a76d30.streamlock.net/universidadgto/videouniversidadgto/playlist.m3u8 | HTTP 404 | open |
| UACJ-TV [Not 24/7] | https://5ca3e84a76d30.streamlock.net/uacj/videouacj/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UMAGTV (720p) | https://tls-cl.cdnz.cl/umag1/ngrp:live_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UNIANDES TV (720p) [Not 24/7] | https://video.compuwebecuador.com:3323/live/uniandeslive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| WPS-TV (360p) | https://2-fss-2.streamhoster.com/pl_120/amlst:203530-1426406/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Abai TV (720p) | https://abaitv-stream.qazcdn.com/abaitv/abaitv/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Afro Magic Channel | https://video1.getstreamhosting.com:1936/8306/8306/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| AlternaTV (720p) [Not 24/7] | https://tv.alterna.ar/web/live.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ATXN3 (1080p) | https://cdn-atxn-01.vos360.video/Content/HLS/Live/channel(c55d1594-ad62-7434-aa17-4d71adb80f99)/index.m3u8 | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-31T19:07:46Z) | dropped — Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| Balchi TV (1080p) | https://rtmpcontrol.com:1936/balchitv-1/ngrp:balchitv-1_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Diaspora TV | https://s1.tvdatta.com:3978/live/diasporatvlive.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| El Sonorense (1080p) [Not 24/7] | https://s5.mexside.net:1936/elsonorense/elsonorense/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ev-tele (720p) | https://playtv4k.live/live/EVTELE/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hakka TV [Not 24/7] | https://h5cul1yar48um3t.wcetv.com/hls/hakkatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hamaika Telebista (1080p) | https://cdn3.wowza.com/1/RERMR282dnU5eE5Z/OHY0dVFs/hls/live/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hmong Star TV (720p) [Not 24/7] | https://livefta.malimarcdn.com/ftaedge00/hmongstartv.sdp/playlist.m3u8 | HTTP 404 | open |
| HRT 3 HD (720p) [Geo-blocked] | https://bpcdnmanprod.nexttv.ht.hr/bpk-tv/HRT3/default/index.mpd | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IRIB 4 (576p) | https://ncdn.telewebion.ir/tv4/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| KRT (1080p) | https://raw.githubusercontent.com/yaskar661-lgtm/stream/refs/heads/main/filbox/krthd.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KulturMD (1080p) | http://58bd5b7a98e04.streamlock.net/medienasa-live/kulturmd_high/playlist.m3u8 | quarantined: HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Mega 2 (1080p) | http://15.204.196.147:22880/MEGA2-MEGAMEDIA-EE.UU-PROVEEDOR/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTA International (576p) [Not 24/7] | https://api.visionip.tv/live/ASHTTP/visiontvuk-entertainment-ntai-hsslive-25f-4x3-MB/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ofogh TV (1080p) | https://ncdn.telewebion.ir/ofogh/live/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Oizmendi Telebista | https://zuzenean.oizmendi.eus/hls/z.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| One Nation TV (720p) [Not 24/7] | https://endour.net/hls/One_nationtv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Online TV Nusantara (720p) [Not 24/7] | https://5bf7b725107e5.streamlock.net/onlinetvnusantara/onlinetvnusantara/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Presumiendo Mexico (720p) | https://60417ddeaf0d9.streamlock.net/telemetrika/smil:telemetrika.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Cuatro 4.2 (1080p) | https://5f2c1b0d880e5.streamlock.net/tv42/tv42.smil/.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TV Vita | https://dash3.antik.sk/live/test_vita/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UAA TV (1080p) | https://5fe2654d6127d.streamlock.net/uaa2/videouaa2/playlist.m3u8 | HTTP 404 | open |
| ANTV (Venezuela) (720p) | http://181.78.8.199:8000/play/a0fo/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ATXN1 (1080p) | https://cdn-atxn-01.vos360.video/Content/HLS/Live/channel(616d6f49-eaec-6f7e-7186-2bbaf66c69c0)/index.m3u8 | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-31T19:07:46Z) | dropped — Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| ATXN2 (1080p) | https://cdn-atxn-01.vos360.video/Content/HLS/Live/channel(f97b5ddc-b7e4-dff8-9f10-8c16d0833639)/index.m3u8 | quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-31T19:07:46Z) | dropped — Dropped after deep re-probe: dns lookup failed; no same-channel replacement in the archive or source copies. |
| Brevard Government Access TV (720p) | https://cdn3.wowza.com/5/cXdyRHF0Z3kxN0k2/brevardfl/G2111_002/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Community 12TV (720p) | https://lin10.isilive.ca/live/gainesville/live/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Congreso de los Diputados 1 (360p) [Not 24/7] | https://congresodirecto.akamaized.net/hls/live/2038274/canal1/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Congreso de los Diputados 2 (360p) [Not 24/7] | https://congresodirecto.akamaized.net/hls/live/2038275/canal2/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Congreso de los Diputados 3 (360p) [Not 24/7] | https://congresodirecto.akamaized.net/hls/live/2038276/canal3/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Congreso de los Diputados 4 (360p) [Not 24/7] | https://congresodirecto.akamaized.net/hls/live/2038277/canal4/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Congreso de los Diputados 5 (360p) [Not 24/7] | https://congresodirecto.akamaized.net/hls/live/2038278/canal5/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Escambia County TV (720p) | https://cpcdn.azureedge.net/ESCAMBIACOFLLIVE1/ESCAMBIACOFLLIVE1/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Lex TV (720p) | https://cdn3.wowza.com/5/M0lyamVmM2JWcjhQ/lfucg/G0264_005/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MBG TV (1080p) | https://stream.convergen.co/mbg_stream/smil:mbStream.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| National Assembly TV (720p) | https://github.com/BellezaEmporium/IPTV_Exception/raw/master/channels/kr/natv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamentsfernsehen 2 (1080p) [Not 24/7] | https://bttv-live-z.r53.cdn.tv1.eu/13014bundestag-hk2/_definst_/live/video/hk2_de.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Parlamentsfernsehen 3 (1080p) [Not 24/7] | https://bttv-live-z.r53.cdn.tv1.eu/13014bundestag-hk3/_definst_/live/video/hk3_de.smil/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PBC TV Channel 20 (720p) | https://pbcvideostreams1.pbc.gov/memfs/1af49f9a-6b90-4ec2-a640-7f65ceebed4a.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| SGTV (1080p) | https://live.seminolecountyfl.gov/live-2/live/stream-1/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| The Parliamentary Channel (720p) [Not 24/7] | https://zns-edge1.streamcomedia.cloud/abr_parliamentarychannel/abr-parliament_streams/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Tweede Kamer: Actualiteitenkanaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/evenementenkanaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Aletta Jacobszaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/alettajacobszaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Enquetezaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/enquetezaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Max van der Stoelzaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/maxvanderstoelzaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Plenaire zaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/plenairezaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Suze Groenewegzaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/suzegroenewegzaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Thorbeckezaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/thorbeckezaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Tweede Kamer: Troelstrazaal (1080p) [Not 24/7] | https://livestreaming.b67buv2.tweedekamer.nl/live/troelstrazaal/index.m3u8?hd=1&keyframes=1&subtitles=live | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 8 Out Of 10 Cats | https://i.mjh.nz/.r/10-eightoutof10cats.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| A Country Practice | https://i.mjh.nz/.r/acountrypractice-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Air Crash Investigations | https://i.mjh.nz/.r/aircrashinvestigations-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Anglers Paradise | https://i.mjh.nz/.r/anglersparadise-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Becker | https://i.mjh.nz/.r/10-becker.m3u8 | quarantined: playlist only, HTTP 400 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Better Homes And Gardens | https://i.mjh.nz/.r/betterhomesandgardens-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Blue Heelers | https://i.mjh.nz/.r/blueheelers-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Blue Light | https://i.mjh.nz/.r/bluelight-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Bondi Rescue | https://i.mjh.nz/.r/cas41-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Border Security Australia | https://i.mjh.nz/.r/bordersecurityaustralia-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Deadly Women | https://i.mjh.nz/.r/10-deadlywomen.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Gecko TV | https://i.mjh.nz/.r/10-geckotv.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Hardcore Pawn | https://i.mjh.nz/.r/10-hardcorepawn.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Home and Away Classics | https://i.mjh.nz/.r/cas26-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Kitchen Nightmares | https://i.mjh.nz/.r/kitchennightmares-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| LIV Golf Replays | https://i.mjh.nz/.r/livgolfreplays-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Medical And Rescue | https://i.mjh.nz/.r/medicalnrescue-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Outback Truckers | https://i.mjh.nz/.r/outbacktruckers-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Surveillance Central | https://i.mjh.nz/.r/surveillancecentral-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| The Christmas Collection | https://i.mjh.nz/.r/thechristmascollection-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| The Real Housewives VAULT | https://i.mjh.nz/.r/therealhousewivesvault-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| The Yorkshire Vet | https://i.mjh.nz/.r/cas33-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Trucking Hell | https://i.mjh.nz/.r/truckinghell-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| True Crime Files | https://i.mjh.nz/.r/truecrimefiles-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Water Rats | https://i.mjh.nz/.r/waterrats-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Winners & Losers | https://i.mjh.nz/.r/winnersnlosers-fast.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Abzy Movies | https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/db8d4eca72d64748a00d0631debf542d/index.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ATN News | https://tvsen6.aynaott.com/da6WMXAk/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ATV USA | http://cdn.live247stream.com/atvusa/tv/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Bangla Vision | https://tvsen5.aynaott.com/tgUzpPc9r6xw/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC World | https://tvsen1.aynaott.com/shn6jGTk/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| beIN SPORTS | https://tvsen6.aynaott.com/beinsports/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Biswa Bangla 24 | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/biswabanglatv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bollywood | http://176.118.197.101/Bollywood_HD/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CCV (480p) | https://5a1178b42cc03.streamlock.net/8212/8212/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel 24 | https://tvsen6.aynaott.com/YrVDF8gujkdh/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery | https://tvsen3.aynaott.com/Zht5VqBb/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Discovery Family | https://tvsen5.aynaott.com/discoveryfamily/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Green Entertainment | https://cdn4.mjunoon.tv:8087/streamtest/166M/chunks.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| JA TV | https://dish.porosh.com.bd/hls/jtvnews.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Jalsha Movies | https://box.bbaria.net:8083/Jalsha_Movie/index.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (connection refused). |
| Kalika TV | http://server.applelive.in/kalikatv/kalikatv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nagorik TV | https://box.bbaria.net/Nagorik_TV/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NFL Network | https://tvsen6.aynaott.com/nfl/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NTV | https://tvsen5.aynaott.com/JHPxHAWonztVucyc4GzF/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Star Sports 2 | https://tvsen7.aynaott.com/ssport2hd/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sun Bangla | http://27.124.71.27/Sun_Bangla/tracks-v1a1/mono.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TNT Sports 1 | https://tvsen5.aynaott.com/asdfadsf/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Willow Extra | http://27.124.71.27/Willow_Extra/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KOLD Tucson AZ | https://s12host2.localnow.api.cms.amdvids.com/v1/master/c189661feba961c19bc5fb60b57879ee9b84548a/config15/kold-xos1-input-1/kold-xos1-input-1-v4.isml/index.m3u8?ads.cdnhost=s12host2.localnow.api.cms.amdvids.com&ads.playbackid=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n1=rule_id&ads.v1=3DD25AFA-F895-4BAA-9D6D-089AAD5E7187-1781621125&ads.n3=qp_content_id&ads.v3=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n4=content_name&ads.v4=KOLD+Tucson+AZ&ads.n21=cust_devicename&ads.v21=desktop_web&ads.n22=channel_id&ads.v22=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n23=h&ads.v23=1080&ads.n24=device_make&ads.v24=&ads.n25=content_provider&ads.v25=kold-tucson&ads.n26=gpp_sid&ads.v26=&ads.n27=channel_brand_id&ads.v27=AMDB013750&ads.n28=did&ads.v28=&ads.n29=content_type&ads.v29=channel&ads.n30=w&ads.v30=1920&ads.n31=channel_ext_id&ads.v31=&ads.n32=channel_name&ads.v32=KOLD+Tucson+AZ&ads.n33=network_name&ads.v33=kold-tucson&ads.n34=device_type&ads.v34=&ads.n35=ua&ads.v35=Mozilla%2F5.0+%28Windows+NT+10.0%3B+Win64%3B+x64%29+AppleWebKit%2F537.36+%28KHTML%2C+like+Gecko%29+Chrome%2F122.0.0.0+Safari%2F537.36&ads.n36=content_custom_2_param&ads.v36=AMDB013750&ads.n37=url&ads.v37=https%25253A%25252F%25252Flocalnow.com%25252Fchannels%25252Fcbs-news-chicago-hyperlocal&ads.n38=content_custom_3_param&ads.v38=channel&ads.n39=channel_corp&ads.v39=Gray+Local+Media&ads.n40=channel_company_id&ads.v40=AMDP500580&ads.n41=app_version&ads.v41=0.0.0&ads.n42=gpp&ads.v42=&ads.n43=app_store_url&ads.v43=&ads.n44=content_producer_name&ads.v44=Gray+Local+Media&ads.n45=us_privacy&ads.v45=1NYY&ads.n46=device_model&ads.v46=&ads.n47=channel_genre&ads.v47=News&ads.n48=dnt&ads.v48=&ads.n49=ifa_type&ads.v49=&ads.n50=app_name&ads.v50=&ads.n51=channel_rating&ads.v51=TV-PG&ads.n52=channel_title&ads.v52=KOLD+Tucson+AZ&ads.n53=channel_language&ads.v53=en&ads.n54=content_livestream&ads.v54=1&ads.n55=ip&ads.v55=187.14.239.54&ads.n56=app_bundle&ads.v56=&ads.n57=content_custom_1_param&ads.v57=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n58=pos&ads.v58=midroll | quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 404). |
| Bloomberg Originals | https://epg.provider.plex.tv/library/parts/608049aefa2b8ae93c2c3a63-61d73c3ca7b7c7f703418518/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | https://epg.provider.plex.tv/library/parts/643054b1fc3be59477853717-61d73c3ca7b7c7f703418518/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Originals | https://epg.provider.plex.tv/library/parts/6430aa45fc3be5947780904e-61d73c3ca7b7c7f703418518/?X-Plex-Token=3RjzW1Q1vovKbmNCUELJ | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Champion TV | https://stream.berosat.live/hls/champion-tv/champion-tv.m3u8 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Business Network (576p) | https://tvsen6.aynaott.com/foxbusiness/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HOY 76 | http://70.39.201.210/gatt?id=gat%3A%3Ahoy76 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MNTV | https://www.khuwemultimedia.com/hls/mntv/mntv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CS History | https://sktv.mxnticek.eu/new/stream.php?ch=CS+History | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Nostalgia (Russia) (576p) | http://176.118.197.101/Nostalgiya/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Retro (576p) | http://176.118.197.101/Retro/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 2M Monde (360p) | https://cdn-globecast.akamaized.net/live/eds/2m_monde/hls_video_ts_tuhawxpiemz257adfc/2m_monde.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 3 Stones TV (240p) [Not 24/7] | https://goliveafrica.media:9998/live/64d21e682fd26/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| A12 TV | https://video1.getstreamhosting.com:1936/8250/8250/manifest.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Maghribia (1080p) | http://185.9.2.18/chid_205/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Al Masriyah (1080p) | http://185.9.2.18/chid_247/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CMTv Kenya (576p) [Not 24/7] | https://goliveafrica.media:9998/live/64ede813cfe1a/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNM TV (720p) [Not 24/7] | https://stream.sen-gt.com/cnmtv/myStream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CRTV (Cameroon) (1080p) | https://10gb1.acangroup.org:1929/crtv/crtv_all/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| GBS TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/647460ac1ddd6/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Great Commission TV | https://stream-server9-jupiter.muxlive.com/hls/gctvghana/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GTN TV (1080p) [Not 24/7] | https://goliveafrica.media:9998/live/644e07abdc1d3/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GTV (Ghana) (540p) | https://g2qd3exjy7an-hls-live.5centscdn.com/gtvghana/ghanaweb.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| HLC TV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/627d06e001aaf/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Kass TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/62f643cdca8cf/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| KassouaTV (720p) | https://playtv4k.live/live/kassouatv/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Luyaa TV (480p) [Not 24/7] | https://goliveafrica.media:9998/live/659e7c6432815/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Mashariki TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/634adc0806f2b/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| MERU TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/628e5c1991061/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| My TV Channel (720p) [Not 24/7] | http://connectiktv.ddns.net:5000/mytvchannel/@mytvchannel/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nice TV Kenya (720p) [Not 24/7] | https://goliveafrica.media:9998/live/64ada04aa7678/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Njata TV (576p) [Not 24/7] | https://goliveafrica.media:9998/live/625816e585a2b/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Ogun State TV (576p) | https://hls-live-media-gc.cdn01.net/mpegts/232076_1278310/gNLf8P8wQsQG5Xo6J_cBuA/1796195571/media_mpegts_0.m3u8 | HTTP 410 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Quest TV (240p) [Not 24/7] | https://media2.streambrothers.com:19360/8028/8028.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Raia TV (720p) [Not 24/7] | https://goliveafrica.media:9998/live/64873b6222c93/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTI 1 (1080p) | https://video1.getstreamhosting.com:1936/8336/8336/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Savane TV | https://savane24.tv:5443/LiveApp/streams/Y4fyif69Q0ll6MeH2190896734859843.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Speedline TV | https://cdn-us-east-prod-ingest-infra-dacast-com.akamaized.net/dbe59037-07a0-4f1c-82a2-7de94b4b62d2/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVC (Nigeria) (1080p) | https://tvce.gridpapaservers.com/TVCSEPT/ngrp:myStream_all/playlist.m3u8 | quarantined: connection refused (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TVI África | https://video-auth4.iol.pt/live_tvi_africa/live_tvi_africa/edge_servers/tviafrica-480p/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| UTV (Kenya) (240p) [Not 24/7] | https://goliveafrica.media:9998/live/62580d78ac508/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Nove3Cinco | http://centova.radios.pt:9522 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Clube Penafiel | http://centova.radios.pt:9476 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Nova 98.9 FM - Porto | http://centova.radio.com.pt:9528 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Nova Era | http://centova.radios.pt:9478 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional | http://streaming.radioregional.pt:8002 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional [Alternativa] | http://streaming.radioregional.pt:8000 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Dance & DJS | http://streaming.radioregional.pt:8064 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Love Songs | http://streaming.radioregional.pt:8058 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Oldies | http://streaming.radioregional.pt:8052 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Portuguesa | http://streaming.radioregional.pt:8040 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Regional Rock | http://streaming.radioregional.pt:8046 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio RTP Antena 1 | https://streaming-live.rtp.pt/liveradio/antena180a/playlist.m3u8 | quarantined: empty HLS playlist (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Rádio RTP Vida | https://streaming-live.rtp.pt/liveradio/vida80a/playlist.m3u8 | quarantined: empty response (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Rádio Universitária do Minho | https://centova.radio.com.pt/proxy/558 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rádio Vale do Minho | http://centova.radio.com.pt:9434 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| FreeTV Drama | https://api-ott-oly-fv.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=19353&partner=vizio_syndication&device_id=%7BADID%7D&us_privacy=%7BUSPRIVACY%7D&lmt=%7BLMT%7D&ifa_type=%7BIFATYPE%7D&app_bundle=%7BAPP_BUNDLE%7D&app_name=%7BAPP_NAME%7D&app_store_url=%7BAPP_STORE_URL%7D&app_domain=%7BDOMAIN%7D&device_height=%7BHEIGHT%7D&device_width=%7BWIDTH%7D&device_make=%7BDEVICE_MAKE%7D&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQ5NjM3MzA4Mjd9 | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 400). |
| BBC World Service | http://a.files.bbci.co.uk/media/live/manifesto/audio/simulcast/hls/nonuk/sbr_low/ak/bbc_world_service.m3u8 | quarantined: variant HTTP 410 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Hala London (1080p) | https://halalondon-live.ercdn.net/halalondon/halalondon.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| NHK World Japan | https://master.nhkworld.jp/nhkworld-tv/playlist/live.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| QVC Style Ⓢ | https://qvcuk-live.akamaized.net/hls/live/2097112/qst/3/3.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| QVC UK Ⓢ | https://qvcuk-live.akamaized.net/hls/live/2097112/qvc/3/3.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Sheffield Live TV (360p) [Not 24/7] | http://tv.sheffieldlive.org/hls/main.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| STV Ⓖ | https://csm-e-stv-eb.tls1.yospace.com/csm/live/139900483.m3u8 | HTTP 400 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Together TV Ⓢ | http://92.114.85.72:8000/play/a0j8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 13 สยามไทย | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2u2y2 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| HAPPY TV | https://playlist.xtemus.com/play.php?ch=t256y454t41574158603v2 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ฟาร์มทีวี HD | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2t233 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| ถิ่นใต้ IPTV | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2u2z2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Media TV | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2t243 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| O shopping | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z2u2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Police TV | https://playlist.xtemus.com/play.php?ch=t256y454t415741586y203 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Police TV (1080p) | https://cdn-th-vip.livestreaming.in.th/policetv/policetv/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Topline | https://playlist.xtemus.com/play.php?ch=t256y454t4157415860303 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| True Shopping | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z2v2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TrueSelect | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z2w2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVD Momo | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z2x2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVD1 | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2t2z2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| V2H2 | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z2z2 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| V2H8 | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z203 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| V2H9 | https://playlist.xtemus.com/play.php?ch=t256y454t415741586z213 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Yateem TV | https://playlist.xtemus.com/play.php?ch=t256y454t415741586s2u213 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 7TV Granada | https://streaming004.gestec-video.com/hls/7TVGRANADA.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 7TV Malaga | https://streaming004.gestec-video.com/hls/7TVMALAGA.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal Luz Televisión | https://5f71743aa95e4.streamlock.net:1936/CanalLuz/enDirecto/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cartaya TV | https://video3.lhdserver.es/cartayatv/live.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Onda Cádiz | https://ondacadiztv.es:30443/octv/directo_multi/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Z (1080p) | https://stream.ztv.zp.ua/hls/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| A3 Bikini | https://playlist.xtemus.com/play.php?ch=t256y454t415941586y21343 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| abc News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u2z213 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Arirang | https://playlist.xtemus.com/play.php?ch=t256y454t415941586y223x2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| BBC World News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u2z233 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u2z243 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Bloomberg Asia | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u2z253 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBSN | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u203w2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Channel News ASIA | https://playlist.xtemus.com/play.php?ch=t256y454t415941586y22353 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Cheddar | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u203x2 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| CNN indonesia | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u20303 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| DW News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u20323 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Fox Business | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u20353 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| NBC News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u213z2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| PIX 11 | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u21313 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RAI News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u21323 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RT News | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u21343 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV5Monde | https://playlist.xtemus.com/play.php?ch=t256y454t415941586u223x2 | html page, not a stream | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Green TV (1080p) | https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/greentv.stream/live-orgin/greentv.stream/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| STS Love (576i) | https://cdn4.skygo.mn/live/disk1/Fashion_TV/HLSv3-FTA/Fashion_TV.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Talanga TV Canal 39 (480p) [Not 24/7] | https://stream.oursnetworktv.com/latin/Tv39Talanga/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| +24 | https://ztnr.rtve.es/ztnr/6108706.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| José Mota (RTVE) | https://rtvelivestream.rtve.es/eventual/gofast/playm4_main.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| RTVE Navidad (RTVE) | https://rtvelivestream.rtve.es/eventual/gofast/playm25_main_dvr.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| +tdp | https://ztnr.rtve.es/ztnr/6712402.m3u8 | HTTP 404 | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Canal 10 Emporda (360p) [Not 24/7] | https://ventdelnord.tv:8080/escala/directe.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Shine TV | https://c.mjh.nz/shine-tv.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 4FUN TV Polonia PL | https://stream.4fun.tv:8888/sd/4fun.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| La Mega Mundial USA | https://server80.servistreaming.com:3477/stream/play.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TVE Internacional Asia-Oceania HD (1080p) [Geo-blocked] | https://rtvelivestream-rtveplayplus.rtve.es/rtvesec/int/tvei_asia_main_1080.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| TVE Internacional Europe HD (1080p) [Geo-blocked] | https://rtvelivestream-rtveplayplus.rtve.es/rtvesec/int/tvei_eu_main_1080.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Sitcom Central | https://dai.google.com/linear/hls/pb/event/n138F0CsRVCgtuMoGGz9WA/stream/2ad2d995-0905-42cf-8c73-8f317a543784:TPE2/master.m3u8?CMCD=mtp%3D1600%2Cot%3Dm%2Csf%3Dh%2Csid%3D%22f3db59e3-1954-4384-a4e0-c4cd5aadbe43%22%2Csu | HTTP 410 | open |
| 10 | https://i.mjh.nz/.r/10-qld.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 7flix | https://i.mjh.nz/.r/7flix-bri.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 7mate | https://i.mjh.nz/.r/7mate-bri.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| 7two | https://i.mjh.nz/.r/7two-bri.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 7two Regional | https://i.mjh.nz/.r/7two-regional.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Seven | https://i.mjh.nz/.r/seven-bri.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Seven Cairns | https://i.mjh.nz/.r/seven-cns.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2027-01-01T16:03:16Z) | open |
| Seven Mackay | https://i.mjh.nz/.r/seven-mky.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Seven Townsville | https://i.mjh.nz/.r/seven-tsv.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Seven Wide Bay | https://i.mjh.nz/.r/seven-wby.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| HR Hessenschau Alemania DE | https://hr-live.ard-mcdn.de/hr/live/hls/de/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| WDR Westdeutscher Alemania DE | https://wdrfsww247.akamaized.net/hls/live/2009628/wdr_msl4_fs247ww/master.m3u8 | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Canal TRO Colombia | https://liveingesta118.cdnmedia.tv/canaltro2live/smil:live.smil/playlist.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 2x2_english | https://mci01.nive.live/18/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 4GTV | https://4gtv.ngrok.app/hls/stream.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Eel Channel | https://mci01.nive.live/28/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Canal 13 Canarias | https://eu1.servers10.com:8081/8316/index.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Este Canal TV | http://stream.estecanaltv.com:8009/live/stream/index.m3u8 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| 10 Comedy | https://i.mjh.nz/.r/10peach-sa.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| 10 Drama | https://i.mjh.nz/.r/10bold-vic.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | dropped — Dropped: candidate failed deep probe (playlist only, HTTP 403). |
| Combat War Channel | https://dp86zvvitxks3.cloudfront.net/10901/88885558/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885558&ads.xumo_streamId=88885558&ads.channelId=88885558&ads.supply_id=10301&withResolution=true&ads.csid=viziowatchfree_us_totalcontentdigitalcombatwar_ssai&ads.caid=TotalContentDigitalCombatWar&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2CDocumentary%2CGV%2CDO&ads._fw_content_language=en&ads._fw_content_rating=tv-14&ads._fw_h_x_country=US&ads.xumo_contentId=1080&ads.xumo_contentName=CombatWar&ads.xumo_providerId=1080&ads.xumo_providerName=CombatWar&ads.xumo_channelName=CombatWar&ads._fw_content_programmer_brand=TotalContentDigitalCombatWar&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=CombatWar&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7BWIDTH%7D&ads._fw_player_height=%7BHEIGHT%7D&ads._fw_is_lat=%7BLMT%7D&ads._fw_us_privacy=%7BUSPRIVACY%7D&ads._fw_app_bundle=%7BAPP_BUNDLE%7D&ads._fw_deviceMake=%7BDEVICE_MAKE%7D&ads._fw_device_model=%7BDEVICE_MODEL%7D&ads._fw_devicetype=%7BDEVICE_TYPE%7D&ads.domain=%7BDOMAIN%7D&ads.gpp=%7BGPP%7D&ads.gpp_sid=%7BGPP_SID%7D&ads.appName=%7BAPP_NAME%7D&ads.xumo_ifa=%7BADID%7D&ads.xumo_ifaType=%7BIFATYPE%7D&ads._fw_app_store_url=%7BAPP_STORE_URL%7D&ads.appVersion=%7BAPP_VERSION%7D&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6NDAxODU5NjYwM30 | HTTP 400 | dropped — Dropped: candidate failed deep probe (HTTP 400). |
| Nautical Channel | https://squirrel.cdn.plenitas.pro/nautical-es/hls/master.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| Clan GEO | https://ztnr.rtve.es/ztnr/5466990.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| ETB Eventos 2 GEO | https://cdn1.etbon.eus/oc2/index.m3u8 | HTTP 451 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Urola TB | https://5940924978228.streamlock.net/j_Directo2/j_Directo2/playlist.m3u8 | HTTP 404 | dropped — Dropped: confirmed dead in checked run 20261231T172522Z-3087; no untried replacement candidate in the archive or source copies. |
| CNC3 | https://sktv-forwarders.7m.pl/get.php?x=CNC3 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| gayelle | https://sktv-forwarders.7m.pl/get.php?x=gayelle | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| IBN | https://sktv-forwarders.7m.pl/get.php?x=IBN | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Synergy TV | https://sktv-forwarders.7m.pl/get.php?x=Synergy_TV | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Trinity TV | https://sktv-forwarders.7m.pl/get.php?x=Trinity_TV | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TTT | https://sktv-forwarders.7m.pl/get.php?x=TTT | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TeleToledo | https://stream-us-east-1.getpublica.com/playlist.m3u8?network_id=12688&live=1 | HTTP 400 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GrowthDay Network | https://linear-1130.frequency.stream/dist/vizio/1130/hls/master/playlist.m3u8?ads.did=%7BADID%7D&ads.us_privacy=%7BUSPRIVACY%7D&ads.lmt=%7BLMT%7D&ads.ifa_type=%7BIFATYPE%7D&vizdartoken=eyJhdWQiOiIxNDkiLCJ3ZnBjaWQiOjQ5OTYwNzA2NTl9 | HTTP 404 | dropped — Dropped: candidate failed deep probe (HTTP 404). |
| Parlamento de La Rioja | https://media.parlamento-larioja.org/live/parlarioja/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Popular TV Melilla | https://5940924978228.streamlock.net/8009/ngrp:8009_all/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| TV3 (Samoa) (720p) [Not 24/7] | https://customer-ezarl905qqr949qs.cloudflarestream.com/856e914abd09e036ce9ce4fa649278b2/manifest/video.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Junta General del Principado de Asturias | https://wmserver.jgpa.es/live/_definst_/livestream2/playlist.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Aria (Promo) | https://theariatv.github.io/aria2.mp4 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Biz Talk Today TV (1080p) | https://d3htp73xsa9p15.cloudfront.net/scheduler/scheduleMaster/445.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC Heartland (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2113391/cbcheartland/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| CBC Murdoch Mysteries (1080p) [Geo-blocked] | https://amagi-streams.akamaized.net/hls/live/2113390/cbcmurdoch/master.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Cox Meriden Public Access Channel 15 (Meriden CT) (720p) | http://applevalley.coxctv.com/live-1/live/live.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Estilo y Vida (1080p) | https://4a7284f0c8334835adb8f223c36fbc37.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6232/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Everyday Refresh | https://qvc-amd-live.akamaized.net/hls/live/2034113/lsqvc6us/master.m3u8 | quarantined: variant HTTP 404 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Extreme+ (1080p) | https://d3p1dbb9xrkmd5.cloudfront.net/scheduler/scheduleMaster/276.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Fork & Flight | https://amg00346-vizioono-forkandfligt-xumo-us.amagi.tv/playlist.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| GOOD TV CH12 維他命施 (720p) | https://live.streamingfast.net/osmflivech12.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH14 真情部落格 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech14.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH15 真情之夜 (720p) | https://live.streamingfast.net/osmflivech15.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH16 葉光明 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech16.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH17 大衛鮑森 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech17.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH18 國際講員 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech18.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH20 恩典時分 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech20.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH21 華語講員 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech21.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH24 劉三講古 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech24.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH27 空中聖經學院 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech27.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH28 現代詩歌 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech28.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH29 經典音樂河 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech29.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH3 真情部落格 短版 (720p) | https://live.streamingfast.net/osmflivech3.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH30 天堂敬拜 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech30.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH31 福音佈道音樂會 (720p) | https://live.streamingfast.net/osmflivech31.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH32 特會系列：禱告與轉化 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech32.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH33 特會系列：研經培靈 (720p) | https://live.streamingfast.net/osmflivech33.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH38 特會系列：青年特會 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech38.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH40 家庭8點檔轉轉發現愛 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech40.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH45 卡通 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech45.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH47 牧者頻道 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech47.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH49 禱告頻道 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech49.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH5 共享觀點 短版 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech5.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH50 國際講員 中文發音 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech50.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH6 親近神 詩歌音樂 (720p) [Not 24/7] | https://live.streamingfast.net/osmflivech6.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH7 禱告大軍 信息 (720p) | https://live.streamingfast.net/osmflivech7.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| GOOD TV CH9 愛+好醫生 短版 (720p) | https://live.streamingfast.net/osmflivech9.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Hi-5 | https://streams2.sofast.tv/WiseM3U8_31/sofast/cleanhls/master.m3u8 | quarantined: variant HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| INA Ardivision | https://fast-rakuten.okast.tv/fa2e8c4385712f9a3b579747e448699c/channels/34d82f76-b51f-4bf5-9b35-769fb5904e79/a4226699-b685-4f5d-9cb6-2a6cac14c377/media_.m3u8 | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Los Gipsy Kings | https://gipsy-kings-rakuten-tv-es.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6752/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Now TV 94.3FM Winnipeg (CHNW-FM) | https://videostream.jpbgdigital.com/CHNWTV.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| Rakuten TV Cine Español (1080p) | https://3ed8837c27bf41dabe8e2627be2e57e6.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6196/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi Italy (1080p) | https://sci-fi-rakuten-tv-it.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6430/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi Spain | https://sci-fi-rakuten-tv-es.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6740/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Sci-Fi UK (1080p) | https://sci-fi-rakuten-tv-uk.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6241/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers Germany (1080p) | https://thriller-rakuten-tv-de.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6481/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers Spain (1080p) | https://thriller-rakuten-tv-es.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6480/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Rakuten TV Thrillers UK (1080p) | https://thriller-rakuten-tv-uk.fast.rakuten.tv/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6482/master.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| RTV Rijnmond Extra (1080p) | http://dcur8bjarl5c2.cloudfront.net/live/rijnmond/tv-extra/index.m3u8 | HTTP 404 | dropped — Dropped: no untried replacement candidate in the archive or source copies. |
| Zoomer TV (1080p) | https://d3p8ecnk6t4t73.cloudfront.net/scheduler/scheduleMaster/316.m3u8 | quarantined: empty HLS playlist (failed the deep check 1x, last 2027-01-01T16:03:16Z) | open |
| South Park En Francais | https://jmp2.uk/plu-62bdb919d36cbd0007e6ab8a.m3u8 | HTTP 404 | open |
| Mataro Televisio (1080p) | https://liveingesta318.cdnmedia.tv/m1tvlive/smil:live.smil/playlist.m3u8?DVR= | variant HTTP 404 | open |
| Disney Channel (Israel) | http://bethoven.af-stream.com:8080/s/jus4m2r6/yes-disney-il-hd/video.m3u8 | HTTP 404 | open |
| Disney Junior (Israel) | http://bethoven.af-stream.com:8080/s/jus4m2r6/disney-jr-il/video.m3u8 | HTTP 404 | open |
| Nick Jr. (Israel) | http://bethoven.af-stream.com:8080/s/jus4m2r6/nick-jr-il/video.m3u8 | HTTP 404 | open |
| Nickelodeon (Israel) | http://bethoven.af-stream.com:8080/s/jus4m2r6/yes-nickelodeon-il/video.m3u8 | HTTP 404 | open |
| TeenNick | http://bethoven.af-stream.com:8080/s/jus4m2r6/teennick-il/video.m3u8 | HTTP 404 | open |
| All Saints | https://i.mjh.nz/.r/allsaints-fast.m3u8 | playlist only, HTTP 403 | open |
| Botched VAULT | https://i.mjh.nz/.r/botchedvault-fast.m3u8 | playlist only, HTTP 403 | open |
| CSI Crime Scene Investigation | https://i.mjh.nz/.r/csicrimesceneinvestigation-fast.m3u8 | playlist only, HTTP 403 | open |
| Mighty Machines | https://i.mjh.nz/.r/mightymachines-fast.m3u8 | playlist only, HTTP 403 | open |
| On The Case | https://i.mjh.nz/.r/onthecase-fast.m3u8 | playlist only, HTTP 403 | open |
| Travel Australia | https://i.mjh.nz/.r/travelaustralia-fast.m3u8 | playlist only, HTTP 403 | open |
| Holiday Fireplace Vibes | https://jmp2.uk/stvp-SE4100003FD | playlist only, HTTP 403 | open |
| 7mate Regional | https://i.mjh.nz/.r/7mate-regional.m3u8 | playlist only, HTTP 403 | open |
| Seven Rockhampton | https://i.mjh.nz/.r/seven-rky.m3u8 | playlist only, HTTP 403 | open |
| Seven Sunshine Coast | https://i.mjh.nz/.r/seven-ssc.m3u8 | playlist only, HTTP 403 | open |
| Seven Toowoomba | https://i.mjh.nz/.r/seven-twb.m3u8 | playlist only, HTTP 403 | open |
