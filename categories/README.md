# Category shelf

- **Shelf rebuilt:** 2026-12-08 22:07 UTC (2026-12-08 05:07 PM EST) — _scheduled guide build_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4217** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 146 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 130 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 185 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 119 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 28 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 52 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 13 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 98 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 38 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 14 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 27 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 635 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 179 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 282 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 140 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 161 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 96 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 146 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 148 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 138 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 54 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Documentary | 124 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 30 | Documentary Backups | 66 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 31 | Religious | 121 | [`Religious.m3u`](USA/Religious.m3u) |
| 32 | Religious Backups | 23 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 33 | Kids | 98 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 68 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 87 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 71 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 60 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 69 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 42 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 35 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 33 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 37 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 28 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 9 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 15 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 14 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | CRIME | 6 | [`CRIME.m3u`](USA/CRIME.m3u) |
| 56 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 9 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Au | 3 | [`Au.m3u`](USA/Au.m3u) |
| 61 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 62 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 780 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 311 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 670 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 239 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 106 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 21 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 75 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 29 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 125 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 31 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 236 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 71 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 43 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 27 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 37 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 44 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3162 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 386 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1131 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 416 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1052 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 258 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 988 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 329 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 823 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 312 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 639 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 180 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 636 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 103 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 417 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 168 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 401 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 9 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 342 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 119 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 276 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Series | 252 | [`Series.m3u`](All/Series.m3u) |
| 41 | Series Backups | 177 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 42 | South America | 233 | [`South_America.m3u`](All/South_America.m3u) |
| 43 | South America Backups | 6 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 44 | Canada | 232 | [`Canada.m3u`](All/Canada.m3u) |
| 45 | Canada Backups | 38 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 46 | United Kingdom | 215 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 47 | United Kingdom Backups | 30 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 48 | Beachcam | 155 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 49 | North America | 155 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | India | 138 | [`India.m3u`](All/India.m3u) |
| 51 | India Backups | 34 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 52 | LᴏᴄᴀʟNᴏᴡ: More Cities | 132 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 53 | A&E Networks | 131 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 54 | A&E Networks Backups | 109 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 55 | Education | 122 | [`Education.m3u`](All/Education.m3u) |
| 56 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 57 | Culture | 120 | [`Culture.m3u`](All/Culture.m3u) |
| 58 | Culture Backups | 8 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 59 | Comedy | 117 | [`Comedy.m3u`](All/Comedy.m3u) |
| 60 | Comedy Backups | 75 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 61 | Legislative | 114 | [`Legislative.m3u`](All/Legislative.m3u) |
| 62 | Legislative Backups | 5 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 63 | Australia | 109 | [`Australia.m3u`](All/Australia.m3u) |
| 64 | Australia Backups | 5 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 65 | Business | 73 | [`Business.m3u`](All/Business.m3u) |
| 66 | Business Backups | 29 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 67 | Backup | 57 | [`Backup.m3u`](All/Backup.m3u) |
| 68 | Backup Backups | 106 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 69 | Classic TV | 51 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 70 | Classic TV Backups | 22 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 71 | Andalucía | 39 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 72 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 73 | Family | 32 | [`Family.m3u`](All/Family.m3u) |
| 74 | Family Backups | 11 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 75 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 76 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 77 | Au | 30 | [`Au.m3u`](All/Au.m3u) |
| 78 | Au Backups | 13 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 79 | Africa | 25 | [`Africa.m3u`](All/Africa.m3u) |
| 80 | Fast Tubi | 24 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 81 | Fast Tubi Backups | 3 | [`Fast_Tubi_Backups.m3u`](All/Fast_Tubi_Backups.m3u) |
| 82 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 83 | CREATORS Backups | 4 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 84 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 85 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 86 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 87 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 88 | CRIME | 14 | [`CRIME.m3u`](All/CRIME.m3u) |
| 89 | CRIME Backups | 25 | [`CRIME_Backups.m3u`](All/CRIME_Backups.m3u) |
| 90 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 91 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 92 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 93 | EN ESPAÑOL | 12 | [`EN_ESPA_OL.m3u`](All/EN_ESPA_OL.m3u) |
| 94 | EN ESPAÑOL Backups | 7 | [`EN_ESPA_OL_Backups.m3u`](All/EN_ESPA_OL_Backups.m3u) |
| 95 | Int. América | 12 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 96 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 97 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 98 | Weather Backups | 11 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 99 | Indian Bangla | 11 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 100 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 101 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 102 | Online TV | 9 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 103 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 104 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 105 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 106 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 107 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 108 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 109 | Pakistani | 7 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 110 | País Vasco | 7 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 111 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 112 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 113 | En Español | 6 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 114 | Generalistas | 6 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 115 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 116 | Review | 6 | [`Review.m3u`](All/Review.m3u) |
| 117 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 118 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 119 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 120 | Drama | 4 | [`Drama.m3u`](All/Drama.m3u) |
| 121 | Drama Backups | 3 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 122 | LᴏᴄᴀʟNᴏᴡ: Crime & Drama | 4 | [`L_N_Crime_Drama.m3u`](All/L_N_Crime_Drama.m3u) |
| 123 | R. de Murcia | 4 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 124 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 125 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 126 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 127 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 128 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 129 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 130 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 131 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 132 | Animals + Nature Backups | 4 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 133 | HISTORY + DOCS Backups | 3 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 134 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 135 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 136 | Other | 460 | [`Other.m3u`](All/Other.m3u) |
| 137 | Other Backups | 71 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
