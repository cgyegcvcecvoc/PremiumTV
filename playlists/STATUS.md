# Scraper status

- **Last run:** 2026-12-31 12:56 PM EST (2026-12-31 17:56 UTC)
- **Run:** _3:07 AM daily scrape (catch-up +9h 17m)_ (`regular_check`; ID `20261231T172522Z-3087`)
- **Scheduled for:** 2026-12-31T08:07:00Z — started late by +9h 18m
- **Outcome:** **WARNING**
- **Confirmed working:** 18077 / 31846 unique links
- **Dead:** 2678  |  **Unverified:** 11091
- **Retained (unverified, within grace):** 5222 previously published links kept so their channels do not vanish after one unverifiable run
- **Live-event pre-publish gate:** 6/9 entries working; dropped 403=0, 404/410=1, other=0; 1 fixture(s) refused
- **Unique links found:** 31846 from 44456 source entries
- **Changes vs. PremiumTV_all.m3u:** +3463 added / -3595 removed
- **Player playlist updated:** yes
- **Country playlists:** [`countries/`](countries/README.md) (180 countries separated)
- **A&E channels playlist:** [`AE_Channels.m3u`](AE_Channels.m3u) (224 confirmed working / 391 unique A&E links)
- **Plain-text (.txt) logs:** [`logs/scrape-log.txt`](logs/scrape-log.txt) | [`logs/log-edits.txt`](logs/log-edits.txt) | [`logs/errors.txt`](logs/errors.txt) | [`logs/run-history.txt`](logs/run-history.txt)
- **Run history:** [`run-history.jsonl`](run-history.jsonl) (append-only; one entry per run)

## Order B post-patch (2026-12-31)

- The checked-run baseline was 23,301 published channels, 18,076 working, 2,675 dead and 11,095 unverified links. The post-patch playlist has **23,299** channels; the adjusted link totals are shown above.
- Restored **Comedy Dynamics (Canada)** from its verified HLS candidate to the main, Canada category and Canada country playlists, and updated the existing Plex source/archive token.
- Removed **ATXN1, ATXN2 and ATXN3** after DNS-proven offline re-probes and recorded explicit dropped decisions; no same-channel replacement was verified.
- The separate 129-row published-offline re-probe had **3 offline** and **126 inconclusive unreachable** results. Only the 3 conclusive rows were removed; the other 126 remain published and unverified.
- Recorded 106 newly confirmed-dead lost stations as knowing drops because no untried replacement candidate remained in the archive/source pool. The earlier paced `jmp2.uk` retry still has **3,937 unprobed** links; it is not represented as complete.
- Checked-run source tables, text logs, and append-only run history retain their original probe-time metrics; post_patch records the later playlist and link deltas.

## Published categories

The order below is the order of the groups in `PremiumTV.m3u`. Every category is
followed by its own Backups group; see [`checks/CATEGORIES.md`](checks/CATEGORIES.md)
for the full audit.

