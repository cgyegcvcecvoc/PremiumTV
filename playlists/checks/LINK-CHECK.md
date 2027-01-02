# Deep link check

- **Run:** 1:13 AM nightly deep check (`20270102T140238Z-3773`)
- **Started:** 2027-01-02T14:02:38Z  |  **Finished:** 2027-01-02T14:31:37Z  |  **Duration:** 1738.8s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 23498 from 47214 playlist entries in 178 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 32477 | 68.8% | answered with playable media |
| offline | 100 | 0.2% | confirmed dead - removed when patching |
| unreachable | 14302 | 30.3% | timeout or server error - kept, may recover |
| blocked | 335 | 0.7% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23364 | 16104 | 24 | 7069 | 167 | 0 |
| `playlists/AE_Channels.m3u` | 353 | 199 | 0 | 153 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 22 | 1 | 1 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 154 | 150 | 2 | 0 | 2 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 524 | 197 | 0 | 327 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 200 | 51 | 0 | 149 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 98 | 66 | 0 | 0 | 32 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 21 | 12 | 0 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 26 | 26 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 8 | 4 | 3 | 0 | 1 | 0 |
| `playlists/countries/Bolivia.m3u` | 73 | 73 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 322 | 173 | 1 | 147 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 68 | 1 | 0 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 17 | 17 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 10 | 9 | 1 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 908 | 455 | 2 | 443 | 8 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 188 | 187 | 0 | 1 | 0 | 0 |
| `playlists/countries/China.m3u` | 122 | 116 | 1 | 4 | 1 | 0 |
| `playlists/countries/Colombia.m3u` | 126 | 121 | 1 | 2 | 2 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 64 | 63 | 1 | 0 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 14 | 13 | 0 | 1 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 130 | 125 | 0 | 5 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 138 | 20 | 0 | 118 | 0 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 213 | 203 | 2 | 8 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 63 | 62 | 0 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 15 | 14 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 29 | 0 | 3 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 41 | 41 | 0 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 682 | 394 | 1 | 272 | 15 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 555 | 207 | 0 | 348 | 0 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 8 | 0 | 1 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 103 | 101 | 0 | 1 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 35 | 34 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 6 | 5 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 57 | 54 | 1 | 1 | 1 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 12 | 6 | 0 | 5 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 120 | 116 | 0 | 4 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1559 | 1361 | 8 | 188 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 99 | 85 | 1 | 13 | 0 | 0 |
| `playlists/countries/International.m3u` | 4012 | 2807 | 8 | 1195 | 2 | 0 |
| `playlists/countries/Iran.m3u` | 84 | 84 | 0 | 0 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 65 | 64 | 1 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 30 | 25 | 1 | 4 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 92 | 92 | 0 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 727 | 547 | 3 | 174 | 3 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 20 | 18 | 0 | 1 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 15 | 14 | 1 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 14 | 12 | 0 | 1 | 1 | 0 |
| `playlists/countries/Kenya.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 29 | 28 | 0 | 1 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 7 | 3 | 0 | 4 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 526 | 239 | 2 | 285 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 77 | 77 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 3 | 0 | 2 | 4 | 0 |
| `playlists/countries/Morocco.m3u` | 12 | 11 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 6 | 0 | 0 | 1 | 0 |
| `playlists/countries/Myanmar.m3u` | 12 | 5 | 0 | 7 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 10 | 7 | 3 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 151 | 148 | 1 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 35 | 35 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 144 | 23 | 0 | 121 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 7 | 3 | 1 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 83 | 82 | 1 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 21 | 20 | 1 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 47 | 44 | 3 | 0 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 162 | 158 | 0 | 3 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 13 | 11 | 1 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 134 | 130 | 0 | 4 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 75 | 73 | 2 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 32 | 30 | 0 | 0 | 2 | 0 |
| `playlists/countries/Qatar.m3u` | 46 | 46 | 0 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 218 | 197 | 1 | 20 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 361 | 347 | 0 | 13 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 66 | 64 | 0 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 51 | 50 | 0 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 25 | 21 | 0 | 0 | 4 | 0 |
| `playlists/countries/South_Korea.m3u` | 250 | 91 | 2 | 157 | 0 | 0 |
| `playlists/countries/Spain.m3u` | 630 | 363 | 3 | 263 | 1 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 416 | 50 | 0 | 366 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 46 | 0 | 177 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 91 | 83 | 0 | 8 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 7 | 3 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 170 | 169 | 0 | 1 | 0 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 898 | 504 | 0 | 389 | 5 | 0 |
| `playlists/countries/USA.m3u` | 5621 | 3736 | 9 | 1813 | 63 | 0 |
| `playlists/countries/Uganda.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 100 | 91 | 0 | 9 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 59 | 58 | 0 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 69 | 68 | 1 | 0 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 60 | 58 | 0 | 0 | 2 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **100** confirmed-dead links across **39** playlists (working ratio 68.8%).
  - `PremiumTV.m3u`: -24 (23364 -> 23340)
  - `Albania.m3u`: -1 (24 -> 23)
  - `Argentina.m3u`: -2 (154 -> 152)
  - `Benin.m3u`: -3 (8 -> 5)
  - `Brazil.m3u`: -1 (322 -> 321)
  - `Bulgaria.m3u`: -1 (69 -> 68)
  - `Cameroon.m3u`: -1 (10 -> 9)
  - `Canada.m3u`: -2 (908 -> 906)
  - `China.m3u`: -1 (122 -> 121)
  - `Colombia.m3u`: -1 (126 -> 125)
  - `Costa_Rica.m3u`: -1 (64 -> 63)
  - `Dominican_Republic.m3u`: -2 (213 -> 211)
  - `France.m3u`: -1 (682 -> 681)
  - `Guatemala.m3u`: -1 (35 -> 34)
  - `Guinea.m3u`: -1 (7 -> 6)
  - `Haiti.m3u`: -1 (6 -> 5)
  - `Honduras.m3u`: -1 (57 -> 56)
  - `India.m3u`: -8 (1559 -> 1551)
  - `Indonesia.m3u`: -1 (99 -> 98)
  - `International.m3u`: -8 (4012 -> 4004)
  - `Iraq.m3u`: -1 (65 -> 64)
  - `Ireland.m3u`: -1 (30 -> 29)
  - `Italy.m3u`: -3 (727 -> 724)
  - `Jordan.m3u`: -1 (15 -> 14)
  - `Mexico.m3u`: -2 (526 -> 524)
  - `Morocco.m3u`: -1 (12 -> 11)
  - `Nepal.m3u`: -3 (10 -> 7)
  - `Netherlands.m3u`: -1 (151 -> 150)
  - `Oman.m3u`: -1 (7 -> 6)
  - `Pakistan.m3u`: -1 (83 -> 82)
  - `Palestine.m3u`: -1 (21 -> 20)
  - `Paraguay.m3u`: -3 (47 -> 44)
  - `Philippines.m3u`: -1 (13 -> 12)
  - `Portugal.m3u`: -2 (75 -> 73)
  - `Romania.m3u`: -1 (218 -> 217)
  - `South_Korea.m3u`: -2 (250 -> 248)
  - `Spain.m3u`: -3 (630 -> 627)
  - `USA.m3u`: -9 (5621 -> 5613)
  - `Venezuela.m3u`: -1 (69 -> 68)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 2 | 10527 |
