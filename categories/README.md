# Category shelf

- **Shelf rebuilt:** 2026-12-04 15:01 UTC (2026-12-04 10:01 AM EST) — _nightly deep link check_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4225** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 143 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 132 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 178 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 113 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 44 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 12 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 48 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 17 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 73 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 43 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 12 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 28 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 725 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 204 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 267 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 156 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 137 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 102 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Music | 134 | [`Music.m3u`](USA/Music.m3u) |
| 26 | Music Backups | 50 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 27 | Series | 132 | [`Series.m3u`](USA/Series.m3u) |
| 28 | Series Backups | 155 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 29 | Religious | 119 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 15 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 115 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 71 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 89 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 70 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 84 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 57 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 63 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 74 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 40 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 39 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 31 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 34 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 12 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 14 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 14 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 6 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 18 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 8 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | En Español | 3 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 59 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 60 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 61 | Au Backups | 6 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 62 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 768 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 278 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 614 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 177 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 56 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 12 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 86 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 27 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 221 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 66 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 41 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 23 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 33 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 34 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3041 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 471 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | Music | 1034 | [`Music.m3u`](All/Music.m3u) |
| 22 | Music Backups | 245 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 23 | News | 994 | [`News.m3u`](All/News.m3u) |
| 24 | News Backups | 401 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 25 | Movies | 981 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 288 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 780 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 279 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 726 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 206 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 617 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 86 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 421 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 131 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 407 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 9 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 325 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 109 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Canada | 321 | [`Canada.m3u`](All/Canada.m3u) |
| 40 | Canada Backups | 62 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 41 | Asia | 281 | [`Asia.m3u`](All/Asia.m3u) |
| 42 | Asia Backups | 9 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 43 | United Kingdom | 249 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 44 | United Kingdom Backups | 26 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 45 | Series | 243 | [`Series.m3u`](All/Series.m3u) |
| 46 | Series Backups | 182 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 47 | South America | 233 | [`South_America.m3u`](All/South_America.m3u) |
| 48 | South America Backups | 5 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 49 | North America | 160 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 51 | Beachcam | 157 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 52 | Australia | 146 | [`Australia.m3u`](All/Australia.m3u) |
| 53 | India | 136 | [`India.m3u`](All/India.m3u) |
| 54 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 55 | A&E Networks | 131 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 56 | A&E Networks Backups | 87 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 57 | Education | 121 | [`Education.m3u`](All/Education.m3u) |
| 58 | Education Backups | 14 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 59 | Culture | 118 | [`Culture.m3u`](All/Culture.m3u) |
| 60 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 61 | Legislative | 112 | [`Legislative.m3u`](All/Legislative.m3u) |
| 62 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 63 | NZ | 110 | [`NZ.m3u`](All/NZ.m3u) |
| 64 | NZ Backups | 37 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 65 | Comedy | 101 | [`Comedy.m3u`](All/Comedy.m3u) |
| 66 | Comedy Backups | 45 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 67 | Fast Tubi | 89 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 68 | Business | 72 | [`Business.m3u`](All/Business.m3u) |
| 69 | Business Backups | 25 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 70 | Backup | 55 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 96 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | Classic TV | 47 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 73 | Classic TV Backups | 17 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 74 | Andalucía | 42 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 75 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 76 | Family | 30 | [`Family.m3u`](All/Family.m3u) |
| 77 | Family Backups | 7 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 78 | Africa | 29 | [`Africa.m3u`](All/Africa.m3u) |
| 79 | Au | 29 | [`Au.m3u`](All/Au.m3u) |
| 80 | Au Backups | 10 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 81 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 82 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 83 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 84 | C. Valenciana | 14 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 85 | Nz | 14 | [`Nz.m3u`](All/Nz.m3u) |
| 86 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 87 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 88 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 89 | Weather Backups | 10 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 90 | Int. América | 11 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 91 | Int. América Backups | 4 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 92 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 93 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 94 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 95 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 96 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 97 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 98 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 99 | Int. Europa | 8 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 100 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 101 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 102 | País Vasco | 8 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 103 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 104 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 105 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 106 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 107 | Crime | 6 | [`Crime.m3u`](All/Crime.m3u) |
| 108 | Crime Backups | 3 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 109 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 110 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 111 | Review | 5 | [`Review.m3u`](All/Review.m3u) |
| 112 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 113 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 114 | Online TV | 4 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 115 | Online TV Backups | 6 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 116 | Tv Paranormal | 4 | [`Tv_Paranormal.m3u`](All/Tv_Paranormal.m3u) |
| 117 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 118 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 119 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 120 | En Español | 3 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 121 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 122 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 123 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 124 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 125 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 126 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 127 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 128 | Rádios | 3 | [`R_dios.m3u`](All/R_dios.m3u) |
| 129 | Eventuales Backups | 4 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 130 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 131 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 132 | Other | 433 | [`Other.m3u`](All/Other.m3u) |
| 133 | Other Backups | 75 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
