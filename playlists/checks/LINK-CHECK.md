# Deep link check

- **Run:** nightly deep link check (`20261202T021711Z-3351`)
- **Started:** 2026-12-02T02:17:11Z  |  **Finished:** 2026-12-02T02:23:31Z  |  **Duration:** 380.8s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 17286 from 34265 playlist entries in 182 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 32062 | 93.6% | answered with playable media |
| offline | 548 | 1.6% | confirmed dead - removed when patching |
| unreachable | 1118 | 3.3% | timeout or server error - kept, may recover |
| blocked | 537 | 1.6% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/PremiumTV.m3u` | 16788 | 15924 | 40 | 558 | 266 | 0 |
| `playlists/AE_Channels.m3u` | 191 | 188 | 1 | 1 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 12 | 11 | 1 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 168 | 159 | 3 | 2 | 4 | 0 |
| `playlists/countries/Armenia.m3u` | 7 | 5 | 1 | 1 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 170 | 111 | 11 | 48 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 198 | 196 | 1 | 1 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 13 | 11 | 0 | 2 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 21 | 20 | 1 | 0 | 0 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 33 | 28 | 3 | 2 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 38 | 37 | 1 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bermuda.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 72 | 69 | 3 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 10 | 9 | 1 | 0 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 188 | 181 | 3 | 3 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 68 | 66 | 1 | 1 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 26 | 19 | 7 | 0 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 14 | 12 | 2 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 491 | 340 | 8 | 69 | 74 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 205 | 185 | 10 | 10 | 0 | 0 |
| `playlists/countries/China.m3u` | 120 | 108 | 7 | 5 | 0 | 0 |
| `playlists/countries/Colombia.m3u` | 129 | 119 | 3 | 0 | 7 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 60 | 56 | 0 | 2 | 2 | 0 |
| `playlists/countries/Croatia.m3u` | 18 | 15 | 3 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 5 | 3 | 2 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 115 | 115 | 0 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 12 | 7 | 4 | 0 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 225 | 221 | 1 | 3 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 51 | 49 | 0 | 0 | 2 | 0 |
| `playlists/countries/Egypt.m3u` | 17 | 15 | 1 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 19 | 18 | 0 | 0 | 1 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Eritrea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 28 | 28 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 39 | 36 | 3 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 558 | 499 | 3 | 50 | 6 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 17 | 16 | 0 | 1 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 576 | 555 | 19 | 1 | 1 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 91 | 90 | 0 | 0 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 38 | 36 | 2 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 47 | 44 | 1 | 0 | 2 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 6 | 5 | 0 | 0 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 164 | 148 | 11 | 5 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1242 | 1199 | 27 | 13 | 3 | 0 |
| `playlists/countries/Indonesia.m3u` | 120 | 110 | 4 | 6 | 0 | 0 |
| `playlists/countries/International.m3u` | 1842 | 1732 | 33 | 61 | 16 | 0 |
| `playlists/countries/Iran.m3u` | 125 | 82 | 41 | 2 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 66 | 58 | 6 | 2 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 32 | 26 | 5 | 1 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 45 | 45 | 0 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 733 | 705 | 8 | 9 | 11 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 29 | 24 | 5 | 0 | 0 | 0 |
| `playlists/countries/Jordan.m3u` | 18 | 16 | 2 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 21 | 19 | 2 | 0 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 8 | 5 | 3 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 15 | 14 | 1 | 0 | 0 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 31 | 29 | 2 | 0 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 17 | 13 | 4 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mauritania.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 243 | 179 | 2 | 58 | 4 | 0 |
| `playlists/countries/Moldova.m3u` | 19 | 18 | 0 | 0 | 1 | 0 |
| `playlists/countries/Monaco.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Morocco.m3u` | 13 | 11 | 2 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 6 | 5 | 1 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 169 | 154 | 12 | 1 | 2 | 0 |
| `playlists/countries/New_Zealand.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 10 | 6 | 0 | 0 | 4 | 0 |
| `playlists/countries/Niger.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 18 | 18 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 17 | 16 | 1 | 0 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 42 | 41 | 0 | 1 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 54 | 48 | 6 | 0 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 174 | 169 | 3 | 2 | 0 | 0 |
| `playlists/countries/Philippines.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 215 | 209 | 0 | 6 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 76 | 62 | 13 | 1 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 32 | 29 | 0 | 1 | 2 | 0 |
| `playlists/countries/Qatar.m3u` | 40 | 39 | 1 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 216 | 214 | 2 | 0 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 430 | 359 | 26 | 38 | 7 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/San_Marino.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 62 | 54 | 7 | 1 | 0 | 0 |
| `playlists/countries/Senegal.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 34 | 30 | 4 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 37 | 29 | 4 | 4 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 54 | 54 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 17 | 17 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Korea.m3u` | 256 | 242 | 5 | 6 | 3 | 0 |
| `playlists/countries/Spain.m3u` | 497 | 401 | 26 | 51 | 19 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 274 | 274 | 0 | 0 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 222 | 219 | 0 | 0 | 3 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 17 | 16 | 0 | 1 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 82 | 80 | 1 | 1 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 180 | 165 | 14 | 0 | 1 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 654 | 565 | 10 | 67 | 12 | 0 |
| `playlists/countries/USA.m3u` | 3729 | 3559 | 81 | 15 | 74 | 0 |
| `playlists/countries/Uganda.m3u` | 17 | 17 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 106 | 104 | 2 | 0 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 51 | 47 | 4 | 0 | 0 | 0 |
| `playlists/countries/Uruguay.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 30 | 30 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 62 | 60 | 1 | 1 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 111 | 102 | 7 | 2 | 0 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **545** confirmed-dead links across **79** playlists (working ratio 93.6%).
  - `PremiumTV.m3u`: -40 (16788 -> 16748)
  - `AE_Channels.m3u`: -1 (191 -> 190)
  - `Afghanistan.m3u`: -1 (12 -> 11)
  - `Argentina.m3u`: -3 (168 -> 165)
  - `Armenia.m3u`: -1 (7 -> 6)
  - `Australia.m3u`: -11 (170 -> 159)
  - `Austria.m3u`: -1 (198 -> 197)
  - `Bangladesh.m3u`: -1 (21 -> 20)
  - `Belarus.m3u`: -3 (33 -> 30)
  - `Belgium.m3u`: -1 (38 -> 37)
  - `Benin.m3u`: -1 (8 -> 7)
  - `Bermuda.m3u`: -1 (1 -> 0)
  - `Bolivia.m3u`: -3 (72 -> 69)
  - `Bosnia_and_Herzegovina.m3u`: -1 (10 -> 9)
  - `Brazil.m3u`: -3 (188 -> 185)
  - `Bulgaria.m3u`: -1 (68 -> 67)
  - `Cambodia.m3u`: -7 (26 -> 19)
  - `Cameroon.m3u`: -2 (14 -> 12)
  - `Canada.m3u`: -8 (491 -> 483)
  - `Chile.m3u`: -10 (205 -> 195)
  - `China.m3u`: -7 (120 -> 113)
  - `Colombia.m3u`: -3 (129 -> 126)
  - `Croatia.m3u`: -3 (18 -> 15)
  - `Cuba.m3u`: -2 (5 -> 3)
  - `Denmark.m3u`: -4 (12 -> 8)
  - `Dominican_Republic.m3u`: -1 (225 -> 224)
  - `Egypt.m3u`: -1 (17 -> 16)
  - `Finland.m3u`: -3 (39 -> 36)
  - `France.m3u`: -3 (558 -> 555)
  - `Germany.m3u`: -19 (576 -> 557)
  - `Guatemala.m3u`: -2 (38 -> 36)
  - `Guinea.m3u`: -1 (4 -> 3)
  - `Honduras.m3u`: -1 (47 -> 46)
  - `Hungary.m3u`: -11 (164 -> 153)
  - `India.m3u`: -27 (1242 -> 1215)
  - `Indonesia.m3u`: -4 (120 -> 116)
  - `International.m3u`: -33 (1842 -> 1809)
  - `Iran.m3u`: -41 (125 -> 84)
  - `Iraq.m3u`: -6 (66 -> 60)
  - `Ireland.m3u`: -5 (32 -> 27)
  - `Italy.m3u`: -8 (733 -> 725)
  - `Japan.m3u`: -5 (29 -> 24)
  - `Jordan.m3u`: -2 (18 -> 16)
  - `Kazakhstan.m3u`: -2 (21 -> 19)
  - `Kuwait.m3u`: -1 (15 -> 14)
  - `Lebanon.m3u`: -2 (31 -> 29)
  - `Luxembourg.m3u`: -4 (17 -> 13)
  - `Macau.m3u`: -1 (3 -> 2)
  - `Mauritania.m3u`: -1 (1 -> 0)
  - `Mexico.m3u`: -2 (243 -> 241)
  - `Morocco.m3u`: -2 (13 -> 11)
  - `Nepal.m3u`: -1 (6 -> 5)
  - `Netherlands.m3u`: -12 (169 -> 157)
  - `Norway.m3u`: -1 (17 -> 16)
  - `Paraguay.m3u`: -6 (54 -> 48)
  - `Peru.m3u`: -3 (174 -> 171)
  - `Portugal.m3u`: -13 (76 -> 63)
  - `Qatar.m3u`: -1 (40 -> 39)
  - `Romania.m3u`: -2 (216 -> 214)
  - `Russia.m3u`: -26 (430 -> 404)
  - `San_Marino.m3u`: -2 (2 -> 0)
  - `Saudi_Arabia.m3u`: -7 (62 -> 55)
  - `Serbia.m3u`: -4 (34 -> 30)
  - `Singapore.m3u`: -4 (37 -> 33)
  - `Sint_Maarten.m3u`: -1 (5 -> 4)
  - `South_Korea.m3u`: -5 (256 -> 251)
  - `Spain.m3u`: -26 (497 -> 471)
  - `Sri_Lanka.m3u`: -1 (9 -> 8)
  - `Sudan.m3u`: -1 (3 -> 2)
  - `Tanzania.m3u`: -1 (4 -> 3)
  - `Thailand.m3u`: -1 (82 -> 81)
  - `Turkey.m3u`: -14 (180 -> 166)
  - `UK.m3u`: -10 (654 -> 644)
  - `USA.m3u`: -81 (3729 -> 3649)
  - `Ukraine.m3u`: -2 (106 -> 104)
  - `United_Arab_Emirates.m3u`: -4 (51 -> 47)
  - `Venezuela.m3u`: -1 (62 -> 61)
  - `Vietnam.m3u`: -7 (111 -> 104)
  - `Western_Sahara.m3u`: -1 (4 -> 3)
  - skipped `Kenya.m3u`: removing 3/8 entries exceeds --max-remove-ratio 35%

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `epg.provider.plex.tv` | 0 | 636 |
| `s7.merlive.am` | 0 | 72 |
| `120.76.248.139` | 0 | 56 |
| `l.cztvcloud.com` | 0 | 50 |
| `ncdn.telewebion.ir` | 31 | 0 |
| `jmp2.uk` | 14 | 16 |
| `biptv.s.gy` | 0 | 26 |
| `streaming-live.rtp.pt` | 16 | 0 |
| `64b16f23efbee.streamlock.net` | 0 | 14 |
| `origin.dpsgo.com` | 4 | 8 |
| `cloudfront44.lexanetwork.com:1344` | 9 | 2 |
| `wdrlokalzeit.akamaized.net` | 11 | 0 |
| `cdn4.skygo.mn` | 11 | 0 |
| `livestreaming.b67buv2.tweedekamer.nl` | 11 | 0 |
| `dethich.pw` | 10 | 0 |
| `mdc.ott.alticeusa.net` | 10 | 0 |
| `cdn.ntv.ru` | 9 | 0 |
| `121.149.218.55:9981` | 0 | 8 |
| `93.154.131.8:9981` | 0 | 8 |
| `cdn.pishow.tv` | 8 | 0 |
| `cdn-dvr.ntv.ru` | 8 | 0 |
| `cdn.global.elektamedia.com` | 0 | 8 |
| `2-fss-2.streamhoster.com` | 8 | 0 |
| `avr.host247.net` | 3 | 4 |
| `redirector.dps.live` | 1 | 6 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Antenna Sud Extra | playlist only, empty segment | `https://live-antennasud.cdn.netrw.it/antennasud/hls/ccr/extra/master.m3u8` |
| Dong Nai TV 3 (720p) | HTTP 404 | `https://dethich.pw/dongnai3/index.m3u8` |
| Fehervar TV (360p) | empty HLS playlist | `https://cloudfront44.lexanetwork.com:1344/freerelay/fehervartv.sdp/playlist.m3u8` |
| HTV1 | HTTP 404 | `https://dethich.pw/htv1/index.m3u8` |
| HTV2 | HTTP 404 | `https://dethich.pw/htv2/index.m3u8` |
| Crime 360 (Backup 7) | variant HTTP 403 | `https://live-manifest.production-public.tubi.io/live/520220a7-f8c9-488b-b311-0654a1d3c1b8/playlist.m3u8` |
| Shams TV (Afghanistan) (1080p) | playlist only, HTTP 404 | `https://fflive-darya-educationtv.b-cdn.net/master.m3u8` |
| Canal 2 de Ushuaia (1080p) | empty HLS playlist | `https://nd106.republicaservers.com:4433/hls/c6611/index.m3u8` |
| El Trece (Backup 1) | empty HLS playlist | `https://live-01-02-eltrece.vodgc.net/eltrecetv/index.m3u8` |
| TV Mana Argentina (576p) [Not 24/7] | variant HTTP 404 | `https://w2.manasat.com/tvmana-ar/smil:tvmana-ar.smil/playlist.m3u8` |
| Yerkir Media (1080p) | playlist only, HTTP 404 | `http://yerkirmedia.am/yerkirmedia/live.m3u8` |
| Expo Channel (360p) | variant HTTP dns lookup failed | `https://tvsnhlslivetest.akamaized.net/hls/live/2034711/EXPO-MSL4/master.m3u8` |
| 10 HD | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10-nsw.m3u8` |
| 10 Peach | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-nsw.m3u8` |
| 7flix | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7flix-syd.m3u8` |
| 7mate | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7mate-syd.m3u8` |
| Servus TV Ⓖ | variant HTTP 404 | `https://rbmn-live.akamaized.net/hls/live/2002825/geoSTVATweb/master.m3u8` |
| Ekushey TV (480p) | variant HTTP 400 | `https://ekusheyserver.com/etvlivesn.m3u8` |
| ОНТ Ⓢ | variant HTTP 404 | `https://ngtrk.dc.beltelecom.by/ngtrk/smil:ont.smil/playlist.m3u8` |
| Беларусь 5 Интернет (1080p) [Not 24/7] | variant HTTP 404 | `https://ngtrk.dc.beltelecom.by/ngtrk/smil:belarus5int.smil/playlist.m3u8` |
| Belros Ⓢ | playlist only, HTTP 404 | `https://live2.mediacdn.ru/sr1/tro/playlist.m3u8` |
| La Une (1080p) | HTTP 404 | `http://41.205.93.154/LA-UNE/index.m3u8` |
| Benin TV Junior (720p) | playlist only, HTTP 404 | `https://srtblive.streamakaci.tv/ortb/ortb2-multi/playlist_dvr.m3u8` |
| Channel 82 | variant HTTP 403 | `https://service.webvideocore.net/CL1olYogIrDWvwqiIKK7eBmnWbRkKKsu3nqabm9GlX02JOj3CDNXzodJMDEN2dk3/a_bq9clxfbupwg.m3u8` |
| RA Television (720p) | HTTP 404 | `https://183.giatvcdn.com/ssh101/ssh101/ratvbol/playlist.m3u8` |