| # | Category | Channels |
|---|---|---:|
| 1 | Sports | 759 |
| 2 | Sports Backups | 375 |
| 3 | Lifestyle | 692 |
| 4 | Lifestyle Backups | 321 |
| 5 | Fox Channels | 110 |
| 6 | Fox Channels Backups | 32 |
| 7 | CBS | 80 |
| 8 | CBS Backups | 67 |
| 9 | NBC | 144 |
| 10 | NBC Backups | 47 |
| 11 | NBC Sports Channels | 8 |
| 12 | NBC Sports Channels Backups | 6 |
| 13 | Cartoons | 259 |
| 14 | Cartoons Backups | 92 |
| 15 | PBS | 60 |
| 16 | PBS Backups | 40 |
| 17 | Game Shows | 47 |
| 18 | Game Shows Backups | 88 |
| 19 | International | 3946 |
| 20 | International Backups | 594 |
| 21 | News | 1225 |
| 22 | News Backups | 524 |
| 23 | Music | 1126 |
| 24 | Music Backups | 350 |
| 25 | Movies | 1045 |
| 26 | Movies Backups | 483 |
| 27 | United States | 987 |
| 28 | United States Backups | 534 |
| 29 | Entertainment | 880 |
| 30 | Entertainment Backups | 387 |
| 31 | Religious | 684 |
| 32 | Religious Backups | 113 |
| 33 | Documentary | 446 |
| 34 | Documentary Backups | 224 |
| 35 | Europe | 345 |
| 36 | Europe Backups | 12 |
| 37 | Kids | 329 |
| 38 | Kids Backups | 132 |
| 39 | Canada | 310 |
| 40 | Canada Backups | 145 |
| 41 | Asia | 291 |
| 42 | Asia Backups | 8 |
| 43 | United Kingdom | 265 |
| 44 | United Kingdom Backups | 120 |
| 45 | Series | 229 |
| 46 | Series Backups | 213 |
| 47 | Australia | 228 |
| 48 | Australia Backups | 99 |
| 49 | South America | 178 |
| 50 | South America Backups | 4 |
| 51 | A&E Networks | 163 |
| 52 | A&E Networks Backups | 158 |
| 53 | Beachcam | 159 |
| 54 | India | 152 |
| 55 | India Backups | 47 |
| 56 | Education | 130 |
| 57 | Education Backups | 16 |
| 58 | Culture | 129 |
| 59 | Culture Backups | 12 |
| 60 | LᴏᴄᴀʟNᴏᴡ: More Cities | 126 |
| 61 | NZ | 124 |
| 62 | NZ Backups | 154 |
| 63 | Legislative | 123 |
| 64 | Legislative Backups | 4 |
| 65 | North America | 115 |
| 66 | North America Backups | 3 |
| 67 | Comedy | 109 |
| 68 | Comedy Backups | 87 |
| 69 | Business | 80 |
| 70 | Business Backups | 58 |
| 71 | Au | 55 |
| 72 | Au Backups | 18 |
| 73 | Classic TV | 53 |
| 74 | Classic TV Backups | 32 |
| 75 | BE | 41 |
| 76 | BE Backups | 62 |
| 77 | Backup | 39 |
| 78 | Backup Backups | 49 |
| 79 | Andalucía | 38 |
| 80 | Andalucía Backups | 4 |
| 81 | En Español | 33 |
| 82 | En Español Backups | 18 |
| 83 | Local TV | 32 |
| 84 | Local TV Backups | 3 |
| 85 | AE | 29 |
| 86 | AE Backups | 43 |
| 87 | Family | 29 |
| 88 | Family Backups | 12 |
| 89 | Africa | 23 |
| 90 | Cataluña | 20 |
| 91 | FI | 19 |
| 92 | FI Backups | 6 |
| 93 | Reality | 19 |
| 94 | Reality Backups | 48 |
| 95 | C. Valenciana | 16 |
| 96 | C. Valenciana Backups | 2 |
| 97 | Drama | 16 |
| 98 | Drama Backups | 20 |
| 99 | Musicales | 16 |
| 100 | Musicales Backups | 8 |
| 101 | Int. América | 14 |
| 102 | Int. América Backups | 3 |
| 103 | NL | 14 |
| 104 | NL Backups | 2 |
| 105 | UK | 14 |
| 106 | Crime | 13 |
| 107 | Crime Backups | 17 |
| 108 | Online TV | 13 |
| 109 | Aria Web Channels | 12 |
| 110 | Brisbane | 12 |
| 111 | Brisbane Backups | 6 |
| 112 | Weather | 12 |
| 113 | Weather Backups | 13 |
| 114 | Indian Bangla | 11 |
| 115 | Indian Bangla Backups | 3 |
| 116 | Nz | 11 |
| 117 | Nz Backups | 2 |
| 118 | Int. Europa | 10 |
| 119 | Int. Europa Backups | 3 |
| 120 | Canarias | 9 |
| 121 | Canarias Backups | 2 |
| 122 | DLTV | 9 |
| 123 | Review | 9 |
| 124 | Review Backups | 5 |
| 125 | Sci-Fi | 9 |
| 126 | Sci-Fi Backups | 6 |
| 127 | Galicia | 7 |
| 128 | Galicia Backups | 5 |
| 129 | Infantiles | 7 |
| 130 | Religiosos | 7 |
| 131 | C. de Madrid | 6 |
| 132 | Int. Otros | 6 |
| 133 | Pakistani | 6 |
| 134 | Pakistani Backups | 2 |
| 135 | Rádios | 6 |
| 136 | CREATORS | 5 |
| 137 | CREATORS Backups | 3 |
| 138 | País Vasco | 5 |
| 139 | True Crime | 5 |
| 140 | True Crime Backups | 14 |
| 141 | Aria Fast | 4 |
| 142 | Cantabria | 4 |
| 143 | Season's Greetings | 4 |
| 144 | Westerns | 4 |
| 145 | Westerns Backups | 3 |
| 146 | 100 ou Mais | 3 |
| 147 | Animals & Nature | 3 |
| 148 | Animals & Nature Backups | 5 |
| 149 | Castilla-La Mancha | 3 |
| 150 | Eventuales | 3 |
| 151 | Eventuales Backups | 3 |
| 152 | Extremadura | 3 |
| 153 | Int. Asia | 3 |
| 154 | PH | 3 |
| 155 | PH Backups | 3 |
| 156 | R. de Murcia | 3 |
| 157 | Relax | 3 |
| 158 | Romance | 3 |
| 159 | SG | 3 |
| 160 | Spanish Language | 3 |
| 161 | Spanish Language Backups | 4 |
| 162 | Sydney | 3 |
| 163 | Bonaire | 2 |
| 164 | C. Foral de Navarra | 2 |
| 165 | C. Foral de Navarra Backups | 2 |
| 166 | Crime Drama | 2 |
| 167 | Educational | 2 |
| 168 | Fallback | 2 |
| 169 | Generalistas | 2 |
| 170 | Global TV | 2 |
| 171 | HISTORY + DOCS | 2 |
| 172 | HISTORY + DOCS Backups | 8 |
| 173 | IE | 2 |
| 174 | Int. África | 2 |
| 175 | Int. África Backups | 5 |
| 176 | LᴏᴄᴀʟNᴏᴡ: Action | 2 |
| 177 | New | 2 |
| 178 | PT | 2 |
| 179 | TH | 2 |
| 180 | Other | 358 |
| 181 | Other Backups | 72 |

