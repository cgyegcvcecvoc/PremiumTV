# Category shelf

- **Shelf rebuilt:** 2026-12-06 15:54 UTC (2026-12-06 10:54 AM EST) — _nightly deep link check_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4155** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 142 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 136 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 163 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 132 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 19 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 40 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 29 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 49 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 15 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 89 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 43 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 21 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 9 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 14 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 33 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 616 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 162 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 262 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 157 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 143 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 116 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 138 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 147 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 132 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 53 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 121 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 21 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 111 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 71 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 90 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 70 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 86 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 71 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 53 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 73 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 36 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 33 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 32 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 41 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 12 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 18 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 17 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 57 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 58 | Weather Backups | 9 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 59 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 60 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 61 | Au Backups | 6 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 62 | CRIME Backups | 3 | [`CRIME_Backups.m3u`](USA/CRIME_Backups.m3u) |
| 63 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 777 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 306 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 644 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 245 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 106 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 22 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 29 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 128 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 29 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 234 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 70 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 43 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 23 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 36 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 46 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3107 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 370 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1130 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 416 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1026 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 255 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 997 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 319 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 807 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 316 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 639 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 97 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 604 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 163 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Documentary | 416 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 171 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 398 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 8 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 337 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 114 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 274 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Series | 247 | [`Series.m3u`](All/Series.m3u) |
| 41 | Series Backups | 169 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 42 | South America | 231 | [`South_America.m3u`](All/South_America.m3u) |
| 43 | South America Backups | 5 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 44 | United Kingdom | 209 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 45 | United Kingdom Backups | 30 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 46 | Canada | 203 | [`Canada.m3u`](All/Canada.m3u) |
| 47 | Canada Backups | 44 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 48 | Beachcam | 160 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 49 | North America | 152 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | North America Backups | 3 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 51 | India | 139 | [`India.m3u`](All/India.m3u) |
| 52 | India Backups | 35 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 53 | LᴏᴄᴀʟNᴏᴡ: More Cities | 132 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 54 | A&E Networks | 129 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 55 | A&E Networks Backups | 108 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 56 | Australia | 122 | [`Australia.m3u`](All/Australia.m3u) |
| 57 | Australia Backups | 3 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 58 | Culture | 119 | [`Culture.m3u`](All/Culture.m3u) |
| 59 | Culture Backups | 8 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 60 | Education | 119 | [`Education.m3u`](All/Education.m3u) |
| 61 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 62 | Comedy | 117 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 72 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Legislative | 113 | [`Legislative.m3u`](All/Legislative.m3u) |
| 65 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 66 | Business | 73 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 32 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | Backup | 56 | [`Backup.m3u`](All/Backup.m3u) |
| 69 | Backup Backups | 104 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 70 | Classic TV | 50 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 71 | Classic TV Backups | 21 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 72 | Andalucía | 39 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | Family | 33 | [`Family.m3u`](All/Family.m3u) |
| 75 | Family Backups | 11 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 76 | Local TV | 31 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 77 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 78 | Au | 26 | [`Au.m3u`](All/Au.m3u) |
| 79 | Au Backups | 12 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 80 | Africa | 24 | [`Africa.m3u`](All/Africa.m3u) |
| 81 | Fast Tubi | 24 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 82 | Fast Tubi Backups | 3 | [`Fast_Tubi_Backups.m3u`](All/Fast_Tubi_Backups.m3u) |
| 83 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 84 | CREATORS Backups | 4 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 85 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 86 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 87 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 88 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 89 | CRIME | 14 | [`CRIME.m3u`](All/CRIME.m3u) |
| 90 | CRIME Backups | 21 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 91 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 92 | UK | 13 | [`UK.m3u`](All/UK.m3u) |
| 93 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 94 | EN ESPAÑOL | 12 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 95 | EN ESPAÑOL Backups | 7 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 96 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 97 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 98 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 99 | Weather Backups | 11 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 100 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 101 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 102 | Canarias | 9 | [`Canarias.m3u`](All/Canarias.m3u) |
| 103 | Canarias Backups | 3 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 104 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 105 | Online TV | 9 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 106 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 107 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 108 | País Vasco | 8 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 109 | C. de Madrid | 7 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 110 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 111 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 112 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 113 | Pakistani | 7 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 114 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 115 | Review | 7 | [`Review.m3u`](All/Review.m3u) |
| 116 | En Español | 6 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 117 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 118 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 119 | Rádios | 5 | [`R_dios.m3u`](All/R_dios.m3u) |
| 120 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 121 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 122 | Castilla-La Mancha | 4 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 123 | Crime | 4 | [`Crime.m3u`](All/Crime.m3u) |
| 124 | Drama | 4 | [`Drama.m3u`](All/Drama.m3u) |
| 125 | LᴏᴄᴀʟNᴏᴡ: Crime & Drama | 4 | [`L_N_Crime_Drama.m3u`](All/L_N_Crime_Drama.m3u) |
| 126 | R. de Murcia | 4 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 127 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 128 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 129 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 130 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 131 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 132 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 133 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 134 | Animals + Nature Backups | 4 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 135 | HISTORY + DOCS Backups | 4 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 136 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 137 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 138 | INSPIRATION + FAITH Backups | 4 | [`INSPIRATION_FAITH_Backups.m3u`](All/INSPIRATION_FAITH_Backups.m3u) |
| 139 | Other | 431 | [`Other.m3u`](All/Other.m3u) |
| 140 | Other Backups | 71 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
