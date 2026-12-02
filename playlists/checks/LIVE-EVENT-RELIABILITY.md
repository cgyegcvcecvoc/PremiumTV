# Live-event reliability audit

- **Scrape snapshot:** 2026-12-02T05:49:35Z
- **Scrape run:** `20261202T054159Z-3004` — health check completed
- **Exact-URL evidence:** available
- **Policy:** 3 confirmed, distinct feeds per fixture (two primaries + one dedicated backup), across at least 2 origin families
- **Fixtures meeting policy:** 1/10
- **Fixtures with a redundancy deficit:** 9

> Duplicate URLs count once. Provider labels, origin families, and ingest source files are reported separately; a mirror of the same feed is never padded into another backup.

| Fixture | Confirmed feeds | Primaries | Dedicated backup | Origins | Providers | Ingest sources | Result |
|---|---:|---|---|---:|---|---|---|
| Minnesota Timberwolves vs. Portland Trail Blazers (Basketball) | 3/3 | 2/2 | 1/1 | 1 | SPRTSBITE | doms9 | **DEFICIT** |
| Golden State Warriors vs. Utah Jazz (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |
| Houston Rockets vs. Toronto Raptors (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |
| Jazz vs. Warriors (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9 | **DEFICIT** |
| LA Clippers vs. Phoenix Suns (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | STRMGATE | doms9 | **DEFICIT** |
| Portland Trail Blazers vs. Minnesota Timberwolves (NBA Basketball) | 3/3 | 2/2 | 1/1 | 3 | FAWA, ISTRMEAST, STRMGATE | doms9 | **PASS** |
| Timberwolves vs. Blazers (NBA Basketball) | 1/1 | 1/2 | 0/1 | 1 | FUTBOLX | doms9 | **DEFICIT** |
| Anaheim Ducks vs. Minnesota Wild (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, ISTRMEAST | doms9 | **DEFICIT** |
| Los Angeles Kings vs. Vegas Golden Knights (NHL Hockey) | 2/2 | 2/2 | 0/1 | 2 | FAWA, ISTRMEAST | doms9 | **DEFICIT** |
| Seattle Kraken vs. Dallas Stars (NHL Hockey) | 1/1 | 1/2 | 0/1 | 1 | FAWA | doms9 | **DEFICIT** |

## Deficits

- **Minnesota Timberwolves vs. Portland Trail Blazers** — needs 1 more independent origin family/families.
- **Golden State Warriors vs. Utah Jazz** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Houston Rockets vs. Toronto Raptors** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Jazz vs. Warriors** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **LA Clippers vs. Phoenix Suns** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Timberwolves vs. Blazers** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.
- **Anaheim Ducks vs. Minnesota Wild** — needs 1 more confirmed dedicated backup feed(s).
- **Los Angeles Kings vs. Vegas Golden Knights** — needs 1 more confirmed dedicated backup feed(s).
- **Seattle Kraken vs. Dallas Stars** — needs 1 more confirmed primary feed(s); needs 1 more confirmed dedicated backup feed(s); needs 1 more independent origin family/families.

## Interpretation

- `reachable` requires an exact URL hash in the latest completed scrape; it is a point-in-time result, not a playback guarantee.
- Older reports without the hash index and URLs not checked in that run remain `published-not-checked`.
- A provider tag such as `STRMGATE` is provenance metadata, not proof that two URLs are independent.
- The audit reports deficits instead of publishing dead, expired, private-address, or duplicate mirrors to hit a number.
