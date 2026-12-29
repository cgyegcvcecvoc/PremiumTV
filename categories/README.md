# Category shelf

- **Shelf rebuilt:** 2026-12-29 19:26 UTC (2026-12-29 02:26 PM EST) — _11:29 PM overnight recheck (catch-up +14h 26m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **5509** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 171 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 178 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 170 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 174 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 44 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 31 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 63 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 58 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 23 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 3 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 85 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 58 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 24 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 19 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 53 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 980 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 554 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 223 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 230 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 158 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 156 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 128 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 88 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 124 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 190 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | News | 122 | [`News.m3u`](USA/News.m3u) |
| 30 | News Backups | 103 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 31 | Religious | 115 | [`Religious.m3u`](USA/Religious.m3u) |
| 32 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 33 | Documentary | 111 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 34 | Documentary Backups | 116 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 35 | Kids | 83 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 82 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 74 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 64 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 115 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 41 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 56 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 36 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 26 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 49 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 18 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 25 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 12 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | En Español Backups | 13 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 731 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 378 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 639 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 311 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 103 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 31 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 66 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 135 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 43 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 6 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 224 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 93 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 56 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 38 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 49 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 86 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3661 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 495 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1153 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 502 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | United States | 984 | [`United_States.m3u`](All/United_States.m3u) |
| 24 | United States Backups | 558 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 25 | Music | 971 | [`Music.m3u`](All/Music.m3u) |
| 26 | Music Backups | 357 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 27 | Movies | 949 | [`Movies.m3u`](All/Movies.m3u) |
| 28 | Movies Backups | 472 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 29 | Entertainment | 808 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 30 | Entertainment Backups | 375 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 31 | Religious | 596 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 101 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 409 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 219 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 335 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 179 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | United Kingdom | 297 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 38 | United Kingdom Backups | 113 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 39 | Kids | 291 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 134 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | Europe | 267 | [`Europe.m3u`](All/Europe.m3u) |
| 42 | Europe Backups | 10 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 43 | Asia | 249 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | Asia Backups | 5 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 45 | Australia | 225 | [`Australia.m3u`](All/Australia.m3u) |
| 46 | Australia Backups | 90 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 47 | Series | 220 | [`Series.m3u`](All/Series.m3u) |
| 48 | Series Backups | 212 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 49 | Beachcam | 158 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 50 | India | 158 | [`India.m3u`](All/India.m3u) |
| 51 | India Backups | 50 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 52 | A&E Networks | 156 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 53 | A&E Networks Backups | 163 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 54 | NZ | 127 | [`NZ.m3u`](All/NZ.m3u) |
| 55 | NZ Backups | 168 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 56 | LᴏᴄᴀʟNᴏᴡ: More Cities | 126 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 57 | Culture | 124 | [`Culture.m3u`](All/Culture.m3u) |
| 58 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 59 | Legislative | 122 | [`Legislative.m3u`](All/Legislative.m3u) |
| 60 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 61 | Education | 115 | [`Education.m3u`](All/Education.m3u) |
| 62 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 63 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 64 | Comedy Backups | 81 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 65 | South America | 99 | [`South_America.m3u`](All/South_America.m3u) |
| 66 | Business | 77 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 56 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | North America | 58 | [`North_America.m3u`](All/North_America.m3u) |
| 69 | Au | 56 | [`Au.m3u`](All/Au.m3u) |
| 70 | Au Backups | 11 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 71 | Classic TV | 48 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 32 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | Backup | 39 | [`Backup.m3u`](All/Backup.m3u) |
| 74 | Backup Backups | 49 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 75 | Andalucía | 36 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 76 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 77 | Local TV | 35 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 78 | Local TV Backups | 5 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 79 | En Español | 33 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 80 | En Español Backups | 18 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 81 | Family | 28 | [`Family.m3u`](All/Family.m3u) |
| 82 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 83 | FI | 22 | [`FI.m3u`](All/FI.m3u) |
| 84 | FI Backups | 15 | [`FI_Backups.m3u`](All/FI_Backups.m3u) |
| 85 | Africa | 20 | [`Africa.m3u`](All/Africa.m3u) |
| 86 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 87 | BE | 19 | [`BE.m3u`](All/BE.m3u) |
| 88 | BE Backups | 26 | [`BE_Backups.m3u`](All/BE_Backups.m3u) |
| 89 | Reality | 19 | [`Reality.m3u`](All/Reality.m3u) |
| 90 | Reality Backups | 51 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 91 | AE | 18 | [`AE.m3u`](All/AE.m3u) |
| 92 | AE Backups | 20 | [`AE_Backups.m3u`](All/AE_Backups.m3u) |
| 93 | NL | 18 | [`NL.m3u`](All/NL.m3u) |
| 94 | NL Backups | 3 | [`NL_Backups.m3u`](All/NL_Backups.m3u) |
| 95 | Drama | 16 | [`Drama.m3u`](All/Drama.m3u) |
| 96 | Drama Backups | 22 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 97 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 98 | Crime | 14 | [`Crime.m3u`](All/Crime.m3u) |
| 99 | Crime Backups | 20 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 100 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 101 | Musicales | 13 | [`Musicales.m3u`](All/Musicales.m3u) |
| 102 | Online TV | 13 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 103 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 104 | Brisbane | 12 | [`Brisbane.m3u`](All/Brisbane.m3u) |
| 105 | Brisbane Backups | 10 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 106 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 107 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 108 | Nz | 11 | [`Nz.m3u`](All/Nz.m3u) |
| 109 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 110 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 111 | Int. América | 10 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 112 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 113 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 114 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 115 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 116 | Sci-Fi | 9 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 117 | Sci-Fi Backups | 6 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 118 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 119 | Galicia Backups | 5 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 120 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 121 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 122 | Canarias | 6 | [`Canarias.m3u`](All/Canarias.m3u) |
| 123 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 124 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 125 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 126 | C. de Madrid | 5 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 127 | CREATORS | 5 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 128 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 129 | LU | 5 | [`LU.m3u`](All/LU.m3u) |
| 130 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 131 | True Crime Backups | 14 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 132 | Rádios | 4 | [`R_dios.m3u`](All/R_dios.m3u) |
| 133 | SA | 4 | [`SA.m3u`](All/SA.m3u) |
| 134 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 135 | SG | 4 | [`SG.m3u`](All/SG.m3u) |
| 136 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 137 | Westerns Backups | 3 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 138 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 139 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 140 | Animals & Nature Backups | 5 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 141 | Cantabria | 3 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 142 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 143 | Eventuales | 3 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 144 | Eventuales Backups | 5 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 145 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 146 | IE | 3 | [`IE.m3u`](All/IE.m3u) |
| 147 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 148 | PH | 3 | [`PH.m3u`](All/PH.m3u) |
| 149 | PH Backups | 3 | [`PH_Backups.m3u`](All/PH_Backups.m3u) |
| 150 | PT | 3 | [`PT.m3u`](All/PT.m3u) |
| 151 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 152 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 153 | Spanish Language | 3 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 154 | Spanish Language Backups | 4 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 155 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 156 | HISTORY + DOCS Backups | 9 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 157 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 158 | Other | 377 | [`Other.m3u`](All/Other.m3u) |
| 159 | Other Backups | 77 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
