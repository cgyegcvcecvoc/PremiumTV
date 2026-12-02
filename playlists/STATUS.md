# Scraper status

- **Last run:** 2026-12-02 02:27 AM EST (2026-12-02 07:27 UTC)
- **Run:** _monthly discovery integration scrape_ (`monthly_discovery`; ID `20261202T071903Z-3250`)
- **Outcome:** **WARNING**
- **Confirmed working:** 17323 / 27330 unique links
- **Dead:** 3240  |  **Unverified:** 6767
- **Retained (unverified, within grace):** 743 previously published links kept so their channels do not vanish after one unverifiable run
- **Live-event pre-publish gate:** 5/23 entries working; dropped 403=1, 404/410=0, other=16; 12 fixture(s) refused
- **Unique links found:** 27330 from 37568 source entries
- **Changes vs. PremiumTV_all.m3u:** +1068 added / -63 removed
- **Player playlist updated:** yes
- **Country playlists:** [`countries/`](countries/README.md) (177 countries separated)
- **A&E channels playlist:** [`AE_Channels.m3u`](AE_Channels.m3u) (195 confirmed working / 248 unique A&E links)
- **Plain-text (.txt) logs:** [`logs/scrape-log.txt`](logs/scrape-log.txt) | [`logs/log-edits.txt`](logs/log-edits.txt) | [`logs/errors.txt`](logs/errors.txt) | [`logs/run-history.txt`](logs/run-history.txt)
- **Run history:** [`run-history.jsonl`](run-history.jsonl) (append-only; one entry per run)

## Published categories

The order below is the order of the groups in `PremiumTV.m3u`. Every category is
followed by its own Backups group; see [`checks/CATEGORIES.md`](checks/CATEGORIES.md)
for the full audit.

