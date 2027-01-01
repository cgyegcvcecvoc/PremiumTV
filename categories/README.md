# Category shelf

- **Shelf rebuilt:** 2027-01-01 04:36 UTC (2026-12-31 11:36 PM EST) — _4:41 PM final check (catch-up +6h 22m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **5774** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 164 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 188 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 183 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 181 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 46 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 32 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 63 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 68 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 28 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 90 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 56 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 27 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 19 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 55 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 997 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 615 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 252 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 250 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 164 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 166 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 138 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 89 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Religious | 130 | [`Religious.m3u`](USA/Religious.m3u) |
| 28 | Religious Backups | 26 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 29 | News | 125 | [`News.m3u`](USA/News.m3u) |
| 30 | News Backups | 109 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 31 | Series | 123 | [`Series.m3u`](USA/Series.m3u) |
| 32 | Series Backups | 195 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 33 | Documentary | 121 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 34 | Documentary Backups | 122 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 35 | Kids | 87 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 84 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 72 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 66 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 118 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 41 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 51 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 26 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 51 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 24 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 17 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 25 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 17 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 12 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 10 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | En Español Backups | 14 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 792 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 423 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 700 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 343 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 110 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 33 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 80 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 67 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 147 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 47 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 264 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 98 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 61 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 41 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 50 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 92 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 4060 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 613 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1233 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 536 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1137 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 377 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1060 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 526 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | United States | 1001 | [`United_States.m3u`](All/United_States.m3u) |
| 28 | United States Backups | 621 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 29 | Entertainment | 889 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 30 | Entertainment Backups | 404 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 31 | Religious | 682 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 125 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 454 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 251 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 348 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 198 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Europe | 344 | [`Europe.m3u`](All/Europe.m3u) |
| 38 | Europe Backups | 12 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 39 | Kids | 340 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 136 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | Asia | 297 | [`Asia.m3u`](All/Asia.m3u) |
| 42 | Asia Backups | 9 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 43 | United Kingdom | 297 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 44 | United Kingdom Backups | 143 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 45 | Australia | 275 | [`Australia.m3u`](All/Australia.m3u) |
| 46 | Australia Backups | 134 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 47 | Series | 229 | [`Series.m3u`](All/Series.m3u) |
| 48 | Series Backups | 218 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 49 | South America | 177 | [`South_America.m3u`](All/South_America.m3u) |
| 50 | South America Backups | 4 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 51 | A&E Networks | 164 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 52 | A&E Networks Backups | 176 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 53 | Beachcam | 157 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 54 | India | 155 | [`India.m3u`](All/India.m3u) |
| 55 | India Backups | 48 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 56 | NZ | 131 | [`NZ.m3u`](All/NZ.m3u) |
| 57 | NZ Backups | 222 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 58 | Culture | 128 | [`Culture.m3u`](All/Culture.m3u) |
| 59 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 60 | Education | 126 | [`Education.m3u`](All/Education.m3u) |
| 61 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 62 | LᴏᴄᴀʟNᴏᴡ: More Cities | 126 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 63 | Legislative | 123 | [`Legislative.m3u`](All/Legislative.m3u) |
| 64 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 65 | North America | 112 | [`North_America.m3u`](All/North_America.m3u) |
| 66 | North America Backups | 3 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 67 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 68 | Comedy Backups | 90 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 69 | Business | 84 | [`Business.m3u`](All/Business.m3u) |
| 70 | Business Backups | 63 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 71 | Au | 55 | [`Au.m3u`](All/Au.m3u) |
| 72 | Au Backups | 22 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 73 | Classic TV | 54 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 74 | Classic TV Backups | 32 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 75 | BE | 41 | [`BE.m3u`](All/BE.m3u) |
| 76 | BE Backups | 102 | [`BE_Backups.m3u`](All/BE_Backups.m3u) |
| 77 | Backup | 39 | [`Backup.m3u`](All/Backup.m3u) |
| 78 | Backup Backups | 49 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 79 | Andalucía | 37 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 80 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 81 | Local TV | 35 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 82 | Local TV Backups | 5 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 83 | En Español | 33 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 84 | En Español Backups | 20 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 85 | AE | 29 | [`AE.m3u`](All/AE.m3u) |
| 86 | AE Backups | 49 | [`AE_Backups.m3u`](All/AE_Backups.m3u) |
| 87 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 88 | Family Backups | 12 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 89 | NL | 27 | [`NL.m3u`](All/NL.m3u) |
| 90 | NL Backups | 9 | [`NL_Backups.m3u`](All/NL_Backups.m3u) |
| 91 | Africa | 23 | [`Africa.m3u`](All/Africa.m3u) |
| 92 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 93 | FI | 20 | [`FI.m3u`](All/FI.m3u) |
| 94 | FI Backups | 13 | [`FI_Backups.m3u`](All/FI_Backups.m3u) |
| 95 | Reality | 19 | [`Reality.m3u`](All/Reality.m3u) |
| 96 | Reality Backups | 53 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 97 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 98 | Drama | 16 | [`Drama.m3u`](All/Drama.m3u) |
| 99 | Drama Backups | 21 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 100 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 101 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 102 | Int. América | 14 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 103 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 104 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 105 | Crime | 13 | [`Crime.m3u`](All/Crime.m3u) |
| 106 | Crime Backups | 15 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 107 | Online TV | 13 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 108 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 109 | Brisbane | 12 | [`Brisbane.m3u`](All/Brisbane.m3u) |
| 110 | Brisbane Backups | 6 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 111 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 112 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 113 | Indian Bangla | 11 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 114 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 115 | Nz | 11 | [`Nz.m3u`](All/Nz.m3u) |
| 116 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 117 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 118 | Canarias | 9 | [`Canarias.m3u`](All/Canarias.m3u) |
| 119 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 120 | Sci-Fi | 9 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 121 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 122 | Review | 8 | [`Review.m3u`](All/Review.m3u) |
| 123 | Review Backups | 4 | [`Review_Backups.m3u`](All/Review_Backups.m3u) |
| 124 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 125 | Galicia Backups | 5 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 126 | IE | 7 | [`IE.m3u`](All/IE.m3u) |
| 127 | IE Backups | 4 | [`IE_Backups.m3u`](All/IE_Backups.m3u) |
| 128 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 129 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 130 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 131 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 132 | Pakistani | 6 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 133 | PH | 6 | [`PH.m3u`](All/PH.m3u) |
| 134 | PH Backups | 4 | [`PH_Backups.m3u`](All/PH_Backups.m3u) |
| 135 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 136 | CREATORS | 5 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 137 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 138 | País Vasco | 5 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 139 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 140 | True Crime Backups | 15 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 141 | Aria Fast | 4 | [`Aria_Fast.m3u`](All/Aria_Fast.m3u) |
| 142 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 143 | LU | 4 | [`LU.m3u`](All/LU.m3u) |
| 144 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 145 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 146 | Westerns Backups | 3 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 147 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 148 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 149 | Animals & Nature Backups | 5 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 150 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 151 | Eventuales | 3 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 152 | Eventuales Backups | 3 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 153 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 154 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 155 | New | 3 | [`New.m3u`](All/New.m3u) |
| 156 | New Backups | 4 | [`New_Backups.m3u`](All/New_Backups.m3u) |
| 157 | PT | 3 | [`PT.m3u`](All/PT.m3u) |
| 158 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 159 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 160 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 161 | Spanish Language | 3 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 162 | Spanish Language Backups | 4 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 163 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 164 | Educational Backups | 3 | [`Educational_Backups.m3u`](All/Educational_Backups.m3u) |
| 165 | HISTORY + DOCS Backups | 10 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 166 | Int. África Backups | 5 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 167 | Other | 388 | [`Other.m3u`](All/Other.m3u) |
| 168 | Other Backups | 67 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
