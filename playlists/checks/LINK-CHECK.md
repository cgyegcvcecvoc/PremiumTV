# Deep link check

- **Run:** manual deep check (`20270101T062550Z-3112`)
- **Started:** 2027-01-01T06:25:50Z  |  **Finished:** 2027-01-01T06:56:31Z  |  **Duration:** 1841.0s
- **Mode:** deep (playlist + segment probe)
- **Unique links checked:** 23493 from 47246 playlist entries in 180 playlists

| Result | Links | Share | Meaning |
|---|---:|---:|---|
| working | 33458 | 70.8% | answered with playable media |
| offline | 154 | 0.3% | confirmed dead - removed when patching |
| unreachable | 13264 | 28.1% | timeout or server error - kept, may recover |
| blocked | 370 | 0.8% | HTTP 401/403/451 - needs auth or is geo-blocked |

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
| `playlists/PremiumTV.m3u` | 23414 | 16601 | 56 | 6573 | 184 | 0 |
| `playlists/AE_Channels.m3u` | 341 | 230 | 0 | 110 | 1 | 0 |
| `playlists/countries/Afghanistan.m3u` | 8 | 8 | 0 | 0 | 0 | 0 |
| `playlists/countries/Albania.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Algeria.m3u` | 4 | 3 | 0 | 0 | 1 | 0 |
| `playlists/countries/Andorra.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Angola.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Antigua_and_Barbuda.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Arab_World.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Argentina.m3u` | 159 | 155 | 1 | 0 | 3 | 0 |
| `playlists/countries/Armenia.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Aruba.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Australia.m3u` | 546 | 166 | 7 | 373 | 0 | 0 |
| `playlists/countries/Austria.m3u` | 200 | 53 | 0 | 147 | 0 | 0 |
| `playlists/countries/Azerbaijan.m3u` | 31 | 31 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahamas.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bahrain.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bangladesh.m3u` | 99 | 65 | 3 | 0 | 31 | 0 |
| `playlists/countries/Barbados.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belarus.m3u` | 21 | 12 | 0 | 9 | 0 | 0 |
| `playlists/countries/Belgium.m3u` | 28 | 28 | 0 | 0 | 0 | 0 |
| `playlists/countries/Belize.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Benin.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Bolivia.m3u` | 73 | 73 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bosnia_and_Herzegovina.m3u` | 8 | 6 | 1 | 1 | 0 | 0 |
| `playlists/countries/Brazil.m3u` | 328 | 196 | 0 | 130 | 2 | 0 |
| `playlists/countries/British_Virgin_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Bulgaria.m3u` | 68 | 68 | 0 | 0 | 0 | 0 |
| `playlists/countries/Burkina_Faso.m3u` | 3 | 2 | 0 | 1 | 0 | 0 |
| `playlists/countries/Burundi.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cambodia.m3u` | 18 | 15 | 0 | 3 | 0 | 0 |
| `playlists/countries/Cameroon.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Canada.m3u` | 930 | 427 | 2 | 491 | 10 | 0 |
| `playlists/countries/Cape_Verde.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Caribbean_Netherlands.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chad.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Chile.m3u` | 202 | 193 | 6 | 3 | 0 | 0 |
| `playlists/countries/China.m3u` | 120 | 114 | 0 | 6 | 0 | 0 |
| `playlists/countries/Colombia.m3u` | 132 | 128 | 2 | 1 | 1 | 0 |
| `playlists/countries/Costa_Rica.m3u` | 59 | 57 | 2 | 0 | 0 | 0 |
| `playlists/countries/Croatia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cuba.m3u` | 3 | 2 | 1 | 0 | 0 | 0 |
| `playlists/countries/Curacao.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Cyprus.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Czechia.m3u` | 131 | 130 | 1 | 0 | 0 | 0 |
| `playlists/countries/DR_Congo.m3u` | 4 | 3 | 1 | 0 | 0 | 0 |
| `playlists/countries/Denmark.m3u` | 138 | 20 | 0 | 117 | 1 | 0 |
| `playlists/countries/Dominican_Republic.m3u` | 230 | 227 | 0 | 3 | 0 | 0 |
| `playlists/countries/Ecuador.m3u` | 66 | 64 | 1 | 1 | 0 | 0 |
| `playlists/countries/Egypt.m3u` | 15 | 14 | 0 | 0 | 1 | 0 |
| `playlists/countries/El_Salvador.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Equatorial_Guinea.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Estonia.m3u` | 32 | 32 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ethiopia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Faroe_Islands.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Finland.m3u` | 41 | 41 | 0 | 0 | 0 | 0 |
| `playlists/countries/France.m3u` | 687 | 389 | 0 | 283 | 15 | 0 |
| `playlists/countries/French_Guiana.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Gambia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Georgia.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Germany.m3u` | 572 | 234 | 0 | 338 | 0 | 0 |
| `playlists/countries/Ghana.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Greece.m3u` | 104 | 102 | 0 | 0 | 2 | 0 |
| `playlists/countries/Guadeloupe.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guam.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guatemala.m3u` | 36 | 36 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guinea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Guyana.m3u` | 10 | 9 | 0 | 1 | 0 | 0 |
| `playlists/countries/Haiti.m3u` | 7 | 6 | 1 | 0 | 0 | 0 |
| `playlists/countries/Honduras.m3u` | 59 | 58 | 1 | 0 | 0 | 0 |
| `playlists/countries/Hong_Kong.m3u` | 10 | 6 | 0 | 3 | 1 | 0 |
| `playlists/countries/Hungary.m3u` | 119 | 118 | 0 | 1 | 0 | 0 |
| `playlists/countries/Iceland.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/India.m3u` | 1577 | 1377 | 9 | 189 | 2 | 0 |
| `playlists/countries/Indonesia.m3u` | 111 | 104 | 0 | 7 | 0 | 0 |
| `playlists/countries/International.m3u` | 3812 | 2845 | 33 | 932 | 2 | 0 |
| `playlists/countries/Iran.m3u` | 83 | 81 | 1 | 1 | 0 | 0 |
| `playlists/countries/Iraq.m3u` | 63 | 62 | 1 | 0 | 0 | 0 |
| `playlists/countries/Ireland.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Israel.m3u` | 98 | 93 | 0 | 0 | 5 | 0 |
| `playlists/countries/Italy.m3u` | 735 | 560 | 0 | 172 | 3 | 0 |
| `playlists/countries/Ivory_Coast.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Jamaica.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Japan.m3u` | 20 | 19 | 0 | 0 | 1 | 0 |
| `playlists/countries/Jordan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Kazakhstan.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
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
| `playlists/countries/Mexico.m3u` | 525 | 242 | 0 | 283 | 0 | 0 |
| `playlists/countries/Moldova.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Monaco.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mongolia.m3u` | 79 | 79 | 0 | 0 | 0 | 0 |
| `playlists/countries/Montenegro.m3u` | 9 | 6 | 0 | 0 | 3 | 0 |
| `playlists/countries/Morocco.m3u` | 11 | 11 | 0 | 0 | 0 | 0 |
| `playlists/countries/Mozambique.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Myanmar.m3u` | 14 | 14 | 0 | 0 | 0 | 0 |
| `playlists/countries/Namibia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nepal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Netherlands.m3u` | 151 | 149 | 0 | 1 | 1 | 0 |
| `playlists/countries/New_Zealand.m3u` | 23 | 23 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nicaragua.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Nigeria.m3u` | 35 | 35 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Korea.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/North_Macedonia.m3u` | 12 | 12 | 0 | 0 | 0 | 0 |
| `playlists/countries/Norway.m3u` | 94 | 24 | 0 | 70 | 0 | 0 |
| `playlists/countries/Oman.m3u` | 7 | 4 | 0 | 3 | 0 | 0 |
| `playlists/countries/Pakistan.m3u` | 85 | 84 | 1 | 0 | 0 | 0 |
| `playlists/countries/Palestine.m3u` | 22 | 22 | 0 | 0 | 0 | 0 |
| `playlists/countries/Panama.m3u` | 16 | 15 | 0 | 1 | 0 | 0 |
| `playlists/countries/Papua_New_Guinea.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Paraguay.m3u` | 47 | 47 | 0 | 0 | 0 | 0 |
| `playlists/countries/Peru.m3u` | 173 | 166 | 2 | 4 | 1 | 0 |
| `playlists/countries/Philippines.m3u` | 14 | 13 | 0 | 1 | 0 | 0 |
| `playlists/countries/Poland.m3u` | 135 | 132 | 0 | 3 | 0 | 0 |
| `playlists/countries/Portugal.m3u` | 72 | 70 | 2 | 0 | 0 | 0 |
| `playlists/countries/Puerto_Rico.m3u` | 31 | 28 | 0 | 0 | 3 | 0 |
| `playlists/countries/Qatar.m3u` | 45 | 45 | 0 | 0 | 0 | 0 |
| `playlists/countries/Republic_of_the_Congo.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Romania.m3u` | 220 | 216 | 0 | 4 | 0 | 0 |
| `playlists/countries/Russia.m3u` | 363 | 342 | 3 | 17 | 1 | 0 |
| `playlists/countries/Rwanda.m3u` | 10 | 10 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Kitts_and_Nevis.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saint_Lucia.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Saudi_Arabia.m3u` | 64 | 61 | 1 | 0 | 2 | 0 |
| `playlists/countries/Senegal.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Serbia.m3u` | 33 | 33 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sierra_Leone.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Singapore.m3u` | 31 | 27 | 0 | 0 | 4 | 0 |
| `playlists/countries/Sint_Maarten.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/Slovakia.m3u` | 55 | 53 | 1 | 1 | 0 | 0 |
| `playlists/countries/Slovenia.m3u` | 4 | 4 | 0 | 0 | 0 | 0 |
| `playlists/countries/Somalia.m3u` | 5 | 5 | 0 | 0 | 0 | 0 |
| `playlists/countries/South_Africa.m3u` | 24 | 21 | 0 | 0 | 3 | 0 |
| `playlists/countries/South_Korea.m3u` | 253 | 95 | 2 | 154 | 2 | 0 |
| `playlists/countries/Spain.m3u` | 634 | 363 | 0 | 271 | 0 | 0 |
| `playlists/countries/Sri_Lanka.m3u` | 7 | 6 | 0 | 1 | 0 | 0 |
| `playlists/countries/Sudan.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Suriname.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Sweden.m3u` | 354 | 59 | 0 | 295 | 0 | 0 |
| `playlists/countries/Switzerland.m3u` | 223 | 56 | 0 | 167 | 0 | 0 |
| `playlists/countries/Syria.m3u` | 11 | 10 | 0 | 1 | 0 | 0 |
| `playlists/countries/Taiwan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tajikistan.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tanzania.m3u` | 4 | 2 | 2 | 0 | 0 | 0 |
| `playlists/countries/Thailand.m3u` | 90 | 83 | 0 | 7 | 0 | 0 |
| `playlists/countries/Togo.m3u` | 6 | 2 | 0 | 0 | 4 | 0 |
| `playlists/countries/Trinidad_and_Tobago.m3u` | 6 | 6 | 0 | 0 | 0 | 0 |
| `playlists/countries/Tunisia.m3u` | 7 | 7 | 0 | 0 | 0 | 0 |
| `playlists/countries/Turkey.m3u` | 172 | 165 | 1 | 4 | 2 | 0 |
| `playlists/countries/Turkmenistan.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/UK.m3u` | 952 | 528 | 0 | 415 | 9 | 0 |
| `playlists/countries/USA.m3u` | 5692 | 3965 | 3 | 1657 | 67 | 0 |
| `playlists/countries/Uganda.m3u` | 16 | 16 | 0 | 0 | 0 | 0 |
| `playlists/countries/Ukraine.m3u` | 99 | 92 | 0 | 7 | 0 | 0 |
| `playlists/countries/United_Arab_Emirates.m3u` | 59 | 57 | 1 | 0 | 1 | 0 |
| `playlists/countries/Uruguay.m3u` | 9 | 9 | 0 | 0 | 0 | 0 |
| `playlists/countries/Uzbekistan.m3u` | 24 | 24 | 0 | 0 | 0 | 0 |
| `playlists/countries/Vatican_City.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |
| `playlists/countries/Venezuela.m3u` | 66 | 62 | 4 | 0 | 0 | 0 |
| `playlists/countries/Vietnam.m3u` | 56 | 56 | 0 | 0 | 0 | 0 |
| `playlists/countries/Western_Sahara.m3u` | 3 | 3 | 0 | 0 | 0 | 0 |
| `playlists/countries/Yemen.m3u` | 2 | 2 | 0 | 0 | 0 | 0 |
| `playlists/countries/Zimbabwe.m3u` | 1 | 1 | 0 | 0 | 0 | 0 |

