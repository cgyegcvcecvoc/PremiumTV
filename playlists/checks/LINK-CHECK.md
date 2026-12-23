# Deep link check

- **Run:** nightly deep link check (`20261223T131455Z-1288`)
- **Started:** 2026-12-23T13:14:55Z  |  **Finished:** 2026-12-23T13:21:21Z  |  **Duration:** 386.3s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 20426 from 38898 playlist entries in 182 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 31688 | 81.5% | answered with playable media |
| offline | 3461 | 8.9% | confirmed dead - removed when patching |
| unreachable | 2765 | 7.1% | timeout or server error - kept, may recover |
| blocked | 984 | 2.5% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/PremiumTV.m3u` | 20076 | 16368 | 1678 | 1537 | 493 | 0 |
| `playlists/AE_Channels.m3u` | 246 | 218 | 6 | 20 | 2 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 29 | 26 | 1 | 0 | 2 | 0 |
| `playlists/countries/Algeria.m3u` | 22 | 12 | 1 | 0 | 9 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 1 | 13 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 165 | 92 | 64 | 6 | 3 | 0 |
| `playlists/countries/Armenia.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 201 | 76 | 0 | 125 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 199 | 195 | 1 | 2 | 1 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 13 | 10 | 2 | 0 | 1 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 9 | 7 | 0 | 0 | 2 | 0 |
| `playlists/countries/Bangladesh.m3u` | 115 | 104 | 7 | 3 | 1 | 0 |
| `playlists/countries/Belarus.m3u` | 27 | 15 | 3 | 2 | 7 | 0 |
| `playlists/countries/Belgium.m3u` | 20 | 19 | 1 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 84 | 42 | 41 | 1 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 195 | 141 | 32 | 1 | 21 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 30 | 38 | 0 | 1 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 18 | 12 | 4 | 2 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 11 | 6 | 5 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 709 | 347 | 12 | 272 | 78 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 197 | 139 | 48 | 9 | 1 | 0 |
| `playlists/countries/China.m3u` | 117 | 70 | 40 | 4 | 3 | 0 |
| `playlists/countries/Colombia.m3u` | 139 | 69 | 64 | 0 | 6 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 60 | 27 | 32 | 0 | 1 | 0 |
| `playlists/countries/Croatia.m3u` | 15 | 8 | 6 | 1 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 9 | 0 | 1 | 4 | 0 |
| `playlists/countries/Czechia.m3u` | 118 | 109 | 9 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 11 | 6 | 4 | 0 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 230 | 130 | 91 | 9 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 70 | 36 | 34 | 0 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 37 | 24 | 2 | 0 | 11 | 0 |
| `playlists/countries/El_Salvador.m3u` | 23 | 13 | 10 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Eritrea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 29 | 21 | 8 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 44 | 43 | 1 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 651 | 481 | 13 | 123 | 34 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 0 | 0 | 1 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 535 | 528 | 4 | 1 | 2 | 0 |
| `playlists/countries/Ghana.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 94 | 45 | 49 | 0 | 0 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 35 | 8 | 27 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 6 | 5 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 58 | 37 | 19 | 0 | 2 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 7 | 4 | 0 | 2 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 125 | 94 | 29 | 2 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1589 | 1505 | 44 | 19 | 21 | 0 |
| `playlists/countries/Indonesia.m3u` | 115 | 85 | 21 | 9 | 0 | 0 |
| `playlists/countries/International.m3u` | 3193 | 2989 | 84 | 104 | 16 | 0 |
| `playlists/countries/Iran.m3u` | 87 | 81 | 2 | 0 | 4 | 0 |
| `playlists/countries/Iraq.m3u` | 62 | 59 | 2 | 1 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 27 | 17 | 7 | 3 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 91 | 88 | 3 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 751 | 643 | 65 | 7 | 36 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 5 | 1 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 19 | 18 | 0 | 1 | 0 | 0 |
| `playlists/countries/Jordan.m3u` | 19 | 18 | 0 | 0 | 1 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 13 | 10 | 2 | 1 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 10 | 7 | 3 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 10 | 7 | 1 | 0 | 2 | 0 |
| `playlists/countries/Kuwait.m3u` | 14 | 4 | 0 | 0 | 10 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 6 | 5 | 1 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 29 | 25 | 3 | 1 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 12 | 9 | 3 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 9 | 3 | 0 | 6 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 4 | 2 | 2 | 0 | 0 | 0 |
| `playlists/countries/Mauritania.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 316 | 115 | 51 | 149 | 1 | 0 |
| `playlists/countries/Moldova.m3u` | 22 | 18 | 4 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 3 | 0 | 6 | 0 | 0 |
| `playlists/countries/Morocco.m3u` | 19 | 16 | 3 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 5 | 1 | 8 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 150 | 141 | 6 | 2 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 11 | 10 | 1 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 5 | 3 | 2 | 0 | 0 | 0 |
| `playlists/countries/Niger.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 35 | 31 | 4 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 8 | 4 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 21 | 10 | 2 | 8 | 1 | 0 |
| `playlists/countries/Oman.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 75 | 33 | 41 | 0 | 1 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 13 | 9 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 17 | 8 | 9 | 0 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 35 | 18 | 16 | 1 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 166 | 122 | 43 | 1 | 0 | 0 |
| `playlists/countries/Philippines.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 149 | 121 | 16 | 2 | 10 | 0 |
| `playlists/countries/Portugal.m3u` | 68 | 65 | 3 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 29 | 21 | 7 | 1 | 0 | 0 |
| `playlists/countries/Qatar.m3u` | 95 | 45 | 4 | 0 | 46 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 2 | 1 | 0 | 1 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 211 | 156 | 51 | 2 | 2 | 0 |
| `playlists/countries/Russia.m3u` | 354 | 298 | 34 | 19 | 3 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 5 | 6 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 74 | 68 | 5 | 0 | 1 | 0 |
| `playlists/countries/Senegal.m3u` | 8 | 5 | 3 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 29 | 26 | 3 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 31 | 23 | 5 | 3 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 56 | 54 | 2 | 0 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 19 | 19 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Korea.m3u` | 230 | 218 | 11 | 1 | 0 | 0 |
| `playlists/countries/South_Sudan.m3u` | 1 | 0 | 0 | 0 | 1 | 0 |
| `playlists/countries/Spain.m3u` | 583 | 368 | 52 | 137 | 26 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 4 | 2 | 0 | 0 | 2 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 1 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 301 | 275 | 14 | 0 | 12 | 0 |
| `playlists/countries/Switzerland.m3u` | 224 | 222 | 1 | 0 | 1 | 0 |
| `playlists/countries/Syria.m3u` | 12 | 11 | 0 | 0 | 1 | 0 |
| `playlists/countries/Taiwan.m3u` | 14 | 12 | 1 | 1 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 0 | 3 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 81 | 74 | 6 | 1 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 10 | 5 | 0 | 0 | 5 | 0 |
| `playlists/countries/Turkey.m3u` | 177 | 160 | 11 | 2 | 4 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 650 | 525 | 28 | 71 | 26 | 0 |
| `playlists/countries/USA.m3u` | 2878 | 2558 | 253 | 30 | 37 | 0 |
| `playlists/countries/Uganda.m3u` | 17 | 12 | 5 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 106 | 68 | 26 | 11 | 1 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 77 | 50 | 8 | 0 | 19 | 0 |
| `playlists/countries/Uruguay.m3u` | 11 | 8 | 3 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 22 | 2 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 64 | 35 | 27 | 0 | 2 | 0 |
| `playlists/countries/Vietnam.m3u` | 95 | 51 | 12 | 32 | 0 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 7 | 3 | 0 | 0 | 4 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **2872** confirmed-dead links across **93** playlists (working ratio 81.5%).
  - `PremiumTV.m3u`: -1678 (20076 -> 18398)
  - `AE_Channels.m3u`: -6 (246 -> 240)
  - `Albania.m3u`: -1 (29 -> 28)
  - `Algeria.m3u`: -1 (22 -> 21)
  - `Aruba.m3u`: -1 (7 -> 6)
  - `Austria.m3u`: -1 (199 -> 198)
  - `Azerbaijan.m3u`: -2 (13 -> 11)
  - `Bangladesh.m3u`: -7 (115 -> 108)
  - `Belarus.m3u`: -3 (27 -> 24)
  - `Belgium.m3u`: -1 (20 -> 19)
  - `Benin.m3u`: -1 (9 -> 8)
  - `Bosnia_and_Herzegovina.m3u`: -1 (8 -> 7)
  - `Brazil.m3u`: -32 (195 -> 163)
  - `Cambodia.m3u`: -4 (18 -> 14)
  - `Canada.m3u`: -12 (709 -> 697)
  - `Caribbean_Netherlands.m3u`: -1 (4 -> 3)
  - `Chile.m3u`: -48 (197 -> 149)
  - `China.m3u`: -40 (117 -> 77)
  - `Cuba.m3u`: -2 (2 -> 0)
  - `Czechia.m3u`: -9 (118 -> 109)
  - `DR_Congo.m3u`: -1 (4 -> 3)
  - `Egypt.m3u`: -2 (37 -> 35)
  - `Estonia.m3u`: -8 (29 -> 21)
  - `Finland.m3u`: -1 (44 -> 43)
  - `France.m3u`: -13 (651 -> 638)
  - `Germany.m3u`: -4 (535 -> 531)
  - `Guadeloupe.m3u`: -1 (5 -> 4)
  - `Guinea.m3u`: -1 (6 -> 5)
  - `Haiti.m3u`: -1 (7 -> 6)
  - `Honduras.m3u`: -19 (58 -> 39)
  - `Hungary.m3u`: -29 (125 -> 96)
  - `India.m3u`: -44 (1589 -> 1545)
  - `Indonesia.m3u`: -21 (115 -> 94)
  - `International.m3u`: -84 (3193 -> 3109)
  - `Iran.m3u`: -2 (87 -> 85)
  - `Iraq.m3u`: -2 (62 -> 60)
  - `Ireland.m3u`: -7 (27 -> 20)
  - `Israel.m3u`: -3 (91 -> 88)
  - `Italy.m3u`: -65 (751 -> 686)
  - `Ivory_Coast.m3u`: -1 (7 -> 6)
  - `Jamaica.m3u`: -1 (6 -> 5)
  - `Kazakhstan.m3u`: -2 (13 -> 11)
  - `Kenya.m3u`: -3 (10 -> 7)
  - `Kosovo.m3u`: -1 (10 -> 9)
  - `Latvia.m3u`: -1 (6 -> 5)
  - `Lebanon.m3u`: -3 (29 -> 26)
  - `Lithuania.m3u`: -3 (12 -> 9)
  - `Malaysia.m3u`: -1 (7 -> 6)
  - `Martinique.m3u`: -2 (4 -> 2)
  - `Mauritania.m3u`: -1 (1 -> 0)
  - `Mexico.m3u`: -51 (316 -> 265)
  - `Moldova.m3u`: -4 (22 -> 18)
  - `Morocco.m3u`: -3 (19 -> 16)
  - `Myanmar.m3u`: -1 (14 -> 13)
  - `Netherlands.m3u`: -6 (150 -> 144)
  - `New_Zealand.m3u`: -1 (11 -> 10)
  - `Nicaragua.m3u`: -2 (5 -> 3)
  - `Nigeria.m3u`: -4 (35 -> 31)
  - `North_Macedonia.m3u`: -4 (12 -> 8)
  - `Norway.m3u`: -2 (21 -> 19)
  - `Peru.m3u`: -43 (166 -> 123)
  - `Poland.m3u`: -16 (149 -> 133)
  - `Portugal.m3u`: -3 (68 -> 65)
  - `Puerto_Rico.m3u`: -7 (29 -> 22)
  - `Qatar.m3u`: -4 (95 -> 91)
  - `Romania.m3u`: -51 (211 -> 160)
  - `Russia.m3u`: -34 (354 -> 320)
  - `Saint_Kitts_and_Nevis.m3u`: -2 (2 -> 0)
  - `Saudi_Arabia.m3u`: -5 (74 -> 69)
  - `Serbia.m3u`: -3 (29 -> 26)
  - `Singapore.m3u`: -5 (31 -> 26)
  - `Slovakia.m3u`: -2 (56 -> 54)
  - `Somalia.m3u`: -1 (5 -> 4)
  - `South_Korea.m3u`: -11 (230 -> 219)
  - `Spain.m3u`: -52 (583 -> 531)
  - `Sri_Lanka.m3u`: -1 (7 -> 6)
  - `Suriname.m3u`: -1 (2 -> 1)
  - `Sweden.m3u`: -14 (301 -> 287)
  - `Switzerland.m3u`: -1 (224 -> 223)
  - `Taiwan.m3u`: -1 (14 -> 13)
  - `Tajikistan.m3u`: -3 (3 -> 0)
  - `Thailand.m3u`: -6 (81 -> 75)
  - `Togo.m3u`: -1 (7 -> 6)
  - `Trinidad_and_Tobago.m3u`: -1 (7 -> 6)
  - `Turkey.m3u`: -11 (177 -> 166)
  - `UK.m3u`: -28 (650 -> 622)
  - `USA.m3u`: -253 (2878 -> 2626)
  - `Uganda.m3u`: -5 (17 -> 12)
  - `Ukraine.m3u`: -26 (106 -> 80)
  - `United_Arab_Emirates.m3u`: -8 (77 -> 69)
  - `Uruguay.m3u`: -3 (11 -> 8)
  - `Uzbekistan.m3u`: -2 (24 -> 22)
  - `Vietnam.m3u`: -12 (95 -> 83)
  - skipped `Arab_World.m3u`: removing 13/14 entries exceeds --max-remove-ratio 35%
  - skipped `Argentina.m3u`: removing 64/165 entries exceeds --max-remove-ratio 35%
  - skipped `Bolivia.m3u`: removing 41/84 entries exceeds --max-remove-ratio 35%
  - skipped `Bulgaria.m3u`: removing 38/69 entries exceeds --max-remove-ratio 35%
  - skipped `Cameroon.m3u`: removing 5/11 entries exceeds --max-remove-ratio 35%
  - skipped `Colombia.m3u`: removing 64/139 entries exceeds --max-remove-ratio 35%
  - skipped `Costa_Rica.m3u`: removing 32/60 entries exceeds --max-remove-ratio 35%
  - skipped `Croatia.m3u`: removing 6/15 entries exceeds --max-remove-ratio 35%
  - skipped `Denmark.m3u`: removing 4/11 entries exceeds --max-remove-ratio 35%
  - skipped `Dominican_Republic.m3u`: removing 91/230 entries exceeds --max-remove-ratio 35%
  - skipped `Ecuador.m3u`: removing 34/70 entries exceeds --max-remove-ratio 35%
  - skipped `El_Salvador.m3u`: removing 10/23 entries exceeds --max-remove-ratio 35%
  - skipped `Greece.m3u`: removing 49/94 entries exceeds --max-remove-ratio 35%
  - skipped `Guatemala.m3u`: removing 27/35 entries exceeds --max-remove-ratio 35%
  - skipped `Pakistan.m3u`: removing 41/75 entries exceeds --max-remove-ratio 35%
  - skipped `Palestine.m3u`: removing 9/22 entries exceeds --max-remove-ratio 35%
  - skipped `Panama.m3u`: removing 9/17 entries exceeds --max-remove-ratio 35%
  - skipped `Paraguay.m3u`: removing 16/35 entries exceeds --max-remove-ratio 35%
  - skipped `Rwanda.m3u`: removing 6/11 entries exceeds --max-remove-ratio 35%
  - skipped `Senegal.m3u`: removing 3/8 entries exceeds --max-remove-ratio 35%
  - skipped `Venezuela.m3u`: removing 27/64 entries exceeds --max-remove-ratio 35%

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `epg.provider.plex.tv` | 8 | 2244 |
| `213.91.179.28:8000` | 89 | 0 |
| `freem3u.xyz` | 0 | 87 |
| `line.iptvhunt.com:80` | 0 | 72 |
| `138.121.15.230:9002` | 59 | 0 |
| `186.33.57.100:8000` | 56 | 0 |
| `91.235.165.117:8001` | 47 | 0 |
| `190.181.61.93:8000` | 46 | 0 |
| `cloudvideo.servers10.com:8081` | 40 | 0 |
| `s.emisoras.tv:8081` | 40 | 0 |
| `team-tv.co:81` | 38 | 0 |
| `cloudfront44.lexanetwork.com:1344` | 38 | 0 |
| `fox.hostlagarto.com:8081` | 36 | 0 |
| `149.100.11.252:8000` | 30 | 0 |
| `eu1.servers10.com:8081` | 30 | 0 |
| `ss2.tvrdomi.com:1936` | 30 | 0 |
| `74.91.26.218:82` | 28 | 0 |
| `85.237.89.70:9590` | 28 | 0 |
| `217.209.209.118:9998` | 28 | 0 |
| `vodzong.mjunoon.tv:8087` | 26 | 0 |
| `38.75.136.137:98` | 24 | 0 |
| `jmp2.uk` | 9 | 15 |
| `online.godstands.tv:5443` | 24 | 0 |
| `45.171.64.30:6060` | 22 | 0 |
| `antm.dynu.net:14285` | 22 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| A Sports | connection refused | `http://103.86.132.58:9981/stream/channelid/1933780354?ticket=1198B81D92E3FA069F351C8229B1624EA7ABA139&profile=pass` |
| America Sports (1080p) | connection refused | `http://200.50.155.180:8010/play/a0h0d/index.m3u8` |
| Arryadia (720p) | connection refused | `http://149.100.11.252:8000/play/a065/index.m3u8` |
| AS3 Sport TV (1080p) | connection refused | `https://streamtv.as3sport.online:3394/hybrid/play.m3u8` |
| Azteca Deportes | connection refused | `http://38.59.135.250:8001/play/a0n9/index.m3u8` |
| A&E Latin America (1080p) | connection refused | `http://138.121.15.230:9002/A&E/index.m3u8` |
| A&E Latin America Brazil (720p) | connection refused | `http://79.127.238.228:14551` |
| History | connection refused | `http://213.91.179.28:8000/play/a0c1` |
| History 2 Latin America (1080p) | connection refused | `http://138.121.15.230:9002/HISTORY-2/index.m3u8` |
| History (576i) | connection refused | `http://91.235.165.117:8001/play/a08t/index.m3u8` |
| News 24 (392p) | connection refused | `http://tv.balkanweb.com:8081/news24/livestream/playlist.m3u8` |
| Amou Yazid TV (576p) | connection refused | `http://mkstream.servehttp.com:1940/AmouYazid/ay1/playlist.m3u8` |
| Abu Dhabi TV | connection refused | `http://149.100.11.252:8000/play/a00m/index.m3u8` |
| MBC | connection refused | `http://149.100.11.252:8000/play/a02a/index.m3u8` |
| MBC 3 | connection refused | `http://149.100.11.252:8000/play/a028/index.m3u8` |
| MBC 4 | connection refused | `http://149.100.11.252:8000/play/a027/index.m3u8` |
| MBC 5 | connection refused | `http://149.100.11.252:8000/play/a026/index.m3u8` |
| America Sports (1080p) | connection refused | `http://200.50.155.180:8010/play/a0h0d/index.m3u8` |
| TyC Sports USA | connection refused | `http://45.170.130.224:8000/play/a020/index.m3u8` |
| CNM Noticias (720p) | connection refused | `https://vivo.solumedia.com:19360/moreno953/moreno953.m3u8` |
| Disney Jr. Latin America (1080p) | connection refused | `http://190.14.10.19:16000/play/a02d/index.m3u8` |
| Disney Jr. Latin America North HD (1080p) | connection refused | `http://181.78.14.26:4000/play/a073/index.m3u8` |
| Wavez FM | connection refused | `https://media.streambrothers.com:1936/uszqnhpjpa/uszqnhpjpa/playlist.m3u8` |
| KIT-TV (720p) | connection refused | `https://everest.pa-hosting.de:3591/live/joseflive.m3u8` |
| EL TV (260p) [Not 24/7] | connection refused | `http://85.132.53.162:1935/live/eltv/playlist.m3u8` |
