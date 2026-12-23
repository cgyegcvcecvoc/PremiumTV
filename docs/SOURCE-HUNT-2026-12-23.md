# Source hunt — 2026-12-23 (fresh M3U candidates)

## Why this pass

The standing discovery job (`scripts/discover.py`, weekly Sundays) plus
triage (`scripts/triage_links.py`) surface candidate repositories that are
**new to the corpus**; this pass measured four of them against
`playlists/PremiumTV_all.m3u`, probed a sample of their links from a GitHub
Actions runner (the agent sandbox cannot reach stream hosts directly), and
took the add/don't-add decision the discovery job itself does not make.

Measurement method per candidate: fetch the candidate list, strip comment
lines, count raw entries, count entries whose URL is not yet in
`PremiumTV_all.m3u`, read the file's last commit date from the GitHub API,
then deep-probe up to 12 URLs at random (HLS variant + media segment, same
routine the deep link check uses). GitHub code search was rate-limited
(HTTP 429) for part of this run; where it fired, upstream indexes and the
local corpus were used instead, and the doc says so.

## Candidates and decisions

| Repo | File | Entries | Unique | New to corpus | File's last commit | Sample (12) | Decision |
|---|---|---:|---:|---:|---|---|---|
| `iptv-com/iptv` | `lists/world.m3u` | 1,214 | 1,213 | **10** | 2026-12-23 (daily commits) | **12 working, 0 blocked, 0 offline, 0 unreachable** | **added to `sources.json`** |
| `xN1ckuz/OpenIPTVItaly` | `playlist.m3u` | 125 | 124 | **83** | 2026-11-08 | 4 working, 6 blocked (geo), 2 offline | **added to `discovery.candidates`** (sampled monthly, per its gate) |
| `IamJony/IPTVListaLibre` | `ListaLibre.m3u` | 1,543 | 1,543 | **0** | 2026-12-22 | 10 working, 0 blocked, 0 offline, 0 unreachable | **rejected — entirely overlapping** |
| `jnk22/kodinerds-iptv` | `nix.m3u` | 677 | 652 | 571 | 2026-09-06 (stale) | 3 working, 7 blocked (geo), 1 offline, 1 unreachable | **rejected — stale and majority geo-blocked** |

## Why the two that were added passed

- **`iptv-com/iptv`** (`sources.json`): every one of the 12 probed links
  played (0 offline), the file is committed **daily**, and it carries 10
  entries the corpus does not have. Fresh, healthy, and small-but-real
  coverage — added as a full source, raw URL + `github.{repo,path,ref}`
  pinned to `HEAD`, which is what the weekly discovery gate wants for a
  newly healthy repo anyway.
- **`xN1ckuz/OpenIPTVItaly`** (`discovery.candidates`): 83 genuinely new
  URLs, but the file's last commit is 2026-11-08 (over a month old) and its
  sample was 4/12 with 6 geo-blocked (non-US probe). That is exactly the
  "new but not yet healthy" shape: enabled, but recorded as a discovery
  candidate so the weekly gate can promote it if the commits resume.

## Rejections (logged)

- **`IamJony/IPTVListaLibre`** — 1,543 entries and **zero** of them missing
  from the corpus: everything it lists we already hold. No new coverage
  means no reason to pollute the source set; its sample being 10/10 healthy
  changes nothing (those links are already ours).
- **`jnk22/kodinerds-iptv`** — 571 new URLs, but the file has not been
  touched since **2026-09-06** and its sample was 3 working / 7 geo-blocked /
  1 offline / 1 unreachable. A stale German list whose majority needs a
  European probe is not worth the churn; if its commits resume the weekly
  discovery job will surface it again.

## What this pass does not claim

- No candidate was merged into `PremiumTV.m3u` or any published playlist —
  sources only become channels through the scheduled scraper run.
- "Working" counts come from one sample of ≤12 URLs probed from a US GitHub
  runner on 2026-12-23; geo-blocked does not mean offline (the probe host is
  in the US).
- NFL channels were handled in `docs/NFL-STATUS-2026-12-23.md`, not here.

## What changed

- `sources.json` — one new source (`iptv-com/iptv`), one new
  `discovery.candidates` entry (`xN1ckuz/OpenIPTVItaly`).
- No playlist changes from this document.