| # | Category | Channels |
|---|---|---:|
| 1 | Sports | 818 |
| 2 | Lifestyle | 529 |
| 3 | Fox Channels | 37 |
| 4 | CBS | 53 |
| 5 | NBC | 69 |
| 6 | NBC Sports Channels | 5 |
| 7 | Cartoons | 213 |
| 8 | PBS | 20 |
| 9 | Game Shows | 20 |
| 10 | International | 3784 |
| 11 | News | 1150 |
| 12 | United States | 1087 |
| 13 | Movies | 1005 |
| 14 | Music | 951 |
| 15 | Entertainment | 931 |
| 16 | Religious | 684 |
| 17 | United Kingdom | 478 |
| 18 | Canada | 469 |
| 19 | Series | 443 |
| 20 | India | 441 |
| 21 | Documentary | 416 |
| 22 | Europe | 415 |
| 23 | Kids | 412 |
| 24 | Backup | 315 |
| 25 | Asia | 288 |
| 26 | South America | 253 |
| 27 | Australia | 198 |
| 28 | Fast Tubi | 174 |
| 29 | Comedy | 165 |
| 30 | North America | 163 |
| 31 | Education | 139 |
| 32 | Culture | 131 |
| 33 | Au | 126 |
| 34 | Legislative | 113 |
| 35 | A&E Networks | 103 |
| 36 | Business | 87 |
| 37 | Classic TV | 58 |
| 38 | Andalucía | 57 |
| 39 | Family | 34 |
| 40 | UK | 29 |
| 41 | Auto | 27 |
| 42 | Musicales | 27 |
| 43 | Africa | 25 |
| 44 | Cataluña | 25 |
| 45 | Indian Bangla | 23 |
| 46 | Review | 22 |
| 47 | Int. América | 21 |
| 48 | Nz | 21 |
| 49 | Weather | 21 |
| 50 | C. Valenciana | 17 |
| 51 | Brisbane | 16 |
| 52 | Int. Europa | 16 |
| 53 | DLTV | 15 |
| 54 | Online TV | 15 |
| 55 | Aria Web Channels | 14 |
| 56 | Canarias | 13 |
| 57 | Public TV | 13 |
| 58 | Galicia | 12 |
| 59 | Crime | 11 |
| 60 | Pakistani | 11 |
| 61 | Int. Otros | 10 |
| 62 | Adelaide | 9 |
| 63 | C. de Madrid | 9 |
| 64 | Deportivos | 9 |
| 65 | Global TV | 9 |
| 66 | País Vasco | 9 |
| 67 | Religiosos | 9 |
| 68 | Generalistas | 8 |
| 69 | Melbourne | 8 |
| 70 | Reality | 8 |
| 71 | Animals | 7 |
| 72 | Infantiles | 7 |
| 73 | Int. Asia | 7 |
| 74 | Perth | 7 |
| 75 | Tv Paranormal | 7 |
| 76 | En Español | 6 |
| 77 | Informativos | 6 |
| 78 | Relax | 6 |
| 79 | Tv Celebrities | 6 |
| 80 | Anime | 5 |
| 81 | Auto & Motorsports | 5 |
| 82 | Eventuales | 5 |
| 83 | Game Show | 5 |
| 84 | Int. África | 5 |
| 85 | Animals & Nature | 4 |
| 86 | Animated | 4 |
| 87 | C. Foral de Navarra | 4 |
| 88 | Cantabria | 4 |
| 89 | Castilla-La Mancha | 4 |
| 90 | Daytime + Game Shows | 4 |
| 91 | Educational | 4 |
| 92 | R. de Murcia | 4 |
| 93 | Westerns | 4 |
| 94 | Animals + Nature | 3 |
| 95 | Crime Drama | 3 |
| 96 | Drama | 3 |
| 97 | Extremadura | 3 |
| 98 | Home + Food | 3 |
| 99 | Romance | 3 |
| 100 | Sci-Fi | 3 |
| 101 | Tv Shows | 3 |
| 102 | World | 3 |
| 103 | Auction | 2 |
| 104 | Bonaire | 2 |
| 105 | Environment | 2 |
| 106 | Health | 2 |
| 107 | Illes Balears | 2 |
| 108 | Paranormal | 2 |
| 109 | Sydney | 2 |
| 110 | 3X3 Basketball | 1 |
| 111 | Art | 1 |
| 112 | Bowling | 1 |
| 113 | Card Games | 1 |
| 114 | Castilla y León | 1 |
| 115 | Children-Music | 1 |
| 116 | Democratic Republic of the Congo | 1 |
| 117 | Gaming & Tech | 1 |
| 118 | Hobart | 1 |
| 119 | Holiday | 1 |
| 120 | Home Improvement | 1 |
| 121 | La Rioja | 1 |
| 122 | Oceania | 1 |
| 123 | Pro Wrestling | 1 |
| 124 | Shopping | 1 |
| 125 | True Crime | 1 |
| 126 | Other | 573 |

## Playlist sources

