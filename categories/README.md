# Category shelf

- **Shelf rebuilt:** 2026-12-24 14:19 UTC (2026-12-24 09:19 AM EST) — _6:23 AM recheck (catch-up +2h 46m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4252** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 132 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 132 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 154 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 132 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 42 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 45 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 14 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 3 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 85 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 48 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 23 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 10 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 35 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 667 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 178 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 217 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 179 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 141 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 136 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 128 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 168 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 123 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 69 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 112 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 14 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 104 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 91 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | News | 82 | [`News.m3u`](USA/News.m3u) |
| 34 | News Backups | 81 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 35 | Kids | 81 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 78 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 78 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 55 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 85 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 35 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 34 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 34 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 26 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 47 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 18 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 19 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 16 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 9 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 7 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 12 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 59 | Canada | 3 | [`Canada.m3u`](USA/Canada.m3u) |
| 60 | Canada Backups | 13 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 61 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 62 | Other | 6 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 711 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 279 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 591 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 230 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 102 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 19 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 75 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 125 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 33 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 6 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 220 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 78 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 53 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 30 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 46 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 56 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3167 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 353 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1119 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 421 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Movies | 945 | [`Movies.m3u`](All/Movies.m3u) |
| 24 | Movies Backups | 357 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 25 | Music | 940 | [`Music.m3u`](All/Music.m3u) |
| 26 | Music Backups | 283 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 27 | Entertainment | 813 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 344 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 670 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 181 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 576 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 77 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 384 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 171 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 367 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 73 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Europe | 326 | [`Europe.m3u`](All/Europe.m3u) |
| 38 | Europe Backups | 11 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 39 | Kids | 303 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 119 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | Asia | 233 | [`Asia.m3u`](All/Asia.m3u) |
| 42 | Series | 231 | [`Series.m3u`](All/Series.m3u) |
| 43 | Series Backups | 194 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 44 | United Kingdom | 195 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 45 | United Kingdom Backups | 24 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 46 | Beachcam | 158 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 47 | Australia | 152 | [`Australia.m3u`](All/Australia.m3u) |
| 48 | Australia Backups | 19 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 49 | India | 135 | [`India.m3u`](All/India.m3u) |
| 50 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 51 | LᴏᴄᴀʟNᴏᴡ: More Cities | 131 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 52 | A&E Networks | 129 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 53 | A&E Networks Backups | 110 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 54 | Culture | 117 | [`Culture.m3u`](All/Culture.m3u) |
| 55 | Culture Backups | 8 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 56 | Education | 113 | [`Education.m3u`](All/Education.m3u) |
| 57 | Education Backups | 14 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 58 | South America | 113 | [`South_America.m3u`](All/South_America.m3u) |
| 59 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 60 | Comedy Backups | 81 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 61 | Legislative | 109 | [`Legislative.m3u`](All/Legislative.m3u) |
| 62 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 63 | Business | 74 | [`Business.m3u`](All/Business.m3u) |
| 64 | Business Backups | 33 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 65 | North America | 59 | [`North_America.m3u`](All/North_America.m3u) |
| 66 | NZ | 56 | [`NZ.m3u`](All/NZ.m3u) |
| 67 | NZ Backups | 18 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 68 | Classic TV | 50 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 30 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Backup | 43 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 65 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | Andalucía | 35 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | En Español | 35 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 75 | En Español Backups | 17 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 76 | Local TV | 33 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 77 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 78 | Family | 27 | [`Family.m3u`](All/Family.m3u) |
| 79 | Family Backups | 9 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 80 | Au | 26 | [`Au.m3u`](All/Au.m3u) |
| 81 | Au Backups | 11 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 82 | Africa | 24 | [`Africa.m3u`](All/Africa.m3u) |
| 83 | Reality | 22 | [`Reality.m3u`](All/Reality.m3u) |
| 84 | Reality Backups | 43 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 85 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 86 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 87 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 88 | Crime | 16 | [`Crime.m3u`](All/Crime.m3u) |
| 89 | Crime Backups | 19 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 90 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 91 | Drama | 14 | [`Drama.m3u`](All/Drama.m3u) |
| 92 | Drama Backups | 14 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 93 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 94 | Musicales | 12 | [`Musicales.m3u`](All/Musicales.m3u) |
| 95 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 96 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 97 | Weather Backups | 13 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 98 | Indian Bangla | 11 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 99 | Indian Bangla Backups | 5 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 100 | Int. América | 10 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 101 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 102 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 103 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 104 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 105 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 106 | Eventuales | 9 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 107 | Eventuales Backups | 15 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 108 | Galicia | 9 | [`Galicia.m3u`](All/Galicia.m3u) |
| 109 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 110 | Int. Europa | 9 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 111 | Int. Europa Backups | 4 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 112 | UK | 9 | [`UK.m3u`](All/UK.m3u) |
| 113 | Int. Otros | 7 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 114 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 115 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 116 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 117 | C. de Madrid | 5 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 118 | Canarias | 5 | [`Canarias.m3u`](All/Canarias.m3u) |
| 119 | Int. Asia | 5 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 120 | Review | 5 | [`Review.m3u`](All/Review.m3u) |
| 121 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 122 | True Crime Backups | 14 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 123 | Westerns | 5 | [`Westerns.m3u`](All/Westerns.m3u) |
| 124 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 125 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 126 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 127 | Cantabria | 3 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 128 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 129 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 130 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 131 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 132 | Spanish Language | 3 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 133 | Spanish Language Backups | 3 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 134 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 135 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 136 | Brisbane Backups | 3 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 137 | Castilla y León Backups | 3 | [`Castilla_y_Le_n_Backups.m3u`](All/Castilla_y_Le_n_Backups.m3u) |
| 138 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 139 | Int. África Backups | 3 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 140 | Other | 423 | [`Other.m3u`](All/Other.m3u) |
| 141 | Other Backups | 72 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
