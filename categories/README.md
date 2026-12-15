# Category shelf

- **Shelf rebuilt:** 2026-12-15 12:37 UTC (2026-12-15 07:37 AM EST) — _category shelf_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4402** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 148 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 147 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 190 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 133 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 19 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 51 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 18 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 98 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 37 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 19 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 17 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 31 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 620 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 195 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 278 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 173 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 159 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 109 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 144 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 174 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 140 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 65 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Documentary | 130 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 30 | Documentary Backups | 76 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 31 | Religious | 119 | [`Religious.m3u`](USA/Religious.m3u) |
| 32 | Religious Backups | 21 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 33 | Kids | 93 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 73 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 86 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 84 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 70 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 63 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 70 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 41 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 37 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 37 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 34 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 39 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 30 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 13 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 15 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 9 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 56 | Canada Backups | 14 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Drama | 4 | [`Drama.m3u`](USA/Drama.m3u) |
| 61 | Sci-Fi | 3 | [`Sci_Fi.m3u`](USA/Sci_Fi.m3u) |
| 62 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 63 | Other | 7 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 749 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 345 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 657 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 304 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 108 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 22 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 125 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 39 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 240 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 79 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 49 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 34 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 40 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 58 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3065 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 373 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1141 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 425 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1086 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 279 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1020 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 370 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 850 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 342 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 647 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 97 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 624 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 196 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Documentary | 419 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 183 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 415 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 7 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 340 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 132 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 289 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | South America | 257 | [`South_America.m3u`](All/South_America.m3u) |
| 41 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 42 | Series | 246 | [`Series.m3u`](All/Series.m3u) |
| 43 | Series Backups | 216 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 44 | Canada | 240 | [`Canada.m3u`](All/Canada.m3u) |
| 45 | Canada Backups | 49 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 46 | United Kingdom | 238 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 47 | United Kingdom Backups | 29 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 48 | Beachcam | 159 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 49 | North America | 154 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | North America Backups | 4 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 51 | A&E Networks | 138 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 52 | A&E Networks Backups | 119 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 53 | India | 138 | [`India.m3u`](All/India.m3u) |
| 54 | India Backups | 33 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 55 | Australia | 132 | [`Australia.m3u`](All/Australia.m3u) |
| 56 | Australia Backups | 20 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 57 | LᴏᴄᴀʟNᴏᴡ: More Cities | 130 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 58 | Culture | 122 | [`Culture.m3u`](All/Culture.m3u) |
| 59 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 60 | Education | 120 | [`Education.m3u`](All/Education.m3u) |
| 61 | Education Backups | 13 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 62 | Comedy | 117 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 86 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Legislative | 102 | [`Legislative.m3u`](All/Legislative.m3u) |
| 65 | Legislative Backups | 5 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 66 | Business | 75 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 31 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | Classic TV | 53 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 26 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Backup | 43 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 69 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | Andalucía | 32 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 75 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 76 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 77 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 78 | Africa | 23 | [`Africa.m3u`](All/Africa.m3u) |
| 79 | En Español | 22 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 80 | En Español Backups | 8 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 81 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 82 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 83 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 84 | Fast Tubi | 16 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 85 | Fast Tubi Backups | 3 | [`Fast_Tubi_Backups.m3u`](All/Fast_Tubi_Backups.m3u) |
| 86 | Cataluña | 14 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 87 | Indian Bangla | 14 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 88 | Indian Bangla Backups | 6 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 89 | Musicales | 14 | [`Musicales.m3u`](All/Musicales.m3u) |
| 90 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 91 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 92 | UK | 13 | [`UK.m3u`](All/UK.m3u) |
| 93 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 94 | Au | 12 | [`Au.m3u`](All/Au.m3u) |
| 95 | EN ESPAÑOL | 12 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 96 | EN ESPAÑOL Backups | 8 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 97 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 98 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 99 | Weather Backups | 13 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 100 | CRIME | 11 | [`CRIME.m3u`](All/CRIME.m3u) |
| 101 | CRIME Backups | 18 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 102 | Drama | 10 | [`Drama.m3u`](All/Drama.m3u) |
| 103 | Drama Backups | 12 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 104 | Eventuales | 10 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 105 | Eventuales Backups | 15 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 106 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 107 | Int. Europa Backups | 4 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 108 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 109 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 110 | Galicia | 9 | [`Galicia.m3u`](All/Galicia.m3u) |
| 111 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 112 | Sci-Fi | 9 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 113 | Sci-Fi Backups | 10 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 114 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 115 | Canarias | 7 | [`Canarias.m3u`](All/Canarias.m3u) |
| 116 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 117 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 118 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 119 | NZ | 6 | [`NZ.m3u`](All/NZ.m3u) |
| 120 | NZ Backups | 5 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 121 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 122 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 123 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 124 | Int. Asia | 5 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 125 | Season's Greetings | 5 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 126 | C. de Madrid | 4 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 127 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 128 | Crime | 4 | [`Crime.m3u`](All/Crime.m3u) |
| 129 | LᴏᴄᴀʟNᴏᴡ: Crime & Drama | 4 | [`L_N_Crime_Drama.m3u`](All/L_N_Crime_Drama.m3u) |
| 130 | Tv Celebrities | 4 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 131 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 132 | Westerns Backups | 7 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 133 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 134 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 135 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 136 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 137 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 138 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 139 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 140 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 141 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 142 | Animals + Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 143 | Castilla y León Backups | 3 | [`Castilla_y_Le_n_Backups.m3u`](All/Castilla_y_Le_n_Backups.m3u) |
| 144 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 145 | True Crime Backups | 7 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 146 | Other | 449 | [`Other.m3u`](All/Other.m3u) |
| 147 | Other Backups | 69 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
