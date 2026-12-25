# Category shelf

- **Shelf rebuilt:** 2026-12-25 17:52 UTC (2026-12-25 12:52 PM EST) — _category shelf_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **4450** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 151 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 137 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 174 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 118 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 43 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 40 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 47 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 47 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 15 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 7 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 4 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 93 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 39 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 24 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 15 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 17 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 36 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 747 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 217 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 245 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 164 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 164 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 119 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | Series | 134 | [`Series.m3u`](USA/Series.m3u) |
| 26 | Series Backups | 179 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 27 | Music | 130 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 69 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Documentary | 116 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 30 | Documentary Backups | 92 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 31 | Religious | 110 | [`Religious.m3u`](USA/Religious.m3u) |
| 32 | Religious Backups | 15 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 33 | Kids | 91 | [`Kids.m3u`](USA/Kids.m3u) |
| 34 | Kids Backups | 71 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 35 | News | 81 | [`News.m3u`](USA/News.m3u) |
| 36 | News Backups | 83 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 37 | A&E Networks | 63 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 38 | A&E Networks Backups | 84 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 39 | Legislative | 56 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 40 | International | 35 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 41 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Comedy | 30 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 43 | Comedy Backups | 45 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 44 | Classic TV | 29 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 45 | Classic TV Backups | 13 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 46 | Education | 25 | [`Education.m3u`](USA/Education.m3u) |
| 47 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 18 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 16 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 16 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 10 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | En Español | 11 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 54 | En Español Backups | 8 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 55 | Reality | 7 | [`Reality.m3u`](USA/Reality.m3u) |
| 56 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 57 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 58 | Weather Backups | 12 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 59 | Canada | 4 | [`Canada.m3u`](USA/Canada.m3u) |
| 60 | Canada Backups | 12 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 61 | Backup | 3 | [`Backup.m3u`](USA/Backup.m3u) |
| 62 | Crime | 3 | [`Crime.m3u`](USA/Crime.m3u) |
| 63 | Drama | 3 | [`Drama.m3u`](USA/Drama.m3u) |
| 64 | Sci-Fi | 3 | [`Sci_Fi.m3u`](USA/Sci_Fi.m3u) |
| 65 | United Kingdom Backups | 4 | [`United_Kingdom_Backups.m3u`](USA/United_Kingdom_Backups.m3u) |
| 66 | Other | 6 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 714 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 303 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 579 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 243 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 103 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 18 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 74 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 49 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 123 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 34 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 9 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 221 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 83 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 49 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 31 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 43 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 63 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 3071 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 342 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1066 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 413 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Movies | 932 | [`Movies.m3u`](All/Movies.m3u) |
| 24 | Movies Backups | 380 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 25 | Music | 906 | [`Music.m3u`](All/Music.m3u) |
| 26 | Music Backups | 275 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 27 | Entertainment | 798 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 28 | Entertainment Backups | 333 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 29 | United States | 719 | [`United_States.m3u`](All/United_States.m3u) |
| 30 | United States Backups | 229 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 31 | Religious | 569 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 77 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 388 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 185 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 330 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 56 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Europe | 321 | [`Europe.m3u`](All/Europe.m3u) |
| 38 | Europe Backups | 11 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 39 | Kids | 305 | [`Kids.m3u`](All/Kids.m3u) |
| 40 | Kids Backups | 124 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 41 | United Kingdom | 280 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 42 | United Kingdom Backups | 35 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 43 | Series | 227 | [`Series.m3u`](All/Series.m3u) |
| 44 | Series Backups | 213 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 45 | Asia | 221 | [`Asia.m3u`](All/Asia.m3u) |
| 46 | Australia | 156 | [`Australia.m3u`](All/Australia.m3u) |
| 47 | Australia Backups | 19 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 48 | Beachcam | 155 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 49 | India | 132 | [`India.m3u`](All/India.m3u) |
| 50 | India Backups | 28 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 51 | LᴏᴄᴀʟNᴏᴡ: More Cities | 128 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 52 | A&E Networks | 121 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 53 | A&E Networks Backups | 120 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 54 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 55 | Comedy Backups | 82 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 56 | Culture | 108 | [`Culture.m3u`](All/Culture.m3u) |
| 57 | Culture Backups | 8 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 58 | South America | 105 | [`South_America.m3u`](All/South_America.m3u) |
| 59 | Education | 101 | [`Education.m3u`](All/Education.m3u) |
| 60 | Education Backups | 14 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 61 | Legislative | 88 | [`Legislative.m3u`](All/Legislative.m3u) |
| 62 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 63 | NZ | 87 | [`NZ.m3u`](All/NZ.m3u) |
| 64 | NZ Backups | 22 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 65 | Business | 70 | [`Business.m3u`](All/Business.m3u) |
| 66 | Business Backups | 34 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 67 | North America | 55 | [`North_America.m3u`](All/North_America.m3u) |
| 68 | Classic TV | 49 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 69 | Classic TV Backups | 31 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 70 | Backup | 43 | [`Backup.m3u`](All/Backup.m3u) |
| 71 | Backup Backups | 61 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 72 | Andalucía | 35 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 73 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 74 | En Español | 34 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 75 | En Español Backups | 20 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 76 | Local TV | 32 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 77 | Local TV Backups | 3 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 78 | Family | 27 | [`Family.m3u`](All/Family.m3u) |
| 79 | Family Backups | 11 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 80 | Reality | 22 | [`Reality.m3u`](All/Reality.m3u) |
| 81 | Reality Backups | 47 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 82 | Africa | 21 | [`Africa.m3u`](All/Africa.m3u) |
| 83 | Au | 21 | [`Au.m3u`](All/Au.m3u) |
| 84 | Au Backups | 10 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 85 | Cataluña | 20 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 86 | CREATORS | 17 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 87 | CREATORS Backups | 4 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 88 | C. Valenciana | 15 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 89 | Crime | 14 | [`Crime.m3u`](All/Crime.m3u) |
| 90 | Crime Backups | 20 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 91 | Drama | 14 | [`Drama.m3u`](All/Drama.m3u) |
| 92 | Drama Backups | 15 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 93 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 94 | Nz | 12 | [`Nz.m3u`](All/Nz.m3u) |
| 95 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 96 | Weather Backups | 13 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 97 | Musicales | 11 | [`Musicales.m3u`](All/Musicales.m3u) |
| 98 | Indian Bangla | 10 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 99 | Indian Bangla Backups | 5 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 100 | Online TV | 10 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 101 | Sci-Fi | 10 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 102 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 103 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 104 | Int. América | 9 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 105 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 106 | UK | 8 | [`UK.m3u`](All/UK.m3u) |
| 107 | Galicia | 7 | [`Galicia.m3u`](All/Galicia.m3u) |
| 108 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 109 | Int. Europa | 7 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 110 | Int. Europa Backups | 3 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 111 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 112 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 113 | Int. Otros | 6 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 114 | País Vasco | 6 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 115 | C. de Madrid | 5 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 116 | Canarias | 5 | [`Canarias.m3u`](All/Canarias.m3u) |
| 117 | Westerns | 5 | [`Westerns.m3u`](All/Westerns.m3u) |
| 118 | Westerns Backups | 6 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 119 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 120 | Spanish Language | 4 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 121 | Spanish Language Backups | 3 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 122 | True Crime | 4 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 123 | True Crime Backups | 11 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 124 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 125 | Cantabria | 3 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 126 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 127 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 128 | Int. Asia | 3 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 129 | Relax | 3 | [`Relax.m3u`](All/Relax.m3u) |
| 130 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 131 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 132 | Animals & Nature Backups | 6 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 133 | Brisbane Backups | 3 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 134 | FEATURED Backups | 3 | [`FEATURED_Backups.m3u`](All/FEATURED_Backups.m3u) |
| 135 | HISTORY + DOCS Backups | 6 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 136 | Int. África Backups | 3 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 137 | Other | 424 | [`Other.m3u`](All/Other.m3u) |
| 138 | Other Backups | 74 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
