# Category shelf

- **Shelf rebuilt:** 2026-12-06 09:05 UTC (2026-12-06 04:05 AM EST) — _8:17 PM recheck_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4673** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 152 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 156 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 175 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 157 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 19 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 30 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 53 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 18 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 90 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 47 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 21 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 15 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 35 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 781 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 268 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 271 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 183 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 151 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 126 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 137 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 60 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 135 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 169 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | Religious | 122 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 22 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 112 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 90 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 94 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 83 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 87 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 79 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 57 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 92 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 36 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 34 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 29 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 37 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 13 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 19 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 14 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 11 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 18 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 57 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 58 | Weather Backups | 10 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 59 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 60 | Au Backups | 6 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 61 | CRIME Backups | 6 | [`CRIME_Backups.m3u`](USA/CRIME_Backups.m3u) |
| 62 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 839 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 337 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 672 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 280 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 110 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 22 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 75 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 31 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 132 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 34 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 241 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 74 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 47 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 30 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 43 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 49 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3316 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 397 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1170 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 437 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1090 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 278 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1043 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 357 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 841 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 322 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 785 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 269 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 652 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 98 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 439 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 192 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 401 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 8 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Canada | 371 | [`Canada.m3u`](All/Canada.m3u) |
| 38 | Canada Backups | 75 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 39 | Kids | 346 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 129 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | United Kingdom | 289 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 42 | United Kingdom Backups | 36 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 43 | Asia | 283 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | Series | 245 | [`Series.m3u`](All/Series.m3u) |
| 45 | Series Backups | 192 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 46 | South America | 231 | [`South_America.m3u`](All/South_America.m3u) |
| 47 | South America Backups | 6 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 48 | Beachcam | 156 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 49 | Australia | 155 | [`Australia.m3u`](All/Australia.m3u) |
| 50 | Australia Backups | 3 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 51 | North America | 153 | [`North_America.m3u`](All/North_America.m3u) |
| 52 | North America Backups | 4 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 53 | India | 143 | [`India.m3u`](All/India.m3u) |
| 54 | India Backups | 35 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 55 | A&E Networks | 137 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 56 | A&E Networks Backups | 125 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 57 | LᴏᴄᴀʟNᴏᴡ: More Cities | 130 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 58 | Culture | 125 | [`Culture.m3u`](All/Culture.m3u) |
| 59 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 60 | Education | 122 | [`Education.m3u`](All/Education.m3u) |
| 61 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 62 | Comedy | 115 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 74 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Legislative | 113 | [`Legislative.m3u`](All/Legislative.m3u) |
| 65 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 66 | NZ | 89 | [`NZ.m3u`](All/NZ.m3u) |
| 67 | NZ Backups | 36 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 68 | Business | 75 | [`Business.m3u`](All/Business.m3u) |
| 69 | Business Backups | 33 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 70 | Fast Tubi | 71 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 71 | Backup | 59 | [`Backup.m3u`](All/Backup.m3u) |
| 72 | Backup Backups | 108 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 73 | Classic TV | 50 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 74 | Classic TV Backups | 23 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 75 | Andalucía | 39 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 76 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 77 | Family | 33 | [`Family.m3u`](All/Family.m3u) |
| 78 | Family Backups | 12 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 79 | Au | 32 | [`Au.m3u`](All/Au.m3u) |
| 80 | Au Backups | 13 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 81 | Local TV | 31 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 82 | Local TV Backups | 4 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 83 | Africa | 25 | [`Africa.m3u`](All/Africa.m3u) |
| 84 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 85 | CREATORS Backups | 5 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 86 | Cataluña | 16 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 87 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 88 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 89 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 90 | Nz | 14 | [`Nz.m3u`](All/Nz.m3u) |
| 91 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 92 | CRIME | 13 | [`CRIME.m3u`](All/CRIME.m3u) |
| 93 | CRIME Backups | 23 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 94 | Int. América | 13 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 95 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 96 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 97 | EN ESPAÑOL | 12 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 98 | EN ESPAÑOL Backups | 7 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 99 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 100 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 101 | Int. Europa | 11 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 102 | Int. Europa Backups | 4 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 103 | Eventuales | 10 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 104 | Eventuales Backups | 15 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 105 | Galicia | 10 | [`Galicia.m3u`](All/Galicia.m3u) |
| 106 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 107 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 108 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 109 | Canarias | 9 | [`Canarias.m3u`](All/Canarias.m3u) |
| 110 | Canarias Backups | 3 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 111 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 112 | Online TV | 9 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 113 | País Vasco | 8 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 114 | C. de Madrid | 7 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 115 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 116 | Int. Otros | 7 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 117 | Pakistani | 7 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 118 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 119 | En Español | 6 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 120 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 121 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 122 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 123 | Int. Asia | 5 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 124 | New Channels | 5 | [`New_Channels.m3u`](All/New_Channels.m3u) |
| 125 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 126 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 127 | Castilla-La Mancha | 4 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 128 | Crime | 4 | [`Crime.m3u`](All/Crime.m3u) |
| 129 | Drama | 4 | [`Drama.m3u`](All/Drama.m3u) |
| 130 | Drama Backups | 4 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 131 | R. de Murcia | 4 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 132 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 133 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 134 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 135 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 136 | Int. África Backups | 3 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 137 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 138 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 139 | Animals + Nature Backups | 4 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 140 | Castilla y León Backups | 3 | [`Castilla_y_Le_n_Backups.m3u`](All/Castilla_y_Le_n_Backups.m3u) |
| 141 | HISTORY + DOCS Backups | 4 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 142 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 143 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 144 | INSPIRATION + FAITH Backups | 3 | [`INSPIRATION_FAITH_Backups.m3u`](All/INSPIRATION_FAITH_Backups.m3u) |
| 145 | Other | 447 | [`Other.m3u`](All/Other.m3u) |
| 146 | Other Backups | 70 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