| `epg.provider.plex.tv` | 0 | 3116 |
| `359.tangi.st` | 0 | 71 |
| `rundle.tv` | 0 | 59 |
| `l.cztvcloud.com` | 0 | 56 |
| `line.iptvhunt.com:80` | 0 | 44 |
| `94.130.33.171:8089` | 0 | 38 |
| `170.83.16.50` | 0 | 34 |
| `23.237.104.27:8080` | 0 | 31 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `m3usmart4k.gojo45749.workers.dev` | 0 | 16 |
| `58.136.40.226:9981` | 0 | 14 |
| `main.light-ott.net:80` | 0 | 14 |
| `cityeden.catcast.tv` | 0 | 14 |
| `mrtvott.com` | 0 | 13 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `138.201.201.47` | 0 | 12 |
| `121.149.218.55:9981` | 0 | 10 |
| `cache0.wonvt.st` | 0 | 6 |
| `84.50.161.79:9981` | 0 | 6 |
| `dbcanada.sonarbanglatv.com` | 0 | 6 |
| `streaming-live.rtp.pt` | 5 | 0 |
| `video.detik.com` | 0 | 4 |
| `biptv.s.gy` | 0 | 4 |
| `edge.essastream.com` | 0 | 4 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Max Sport 4 | dash manifest has no representations | `http://213.91.179.28:8000/play/a05n` |
| Holiday Fireplace Vibes | playlist only, HTTP 403 | `https://jmp2.uk/stvp-CA3600003WG` |
| PTV Home (Backup 1) | dash manifest has no representations | `http://103.86.132.58:9981/stream/service/2c87c87feb544ce8d317aa60f5cafa62` |
| 欧美大片2 | html page, not a stream | `http://epg.112114.xyz/douyu/2793084` |
| Canal 7 Talanga Vision (720p) | empty HLS playlist | `https://amixtv.com:8081/talangavision/index.m3u8` |
| Zjarr TV (360p) | HTTP 404 | `https://zjarr.future.al/hls/playlist.m3u8` |
| Canal 3 Las Heras (720p) | HTTP 404 | `https://stream.arcast.com.ar/canal3/canal3/playlist.m3u8` |
| Neo TV (Argentina) | HTTP 404 | `https://videostream.shockmedia.com.ar:19360/neotvdigital/neotvdigital.m3u8` |
| Digital Channel (480p) | HTTP 404 | `https://stream.digitalchannel.bj/live/ds_64de185c18c9d786a760f01e0e592348.m3u8` |
| Eden TV (540p) [Not 24/7] | HTTP 404 | `https://rtmp.edentv.bj/hls/stream.m3u8` |
| ICONE TV (1080p) | dns lookup failed | `https://lecteur.iconetv.bj/hls/live/streamafrika.m3u8` |
| NTV (Brazil) (720p) | HTTP 404 | `https://cdn.livespanel.com/nossatv/nossatv/playlist.m3u8` |
| Max Sport 4 | dash manifest has no representations | `http://213.91.179.28:8000/play/a05n` |
| CTV Afrique (720p) | HTTP 404 | `https://stream.it-innov.com/ctv/index.m3u8` |
| Holiday Fireplace Vibes | playlist only, HTTP 403 | `https://jmp2.uk/stvp-CA3600003WG` |
| Amazing Discoveries TV (720p) | HTTP 404 | `https://uni01rtmp.tulix.tv/amazingdtv/amazingdtv/playlist.m3u8` |
| 欧美大片2 | html page, not a stream | `http://epg.112114.xyz/douyu/2793084` |
| Tele Vid (1080p) | variant HTTP 404 | `https://liveingesta118.cdnmedia.tv/televidtvlive/smil:rtmp01.smil/playlist.m3u8` |
| 88 Stereo (720p) [Not 24/7] | HTTP 404 | `http://k3.usastreams.com/CableLatino/88stereo/playlist.m3u8` |
| TV Cotui Canal 31 (1080p) [Not 24/7] | HTTP 404 | `https://183.giatvcdn.com/ssh101/ssh101/tvcotui/playlist.m3u8` |
| Cananga TV (720p) | HTTP 404 | `https://cdn.streamingcpanel.com:3545/live/canangatlive.m3u8` |
| TV5Monde Europe | HTTP 404 | `https://ert-ucdn.broadpeak-aas.com/bpk-tv/TV5/default/index.m3u8` |
| Telecosta (720p) | HTTP 404 | `https://tv91.hostingnuclear.com:19360/telecosta/telecosta.m3u8` |
| Kaback TV (1080p) | HTTP 404 | `https://broadlio.com/hls/tv/kaback-tv.m3u8` |
| Radio Tele Hit (480p) | HTTP 404 | `https://59d39900ebfb8.streamlock.net/RadioTelehit/RadioTelehit/playlist.m3u8` |
