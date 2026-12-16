# Category shelf

- **Shelf rebuilt:** 2026-12-16 02:16 UTC (2026-12-15 09:16 PM EST) — _nightly deep link check_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4679** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 144 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 159 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 172 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 170 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 17 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 48 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 50 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 19 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 86 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 49 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 21 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 16 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 37 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 730 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 253 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 254 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 217 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 142 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 135 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 137 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 185 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 136 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 78 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 119 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 117 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 96 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | News | 85 | [`News.m3u`](USA/News.m3u) |
| 34 | News Backups | 86 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 35 | Kids | 84 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 88 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 70 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 54 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 95 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 38 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 40 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 37 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 25 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 45 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 24 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 19 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 19 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 18 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | En Español Backups | 6 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 12 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 61 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 808 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 348 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 681 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 323 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 108 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 17 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 50 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 128 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 37 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 241 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 79 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 51 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 35 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 47 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 58 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3261 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 385 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1162 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 430 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1093 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 298 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1037 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 391 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 854 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 350 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 734 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 254 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 646 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 96 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 428 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 191 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 417 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 7 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 335 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 136 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Canada | 312 | [`Canada.m3u`](All/Canada.m3u) |
| 40 | Canada Backups | 58 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 41 | Asia | 283 | [`Asia.m3u`](All/Asia.m3u) |
| 42 | United Kingdom | 282 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 43 | United Kingdom Backups | 36 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 44 | South America | 255 | [`South_America.m3u`](All/South_America.m3u) |
| 45 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 46 | Series | 245 | [`Series.m3u`](All/Series.m3u) |
| 47 | Series Backups | 210 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 48 | Australia | 162 | [`Australia.m3u`](All/Australia.m3u) |
| 49 | Australia Backups | 20 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 50 | Beachcam | 158 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 51 | North America | 155 | [`North_America.m3u`](All/North_America.m3u) |
| 52 | North America Backups | 4 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 53 | A&E Networks | 137 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 54 | A&E Networks Backups | 136 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 55 | India | 137 | [`India.m3u`](All/India.m3u) |
| 56 | India Backups | 33 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 57 | LᴏᴄᴀʟNᴏᴡ: More Cities | 128 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 58 | Culture | 121 | [`Culture.m3u`](All/Culture.m3u) |
| 59 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 60 | Education | 120 | [`Education.m3u`](All/Education.m3u) |
| 61 | Education Backups | 13 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 62 | Comedy | 114 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 84 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Legislative | 102 | [`Legislative.m3u`](All/Legislative.m3u) |
| 65 | Legislative Backups | 5 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 66 | Business | 77 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 33 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | Classic TV | 54 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 31 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Backup | 42 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 68 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | Andalucía | 32 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | Family | 32 | [`Family.m3u`](All/Family.m3u) |
| 75 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 76 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 77 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 78 | Africa | 24 | [`Africa.m3u`](All/Africa.m3u) |
| 79 | En Español | 23 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 80 | En Español Backups | 7 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 81 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 82 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 83 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 84 | Cataluña | 14 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 85 | Indian Bangla | 14 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 86 | Indian Bangla Backups | 6 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 87 | Musicales | 14 | [`Musicales.m3u`](All/Musicales.m3u) |
| 88 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 89 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 90 | Au | 13 | [`Au.m3u`](All/Au.m3u) |
| 91 | Fast Tubi | 13 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 92 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 93 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 94 | EN ESPAÑOL | 12 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 95 | EN ESPAÑOL Backups | 8 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 96 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 97 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 98 | Weather Backups | 13 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 99 | Drama | 11 | [`Drama.m3u`](All/Drama.m3u) |
| 100 | Drama Backups | 12 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 101 | CRIME | 10 | [`CRIME.m3u`](All/CRIME.m3u) |
| 102 | CRIME Backups | 19 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 103 | Eventuales | 10 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 104 | Eventuales Backups | 15 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 105 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 106 | Int. Europa Backups | 4 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 107 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 108 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 109 | Sci-Fi Backups | 10 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 110 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 111 | Galicia | 9 | [`Galicia.m3u`](All/Galicia.m3u) |
| 112 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 113 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 114 | Canarias | 7 | [`Canarias.m3u`](All/Canarias.m3u) |
| 115 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 116 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 117 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 118 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 119 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 120 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 121 | Int. Asia | 5 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 122 | Season's Greetings | 5 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 123 | Westerns | 5 | [`Westerns.m3u`](All/Westerns.m3u) |
| 124 | Westerns Backups | 8 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 125 | C. de Madrid | 4 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 126 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 127 | Crime | 4 | [`Crime.m3u`](All/Crime.m3u) |
| 128 | LᴏᴄᴀʟNᴏᴡ: Crime & Drama | 4 | [`L_N_Crime_Drama.m3u`](All/L_N_Crime_Drama.m3u) |
| 129 | True Crime | 4 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 130 | True Crime Backups | 15 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 131 | Tv Celebrities | 4 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 132 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 133 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 134 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 135 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 136 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 137 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 138 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 139 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 140 | Animals + Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 141 | Castilla y León Backups | 3 | [`Castilla_y_Le_n_Backups.m3u`](All/Castilla_y_Le_n_Backups.m3u) |
| 142 | HISTORY + DOCS Backups | 5 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 143 | Other | 456 | [`Other.m3u`](All/Other.m3u) |
| 144 | Other Backups | 70 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
