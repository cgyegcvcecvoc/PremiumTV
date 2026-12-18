# Category shelf

- **Shelf rebuilt:** 2026-12-18 23:46 UTC (2026-12-18 06:46 PM EST) — _8:17 PM recheck (catch-up +22h 18m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4685** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 161 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 147 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 167 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 142 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 41 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 17 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 47 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 20 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 89 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 61 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 21 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 16 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 37 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 786 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 234 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 241 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 205 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 144 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 133 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 135 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 76 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 127 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 179 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | Religious | 122 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 20 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 117 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 102 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 85 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 78 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 84 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 85 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 69 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 58 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 101 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 39 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 40 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 36 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 25 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 48 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 24 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 19 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 19 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 19 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 8 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | Canada | 3 | [`Canada.m3u`](USA/Canada.m3u) |
| 59 | Canada Backups | 13 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 60 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 61 | Other | 8 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 793 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 308 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 627 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 243 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 107 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 17 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 75 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 126 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 36 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 245 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 89 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 48 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 31 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 48 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 58 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3177 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 381 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1133 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 415 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1056 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 298 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1011 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 376 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 845 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 327 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 790 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 235 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 647 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 93 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 422 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 186 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 411 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 7 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Canada | 339 | [`Canada.m3u`](All/Canada.m3u) |
| 38 | Canada Backups | 52 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 39 | Kids | 331 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 117 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | United Kingdom | 285 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 42 | United Kingdom Backups | 34 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 43 | Asia | 267 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | South America | 250 | [`South_America.m3u`](All/South_America.m3u) |
| 45 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 46 | Series | 231 | [`Series.m3u`](All/Series.m3u) |
| 47 | Series Backups | 200 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 48 | North America | 161 | [`North_America.m3u`](All/North_America.m3u) |
| 49 | North America Backups | 4 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 50 | Australia | 159 | [`Australia.m3u`](All/Australia.m3u) |
| 51 | Australia Backups | 19 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 52 | Beachcam | 152 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 53 | India | 131 | [`India.m3u`](All/India.m3u) |
| 54 | India Backups | 32 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 55 | A&E Networks | 128 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 56 | A&E Networks Backups | 126 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 57 | LᴏᴄᴀʟNᴏᴡ: More Cities | 128 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 58 | Education | 121 | [`Education.m3u`](All/Education.m3u) |
| 59 | Education Backups | 13 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 60 | Culture | 120 | [`Culture.m3u`](All/Culture.m3u) |
| 61 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 62 | Comedy | 108 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 82 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Legislative | 99 | [`Legislative.m3u`](All/Legislative.m3u) |
| 65 | Legislative Backups | 3 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 66 | NZ | 99 | [`NZ.m3u`](All/NZ.m3u) |
| 67 | NZ Backups | 35 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 68 | Business | 76 | [`Business.m3u`](All/Business.m3u) |
| 69 | Business Backups | 35 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 70 | Classic TV | 55 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 71 | Classic TV Backups | 31 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 72 | Backup | 45 | [`Backup.m3u`](All/Backup.m3u) |
| 73 | Backup Backups | 75 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 74 | En Español | 35 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 75 | En Español Backups | 13 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 76 | Local TV | 33 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 77 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 78 | Andalucía | 31 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 79 | Andalucía Backups | 3 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 80 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 81 | Family Backups | 10 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 82 | Au | 27 | [`Au.m3u`](All/Au.m3u) |
| 83 | Au Backups | 13 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 84 | Africa | 23 | [`Africa.m3u`](All/Africa.m3u) |
| 85 | Reality | 22 | [`Reality.m3u`](All/Reality.m3u) |
| 86 | Reality Backups | 49 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 87 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 88 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 89 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 90 | Crime | 14 | [`Crime.m3u`](All/Crime.m3u) |
| 91 | Crime Backups | 18 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 92 | Indian Bangla | 14 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 93 | Indian Bangla Backups | 7 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 94 | Musicales | 14 | [`Musicales.m3u`](All/Musicales.m3u) |
| 95 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 96 | Cataluña | 13 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 97 | Drama | 13 | [`Drama.m3u`](All/Drama.m3u) |
| 98 | Drama Backups | 15 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 99 | Nz | 13 | [`Nz.m3u`](All/Nz.m3u) |
| 100 | UK | 13 | [`UK.m3u`](All/UK.m3u) |
| 101 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 102 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 103 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 104 | Int. América | 11 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 105 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 106 | New | 11 | [`New.m3u`](All/New.m3u) |
| 107 | New Backups | 27 | [`New_Backups.m3u`](All/New_Backups.m3u) |
| 108 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 109 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 110 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 111 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 112 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 113 | Int. Europa | 8 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 114 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 115 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 116 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 117 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 118 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 119 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 120 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 121 | Int. Otros | 5 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 122 | Review | 5 | [`Review.m3u`](All/Review.m3u) |
| 123 | Review Backups | 3 | [`Review_Backups.m3u`](All/Review_Backups.m3u) |
| 124 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 125 | True Crime Backups | 11 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 126 | Westerns | 5 | [`Westerns.m3u`](All/Westerns.m3u) |
| 127 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 128 | C. de Madrid | 4 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 129 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 130 | Rádios | 4 | [`R_dios.m3u`](All/R_dios.m3u) |
| 131 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 132 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 133 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 134 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 135 | Generalistas | 3 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 136 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 137 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 138 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 139 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 140 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 141 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 142 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 143 | Other | 455 | [`Other.m3u`](All/Other.m3u) |
| 144 | Other Backups | 72 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
