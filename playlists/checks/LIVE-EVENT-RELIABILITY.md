# Live-event reliability audit

- **Scrape snapshot:** 2026-12-05T20:09:27Z
- **Scrape run:** `20261205T200042Z-3036` — health check completed
- **Exact-URL evidence:** available
- **Policy:** 3 confirmed, distinct feeds per fixture (two primaries + one dedicated backup), across at least 2 origin families
- **Fixtures meeting policy:** 2/62
- **Fixtures with a redundancy deficit:** 60

> Duplicate URLs count once. Provider labels, origin families, and ingest source files are reported separately; a mirror of the same feed is never padded into another backup.

| Fixture | Confirmed feeds | Primaries | Dedicated backup | Origins | Providers | Ingest sources | Result |
|---|---:|---|---|---:|---|---|---|
| LASK Linz vs. Rapid Vienna (AUT 1) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Beerschot VA vs. Genk (Belgium Cup) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| RAAL La Louviere vs. Standard Liege (Belgium Cup) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Conah Walker vs. Alexis Rocha (Boxing) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Buffalo vs. Toledo (College Football) | 2/2 | 2/2 | 0/1 | 2 | FAWA, ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Fresno St. vs. Southern Univ. (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9-events | **DEFICIT** |
| Marquette vs. Wisconsin (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Miami FL vs. Wake Forest (College Football) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Miami Hurricanes vs. Wake Forest (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Michigan State vs. Drake (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9-events | **DEFICIT** |
| Michigan Wolverines vs. Oklahoma Sooners (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| New Mexico vs. New Mexico St (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Northwestern Wildcats vs. Indiana Hoosiers (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Notre Dame vs. TCU (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Section Paloise vs. Stade Francais Paris (France Rugby Top14) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Hertha Berlin vs. Hannover (GER 2) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Faroe Islands W vs. Ukraine W (Handball EHF Euro Women) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Hungary W vs. Slovenia W (Handball EHF Euro Women) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| NEC Nijmegen vs. Sparta Rotterdam (NED 1) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| PSV Eindhoven vs. AZ Alkmaar (NED 1) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Boston Bruins vs. Detroit Red Wings (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9, doms9-events | **PASS** |
| Columbus Blue Jackets vs. Nashville Predators (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9, doms9-events | **PASS** |
| Florida Panthers vs. Montreal Canadiens (NHL Hockey) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Montréal Canadiens vs. Florida Panthers (NHL Hockey) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Pittsburgh Penguins vs. New Jersey Devils (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9, doms9-events | **DEFICIT** |
| Washington Capitals vs. Calgary Flames (NHL Hockey) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9-events | **DEFICIT** |
| FC Porto vs. Santa Clara (POR 1) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Al Ahly Tripoli vs. FAR Rabat (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Angers vs. AS Monaco (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9, doms9-events | **DEFICIT** |
| AZ Alkmaar vs. PSV (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Barcelona vs. Celta Vigo (Soccer) | 2/2 | 2/2 | 0/1 | 1 | FUTBOLX | doms9-events | **DEFICIT** |
| Barrow vs. Kidderminster (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Brentford vs. Man City (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9-events | **DEFICIT** |
| Brentford vs. Manchester City (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9-events | **DEFICIT** |
| FC Barcelona vs. Celta Vigo (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA | doms9-events | **DEFICIT** |
| Fortuna Sittard vs. PEC Zwolle (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| GKS Katowice vs. Legia Warsaw (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Hannover vs. Hertha Berlin (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Juve Stabia vs. Benevento (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Le Havre AC vs. Lens (Soccer) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Lens vs. Le Havre (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, FUTBOLX | doms9, doms9-events | **DEFICIT** |
| Maghreb Fez vs. Al Hilal Omdurman (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Manta vs. Mushuc Runa (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Monaco vs. Angers (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9-events | **DEFICIT** |
| Napoli vs. Lecce (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9, doms9-events | **DEFICIT** |
| Nottingham Forest vs. Brighton (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Nyiregyhaza vs. MTK Budapest (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Paris FC vs. Le Mans (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, FUTBOLX | doms9, doms9-events | **DEFICIT** |
| Real Oruro vs. Tomayapo (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Santa Clara vs. FC Porto (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, FUTBOLX | doms9, doms9-events | **DEFICIT** |
| SK Rapid vs. LASK (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| SSC Napoli vs. Lecce (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FUTBOLX, ISTRMEAST | doms9-events | **DEFICIT** |
| St Etienne vs. Nancy (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Strasbourg vs. Lorient (Soccer) | 2/2 | 2/2 | 0/1 | 2 | FAWA, FUTBOLX | doms9, doms9-events | **DEFICIT** |
| Tenerife vs. Eldense (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Universitario de Vinto vs. Oriente Petrolero (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Zurich vs. Lugano (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Mora vs. Leksand (Sweden HockeyAllsvenskan) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| UFC Fight Night: Adesanya vs. Kopylov (UFC / MMA) | 2/2 | 2/2 | 0/1 | 2 | FUTBOLX, ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| UFC Fight Night: Adesanya vs. Kopylov  (Backup 1) (UFC / MMA) | 0/1 | 0/2 | 0/1 | 0 | unknown | doms9 | **DEFICIT** |
| Glasgow Warriors vs. Benetton (United Rugby Championship) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Zebre vs. Munster (United Rugby Championship) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |

## Deficits

- **LASK Linz vs. Rapid Vienna** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Beerschot VA vs. Genk** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **RAAL La Louviere vs. Standard Liege** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Conah Walker vs. Alexis Rocha** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Buffalo vs. Toledo** — needs 1 more confirmed dedicated backup feed(s).
- **Fresno St. vs. Southern Univ.** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Marquette vs. Wisconsin** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Miami FL vs. Wake Forest** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Miami Hurricanes vs. Wake Forest** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Michigan State vs. Drake** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Michigan Wolverines vs. Oklahoma Sooners** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **New Mexico vs. New Mexico St** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Northwestern Wildcats vs. Indiana Hoosiers** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Notre Dame vs. TCU** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Section Paloise vs. Stade Francais Paris** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Hertha Berlin vs. Hannover** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Faroe Islands W vs. Ukraine W** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Hungary W vs. Slovenia W** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **NEC Nijmegen vs. Sparta Rotterdam** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **PSV Eindhoven vs. AZ Alkmaar** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Florida Panthers vs. Montreal Canadiens** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Montréal Canadiens vs. Florida Panthers** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Pittsburgh Penguins vs. New Jersey Devils** — needs 1 more confirmed dedicated backup feed(s).
- **Washington Capitals vs. Calgary Flames** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **FC Porto vs. Santa Clara** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Al Ahly Tripoli vs. FAR Rabat** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Angers vs. AS Monaco** — needs 1 more confirmed dedicated backup feed(s).
- **AZ Alkmaar vs. PSV** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Barcelona vs. Celta Vigo** — needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Barrow vs. Kidderminster** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Brentford vs. Man City** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Brentford vs. Manchester City** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **FC Barcelona vs. Celta Vigo** — needs 1 more confirmed dedicated backup feed(s).
- **Fortuna Sittard vs. PEC Zwolle** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **GKS Katowice vs. Legia Warsaw** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Hannover vs. Hertha Berlin** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Juve Stabia vs. Benevento** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Le Havre AC vs. Lens** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Lens vs. Le Havre** — needs 1 more confirmed dedicated backup feed(s).
- **Maghreb Fez vs. Al Hilal Omdurman** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Manta vs. Mushuc Runa** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Monaco vs. Angers** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Napoli vs. Lecce** — needs 1 more confirmed dedicated backup feed(s).
- **Nottingham Forest vs. Brighton** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Nyiregyhaza vs. MTK Budapest** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Paris FC vs. Le Mans** — needs 1 more confirmed dedicated backup feed(s).
- **Real Oruro vs. Tomayapo** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Santa Clara vs. FC Porto** — needs 1 more confirmed dedicated backup feed(s).
- **SK Rapid vs. LASK** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **SSC Napoli vs. Lecce** — needs 1 more confirmed dedicated backup feed(s).
- **St Etienne vs. Nancy** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Strasbourg vs. Lorient** — needs 1 more confirmed dedicated backup feed(s).
- **Tenerife vs. Eldense** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Universitario de Vinto vs. Oriente Petrolero** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Zurich vs. Lugano** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Mora vs. Leksand** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **UFC Fight Night: Adesanya vs. Kopylov** — needs 1 more confirmed dedicated backup feed(s).
- **UFC Fight Night: Adesanya vs. Kopylov  (Backup 1)** — needs 2 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 2 more independent origin family/families.
- **Glasgow Warriors vs. Benetton** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Zebre vs. Munster** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.

## Interpretation

- `reachable` requires an exact URL hash in the latest completed scrape; it is a point-in-time result, not a playback guarantee.
- Older reports without the hash index and URLs not checked in that run remain `published-not-checked`.
- A provider tag such as `STRMGATE` is provenance metadata, not proof that two URLs are independent.
- The audit reports deficits instead of publishing dead, expired, private-address, or duplicate mirrors to hit a number.
