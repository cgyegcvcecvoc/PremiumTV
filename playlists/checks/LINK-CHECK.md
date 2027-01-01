# Deep link check

- **Run:** manual deep check (`20270101T073946Z-3646`)
- **Started:** 2027-01-01T07:39:46Z  |  **Finished:** 2027-01-01T08:09:44Z  |  **Duration:** 1797.5s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 23493 from 47185 playlist entries in 180 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33251 | 70.5% | answered with playable media |
| offline | 144 | 0.3% | confirmed dead - removed when patching |
| unreachable | 13451 | 28.5% | timeout or server error - kept, may recover |
| blocked | 339 | 0.7% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Embed pages

Live-TV backup channels (`playlists/embed-channels.json`): fetched as pages, not streams - HTTP 200, a player/iframe in the page, and no framing refusal. Never patched: they are not in any playlist.

| Channel | Provider | Status | HTTP | Frameable | Reason |
|---|---|---|---:|---|---|
| CBS SPORTS NETWORK | livelive24 | embed-unreachable | 0 | no | dns lookup failed |
| NFL RedZone USA | livelive24 | embed-unreachable | 0 | no | dns lookup failed |
| NHL Network USA | livelive24 | embed-unreachable | 0 | no | dns lookup failed |
| Sky Sports Action | livelive24 | embed-unreachable | 0 | no | dns lookup failed |