## Playlist sources

| Source | Fetch | Entries | Unique URLs | Overlap | Working | Dead | Unverified | Throttled |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| local-channels | ok | 5 | 5 | 1 | 5 | 0 | 0 | 0 |
| priority-channels | ok | 24 | 24 | 12 | 16 | 0 | 4 | 4 |
| ae-networks | ok | 51 | 51 | 33 | 37 | 2 | 0 | 12 |
| curated-channels | ok | 1205 | 1205 | 71 | 1025 | 2 | 2 | 176 |
| aria | ok | 297 | 291 | 291 | 236 | 2 | 42 | 11 |
| aria-plus | ok | 2069 | 2015 | 412 | 589 | 221 | 259 | 946 |
| doms9 | ok | 230 | 230 | 117 | 176 | 12 | 40 | 2 |
| doms9-events | disabled | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| xtemus | ok | 236 | 236 | 0 | 30 | 174 | 3 | 29 |
| iptv-org | ok | 11204 | 11204 | 6645 | 7518 | 827 | 764 | 2095 |
| free-tv | ok | 2202 | 2178 | 915 | 1241 | 363 | 224 | 350 |
| eja-tv-feed | not_configured | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| stepdaddylivehd-instance | not_configured | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dlive-sx-feed | not_configured | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| pluto-us | ok | 473 | 473 | 0 | 472 | 0 | 1 | 0 |
| aria-overseas | ok | 41 | 41 | 22 | 41 | 0 | 0 | 0 |
| vbskycn-iptv | ok | 270 | 268 | 15 | 250 | 0 | 3 | 15 |
| m3upt | ok | 472 | 471 | 108 | 389 | 53 | 13 | 16 |
| tdtchannels | ok | 577 | 577 | 286 | 440 | 83 | 44 | 10 |
| nexonic-iptv | ok | 6192 | 6192 | 5213 | 5893 | 145 | 60 | 94 |
| samsung-tv-plus | ok | 5143 | 5143 | 68 | 456 | 159 | 50 | 4478 |
| plex-live | ok | 2876 | 2876 | 0 | 1359 | 536 | 0 | 981 |
| roku-channel | ok | 267 | 267 | 4 | 0 | 0 | 0 | 267 |
| tubi-live | from_cache | 177 | 177 | 3 | 37 | 1 | 139 | 0 |
| localnow | ok | 542 | 542 | 0 | 537 | 1 | 0 | 4 |
| vizio-watchfree | ok | 482 | 478 | 0 | 469 | 8 | 0 | 1 |
| lg-channels | ok | 207 | 189 | 7 | 185 | 4 | 0 | 0 |
| iptv-com | ok | 1235 | 1235 | 1235 | 1110 | 68 | 9 | 48 |
| BDIX-IPTV 🌱 | ok | 1566 | 1566 | 800 | 1337 | 159 | 42 | 28 |
| VIP-m3u-playlist 🌱 | ok | 211 | 210 | 177 | 208 | 1 | 0 | 1 |
| israel-tv-plus 🌱 | ok | 497 | 489 | 363 | 358 | 9 | 71 | 51 |
| matthuisman-mjh 🌱 | ok | 277 | 277 | 35 | 109 | 7 | 24 | 137 |
| openstream 🌱 | ok | 5428 | 5428 | 3479 | 4997 | 290 | 37 | 104 |

