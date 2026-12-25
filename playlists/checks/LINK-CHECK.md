# Deep link check

- **Run:** nightly deep link check (`20261225T134323Z-3440`)
- **Started:** 2026-12-25T13:43:23Z  |  **Finished:** 2026-12-25T13:49:15Z  |  **Duration:** 352.5s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 18344 from 36619 playlist entries in 178 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33561 | 91.6% | answered with playable media |
| offline | 365 | 1.0% | confirmed dead - removed when patching |
| unreachable | 2195 | 6.0% | timeout or server error - kept, may recover |
| blocked | 498 | 1.4% | HTTP 401/403/451 - needs auth or is geo-blocked |

## Embed pages

Live-TV backup channels (`playlists/embed-channels.json`): fetched as pages, not streams - HTTP 200, a player/iframe in the page, and no framing refusal. Never patched: they are not in any playlist.

| Channel | Provider | Status | HTTP | Frameable | Reason |
|---|---|---|---:|---|---|
| CBS SPORTS NETWORK | livelive24 | embed-working | 200 | yes | — |
| NFL RedZone USA | livelive24 | embed-working | 200 | yes | — |
| NHL Network USA | livelive24 | embed-working | 200 | yes | — |
| Sky Sports Action | livelive24 | embed-working | 200 | yes | — |

- Embed totals: **4 working**, 0 offline, 0 unreachable, 0 blocked, 0 invalid (of 4 checked).

## Per playlist

