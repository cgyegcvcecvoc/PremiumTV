# Category shelf

- **Shelf rebuilt:** 2026-12-23 22:28 UTC (2026-12-23 05:28 PM EST) — _category shelf_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4220** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 121 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 131 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 153 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 126 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 44 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 17 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 3 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 85 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 58 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 23 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 14 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 35 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 647 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 153 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 221 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 193 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 143 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 126 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 130 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 172 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 117 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 68 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 109 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 16 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 108 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 101 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | News | 81 | [`News.m3u`](USA/News.m3u) |
| 34 | News Backups | 85 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 35 | Legislative | 78 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 36 | Kids | 77 | [`Kids.m3u`](USA/Kids.m3u) |
| 37 | Kids Backups | 77 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 38 | A&E Networks | 52 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 86 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 36 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 30 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 39 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 27 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 48 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 18 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 18 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 16 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 9 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 7 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 12 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 13 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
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
| 1 | Sports | 685 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 276 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 582 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 226 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 100 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 75 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 123 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 33 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 6 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 217 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 88 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 49 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 30 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 45 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 56 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3129 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 374 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1098 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 430 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Movies | 936 | [`Movies.m3u`](All/Movies.m3u) |
| 24 | Movies Backups | 376 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 25 | Music | 900 | [`Music.m3u`](All/Music.m3u) |
| 26 | Music Backups | 285 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 27 | Entertainment | 805 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 338 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 651 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 155 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 576 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 79 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 391 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 182 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 320 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 63 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Kids | 294 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 116 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Europe | 281 | [`Europe.m3u`](All/Europe.m3u) |
| 40 | Europe Backups | 10 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 41 | Series | 236 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 206 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | United Kingdom | 203 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 44 | United Kingdom Backups | 22 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 45 | Asia | 183 | [`Asia.m3u`](All/Asia.m3u) |
| 46 | Beachcam | 153 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 47 | LᴏᴄᴀʟNᴏᴡ: More Cities | 131 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 48 | Australia | 127 | [`Australia.m3u`](All/Australia.m3u) |
| 49 | Australia Backups | 18 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 50 | India | 123 | [`India.m3u`](All/India.m3u) |
| 51 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 52 | A&E Networks | 122 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 53 | A&E Networks Backups | 110 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 54 | Culture | 114 | [`Culture.m3u`](All/Culture.m3u) |
| 55 | Culture Backups | 10 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 56 | Education | 113 | [`Education.m3u`](All/Education.m3u) |
| 57 | Education Backups | 16 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 58 | Comedy | 112 | [`Comedy.m3u`](All/Comedy.m3u) |
| 59 | Comedy Backups | 83 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 60 | Legislative | 109 | [`Legislative.m3u`](All/Legislative.m3u) |
| 61 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 62 | NZ | 91 | [`NZ.m3u`](All/NZ.m3u) |
| 63 | NZ Backups | 34 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 64 | South America | 86 | [`South_America.m3u`](All/South_America.m3u) |
| 65 | South America Backups | 3 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 66 | Business | 68 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 33 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | Classic TV | 49 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 30 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Backup | 39 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 60 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | North America | 38 | [`North_America.m3u`](All/North_America.m3u) |
| 73 | Andalucía | 35 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 74 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 75 | En Español | 35 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 76 | En Español Backups | 18 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 77 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 78 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 79 | Family | 26 | [`Family.m3u`](All/Family.m3u) |
| 80 | Family Backups | 9 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 81 | Au | 22 | [`Au.m3u`](All/Au.m3u) |
| 82 | Au Backups | 9 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 83 | Reality | 22 | [`Reality.m3u`](All/Reality.m3u) |
| 84 | Reality Backups | 40 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 85 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 86 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 87 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 88 | Africa | 16 | [`Africa.m3u`](All/Africa.m3u) |
| 89 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 90 | Crime | 15 | [`Crime.m3u`](All/Crime.m3u) |
| 91 | Crime Backups | 20 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 92 | Drama | 13 | [`Drama.m3u`](All/Drama.m3u) |
| 93 | Drama Backups | 14 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 94 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 95 | Musicales | 12 | [`Musicales.m3u`](All/Musicales.m3u) |
| 96 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 97 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 98 | Weather Backups | 18 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 99 | Indian Bangla | 11 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 100 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 101 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 102 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 103 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 104 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 105 | Int. América | 8 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 106 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 107 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 108 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 109 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 110 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 111 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 112 | UK | 7 | [`UK.m3u`](All/UK.m3u) |
| 113 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 114 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 115 | C. de Madrid | 5 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 116 | Canarias | 5 | [`Canarias.m3u`](All/Canarias.m3u) |
| 117 | País Vasco | 5 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 118 | Review | 5 | [`Review.m3u`](All/Review.m3u) |
| 119 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 120 | True Crime Backups | 13 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 121 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 122 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 123 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 124 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 125 | Cantabria | 3 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 126 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 127 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 128 | Generalistas | 3 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 129 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 130 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 131 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 132 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 133 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 134 | Brisbane Backups | 3 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 135 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 136 | Int. África Backups | 3 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 137 | Other | 424 | [`Other.m3u`](All/Other.m3u) |
| 138 | Other Backups | 68 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
