# Deep link check

- **Run:** 1:13 AM nightly deep check (catch-up +36m) (`20270102T072032Z-3570`)
- **Started:** 2027-01-02T07:20:32Z  |  **Finished:** 2027-01-02T07:50:51Z  |  **Duration:** 1818.9s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 23651 from 47463 playlist entries in 178 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33116 | 69.8% | answered with playable media |
| offline | 185 | 0.4% | confirmed dead - removed when patching |
| unreachable | 13833 | 29.1% | timeout or server error - kept, may recover |
| blocked | 329 | 0.7% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23460 | 16414 | 32 | 6850 | 164 | 0 |
| `playlists/AE_Channels.m3u` | 353 | 228 | 0 | 124 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 23 | 0 | 1 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 0 | 0 | 0 | 1 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 157 | 153 | 3 | 0 | 1 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 524 | 178 | 0 | 346 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 200 | 52 | 0 | 148 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 98 | 66 | 0 | 0 | 32 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 21 | 12 | 0 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 26 | 26 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 78 | 72 | 5 | 1 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 324 | 176 | 2 | 146 | 0 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 61 | 0 | 8 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 18 | 17 | 1 | 0 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 909 | 518 | 1 | 382 | 8 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 191 | 183 | 3 | 5 | 0 | 0 |
| `playlists/countries/China.m3u` | 124 | 118 | 2 | 3 | 1 | 0 |
| `playlists/countries/Colombia.m3u` | 128 | 123 | 2 | 1 | 2 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 67 | 64 | 3 | 0 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 2 | 1 | 1 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 130 | 126 | 0 | 4 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 138 | 22 | 0 | 116 | 0 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 229 | 204 | 16 | 9 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 66 | 62 | 3 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 15 | 14 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 25 | 23 | 2 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 41 | 41 | 0 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 684 | 402 | 2 | 280 | 0 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 558 | 210 | 3 | 344 | 1 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 8 | 0 | 1 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 106 | 102 | 3 | 0 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 35 | 35 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 11 | 7 | 3 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 61 | 55 | 4 | 0 | 2 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 12 | 6 | 0 | 5 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 121 | 117 | 1 | 3 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1574 | 1375 | 15 | 182 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 100 | 93 | 1 | 6 | 0 | 0 |
| `playlists/countries/International.m3u` | 4027 | 2831 | 15 | 1179 | 2 | 0 |
| `playlists/countries/Iran.m3u` | 85 | 84 | 1 | 0 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 65 | 65 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 30 | 30 | 0 | 0 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 92 | 92 | 0 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 741 | 541 | 14 | 170 | 16 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 20 | 18 | 0 | 1 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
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
| `playlists/countries/Malaysia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 526 | 236 | 0 | 290 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 77 | 77 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 6 | 0 | 0 | 3 | 0 |
| `playlists/countries/Morocco.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 13 | 12 | 1 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 151 | 149 | 0 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 36 | 35 | 1 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 144 | 32 | 0 | 112 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 7 | 4 | 0 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 83 | 83 | 0 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 21 | 1 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 51 | 47 | 4 | 0 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 177 | 160 | 15 | 1 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 13 | 12 | 0 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 134 | 130 | 0 | 4 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 76 | 75 | 1 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 32 | 28 | 0 | 0 | 4 | 0 |
| `playlists/countries/Qatar.m3u` | 46 | 46 | 0 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 221 | 211 | 3 | 7 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 363 | 348 | 2 | 12 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 66 | 64 | 0 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 52 | 50 | 1 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 25 | 21 | 0 | 0 | 4 | 0 |
| `playlists/countries/South_Korea.m3u` | 250 | 92 | 0 | 158 | 0 | 0 |
| `playlists/countries/Spain.m3u` | 633 | 361 | 3 | 267 | 2 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 416 | 57 | 0 | 359 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 48 | 0 | 175 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 91 | 83 | 0 | 8 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 7 | 3 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 173 | 168 | 3 | 2 | 0 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 898 | 533 | 0 | 361 | 4 | 0 |
| `playlists/countries/USA.m3u` | 5629 | 3821 | 8 | 1736 | 64 | 0 |
| `playlists/countries/Uganda.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 100 | 95 | 0 | 5 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 59 | 58 | 0 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 69 | 68 | 0 | 0 | 1 | 0 |
| `playlists/countries/Vietnam.m3u` | 60 | 60 | 0 | 0 | 0 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **185** confirmed-dead links across **41** playlists (working ratio 69.8%).
  - `PremiumTV.m3u`: -32 (23460 -> 23428)
  - `Algeria.m3u`: -1 (4 -> 3)
  - `Argentina.m3u`: -3 (157 -> 154)
  - `Bolivia.m3u`: -5 (78 -> 73)
  - `Brazil.m3u`: -2 (324 -> 322)
  - `Cambodia.m3u`: -1 (18 -> 17)
  - `Canada.m3u`: -1 (909 -> 908)
  - `Chile.m3u`: -3 (191 -> 188)
  - `China.m3u`: -2 (124 -> 122)
  - `Colombia.m3u`: -2 (128 -> 126)
  - `Costa_Rica.m3u`: -3 (67 -> 64)
  - `Cuba.m3u`: -1 (2 -> 1)
  - `Dominican_Republic.m3u`: -16 (229 -> 213)
  - `Ecuador.m3u`: -3 (66 -> 63)
  - `El_Salvador.m3u`: -2 (25 -> 23)
  - `France.m3u`: -2 (684 -> 682)
  - `Germany.m3u`: -3 (558 -> 555)
  - `Greece.m3u`: -3 (106 -> 103)
  - `Guyana.m3u`: -3 (11 -> 8)
  - `Haiti.m3u`: -1 (7 -> 6)
  - `Honduras.m3u`: -4 (61 -> 57)
  - `Hungary.m3u`: -1 (121 -> 120)
  - `India.m3u`: -15 (1574 -> 1559)
  - `Indonesia.m3u`: -1 (100 -> 99)
  - `International.m3u`: -15 (4027 -> 4012)
  - `Iran.m3u`: -1 (85 -> 84)
  - `Italy.m3u`: -14 (741 -> 727)
  - `Kenya.m3u`: -1 (8 -> 7)
  - `Myanmar.m3u`: -1 (13 -> 12)
  - `Nigeria.m3u`: -1 (36 -> 35)
  - `Palestine.m3u`: -1 (22 -> 21)
  - `Paraguay.m3u`: -4 (51 -> 47)
  - `Peru.m3u`: -15 (177 -> 162)
  - `Portugal.m3u`: -1 (76 -> 75)
  - `Romania.m3u`: -3 (221 -> 218)
  - `Russia.m3u`: -2 (363 -> 361)
  - `Slovakia.m3u`: -1 (52 -> 51)
  - `Spain.m3u`: -3 (633 -> 630)
  - `Tanzania.m3u`: -1 (3 -> 2)
  - `Turkey.m3u`: -3 (173 -> 170)
  - `USA.m3u`: -8 (5629 -> 5622)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 0 | 10327 |
| `epg.provider.plex.tv` | 0 | 3053 |
| `359.tangi.st` | 0 | 52 |
| `94.130.33.171:8089` | 0 | 38 |
| `170.83.16.50` | 0 | 34 |
| `rundle.tv` | 0 | 32 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `shift03.isp.bg` | 0 | 18 |
| `121.149.218.55:9981` | 0 | 14 |
| `58.136.40.226:9981` | 0 | 14 |
| `main.light-ott.net:80` | 0 | 14 |
| `cityeden.catcast.tv` | 0 | 14 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `138.201.201.47` | 0 | 12 |
| `cdn.vegasplus.us` | 0 | 12 |
| `cdn.pishow.tv` | 9 | 0 |
| `samitaorigin.tangotv.in` | 4 | 4 |
| `i.mjh.nz` | 7 | 0 |
| `mediapolis.rai.it` | 7 | 0 |
| `redirector.rudo.video` | 2 | 4 |
| `edge.essastream.com` | 0 | 6 |
| `159.196.84.125:9981` | 0 | 6 |
| `dbcanada.sonarbanglatv.com` | 0 | 6 |
| `streaming-live.rtp.pt` | 5 | 0 |
| `ss2.tvrdomi.com:1936` | 5 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| OWN | playlist only, HTTP 403 | `https://streamer.fibernet-tv.com/OWN-1211/index.m3u8` |
| USA Network | playlist only, HTTP 403 | `https://streamer.fibernet-tv.com/USA-1521/index.m3u8` |
| SpongeBob SquarePants (Backup 1) | playlist only, HTTP 400 | `https://i.mjh.nz/.r/10-spongebobsquarepants.m3u8` |
| Tooncast Brazil (Backup 1) | empty HLS playlist | `https://cdn-1.netplaygo.com.br/TOONCAST/playlist.m3u8` |
| ERT 1 | dash manifest has no representations | `http://130.43.5.124:666/stream/channelid/995341409?ticket=14319CB6DB78C94503C1CF077B763740FB2205F9&profile=pass` |
| CNA (Algeria) (360p) [Not 24/7] | HTTP 404 | `https://live.creacast.com/cna/stream/playlist.m3u8` |
| Canal 4 San Juan (576p) | HTTP 404 | `https://streamlov.alsolnet.com/canal4sanjuan/live/playlist.m3u8` |
| Canal 21 TV (1080p) | HTTP 404 | `https://iptv.ixfo.com.ar:30443/c21tv/hd/c21tv/playlist.m3u8` |
| Locomotion | HTTP 404 | `http://146.19.49.197:81/live/loco_hi/index.m3u8` |
| CEACOM TV (1080p) [Not 24/7] | HTTP 404 | `https://eu1.servers10.com:8081/ceacom/index.m3u8` |
| Cadena A (La Paz) | HTTP 404 | `https://5fe2654d6127d.streamlock.net/cadenaa/videocadenaa/playlist.m3u8` |
| Red Uno (Santa Cruz) | HTTP 404 | `https://tv.centaurychile.com/interactiva/streams/KIgB6QvZ0L8XaSLd3211668845221245.m3u8` |
| Sucremanta TV (1080p) | HTTP 404 | `https://183.giatvcdn.com/ssh101/ssh101/ok2026/playlist.m3u8` |
| Cadena A (576p) | HTTP 404 | `http://190.181.61.93:8000/play/a00k/index.m3u8` |
| CNN Brasil | empty HLS playlist | `https://cdn-aovivo-atualplay.nxtv.com.br/CNN_BRASIL/index.m3u8` |
| REDE SBC | playlist only, segment too small (405 bytes) | `https://video01.brascast.com/rede1250/rede1250/playlist.m3u8` |
| TV5 Cambodia | playlist only, empty segment | `https://ip.pdtvhd.com/Khmer/streams/CTV5.m3u8` |
| Citytv | HTTP 404 | `http://204.15.194.229:5004/auto/v57.1` |
| Pauta (1080p) | playlist only, HTTP 404 | `https://redirector.rudo.video/hls-video/ey6283je82983je9823je8jowowiekldk9838274/pautatv/pautatv.smil/playlist.m3u8` |
| Radio Chiloe (720p) | HTTP 404 | `https://videostream.chileservidores.com:8081/chiloe1/index.m3u8` |
| Radio Nuble (720p) | HTTP 404 | `https://tv.telselec.cl:3376/live/nublefmlive.m3u8` |
| CCTV-1 (Backup 1) | playlist only, HTTP 404 | `https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL1.smil/playlist.m3u8` |
| Hebi News Channel (480p) [Not 24/7] | variant HTTP 404 | `http://pili-live-hls.hebitv.com/hebi/hebi.m3u8` |
| CaliTV (1080p) | variant HTTP 404 | `https://tdcdigital-streams.github.io/iptv/CaliTV.m3u8` |
| CaliTV (Backup 1) | HTTP 404 | `https://5ab772334c39c.streamlock.net/live-calitv/calitv1/playlist.m3u8` |
