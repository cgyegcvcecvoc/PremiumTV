# Live-event reliability audit

- **Scrape snapshot:** 2026-12-05T03:14:09Z
- **Scrape run:** `20261205T030406Z-3217` — health check completed
- **Exact-URL evidence:** available
- **Policy:** 3 confirmed, distinct feeds per fixture (two primaries + one dedicated backup), across at least 2 origin families
- **Fixtures meeting policy:** 3/17
- **Fixtures with a redundancy deficit:** 14

> Duplicate URLs count once. Provider labels, origin families, and ingest source files are reported separately; a mirror of the same feed is never padded into another backup.

| Fixture | Confirmed feeds | Primaries | Dedicated backup | Origins | Providers | Ingest sources | Result |
|---|---:|---|---|---:|---|---|---|
| BKFC Fight Night : Pague vs. Richman (BKFC Fight Night) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| BKFC Fight Night: Pague vs. Richman (Boxing) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Boise St vs. San Diego St. (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Boise State vs. San Diego State (College Football) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| Georgia Southern vs. Louisiana Tech (College Football) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |
| New Mexico vs. North Dakota State (College Football) | 2/2 | 2/2 | 0/1 | 2 | FAWA, ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Norfolk St. vs. Florida A&M (College Football) | 1/1 | 1/2 | 0/1 | 1 | ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| Utah vs. Texas Tech (College Football) | 2/2 | 2/2 | 0/1 | 2 | FAWA, ISTRMEAST | doms9, doms9-events | **DEFICIT** |
| 76ers vs. Hawks (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9, doms9-events | **DEFICIT** |
| Dallas Mavericks vs. San Antonio Spurs (NBA Basketball) | 4/4 | 2/2 | 2/1 | 4 | FAWA, ISTRMEAST, STRMGATE | doms9, doms9-events | **PASS** |
| Philadelphia 76ers vs. Atlanta Hawks (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9, doms9-events | **DEFICIT** |
| Spurs vs. Mavericks (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9, doms9-events | **DEFICIT** |
| Anaheim Ducks vs. Seattle Kraken (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9, doms9-events | **DEFICIT** |
| Buffalo Sabres vs. Vancouver Canucks (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9, doms9-events | **PASS** |
| Chicago Blackhawks vs. St. Louis Blues (NHL Hockey) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9, doms9-events | **PASS** |
| New York Islanders vs. San Jose Sharks (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, STRMGATE | doms9, doms9-events | **DEFICIT** |
| U de Deportes vs. Sport Huancayo (Soccer) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9, doms9-events | **DEFICIT** |

## Deficits

- **BKFC Fight Night : Pague vs. Richman** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **BKFC Fight Night: Pague vs. Richman** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Boise St vs. San Diego St.** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Boise State vs. San Diego State** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Georgia Southern vs. Louisiana Tech** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **New Mexico vs. North Dakota State** — needs 1 more confirmed dedicated backup feed(s).
- **Norfolk St. vs. Florida A&M** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Utah vs. Texas Tech** — needs 1 more confirmed dedicated backup feed(s).
- **76ers vs. Hawks** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Philadelphia 76ers vs. Atlanta Hawks** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Spurs vs. Mavericks** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Anaheim Ducks vs. Seattle Kraken** — needs 1 more confirmed dedicated backup feed(s).
- **New York Islanders vs. San Jose Sharks** — needs 1 more confirmed dedicated backup feed(s).
- **U de Deportes vs. Sport Huancayo** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.

## Interpretation

- `reachable` requires an exact URL hash in the latest completed scrape; it is a point-in-time result, not a playback guarantee.
- Older reports without the hash index and URLs not checked in that run remain `published-not-checked`.
- A provider tag such as `STRMGATE` is provenance metadata, not proof that two URLs are independent.
- The audit reports deficits instead of publishing dead, expired, private-address, or duplicate mirrors to hit a number.