| Source | Fetch | Entries | Unique URLs | Overlap | Working | Dead | Unverified |
|---|---|---:|---:|---:|---:|---:|---:|
| local-channels | ok | 5 | 5 | 1 | 5 | 0 | 0 |
| priority-channels | ok | 14 | 14 | 11 | 14 | 0 | 0 |
| ae-networks | ok | 51 | 51 | 19 | 48 | 1 | 2 |
| curated-channels | ok | 1 | 1 | 0 | 1 | 0 | 0 |
| aria | ok | 233 | 221 | 221 | 157 | 12 | 52 |
| aria-plus | ok | 2040 | 1983 | 338 | 491 | 223 | 1269 |
| doms9 | ok | 521 | 519 | 94 | 167 | 90 | 262 |
| doms9-events | from_cache | 846 | 842 | 2 | 0 | 146 | 696 |
| xtemus | ok | 236 | 236 | 0 | 30 | 174 | 32 |
| iptv-org | ok | 11441 | 11441 | 5861 | 8167 | 1147 | 2127 |
| free-tv | ok | 2190 | 2166 | 985 | 1263 | 432 | 471 |
| eja-tv-feed | not_configured | 0 | 0 | 0 | 0 | 0 | 0 |
| stepdaddylivehd-instance | not_configured | 0 | 0 | 0 | 0 | 0 | 0 |
| dlive-sx-feed | not_configured | 0 | 0 | 0 | 0 | 0 | 0 |
| pluto-us | ok | 459 | 459 | 0 | 0 | 0 | 459 |
| aria-overseas | ok | 42 | 42 | 23 | 41 | 0 | 1 |
| vbskycn-iptv | ok | 337 | 335 | 12 | 311 | 0 | 24 |
| m3upt | ok | 159 | 159 | 111 | 137 | 18 | 4 |
| tdtchannels | ok | 576 | 576 | 257 | 406 | 98 | 72 |
| nexonic-iptv | ok | 4458 | 4458 | 4025 | 4064 | 215 | 179 |
| samsung-tv-plus | ok | 2668 | 2668 | 93 | 2290 | 207 | 171 |
| plex-live | ok | 2180 | 2180 | 0 | 760 | 468 | 952 |
| roku-channel | ok | 254 | 254 | 27 | 252 | 2 | 0 |
| tubi-live | ok | 181 | 181 | 13 | 176 | 1 | 4 |
| BDIX-IPTV 🌱 | ok | 1635 | 1635 | 837 | 1427 | 47 | 161 |
| VIP-m3u-playlist 🌱 | ok | 222 | 219 | 181 | 200 | 19 | 0 |
| israel-tv-plus 🌱 | ok | 260 | 253 | 140 | 171 | 4 | 78 |
| m3u 🌱 | ok | 853 | 848 | 283 | 675 | 88 | 84 |
| matthuisman-mjh 🌱 | ok | 278 | 278 | 35 | 196 | 37 | 45 |
| openstream 🌱 | ok | 5428 | 5428 | 3358 | 4921 | 436 | 71 |

**Group filters** (a source contributing only part of its file):

- `m3upt` kept 159 of 947 entries; dropped: PCNELID (217), Eixo do Mal (215), Beachcam (194), Rádios (85), IEGCQT (62), DRM test (6), O Planeta Vivo (6), 100 ou Mais (3).

🌱 = source added automatically by the monthly discovery engine: BDIX-IPTV, VIP-m3u-playlist, israel-tv-plus, m3u, matthuisman-mjh, openstream. Set `"enabled": false` for it in `discovery/approved-sources.json` to roll it back.

## Channel categories (published player playlists)

Every published channel is grouped into one fixed category (no more upstream `General`/`Undefined`/country groups), with US channels first inside each category and each channel's feeds side by side. Categories across **18066** channels:

| Category | Channels | Share |
|---|---:|---:|
| Sports | 818 | 4.5% |
| Lifestyle | 529 | 2.9% |
| Fox Channels | 37 | 0.2% |
| CBS | 53 | 0.3% |
| NBC | 69 | 0.4% |
| NBC Sports Channels | 5 | 0.0% |
| Cartoons | 213 | 1.2% |
| PBS | 20 | 0.1% |
| Game Shows | 20 | 0.1% |
| International | 3784 | 20.9% |
| News | 1150 | 6.4% |
| United States | 1087 | 6.0% |
| Movies | 1005 | 5.6% |
| Music | 951 | 5.3% |
| Entertainment | 931 | 5.2% |
| Religious | 684 | 3.8% |
| United Kingdom | 478 | 2.6% |
| Canada | 469 | 2.6% |
| Series | 443 | 2.5% |
| India | 441 | 2.4% |
| Documentary | 416 | 2.3% |
| Europe | 415 | 2.3% |
| Kids | 412 | 2.3% |
| Backup | 315 | 1.7% |
| Asia | 288 | 1.6% |
| South America | 253 | 1.4% |
| Australia | 198 | 1.1% |
| Fast Tubi | 174 | 1.0% |
| Comedy | 165 | 0.9% |
| North America | 163 | 0.9% |
| Education | 139 | 0.8% |
| Culture | 131 | 0.7% |
| Au | 126 | 0.7% |
| Legislative | 113 | 0.6% |
| A&E Networks | 103 | 0.6% |
| Business | 87 | 0.5% |
| Classic TV | 58 | 0.3% |
| Andalucía | 57 | 0.3% |
| Family | 34 | 0.2% |
| UK | 29 | 0.2% |
| Auto | 27 | 0.1% |
| Musicales | 27 | 0.1% |
| Africa | 25 | 0.1% |
| Cataluña | 25 | 0.1% |
| Indian Bangla | 23 | 0.1% |
| Review | 22 | 0.1% |
| Int. América | 21 | 0.1% |
| Nz | 21 | 0.1% |
| Weather | 21 | 0.1% |
| C. Valenciana | 17 | 0.1% |
| Brisbane | 16 | 0.1% |
| Int. Europa | 16 | 0.1% |
| DLTV | 15 | 0.1% |
| Online TV | 15 | 0.1% |
| Aria Web Channels | 14 | 0.1% |
| Canarias | 13 | 0.1% |
| Public TV | 13 | 0.1% |
| Galicia | 12 | 0.1% |
| Crime | 11 | 0.1% |
| Pakistani | 11 | 0.1% |
| Int. Otros | 10 | 0.1% |
| Adelaide | 9 | 0.0% |
| C. de Madrid | 9 | 0.0% |
| Deportivos | 9 | 0.0% |
| Global TV | 9 | 0.0% |
| País Vasco | 9 | 0.0% |
| Religiosos | 9 | 0.0% |
| Generalistas | 8 | 0.0% |
| Melbourne | 8 | 0.0% |
| Reality | 8 | 0.0% |
| Animals | 7 | 0.0% |
| Infantiles | 7 | 0.0% |
| Int. Asia | 7 | 0.0% |
| Perth | 7 | 0.0% |
| Tv Paranormal | 7 | 0.0% |
| En Español | 6 | 0.0% |
| Informativos | 6 | 0.0% |
| Relax | 6 | 0.0% |
| Tv Celebrities | 6 | 0.0% |
| Anime | 5 | 0.0% |
| Auto & Motorsports | 5 | 0.0% |
| Eventuales | 5 | 0.0% |
| Game Show | 5 | 0.0% |
| Int. África | 5 | 0.0% |
| Animals & Nature | 4 | 0.0% |
| Animated | 4 | 0.0% |
| C. Foral de Navarra | 4 | 0.0% |
| Cantabria | 4 | 0.0% |
| Castilla-La Mancha | 4 | 0.0% |
| Daytime + Game Shows | 4 | 0.0% |
| Educational | 4 | 0.0% |
| R. de Murcia | 4 | 0.0% |
| Westerns | 4 | 0.0% |
| Animals + Nature | 3 | 0.0% |
| Crime Drama | 3 | 0.0% |
| Drama | 3 | 0.0% |
| Extremadura | 3 | 0.0% |
| Home + Food | 3 | 0.0% |
| Romance | 3 | 0.0% |
| Sci-Fi | 3 | 0.0% |
| Tv Shows | 3 | 0.0% |
| World | 3 | 0.0% |
| Auction | 2 | 0.0% |
| Bonaire | 2 | 0.0% |
| Environment | 2 | 0.0% |
| Health | 2 | 0.0% |
| Illes Balears | 2 | 0.0% |
| Paranormal | 2 | 0.0% |
| Sydney | 2 | 0.0% |
| 3X3 Basketball | 1 | 0.0% |
| Art | 1 | 0.0% |
| Bowling | 1 | 0.0% |
| Card Games | 1 | 0.0% |
| Castilla y León | 1 | 0.0% |
| Children-Music | 1 | 0.0% |
| Democratic Republic of the Congo | 1 | 0.0% |
| Gaming & Tech | 1 | 0.0% |
| Hobart | 1 | 0.0% |
| Holiday | 1 | 0.0% |
| Home Improvement | 1 | 0.0% |
| La Rioja | 1 | 0.0% |
| Oceania | 1 | 0.0% |
| Pro Wrestling | 1 | 0.0% |
| Shopping | 1 | 0.0% |
| True Crime | 1 | 0.0% |
| Other | 573 | 3.2% |

