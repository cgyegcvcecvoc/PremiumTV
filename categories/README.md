# Category shelf

- **Shelf rebuilt:** 2026-12-05 13:44 UTC (2026-12-05 08:44 AM EST) — _11:29 PM overnight recheck_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4102** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 181 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 133 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 176 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 103 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 42 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 50 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 17 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 71 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 45 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 13 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 13 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 26 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 663 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 167 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 261 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 149 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 135 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 94 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 134 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 152 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 131 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 48 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 119 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 18 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 111 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 70 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 89 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 70 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 83 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 52 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 62 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 65 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | International | 38 | [`International.m3u`](USA/International.m3u) |
| 43 | International Backups | 35 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 44 | Comedy | 33 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 35 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 12 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 14 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 13 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 8 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 14 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 7 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 59 | En Español | 3 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 60 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 61 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 62 | Au Backups | 6 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 63 | Other | 10 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 783 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 276 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 607 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 168 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 55 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 84 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 28 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 220 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 68 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 40 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 23 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 28 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 32 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3050 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 466 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | Music | 1036 | [`Music.m3u`](All/Music.m3u) |
| 22 | Music Backups | 239 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 23 | News | 980 | [`News.m3u`](All/News.m3u) |
| 24 | News Backups | 389 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 25 | Movies | 956 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 283 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 782 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 268 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 664 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 168 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 635 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 91 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 404 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 132 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 397 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 9 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 324 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 107 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 269 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Asia Backups | 9 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 41 | Series | 245 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 184 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | United Kingdom | 233 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 44 | United Kingdom Backups | 27 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 45 | South America | 230 | [`South_America.m3u`](All/South_America.m3u) |
| 46 | South America Backups | 6 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 47 | Canada | 212 | [`Canada.m3u`](All/Canada.m3u) |
| 48 | Canada Backups | 36 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 49 | Beachcam | 159 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 50 | North America | 155 | [`North_America.m3u`](All/North_America.m3u) |
| 51 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 52 | India | 145 | [`India.m3u`](All/India.m3u) |
| 53 | India Backups | 36 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 54 | A&E Networks | 131 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 55 | A&E Networks Backups | 78 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 56 | Australia | 127 | [`Australia.m3u`](All/Australia.m3u) |
| 57 | Australia Backups | 5 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 58 | Education | 121 | [`Education.m3u`](All/Education.m3u) |
| 59 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 60 | Culture | 118 | [`Culture.m3u`](All/Culture.m3u) |
| 61 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 62 | Legislative | 112 | [`Legislative.m3u`](All/Legislative.m3u) |
| 63 | Legislative Backups | 3 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 64 | Comedy | 108 | [`Comedy.m3u`](All/Comedy.m3u) |
| 65 | Comedy Backups | 46 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 66 | Fast Tubi | 90 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 67 | Business | 70 | [`Business.m3u`](All/Business.m3u) |
| 68 | Business Backups | 25 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 69 | Backup | 57 | [`Backup.m3u`](All/Backup.m3u) |
| 70 | Backup Backups | 100 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 71 | Classic TV | 48 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 16 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | Andalucía | 43 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 74 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 75 | Au | 32 | [`Au.m3u`](All/Au.m3u) |
| 76 | Au Backups | 11 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 77 | Family | 30 | [`Family.m3u`](All/Family.m3u) |
| 78 | Family Backups | 11 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 79 | Africa | 22 | [`Africa.m3u`](All/Africa.m3u) |
| 80 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 81 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 82 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 83 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 84 | Nz | 15 | [`Nz.m3u`](All/Nz.m3u) |
| 85 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 86 | UK | 12 | [`UK.m3u`](All/UK.m3u) |
| 87 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 88 | Weather Backups | 9 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 89 | Int. América | 11 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 90 | Int. América Backups | 4 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 91 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 92 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 93 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 94 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 95 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 96 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 97 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 98 | Int. Europa | 8 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 99 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 100 | País Vasco | 8 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 101 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 102 | Pakistani | 7 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 103 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 104 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 105 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 106 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 107 | NZ | 6 | [`NZ.m3u`](All/NZ.m3u) |
| 108 | NZ Backups | 3 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 109 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 110 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 111 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 112 | Online TV | 4 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 113 | Online TV Backups | 6 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 114 | Review | 4 | [`Review.m3u`](All/Review.m3u) |
| 115 | Rádios | 4 | [`R_dios.m3u`](All/R_dios.m3u) |
| 116 | Tv Paranormal | 4 | [`Tv_Paranormal.m3u`](All/Tv_Paranormal.m3u) |
| 117 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 118 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 119 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 120 | Crime | 3 | [`Crime.m3u`](All/Crime.m3u) |
| 121 | Crime Backups | 3 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 122 | En Español | 3 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 123 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 124 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 125 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 126 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 127 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 128 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 129 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 130 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 131 | Eventuales Backups | 4 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 132 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 133 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 134 | Other | 431 | [`Other.m3u`](All/Other.m3u) |
| 135 | Other Backups | 76 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
