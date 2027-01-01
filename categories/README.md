# Category shelf

- **Shelf rebuilt:** 2027-01-01 17:08 UTC (2027-01-01 12:08 PM EST) — _6:23 AM recheck (catch-up +5h 13m)_
- **Sources:** [`playlists/PremiumTV.m3u`](../playlists/PremiumTV.m3u) for `All/`, [`playlists/live/USA.m3u`](../playlists/live/USA.m3u) for `USA.m3u` and `USA/`
- **Order:** Sports -> Lifestyle -> Fox Channels -> CBS -> NBC -> NBC Sports Channels -> Cartoons -> PBS -> Game Shows (each followed by its own Backups group), then the long tail by size, `Other` last — the published order from `scripts/categorize.py`.
- **One entry per channel:** a channel's spare feeds sit right after it in its `<category> Backups` group, best quality first.

Every file here is a slice of an already published playlist: same channels, same order, same group labels, same guide header. Nothing is re-classified, so loading the shelf can never show a channel the playlist does not have.

## USA

[`USA.m3u`](USA.m3u) — every one of the **5656** working US channels in one file, in category order. The per-category files below are the same list cut up.

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 151 | [`Sports.m3u`](USA/Sports.m3u) |
| 2 | Sports Backups | 177 | [`Sports_Backups.m3u`](USA/Sports_Backups.m3u) |
| 3 | Lifestyle | 178 | [`Lifestyle.m3u`](USA/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 178 | [`Lifestyle_Backups.m3u`](USA/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 47 | [`Fox_Channels.m3u`](USA/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 35 | [`Fox_Channels_Backups.m3u`](USA/Fox_Channels_Backups.m3u) |
| 7 | CBS | 46 | [`CBS.m3u`](USA/CBS.m3u) |
| 8 | CBS Backups | 62 | [`CBS_Backups.m3u`](USA/CBS_Backups.m3u) |
| 9 | NBC | 74 | [`NBC.m3u`](USA/NBC.m3u) |
| 10 | NBC Backups | 26 | [`NBC_Backups.m3u`](USA/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 4 | [`NBC_Sports_Channels.m3u`](USA/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](USA/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 91 | [`Cartoons.m3u`](USA/Cartoons.m3u) |
| 14 | Cartoons Backups | 51 | [`Cartoons_Backups.m3u`](USA/Cartoons_Backups.m3u) |
| 15 | PBS | 24 | [`PBS.m3u`](USA/PBS.m3u) |
| 16 | PBS Backups | 16 | [`PBS_Backups.m3u`](USA/PBS_Backups.m3u) |
| 17 | Game Shows | 15 | [`Game_Shows.m3u`](USA/Game_Shows.m3u) |
| 18 | Game Shows Backups | 53 | [`Game_Shows_Backups.m3u`](USA/Game_Shows_Backups.m3u) |
| 19 | United States | 1018 | [`United_States.m3u`](USA/United_States.m3u) |
| 20 | United States Backups | 565 | [`United_States_Backups.m3u`](USA/United_States_Backups.m3u) |
| 21 | Movies | 250 | [`Movies.m3u`](USA/Movies.m3u) |
| 22 | Movies Backups | 238 | [`Movies_Backups.m3u`](USA/Movies_Backups.m3u) |
| 23 | Entertainment | 162 | [`Entertainment.m3u`](USA/Entertainment.m3u) |
| 24 | Entertainment Backups | 158 | [`Entertainment_Backups.m3u`](USA/Entertainment_Backups.m3u) |
| 25 | News | 139 | [`News.m3u`](USA/News.m3u) |
| 26 | News Backups | 109 | [`News_Backups.m3u`](USA/News_Backups.m3u) |
| 27 | Music | 138 | [`Music.m3u`](USA/Music.m3u) |
| 28 | Music Backups | 82 | [`Music_Backups.m3u`](USA/Music_Backups.m3u) |
| 29 | Religious | 130 | [`Religious.m3u`](USA/Religious.m3u) |
| 30 | Religious Backups | 26 | [`Religious_Backups.m3u`](USA/Religious_Backups.m3u) |
| 31 | Series | 123 | [`Series.m3u`](USA/Series.m3u) |
| 32 | Series Backups | 189 | [`Series_Backups.m3u`](USA/Series_Backups.m3u) |
| 33 | Documentary | 118 | [`Documentary.m3u`](USA/Documentary.m3u) |
| 34 | Documentary Backups | 117 | [`Documentary_Backups.m3u`](USA/Documentary_Backups.m3u) |
| 35 | Kids | 88 | [`Kids.m3u`](USA/Kids.m3u) |
| 36 | Kids Backups | 83 | [`Kids_Backups.m3u`](USA/Kids_Backups.m3u) |
| 37 | Legislative | 72 | [`Legislative.m3u`](USA/Legislative.m3u) |
| 38 | A&E Networks | 66 | [`A_E_Networks.m3u`](USA/A_E_Networks.m3u) |
| 39 | A&E Networks Backups | 112 | [`A_E_Networks_Backups.m3u`](USA/A_E_Networks_Backups.m3u) |
| 40 | International | 38 | [`International.m3u`](USA/International.m3u) |
| 41 | International Backups | 49 | [`International_Backups.m3u`](USA/International_Backups.m3u) |
| 42 | Education | 35 | [`Education.m3u`](USA/Education.m3u) |
| 43 | Education Backups | 3 | [`Education_Backups.m3u`](USA/Education_Backups.m3u) |
| 44 | Comedy | 26 | [`Comedy.m3u`](USA/Comedy.m3u) |
| 45 | Comedy Backups | 45 | [`Comedy_Backups.m3u`](USA/Comedy_Backups.m3u) |
| 46 | Classic TV | 24 | [`Classic_TV.m3u`](USA/Classic_TV.m3u) |
| 47 | Classic TV Backups | 17 | [`Classic_TV_Backups.m3u`](USA/Classic_TV_Backups.m3u) |
| 48 | Business | 20 | [`Business.m3u`](USA/Business.m3u) |
| 49 | Business Backups | 25 | [`Business_Backups.m3u`](USA/Business_Backups.m3u) |
| 50 | Culture | 17 | [`Culture.m3u`](USA/Culture.m3u) |
| 51 | Family | 15 | [`Family.m3u`](USA/Family.m3u) |
| 52 | Family Backups | 12 | [`Family_Backups.m3u`](USA/Family_Backups.m3u) |
| 53 | Canada | 6 | [`Canada.m3u`](USA/Canada.m3u) |
| 54 | Canada Backups | 12 | [`Canada_Backups.m3u`](USA/Canada_Backups.m3u) |
| 55 | En Español | 6 | [`En_Espa_ol.m3u`](USA/En_Espa_ol.m3u) |
| 56 | En Español Backups | 14 | [`En_Espa_ol_Backups.m3u`](USA/En_Espa_ol_Backups.m3u) |
| 57 | Aria Web Channels | 5 | [`Aria_Web_Channels.m3u`](USA/Aria_Web_Channels.m3u) |
| 58 | Weather | 5 | [`Weather.m3u`](USA/Weather.m3u) |
| 59 | Weather Backups | 11 | [`Weather_Backups.m3u`](USA/Weather_Backups.m3u) |
| 60 | Other | 9 | [`Other.m3u`](USA/Other.m3u) |

Groups smaller than 3 channels keep no file of their own (they would be a one-link playlist) - they stay in `USA.m3u`, which always holds every US channel.

## All countries

One file per category for the whole library (US channels first inside a category, because that is the published order).

| # | Category | Channels | Playlist |
|---|---|---:|---|
| 1 | Sports | 765 | [`Sports.m3u`](All/Sports.m3u) |
| 2 | Sports Backups | 409 | [`Sports_Backups.m3u`](All/Sports_Backups.m3u) |
| 3 | Lifestyle | 692 | [`Lifestyle.m3u`](All/Lifestyle.m3u) |
| 4 | Lifestyle Backups | 339 | [`Lifestyle_Backups.m3u`](All/Lifestyle_Backups.m3u) |
| 5 | Fox Channels | 112 | [`Fox_Channels.m3u`](All/Fox_Channels.m3u) |
| 6 | Fox Channels Backups | 36 | [`Fox_Channels_Backups.m3u`](All/Fox_Channels_Backups.m3u) |
| 7 | CBS | 80 | [`CBS.m3u`](All/CBS.m3u) |
| 8 | CBS Backups | 64 | [`CBS_Backups.m3u`](All/CBS_Backups.m3u) |
| 9 | NBC | 153 | [`NBC.m3u`](All/NBC.m3u) |
| 10 | NBC Backups | 47 | [`NBC_Backups.m3u`](All/NBC_Backups.m3u) |
| 11 | NBC Sports Channels | 8 | [`NBC_Sports_Channels.m3u`](All/NBC_Sports_Channels.m3u) |
| 12 | NBC Sports Channels Backups | 5 | [`NBC_Sports_Channels_Backups.m3u`](All/NBC_Sports_Channels_Backups.m3u) |
| 13 | Cartoons | 268 | [`Cartoons.m3u`](All/Cartoons.m3u) |
| 14 | Cartoons Backups | 91 | [`Cartoons_Backups.m3u`](All/Cartoons_Backups.m3u) |
| 15 | PBS | 60 | [`PBS.m3u`](All/PBS.m3u) |
| 16 | PBS Backups | 39 | [`PBS_Backups.m3u`](All/PBS_Backups.m3u) |
| 17 | Game Shows | 49 | [`Game_Shows.m3u`](All/Game_Shows.m3u) |
| 18 | Game Shows Backups | 87 | [`Game_Shows_Backups.m3u`](All/Game_Shows_Backups.m3u) |
| 19 | International | 4000 | [`International.m3u`](All/International.m3u) |
| 20 | International Backups | 600 | [`International_Backups.m3u`](All/International_Backups.m3u) |
| 21 | News | 1236 | [`News.m3u`](All/News.m3u) |
| 22 | News Backups | 532 | [`News_Backups.m3u`](All/News_Backups.m3u) |
| 23 | Music | 1142 | [`Music.m3u`](All/Music.m3u) |
| 24 | Music Backups | 374 | [`Music_Backups.m3u`](All/Music_Backups.m3u) |
| 25 | Movies | 1053 | [`Movies.m3u`](All/Movies.m3u) |
| 26 | Movies Backups | 510 | [`Movies_Backups.m3u`](All/Movies_Backups.m3u) |
| 27 | United States | 1021 | [`United_States.m3u`](All/United_States.m3u) |
| 28 | United States Backups | 569 | [`United_States_Backups.m3u`](All/United_States_Backups.m3u) |
| 29 | Entertainment | 882 | [`Entertainment.m3u`](All/Entertainment.m3u) |
| 30 | Entertainment Backups | 386 | [`Entertainment_Backups.m3u`](All/Entertainment_Backups.m3u) |
| 31 | Religious | 675 | [`Religious.m3u`](All/Religious.m3u) |
| 32 | Religious Backups | 118 | [`Religious_Backups.m3u`](All/Religious_Backups.m3u) |
| 33 | Documentary | 450 | [`Documentary.m3u`](All/Documentary.m3u) |
| 34 | Documentary Backups | 244 | [`Documentary_Backups.m3u`](All/Documentary_Backups.m3u) |
| 35 | Canada | 353 | [`Canada.m3u`](All/Canada.m3u) |
| 36 | Canada Backups | 166 | [`Canada_Backups.m3u`](All/Canada_Backups.m3u) |
| 37 | Kids | 336 | [`Kids.m3u`](All/Kids.m3u) |
| 38 | Kids Backups | 137 | [`Kids_Backups.m3u`](All/Kids_Backups.m3u) |
| 39 | Europe | 320 | [`Europe.m3u`](All/Europe.m3u) |
| 40 | Europe Backups | 10 | [`Europe_Backups.m3u`](All/Europe_Backups.m3u) |
| 41 | United Kingdom | 275 | [`United_Kingdom.m3u`](All/United_Kingdom.m3u) |
| 42 | United Kingdom Backups | 121 | [`United_Kingdom_Backups.m3u`](All/United_Kingdom_Backups.m3u) |
| 43 | Asia | 258 | [`Asia.m3u`](All/Asia.m3u) |
| 44 | Asia Backups | 3 | [`Asia_Backups.m3u`](All/Asia_Backups.m3u) |
| 45 | Australia | 254 | [`Australia.m3u`](All/Australia.m3u) |
| 46 | Australia Backups | 116 | [`Australia_Backups.m3u`](All/Australia_Backups.m3u) |
| 47 | Series | 226 | [`Series.m3u`](All/Series.m3u) |
| 48 | Series Backups | 209 | [`Series_Backups.m3u`](All/Series_Backups.m3u) |
| 49 | South America | 173 | [`South_America.m3u`](All/South_America.m3u) |
| 50 | South America Backups | 3 | [`South_America_Backups.m3u`](All/South_America_Backups.m3u) |
| 51 | A&E Networks | 167 | [`A_E_Networks.m3u`](All/A_E_Networks.m3u) |
| 52 | A&E Networks Backups | 174 | [`A_E_Networks_Backups.m3u`](All/A_E_Networks_Backups.m3u) |
| 53 | Beachcam | 160 | [`Beachcam.m3u`](All/Beachcam.m3u) |
| 54 | India | 154 | [`India.m3u`](All/India.m3u) |
| 55 | India Backups | 48 | [`India_Backups.m3u`](All/India_Backups.m3u) |
| 56 | NZ | 132 | [`NZ.m3u`](All/NZ.m3u) |
| 57 | NZ Backups | 208 | [`NZ_Backups.m3u`](All/NZ_Backups.m3u) |
| 58 | Education | 123 | [`Education.m3u`](All/Education.m3u) |
| 59 | Education Backups | 15 | [`Education_Backups.m3u`](All/Education_Backups.m3u) |
| 60 | LᴏᴄᴀʟNᴏᴡ: More Cities | 121 | [`L_N_More_Cities.m3u`](All/L_N_More_Cities.m3u) |
| 61 | Culture | 117 | [`Culture.m3u`](All/Culture.m3u) |
| 62 | Culture Backups | 11 | [`Culture_Backups.m3u`](All/Culture_Backups.m3u) |
| 63 | North America | 112 | [`North_America.m3u`](All/North_America.m3u) |
| 64 | North America Backups | 3 | [`North_America_Backups.m3u`](All/North_America_Backups.m3u) |
| 65 | Comedy | 109 | [`Comedy.m3u`](All/Comedy.m3u) |
| 66 | Comedy Backups | 81 | [`Comedy_Backups.m3u`](All/Comedy_Backups.m3u) |
| 67 | Legislative | 109 | [`Legislative.m3u`](All/Legislative.m3u) |
| 68 | Legislative Backups | 4 | [`Legislative_Backups.m3u`](All/Legislative_Backups.m3u) |
| 69 | Business | 84 | [`Business.m3u`](All/Business.m3u) |
| 70 | Business Backups | 68 | [`Business_Backups.m3u`](All/Business_Backups.m3u) |
| 71 | Classic TV | 54 | [`Classic_TV.m3u`](All/Classic_TV.m3u) |
| 72 | Classic TV Backups | 32 | [`Classic_TV_Backups.m3u`](All/Classic_TV_Backups.m3u) |
| 73 | BE | 41 | [`BE.m3u`](All/BE.m3u) |
| 74 | BE Backups | 108 | [`BE_Backups.m3u`](All/BE_Backups.m3u) |
| 75 | Andalucía | 39 | [`Andaluc_a.m3u`](All/Andaluc_a.m3u) |
| 76 | Andalucía Backups | 4 | [`Andaluc_a_Backups.m3u`](All/Andaluc_a_Backups.m3u) |
| 77 | Au | 37 | [`Au.m3u`](All/Au.m3u) |
| 78 | Au Backups | 11 | [`Au_Backups.m3u`](All/Au_Backups.m3u) |
| 79 | Backup | 36 | [`Backup.m3u`](All/Backup.m3u) |
| 80 | Backup Backups | 45 | [`Backup_Backups.m3u`](All/Backup_Backups.m3u) |
| 81 | En Español | 33 | [`En_Espa_ol.m3u`](All/En_Espa_ol.m3u) |
| 82 | En Español Backups | 20 | [`En_Espa_ol_Backups.m3u`](All/En_Espa_ol_Backups.m3u) |
| 83 | Local TV | 33 | [`Local_TV.m3u`](All/Local_TV.m3u) |
| 84 | Local TV Backups | 5 | [`Local_TV_Backups.m3u`](All/Local_TV_Backups.m3u) |
| 85 | AE | 29 | [`AE.m3u`](All/AE.m3u) |
| 86 | AE Backups | 60 | [`AE_Backups.m3u`](All/AE_Backups.m3u) |
| 87 | Family | 29 | [`Family.m3u`](All/Family.m3u) |
| 88 | Family Backups | 12 | [`Family_Backups.m3u`](All/Family_Backups.m3u) |
| 89 | NL | 29 | [`NL.m3u`](All/NL.m3u) |
| 90 | NL Backups | 14 | [`NL_Backups.m3u`](All/NL_Backups.m3u) |
| 91 | Africa | 22 | [`Africa.m3u`](All/Africa.m3u) |
| 92 | Cataluña | 21 | [`Catalu_a.m3u`](All/Catalu_a.m3u) |
| 93 | FI | 20 | [`FI.m3u`](All/FI.m3u) |
| 94 | FI Backups | 14 | [`FI_Backups.m3u`](All/FI_Backups.m3u) |
| 95 | Reality | 19 | [`Reality.m3u`](All/Reality.m3u) |
| 96 | Reality Backups | 52 | [`Reality_Backups.m3u`](All/Reality_Backups.m3u) |
| 97 | C. Valenciana | 16 | [`C_Valenciana.m3u`](All/C_Valenciana.m3u) |
| 98 | Drama | 16 | [`Drama.m3u`](All/Drama.m3u) |
| 99 | Drama Backups | 18 | [`Drama_Backups.m3u`](All/Drama_Backups.m3u) |
| 100 | Musicales | 15 | [`Musicales.m3u`](All/Musicales.m3u) |
| 101 | Musicales Backups | 8 | [`Musicales_Backups.m3u`](All/Musicales_Backups.m3u) |
| 102 | Int. América | 14 | [`Int_Am_rica.m3u`](All/Int_Am_rica.m3u) |
| 103 | Int. América Backups | 3 | [`Int_Am_rica_Backups.m3u`](All/Int_Am_rica_Backups.m3u) |
| 104 | UK | 14 | [`UK.m3u`](All/UK.m3u) |
| 105 | Crime | 13 | [`Crime.m3u`](All/Crime.m3u) |
| 106 | Crime Backups | 16 | [`Crime_Backups.m3u`](All/Crime_Backups.m3u) |
| 107 | Online TV | 13 | [`Online_TV.m3u`](All/Online_TV.m3u) |
| 108 | Aria Web Channels | 12 | [`Aria_Web_Channels.m3u`](All/Aria_Web_Channels.m3u) |
| 109 | Weather | 12 | [`Weather.m3u`](All/Weather.m3u) |
| 110 | Weather Backups | 12 | [`Weather_Backups.m3u`](All/Weather_Backups.m3u) |
| 111 | Indian Bangla | 11 | [`Indian_Bangla.m3u`](All/Indian_Bangla.m3u) |
| 112 | Indian Bangla Backups | 4 | [`Indian_Bangla_Backups.m3u`](All/Indian_Bangla_Backups.m3u) |
| 113 | Nz | 11 | [`Nz.m3u`](All/Nz.m3u) |
| 114 | Canarias | 10 | [`Canarias.m3u`](All/Canarias.m3u) |
| 115 | Eventuales | 10 | [`Eventuales.m3u`](All/Eventuales.m3u) |
| 116 | Eventuales Backups | 16 | [`Eventuales_Backups.m3u`](All/Eventuales_Backups.m3u) |
| 117 | Int. Europa | 10 | [`Int_Europa.m3u`](All/Int_Europa.m3u) |
| 118 | Int. Europa Backups | 4 | [`Int_Europa_Backups.m3u`](All/Int_Europa_Backups.m3u) |
| 119 | DLTV | 9 | [`DLTV.m3u`](All/DLTV.m3u) |
| 120 | Galicia | 9 | [`Galicia.m3u`](All/Galicia.m3u) |
| 121 | Galicia Backups | 4 | [`Galicia_Backups.m3u`](All/Galicia_Backups.m3u) |
| 122 | IE | 9 | [`IE.m3u`](All/IE.m3u) |
| 123 | IE Backups | 8 | [`IE_Backups.m3u`](All/IE_Backups.m3u) |
| 124 | Sci-Fi | 9 | [`Sci_Fi.m3u`](All/Sci_Fi.m3u) |
| 125 | Sci-Fi Backups | 7 | [`Sci_Fi_Backups.m3u`](All/Sci_Fi_Backups.m3u) |
| 126 | Review | 8 | [`Review.m3u`](All/Review.m3u) |
| 127 | Review Backups | 5 | [`Review_Backups.m3u`](All/Review_Backups.m3u) |
| 128 | Int. Otros | 7 | [`Int_Otros.m3u`](All/Int_Otros.m3u) |
| 129 | Religiosos | 7 | [`Religiosos.m3u`](All/Religiosos.m3u) |
| 130 | Brisbane | 6 | [`Brisbane.m3u`](All/Brisbane.m3u) |
| 131 | Brisbane Backups | 3 | [`Brisbane_Backups.m3u`](All/Brisbane_Backups.m3u) |
| 132 | C. de Madrid | 6 | [`C_de_Madrid.m3u`](All/C_de_Madrid.m3u) |
| 133 | Infantiles | 6 | [`Infantiles.m3u`](All/Infantiles.m3u) |
| 134 | Pakistani | 6 | [`Pakistani.m3u`](All/Pakistani.m3u) |
| 135 | Rádios | 6 | [`R_dios.m3u`](All/R_dios.m3u) |
| 136 | CREATORS | 5 | [`CREATORS.m3u`](All/CREATORS.m3u) |
| 137 | CREATORS Backups | 3 | [`CREATORS_Backups.m3u`](All/CREATORS_Backups.m3u) |
| 138 | Int. Asia | 5 | [`Int_Asia.m3u`](All/Int_Asia.m3u) |
| 139 | País Vasco | 5 | [`Pa_s_Vasco.m3u`](All/Pa_s_Vasco.m3u) |
| 140 | PH | 5 | [`PH.m3u`](All/PH.m3u) |
| 141 | PH Backups | 9 | [`PH_Backups.m3u`](All/PH_Backups.m3u) |
| 142 | PT | 5 | [`PT.m3u`](All/PT.m3u) |
| 143 | True Crime | 5 | [`True_Crime.m3u`](All/True_Crime.m3u) |
| 144 | True Crime Backups | 16 | [`True_Crime_Backups.m3u`](All/True_Crime_Backups.m3u) |
| 145 | Aria Fast | 4 | [`Aria_Fast.m3u`](All/Aria_Fast.m3u) |
| 146 | Cantabria | 4 | [`Cantabria.m3u`](All/Cantabria.m3u) |
| 147 | LU | 4 | [`LU.m3u`](All/LU.m3u) |
| 148 | Relax | 4 | [`Relax.m3u`](All/Relax.m3u) |
| 149 | SA | 4 | [`SA.m3u`](All/SA.m3u) |
| 150 | Season's Greetings | 4 | [`Season_s_Greetings.m3u`](All/Season_s_Greetings.m3u) |
| 151 | Westerns | 4 | [`Westerns.m3u`](All/Westerns.m3u) |
| 152 | Westerns Backups | 3 | [`Westerns_Backups.m3u`](All/Westerns_Backups.m3u) |
| 153 | 100 ou Mais | 3 | [`100_ou_Mais.m3u`](All/100_ou_Mais.m3u) |
| 154 | Animals & Nature | 3 | [`Animals_Nature.m3u`](All/Animals_Nature.m3u) |
| 155 | Animals & Nature Backups | 5 | [`Animals_Nature_Backups.m3u`](All/Animals_Nature_Backups.m3u) |
| 156 | Castilla-La Mancha | 3 | [`Castilla_La_Mancha.m3u`](All/Castilla_La_Mancha.m3u) |
| 157 | Extremadura | 3 | [`Extremadura.m3u`](All/Extremadura.m3u) |
| 158 | Melbourne | 3 | [`Melbourne.m3u`](All/Melbourne.m3u) |
| 159 | New | 3 | [`New.m3u`](All/New.m3u) |
| 160 | New Backups | 4 | [`New_Backups.m3u`](All/New_Backups.m3u) |
| 161 | R. de Murcia | 3 | [`R_de_Murcia.m3u`](All/R_de_Murcia.m3u) |
| 162 | Romance | 3 | [`Romance.m3u`](All/Romance.m3u) |
| 163 | Spanish Language | 3 | [`Spanish_Language.m3u`](All/Spanish_Language.m3u) |
| 164 | Spanish Language Backups | 4 | [`Spanish_Language_Backups.m3u`](All/Spanish_Language_Backups.m3u) |
| 165 | Sydney | 3 | [`Sydney.m3u`](All/Sydney.m3u) |
| 166 | Castilla y León Backups | 3 | [`Castilla_y_Le_n_Backups.m3u`](All/Castilla_y_Le_n_Backups.m3u) |
| 167 | Educational Backups | 3 | [`Educational_Backups.m3u`](All/Educational_Backups.m3u) |
| 168 | HISTORY + DOCS Backups | 10 | [`HISTORY_DOCS_Backups.m3u`](All/HISTORY_DOCS_Backups.m3u) |
| 169 | Int. África Backups | 4 | [`Int_frica_Backups.m3u`](All/Int_frica_Backups.m3u) |
| 170 | Other | 378 | [`Other.m3u`](All/Other.m3u) |
| 171 | Other Backups | 68 | [`Other_Backups.m3u`](All/Other_Backups.m3u) |

Groups smaller than 3 channels keep no file of their own; they stay in `playlists/PremiumTV.m3u`.

## Load it

```text
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA.m3u          # every US channel, by category
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/USA/Sports.m3u   # just the US sports channels
https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main/categories/All/Sports.m3u  # every sports channel in the library
```

## Keeping it in order

Rebuilt by `scripts/build_categories.py` after every scrape, deep check and quick update; a file is only rewritten when its channel list actually changed. `scripts/verify_playlists.py --require-shelf` re-plans the shelf from the published playlists and fails the run when a committed file is stale, so this directory can not drift away from the playlists it mirrors.
