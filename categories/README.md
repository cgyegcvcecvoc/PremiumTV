# Category shelf

- **Shelf rebuilt:** 2026-12-29 16:06 UTC (2026-12-29 11:06 AM EST) — _9:41 AM recheck (catch-up +1h 09m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **5393** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 153 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 174 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 169 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 168 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 45 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 29 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 63 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 57 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 23 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 3 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 85 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 57 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 24 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 19 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 53 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 954 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 523 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 223 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 228 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 157 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 154 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 128 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 88 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 125 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 190 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | Religious | 115 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 111 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 114 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | News | 111 | [`News.m3u`](USA/News.m3u) |
| 34 | News Backups | 102 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 35 | Kids | 82 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 82 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 74 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 64 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 112 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 42 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 53 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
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
| 54 | Canada Backups | 11 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | En Español Backups | 13 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 12 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 701 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 357 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 625 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 291 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 104 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 29 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 66 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 133 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 43 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 6 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 221 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 91 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 54 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 37 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 44 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 85 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3536 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 471 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1137 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 497 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 961 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 354 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | United States | 958 | [`United_States.m3u`](All/United_States.m3u) |
| 26 | United States Backups | 530 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 27 | Movies | 936 | [`Movies.m3u`](All/Movies.m3u) |
| 28 | Movies Backups | 452 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 29 | Entertainment | 800 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 30 | Entertainment Backups | 369 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 31 | Religious | 591 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 101 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 405 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 212 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 316 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 169 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Kids | 290 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 133 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | United Kingdom | 274 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 40 | United Kingdom Backups | 101 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 41 | Europe | 267 | [`Europe.m3u`](All/Europe.m3u) |
| 42 | Europe Backups | 10 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 43 | Asia | 251 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | Asia Backups | 5 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 45 | Series | 221 | [`Series.m3u`](All/Series.m3u) |
| 46 | Series Backups | 212 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 47 | Australia | 187 | [`Australia.m3u`](All/Australia.m3u) |
| 48 | Australia Backups | 77 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 49 | Beachcam | 160 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 50 | India | 158 | [`India.m3u`](All/India.m3u) |
| 51 | India Backups | 50 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 52 | A&E Networks | 154 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 53 | A&E Networks Backups | 157 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 54 | LᴏᴄᴀʟNᴏᴡ: More Cities | 128 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 55 | Culture | 124 | [`Culture.m3u`](All/Culture.m3u) |
| 56 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 57 | Legislative | 122 | [`Legislative.m3u`](All/Legislative.m3u) |
| 58 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 59 | NZ | 122 | [`NZ.m3u`](All/NZ.m3u) |
| 60 | NZ Backups | 118 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 61 | Education | 115 | [`Education.m3u`](All/Education.m3u) |
| 62 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 63 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 64 | Comedy Backups | 80 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 65 | South America | 98 | [`South_America.m3u`](All/South_America.m3u) |
| 66 | Business | 76 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 50 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | North America | 58 | [`North_America.m3u`](All/North_America.m3u) |
| 69 | Au | 51 | [`Au.m3u`](All/Au.m3u) |
| 70 | Au Backups | 8 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 71 | Classic TV | 48 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 32 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | Backup | 38 | [`Backup.m3u`](All/Backup.m3u) |
| 74 | Backup Backups | 50 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 75 | Andalucía | 36 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 76 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 77 | En Español | 32 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 78 | En Español Backups | 18 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 79 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 80 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 81 | Family | 28 | [`Family.m3u`](All/Family.m3u) |
| 82 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 83 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 84 | Africa | 19 | [`Africa.m3u`](All/Africa.m3u) |
| 85 | Reality | 19 | [`Reality.m3u`](All/Reality.m3u) |
| 86 | Reality Backups | 48 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 87 | AE | 18 | [`AE.m3u`](All/AE.m3u) |
| 88 | AE Backups | 19 | [`AE_Backups.m3u`](All/AE_Backups.m3u) |
| 89 | FI | 17 | [`FI.m3u`](All/FI.m3u) |
| 90 | FI Backups | 9 | [`FI_Backups.m3u`](All/FI_Backups.m3u) |
| 91 | UK | 17 | [`UK.m3u`](All/UK.m3u) |
| 92 | BE | 16 | [`BE.m3u`](All/BE.m3u) |
| 93 | BE Backups | 19 | [`BE_Backups.m3u`](All/BE_Backups.m3u) |
| 94 | Drama | 16 | [`Drama.m3u`](All/Drama.m3u) |
| 95 | Drama Backups | 20 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 96 | NL | 15 | [`NL.m3u`](All/NL.m3u) |
| 97 | C. Valenciana | 14 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 98 | Crime | 14 | [`Crime.m3u`](All/Crime.m3u) |
| 99 | Crime Backups | 19 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 100 | Musicales | 13 | [`Musicales.m3u`](All/Musicales.m3u) |
| 101 | Online TV | 13 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 102 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 103 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 104 | Weather Backups | 13 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 105 | Brisbane | 11 | [`Brisbane.m3u`](All/Brisbane.m3u) |
| 106 | Brisbane Backups | 6 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 107 | Nz | 11 | [`Nz.m3u`](All/Nz.m3u) |
| 108 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 109 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 110 | Int. América | 10 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 111 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 112 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 113 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 114 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 115 | Sci-Fi | 9 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 116 | Sci-Fi Backups | 5 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 117 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 118 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 119 | Canarias | 6 | [`Canarias.m3u`](All/Canarias.m3u) |
| 120 | Galicia | 6 | [`Galicia.m3u`](All/Galicia.m3u) |
| 121 | Galicia Backups | 5 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 122 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 123 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 124 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 125 | C. de Madrid | 5 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 126 | CREATORS | 5 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 127 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 128 | SA | 5 | [`SA.m3u`](All/SA.m3u) |
| 129 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 130 | True Crime Backups | 14 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 131 | IE | 4 | [`IE.m3u`](All/IE.m3u) |
| 132 | Rádios | 4 | [`R_dios.m3u`](All/R_dios.m3u) |
| 133 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 134 | SG | 4 | [`SG.m3u`](All/SG.m3u) |
| 135 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 136 | Westerns Backups | 3 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 137 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 138 | Cantabria | 3 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 139 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 140 | Eventuales | 3 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 141 | Eventuales Backups | 3 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 142 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 143 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 144 | LU | 3 | [`LU.m3u`](All/LU.m3u) |
| 145 | PH | 3 | [`PH.m3u`](All/PH.m3u) |
| 146 | PH Backups | 3 | [`PH_Backups.m3u`](All/PH_Backups.m3u) |
| 147 | PT | 3 | [`PT.m3u`](All/PT.m3u) |
| 148 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 149 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 150 | Spanish Language | 3 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 151 | Spanish Language Backups | 6 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 152 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 153 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 154 | HISTORY + DOCS Backups | 8 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 155 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 156 | Other | 371 | [`Other.m3u`](All/Other.m3u) |
| 157 | Other Backups | 76 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