## Hosts with the most failing links

| Host | Offline | Unreachable |
|---|---:|---:|
| `jmp2.uk` | 0 | 9367 |
| `epg.provider.plex.tv` | 0 | 3530 |
| `i.mjh.nz` | 36 | 6 |
| `94.130.33.171:8089` | 0 | 38 |
| `159.196.84.125:9981` | 0 | 36 |
| `live.antenna-tv.com` | 0 | 28 |
| `samitaorigin.tangotv.in` | 16 | 6 |
| `ngtrk.dc.beltelecom.by` | 0 | 18 |
| `58.136.40.226:9981` | 0 | 14 |
| `138.201.201.47` | 0 | 14 |
| `64b16f23efbee.streamlock.net` | 0 | 12 |
| `l.cztvcloud.com` | 2 | 4 |
| `live-evg5.tv360.bitel.com.pe` | 0 | 6 |
| `121.149.218.55:9981` | 0 | 6 |
| `m3usmart4k.gojo45749.workers.dev` | 0 | 6 |
| `video-auth1.iol.pt` | 6 | 0 |
| `livenew.bingchengxinwen.cn` | 0 | 4 |
| `rundle.tv` | 0 | 4 |
| `video.detik.com` | 0 | 4 |
| `359.tangi.st` | 0 | 4 |
| `tls-cl.cdnz.cl` | 4 | 0 |
| `204.15.194.229:5004` | 0 | 4 |
| `d39g1vxj2ef6in.cloudfront.net` | 0 | 4 |
| `vs20.live.opencaster.com` | 4 | 0 |
| `streaming-live.rtp.pt` | 4 | 0 |