- Embed totals: **0 working**, 0 offline, 4 unreachable, 0 blocked, 0 invalid (of 4 checked).

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/PremiumTV.m3u` | 23353 | 16503 | 33 | 6649 | 168 | 0 |
| `playlists/AE_Channels.m3u` | 341 | 205 | 0 | 135 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 159 | 154 | 3 | 0 | 2 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 546 | 211 | 6 | 329 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 200 | 51 | 0 | 149 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 99 | 65 | 3 | 0 | 31 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 21 | 12 | 0 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 28 | 25 | 3 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 73 | 73 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 328 | 192 | 3 | 132 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 68 | 60 | 0 | 8 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 18 | 15 | 0 | 3 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 930 | 490 | 1 | 431 | 8 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 202 | 187 | 7 | 8 | 0 | 0 |
| `playlists/countries/China.m3u` | 120 | 113 | 0 | 5 | 2 | 0 |
| `playlists/countries/Colombia.m3u` | 132 | 127 | 2 | 1 | 2 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 59 | 56 | 2 | 1 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 3 | 1 | 2 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 13 | 0 | 1 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 131 | 130 | 1 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 138 | 19 | 0 | 118 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 230 | 225 | 2 | 3 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 66 | 63 | 2 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 15 | 14 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 41 | 40 | 0 | 1 | 0 | 0 |
| `playlists/countries/France.m3u` | 687 | 419 | 2 | 266 | 0 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 572 | 224 | 0 | 348 | 0 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 104 | 103 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 36 | 36 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 10 | 9 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 59 | 58 | 1 | 0 | 0 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 10 | 7 | 0 | 3 | 0 | 0 |
| `playlists/countries/Hungary.m3u` | 119 | 117 | 1 | 1 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1577 | 1378 | 11 | 186 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 111 | 105 | 0 | 6 | 0 | 0 |
| `playlists/countries/International.m3u` | 3812 | 2805 | 20 | 986 | 1 | 0 |
| `playlists/countries/Iran.m3u` | 83 | 82 | 0 | 1 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 63 | 62 | 1 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 98 | 93 | 0 | 0 | 5 | 0 |
| `playlists/countries/Italy.m3u` | 735 | 541 | 1 | 177 | 16 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 20 | 19 | 0 | 0 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 12 | 11 | 0 | 1 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 29 | 29 | 0 | 0 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 7 | 6 | 0 | 0 | 1 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mauritania.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 525 | 254 | 0 | 271 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 5 | 1 | 0 | 3 | 0 |
| `playlists/countries/Morocco.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 151 | 149 | 0 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 35 | 35 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 94 | 23 | 0 | 71 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 7 | 4 | 0 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 85 | 84 | 1 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 47 | 46 | 0 | 1 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 173 | 166 | 5 | 1 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 14 | 13 | 0 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 135 | 131 | 0 | 4 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 72 | 70 | 2 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 31 | 28 | 0 | 0 | 3 | 0 |
| `playlists/countries/Qatar.m3u` | 45 | 45 | 0 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 220 | 211 | 1 | 8 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 363 | 344 | 1 | 17 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 64 | 62 | 0 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 31 | 30 | 0 | 0 | 1 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 55 | 53 | 1 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 24 | 21 | 0 | 1 | 2 | 0 |
| `playlists/countries/South_Korea.m3u` | 253 | 82 | 1 | 170 | 0 | 0 |
| `playlists/countries/Spain.m3u` | 634 | 386 | 0 | 247 | 1 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 354 | 49 | 0 | 305 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 54 | 0 | 169 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 90 | 82 | 1 | 7 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 172 | 167 | 3 | 2 | 0 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 952 | 489 | 0 | 458 | 5 | 0 |
| `playlists/countries/USA.m3u` | 5692 | 3868 | 10 | 1745 | 69 | 0 |
| `playlists/countries/Uganda.m3u` | 16 | 15 | 1 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 99 | 96 | 0 | 3 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 59 | 57 | 1 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 66 | 64 | 2 | 0 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 56 | 54 | 0 | 0 | 2 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **144** confirmed-dead links across **41** playlists (working ratio 70.5%).
  - `PremiumTV.m3u`: -33 (23353 -> 23320)
  - `Argentina.m3u`: -3 (159 -> 156)
  - `Armenia.m3u`: -1 (9 -> 8)
  - `Australia.m3u`: -6 (546 -> 540)
  - `Bangladesh.m3u`: -3 (99 -> 96)
  - `Belgium.m3u`: -3 (28 -> 25)
  - `Brazil.m3u`: -3 (328 -> 325)
  - `Burkina_Faso.m3u`: -1 (3 -> 2)
  - `Cameroon.m3u`: -1 (7 -> 6)
  - `Canada.m3u`: -1 (930 -> 929)
  - `Chile.m3u`: -7 (202 -> 195)
  - `Colombia.m3u`: -2 (132 -> 130)
  - `Costa_Rica.m3u`: -2 (59 -> 57)
  - `Cuba.m3u`: -2 (3 -> 1)
  - `Czechia.m3u`: -1 (131 -> 130)
  - `Dominican_Republic.m3u`: -2 (230 -> 228)
  - `Ecuador.m3u`: -2 (66 -> 64)
  - `France.m3u`: -2 (687 -> 685)
  - `Greece.m3u`: -1 (104 -> 103)
  - `Haiti.m3u`: -1 (7 -> 6)
  - `Honduras.m3u`: -1 (59 -> 58)
  - `Hungary.m3u`: -1 (119 -> 118)
  - `India.m3u`: -11 (1577 -> 1566)
  - `International.m3u`: -20 (3812 -> 3792)
  - `Iraq.m3u`: -1 (63 -> 62)
  - `Italy.m3u`: -1 (735 -> 734)
  - `Montenegro.m3u`: -1 (9 -> 8)
  - `Mozambique.m3u`: -1 (7 -> 6)
  - `Pakistan.m3u`: -1 (85 -> 84)
  - `Peru.m3u`: -5 (173 -> 168)
  - `Portugal.m3u`: -2 (72 -> 70)
  - `Romania.m3u`: -1 (220 -> 219)
  - `Russia.m3u`: -1 (363 -> 362)
  - `Slovakia.m3u`: -1 (55 -> 54)
  - `South_Korea.m3u`: -1 (253 -> 252)
  - `Thailand.m3u`: -1 (90 -> 89)
  - `Turkey.m3u`: -3 (172 -> 169)
  - `USA.m3u`: -10 (5692 -> 5683)
  - `Uganda.m3u`: -1 (16 -> 15)
  - `United_Arab_Emirates.m3u`: -1 (59 -> 58)
  - `Venezuela.m3u`: -2 (66 -> 64)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 0 | 9645 |
