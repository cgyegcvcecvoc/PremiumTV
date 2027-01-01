# Deep link check

- **Run:** manual deep check (run-deep-check.txt) (`20270101T051704Z-3832`)
- **Started:** 2027-01-01T05:17:04Z  |  **Finished:** 2027-01-01T05:47:47Z  |  **Duration:** 1843.3s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 24086 from 47916 playlist entries in 182 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 32618 | 68.1% | answered with playable media |
| offline | 670 | 1.4% | confirmed dead - removed when patching |
| unreachable | 14238 | 29.7% | timeout or server error - kept, may recover |
| blocked | 390 | 0.8% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23489 | 16179 | 75 | 7041 | 194 | 0 |
| `playlists/AE_Channels.m3u` | 343 | 226 | 2 | 114 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 3 | 0 | 0 | 1 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 166 | 157 | 7 | 1 | 1 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 576 | 175 | 30 | 371 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 202 | 50 | 2 | 150 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 100 | 68 | 1 | 0 | 31 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 22 | 12 | 1 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 28 | 28 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 8 | 6 | 1 | 1 | 0 | 0 |
| `playlists/countries/Bermuda.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 80 | 73 | 7 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 10 | 7 | 2 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 331 | 194 | 3 | 134 | 0 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 68 | 1 | 0 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 3 | 2 | 0 | 1 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 23 | 15 | 5 | 3 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 11 | 7 | 4 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 932 | 401 | 2 | 521 | 8 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 205 | 195 | 3 | 7 | 0 | 0 |
| `playlists/countries/China.m3u` | 128 | 113 | 8 | 6 | 1 | 0 |
| `playlists/countries/Colombia.m3u` | 134 | 127 | 2 | 1 | 4 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 60 | 59 | 1 | 0 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 17 | 14 | 3 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 131 | 131 | 0 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 143 | 19 | 5 | 118 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 238 | 226 | 8 | 4 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 68 | 65 | 2 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 16 | 14 | 1 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 25 | 24 | 1 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 43 | 40 | 2 | 1 | 0 | 0 |
| `playlists/countries/France.m3u` | 690 | 373 | 3 | 299 | 15 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 594 | 220 | 22 | 351 | 1 | 0 |
| `playlists/countries/Ghana.m3u` | 10 | 9 | 1 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 105 | 103 | 1 | 0 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 38 | 36 | 2 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 10 | 9 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 60 | 59 | 1 | 0 | 0 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 10 | 7 | 0 | 3 | 0 | 0 |
| `playlists/countries/Hungary.m3u` | 130 | 118 | 11 | 1 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1603 | 1347 | 26 | 228 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 116 | 104 | 5 | 7 | 0 | 0 |
| `playlists/countries/International.m3u` | 3892 | 2730 | 80 | 1081 | 1 | 0 |
| `playlists/countries/Iran.m3u` | 121 | 82 | 38 | 1 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 68 | 63 | 5 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 39 | 33 | 6 | 0 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 98 | 93 | 0 | 0 | 5 | 0 |
| `playlists/countries/Italy.m3u` | 750 | 544 | 15 | 175 | 16 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 26 | 19 | 6 | 0 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 18 | 16 | 2 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 17 | 11 | 5 | 1 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 13 | 12 | 1 | 0 | 0 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 31 | 28 | 2 | 1 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 17 | 13 | 4 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mauritania.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 531 | 216 | 6 | 309 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 6 | 0 | 0 | 3 | 0 |
| `playlists/countries/Morocco.m3u` | 14 | 11 | 3 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 12 | 0 | 2 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 9 | 7 | 2 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 162 | 149 | 11 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 37 | 35 | 2 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 95 | 23 | 1 | 71 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 8 | 4 | 1 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 87 | 84 | 2 | 1 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 49 | 46 | 2 | 1 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 181 | 171 | 8 | 1 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 14 | 13 | 0 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 135 | 130 | 0 | 4 | 1 | 0 |
| `playlists/countries/Portugal.m3u` | 79 | 72 | 7 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 33 | 28 | 2 | 0 | 3 | 0 |
| `playlists/countries/Qatar.m3u` | 46 | 45 | 1 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 226 | 216 | 6 | 4 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 387 | 352 | 24 | 10 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/San_Marino.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 69 | 62 | 5 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 34 | 33 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 32 | 30 | 1 | 0 | 1 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 56 | 54 | 1 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 24 | 21 | 0 | 0 | 3 | 0 |
| `playlists/countries/South_Korea.m3u` | 260 | 91 | 7 | 160 | 2 | 0 |
| `playlists/countries/Spain.m3u` | 656 | 351 | 22 | 281 | 2 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 9 | 5 | 2 | 2 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 354 | 47 | 0 | 307 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 52 | 0 | 171 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 92 | 83 | 2 | 7 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 191 | 167 | 19 | 3 | 2 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 968 | 519 | 16 | 424 | 9 | 0 |
| `playlists/countries/USA.m3u` | 5770 | 3790 | 78 | 1835 | 67 | 0 |
| `playlists/countries/Uganda.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 101 | 96 | 2 | 3 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 63 | 58 | 4 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 69 | 65 | 3 | 0 | 1 | 0 |
| `playlists/countries/Vietnam.m3u` | 62 | 55 | 6 | 0 | 1 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **666** confirmed-dead links across **82** playlists (working ratio 68.1%).
  - `PremiumTV.m3u`: -75 (23489 -> 23414)
  - `AE_Channels.m3u`: -2 (343 -> 341)
  - `Argentina.m3u`: -7 (166 -> 159)
  - `Australia.m3u`: -30 (576 -> 546)
  - `Austria.m3u`: -2 (202 -> 200)
  - `Bangladesh.m3u`: -1 (100 -> 99)
  - `Belarus.m3u`: -1 (22 -> 21)
  - `Benin.m3u`: -1 (8 -> 7)
  - `Bermuda.m3u`: -1 (1 -> 0)
  - `Bolivia.m3u`: -7 (80 -> 73)
  - `Bosnia_and_Herzegovina.m3u`: -2 (10 -> 8)
  - `Brazil.m3u`: -3 (331 -> 328)
  - `Bulgaria.m3u`: -1 (69 -> 68)
  - `Burundi.m3u`: -1 (3 -> 2)
  - `Cambodia.m3u`: -5 (23 -> 18)
  - `Canada.m3u`: -2 (932 -> 930)
  - `Chile.m3u`: -3 (205 -> 202)
  - `China.m3u`: -8 (128 -> 120)
  - `Colombia.m3u`: -2 (134 -> 132)
  - `Costa_Rica.m3u`: -1 (60 -> 59)
  - `Croatia.m3u`: -3 (17 -> 14)
  - `Cuba.m3u`: -1 (4 -> 3)
  - `Denmark.m3u`: -5 (143 -> 138)
  - `Dominican_Republic.m3u`: -8 (238 -> 230)
  - `Ecuador.m3u`: -2 (68 -> 66)
  - `Egypt.m3u`: -1 (16 -> 15)
  - `El_Salvador.m3u`: -1 (25 -> 24)
  - `Finland.m3u`: -2 (43 -> 41)
  - `France.m3u`: -3 (690 -> 687)
  - `Germany.m3u`: -22 (594 -> 572)
  - `Ghana.m3u`: -1 (10 -> 9)
  - `Greece.m3u`: -1 (105 -> 104)
  - `Guatemala.m3u`: -2 (38 -> 36)
  - `Honduras.m3u`: -1 (60 -> 59)
  - `Hungary.m3u`: -11 (130 -> 119)
  - `India.m3u`: -26 (1603 -> 1577)
  - `Indonesia.m3u`: -5 (116 -> 111)
  - `International.m3u`: -80 (3892 -> 3812)
  - `Iran.m3u`: -38 (121 -> 83)
  - `Iraq.m3u`: -5 (68 -> 63)
  - `Ireland.m3u`: -6 (39 -> 33)
  - `Italy.m3u`: -15 (750 -> 735)
  - `Japan.m3u`: -6 (26 -> 20)
  - `Jordan.m3u`: -2 (18 -> 16)
  - `Kazakhstan.m3u`: -5 (17 -> 12)
  - `Kuwait.m3u`: -1 (13 -> 12)
  - `Lebanon.m3u`: -2 (31 -> 29)
  - `Luxembourg.m3u`: -4 (17 -> 13)
  - `Macau.m3u`: -1 (3 -> 2)
  - `Mexico.m3u`: -6 (531 -> 525)
  - `Morocco.m3u`: -3 (14 -> 11)
  - `Nepal.m3u`: -2 (9 -> 7)
  - `Netherlands.m3u`: -11 (162 -> 151)
  - `Nigeria.m3u`: -2 (37 -> 35)
  - `Norway.m3u`: -1 (95 -> 94)
  - `Oman.m3u`: -1 (8 -> 7)
  - `Pakistan.m3u`: -2 (87 -> 85)
  - `Paraguay.m3u`: -2 (49 -> 47)
  - `Peru.m3u`: -8 (181 -> 173)
  - `Portugal.m3u`: -7 (79 -> 72)
  - `Puerto_Rico.m3u`: -2 (33 -> 31)
  - `Qatar.m3u`: -1 (46 -> 45)
  - `Romania.m3u`: -6 (226 -> 220)
  - `Russia.m3u`: -24 (387 -> 363)
  - `San_Marino.m3u`: -2 (2 -> 0)
  - `Saudi_Arabia.m3u`: -5 (69 -> 64)
  - `Serbia.m3u`: -1 (34 -> 33)
  - `Singapore.m3u`: -1 (32 -> 31)
  - `Slovakia.m3u`: -1 (56 -> 55)
  - `South_Korea.m3u`: -7 (260 -> 253)
  - `Spain.m3u`: -22 (656 -> 634)
  - `Sri_Lanka.m3u`: -2 (9 -> 7)
  - `Sudan.m3u`: -1 (3 -> 2)
  - `Thailand.m3u`: -2 (92 -> 90)
  - `Turkey.m3u`: -19 (191 -> 172)
  - `UK.m3u`: -16 (968 -> 952)
  - `USA.m3u`: -78 (5770 -> 5693)
  - `Ukraine.m3u`: -2 (101 -> 99)
  - `United_Arab_Emirates.m3u`: -4 (63 -> 59)
  - `Venezuela.m3u`: -3 (69 -> 66)
  - `Vietnam.m3u`: -6 (62 -> 56)
  - `Western_Sahara.m3u`: -1 (4 -> 3)
  - skipped `Cameroon.m3u`: removing 4/11 entries exceeds --max-remove-ratio 35%

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 0 | 9801 |
| `epg.provider.plex.tv` | 0 | 3933 |
| `i.mjh.nz` | 97 | 33 |
| `mumbai-edge.smartplaytv.in` | 0 | 86 |
| `94.130.33.171:8089` | 0 | 38 |
| `159.196.84.125:9981` | 0 | 36 |
| `ncdn.telewebion.ir` | 32 | 0 |
| `streaming-live.rtp.pt` | 20 | 0 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `121.149.218.55:9981` | 0 | 14 |
| `58.136.40.226:9981` | 0 | 14 |
| `live.antenna-tv.com` | 0 | 14 |
| `chatgpt.hereisman.net` | 13 | 0 |
| `cdn4.skygo.mn` | 13 | 0 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `wdrlokalzeit.akamaized.net` | 11 | 0 |
| `raw.githubusercontent.com` | 10 | 0 |
| `s12host1.localnow.api.cms.amdvids.com` | 0 | 10 |
| `livestreaming.b67buv2.tweedekamer.nl` | 10 | 0 |
| `cloudfront44.lexanetwork.com:1344` | 7 | 2 |
| `138.201.201.47` | 0 | 8 |
| `server.playontv.in` | 0 | 8 |
| `s12host3.localnow.api.cms.amdvids.com` | 0 | 8 |
| `2-fss-2.streamhoster.com` | 8 | 0 |
| `200.115.120.1:8000` | 7 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| ERT Sports 3 | HTTP 404 | `https://ert-ucdn.broadpeak-aas.com/bpk-tv/ERTSports3/default/index.mpd` |
| [NBA Basketball] Phoenix Suns vs New York Knicks 1 (FAWA) | HTTP 404 | `http://193.47.62.41/hls/OPPPA.m3u8` |
| [NBA] Phoenix Suns vs New York Knicks (iSTRMEAST) | HTTP 404 | `https://chatgpt.hereisman.net/playlist/63816/load-playlist` |
| [NHL] Dallas Stars vs New York Rangers (iSTRMEAST) | HTTP 404 | `https://chatgpt.hereisman.net/playlist/63815/load-playlist` |
| Sportitalia (1080p) | connection refused | `https://distribution.sportitalialive.it/sportitalia/sihd_abr2/playlist.m3u8` |
| 24 Hours in A&E | playlist only, HTTP 403 | `https://i.mjh.nz/.r/cas39-fast.m3u8` |
| History & Warfare (Backup 1) | playlist only, HTTP 404 | `https://i.mjh.nz/.r/10-historyandwarfare.m3u8` |
| Canal 4 Teleaire | HTTP 404 | `https://stmvideo6.livecastv.com/canal4/canal4/playlist.m3u8` |
| El Trece (Backup 1) | empty HLS playlist | `https://live-01-02-eltrece.vodgc.net/eltrecetv/index.m3u8` |
| Canal 2 de Ushuaia (1080p) | empty HLS playlist | `https://nd106.republicaservers.com:4433/hls/c6611/index.m3u8` |
| Canal 2 Misiones (1080p) | empty HLS playlist | `https://nd106.republicaservers.com:4433/hls/canal2misioness/index.m3u8` |
| Telefe Internacional (1080p) | connection refused | `http://200.115.120.1:8000/play/ca016/index.m3u8` |
| Expo Channel (360p) | variant HTTP dns lookup failed | `https://tvsnhlslivetest.akamaized.net/hls/live/2034711/EXPO-MSL4/master.m3u8` |
| 10 HD | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10-nsw.m3u8` |
| 10 Peach | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-nsw.m3u8` |
| 2GB Sydney (1080p) | variant HTTP 404 | `https://2gblive.akamaized.net/hls/live/2033805/2GB/index.m3u8` |
| 3AW Melbourne (1080p) | variant HTTP 404 | `https://3awlive.akamaized.net/hls/live/2032295/3AW/index.m3u8` |
| Red Bull TV SD (1080p) | variant HTTP 404 | `https://rbmn-live.akamaized.net/hls/live/590964/BoRB-AT/master.m3u8` |
| Servus TV Ⓖ | variant HTTP 404 | `https://rbmn-live.akamaized.net/hls/live/2002825/geoSTVATweb/master.m3u8` |
| Me TV | connection refused | `http://103.175.242.10:8080/metv/index.m3u8` |
| Belros Ⓢ | playlist only, HTTP 404 | `https://live2.mediacdn.ru/sr1/tro/playlist.m3u8` |
| Benin TV Junior (720p) | playlist only, HTTP 404 | `https://srtblive.streamakaci.tv/ortb/ortb2-multi/playlist_dvr.m3u8` |
| Channel 82 | variant HTTP 403 | `https://service.webvideocore.net/CL1olYogIrDWvwqiIKK7eBmnWbRkKKsu3nqabm9GlX02JOj3CDNXzodJMDEN2dk3/a_bq9clxfbupwg.m3u8` |
| CEACOM TV (1080p) [Not 24/7] | HTTP 404 | `https://eu1.servers10.com:8081/ceacom/index.m3u8` |
| Cadena A (La Paz) | HTTP 404 | `https://5fe2654d6127d.streamlock.net/cadenaa/videocadenaa/playlist.m3u8` |
