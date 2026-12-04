# Category shelf

- **Shelf rebuilt:** 2026-12-04 21:39 UTC (2026-12-04 04:39 PM EST) — _manual re-scrape (run-scrape.txt)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4641** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 181 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 164 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 176 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 156 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 43 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 19 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 29 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 49 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 21 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 72 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 46 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 21 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 15 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 32 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 759 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 252 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 263 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 190 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 141 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 130 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 136 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 63 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 132 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 173 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | Religious | 119 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 19 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 109 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 91 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 91 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 78 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 86 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 80 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 59 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 89 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 39 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 41 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 29 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 38 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 13 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 18 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 13 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 9 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 18 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 10 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | En Español | 3 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 59 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 60 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 61 | Au Backups | 6 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 62 | CRIME Backups | 5 | [`CRIME_Backups.m3u`](USA/CRIME_Backups.m3u) |
| 63 | Drama Backups | 8 | [`Drama_Backups.m3u`](USA/Drama_Backups.m3u) |
| 64 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 856 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 356 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 667 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 269 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 110 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 22 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 76 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 30 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 130 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 36 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 221 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 73 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 41 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 32 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 40 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 47 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3051 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 484 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1133 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 447 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1070 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 275 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1007 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 355 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 814 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 321 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 760 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 258 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 633 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 92 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 431 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 189 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 411 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 9 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 334 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 125 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Canada | 330 | [`Canada.m3u`](All/Canada.m3u) |
| 40 | Canada Backups | 71 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 41 | Asia | 282 | [`Asia.m3u`](All/Asia.m3u) |
| 42 | Asia Backups | 9 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 43 | United Kingdom | 279 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 44 | United Kingdom Backups | 35 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 45 | South America | 244 | [`South_America.m3u`](All/South_America.m3u) |
| 46 | South America Backups | 5 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 47 | Series | 241 | [`Series.m3u`](All/Series.m3u) |
| 48 | Series Backups | 223 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 49 | North America | 166 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 51 | Beachcam | 158 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 52 | Australia | 151 | [`Australia.m3u`](All/Australia.m3u) |
| 53 | Australia Backups | 3 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 54 | India | 137 | [`India.m3u`](All/India.m3u) |
| 55 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 56 | A&E Networks | 134 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 57 | A&E Networks Backups | 122 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 58 | LᴏᴄᴀʟNᴏᴡ: More Cities | 130 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 59 | Education | 124 | [`Education.m3u`](All/Education.m3u) |
| 60 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 61 | Culture | 123 | [`Culture.m3u`](All/Culture.m3u) |
| 62 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 63 | Legislative | 112 | [`Legislative.m3u`](All/Legislative.m3u) |
| 64 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 65 | Comedy | 110 | [`Comedy.m3u`](All/Comedy.m3u) |
| 66 | Comedy Backups | 68 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 67 | NZ | 90 | [`NZ.m3u`](All/NZ.m3u) |
| 68 | NZ Backups | 37 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 69 | Business | 72 | [`Business.m3u`](All/Business.m3u) |
| 70 | Business Backups | 33 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 71 | Fast Tubi | 71 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 72 | Backup | 55 | [`Backup.m3u`](All/Backup.m3u) |
| 73 | Backup Backups | 98 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 74 | Classic TV | 49 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 75 | Classic TV Backups | 19 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 76 | Andalucía | 42 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 77 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 78 | Au | 31 | [`Au.m3u`](All/Au.m3u) |
| 79 | Au Backups | 13 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 80 | Local TV | 31 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 81 | Local TV Backups | 4 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 82 | Africa | 30 | [`Africa.m3u`](All/Africa.m3u) |
| 83 | Family | 30 | [`Family.m3u`](All/Family.m3u) |
| 84 | Family Backups | 15 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 85 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 86 | CREATORS Backups | 5 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 87 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 88 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 89 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 90 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 91 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 92 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 93 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 94 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 95 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 96 | CRIME | 11 | [`CRIME.m3u`](All/CRIME.m3u) |
| 97 | CRIME Backups | 16 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 98 | Int. América | 11 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 99 | Int. América Backups | 4 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 100 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 101 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 102 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 103 | EN ESPAÑOL | 9 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 104 | EN ESPAÑOL Backups | 5 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 105 | Int. Europa | 9 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 106 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 107 | País Vasco | 9 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 108 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 109 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 110 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 111 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 112 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 113 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 114 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 115 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 116 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 117 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 118 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 119 | Drama | 5 | [`Drama.m3u`](All/Drama.m3u) |
| 120 | Drama Backups | 11 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 121 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 122 | Review | 5 | [`Review.m3u`](All/Review.m3u) |
| 123 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 124 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 125 | Crime | 4 | [`Crime.m3u`](All/Crime.m3u) |
| 126 | Int. Asia | 4 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 127 | Online TV | 4 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 128 | Online TV Backups | 6 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 129 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 130 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 131 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 132 | En Español | 3 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 133 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 134 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 135 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 136 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 137 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 138 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 139 | Animals + Nature Backups | 4 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 140 | Eventuales Backups | 4 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 141 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 142 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 143 | INSPIRATION + FAITH Backups | 3 | [`INSPIRATION_FAITH_Backups.m3u`](All/INSPIRATION_FAITH_Backups.m3u) |
| 144 | Other | 427 | [`Other.m3u`](All/Other.m3u) |
| 145 | Other Backups | 74 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
