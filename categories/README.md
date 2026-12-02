# Category shelf

- **Shelf rebuilt:** 2026-12-02 02:25 UTC (2026-12-01 09:25 PM EST) — _nightly deep link check_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **3647** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 123 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 94 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 167 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 100 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 44 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 33 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 23 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 47 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 14 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 5 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 3 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 70 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 39 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 22 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 6 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 13 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 25 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 550 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 85 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 245 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 137 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Series | 139 | [`Series.m3u`](USA/Series.m3u) |
| 24 | Series Backups | 143 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 25 | Entertainment | 134 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 26 | Entertainment Backups | 98 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 27 | Music | 120 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 48 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 120 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 14 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 100 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 58 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | Kids | 85 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 59 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 80 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 51 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | Legislative | 79 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 57 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 54 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 38 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | Comedy | 32 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 43 | Comedy Backups | 33 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 44 | International | 28 | [`International.m3u`](USA/International.m3u) |
| 45 | International Backups | 33 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 12 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 14 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 18 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 6 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 7 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 12 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 56 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 57 | Weather Backups | 7 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 58 | United Kingdom | 4 | [`United_Kingdom.m3u`](USA/United_Kingdom.m3u) |
| 59 | United Kingdom Backups | 7 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 60 | En Español | 3 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 61 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 62 | Other | 10 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 670 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 191 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 588 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 166 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 50 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 47 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 14 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 82 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 24 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 7 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 3 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 218 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 63 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 42 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 18 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 30 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 32 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 2876 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 450 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 979 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 385 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 955 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 172 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 929 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 208 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 779 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 217 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 612 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 64 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 550 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 87 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Europe | 396 | [`Europe.m3u`](All/Europe.m3u) |
| 34 | Europe Backups | 8 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 35 | Documentary | 389 | [`Documentary.m3u`](All/Documentary.m3u) |
| 36 | Documentary Backups | 110 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 37 | Kids | 316 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 95 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 282 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Asia Backups | 6 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 41 | South America | 258 | [`South_America.m3u`](All/South_America.m3u) |
| 42 | South America Backups | 7 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 43 | Series | 252 | [`Series.m3u`](All/Series.m3u) |
| 44 | Series Backups | 170 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 45 | United Kingdom | 227 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 46 | United Kingdom Backups | 35 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 47 | Canada | 215 | [`Canada.m3u`](All/Canada.m3u) |
| 48 | Canada Backups | 39 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 49 | India | 168 | [`India.m3u`](All/India.m3u) |
| 50 | India Backups | 32 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 51 | North America | 161 | [`North_America.m3u`](All/North_America.m3u) |
| 52 | North America Backups | 5 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 53 | Education | 125 | [`Education.m3u`](All/Education.m3u) |
| 54 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 55 | A&E Networks | 122 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 56 | A&E Networks Backups | 68 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 57 | Culture | 119 | [`Culture.m3u`](All/Culture.m3u) |
| 58 | Culture Backups | 7 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 59 | Legislative | 110 | [`Legislative.m3u`](All/Legislative.m3u) |
| 60 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 61 | Australia | 109 | [`Australia.m3u`](All/Australia.m3u) |
| 62 | Comedy | 107 | [`Comedy.m3u`](All/Comedy.m3u) |
| 63 | Comedy Backups | 44 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 64 | Business | 70 | [`Business.m3u`](All/Business.m3u) |
| 65 | Business Backups | 24 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 66 | Andalucía | 52 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 67 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 68 | Classic TV | 47 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 16 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Fast Tubi | 47 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 71 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 72 | Family Backups | 7 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 73 | Africa | 25 | [`Africa.m3u`](All/Africa.m3u) |
| 74 | Cataluña | 23 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 75 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 76 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 77 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 78 | Int. América | 14 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 79 | Int. América Backups | 5 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 80 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 81 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 82 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 83 | Weather Backups | 8 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 84 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 85 | Int. Europa | 9 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 86 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 87 | País Vasco | 9 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 88 | Canarias | 8 | [`Canarias.m3u`](All/Canarias.m3u) |
| 89 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 90 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 91 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 92 | Religiosos | 8 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 93 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 94 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 95 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 96 | Crime | 6 | [`Crime.m3u`](All/Crime.m3u) |
| 97 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 98 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 99 | Online TV | 5 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 100 | Online TV Backups | 6 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 101 | Tv Celebrities | 5 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 102 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 103 | Int. Asia | 4 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 104 | Tv Paranormal | 4 | [`Tv_Paranormal.m3u`](All/Tv_Paranormal.m3u) |
| 105 | Animals | 3 | [`Animals.m3u`](All/Animals.m3u) |
| 106 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 107 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 108 | En Español | 3 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 109 | En Español Backups | 3 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 110 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 111 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 112 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 113 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 114 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 115 | Eventuales Backups | 4 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 116 | Sci-Fi Backups | 4 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 117 | Westerns Backups | 4 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 118 | Other | 467 | [`Other.m3u`](All/Other.m3u) |
| 119 | Other Backups | 72 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
