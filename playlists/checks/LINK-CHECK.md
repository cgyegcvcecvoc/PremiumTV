# Deep link check

- **Run:** 1:13 AM nightly deep check (catch-up +14h 06m) (`20270101T204926Z-3843`)
- **Started:** 2027-01-01T20:49:26Z  |  **Finished:** 2027-01-01T21:18:56Z  |  **Duration:** 1770.7s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 23887 from 47907 playlist entries in 179 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33397 | 69.7% | answered with playable media |
| offline | 300 | 0.6% | confirmed dead - removed when patching |
| unreachable | 13862 | 28.9% | timeout or server error - kept, may recover |
| blocked | 348 | 0.7% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23667 | 16584 | 63 | 6847 | 173 | 0 |
| `playlists/AE_Channels.m3u` | 354 | 193 | 1 | 158 | 2 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 3 | 0 | 0 | 1 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 158 | 156 | 1 | 1 | 0 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 534 | 218 | 10 | 306 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 200 | 52 | 0 | 148 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 99 | 63 | 1 | 3 | 32 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 21 | 12 | 0 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 26 | 26 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 9 | 7 | 1 | 1 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 79 | 78 | 1 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 330 | 190 | 6 | 133 | 1 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 69 | 69 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 18 | 15 | 0 | 3 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 11 | 10 | 1 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 909 | 490 | 0 | 410 | 9 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 199 | 186 | 8 | 4 | 1 | 0 |
| `playlists/countries/China.m3u` | 125 | 116 | 1 | 6 | 2 | 0 |
| `playlists/countries/Colombia.m3u` | 129 | 126 | 1 | 1 | 1 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 67 | 66 | 0 | 1 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 15 | 14 | 1 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 4 | 2 | 2 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 13 | 1 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 132 | 128 | 2 | 2 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 5 | 4 | 1 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 138 | 21 | 0 | 116 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 234 | 224 | 5 | 5 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 66 | 65 | 0 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 15 | 14 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 25 | 25 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 41 | 41 | 0 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 685 | 397 | 1 | 272 | 15 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 559 | 214 | 1 | 343 | 1 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 8 | 0 | 1 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 106 | 104 | 0 | 1 | 1 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 35 | 35 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 61 | 61 | 0 | 0 | 0 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 12 | 6 | 0 | 5 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 122 | 117 | 1 | 4 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1587 | 1387 | 13 | 185 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 103 | 94 | 3 | 6 | 0 | 0 |
| `playlists/countries/International.m3u` | 4106 | 2821 | 79 | 1204 | 2 | 0 |
| `playlists/countries/Iran.m3u` | 86 | 85 | 1 | 0 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 65 | 65 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 31 | 26 | 1 | 4 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 97 | 92 | 5 | 0 | 0 | 0 |
| `playlists/countries/Italy.m3u` | 747 | 567 | 6 | 171 | 3 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 10 | 9 | 1 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 22 | 19 | 2 | 0 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 14 | 11 | 0 | 2 | 1 | 0 |
| `playlists/countries/Kenya.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kosovo.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kuwait.m3u` | 13 | 12 | 1 | 0 | 0 | 0 |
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
| `playlists/countries/Mexico.m3u` | 528 | 249 | 2 | 277 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 77 | 77 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 3 | 0 | 2 | 4 | 0 |
| `playlists/countries/Morocco.m3u` | 13 | 12 | 1 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 13 | 1 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 152 | 149 | 1 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Niger.m3u` | 2 | 0 | 2 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 37 | 36 | 1 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 144 | 24 | 0 | 120 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 8 | 4 | 1 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 85 | 83 | 2 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 51 | 50 | 0 | 1 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 181 | 175 | 4 | 1 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 13 | 12 | 0 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 134 | 130 | 0 | 4 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 81 | 76 | 5 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 32 | 30 | 0 | 0 | 2 | 0 |
| `playlists/countries/Qatar.m3u` | 46 | 45 | 0 | 1 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 222 | 201 | 1 | 19 | 1 | 0 |
| `playlists/countries/Russia.m3u` | 366 | 344 | 3 | 18 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 66 | 64 | 0 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 32 | 30 | 1 | 0 | 1 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 52 | 51 | 0 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 25 | 21 | 0 | 0 | 4 | 0 |
| `playlists/countries/South_Korea.m3u` | 250 | 91 | 0 | 159 | 0 | 0 |
| `playlists/countries/Spain.m3u` | 649 | 376 | 16 | 256 | 1 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 8 | 6 | 0 | 2 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 417 | 58 | 1 | 358 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 47 | 0 | 176 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 92 | 83 | 1 | 8 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 7 | 3 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 176 | 169 | 3 | 3 | 1 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 900 | 538 | 2 | 356 | 4 | 0 |
| `playlists/countries/USA.m3u` | 5656 | 3837 | 27 | 1725 | 67 | 0 |
| `playlists/countries/Uganda.m3u` | 15 | 15 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 100 | 92 | 0 | 8 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 59 | 58 | 0 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 8 | 7 | 1 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 69 | 68 | 0 | 1 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 60 | 58 | 0 | 0 | 2 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Patches applied

- Removed **300** confirmed-dead links across **53** playlists (working ratio 69.7%).
  - `PremiumTV.m3u`: -63 (23667 -> 23604)
  - `AE_Channels.m3u`: -1 (354 -> 353)
  - `Argentina.m3u`: -1 (158 -> 157)
  - `Australia.m3u`: -10 (534 -> 524)
  - `Bangladesh.m3u`: -1 (99 -> 98)
  - `Benin.m3u`: -1 (9 -> 8)
  - `Bolivia.m3u`: -1 (79 -> 78)
  - `Brazil.m3u`: -6 (330 -> 324)
  - `Cameroon.m3u`: -1 (11 -> 10)
  - `Chile.m3u`: -8 (199 -> 191)
  - `China.m3u`: -1 (125 -> 124)
  - `Colombia.m3u`: -1 (129 -> 128)
  - `Croatia.m3u`: -1 (15 -> 14)
  - `Cuba.m3u`: -2 (4 -> 2)
  - `Cyprus.m3u`: -1 (14 -> 13)
  - `Czechia.m3u`: -2 (132 -> 130)
  - `DR_Congo.m3u`: -1 (5 -> 4)
  - `Dominican_Republic.m3u`: -5 (234 -> 229)
  - `France.m3u`: -1 (685 -> 684)
  - `Germany.m3u`: -1 (559 -> 558)
  - `Hungary.m3u`: -1 (122 -> 121)
  - `Iceland.m3u`: -1 (4 -> 3)
  - `India.m3u`: -13 (1587 -> 1574)
  - `Indonesia.m3u`: -3 (103 -> 100)
  - `International.m3u`: -79 (4106 -> 4027)
  - `Iran.m3u`: -1 (86 -> 85)
  - `Ireland.m3u`: -1 (31 -> 30)
  - `Israel.m3u`: -5 (97 -> 92)
  - `Italy.m3u`: -6 (747 -> 741)
  - `Ivory_Coast.m3u`: -1 (10 -> 9)
  - `Japan.m3u`: -2 (22 -> 20)
  - `Kuwait.m3u`: -1 (13 -> 12)
  - `Mexico.m3u`: -2 (528 -> 526)
  - `Morocco.m3u`: -1 (13 -> 12)
  - `Myanmar.m3u`: -1 (14 -> 13)
  - `Netherlands.m3u`: -1 (152 -> 151)
  - `Niger.m3u`: -2 (2 -> 0)
  - `Nigeria.m3u`: -1 (37 -> 36)
  - `Oman.m3u`: -1 (8 -> 7)
  - `Pakistan.m3u`: -2 (85 -> 83)
  - `Peru.m3u`: -4 (181 -> 177)
  - `Portugal.m3u`: -5 (81 -> 76)
  - `Romania.m3u`: -1 (222 -> 221)
  - `Russia.m3u`: -3 (366 -> 363)
  - `Singapore.m3u`: -1 (32 -> 31)
  - `Spain.m3u`: -16 (649 -> 633)
  - `Sweden.m3u`: -1 (417 -> 416)
  - `Tanzania.m3u`: -1 (4 -> 3)
  - `Thailand.m3u`: -1 (92 -> 91)
  - `Turkey.m3u`: -3 (176 -> 173)
  - `UK.m3u`: -2 (900 -> 898)
  - `USA.m3u`: -27 (5656 -> 5630)
  - `Uruguay.m3u`: -1 (8 -> 7)

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 4 | 10341 |
| `epg.provider.plex.tv` | 2 | 3017 |
| `i.mjh.nz` | 43 | 18 |
| `rundle.tv` | 0 | 55 |
| `line.iptvhunt.com:80` | 0 | 44 |
| `94.130.33.171:8089` | 0 | 38 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `m3usmart4k.gojo45749.workers.dev` | 0 | 18 |
| `rtvelivestream.rtve.es` | 18 | 0 |
| `138.201.201.47` | 0 | 16 |
| `58.136.40.226:9981` | 0 | 14 |
| `tvsen6.aynaott.com` | 12 | 2 |
| `main.light-ott.net:80` | 0 | 14 |
| `cityeden.catcast.tv` | 0 | 14 |
| `ztnr.rtve.es` | 13 | 0 |
| `121.149.218.55:9981` | 0 | 12 |
| `live.antenna-tv.com` | 0 | 12 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `streaming-live.rtp.pt` | 10 | 0 |
| `video-auth1.iol.pt` | 10 | 0 |
| `tvsen3.aynaott.com` | 8 | 0 |
| `redirector.rudo.video` | 4 | 4 |
| `senadolive.akamaized.net` | 8 | 0 |
| `cdn.pishow.tv` | 7 | 0 |
| `tvsen5.aynaott.com` | 6 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| Esport3 Originals (1080p) [Not 24/7] | playlist only, HTTP 403 | `https://directes-tv-int.3catdirectes.cat/live-content/esport3-hls/master.m3u8` |
| HGTV | HTTP 404 | `https://tvsen3.aynaott.com/Ge23xfY5/index.m3u8` |
| Holiday Fireplace Vibes | playlist only, HTTP 403 | `https://jmp2.uk/stvp-SE4100003FD` |
| The Travel Channel | HTTP 404 | `https://tvsen6.aynaott.com/travelxpe5hsrt6/index.m3u8` |
| Fox Business | HTTP 404 | `https://tvsen6.aynaott.com/foxbusineSRBT45/index.m3u8` |
| 24 Hours in A&E | playlist only, HTTP 403 | `https://i.mjh.nz/.r/cas39-fast.m3u8` |
| El Trece (Backup 1) | empty HLS playlist | `https://live-01-02-eltrece.vodgc.net/eltrecetv/index.m3u8` |
| 10 HD | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10-nsw.m3u8` |
| 7bravo (Backup 1) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7bravo-fast.m3u8` |
| 7flix (Backup 1) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7flix-mel.m3u8` |
| 7mate (Backup 1) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7mate-ade.m3u8` |
| 7mate (Backup 2) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/7mate-per.m3u8` |
| Independent TV | empty response | `http://premiumtvs.space/live/YqXTywueEV/damp2purchase/423.ts` |
| Benin TV Junior (720p) | playlist only, HTTP 404 | `https://srtblive.streamakaci.tv/ortb/ortb2-multi/playlist_dvr.m3u8` |
| TV Latina (1080p) | HTTP 404 | `https://castv10.plugstreaming.com:19360/redtv/redtv.m3u8` |
| NickOnline Bob Esponja (720p) [Not 24/7] | html page, not a stream | `https://bob.x1co.com.br/hls/stream.m3u8` |
| NickOnline HD (720p) | html page, not a stream | `https://x1co.com.br/hls/stream.m3u8` |
| Telecine Cult | HTTP 404 | `http://45.185.15.154:9080/stream/64/index.m3u8` |
| Telecine Fun | HTTP 404 | `http://45.185.15.154:9080/stream/63/index.m3u8` |
| Telecine Premium | HTTP 404 | `http://45.185.15.154:9080/stream/28/index.m3u8` |
| Afrique Media (720p) | variant HTTP 403 | `https://cloud.odysee.live/content/fe06b3cdc9412e359368b2455b6ea5e93856e382/master.m3u8` |
| El Pingüino TV | playlist only, HTTP 404 | `https://redirector.rudo.video/hls-video/339f69c6122f6d8f4574732c235f09b7683e31a5/pinguinotv/pinguinotv.smil/playlist.m3u8` |
| TV5 Linares (720p) | HTTP 404 | `https://v1.tustreaming.cl/tv5linares/index.m3u8` |
| UATV (Backup 1) | HTTP 404 | `https://unlimited6-cl.dps.live/uatv/uatv.smil/playlist.m3u8` |
| Radio Ancoa TV (720p) | HTTP 404 | `https://v2.tustreaming.cl/radioancoatv/index.m3u8` |
