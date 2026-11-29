# Category shelf

- **Shelf rebuilt:** 2026-11-29 13:46 UTC (2026-11-29 08:46 AM EST) — _11:29 PM overnight recheck_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **3845** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 140 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 101 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 163 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 117 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 44 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 11 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 41 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 32 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 47 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 17 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 3 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 67 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 44 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 25 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 7 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 13 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 31 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 552 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 89 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 237 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 168 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Series | 140 | [`Series.m3u`](USA/Series.m3u) |
| 24 | Series Backups | 170 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 25 | Entertainment | 126 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 26 | Entertainment Backups | 111 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 27 | Music | 120 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 59 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 118 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 13 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Documentary | 98 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 32 | Documentary Backups | 68 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 33 | News | 81 | [`News.m3u`](USA/News.m3u) |
| 34 | News Backups | 63 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 35 | Kids | 80 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 70 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 80 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 57 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 61 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | Education | 41 | [`Education.m3u`](USA/Education.m3u) |
| 41 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 42 | Comedy | 29 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 43 | Comedy Backups | 41 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 44 | International | 27 | [`International.m3u`](USA/International.m3u) |
| 45 | International Backups | 35 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 46 | Classic TV | 23 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 17 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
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
| 61 | En Español Backups | 10 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 62 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 672 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 212 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 599 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 205 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 51 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 12 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 33 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 84 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 30 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 7 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 219 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 69 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 45 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 19 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 37 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 47 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 2854 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 452 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 980 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 397 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 971 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 193 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 925 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 255 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | Entertainment | 778 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 237 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | Religious | 619 | [`Religious.m3u`](All/Religious.m3u) |
| 30 | Religious Backups | 70 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 31 | United States | 554 | [`United_States.m3u`](All/United_States.m3u) |
| 32 | United States Backups | 90 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 33 | Europe | 408 | [`Europe.m3u`](All/Europe.m3u) |
| 34 | Europe Backups | 8 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 35 | Documentary | 392 | [`Documentary.m3u`](All/Documentary.m3u) |
| 36 | Documentary Backups | 131 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 37 | Kids | 323 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 113 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Asia | 288 | [`Asia.m3u`](All/Asia.m3u) |
| 40 | Asia Backups | 5 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 41 | Series | 259 | [`Series.m3u`](All/Series.m3u) |
| 42 | Series Backups | 199 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 43 | South America | 242 | [`South_America.m3u`](All/South_America.m3u) |
| 44 | South America Backups | 5 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 45 | United Kingdom | 237 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 46 | United Kingdom Backups | 35 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 47 | Canada | 225 | [`Canada.m3u`](All/Canada.m3u) |
| 48 | Canada Backups | 42 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 49 | India | 158 | [`India.m3u`](All/India.m3u) |
| 50 | India Backups | 31 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 51 | North America | 150 | [`North_America.m3u`](All/North_America.m3u) |
| 52 | North America Backups | 4 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 53 | Australia | 131 | [`Australia.m3u`](All/Australia.m3u) |
| 54 | Australia Backups | 4 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 55 | A&E Networks | 126 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 56 | A&E Networks Backups | 82 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 57 | Education | 126 | [`Education.m3u`](All/Education.m3u) |
| 58 | Education Backups | 14 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 59 | Culture | 119 | [`Culture.m3u`](All/Culture.m3u) |
| 60 | Culture Backups | 7 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 61 | Comedy | 114 | [`Comedy.m3u`](All/Comedy.m3u) |
| 62 | Comedy Backups | 59 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 63 | Legislative | 111 | [`Legislative.m3u`](All/Legislative.m3u) |
| 64 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 65 | Business | 73 | [`Business.m3u`](All/Business.m3u) |
| 66 | Business Backups | 25 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 67 | Andalucía | 53 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 68 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 69 | Classic TV | 50 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 70 | Classic TV Backups | 26 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 71 | Family | 28 | [`Family.m3u`](All/Family.m3u) |
| 72 | Family Backups | 7 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 73 | Fast Tubi | 28 | [`Fast_Tubi.m3u`](All/Fast_Tubi.m3u) |
| 74 | Africa | 25 | [`Africa.m3u`](All/Africa.m3u) |
| 75 | Cataluña | 24 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 76 | En Español | 19 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 77 | En Español Backups | 13 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 78 | Musicales | 16 | [`Musicales.m3u`](All/Musicales.m3u) |
| 79 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 80 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 81 | UK | 15 | [`UK.m3u`](All/UK.m3u) |
| 82 | Int. América | 14 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 83 | Int. América Backups | 5 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 84 | Aria Web Channels | 13 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 85 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 86 | Weather Backups | 9 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 87 | Drama | 11 | [`Drama.m3u`](All/Drama.m3u) |
| 88 | Drama Backups | 11 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 89 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 90 | Sci-Fi Backups | 10 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 91 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 92 | Int. Europa | 9 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 93 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 94 | País Vasco | 9 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 95 | Galicia | 8 | [`Galicia.m3u`](All/Galicia.m3u) |
| 96 | Galicia Backups | 5 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 97 | Canarias | 7 | [`Canarias.m3u`](All/Canarias.m3u) |
| 98 | Canarias Backups | 4 | [`Canarias_Backups.m3u`](All/Canarias_Backups.m3u) |
| 99 | Infantiles | 7 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 100 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 101 | Tv Celebrities | 7 | [`Tv_Celebrities.m3u`](All/Tv_Celebrities.m3u) |
| 102 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 103 | C. de Madrid Backups | 3 | [`C_de_Madrid_Backups.m3u`](All/C_de_Madrid_Backups.m3u) |
| 104 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 105 | True Crime | 6 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 106 | True Crime Backups | 6 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 107 | Crime | 5 | [`Crime.m3u`](All/Crime.m3u) |
| 108 | Generalistas | 5 | [`Generalistas.m3u`](All/Generalistas.m3u) |
| 109 | Online TV | 5 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 110 | Online TV Backups | 7 | [`Online_TV_Backups.m3u`](All/Online_TV_Backups.m3u) |
| 111 | Animals + Nature | 7 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 112 | Animals + Nature Backups | 7 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 113 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 114 | Castilla-La Mancha | 4 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 115 | Int. Asia | 4 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 116 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 117 | Tv Paranormal | 4 | [`Tv_Paranormal.m3u`](All/Tv_Paranormal.m3u) |
| 118 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 119 | Westerns Backups | 7 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 120 | Animals | 3 | [`Animals.m3u`](All/Animals.m3u) |
| 121 | Eventuales | 3 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 122 | Eventuales Backups | 5 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 123 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 124 | Global TV | 3 | [`Global_TV.m3u`](All/Global_TV.m3u) |
| 125 | Int. África | 3 | [`Int_frica.m3u`](All/Int_frica.m3u) |
| 126 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 127 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 128 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 129 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 130 | Other | 456 | [`Other.m3u`](All/Other.m3u) |
| 131 | Other Backups | 72 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
