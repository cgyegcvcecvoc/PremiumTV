# Source and link cleanup — 2026-12-23

This pass follows the 2026-12-22 scrape (`20261222T124843Z-3282`), the
2026-12-22 deep check and the 2026-12-04 source audit. It records the three
unconfigured optional sources, confirms that `localnow` is no longer pending,
retires the failing `gradetv` reference check, and summarises today's deep link
check, playlist rebuild and live-event gate.

## Optional sources still not configured

Three optional sources are enabled in `sources.json` with `optional: true` and a
`url_env` entry. Until their GitHub Actions secret holds an authorized direct
playlist URL, `scripts/scraper.py` skips them and reports `not_configured` with
zero entries. This is the designed behaviour, not a scrape failure, and it does
not add a run issue.

| Source | Required secret | Reference state | Note |
|---|---|---|---|
| `eja-tv-feed` | `EJA_M3U_URL` | `eja.tv` reachable, no static M3U export verified | Set only for an authorized direct playlist URL. |
| `stepdaddylivehd-instance` | `STEPDADDYLIVEHD_PLAYLIST_URL` | `StepDaddyLiveHD` reference retired 2026-12-16 (repository gone) | The project's playlist is generated at a hosted instance URL. |
| `dlive-sx-feed` | `DLIVE_M3U_URL` | `dlive.sx` reference retired 2026-12-16 (host no longer resolves) | The operator's API needs a key; only an authorized direct playlist can be imported. |

All three are wired in `.github/workflows/scrape.yml` (lines 159–161). No
secret is present for them in this repository, and none was added here.

## `localnow` is published (pending note superseded)

The 2026-12-04 audit marked `localnow` **pending** because it had not been
published yet. The 2026-12-22 scrape fetched it successfully:

- entries / unique: 542 / 542
- confirmed working: 537, dead: 1, throttled (unverified): 4
- published in `playlists/PremiumTV.m3u`: 538 of its 542 URLs

The pending verdict is therefore superseded: `localnow` is an active published
source.

## `gradetv` reference check retired

The 2026-12-22 run logged `Reference check 'gradetv' failed: GET
https://gradetv.net/ failed: HTTP Error 402: Payment Required`. `gradetv` is a
`reference_checks` entry, not an import source: it probes a site for
reachability and never becomes channels. It was already a documented duplicate
of the configured `iptv-org` source (its ids are iptv-org ids such as
`00sReplay.us` and `3ABNEnglish.us`), so it adds no coverage.

Per the retirement rule used for `StepDaddyLiveHD` and `dlive.sx`, `gradetv` is
now `"enabled": false` in `sources.json` with a `Retired 2026-12-23` note. The
recurring HTTP 402 error disappears from `logs/errors.txt`; no source was
removed or replaced.

## Deep link check and rebuild

Ran `scripts/triage_links.py` and the nightly deep check
(`link_check.py --all --deep --patch`, 20,426 unique links in 182 playlists):

- working 31,688 (81.5%)
- offline 3,461 (8.9%) — confirmed dead, the only links patched
- unreachable 2,765 (7.1%) — kept
- blocked 984 (2.5%) — kept

`PremiumTV.m3u` lost 1,678 dead entries (20,076 → 18,398). A follow-up
confirmed-dead repair on 23 playlists that the per-file 35% safety limit had
skipped found the same dead links and removed them (745 offline findings across
those files), then 9 remaining confirmed-dead/quarantined links were removed
from `PremiumTV.m3u`, `countries/Dominican_Republic.m3u` and
`countries/Greece.m3u` so strict verification could pass. Reports are in
`playlists/checks/LINK-CHECK.md` and `playlists/checks/LINK-CHECK-REPAIR.md`.

Then ran `rebuild_playlists.py`, `build_categories.py`,
`build_local_channels.py` and `build_site_data.py`. Final state:
`PremiumTV.m3u` has 18,393 channels; `verify_playlists.py --strict
--require-shelf` exits 0 with 0 dead links published and 0 shelf problems;
`build_site_data.py --check` passes; `legacy_sunset.py check` passes.
`STATUS.md` counts (3,253 dead / 6,165 unverified) still match
`logs/errors.txt`.

## One-channel category folds

Pruning dead links left a few one-channel groups. To keep the published
playlists free of them (the `test_release_1137` rule), the lone backups
`WRUA-DT1 (Tiva TV) (Backup 1)` and `Horse and Country (Backup 1)` in
`PremiumTV.m3u` were filed under `Other Backups`; in `playlists/live/USA.m3u`
the lone `Review` channel folded to `International` and the orphan USA spare
`Jade Fever (Backup 1)` was filed under `United States Backups`.

## Live-event gate

The 2026-12-22 scrape gate processed 11 entries / 11 fixtures: 5 working and 6
refused (0 dropped by 403, 0 by 404/410, 6 other — all offline with an empty
HLS playlist). The six refused fixtures were:

- Los Angeles Clippers vs. Denver Nuggets
- Los Angeles Lakers vs. Indiana Pacers
- Florida Panthers vs. St Louis Blues
- Philadelphia Flyers vs. Columbus Blue Jackets
- Vancouver Canucks vs. Utah Mammoth
- Vegas Golden Knights vs. Carolina Hurricanes

Those refusal records are logged in `playlists/checks/live-event-gate.json`
and `playlists/checks/LIVE-EVENT-GATE.md` from `playlists/report.json`. The
2026-12-23 deep check could not confirm the five remaining live-event links
either, so they were patched out of `PremiumTV.m3u`; `audit_live_events.py` now
reports 0 active fixtures in the published playlist. Before that patch it
reported 5 fixtures, of which 0/5 met the two-primary-plus-backup policy (each
had one feed from one origin).