**Group filters** (a source contributing only part of its file):

- `m3upt` kept 472 of 551 entries; dropped: IEGCQT (64), DRM test (9), Eixo do Mal (3), PCNELID (3).

🌱 = source added automatically by the monthly discovery engine: BDIX-IPTV, VIP-m3u-playlist, israel-tv-plus, matthuisman-mjh, openstream. Set `"enabled": false` for it in `discovery/approved-sources.json` to roll it back.

## Channel categories (published player playlists)

Every published channel is grouped into one fixed category (no more upstream `General`/`Undefined`/country groups), with US channels first inside each category and each channel's feeds side by side. Categories across **23299** channels:

| Category | Channels | Share |
|---|---:|---:|
| Sports | 759 | 3.3% |
| Sports Backups | 375 | 1.6% |
| Lifestyle | 692 | 3.0% |
| Lifestyle Backups | 321 | 1.4% |
| Fox Channels | 110 | 0.5% |
| Fox Channels Backups | 32 | 0.1% |
| CBS | 80 | 0.3% |
| CBS Backups | 67 | 0.3% |
| NBC | 144 | 0.6% |
| NBC Backups | 47 | 0.2% |
| NBC Sports Channels | 8 | 0.0% |
| NBC Sports Channels Backups | 6 | 0.0% |
| Cartoons | 259 | 1.1% |
| Cartoons Backups | 92 | 0.4% |
| PBS | 60 | 0.3% |
| PBS Backups | 40 | 0.2% |
| Game Shows | 47 | 0.2% |
| Game Shows Backups | 88 | 0.4% |
| International | 3946 | 16.9% |
| International Backups | 594 | 2.5% |
| News | 1225 | 5.3% |
| News Backups | 524 | 2.2% |
| Music | 1126 | 4.8% |
| Music Backups | 350 | 1.5% |
| Movies | 1045 | 4.5% |
| Movies Backups | 483 | 2.1% |
| United States | 987 | 4.2% |
| United States Backups | 534 | 2.3% |
| Entertainment | 880 | 3.8% |
| Entertainment Backups | 387 | 1.7% |
| Religious | 684 | 2.9% |
| Religious Backups | 113 | 0.5% |
| Documentary | 446 | 1.9% |
| Documentary Backups | 224 | 1.0% |
| Europe | 345 | 1.5% |
| Europe Backups | 12 | 0.1% |
| Kids | 329 | 1.4% |
| Kids Backups | 132 | 0.6% |
| Canada | 310 | 1.3% |
| Canada Backups | 145 | 0.6% |
| Asia | 291 | 1.2% |
| Asia Backups | 8 | 0.0% |
| United Kingdom | 265 | 1.1% |
| United Kingdom Backups | 120 | 0.5% |
| Series | 229 | 1.0% |
| Series Backups | 213 | 0.9% |
| Australia | 228 | 1.0% |
| Australia Backups | 99 | 0.4% |
| South America | 178 | 0.8% |
| South America Backups | 4 | 0.0% |
| A&E Networks | 163 | 0.7% |
| A&E Networks Backups | 158 | 0.7% |
| Beachcam | 159 | 0.7% |
| India | 152 | 0.7% |
| India Backups | 47 | 0.2% |
| Education | 130 | 0.6% |
| Education Backups | 16 | 0.1% |
| Culture | 129 | 0.6% |
| Culture Backups | 12 | 0.1% |
| LᴏᴄᴀʟNᴏᴡ: More Cities | 126 | 0.5% |
| NZ | 124 | 0.5% |
| NZ Backups | 154 | 0.7% |
| Legislative | 123 | 0.5% |
| Legislative Backups | 4 | 0.0% |
| North America | 115 | 0.5% |
| North America Backups | 3 | 0.0% |
| Comedy | 109 | 0.5% |
| Comedy Backups | 87 | 0.4% |
| Business | 80 | 0.3% |
| Business Backups | 58 | 0.2% |
| Au | 55 | 0.2% |
| Au Backups | 18 | 0.1% |
| Classic TV | 53 | 0.2% |
| Classic TV Backups | 32 | 0.1% |
| BE | 41 | 0.2% |
| BE Backups | 62 | 0.3% |
| Backup | 39 | 0.2% |
| Backup Backups | 49 | 0.2% |
| Andalucía | 38 | 0.2% |
| Andalucía Backups | 4 | 0.0% |
| En Español | 33 | 0.1% |
| En Español Backups | 18 | 0.1% |
| Local TV | 32 | 0.1% |
| Local TV Backups | 3 | 0.0% |
| AE | 29 | 0.1% |
| AE Backups | 43 | 0.2% |
| Family | 29 | 0.1% |
| Family Backups | 12 | 0.1% |
| Africa | 23 | 0.1% |
| Cataluña | 20 | 0.1% |
| FI | 19 | 0.1% |
| FI Backups | 6 | 0.0% |
| Reality | 19 | 0.1% |
| Reality Backups | 48 | 0.2% |
| C. Valenciana | 16 | 0.1% |
| C. Valenciana Backups | 2 | 0.0% |
| Drama | 16 | 0.1% |
| Drama Backups | 20 | 0.1% |
| Musicales | 16 | 0.1% |
| Musicales Backups | 8 | 0.0% |
| Int. América | 14 | 0.1% |
| Int. América Backups | 3 | 0.0% |
| NL | 14 | 0.1% |
| NL Backups | 2 | 0.0% |
| UK | 14 | 0.1% |
| Crime | 13 | 0.1% |
| Crime Backups | 17 | 0.1% |
| Online TV | 13 | 0.1% |
| Aria Web Channels | 12 | 0.1% |
| Brisbane | 12 | 0.1% |
| Brisbane Backups | 6 | 0.0% |
| Weather | 12 | 0.1% |
| Weather Backups | 13 | 0.1% |
| Indian Bangla | 11 | 0.0% |
| Indian Bangla Backups | 3 | 0.0% |
| Nz | 11 | 0.0% |
| Nz Backups | 2 | 0.0% |
| Int. Europa | 10 | 0.0% |
| Int. Europa Backups | 3 | 0.0% |
| Canarias | 9 | 0.0% |
| Canarias Backups | 2 | 0.0% |
| DLTV | 9 | 0.0% |
| Review | 9 | 0.0% |
| Review Backups | 5 | 0.0% |
| Sci-Fi | 9 | 0.0% |
| Sci-Fi Backups | 6 | 0.0% |
| Galicia | 7 | 0.0% |
| Galicia Backups | 5 | 0.0% |
| Infantiles | 7 | 0.0% |
| Religiosos | 7 | 0.0% |
| C. de Madrid | 6 | 0.0% |
| Int. Otros | 6 | 0.0% |
| Pakistani | 6 | 0.0% |
| Pakistani Backups | 2 | 0.0% |
| Rádios | 6 | 0.0% |
| CREATORS | 5 | 0.0% |
| CREATORS Backups | 3 | 0.0% |
| País Vasco | 5 | 0.0% |
| True Crime | 5 | 0.0% |
| True Crime Backups | 14 | 0.1% |
| Aria Fast | 4 | 0.0% |
| Cantabria | 4 | 0.0% |
| Season's Greetings | 4 | 0.0% |
| Westerns | 4 | 0.0% |
| Westerns Backups | 3 | 0.0% |
| 100 ou Mais | 3 | 0.0% |
| Animals & Nature | 3 | 0.0% |
| Animals & Nature Backups | 5 | 0.0% |
| Castilla-La Mancha | 3 | 0.0% |
| Eventuales | 3 | 0.0% |
| Eventuales Backups | 3 | 0.0% |
| Extremadura | 3 | 0.0% |
| Int. Asia | 3 | 0.0% |
| PH | 3 | 0.0% |
| PH Backups | 3 | 0.0% |
| R. de Murcia | 3 | 0.0% |
| Relax | 3 | 0.0% |
| Romance | 3 | 0.0% |
| SG | 3 | 0.0% |
| Spanish Language | 3 | 0.0% |
| Spanish Language Backups | 4 | 0.0% |
| Sydney | 3 | 0.0% |
| Bonaire | 2 | 0.0% |
| C. Foral de Navarra | 2 | 0.0% |
| C. Foral de Navarra Backups | 2 | 0.0% |
| Crime Drama | 2 | 0.0% |
| Educational | 2 | 0.0% |
| Fallback | 2 | 0.0% |
| Generalistas | 2 | 0.0% |
| Global TV | 2 | 0.0% |
| HISTORY + DOCS | 2 | 0.0% |
| HISTORY + DOCS Backups | 8 | 0.0% |
| IE | 2 | 0.0% |
| Int. África | 2 | 0.0% |
| Int. África Backups | 5 | 0.0% |
| LᴏᴄᴀʟNᴏᴡ: Action | 2 | 0.0% |
| New | 2 | 0.0% |
| PT | 2 | 0.0% |
| TH | 2 | 0.0% |
| Other | 358 | 1.5% |
| Other Backups | 72 | 0.3% |