| `epg.provider.plex.tv` | 0 | 3312 |
| `l.cztvcloud.com` | 0 | 50 |
| `i.mjh.nz` | 30 | 10 |
| `121.149.218.55:9981` | 0 | 38 |
| `94.130.33.171:8089` | 0 | 38 |
| `159.196.84.125:9981` | 0 | 36 |
| `live.antenna-tv.com` | 0 | 24 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `shift03.isp.bg` | 0 | 18 |
| `rundle.tv` | 0 | 17 |
| `samitaorigin.tangotv.in` | 8 | 8 |
| `58.136.40.226:9981` | 0 | 14 |
| `64b16f23efbee.streamlock.net` | 0 | 14 |
| `cdn.vegasplus.us` | 0 | 12 |
| `redirector.rudo.video` | 2 | 6 |
| `138.201.201.47` | 0 | 8 |
| `origin.dpsgo.com` | 0 | 6 |
| `hzcm-live.media.hugd.com` | 0 | 6 |
| `ert-ucdn.broadpeak-aas.com` | 4 | 0 |
| `fms.premio.link` | 0 | 4 |
| `streamer.fibernet-tv.com` | 4 | 0 |
| `video.detik.com` | 0 | 4 |
| `359.tangi.st` | 0 | 4 |
| `204.15.194.229:5004` | 0 | 4 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| ERT Sports 4 | HTTP 404 | `https://ert-ucdn.broadpeak-aas.com/bpk-tv/ERTSports4/default/index.mpd` |
| Setanta Sports+ Georgia (1080p) | HTTP 404 | `http://85.117.61.84/setanta2/index.m3u8` |
| Food Network Latin America Brazil (720p) | playlist only, HTTP 404 | `https://cdn-6.nxplay.com.br/FOOD_NETWORK/index.m3u8` |
| OWN | playlist only, HTTP 403 | `https://streamer.fibernet-tv.com/OWN-1211/index.m3u8` |
| Tooncast Brazil (Backup 1) | empty HLS playlist | `https://cdn-1.netplaygo.com.br/TOONCAST/playlist.m3u8` |
| Bragado TV | HTTP 404 | `https://vivo.solumedia.com:19360/bragadato/bragadato.m3u8` |
| Canal 21 TV (1080p) | HTTP 404 | `https://iptv.ixfo.com.ar:30443/c21tv/hd/c21tv/playlist.m3u8` |
| Azahares Radiovisual Multimedia (720p) | HTTP 404 | `https://streamyes.alsolnet.com/azaharesfm/live/playlist.m3u8` |
| Yerkir Media (1080p) | playlist only, HTTP 404 | `http://www.yerkirmedia.am/yerkirmedia/live.m3u8` |
| Seven (Backup 5) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/seven-syd.m3u8` |
| You TV (Backup 1) | playlist only, HTTP 404 | `https://i.mjh.nz/.r/10-youtv.m3u8` |
| 10 Comedy (Backup 1) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-qld.m3u8` |
| 10 Comedy (Backup 3) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-vic.m3u8` |
| 10 Comedy (Backup 4) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-wa.m3u8` |
| Independent TV | empty response | `http://premiumtvs.space/live/YqXTywueEV/damp2purchase/423.ts` |
| Somoy TV | empty response | `https://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/422.ts` |
| Channel 9 (Backup 4) | HTTP 404 | `https://tvsen6.aynaott.com/kajlsd57jnzxyo/index.m3u8` |
| Bouke (504p) | HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/e1ccc6aa/index.m3u8` |
| Tele MB | HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/d14f1e64/index.m3u8` |
| Telesambre (504p) | HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/2f00284b/index.m3u8` |
| Rede TV! | connection refused | `http://190.83.85.68/rede_brasil/index.m3u8` |
| TV Gazeta (720p) | HTTP 404 | `http://186.219.52.187/gazeta/index.m3u8` |
| Jovem Pan News (720p) | HTTP 404 | `http://186.219.52.187/jp_news/index.m3u8` |
| Filinfo TV (720p) | HTTP 404 | `https://d3t1ss6x7vm1uz.cloudfront.net/hls/master.m3u8` |
| PLEX TV (720p) | HTTP 404 | `http://connectiktv.ddns.net:5000/plextv/@plextv/playlist.m3u8` |