## Country playlists (`playlists/countries/` — 177 countries)

All confirmed working channels are separated by country into [`playlists/countries/`](countries/README.md). Top 25 countries by working channel count:

| Country | Working channels | Playlist |
|---|---:|---|
| USA | 3766 | [`countries/USA.m3u`](countries/USA.m3u) |
| International | 1995 | [`countries/International.m3u`](countries/International.m3u) |
| India | 1523 | [`countries/India.m3u`](countries/India.m3u) |
| UK | 763 | [`countries/UK.m3u`](countries/UK.m3u) |
| Italy | 731 | [`countries/Italy.m3u`](countries/Italy.m3u) |
| France | 612 | [`countries/France.m3u`](countries/France.m3u) |
| Canada | 577 | [`countries/Canada.m3u`](countries/Canada.m3u) |
| Germany | 562 | [`countries/Germany.m3u`](countries/Germany.m3u) |
| Spain | 527 | [`countries/Spain.m3u`](countries/Spain.m3u) |
| Russia | 405 | [`countries/Russia.m3u`](countries/Russia.m3u) |
| Mexico | 306 | [`countries/Mexico.m3u`](countries/Mexico.m3u) |
| Sweden | 274 | [`countries/Sweden.m3u`](countries/Sweden.m3u) |
| South Korea | 251 | [`countries/South_Korea.m3u`](countries/South_Korea.m3u) |
| Romania | 224 | [`countries/Romania.m3u`](countries/Romania.m3u) |
| Australia | 222 | [`countries/Australia.m3u`](countries/Australia.m3u) |
| Dominican Republic | 222 | [`countries/Dominican_Republic.m3u`](countries/Dominican_Republic.m3u) |
| Switzerland | 221 | [`countries/Switzerland.m3u`](countries/Switzerland.m3u) |
| Poland | 215 | [`countries/Poland.m3u`](countries/Poland.m3u) |
| Austria | 197 | [`countries/Austria.m3u`](countries/Austria.m3u) |
| Chile | 197 | [`countries/Chile.m3u`](countries/Chile.m3u) |
| Brazil | 185 | [`countries/Brazil.m3u`](countries/Brazil.m3u) |
| Argentina | 168 | [`countries/Argentina.m3u`](countries/Argentina.m3u) |
| Turkey | 168 | [`countries/Turkey.m3u`](countries/Turkey.m3u) |
| Peru | 161 | [`countries/Peru.m3u`](countries/Peru.m3u) |
| Netherlands | 158 | [`countries/Netherlands.m3u`](countries/Netherlands.m3u) |
| _…and 152 more countries_ | | [Full country index](countries/README.md) |

## A&E and A+E Networks channels (`playlists/AE_Channels.m3u`)

- **Confirmed working:** 195 / 248 unique links (dead: 21, unverified: 32)

## Reference-source checks (not automatically imported)