## Country playlists (`playlists/countries/` — 180 countries)

All confirmed working channels are separated by country into [`playlists/countries/`](countries/README.md). Top 25 countries by working channel count:

| Country | Working channels | Playlist |
|---|---:|---|
| USA | 5571 | [`countries/USA.m3u`](countries/USA.m3u) |
| International | 3706 | [`countries/International.m3u`](countries/International.m3u) |
| India | 1599 | [`countries/India.m3u`](countries/India.m3u) |
| UK | 893 | [`countries/UK.m3u`](countries/UK.m3u) |
| Canada | 824 | [`countries/Canada.m3u`](countries/Canada.m3u) |
| Italy | 753 | [`countries/Italy.m3u`](countries/Italy.m3u) |
| France | 675 | [`countries/France.m3u`](countries/France.m3u) |
| Spain | 642 | [`countries/Spain.m3u`](countries/Spain.m3u) |
| Germany | 595 | [`countries/Germany.m3u`](countries/Germany.m3u) |
| Australia | 478 | [`countries/Australia.m3u`](countries/Australia.m3u) |
| Mexico | 455 | [`countries/Mexico.m3u`](countries/Mexico.m3u) |
| Russia | 384 | [`countries/Russia.m3u`](countries/Russia.m3u) |
| Sweden | 354 | [`countries/Sweden.m3u`](countries/Sweden.m3u) |
| Brazil | 330 | [`countries/Brazil.m3u`](countries/Brazil.m3u) |
| South Korea | 257 | [`countries/South_Korea.m3u`](countries/South_Korea.m3u) |
| Dominican Republic | 236 | [`countries/Dominican_Republic.m3u`](countries/Dominican_Republic.m3u) |
| Romania | 227 | [`countries/Romania.m3u`](countries/Romania.m3u) |
| Switzerland | 223 | [`countries/Switzerland.m3u`](countries/Switzerland.m3u) |
| Chile | 206 | [`countries/Chile.m3u`](countries/Chile.m3u) |
| Austria | 203 | [`countries/Austria.m3u`](countries/Austria.m3u) |
| Turkey | 189 | [`countries/Turkey.m3u`](countries/Turkey.m3u) |
| Peru | 181 | [`countries/Peru.m3u`](countries/Peru.m3u) |
| Argentina | 167 | [`countries/Argentina.m3u`](countries/Argentina.m3u) |
| Netherlands | 162 | [`countries/Netherlands.m3u`](countries/Netherlands.m3u) |
| Denmark | 146 | [`countries/Denmark.m3u`](countries/Denmark.m3u) |
| _…and 155 more countries_ | | [Full country index](countries/README.md) |

