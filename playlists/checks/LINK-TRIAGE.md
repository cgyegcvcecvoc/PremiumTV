# Link triage

- **Run:** `20261222T124843Z-3282` — 3:07 AM daily scrape (catch-up +4h 41m)
- **Started:** 2026-12-22T12:48:43Z
- **Published playlist compared:** `playlists/PremiumTV.m3u`

## Confirmed-dead links (fix these first)

- **Dead links in the report:** 3253
- **Still served by another link of the same station:** 569 links
- **Dead links whose station is not published:** 2684 links across 2506 stations
- **Lost stations with untried replacement candidates in the pool:** 42

All confirmed-dead links are already out of the published playlist. The
triage task is the stations in the third line: replace a dead link from the
pool or the sources, or accept the drop knowingly (never silently).

### Dead by source

| Source | Dead links |
|---|---:|
| `iptv-org` | 1181 |
| `plex-live` | 438 |
| `free-tv` | 380 |
| `aria-plus` | 226 |
| `openstream` | 202 |
| `xtemus` | 174 |
| `samsung-tv-plus` | 167 |
| `matthuisman-mjh` | 115 |
| `BDIX-IPTV` | 96 |
| `doms9` | 83 |
| `tdtchannels` | 76 |
| `m3upt` | 67 |

### Dead by reason

| Reason | Dead links |
|---|---:|
| HTTP 404 | 1724 |
| quarantined: playlist only, HTTP 403 | 391 |
| html page, not a stream | 335 |
| quarantined: variant HTTP 404 | 149 |
| HTTP 400 | 127 |
| quarantined: HTTP 404 | 115 |
| quarantined: playlist only, HTTP 404 | 101 |
| quarantined: empty HLS playlist | 76 |
| HTTP 410 | 44 |
| quarantined: playlist only, HTTP 400 | 35 |
| HTTP 451 | 17 |
| HTTP 444 | 14 |

## Unverified links (work these with retries)

- **Unverified links in the report:** 6165
- **Already retained in the published playlist by the grace window:** 1143 links
- **Station still published under another link:** 2242 links
- **Station not published (at risk when grace expires):** 3923 links

### Unverified by reason

| Reason | Links |
|---|---:|
| HTTP 403 | 2017 |
| TimeoutError | 1540 |
| HTTP 429 | 1397 |
| gaierror | 381 |
| HTTP 401 | 266 |
| ConnectionRefusedError | 217 |
| SSLError | 99 |
| HTTP 502 | 59 |
| HTTP 503 | 51 |
| RemoteDisconnected | 33 |
| HTTP 504 | 23 |
| OSError | 17 |

### Unverified by source