| Reference | Check | Channels seen | Playlist links | Ingest status | Note |
|---|---|---:|---:|---|---|
| eja.tv | reachable | - | 0 | not_imported | The site is checked for reachability only. No static M3U export was verified; it is not scraped/imported as channels. Configure EJA_M3U_URL only if you have an authorized direct playlist URL. |
| StepDaddyLiveHD | failed | - | 0 | not_imported | Repository tree is checked for static M3U files. The project describes a self-hosted proxy whose playlist is generated at an instance URL; configure STEPDADDYLIVEHD_PLAYLIST_URL to check a hosted instance. — GET https://api.github.com/repos/gookie-dev/StepDaddyLiveHD failed: HTTP Error 404: Not Found |
| dlive.sx | failed | - | 0 | not_imported | DaddyLiveHD 24/7 channel index. The page lists channels as HTML player pages (/stream/stream-<id>.php) whose stream address is resolved by JavaScript at run time, and its channels/schedule API needs a key issued by the operator, so the site publishes no static playlist. The catalogue is counted for visibility only and no channel is imported. Set DLIVE_M3U_URL to an authorized direct playlist URL - for example one generated by a self-hosted proxy - to import it and have every link checked like any other source. — GET https://dlive.sx/24-7-channels.php failed: <urlopen error [Errno -2] Name or service not known> |
| xyzstreams | reachable | - | 0 | not_imported | Live-event index (soccer, NFL, NBA and more) whose schedules the site renders in the viewer's own time zone and whose streams are resolved by JavaScript inside its player pages, so it publishes no static playlist. Checked for reachability only and never imported as channels; its backup index is https://xyzstreams.space/alt.html. Configure XYZSTREAMS_M3U_URL only if you have an authorized direct playlist. |
| ppv.st | reachable | - | 0 | not_imported | Live-event directory (NFL, college football, basketball, soccer, PPV cards) that lists its fixtures and countdowns but serves no static M3U; the page itself now points readers to https://mirrors.st/ for its current address. Checked for reachability only, never imported. Configure PPVST_M3U_URL only if you have an authorized direct playlist. |
| Easy-Web-TV-M3u8 | reachable | - | 0 | no_static_playlist | zhangboheng's all-in-one web TV catalogue. Its country pages are generated in the browser from the iptv-org public API (which this repository already reads through the iptv-org source), and the repository tree publishes no .m3u file at all, so there is nothing to import. This check counts the playlists it carries so a future static export is noticed. |
| iptvcat | reachable | - | 0 | not_imported | IPTV Cat's US catalogue (1,621 channels, 1,593 online on 2026-11-24; 14,018 worldwide). Each row offers only a single-channel wrapper playlist (list.iptvcat.net/my_list/s/<hash>.m3u8 around the real stream URL) and the bulk 'Download this list' action is built in the browser from a session list, so the site publishes no single static M3U the scraper can fetch and link-check as a source. Sampled wrapper URLs (e.g. the 30A TV feeds) are already in the published corpus, and the catalogue is smaller than the current lineup in both the US (1,621 vs ~2,900) and worldwide (14,018 vs 19,621). Checked for reachability only and never imported as channels; see docs/SOURCE-HUNT-2026-11-24.md. If IPTV Cat ever publishes a static bulk M3U, add it as a source and let the daily link check decide what survives. |
| gradetv | reachable | - | 0 | not_imported | Grade TV (iptv-org Providers discussion #769) is a browser catalogue and M3U exporter over the iptv-org channel data - its ids are iptv-org ids such as 00sReplay.us and 3ABNEnglish.us - so it duplicates the iptv-org source already configured. Checked for reachability only and never imported. |
| broadcast-atlas | reachable | - | 0 | not_imported | Broadcast Atlas (iptv-org Providers discussion #845) is a directory and player built on iptv-org's channel data, with each channel keeping its iptv-org identifier; it publishes no playlist of its own, so importing it would only re-fetch the iptv-org source. Checked for reachability only and never imported as channels. |
| open-tv-atlas | reachable | - | 0 | not_imported | Open TV Atlas (iptv-org Providers discussion #968) generates M3U URLs by combining iptv-org language, category and quality slices, so every link it can produce already arrives through the configured iptv-org source. Checked for reachability only and never imported as channels. |
| pflix | failed | - | 0 | not_imported | PFlix live catalogue, checked 2026-11-25: 58 Sports, 61 News, 200 Entertainment, 110 Movies & Series, 38 Kids, 22 Music, 24 Documentary and 32 Lifestyle channels, all played by its own Cloudflare-protected web player. It publishes no static M3U and no public channel API, its cards resolve streams inside the page, and it carries no BBC America (BBC News and BBC Earth are present), so there is nothing this repository can import from it. Checked for reachability only and never imported as channels. — GET https://pflix.net/live failed: HTTP Error 403: Forbidden |

## Diagnostics

| Result | Dead | Unverified | What to check next |
|---|---:|---:|---|
| HTTP 403 | 0 | 2443 | Access denied, authentication, referrer, or geo restrictions may be involved; verify the source headers and test from the intended region. |
| HTTP 404 | 1824 | 0 | The upstream path is missing or expired; check the source playlist and replace the URL if the publisher has a current one. |
| TimeoutError | 0 | 1583 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| HTTP 429 | 0 | 955 | The host rate-limited the check; this scraper now limits parallel requests per host and retries with Retry-After/backoff. |
| HTTP 401 | 0 | 719 | Access denied, authentication, referrer, or geo restrictions may be involved; verify the source headers and test from the intended region. |
| gaierror | 0 | 426 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| html page, not a stream | 361 | 0 | The URL returned a web page rather than media; the source may need a direct stream URL or player-specific redirect. |
| ConnectionRefusedError | 0 | 268 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 185 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 400 | 125 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 503 | 0 | 118 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 115 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 109 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| SSLError | 0 | 79 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: empty HLS playlist (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 66 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| RemoteDisconnected | 0 | 44 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 410 | 43 | 0 | The upstream path is missing or expired; check the source playlist and replace the URL if the publisher has a current one. |
| quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 36 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 35 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: connection refused (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 30 | 0 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: variant HTTP 400 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 22 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| OSError | 0 | 21 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 504 | 0 | 20 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 19 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 19 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: HTTP 404 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 18 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 18 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 500 | 0 | 16 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: HTTP 404 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 16 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 502 | 0 | 15 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| SSLEOFError | 0 | 15 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| empty response | 15 | 0 | The server returned no stream data; check whether the source requires an active session or has expired. |
| not probed: unsupported scheme rtmp | 0 | 14 | This scheme cannot be validated with HTTP; it is retained in the all-links playlist but is not advertised as confirmed working. |
| quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 12 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 451 | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| live-event gate: offline (empty HLS playlist) | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP dns lookup failed (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty HLS playlist (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 10 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 403 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 10 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: HTTP 404 (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 9 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 530 | 0 | 7 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| invalid URL | 7 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: HTTP 404 (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 7 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: dns lookup failed (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 7 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 7 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| ConnectionResetError | 0 | 6 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| HTTP 444 | 6 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 511 | 0 | 5 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| HTTP 567 | 0 | 5 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: connection refused (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 5 | 0 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| live-event gate: unreachable (HTTP 503) | 0 | 4 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty response (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 4 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, dns lookup failed (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 4 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, empty segment (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 4 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 400 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 4 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: dns lookup failed (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, empty segment (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 403 (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 407 | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 523 | 0 | 2 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: dash manifest has no representations (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty response (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty response (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: html page, not a stream (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 401 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 403 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 404 (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 302 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 405 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 406 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 421 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 574 | 0 | 1 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| deep check: offline (HTTP 404) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| live-event gate: HTTP 403 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| live-event gate: offline (html page, not a stream) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| live-event gate: retired dead event URL | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| not probed: unsupported scheme srt | 0 | 1 | This scheme cannot be validated with HTTP; it is retained in the all-links playlist but is not advertised as confirmed working. |
| quarantined: html page, not a stream (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 401 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 416 (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 416 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 416 (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, empty segment (failed the deep check 1x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, segment too small (214 bytes) (failed the deep check 2x, last 2026-11-28T15:41:12Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 404 (failed the deep check 2x, last 2026-12-02T02:23:31Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 410 (failed the deep check 1x, last 2026-12-02T02:23:31Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |

### Run/source issues

- Reference check 'StepDaddyLiveHD' failed: GET https://api.github.com/repos/gookie-dev/StepDaddyLiveHD failed: HTTP Error 404: Not Found
- Reference check 'dlive.sx' failed: GET https://dlive.sx/24-7-channels.php failed: <urlopen error [Errno -2] Name or service not known>
- Reference check 'pflix' failed: GET https://pflix.net/live failed: HTTP Error 403: Forbidden
- [doms9-events] fetch/parse failed: suspicious source shrink: 846 cached entries -> 345 fetched; using previous cache (accept an intentional shrink with --accept-source-shrink or allow_large_shrink)
- Live-event gate refused 12 fixture(s) with no working feed.
- 6767 links could not be confirmed after retries (see unverified details).
- 3240 links returned a confirmed failure (see dead details).