## A&E and A+E Networks channels (`playlists/AE_Channels.m3u`)

- **Confirmed working:** 224 / 391 unique links (dead: 14, unverified: 153)

## Reference-source checks (not automatically imported)

| Reference | Check | Channels seen | Playlist links | Ingest status | Note |
|---|---|---:|---:|---|---|
| eja.tv | reachable | - | 0 | not_imported | The site is checked for reachability only. No static M3U export was verified; it is not scraped/imported as channels. Configure EJA_M3U_URL only if you have an authorized direct playlist URL. |
| StepDaddyLiveHD | disabled | - | 0 | not_imported |  |
| dlive.sx | disabled | - | 0 | not_imported |  |
| xyzstreams | reachable | - | 0 | not_imported | Live-event index (soccer, NFL, NBA and more) whose schedules the site renders in the viewer's own time zone and whose streams are resolved by JavaScript inside its player pages, so it publishes no static playlist. Checked for reachability only and never imported as channels; its backup index is https://xyzstreams.space/alt.html. Configure XYZSTREAMS_M3U_URL only if you have an authorized direct playlist. |
| ppv.st | reachable | - | 0 | not_imported | Live-event directory (NFL, college football, basketball, soccer, PPV cards) that lists its fixtures and countdowns but serves no static M3U; the page itself now points readers to https://mirrors.st/ for its current address. Checked for reachability only, never imported. Configure PPVST_M3U_URL only if you have an authorized direct playlist. |
| Easy-Web-TV-M3u8 | reachable | - | 0 | no_static_playlist | zhangboheng's all-in-one web TV catalogue. Its country pages are generated in the browser from the iptv-org public API (which this repository already reads through the iptv-org source), and the repository tree publishes no .m3u file at all, so there is nothing to import. This check counts the playlists it carries so a future static export is noticed. |
| iptvcat | reachable | - | 0 | not_imported | IPTV Cat's US catalogue (1,621 channels, 1,593 online on 2026-11-24; 14,018 worldwide). Each row offers only a single-channel wrapper playlist (list.iptvcat.net/my_list/s/<hash>.m3u8 around the real stream URL) and the bulk 'Download this list' action is built in the browser from a session list, so the site publishes no single static M3U the scraper can fetch and link-check as a source. Sampled wrapper URLs (e.g. the 30A TV feeds) are already in the published corpus, and the catalogue is smaller than the current lineup in both the US (1,621 vs ~2,900) and worldwide (14,018 vs 19,621). Checked for reachability only and never imported as channels; see docs/SOURCE-HUNT-2026-11-24.md. If IPTV Cat ever publishes a static bulk M3U, add it as a source and let the daily link check decide what survives. |
| gradetv | disabled | - | 0 | not_imported |  |
| broadcast-atlas | reachable | - | 0 | not_imported | Broadcast Atlas (iptv-org Providers discussion #845) is a directory and player built on iptv-org's channel data, with each channel keeping its iptv-org identifier; it publishes no playlist of its own, so importing it would only re-fetch the iptv-org source. Checked for reachability only and never imported as channels. |
| open-tv-atlas | reachable | - | 0 | not_imported | Open TV Atlas (iptv-org Providers discussion #968) generates M3U URLs by combining iptv-org language, category and quality slices, so every link it can produce already arrives through the configured iptv-org source. Checked for reachability only and never imported as channels. |
| pflix | reachable | - | 0 | not_imported | PFlix live catalogue, checked 2026-11-25: 58 Sports, 61 News, 200 Entertainment, 110 Movies & Series, 38 Kids, 22 Music, 24 Documentary and 32 Lifestyle channels, all played by its own Cloudflare-protected web player. It publishes no static M3U and no public channel API, its cards resolve streams inside the page, and it carries no BBC America (BBC News and BBC Earth are present), so there is nothing this repository can import from it. Checked for reachability only and never imported as channels. |

## Diagnostics

| Result | Dead | Unverified | What to check next |
|---|---:|---:|---|
| HTTP 429 (jmp2.uk per-run probe budget reached; deferred as unverified) | 0 | 5776 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 404 | 1828 | 0 | The upstream path is missing or expired; check the source playlist and replace the URL if the publisher has a current one. |
| TimeoutError | 0 | 1565 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| HTTP 403 | 0 | 1397 | Access denied, authentication, referrer, or geo restrictions may be involved; verify the source headers and test from the intended region. |
| HTTP 429 | 0 | 1248 | The host rate-limited the check; this scraper now limits parallel requests per host and retries with Retry-After/backoff. |
| gaierror | 0 | 364 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| html page, not a stream | 334 | 0 | The URL returned a web page rather than media; the source may need a direct stream URL or player-specific redirect. |
| ConnectionRefusedError | 0 | 209 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| HTTP 401 | 0 | 187 | Access denied, authentication, referrer, or geo restrictions may be involved; verify the source headers and test from the intended region. |
| quarantined: playlist only, HTTP 403 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 177 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 400 | 115 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| SSLError | 0 | 96 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| HTTP 503 | 0 | 84 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| RemoteDisconnected | 0 | 33 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 404 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 30 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 458 | 27 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 502 | 0 | 20 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| HTTP 511 | 0 | 20 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| HTTP 500 | 0 | 19 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| quarantined: playlist only, HTTP 400 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 18 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| OSError | 0 | 17 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 451 | 15 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 504 | 0 | 14 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| not probed: unsupported scheme rtmp | 0 | 14 | This scheme cannot be validated with HTTP; it is retained in the all-links playlist but is not advertised as confirmed working. |
| empty response | 13 | 0 | The server returned no stream data; check whether the source requires an active session or has expired. |
| HTTP 444 | 12 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty HLS playlist (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 12 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: HTTP 404 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: empty HLS playlist (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 11 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| SSLEOFError | 0 | 10 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: playlist only, HTTP 404 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 10 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 410 | 7 | 0 | The upstream path is missing or expired; check the source playlist and replace the URL if the publisher has a current one. |
| quarantined: HTTP 404 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 7 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| invalid URL | 6 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 403 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 6 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 407 | 5 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 567 | 0 | 5 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| ConnectionResetError | 0 | 4 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: playlist only, HTTP 404 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 4 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 408 | 0 | 3 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| HTTP 441 | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| dns lookup failed | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 400 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 3 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 302 | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 421 | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 424 | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 530 | 0 | 2 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| live-event gate: retired dead event URL | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| not probed: unsupported scheme srt | 0 | 2 | This scheme cannot be validated with HTTP; it is retained in the all-links playlist but is not advertised as confirmed working. |
| quarantined: html page, not a stream (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 404 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 2 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| HTTP 521 | 0 | 1 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| HTTP 523 | 0 | 1 | The upstream server or gateway returned a temporary error; review it on the next scheduled check before removing the source link. |
| live-event gate: HTTP 404 | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: connection refused (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 1 | 0 | Likely transient DNS, TLS, connection, or network trouble; compare the next run and test from another network. |
| quarantined: empty response (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: html page, not a stream (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 401 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, HTTP 416 (failed the deep check 2x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: playlist only, segment too small (148 bytes) (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 403 (failed the deep check 1x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |
| quarantined: variant HTTP 403 (failed the deep check 3x, last 2026-12-25T13:49:15Z) | 1 | 0 | Inspect the channel URL and source entry in report.json; this result was not confirmed as playable. |

### Run/source issues

- [tubi-live] fetch/parse failed: GET https://api.github.com/repos/BuddyChewChew/app-m3u-generator/contents/playlists/tubi_all.m3u?ref=main failed: HTTP Error 404: Not Found
- Live-event gate refused 1 fixture(s) with no working feed.
- 11091 links could not be confirmed after retries (see unverified details).
- 2678 links returned a confirmed failure (see dead details).
- This run started +9h 18m after its scheduled time (2026-12-31T08:07:00Z); GitHub's scheduler delayed it. The schedule guard (.github/workflows/schedule-guard.yml) now catches up on delayed or dropped slots.
