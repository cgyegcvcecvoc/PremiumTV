# Live-event reliability audit

- **Scrape snapshot:** 2026-12-19T01:03:39Z
- **Scrape run:** `20261219T005314Z-3177` — health check completed
- **Exact-URL evidence:** available
- **Policy:** 3 confirmed, distinct feeds per fixture (two primaries + one dedicated backup), across at least 2 origin families
- **Fixtures meeting policy:** 12/28
- **Fixtures with a redundancy deficit:** 16

> Duplicate URLs count once. Provider labels, origin families, and ingest source files are reported separately; a mirror of the same feed is never padded into another backup.

| Fixture | Confirmed feeds | Primaries | Dedicated backup | Origins | Providers | Ingest sources | Result |
|---|---:|---|---|---:|---|---|---|
| DeMoor vs. Arlovski: New Blood (Boxing) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Misfits Boxing : DeMoor vs. Arlovski (Boxing) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |
| Alabama vs. Cincinnati Bearcats (College Football) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |
| Drake vs. Davidson (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Florida vs. Gr. Canyon (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Loyola Maryland vs. Fairleigh Dickinson (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Niagara vs. Binghamton (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Richmond vs. William & Mary (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Tennessee Lady Volunteers vs. Baylor Bears (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9 | **DEFICIT** |
| Australia vs. New Zealand (Cricket) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |
| Boston Celtics vs. Utah Jazz (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| Brooklyn Nets vs. Orlando Magic (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| Charlotte Hornets vs. Oklahoma City Thunder (NBA Basketball) | 4/4 | 2/2 | 2/1 | 4 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| Detroit Pistons vs. Cleveland Cavaliers (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| LA Clippers vs. Miami Heat (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9 | **DEFICIT** |
| Memphis Grizzlies vs. Houston Rockets (NBA Basketball) | 2/2 | 2/2 | 0/1 | 2 | FAWA | doms9 | **DEFICIT** |
| Miami Heat vs. Los Angeles Clippers (NBA Basketball) | 2/2 | 2/2 | 0/1 | 2 | FAWA | doms9 | **DEFICIT** |
| Milwaukee Bucks vs. Phoenix Suns (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| Minnesota Timberwolves vs. Los Angeles Lakers (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| New Orleans Pelicans vs. Sacramento Kings (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, STRMGATE | doms9 | **PASS** |
| San Antonio Spurs vs. Chicago Bulls (NBA Basketball) | 2/2 | 2/2 | 0/1 | 2 | FAWA | doms9 | **DEFICIT** |
| Toronto Raptors vs. Golden State Warriors (NBA Basketball) | 4/4 | 2/2 | 2/1 | 4 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| Washington Wizards vs. New York Knicks (NBA Basketball) | 4/4 | 2/2 | 2/1 | 4 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| Anaheim Ducks vs. Minnesota Wild (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9 | **DEFICIT** |
| Buffalo Sabres vs. Montreal Canadiens (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9 | **DEFICIT** |
| Detroit Red Wings vs. Philadelphia Flyers (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| New York Rangers vs. Nashville Predators (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| Pittsburgh Penguins vs. Seattle Kraken (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |

## Deficits

- **DeMoor vs. Arlovski: New Blood** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Misfits Boxing : DeMoor vs. Arlovski** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Alabama vs. Cincinnati Bearcats** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Drake vs. Davidson** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Florida vs. Gr. Canyon** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Loyola Maryland vs. Fairleigh Dickinson** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Niagara vs. Binghamton** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Richmond vs. William & Mary** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Tennessee Lady Volunteers vs. Baylor Bears** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Australia vs. New Zealand** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **LA Clippers vs. Miami Heat** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Memphis Grizzlies vs. Houston Rockets** — needs 1 more confirmed dedicated backup feed(s).
- **Miami Heat vs. Los Angeles Clippers** — needs 1 more confirmed dedicated backup feed(s).
- **San Antonio Spurs vs. Chicago Bulls** — needs 1 more confirmed dedicated backup feed(s).
- **Anaheim Ducks vs. Minnesota Wild** — needs 1 more confirmed dedicated backup feed(s).
- **Buffalo Sabres vs. Montreal Canadiens** — needs 1 more confirmed dedicated backup feed(s).

## Interpretation

- `reachable` requires an exact URL hash in the latest completed scrape; it is a point-in-time result, not a playback guarantee.
- Older reports without the hash index and URLs not checked in that run remain `published-not-checked`.
- A provider tag such as `STRMGATE` is provenance metadata, not proof that two URLs are independent.
- The audit reports deficits instead of publishing dead, expired, private-address, or duplicate mirrors to hit a number.
