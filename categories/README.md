# Category shelf

- **Shelf rebuilt:** 2026-12-22 12:32 UTC (2026-12-22 07:32 AM EST) — _6:23 AM recheck (catch-up +59m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4242** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 130 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 132 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 159 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 122 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 46 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 48 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 18 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 88 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 57 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 23 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 14 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 13 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 34 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 612 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 138 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 239 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 189 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 151 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 123 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 131 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 176 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 127 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 70 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 122 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 115 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 94 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 84 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 76 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 84 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 85 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 79 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 55 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 76 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 36 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 29 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 36 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 26 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 49 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 24 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 18 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 16 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 16 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 7 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 11 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 13 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 59 | Canada | 3 | [`Canada.m3u`](USA/Canada.m3u) |
| 60 | Canada Backups | 11 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 61 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 62 | Other | 6 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 750 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 294 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 616 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 228 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 107 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 76 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 48 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 125 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 34 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 7 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 6 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 246 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 88 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 50 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 29 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 41 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 54 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3306 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 459 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1160 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 433 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1052 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 293 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1008 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 380 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 892 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 339 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 671 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 97 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 617 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 139 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Documentary | 410 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 178 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 364 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 10 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 347 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 119 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Canada | 251 | [`Canada.m3u`](All/Canada.m3u) |
| 40 | Canada Backups | 47 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 41 | Series | 244 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 201 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | Asia | 228 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | Asia Backups | 3 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 45 | South America | 228 | [`South_America.m3u`](All/South_America.m3u) |
| 46 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 47 | United Kingdom | 204 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 48 | United Kingdom Backups | 23 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 49 | Beachcam | 154 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 50 | North America | 148 | [`North_America.m3u`](All/North_America.m3u) |
| 51 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 52 | LᴏᴄᴀʟNᴏᴡ: More Cities | 131 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 53 | A&E Networks | 127 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 54 | A&E Networks Backups | 102 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 55 | Culture | 125 | [`Culture.m3u`](All/Culture.m3u) |
| 56 | Culture Backups | 11 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 57 | Education | 124 | [`Education.m3u`](All/Education.m3u) |
| 58 | Education Backups | 18 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 59 | India | 123 | [`India.m3u`](All/India.m3u) |
| 60 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 61 | Legislative | 113 | [`Legislative.m3u`](All/Legislative.m3u) |
| 62 | Legislative Backups | 5 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 63 | Australia | 111 | [`Australia.m3u`](All/Australia.m3u) |
| 64 | Australia Backups | 18 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 65 | Comedy | 110 | [`Comedy.m3u`](All/Comedy.m3u) |
| 66 | Comedy Backups | 85 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 67 | Business | 69 | [`Business.m3u`](All/Business.m3u) |
| 68 | Business Backups | 32 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 69 | NZ | 60 | [`NZ.m3u`](All/NZ.m3u) |
| 70 | NZ Backups | 31 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 71 | Classic TV | 54 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 30 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | Andalucía | 40 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 74 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 75 | Backup | 39 | [`Backup.m3u`](All/Backup.m3u) |
| 76 | Backup Backups | 67 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 77 | En Español | 35 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 78 | En Español Backups | 19 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 79 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 80 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 81 | Family | 28 | [`Family.m3u`](All/Family.m3u) |
| 82 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 83 | Reality | 23 | [`Reality.m3u`](All/Reality.m3u) |
| 84 | Reality Backups | 39 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 85 | Au | 22 | [`Au.m3u`](All/Au.m3u) |
| 86 | Au Backups | 9 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 87 | Africa | 21 | [`Africa.m3u`](All/Africa.m3u) |
| 88 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 89 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 90 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 91 | Crime | 15 | [`Crime.m3u`](All/Crime.m3u) |
| 92 | Crime Backups | 19 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 93 | Musicales | 14 | [`Musicales.m3u`](All/Musicales.m3u) |
| 94 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 95 | Indian Bangla | 13 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 96 | Indian Bangla Backups | 4 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 97 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 98 | Drama | 12 | [`Drama.m3u`](All/Drama.m3u) |
| 99 | Drama Backups | 13 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 100 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 101 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 102 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 103 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 104 | Weather Backups | 17 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 105 | Online TV | 11 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 106 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 107 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 108 | UK | 10 | [`UK.m3u`](All/UK.m3u) |
| 109 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 110 | Pakistani | 9 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 111 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 112 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 113 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 114 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 115 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 116 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 117 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 118 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 119 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 120 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 121 | País Vasco | 5 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 122 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 123 | True Crime Backups | 13 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 124 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 125 | Rádios | 4 | [`R_dios.m3u`](All/R_dios.m3u) |
| 126 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 127 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 128 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 129 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 130 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 131 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 132 | Generalistas | 3 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 133 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 134 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 135 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 136 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 137 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 138 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 139 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 140 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 141 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 142 | Other | 449 | [`Other.m3u`](All/Other.m3u) |
| 143 | Other Backups | 66 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