| Playlist | Entries | Working | Offline | Unreachable | Blocked | Other |
|---|---:|---:|---:|---:|---:|---:|
| `playlists/PremiumTV.m3u` | 18033 | 16651 | 42 | 1095 | 245 | 0 |
| `playlists/AE_Channels.m3u` | 242 | 233 | 3 | 3 | 3 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 28 | 28 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 101 | 101 | 0 | 0 | 0 | 0 |
| `playlists/countries/Armenia.m3u` | 6 | 4 | 1 | 1 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 218 | 74 | 0 | 144 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 213 | 196 | 13 | 2 | 2 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 111 | 104 | 1 | 5 | 1 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 17 | 10 | 0 | 7 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 20 | 20 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 9 | 7 | 1 | 0 | 1 | 0 |
| `playlists/countries/Bolivia.m3u` | 43 | 40 | 2 | 1 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 156 | 150 | 4 | 1 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 31 | 30 | 0 | 0 | 1 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 13 | 12 | 0 | 0 | 1 | 0 |
| `playlists/countries/Cameroon.m3u` | 8 | 4 | 2 | 2 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 615 | 326 | 67 | 138 | 84 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 152 | 147 | 2 | 3 | 0 | 0 |
| `playlists/countries/China.m3u` | 77 | 70 | 2 | 2 | 3 | 0 |
| `playlists/countries/Colombia.m3u` | 76 | 73 | 2 | 0 | 1 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 29 | 29 | 0 | 0 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 110 | 109 | 1 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 7 | 6 | 0 | 0 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 138 | 135 | 1 | 2 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 36 | 35 | 0 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 27 | 26 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Eritrea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 46 | 46 | 0 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 594 | 491 | 7 | 79 | 17 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 549 | 532 | 15 | 1 | 1 | 0 |
| `playlists/countries/Ghana.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 50 | 49 | 0 | 0 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 43 | 41 | 0 | 0 | 2 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 12 | 10 | 1 | 1 | 0 | 0 |
| `playlists/countries/Hungary.m3u` | 98 | 96 | 1 | 1 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1544 | 1510 | 16 | 14 | 4 | 0 |
| `playlists/countries/Indonesia.m3u` | 96 | 82 | 4 | 10 | 0 | 0 |
| `playlists/countries/International.m3u` | 2980 | 2923 | 52 | 5 | 0 | 0 |
| `playlists/countries/Iran.m3u` | 87 | 86 | 1 | 0 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 60 | 59 | 0 | 1 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 24 | 20 | 0 | 4 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 88 | 88 | 0 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 710 | 674 | 15 | 11 | 10 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 21 | 18 | 2 | 1 | 0 | 0 |
| `playlists/countries/Jordan.m3u` | 19 | 18 | 1 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 12 | 9 | 1 | 2 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 14 | 7 | 0 | 0 | 7 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 27 | 26 | 0 | 1 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 9 | 3 | 0 | 6 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 228 | 128 | 2 | 98 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 20 | 20 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 3 | 0 | 6 | 0 | 0 |
| `playlists/countries/Morocco.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 10 | 6 | 4 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 145 | 142 | 1 | 0 | 2 | 0 |
| `playlists/countries/New_Zealand.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Niger.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 30 | 30 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 17 | 10 | 0 | 7 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 34 | 34 | 0 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 26 | 23 | 1 | 2 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 116 | 113 | 1 | 2 | 0 | 0 |
| `playlists/countries/Philippines.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 144 | 135 | 0 | 2 | 7 | 0 |
| `playlists/countries/Portugal.m3u` | 71 | 68 | 3 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 22 | 21 | 0 | 0 | 1 | 0 |
| `playlists/countries/Qatar.m3u` | 91 | 91 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 170 | 168 | 1 | 1 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 339 | 315 | 4 | 19 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 69 | 59 | 2 | 8 | 0 | 0 |
| `playlists/countries/Senegal.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 30 | 29 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 28 | 24 | 1 | 3 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 54 | 54 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 19 | 19 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Korea.m3u` | 221 | 218 | 0 | 1 | 2 | 0 |
| `playlists/countries/South_Sudan.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Spain.m3u` | 547 | 409 | 39 | 87 | 12 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 287 | 287 | 0 | 0 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 231 | 222 | 8 | 0 | 1 | 0 |
| `playlists/countries/Syria.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 20 | 17 | 1 | 2 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 75 | 74 | 0 | 1 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 168 | 162 | 3 | 2 | 1 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 721 | 567 | 16 | 123 | 15 | 0 |
| `playlists/countries/USA.m3u` | 4146 | 3829 | 5 | 247 | 65 | 0 |
| `playlists/countries/Uganda.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 83 | 76 | 0 | 7 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 70 | 70 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uruguay.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 41 | 39 | 2 | 0 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 87 | 55 | 0 | 32 | 0 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **361** confirmed-dead links across **53** playlists (working ratio 91.6%).
  - `PremiumTV.m3u`: -42 (18033 -> 17991)
  - `AE_Channels.m3u`: -3 (242 -> 239)
  - `Armenia.m3u`: -1 (6 -> 5)
  - `Austria.m3u`: -13 (213 -> 200)
  - `Bahamas.m3u`: -1 (3 -> 2)
  - `Bangladesh.m3u`: -1 (111 -> 110)
  - `Benin.m3u`: -1 (9 -> 8)
  - `Bolivia.m3u`: -2 (43 -> 41)
  - `Brazil.m3u`: -4 (156 -> 152)
  - `Cameroon.m3u`: -2 (8 -> 6)
  - `Canada.m3u`: -67 (615 -> 548)
  - `Chile.m3u`: -2 (152 -> 150)
  - `China.m3u`: -2 (77 -> 75)
  - `Colombia.m3u`: -2 (76 -> 74)
  - `Czechia.m3u`: -1 (110 -> 109)
  - `Dominican_Republic.m3u`: -1 (138 -> 137)
  - `France.m3u`: -7 (594 -> 587)
  - `Germany.m3u`: -15 (549 -> 534)
  - `Hong_Kong.m3u`: -1 (12 -> 11)
  - `Hungary.m3u`: -1 (98 -> 97)
  - `Iceland.m3u`: -1 (4 -> 3)
  - `India.m3u`: -16 (1544 -> 1528)
  - `Indonesia.m3u`: -4 (96 -> 92)
  - `International.m3u`: -52 (2980 -> 2928)
  - `Iran.m3u`: -1 (87 -> 86)
  - `Italy.m3u`: -15 (710 -> 695)
  - `Ivory_Coast.m3u`: -1 (9 -> 8)
  - `Japan.m3u`: -2 (21 -> 19)
  - `Jordan.m3u`: -1 (19 -> 18)
  - `Kazakhstan.m3u`: -1 (12 -> 11)
  - `Mexico.m3u`: -2 (228 -> 226)
  - `Netherlands.m3u`: -1 (145 -> 144)
  - `Niger.m3u`: -2 (2 -> 0)
  - `Oman.m3u`: -1 (8 -> 7)
  - `Panama.m3u`: -1 (8 -> 7)
  - `Paraguay.m3u`: -1 (26 -> 25)
  - `Peru.m3u`: -1 (116 -> 115)
  - `Portugal.m3u`: -3 (71 -> 68)
  - `Romania.m3u`: -1 (170 -> 169)
  - `Russia.m3u`: -4 (339 -> 335)
  - `Saudi_Arabia.m3u`: -2 (69 -> 67)
  - `Senegal.m3u`: -1 (5 -> 4)
  - `Serbia.m3u`: -1 (30 -> 29)
  - `Singapore.m3u`: -1 (28 -> 27)
  - `Spain.m3u`: -39 (547 -> 508)
  - `Sudan.m3u`: -1 (5 -> 4)
  - `Switzerland.m3u`: -8 (231 -> 223)
  - `Taiwan.m3u`: -1 (20 -> 19)
  - `Turkey.m3u`: -3 (168 -> 165)
  - `UK.m3u`: -16 (721 -> 705)
  - `USA.m3u`: -5 (4146 -> 4142)
  - `Venezuela.m3u`: -2 (41 -> 39)
  - `Yemen.m3u`: -1 (7 -> 6)
  - skipped `Nepal.m3u`: removing 4/10 entries exceeds --max-remove-ratio 35%

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `epg.provider.plex.tv` | 0 | 1744 |
| `jmp2.uk` | 167 | 8 |
| `freem3u.xyz` | 0 | 85 |
| `line.iptvhunt.com:80` | 0 | 60 |
| `cityeden.catcast.tv` | 0 | 26 |
| `rtvelivestream.rtve.es` | 18 | 0 |
| `m3u8-byte.alwaysdata.net` | 0 | 16 |
| `138.201.201.47` | 0 | 16 |
| `ngtrk.dc.beltelecom.by` | 0 | 14 |
| `cdn98.com:80` | 0 | 12 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `ztnr.rtve.es` | 11 | 0 |
| `app24.jagobd.com.bd` | 0 | 10 |
| `wiselp.wiseplayout.com` | 0 | 10 |
| `streaming-live.rtp.pt` | 10 | 0 |
| `video.oct.dc.gov` | 0 | 10 |
| `securestream11.champds.com` | 0 | 10 |
| `live.antenna-tv.com` | 0 | 9 |
| `i.mjh.nz` | 8 | 0 |
| `senadolive.akamaized.net` | 8 | 0 |
| `5929b138b139d.streamlock.net` | 0 | 6 |
| `70.39.201.210` | 2 | 4 |
| `securestream10.champds.com` | 0 | 6 |
| `ott-balancer.tvri.go.id` | 0 | 6 |
| `hzcm-live.media.hugd.com` | 0 | 6 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Sky Sport Uno (1080p) | playlist only, HTTP 404 | `http://edge02.cdn.omxx.net/live/it/it/unit/sky-sport-uno/index.m3u8` |
| Volleyball (1080p) | empty HLS playlist | `https://fonbet.mediacdn.ru/live/volleyball/playlist.m3u8` |
| Cartoon Network Latin America Brazil (720p) | empty HLS playlist | `https://cdn-1.netplaygo.com.br/CARTOON_NETWORK/playlist.m3u8` |
| Price is Right | playlist only, HTTP 403 | `https://jmp2.uk/stvp-CA5000004ZC` |
| Catatumbo TV (406p) | HTTP 404 | `https://cloud.fastchannel.es/manifiest/hls/prog9/catatumbotv.m3u8` |
| Crime 360 Canada | playlist only, HTTP 403 | `https://jmp2.uk/stvp-CA4700015P1` |
| The First 48 | playlist only, HTTP 403 | `https://jmp2.uk/stvp-CA4700017S7` |
| Crime 360 (Backup 10) | variant HTTP 403 | `https://live-manifest.production-public.tubi.io/live/520220a7-f8c9-488b-b311-0654a1d3c1b8/playlist.m3u8` |
| Yerkir Media (1080p) | playlist only, HTTP 404 | `http://yerkirmedia.am/yerkirmedia/live.m3u8` |
| DAZN Rise | playlist only, HTTP 403 | `https://jmp2.uk/stvp-ATBD700001VF` |
| 100% Weihnachten - Rakuten TV | playlist only, HTTP 403 | `https://jmp2.uk/stvp-AT2600007N2` |
| Actionfilme - Rakuten TV | playlist only, HTTP 403 | `https://jmp2.uk/stvp-AT26000054S` |
| Dating hinter Gittern | playlist only, HTTP 403 | `https://jmp2.uk/stvp-AT30000053R` |
| Dhar Mann TV | playlist only, HTTP 403 | `https://jmp2.uk/stvp-AT3800001SY` |
| ZNS-TV (1080p) | HTTP 404 | `https://zns-edge1.streamcomedia.cloud/znstv13/zns1080p_stream/playlist.m3u8` |
| Ananda TV (Backup 2) | empty HLS playlist | `http://live-stream.amarbanglatv.in:8080/hls/sanandatv/index.m3u8` |
| Le Nouveau Manager TV | HTTP 404 | `https://lnmlive.com/live/lnmtv.m3u8` |
| Siglo XXI TV (720p) | HTTP 404 | `https://edge.enhdtv.com/sigloxxi/index.m3u8` |
| Imperial TV (720p) | HTTP 404 | `https://tv.centaurychile.com/imperial/streams/EnCyCiwNLsqEQ2kv2852222720686498.m3u8` |
| NickOnline Bob Esponja (720p) [Not 24/7] | html page, not a stream | `https://bob.x1co.com.br/hls/stream.m3u8` |
| NickOnline HD (720p) | html page, not a stream | `https://x1co.com.br/hls/stream.m3u8` |
| TV A Folha (720p) | HTTP 404 | `https://video01.logicahost.com.br/tvafolha/tvafolha/playlist.m3u8` |
| CNN Brasil | empty HLS playlist | `https://cdn-aovivo-atualplay.nxtv.com.br/CNN_BRASIL/index.m3u8` |
| Laura Dave Media TV (720p) | playlist only, HTTP 404 | `https://streaming.lauradavemedia.com/ldm/index.m3u8` |
| Afrique Media (720p) | variant HTTP 403 | `https://cloud.odysee.live/content/fe06b3cdc9412e359368b2455b6ea5e93856e382/master.m3u8` |