| Source | Links |
|---|---:|
| `iptv-org` | 2066 |
| `plex-live` | 1392 |
| `aria-plus` | 1246 |
| `free-tv` | 456 |
| `tubi-live` | 238 |
| `samsung-tv-plus` | 208 |
| `doms9` | 138 |
| `nexonic-iptv` | 70 |
| `israel-tv-plus` | 56 |
| `openstream` | 55 |
| `aria` | 51 |
| `matthuisman-mjh` | 37 |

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
| TSN 1 | `doms9` | HTTP 404 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=177344&extension=ts&play_token=JDlCTu4oGk` | dropped |
| Anibox | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=1fac8b353644c226b9b4120f289afa86&time=1771648802` | open |
| Azteca Corazon | `aria-plus` | HTTP 404 | `https://azt-cz.otteravision.com/azt/cz/cz_720p_high.m3u8` | open |
| CS Mystery | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Mystery` | dropped |
| JEI TV | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=jei_jenung_540&sid=0U5gGVD8MUVHzIdG1JINTEXBzFPw1TS9XkiLqQM0&secret=8aabea762716b38bbc4b6c6fa0bbe509&time=1771648766` | open |
| JOJ 24 | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%2024` | dropped |
| JOJ Family | `aria-plus` | HTTP 400 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Family` | dropped |
| JOJ Plus | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Plus` | dropped |
| KBS 1TV | `free-tv` | html page, not a stream | `https://tving-live-o2-skcdn.tving.com/o2/v1/01a0a8531d5c1eb80e791db1d96030/01a0a85320b41eb80e791db1d96033/playlist.m3u8?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly90dmluZy1saXZlLW8yLXNrY2RuLnR2aW5nLmNvbS8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk0OTk1Mzk5fSwiSXBBZGRyZXNzIjp7IkFXUzpTb3VyY2VJcCI6IjAuMC4wLjAvMCJ9fX1dfQ__&Signature=eCgmroZ2jbeafn4iYcyq5OIIOsSjmFCp97l9px-JuAr07rNhP2ffeQxmuVYo0Wbgtc2DklKQ7keBbe9I~LVWQNrnuA7lJReh~en3arwLL291bMkUXMWT9XKkSt1fsGSlz5dXJBl2Hr7kvZo1-mmW7eYXJqV1FpENpLzlKl31f0~ZVtIJZ5PYNmEPCoklBBoPwj2120quMF8aalBzMeMzmJUKrTxt0GjlY7LtIcPDY9kz7~STJEEAK0ekD5YIhgmD1wQRknbqoNzyVpEKVx5DJTBoins57yBs7jS3E~yJMjgUM4N4Ku3mUarRgMa~KmvA3AF5TEdnusrNlHF9i9jS8A__&Key-Pair-Id=APKAIXCIJCFRGOUEZDWA` | dropped |
| Markíza TN Live | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=Mark%C3%ADza%20TN%20Live` | dropped |
| Tooniverse | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=tooniverse_540&sid=1UJHEirDzlX6b0U2JY7vH7DGkPolJyz1eb9pjKwU&secret=47b667ee1999652cb92cf9cb73c4e654&time=1771648662` | open |
| tvN Show | `aria` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://live-th10.myjktv.com/watch/live.m3u8?video=xtm_540&sid=PFAIITxvW0TtUOE7GDqh12d5WYdLdrMlPprSkxzy&secret=5c986f90b21bf48ab94c72fda0e9a216&time=1771650213` | open |
| Virgin Media One | `aria-plus` | HTTP 458 | `http://line.iptvhunt.com:80/play/live.php?mac=00:1A:79:53:70:7D&stream=79944&extension=ts&play_token=n1uYnwFWko` | dropped |
| PixL TV (720p) | `iptv-org` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://frndlymsl.akamaized.net/hls/live/2006426/pixlmsl/pixlmsl/playlist.m3u8?hdnts=st=1606053234~exp=3216054041~acl=*~hmac=208d261d9f98d76a5ac30aa2ce51751f88ee50cfc24812b7cbea8b0397489a07` | open |
| CS Film | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20Film` | dropped |
| JOJ Cinema | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=JOJ%20Cinema` | dropped |
| Colors Super (396p) | `iptv-org` | quarantined: playlist only, HTTP 416 (failed the deep check 2x, last 2026-12-21T15:13:06Z) | `https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b` | open |
| Paranormal Files | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885527/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885527&ads.xumo_streamId=88885527&ads.channelId=88885527&ads.supply_id=30002&withResolution=true&ads.csid=viziowatchfree_us_paranormalfiles_ssai&ads.caid=ParanormalFiles&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-pg&ads._fw_h_x_country=US&ads.xumo_contentId=2623&ads.xumo_contentName=ParanormalFiles&ads.xumo_providerId=2623&ads.xumo_providerName=ParanormalFiles&ads.xumo_channelName=ParanormalFiles&ads._fw_content_programmer_brand=ParanormalFiles&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=ParanormalFiles&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6MzI2MzQ4OTI4NH0` | dropped |
| Hot Wheels Action | `vizio-watchfree` | HTTP 400 | `https://api-ott-mat-bf.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=918&partner=vizio_syndication&device_id=%7bADID%7d&us_privacy=%7bUSPRIVACY%7d&lmt=%7bLMT%7d&ifa_type=%7bIFATYPE%7d&app_bundle=%7bAPP_BUNDLE%7d&app_name=%7bAPP_NAME%7d&app_store_url=%7bAPP_STORE_URL%7d&app_domain=%7bDOMAIN%7d&device_height=%7bHEIGHT%7d&device_width=%7bWIDTH%7d&device_make=%7bDEVICE_MAKE%7d&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQzNjExNDg4MTB9` | dropped |
| CETV-3 | `iptv-org` | html page, not a stream | `http://38.75.136.137:98/gslb/dsdqpub/cetv3.m3u8?auth=testpub` | dropped |
| Parvasi TV (720p) | `iptv-org` | quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://yuppnimrestreammum.akamaized.net/181224/smil:pravasi.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b` | open |
| Adventure Earth | `plex-live` | HTTP 404 | `https://f8bdb8a4d6774c0ba30ca5b7653c92d3.mediatailor.us-east-1.amazonaws.com/v1/master/f4e8c53a8367a5b58e20ce054ea3ce25a3e904d3/Samsung-gb_AdventureEarth/playlist.m3u8` | open |
| Documentary+ | `plex-live` | HTTP 404 | `https://linear-887.frequency.stream/mt/documentaryplus/887/hls/master/playlist.m3u8` | open |
| Homes Under the Hammer | `plex-live` | HTTP 404 | `https://all3media-homes-under-the-hammer-1-gb.vidaa.wurl.tv/playlist.m3u8` | open |
| Smurf TV | `plex-live` | HTTP 404 | `https://is.gd/V0cHd5?profile=GBBD1300001WA.m3u8` | open |
| Cricket Gold | `matthuisman-mjh` | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://dltcbyrjz4q6b.cloudfront.net/scheduler/scheduleMaster/418.m3u8` | open |
| Escape to the Country | `matthuisman-mjh` | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://jmp2.uk/plu-66d71485167a8b0008fd3345.m3u8` | open |
| Ghost Hunters | `matthuisman-mjh` | quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://jmp2.uk/plu-64e561a4354251000823a0e0.m3u8` | open |
| KOLD Tucson AZ | `localnow` | quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://s12host2.localnow.api.cms.amdvids.com/v1/master/c189661feba961c19bc5fb60b57879ee9b84548a/config15/kold-xos1-input-1/kold-xos1-input-1-v4.isml/index.m3u8?ads.cdnhost=s12host2.localnow.api.cms.amdvids.com&ads.playbackid=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n1=rule_id&ads.v1=3DD25AFA-F895-4BAA-9D6D-089AAD5E7187-1781621125&ads.n3=qp_content_id&ads.v3=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n4=content_name&ads.v4=KOLD%20Tucson%20AZ&ads.n21=cust_devicename&ads.v21=desktop_web&ads.n22=channel_id&ads.v22=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n23=h&ads.v23=1080&ads.n24=device_make&ads.v24=&ads.n25=content_provider&ads.v25=kold-tucson&ads.n26=gpp_sid&ads.v26=&ads.n27=channel_brand_id&ads.v27=AMDB013750&ads.n28=did&ads.v28=&ads.n29=content_type&ads.v29=channel&ads.n30=w&ads.v30=1920&ads.n31=channel_ext_id&ads.v31=&ads.n32=channel_name&ads.v32=KOLD%20Tucson%20AZ&ads.n33=network_name&ads.v33=kold-tucson&ads.n34=device_type&ads.v34=&ads.n35=ua&ads.v35=Mozilla%2F5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F122.0.0.0%20Safari%2F537.36&ads.n36=content_custom_2_param&ads.v36=AMDB013750&ads.n37=url&ads.v37=https%25253A%25252F%25252Flocalnow.com%25252Fchannels%25252Fcbs-news-chicago-hyperlocal&ads.n38=content_custom_3_param&ads.v38=channel&ads.n39=channel_corp&ads.v39=Gray%20Local%20Media&ads.n40=channel_company_id&ads.v40=AMDP500580&ads.n41=app_version&ads.v41=0.0.0&ads.n42=gpp&ads.v42=&ads.n43=app_store_url&ads.v43=&ads.n44=content_producer_name&ads.v44=Gray%20Local%20Media&ads.n45=us_privacy&ads.v45=1NYY&ads.n46=device_model&ads.v46=&ads.n47=channel_genre&ads.v47=News&ads.n48=dnt&ads.v48=&ads.n49=ifa_type&ads.v49=&ads.n50=app_name&ads.v50=&ads.n51=channel_rating&ads.v51=TV-PG&ads.n52=channel_title&ads.v52=KOLD%20Tucson%20AZ&ads.n53=channel_language&ads.v53=en&ads.n54=content_livestream&ads.v54=1&ads.n55=ip&ads.v55=187.14.239.54&ads.n56=app_bundle&ads.v56=&ads.n57=content_custom_1_param&ads.v57=E1EE499F-204F-4E21-96F9-8A3B4DB10CD8&ads.n58=pos&ads.v58=midroll` | open |
| Jalsha Movies | `BDIX-IPTV` | HTTP 404 | `https://box.bbaria.net:8083/Jalsha_Movie/index.m3u8#skym3u.dev` | dropped |
| CS History | `aria-plus` | HTTP 404 | `https://sktv.mxnticek.eu/new/stream.php?ch=CS%20History` | dropped |
| FreeTV Drama | `vizio-watchfree` | HTTP 400 | `https://api-ott-oly-fv.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=19353&partner=vizio_syndication&device_id=%7bADID%7d&us_privacy=%7bUSPRIVACY%7d&lmt=%7bLMT%7d&ifa_type=%7bIFATYPE%7d&app_bundle=%7bAPP_BUNDLE%7d&app_name=%7bAPP_NAME%7d&app_store_url=%7bAPP_STORE_URL%7d&app_domain=%7bDOMAIN%7d&device_height=%7bHEIGHT%7d&device_width=%7bWIDTH%7d&device_make=%7bDEVICE_MAKE%7d&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQ5NjM3MzA4Mjd9` | dropped |
| FreeTV Estelar | `vizio-watchfree` | HTTP 400 | `https://api-ott-oly-fv.ottera.tv/loggingmediaurlpassthrough/a.m3u8?version=12&id=23368&partner=vizio_syndication&device_id=%7bADID%7d&us_privacy=%7bUSPRIVACY%7d&lmt=%7bLMT%7d&ifa_type=%7bIFATYPE%7d&app_bundle=%7bAPP_BUNDLE%7d&app_name=%7bAPP_NAME%7d&app_store_url=%7bAPP_STORE_URL%7d&app_domain=%7bDOMAIN%7d&device_height=%7bHEIGHT%7d&device_width=%7bWIDTH%7d&device_make=%7bDEVICE_MAKE%7d&vizdartoken=eyJhdWQiOiIyNDMiLCJ3ZnBjaWQiOjQ3NTEwNjE4MTd9` | dropped |
| 12TV Alicante | `tdtchannels` | quarantined: HTTP 400 (failed the deep check 1x, last 2026-12-21T15:13:06Z) | `https://stream-us-east-1.getpublica.com/playlist.m3u8?cb=[CACHEBUSTER]&network_id=16126&live=1&avod=0&hls_marker=1&position=preroll&pod_duration=120&app_bundle=com.streamingconnect.viva&ssai_enabled=1&content_channel=12tv&app_domain=mirametv.live&app_category=linear_tv&content_cat=IAB1&content_genre=tv_broadcaster&content_network=streamingconnect&content_rating=TV-G&us_privacy=[US_PRIVACY]&gdpr=[GDPR]&ifa_type=[IFA_TYPE]&min_ad_duration=6&max_ad_duration=120&content_id=mirametv_live` | open |
| Combat War Channel | `vizio-watchfree` | HTTP 400 | `https://dp86zvvitxks3.cloudfront.net/10901/88885558/hls/master.m3u8?includeAssetTags=true&ads.xumo_channelId=88885558&ads.xumo_streamId=88885558&ads.channelId=88885558&ads.supply_id=10301&withResolution=true&ads.csid=viziowatchfree_us_totalcontentdigitalcombatwar_ssai&ads.caid=TotalContentDigitalCombatWar&ads._fw_coppa=0&ads._fw_content_category=IAB1-7&ads._fw_content_genre=Entertainment%2cDocumentary%2cGV%2cDO&ads._fw_content_language=en&ads._fw_content_rating=tv-14&ads._fw_h_x_country=US&ads.xumo_contentId=1080&ads.xumo_contentName=CombatWar&ads.xumo_providerId=1080&ads.xumo_providerName=CombatWar&ads.xumo_channelName=CombatWar&ads._fw_content_programmer_brand=TotalContentDigitalCombatWar&ads.xumo_adsystem=mediatailor&ads.tpcl=MIDROLL&ads.channelName=CombatWar&ads.xumo_imdb_genre=&ads.amznslotId=&ads.xumo_platform=viziowatchfree&ads._fw_player_width=%7bWIDTH%7d&ads._fw_player_height=%7bHEIGHT%7d&ads._fw_is_lat=%7bLMT%7d&ads._fw_us_privacy=%7bUSPRIVACY%7d&ads._fw_app_bundle=%7bAPP_BUNDLE%7d&ads._fw_deviceMake=%7bDEVICE_MAKE%7d&ads._fw_device_model=%7bDEVICE_MODEL%7d&ads._fw_devicetype=%7bDEVICE_TYPE%7d&ads.domain=%7bDOMAIN%7d&ads.gpp=%7bGPP%7d&ads.gpp_sid=%7bGPP_SID%7d&ads.appName=%7bAPP_NAME%7d&ads.xumo_ifa=%7bADID%7d&ads.xumo_ifaType=%7bIFATYPE%7d&ads._fw_app_store_url=%7bAPP_STORE_URL%7d&ads.appVersion=%7bAPP_VERSION%7d&ads.vizdartoken=eyJhdWQiOiI5NiIsIndmcGNpZCI6NDAxODU5NjYwM30` | dropped |

… and 2 more in `link-triage.json`.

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
