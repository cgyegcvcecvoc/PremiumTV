# Deep link check

- **Run:** manual deep check (`20270101T153347Z-4517`)
- **Started:** 2027-01-01T15:33:47Z  |  **Finished:** 2027-01-01T16:03:16Z  |  **Duration:** 1769.2s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 24340 from 48380 playlist entries in 182 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33505 | 69.3% | answered with playable media |
| offline | 663 | 1.4% | confirmed dead - removed when patching |
| unreachable | 13859 | 28.6% | timeout or server error - kept, may recover |
| blocked | 353 | 0.7% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23687 | 16614 | 50 | 6847 | 176 | 0 |
| `playlists/AE_Channels.m3u` | 353 | 230 | 2 | 120 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 3 | 0 | 0 | 1 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 167 | 157 | 9 | 0 | 1 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 589 | 180 | 27 | 382 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 202 | 54 | 2 | 146 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 99 | 62 | 1 | 3 | 33 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 22 | 12 | 1 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 30 | 27 | 3 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 8 | 7 | 0 | 1 | 0 | 0 |
| `playlists/countries/Bermuda.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 77 | 76 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 10 | 6 | 3 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 331 | 195 | 4 | 131 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 69 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 23 | 15 | 5 | 3 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 11 | 8 | 3 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 943 | 477 | 2 | 455 | 9 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 203 | 190 | 9 | 4 | 0 | 0 |
| `playlists/countries/China.m3u` | 127 | 111 | 7 | 8 | 1 | 0 |
| `playlists/countries/Colombia.m3u` | 134 | 125 | 7 | 1 | 1 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 60 | 57 | 1 | 2 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 17 | 14 | 3 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 129 | 128 | 0 | 1 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 143 | 21 | 5 | 116 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 233 | 225 | 4 | 3 | 1 | 0 |
| `playlists/countries/Ecuador.m3u` | 68 | 65 | 2 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 16 | 14 | 1 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 25 | 25 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 29 | 0 | 3 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 49 | 36 | 13 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 691 | 391 | 4 | 281 | 15 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 594 | 220 | 36 | 338 | 0 | 0 |
| `playlists/countries/Ghana.m3u` | 10 | 9 | 1 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 104 | 100 | 0 | 2 | 2 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 38 | 35 | 3 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 10 | 9 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 61 | 61 | 0 | 0 | 0 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 10 | 7 | 0 | 3 | 0 | 0 |
| `playlists/countries/Hungary.m3u` | 133 | 119 | 11 | 3 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1599 | 1386 | 30 | 181 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 117 | 96 | 14 | 7 | 0 | 0 |
| `playlists/countries/International.m3u` | 4064 | 2812 | 77 | 1173 | 2 | 0 |
| `playlists/countries/Iran.m3u` | 121 | 82 | 38 | 1 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 69 | 63 | 6 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 39 | 31 | 8 | 0 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 98 | 91 | 1 | 0 | 6 | 0 |
| `playlists/countries/Italy.m3u` | 747 | 566 | 6 | 172 | 3 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 26 | 19 | 6 | 0 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 18 | 15 | 3 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 17 | 12 | 4 | 1 | 0 | 0 |
| `playlists/countries/Kenya.m3u` | 10 | 8 | 2 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 13 | 13 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kyrgyzstan.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Laos.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latin_America.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Latvia.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lebanon.m3u` | 31 | 28 | 3 | 0 | 0 | 0 |
| `playlists/countries/Libya.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Lithuania.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Luxembourg.m3u` | 17 | 13 | 4 | 0 | 0 | 0 |
| `playlists/countries/Macau.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Malawi.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malaysia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Maldives.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mali.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Malta.m3u` | 9 | 8 | 0 | 1 | 0 | 0 |
| `playlists/countries/Martinique.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mauritania.m3u` | 1 | 0 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mexico.m3u` | 535 | 250 | 6 | 279 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 6 | 0 | 0 | 3 | 0 |
| `playlists/countries/Morocco.m3u` | 14 | 13 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 162 | 148 | 10 | 3 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 37 | 36 | 1 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 11 | 0 | 1 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 145 | 32 | 1 | 112 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 8 | 4 | 1 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 87 | 84 | 2 | 1 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 14 | 1 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 50 | 50 | 0 | 0 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 179 | 172 | 4 | 2 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 15 | 13 | 1 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 135 | 132 | 0 | 3 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 80 | 74 | 6 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 33 | 29 | 1 | 0 | 3 | 0 |
| `playlists/countries/Qatar.m3u` | 47 | 46 | 1 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 223 | 200 | 7 | 16 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 387 | 342 | 25 | 19 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/San_Marino.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 69 | 62 | 5 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 34 | 33 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 32 | 31 | 1 | 0 | 0 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 57 | 54 | 2 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 24 | 21 | 0 | 0 | 3 | 0 |
| `playlists/countries/South_Korea.m3u` | 260 | 88 | 12 | 159 | 1 | 0 |
| `playlists/countries/Spain.m3u` | 658 | 368 | 20 | 269 | 1 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 9 | 6 | 1 | 2 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 354 | 56 | 0 | 298 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 55 | 0 | 168 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 92 | 84 | 1 | 7 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 191 | 169 | 17 | 5 | 0 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 975 | 547 | 15 | 409 | 4 | 0 |
| `playlists/countries/USA.m3u` | 5774 | 3952 | 71 | 1684 | 67 | 0 |
| `playlists/countries/Uganda.m3u` | 16 | 15 | 1 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 101 | 87 | 1 | 13 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 63 | 58 | 4 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 9 | 8 | 1 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 68 | 63 | 3 | 1 | 1 | 0 |
| `playlists/countries/Vietnam.m3u` | 62 | 54 | 6 | 0 | 2 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **663** confirmed-dead links across **85** playlists (working ratio 69.2%).
  - `PremiumTV.m3u`: -50 (23687 -> 23637)
  - `AE_Channels.m3u`: -2 (353 -> 351)
  - `Argentina.m3u`: -9 (167 -> 158)
  - `Australia.m3u`: -27 (589 -> 562)
  - `Austria.m3u`: -2 (202 -> 200)
  - `Bangladesh.m3u`: -1 (99 -> 98)
  - `Belarus.m3u`: -1 (22 -> 21)
  - `Belgium.m3u`: -3 (30 -> 27)
  - `Bermuda.m3u`: -1 (1 -> 0)
  - `Bolivia.m3u`: -1 (77 -> 76)
  - `Bosnia_and_Herzegovina.m3u`: -3 (10 -> 7)
  - `Brazil.m3u`: -4 (331 -> 327)
  - `Burkina_Faso.m3u`: -1 (3 -> 2)
  - `Cambodia.m3u`: -5 (23 -> 18)
  - `Cameroon.m3u`: -3 (11 -> 8)
  - `Canada.m3u`: -2 (943 -> 941)
  - `Chile.m3u`: -9 (203 -> 194)
  - `China.m3u`: -7 (127 -> 120)
  - `Colombia.m3u`: -7 (134 -> 127)
  - `Costa_Rica.m3u`: -1 (60 -> 59)
  - `Croatia.m3u`: -3 (17 -> 14)
  - `Denmark.m3u`: -5 (143 -> 138)
  - `Dominican_Republic.m3u`: -4 (233 -> 229)
  - `Ecuador.m3u`: -2 (68 -> 66)
  - `Egypt.m3u`: -1 (16 -> 15)
  - `Finland.m3u`: -13 (49 -> 36)
  - `France.m3u`: -4 (691 -> 687)
  - `Gambia.m3u`: -1 (1 -> 0)
  - `Germany.m3u`: -36 (594 -> 558)
  - `Ghana.m3u`: -1 (10 -> 9)
  - `Guatemala.m3u`: -3 (38 -> 35)
  - `Haiti.m3u`: -1 (7 -> 6)
  - `Hungary.m3u`: -11 (133 -> 122)
  - `India.m3u`: -30 (1599 -> 1569)
  - `Indonesia.m3u`: -14 (117 -> 103)
  - `International.m3u`: -77 (4064 -> 3987)
  - `Iran.m3u`: -38 (121 -> 83)
  - `Iraq.m3u`: -6 (69 -> 63)
  - `Ireland.m3u`: -8 (39 -> 31)
  - `Israel.m3u`: -1 (98 -> 97)
  - `Italy.m3u`: -6 (747 -> 741)
  - `Japan.m3u`: -6 (26 -> 20)
  - `Jordan.m3u`: -3 (18 -> 15)
  - `Kazakhstan.m3u`: -4 (17 -> 13)
  - `Kenya.m3u`: -2 (10 -> 8)
  - `Lebanon.m3u`: -3 (31 -> 28)
  - `Luxembourg.m3u`: -4 (17 -> 13)
  - `Macau.m3u`: -1 (3 -> 2)
  - `Mauritania.m3u`: -1 (1 -> 0)
  - `Mexico.m3u`: -6 (535 -> 529)
  - `Morocco.m3u`: -1 (14 -> 13)
  - `Nepal.m3u`: -1 (9 -> 8)
  - `Netherlands.m3u`: -10 (162 -> 152)
  - `Nigeria.m3u`: -1 (37 -> 36)
  - `Norway.m3u`: -1 (145 -> 144)
  - `Oman.m3u`: -1 (8 -> 7)
  - `Pakistan.m3u`: -2 (87 -> 85)
  - `Panama.m3u`: -1 (16 -> 15)
  - `Peru.m3u`: -4 (179 -> 175)
  - `Philippines.m3u`: -1 (15 -> 14)
  - `Portugal.m3u`: -6 (80 -> 74)
  - `Puerto_Rico.m3u`: -1 (33 -> 32)
  - `Qatar.m3u`: -1 (47 -> 46)
  - `Romania.m3u`: -7 (223 -> 216)
  - `Russia.m3u`: -25 (387 -> 362)
  - `San_Marino.m3u`: -2 (2 -> 0)
  - `Saudi_Arabia.m3u`: -5 (69 -> 64)
  - `Serbia.m3u`: -1 (34 -> 33)
  - `Singapore.m3u`: -1 (32 -> 31)
  - `Slovakia.m3u`: -2 (57 -> 55)
  - `South_Korea.m3u`: -12 (260 -> 248)
  - `Spain.m3u`: -20 (658 -> 638)
  - `Sri_Lanka.m3u`: -1 (9 -> 8)
  - `Sudan.m3u`: -1 (3 -> 2)
  - `Thailand.m3u`: -1 (92 -> 91)
  - `Turkey.m3u`: -17 (191 -> 174)
  - `UK.m3u`: -15 (975 -> 960)
  - `USA.m3u`: -71 (5774 -> 5704)
  - `Uganda.m3u`: -1 (16 -> 15)
  - `Ukraine.m3u`: -1 (101 -> 100)
  - `United_Arab_Emirates.m3u`: -4 (63 -> 59)
  - `Uruguay.m3u`: -1 (9 -> 8)
  - `Venezuela.m3u`: -3 (68 -> 65)
  - `Vietnam.m3u`: -6 (62 -> 56)
  - `Western_Sahara.m3u`: -1 (4 -> 3)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 4 | 9800 |
| `epg.provider.plex.tv` | 0 | 3526 |
| `i.mjh.nz` | 83 | 41 |
| `l.cztvcloud.com` | 0 | 58 |
| `94.130.33.171:8089` | 0 | 38 |
| `rundle.tv` | 0 | 36 |
| `ncdn.telewebion.ir` | 32 | 0 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `live.antenna-tv.com` | 0 | 17 |
| `194.213.121.1:4321` | 0 | 16 |
| `58.136.40.226:9981` | 0 | 14 |
| `cityeden.catcast.tv` | 0 | 14 |
| `64b16f23efbee.streamlock.net` | 1 | 12 |
| `live-fi.tvkaista.net` | 13 | 0 |
| `58bd5b7a98e04.streamlock.net` | 13 | 0 |
| `cdn4.skygo.mn` | 13 | 0 |
| `121.149.218.55:9981` | 0 | 12 |
| `138.201.201.47` | 0 | 12 |
| `cdn.vegasplus.us` | 0 | 12 |
| `wdrlokalzeit.akamaized.net` | 11 | 0 |
| `streaming-live.rtp.pt` | 10 | 0 |
| `2-fss-2.streamhoster.com` | 10 | 0 |
| `159.196.84.125:9981` | 0 | 10 |
| `cloudfront44.lexanetwork.com:1344` | 7 | 2 |
| `raw.githubusercontent.com` | 9 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Jordan Tourism (1080p) | variant HTTP 404 | `https://playlist.fasttvcdn.com/pl/cc0blorawy1ibohhrupraa/Tourism/playlist.m3u8` |
| Travel Channel | playlist only, HTTP 404 | `https://streamer.fibernet-tv.com/TRAVEL-1410/index.m3u8` |
| South Park: Cartman Collection (Backup 4) | HTTP 404 | `https://jmp2.uk/plu-65df4934f7f0af0008c32545.m3u8` |
| South Park: Kenny Collection (Backup 4) | HTTP 404 | `https://jmp2.uk/plu-65df47f428730900089f83ac.m3u8` |
| Anibox | variant HTTP 404 | `https://live-th10.myjktv.com/watch/live.m3u8?video=childrens_tv_540&sid=wFdJ4QMT2oZBXwymF3VHa465rjFtIHKl4GKeb8tA&secret=%5Bredacted%5D&time=1771648802` |
| A&E Latin America (Backup 2) | HTTP 404 | `http://190.93.224.42/AYE/index.m3u8` |
| History & Warfare (Backup 1) | playlist only, HTTP 404 | `https://i.mjh.nz/.r/10-historyandwarfare.m3u8` |
| ABTV Bariloche | HTTP 404 | `https://videostream.shockmedia.com.ar/hls/abtvbariloche/abtvbariloche.m3u8` |
| Bragado TV | HTTP 404 | `https://vivo.solumedia.com:19360/bragadato/bragadato.m3u8` |
| Canal 4 Teleaire | HTTP 404 | `https://stmvideo6.livecastv.com/canal4/canal4/playlist.m3u8` |
| Canal 5 Santa Fe (240p) | HTTP 404 | `https://stream.arcast.com.ar/c5sf/c5sf/playlist.m3u8` |
| Canal 2 de Ushuaia (1080p) | empty HLS playlist | `https://nd106.republicaservers.com:4433/hls/c6611/index.m3u8` |
| Expo Channel (360p) | variant HTTP dns lookup failed | `https://tvsnhlslivetest.akamaized.net/hls/live/2034711/EXPO-MSL4/master.m3u8` |
| 10 Peach | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-nsw.m3u8` |
| 2GB Sydney (1080p) | variant HTTP 404 | `https://2gblive.akamaized.net/hls/live/2033805/2GB/index.m3u8` |
| 3AW Melbourne (1080p) | variant HTTP 404 | `https://3awlive.akamaized.net/hls/live/2032295/3AW/index.m3u8` |
| 6PR Perth (1080p) | variant HTTP 404 | `https://6prlive.akamaized.net/hls/live/2033806/6PR/index.m3u8` |
| Red Bull TV SD (1080p) | variant HTTP 404 | `https://rbmn-live.akamaized.net/hls/live/590964/BoRB-AT/master.m3u8` |
| Servus TV Ⓖ | variant HTTP 404 | `https://rbmn-live.akamaized.net/hls/live/2002825/geoSTVATweb/master.m3u8` |
| Me TV | connection refused | `http://103.175.242.10:8080/metv/index.m3u8` |
| Belros Ⓢ | playlist only, HTTP 404 | `https://live2.mediacdn.ru/sr1/tro/playlist.m3u8` |
| Bouke (504p) | HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/e1ccc6aa/index.m3u8` |
| Tele MB | playlist only, HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/d14f1e64/index.m3u8` |
| ACTV (Belgium) (504p) | HTTP 404 | `https://dlgt0tdl2hpq3.cloudfront.net/rtbf/clr-rtbf/4db788c7/index.m3u8` |
| Channel 82 | variant HTTP 403 | `https://service.webvideocore.net/CL1olYogIrDWvwqiIKK7eBmnWbRkKKsu3nqabm9GlX02JOj3CDNXzodJMDEN2dk3/a_bq9clxfbupwg.m3u8` |
