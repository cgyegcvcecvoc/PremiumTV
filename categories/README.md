# Category shelf

- **Shelf rebuilt:** 2026-12-03 07:18 UTC (2026-12-03 02:18 AM EST) — _nightly deep link check_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **3940** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 148 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 126 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 169 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 104 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 43 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 42 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 48 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 17 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 72 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 41 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 10 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 13 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 24 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 609 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 144 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 255 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 138 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Series | 138 | [`Series.m3u`](USA/Series.m3u) |
| 24 | Series Backups | 149 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 25 | Entertainment | 132 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 26 | Entertainment Backups | 95 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 27 | Music | 126 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 57 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 118 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 15 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 111 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 63 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 90 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 70 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | Legislative | 81 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 36 | News | 81 | [`News.m3u`](USA/News.m3u) |
| 37 | News Backups | 53 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 38 | A&E Networks | 60 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 62 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 40 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 37 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 32 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 32 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 13 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 14 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 19 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 14 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 6 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 14 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 7 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 59 | En Español | 3 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 60 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 61 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 62 | Au Backups | 8 | [`Au_Backups.m3u`](USA/Au_Backups.m3u) |
| 63 | Other | 10 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 747 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 268 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 588 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 164 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 48 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 82 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 28 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 218 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 65 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 42 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 21 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 29 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 30 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 2865 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 464 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | Music | 1024 | [`Music.m3u`](All/Music.m3u) |
| 22 | Music Backups | 241 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 23 | News | 977 | [`News.m3u`](All/News.m3u) |
| 24 | News Backups | 395 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 25 | Movies | 935 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 268 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 791 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 272 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 625 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 83 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 611 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 144 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Documentary | 401 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 121 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Europe | 397 | [`Europe.m3u`](All/Europe.m3u) |
| 36 | Europe Backups | 9 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 37 | Kids | 329 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 110 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 275 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Asia Backups | 8 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 41 | Series | 250 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 179 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | South America | 235 | [`South_America.m3u`](All/South_America.m3u) |
| 44 | South America Backups | 4 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 45 | United Kingdom | 235 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 46 | United Kingdom Backups | 28 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 47 | Canada | 216 | [`Canada.m3u`](All/Canada.m3u) |
| 48 | Canada Backups | 39 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 49 | North America | 160 | [`North_America.m3u`](All/North_America.m3u) |
| 50 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 51 | Beachcam | 158 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 52 | Australia | 138 | [`Australia.m3u`](All/Australia.m3u) |
| 53 | Australia Backups | 4 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 54 | India | 137 | [`India.m3u`](All/India.m3u) |
| 55 | India Backups | 30 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 56 | A&E Networks | 128 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 57 | A&E Networks Backups | 75 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 58 | Education | 124 | [`Education.m3u`](All/Education.m3u) |
| 59 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 60 | Culture | 122 | [`Culture.m3u`](All/Culture.m3u) |
| 61 | Culture Backups | 9 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 62 | Legislative | 109 | [`Legislative.m3u`](All/Legislative.m3u) |
| 63 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 64 | Comedy | 107 | [`Comedy.m3u`](All/Comedy.m3u) |
| 65 | Comedy Backups | 44 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 66 | Business | 73 | [`Business.m3u`](All/Business.m3u) |
| 67 | Business Backups | 25 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 68 | Backup | 55 | [`Backup.m3u`](All/Backup.m3u) |
| 69 | Backup Backups | 91 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 70 | Classic TV | 47 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 71 | Classic TV Backups | 18 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 72 | Andalucía | 44 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | Fast Tubi | 42 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 75 | Au | 35 | [`Au.m3u`](All/Au.m3u) |
| 76 | Au Backups | 13 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 77 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 78 | Family Backups | 7 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 79 | Africa | 28 | [`Africa.m3u`](All/Africa.m3u) |
| 80 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 81 | Cataluña | 15 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 82 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 83 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 84 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 85 | UK | 13 | [`UK.m3u`](All/UK.m3u) |
| 86 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 87 | Nz Backups | 3 | [`Nz_Backups.m3u`](All/Nz_Backups.m3u) |
| 88 | Int. América | 11 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 89 | Int. América Backups | 4 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 90 | Weather | 11 | [`Weather.m3u`](All/Weather.m3u) |
| 91 | Weather Backups | 9 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 92 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 93 | Indian Bangla Backups | 3 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 94 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 95 | Int. Europa | 9 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 96 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 97 | País Vasco | 9 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 98 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 99 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 100 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 101 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 102 | Pakistani | 8 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 103 | Crime | 7 | [`Crime.m3u`](All/Crime.m3u) |
| 104 | Crime Backups | 3 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 105 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 106 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 107 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 108 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 109 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 110 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 111 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 112 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 113 | Castilla-La Mancha | 4 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 114 | Tv Paranormal | 4 | [`Tv_Paranormal.m3u`](All/Tv_Paranormal.m3u) |
| 115 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 116 | Animals | 3 | [`Animals.m3u`](All/Animals.m3u) |
| 117 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 118 | En Español | 3 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 119 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 120 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 121 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 122 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 123 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 124 | Online TV | 3 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 125 | Online TV Backups | 7 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 126 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 127 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 128 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 129 | Rádios | 3 | [`R_dios.m3u`](All/R_dios.m3u) |
| 130 | Eventuales Backups | 4 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 131 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 132 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 133 | Other | 443 | [`Other.m3u`](All/Other.m3u) |
| 134 | Other Backups | 75 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