## Sample of confirmed-dead links

| Channel | Reason | URL |
|---|---|---|
| FON TV (1080p) | empty HLS playlist | `https://fonstreams.mediacdn.ru/stream/fontvclear/playlist.m3u8` |
| Nasha Tema (1080p) | empty HLS playlist | `https://fonbet.mediacdn.ru/live/nashatema/playlist.m3u8` |
| ABTelevision (720p) | HTTP 404 | `https://live-evg8.tv360.bitel.com.pe/bitel/abctelevisionSRT/playlist.m3u8` |
| Al Qamar TV (1080p) | HTTP 404 | `https://streamer3.premio.link/alqamar/playlist.m3u8` |
| Canal 1 Nuble (1080p) | HTTP 404 | `https://tls-cl.cdnz.cl/canal21tv/live/playlist.m3u8` |
| Azahares Radiovisual Multimedia (720p) | HTTP 404 | `https://streamyes.alsolnet.com/azaharesfm/live/playlist.m3u8` |
| Seven (Backup 5) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/seven-syd.m3u8` |
| You TV (Backup 1) | playlist only, HTTP 404 | `https://i.mjh.nz/.r/10-youtv.m3u8` |
| 10 Comedy (Backup 1) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-qld.m3u8` |
| 10 Comedy (Backup 2) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-sa.m3u8` |
| 10 Comedy (Backup 3) | playlist only, HTTP 403 | `https://i.mjh.nz/.r/10peach-vic.m3u8` |
| Independent TV | empty response | `http://premiumtvs.space/live/YqXTywueEV/damp2purchase/423.ts` |
| Somoy TV | empty response | `https://rgkkw.live/live/1Aoen7elp5/IgMJ60tmAa/422.ts` |
| Channel 9 (Backup 4) | HTTP 404 | `https://tvsen6.aynaott.com/kajlsd57jnzxyo/index.m3u8` |
| RTRS plus (576p) [Not 24/7] | playlist only, HTTP 403 | `https://pluslive.rtrs.tv/plus/plus/playlist.m3u8` |
| PLEX TV (720p) | HTTP 404 | `http://connectiktv.ddns.net:5000/plextv/@plextv/playlist.m3u8` |
| CTV Nature Channel | playlist only, HTTP 302 | `http://platinumxmedia.xyz/live/Tagtech2873/RwCXuUgkg8g5/1338.m3u8` |
| BBC First | empty response | `http://restream-live.realiptv.to:8080/live/ZpxV0yGw0V/U8oTAXxY9I/698467.m3u8` |
| Canal 1 Nuble (1080p) | HTTP 404 | `https://tls-cl.cdnz.cl/canal21tv/live/playlist.m3u8` |
| Mas Radio TV (1080p) | connection refused | `https://iptv.intersurtv.cl/intersur_mauletv/index.m3u8` |
| Radio Nuble (720p) | HTTP 404 | `https://tv.telselec.cl:3376/live/nublefmlive.m3u8` |
| La Nuestra (1080p) | playlist only, HTTP 404 | `https://redirector.rudo.video/hls-video/339f69c6122f6d8f4574732c235f09b7683e31a5/ln/ln.smil/playlist.m3u8` |
| ISA TV (1080p) | HTTP 404 | `https://scl.edge.grupoz.cl/isatv/live/playlist.m3u8` |
| Soona TV | HTTP 404 | `https://vs20.live.opencaster.com/soonatv_a1a564a9/index.m3u8` |
| Veo Television | HTTP 404 | `https://movil.ejeserver.com/live/veotv.m3u8` |
