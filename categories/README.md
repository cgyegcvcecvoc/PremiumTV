# Category shelf

- **Shelf rebuilt:** 2026-12-23 17:16 UTC (2026-12-23 12:16 PM EST) — _category shelf_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4359** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 139 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 124 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 173 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 120 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 51 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 16 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 98 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 48 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 24 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 13 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 18 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 32 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 663 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 151 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 273 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 163 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 170 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 108 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 138 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 166 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Documentary | 133 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 28 | Documentary Backups | 90 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 29 | Music | 130 | [`Music.m3u`](USA/Music.m3u) |
| 30 | Music Backups | 66 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 31 | Religious | 123 | [`Religious.m3u`](USA/Religious.m3u) |
| 32 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 33 | Kids | 94 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 67 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 86 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 84 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 78 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 61 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 80 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 36 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | Comedy | 32 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 43 | Comedy Backups | 43 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 44 | International | 31 | [`International.m3u`](USA/International.m3u) |
| 45 | International Backups | 39 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 46 | Classic TV | 30 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 12 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 17 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 16 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 11 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 8 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Reality | 7 | [`Reality.m3u`](USA/Reality.m3u) |
| 56 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 57 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 58 | Weather Backups | 13 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 59 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 60 | Canada | 3 | [`Canada.m3u`](USA/Canada.m3u) |
| 61 | Canada Backups | 13 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 62 | Crime | 3 | [`Crime.m3u`](USA/Crime.m3u) |
| 63 | Drama | 3 | [`Drama.m3u`](USA/Drama.m3u) |
| 64 | Sci-Fi | 3 | [`Sci_Fi.m3u`](USA/Sci_Fi.m3u) |
| 65 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 66 | Other | 6 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 749 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 298 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 623 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 234 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 106 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 76 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 128 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 35 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 7 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 244 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 90 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 51 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 30 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 45 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 56 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3281 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 441 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1153 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 440 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1045 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 293 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1013 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 385 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 883 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 344 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 668 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 95 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 666 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 156 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Documentary | 415 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 186 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 357 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 11 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 343 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 120 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Canada | 327 | [`Canada.m3u`](All/Canada.m3u) |
| 40 | Canada Backups | 63 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 41 | Series | 240 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 209 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | South America | 222 | [`South_America.m3u`](All/South_America.m3u) |
| 44 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 45 | Asia | 219 | [`Asia.m3u`](All/Asia.m3u) |
| 46 | Asia Backups | 3 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 47 | United Kingdom | 206 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 48 | United Kingdom Backups | 22 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 49 | Beachcam | 152 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 50 | North America | 143 | [`North_America.m3u`](All/North_America.m3u) |
| 51 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 52 | LᴏᴄᴀʟNᴏᴡ: More Cities | 131 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 53 | A&E Networks | 127 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 54 | A&E Networks Backups | 111 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 55 | Australia | 127 | [`Australia.m3u`](All/Australia.m3u) |
| 56 | Australia Backups | 18 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 57 | Culture | 124 | [`Culture.m3u`](All/Culture.m3u) |
| 58 | Culture Backups | 11 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 59 | Education | 123 | [`Education.m3u`](All/Education.m3u) |
| 60 | Education Backups | 18 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 61 | India | 122 | [`India.m3u`](All/India.m3u) |
| 62 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 63 | Comedy | 112 | [`Comedy.m3u`](All/Comedy.m3u) |
| 64 | Comedy Backups | 83 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 65 | Legislative | 111 | [`Legislative.m3u`](All/Legislative.m3u) |
| 66 | Legislative Backups | 5 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 67 | NZ | 91 | [`NZ.m3u`](All/NZ.m3u) |
| 68 | NZ Backups | 35 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 69 | Business | 71 | [`Business.m3u`](All/Business.m3u) |
| 70 | Business Backups | 34 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 71 | Classic TV | 54 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 30 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | Andalucía | 40 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 74 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 75 | Backup | 39 | [`Backup.m3u`](All/Backup.m3u) |
| 76 | Backup Backups | 60 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 77 | En Español | 35 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 78 | En Español Backups | 18 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 79 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 80 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 81 | Family | 28 | [`Family.m3u`](All/Family.m3u) |
| 82 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 83 | Au | 22 | [`Au.m3u`](All/Au.m3u) |
| 84 | Au Backups | 9 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 85 | Reality | 22 | [`Reality.m3u`](All/Reality.m3u) |
| 86 | Reality Backups | 40 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 87 | Africa | 20 | [`Africa.m3u`](All/Africa.m3u) |
| 88 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 89 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 90 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 91 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 92 | Crime | 15 | [`Crime.m3u`](All/Crime.m3u) |
| 93 | Crime Backups | 20 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 94 | Musicales | 14 | [`Musicales.m3u`](All/Musicales.m3u) |
| 95 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 96 | Drama | 13 | [`Drama.m3u`](All/Drama.m3u) |
| 97 | Drama Backups | 14 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 98 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 99 | Indian Bangla | 12 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 100 | Indian Bangla Backups | 4 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 101 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 102 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 103 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 104 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 105 | Weather Backups | 18 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 106 | Online TV | 11 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 107 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 108 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 109 | UK | 10 | [`UK.m3u`](All/UK.m3u) |
| 110 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 111 | Pakistani | 9 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 112 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 113 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 114 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 115 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 116 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 117 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 118 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 119 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 120 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 121 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 122 | País Vasco | 5 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 123 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 124 | True Crime Backups | 13 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 125 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 126 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 127 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 128 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 129 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 130 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 131 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 132 | Generalistas | 3 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 133 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 134 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 135 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 136 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 137 | Rádios | 3 | [`R_dios.m3u`](All/R_dios.m3u) |
| 138 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 139 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 140 | Brisbane Backups | 3 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 141 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 142 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 143 | Other | 447 | [`Other.m3u`](All/Other.m3u) |
| 144 | Other Backups | 66 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
