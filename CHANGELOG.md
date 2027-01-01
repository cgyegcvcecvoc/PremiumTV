# PremiumTV1 change log

> **Detailed editable history:** [PremiumTV1 — Detailed Change Log (Google Doc)](https://docs.google.com/document/d/1anjXfhv6qXz9ZsSldHBMqsfDt8d44W8N_ayqYAloeNM/edit?usp=drivesdk). It backfills the available Git/PR history and all 79 records in the committed run-history snapshot, and documents stream-check policy, current metrics, and known limitations.

This GitHub file is the short index. The detailed Doc and the append-only [`playlists/run-history.jsonl`](playlists/run-history.jsonl) retain the run-by-run record; the per-run live reports remain under [`playlists/checks/`](playlists/checks/).

> **Change-log policy.** Every change made on request is recorded here the same
> day under a dated heading, and `python scripts/build_site_data.py` is re-run so
> the [download site](https://cgyegcvcecvoc.github.io/PremiumTV/) and its
> [Atom feed](https://cgyegcvcecvoc.github.io/PremiumTV/data/feed.xml) show it.
> If the site does not show a change, the generator was not re-run.

## 2027-01-01 — Version 1.1.53: Deep-check catch-up guard

- **Deep link check.** `link-check.yml` runs on the `playlists/logs/run-deep-check.txt` push switch and on `workflow_dispatch`, and writes a `deep_check` entry to `playlists/run-history.jsonl`.
- **Schedule guard.** `schedule-guard.yml` and `scripts/schedule_guard.py` catch up on late or dropped deep checks.
- **Country playlists.** Lone-spare category folds applied to Australia, Canada, Kuwait, Romania and Spain (`scripts/fold_published_singletons.py --check` passes).
- **PR 269 carried forward.** Workflow, script and test changes from PR 269 are on this branch; its generated churn is not.
- **Priority playlist drift fixed.** `scrape.yml`, `quick-update.yml` and `biweekly-cleanup.yml` now run `scripts/fold_published_singletons.py` in the pre-test rebuild and in the final pre-commit rebuild, and `link-check.yml` folds before its final rebuild, so the post-hunt lone `Backup` group in `playlists/Priority_Channels.m3u` no longer fails `test_fold_published_singletons` and blocks publishing. `channel_hunt.py` writes the channel count into the priority header, and the 2027-01-01 hunt's `NFL Network (Backup 5)` entry now carries `tvg-id="NFL.Network.HD.us2"` and group `Sports Backups`.
- **Link triage refreshed and pending candidates deep-probed (run `20270101T163655Z-3101`).** 2,961 dead / 11,073 unverified / 2,202 lost stations, 56 with untried candidates; all 18 pending stations (22 URLs) were probed. STVR :O was restored; Aspire probed working and is held as ready-to-restore because the last deep check marks its URL dead; the other 16 pending stations are recorded dropped. Ledger: 3,770 decisions (22 restored, 1 working, 3,747 dropped), 0 pending. `verify_playlists.py --strict --require-shelf`, `fold_published_singletons.py --check` and `audit_backups.py --strict` pass.
- **Live-event reliability state unchanged.** The committed `playlists/checks/live-event-reliability.json` (scrape run `20270101T163655Z-3101`) reports 0 published fixtures (0/0 compliant, "No live fixtures published") and supersedes the earlier 5-fixture snapshot. Archive backups checked during this session were token-signed (withheld by the gate) or SPRTSBITE URLs returning HTTP 410, so no backup link was added; no live-event file changed.
- **Release plumbing.** VERSION 1.1.52 → 1.1.53 (`versionCode 101530000`); `release-notes-1.1.53.md` added; Android, macOS and iOS version surfaces regenerated from VERSION.

## 2027-01-01 — Version 1.1.52: NFL reports and link triage

- **NFL Network reports (#264, #265) — nothing could be verified working from this environment.** The five published NFL Network feeds in `playlists/live/USA.m3u` (main `23.237.104.27:8080`; Backups 1–4 `463758a0.ucomist.net`, `b3659824.rossteleccom.net`, `sewv654wfcsdwfi87fwvgbngh.siauliairsavlt.pw`, `weqcffv8.vexiumis.top`) were deep-probed with `link_check.verify_link(deep=True)`: every one failed at the network layer (connection reset/disconnected; no HTTP verdict) because the agent sandbox can reach GitHub only. The priority-channel hunt ran (`channel_hunt.py --channel "NFL Network" --channel "NFL Network US" --github-search --max-per-channel 6`): 38 candidates, 0 deep-probe-working, nothing published — `playlists/sources/priority-channels.m3u` and `playlists/live/USA.m3u` are unchanged. `report_intake.py` (report only) still lists both issues as broken; `--apply` was not run, and #264 and #265 remain open. The published backups were left in place: a network-layer failure is not a confirmed-dead verdict.
- **Link triage regenerated for checked run 20270101T025939Z-3095** (`playlists/checks/LINK-TRIAGE.md`, `link-triage.json`): 2,738 confirmed-dead links (issue #210 baseline 2,993), 2,049 lost stations, 32 with untried replacement candidates in the pool — down from 48 in the superseded committed sheet, and every one of the 32 now carries a recorded decision. 30 of the 33 pool candidates were deep-probed in earlier passes and stay dropped (HTTP 404/400/458, connection refused, dns lookup failed, html page). The three never-probed candidates — TSN 1, TSN 2 and TSN 4 at cdn98.com (mac `00:1A:79:10:A8:B5`, streams 904216/904215/904213) — were deep-probed 2027-01-01 with `verify_link(deep=True, timeout=12, retries=2)`; all three answered `RemoteDisconnected` at the network layer and are recorded dropped (network-layer verdicts, not HTTP verdicts — re-probe from a runner before treating them as conclusively dead). No station was restored; the ledger now holds 3,763 decisions (21 restored, 3,742 dropped). The previous sheet's "Order B post-patch" section is not re-emitted because the current committed report carries no `post_patch` block; it remains in git history.
- **Release plumbing.** VERSION 1.1.51 → 1.1.52 (`versionCode 101520000`); `release-notes-1.1.52.md` added; `android/version.properties`, `macos/app/package.json`, `package-lock.json` and the iOS `MARKETING_VERSION` regenerated from VERSION; Android/macOS READMEs and the README build-target row synchronized; `app-update-notice.json`, `PUBLISHED_VERSION`/`SITE_VERSION` stay at 1.1.51 until the release workflow publishes; site data regenerated.

## 2027-01-01 — Version 1.1.51 publication surfaces

- **Published surfaces synced to 1.1.51.** `PUBLISHED_VERSION` and `SITE_VERSION` in `scripts/version_sync.py` moved from 1.1.49 to 1.1.51; the README, download-site README, update policy, blocked-build page, Hub landing page, macOS README and `app-update-notice.json` (`update-below-newest.max_version` 1.1.50) now name the 1.1.51 stable release.
- **Lone-spare folds applied.** `scripts/fold_published_singletons.py` folded the six stale country playlists left by the 8:17 PM scrape (Australia, Canada, India, Kuwait, Romania and Spain), fixing the offline repository test and unblocking the scrape workflow.
- **Poland guide repaired.** Removed duplicated TVP1 programme blocks inserted inside a rating element in `EPG/Poland.xml` by the 8:17 PM scrape; the guide parses again and `verify_playlists.py --strict --require-shelf` passes.
- **Site data regenerated.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-31 — Version 1.1.51: FMHY live TV sources

- **FMHY live-TV/sports pass.** Audited every entry in FMHY's Live TV and Live Sports sections (`docs/video.md` at commit `100259d`) plus the related entries named in the pass. Wrote `docs/SOURCE-HUNT-2026-12-31.md` with a live/dead/guide-only verdict for each entry, added the reachable pages (and the confirmed DaddyLive and Matchora embed pages) to `playlists/embed-candidates.json` with `"status": "candidate"`, and imported no playlist before a direct stream URL was confirmed.
- **Optional source feeds.** Added optional `url_env` sources for the confirmed Live24 sports M3U and the confirmed DaddyLive and Matchora embed providers — `live24-feed` (`LIVE24_M3U_URL`), `daddylive-feed` (`DADDYLIVE_M3U_URL`) and `matchora-feed` (`MATCHORA_M3U_URL`) — and wired all three secrets in `.github/workflows/scrape.yml`. Until a secret is set they report `not_configured`.
- **Rebuild and release plumbing.** Appended the guide-build trigger to `playlists/logs/run-epg-build.txt`, ran the scraper, playlists rebuild, strict verification, status counts and site data; VERSION 1.1.50 → 1.1.51 (`versionCode 101510000`) with short release notes and synchronized Android, macOS and iOS build targets; publication remains a separate workflow step.

## 2026-12-31 — Version 1.1.50: Dead-first link triage

- **Order B link hygiene.** Applied the canonical playlist order, category shelves and triage decisions; removed confirmed-dead player links, restored verified channels, and retained inconclusive links with their retry evidence.
- **Reports and release plumbing.** Refreshed reports, verification/status, site and relay artifacts while preserving historical checked-run logs. VERSION 1.1.49 → 1.1.50 (`versionCode 101500000`) with synchronized Android, macOS and iOS build targets; publication remains a separate workflow step.

## 2026-12-31 — Version 1.1.49: Themes and XP unlocks

- **Christmas is gone from every surface (no leftovers).** Android's `christmasSeason()` helper and the festive `LoadingScreen` branches, `ChristmasBaubles`, the web and macOS `markChristmasSeason()`/`html.christmas` CSS, and the docs/hub `#holiday-ribbon` markup, inline date script and `.holiday-ribbon` styles were deleted. `tests/test_release_1132.py`, `1133` and `1135` now assert that no Christmas code, `holiday-ribbon` or “Season’s greetings” copy remains.
- **Android theme system.** `ui/Theme.kt` is now a `TvPalette` data class with `DarkPalette` (the previous exact values), `LightPalette` (mirroring `design/tokens.css` light), `LocalTvPalette` and `PremiumTvTheme(palette, content)`; the old top-level colour names remain aliases of the dark palette. Every raw `Color(0x…)` outside `Theme.kt` was replaced with a palette lookup (count is zero). `ui/ThemeStore.kt` stores `mode` (`system|dark|light`, default `system`) and `theme_id` in SharedPreferences `premiumtv_theme`, with pure `resolveTheme(mode, systemDark, themeId, unlockedIds)` and one `THEME_CATALOG`: free `classic` and `daylight`, then XP unlocks `midnight_blue` (300 XP), `emerald` (400), `sunset` (500) and `mono` (600), each with dark and light palettes. Settings → Themes opens `ThemeScreen` with System/Dark/Light chips, the XP total and progress bar, live theme swatches, `🔒 <cost> XP` locked cards, an OK unlock that deducts once, and a shake with “Need N more XP” on refusal; `AppRoot` owns the state so a change repaints immediately and persists across restarts.
- **XP for watching.** `data/WatchXp.kt` stores `xp` and `unlocked_themes` in SharedPreferences `premiumtv_xp`; pure `XpPolicy` awards 1 XP per 15 s of continuous live playback (`Player.STATE_READY` and playing), carries the remainder across pauses, caps at 240 XP per local day (resetting at local midnight) and ignores VOD and loading. `PlayerScreen` ticks once per second while playing and shows a fading “＋1 XP” toast for about two seconds; `WatchXpTest.kt` covers 15 s → 1 XP, 14 s → 0, pause/resume remainder, the daily cap, unlock deducts once and insufficient XP refuses. Everything is local: no purchase, network or ads.
- **Android TV smoothness.** Channel grid cards are `key`ed per channel with `remember`ed callbacks and listing lookup, category rail rows use remembered callbacks, and the `AppRoot` guide clock and the Live Events countdown loop stop while the app is not `RESUMED` (`rememberLifecycleResumed`). Coil decodes logos at a fixed 96 px with `crossfade(false)`, `RGB_565` bitmaps and a 25% memory cache; the 110 ms graphics-layer focus tween and one FocusRing per item are kept.
- **Release plumbing.** VERSION 1.1.47 → 1.1.49 (`versionCode 101490000`), skipping the already-tagged v1.1.48; short release notes, app READMEs, version surfaces, update notice, download pages, blocked page and Hub moved together, and `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-30 — Version 1.1.48: iPhone and iPad app

- **Finishes the 1.1.47 release.** The v1.1.47 tag was published without its installers; 1.1.48 keeps the iPhone and iPad app release name and attaches the Android APK and all four macOS DMG/PKG installers again, with their SHA256SUMS and BUILD-SOURCE files, plus the unsigned iOS IPA.
- **Link triage and deep retry.** 2,737 dead links (issue baseline 2,993) with 0 dead URLs published; deep retry of 10,783 unique unverified URLs found 479 working, 1,979 offline, 1,318 blocked, 6,991 unreachable and 16 unsupported, leaving 2,592 non-jmp2 unverified links. Drop log and source audit: `playlists/checks/LINK-TRIAGE.md`, `docs/SOURCE-AUDIT-2026-12-30.md`.
- **Release plumbing.** VERSION 1.1.47 → 1.1.48 (`versionCode 101480000`); short release notes, app READMEs, version surfaces, update notice, download pages, blocked page and Hub moved together.

## 2026-12-29 — Version 1.1.47: iPhone and iPad app

- **1.1.47 is the first publishable 1.1.46 release.** The 1.1.46 tag was withdrawn before any installer attached because the Android build's bundle tests failed on stale playlist and guide data that was already on main. The iOS release workflow, unsigned IPA packaging and version surfaces from 1.1.46 are included here unchanged.
- **Playlist and guide data repaired offline.** `scripts/resort_playlists.py --no-prune` removed 81 duplicate URLs from `PremiumTV.m3u`, 30 from Spain and 1 from the USA lists, restored canonical group order and folds, and `legacy_sunset.py apply` mirrored the cleaned live USA feed. `build_categories.py` rebuilt the shelf, `EPG/USA.xml` dropped 150 channel/programme blocks for IDs the live USA playlist no longer carries, header channel counts were corrected across playlists and categories, and `sync_relay_descriptor.py` moved the relay descriptor to 5,580 unique feeds.
- **Checks pass again.** `tests.test_android_bundle`, the guide-matching tests, fold/relay/playlist checks, `verify_playlists.py --strict --require-shelf`, the schedule/local-channel/site generators and the full offline suite now pass (1,384 tests, 1 skipped). `build_live_schedule.py` keeps the 219 unique fixtures.
- **iPhone and iPad app on the release page.** From 1.1.47 every release carries `PremiumTV-<version>-ios.ipa`, `SHA256SUMS-ios.txt` and `BUILD-SOURCE-ios.txt`, built unsigned for iOS 17+ and sideloaded with AltStore or Sideloadly. The download site lists it in its own iOS group.
- **Release plumbing.** VERSION 1.1.46 → 1.1.47 (`versionCode 101470000`); short release notes, app READMEs, version surfaces, update notice, download pages, blocked page and Hub moved together, and `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Version 1.1.46: iPhone and iPad app

- **Every release now carries an iOS package.** `.github/workflows/ios-release.yml` builds the SwiftUI app for `generic/platform=iOS` in Release with `CODE_SIGNING_ALLOWED=NO`, `CODE_SIGNING_REQUIRED=NO`, an empty identity and an empty team, packages `Payload/PremiumTV.app`, and attaches `PremiumTV-<version>-ios.ipa`, `SHA256SUMS-ios.txt` and `BUILD-SOURCE-ios.txt` to the release at its exact tag SHA. No certificate, provisioning profile or secret is stored in the repository; viewers sideload the unsigned IPA with AltStore or Sideloadly. `publish-release.yml` dispatches the build at the tag, and the release verifier requires the three files from 1.1.46 onward while earlier releases keep their historical expected set.
- **The download page and docs list the iPhone/iPad app.** `build_site_data.py` classifies `.ipa` as `ios-ipa`, the stable card shows the IPA in its own group when it is attached, and `docs/index.html`, `README.md`, `ios/README.md` and `docs/RELEASING.md` explain the iOS 17+ sideload steps. The source of truth for expected files is still the one `PLATFORM_ASSETS` table.
- **Duplicate live-event games removed.** `playlists/live-schedule.json` was regenerated with `scripts/build_live_schedule.py`: 224 rows with 5 duplicate offline keys became 219 unique fixtures, fixing the offline test failure in the main repository checks and scrape runs.
- **Crash and build log review.** Checked the available Android/macOS logs and CI failures in the repository; there are no device crash logs in the tree, and the Android `CrashLog` uncaught-exception handler and macOS crash-log hooks remain in place. The iOS compiler errors recorded in run 52613531243 (`XmlTvParser` escaping closure and `LocalChannels` `distanceKM:` label) were already fixed on main before this release.
- **Release plumbing.** VERSION 1.1.45 → 1.1.46 (`versionCode 101460000`); short release notes, app READMEs, version surfaces, update notice, download pages, blocked page and Hub moved together, and `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Restore Smurf TV with a working Samsung stream

- **The archive candidate stays blocked.** The lost station `smurftv|INTERNATIONAL` had one archive candidate, `https://is.gd/V0cHd5?profile=GBBD1300001WA.m3u8`, and it still returns `HTTP 403` from a Cloudflare challenge page.
- **A working replacement plays and is published.** The Samsung TV Plus feed for service `GBBD1300001WA` was confirmed at `https://sis-global.prod.samsungtv.plus/v1/tvpprd/sc-ad1bm7cft13zz.m3u8?service_id=GBBD1300001WA`: the deep probe returned `working` with `hls, segment ok (65536 bytes)` and a played segment. The ledger decision for `smurftv|INTERNATIONAL` is now restored, with the working URL recorded as a candidate and `restored_url`. The feed was added to `playlists/sources/curated-channels.m3u` and published in `playlists/PremiumTV.m3u`, `playlists/countries/International.m3u` and the category shelves.
- **Triage and ledger moved by one.** The triage sheet for run `20261229T155049Z-3072` now shows 3,524 lost stations (down from 3,525), 776 dead links served by another link, and 3,573 decisions (20 restored, 3,553 dropped); all lost stations have a decision.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Version 1.1.45: Report from the guide

- **The TV guide can now report a problem.** Every channel row and card on the web guide (On now list and Timeline rows) has a **Report problem** button. It reuses `PremiumReport.submit` with the channel, category, feed, app version and platform, so it posts to the same report service as the player button.
- **The reply is the service's answer.** The button shows `Reported — we'll close it when the feed plays again` for a new issue and `Already reported` for a duplicate or a resolved feed. A `503` still shows `Reporting is not set up yet.` and sends nothing. The shared `statusMessage` wording in `macos/app/src/renderer/report.js` (copied to the web build) carries the same two replies.
- **Live report test is pending `GITHUB_TOKEN`.** `/healthz` still answered `{"ok":true,"configured":false}`; the worker was not redeployed and no live issue was filed. Offline checks passed (`node --test report/test/report.test.js`, `node --check report/worker.js`, `python3 -m unittest tests.test_report_intake`), and a manual **Channel reports** dry run (`apply` unchecked) finished green with `APPLY: false` and 0 open channel-report issues to read.
- **Release plumbing.** VERSION 1.1.44 → 1.1.45 (`versionCode 101450000`); short release notes under the short-notes rule, README build target, both app READMEs and generated version surfaces moved together. `PUBLISHED_VERSION` and `SITE_VERSION` move to 1.1.45 with the update notice, download site, blocked-build page and Hub.

## 2026-12-29 — Re-probe the remaining plex HTTP 429 links

- **The remaining 706 `epg.provider.plex.tv` HTTP 429 links were re-probed.** A deep probe (timeout 15s, retries 2, 8 workers, 2 per host) finished 2026-12-29T18:33:25Z: 285 now play (`hls, segment ok`), 85 confirm dead (`HTTP 404`), and 336 still return HTTP 429 (304 on a variant URL, 32 on the master). The plex 429 pile drops from 706 to 336, plus the 1 HTTP 503 link. `unverified_retry` now records 899 working, 370 offline, 15 blocked and 5,318 unreachable across the 6,602 re-probed rows.
- **Working links recorded.** Of the 285 working links, 138 were already in `playlists/PremiumTV.m3u`, 120 belong to stations served by another published link and stay unpublished, and 27 missing stations (UK 6, Mexico 5, Canada 4, France 4, Spain 4, USA 4) were added to `playlists/sources/curated-channels.m3u` and published in the merged playlist, country slices, category shelves and local channels. `restored_via_reprobe` now lists 129 promoted links (102 earlier + 27 new).
- **Conclusive dead links quarantined and triage moved forward.** All 85 HTTP 404 links were added to `playlists/checks/quarantine.json` as offline entries with reason `HTTP 404` (3,041 entries total; 2,506 active). The regenerated triage sheet shows 4,486 confirmed-dead links (4,116 in the report plus 370 from active quarantine), 10,345 unverified links (down from 10,430) and 3,525 lost stations. The 85 dead links leave 33 stations served by another published link and 52 newly lost stations; none had an untried candidate, so 52 dropped decisions were added. The ledger now holds 3,573 decisions (19 restored, 3,554 dropped), and every lost station has a decision.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Record the re-probe's 285 dead links in quarantine and triage

- **The 285 confirmed HTTP 404 links are recorded.** All 285 `epg.provider.plex.tv` links that the run `20261229T155049Z-3072` re-probe confirmed offline with HTTP 404 (finished 2026-12-29T17:27:25Z) are now offline entries with reason `HTTP 404` in `playlists/checks/quarantine.json`. None was in `playlists/PremiumTV.m3u`; the scraper and deep check now hold them dead instead of probing them again. The ledger's `unverified_retry` records 285 quarantined dead links, 200 lost stations and 195 new dropped decisions.
- **Triage data moved forward.** `scripts/triage_links.py` now counts an unverified report row as confirmed dead when its URL has active quarantine evidence. The regenerated triage sheet shows 4,401 confirmed-dead links (4,116 in the report plus 285 from quarantine) and 10,430 unverified links (down from 10,715). The 285 links belonged to 200 lost stations: 5 already had a dropped decision, 194 had no untried candidate, and Smurf TV's one archive candidate returned HTTP 403 (auth or geo-block), so all 195 newly lost stations are recorded as dropped. The ledger now holds 3,521 decisions (19 restored, 3,502 dropped), and every lost station in the sheet has a decision.
- **Tests.** Offline tests in `tests/test_triage_links.py` cover active quarantine evidence moving unverified rows to confirmed dead and the CLI reading `checks/quarantine.json` next to the report.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Bound jmp2.uk probes per scrape run

- **Per-run budget for paced hosts.** `scripts/scraper.py` now caps `jmp2.uk` at 600 probes or 20 minutes per run in `HostLimiter` (`HOST_RUN_BUDGETS`). At one probe every two seconds, the 5,168 jmp2.uk links seen on 2026-12-29 would need about 2.9 hours, longer than the scrape's 60-minute timeout. When the budget is spent, `wait_for_slot()` returns `False`; `check_channel()` marks the link `unverified` with reason `HTTP 429 (jmp2.uk per-run probe budget reached; deferred as unverified)` instead of waiting, and `scripts/link_check.py` classifies it `unreachable`. The scrape log names the deferred count, and the run finishes and publishes within its timeout. Previously published links stay in the playlist through the normal retention grace.
- **Rotation across runs.** Budgeted links are rotated after the last URL that got a probe slot, stored in `playlists/checks/paced-host-cursor.json`. Successive runs probe successive slices, so deferred links are not starved.
- **Tests.** Offline tests cover the probe and time budgets, `check_channel` and `link_check` deferral, cursor rotation, and a scrape run that publishes while jmp2.uk links are deferred.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Exclude the notice entry from restored playlist counts

- **Restored USA counts no longer include the update notice.** `scripts/probe_lost_stations.py` now drops the sanctioned `tvg-notice="app-update"` entry before folding, ordering and counting a restored country or A&E playlist, keeps the notice line in the file, and makes `assert_header_count()` ignore it. This prevents a restored USA feed from writing one channel too many in its header and README row. An offline test in `tests/test_probe_lost_stations.py` covers a USA playlist that already carries the notice.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Restore working links from the unverified re-probe

- **102 missing stations from the re-probe are published again.** The run `20261229T155049Z-3072` re-probe found 303 working links that were not published. 102 of them (31 from jmp2.uk, 71 from epg.provider.plex.tv) belonged to 102 stations missing from `playlists/PremiumTV.m3u`: Canada 19, Mexico 15, UK 13, Australia 13, International 9, Spain 8, France 6, Brazil 5, USA 5, and Sweden, Denmark and Norway 3 each. Each link was added to `playlists/sources/curated-channels.m3u` and published in `playlists/PremiumTV.m3u`, its country playlist, and the category shelves. The other 201 working links belong to stations already served by another published link, so they stay unpublished.
- **PBS Kids restored and its decision updated.** `pbskids|INTERNATIONAL` was also a dropped ledger decision. Its working re-probe link is now published, and its ledger decision is restored: the ledger holds 3,326 decisions (19 restored, 3,307 dropped). The triage sheet for run `20261229T155049Z-3072` still shows 4,116 dead and 10,715 unverified links (matching `playlists/report.json`), 3,278 lost stations (down from 3,279), and every lost station has a recorded decision. `unverified_retry` records the 102 promoted links and the 201 left unpublished.
- **Shelves, site data and checks refreshed.** `build_categories.py`, `triage_links.py`, `build_site_data.py` and `verify_playlists.py --require-shelf` were re-run; the USA playlist header count was corrected to exclude the notice entry.

## 2026-12-29 — Pace jmp2.uk probes for its rate limit

- **jmp2.uk probes now wait for the host's limit instead of burning retries.** `scripts/scraper.py` drops jmp2.uk from the 32-connection high-capacity list and paces it to its measured five requests per ten seconds (one request every two seconds, one connection slot). A new host-level cooldown in `HostLimiter` pauses every probe of a host for the Retry-After delay after HTTP 429; `check_channel` and `scripts/link_check.py` both use it and honour Retry-After for retries. Offline tests in `tests/test_scraper.py` and `tests/test_link_check.py` cover the pacing and Retry-After backoff.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry.

## 2026-12-29 — Link triage for the 11:06 AM scrape (data only)

- **The triage sheet matches the 11:06 AM scrape.** Regenerated `playlists/checks/LINK-TRIAGE.md` and `playlists/checks/link-triage.json` for run `20261229T155049Z-3072`: 4,116 confirmed-dead links and 10,715 unverified links, both equal to `playlists/report.json`. No app code or version changed.
- **Every lost station on the six worst dead-link servers is decided.** The servers are epg.provider.plex.tv (422 dead links), jmp2.uk (166), www.youtube.com (126), youtu.be (123), tvsen6.aynaott.com (55) and playlist.xtemus.com (50 dead links; the xtemus source has 236 entries with 174 dead). Nine new lost-station candidates were deep-probed: Adventure Earth, CinePride and COPS played and were restored to `playlists/sources/curated-channels.m3u` and published; Fem, NRK 2, Sky Arte, TV Norge, Documentary+ and Barbie and Friends failed and were dropped. The 623 remaining lost stations on those six servers had no untried candidate; each is recorded as dropped in `playlists/checks/link-triage-decisions.json`.
- **Every other lost station in the scrape is decided too.** The remaining 2,549 lost stations from the other sources (iptv-org 1,795; aria-plus 191; free-tv 175; openstream 138; m3upt 68; BDIX-IPTV 66; tdtchannels 46; aria 26; doms9 16; nexonic-iptv 12; matthuisman-mjh 10; lg-channels 3; VIP-m3u-playlist, xtemus and israel-tv-plus 1 each) had no untried candidate in the archive or source copies. Each is recorded as dropped with that reason, so all 3,279 lost stations in the run `20261229T155049Z-3072` triage sheet have a recorded decision. The ledger now holds 3,326 stations: 18 restored, 3,308 dropped.
- **The two largest unverified piles were re-probed.** All 5,168 jmp2.uk unverified links were deep-probed with one retry: 172 now play, 4,981 still return HTTP 429 (the host throttle returns Retry-After: 10 after about five requests), 14 return HTTP 403 and 1 returns HTTP 401. All 1,434 epg.provider.plex.tv unverified links were deep-probed, then the 1,233 transient failures were retried: 442 now play, 285 confirm dead (HTTP 404), 706 still return HTTP 429 and 1 returns HTTP 503. HTTP 429 was the only reason in the report for both piles (5,103 of 5,168 jmp2.uk links; 1,434 of 1,434 plex links) and remains the dominant result; per-host counts are in the ledger's `unverified_retry`.
- **The three optional sources are intentionally off.** `eja-tv-feed`, `stepdaddylivehd-instance` and `dlive-sx-feed` reported `not_configured` with zero entries because `EJA_M3U_URL`, `STEPDADDYLIVEHD_PLAYLIST_URL` and `DLIVE_M3U_URL` are unset, as documented in `docs/SOURCE-HUNT-2026-12-23.md`. No source was enabled or disabled.
- **Site data refreshed.** `python scripts/build_site_data.py` was re-run for this entry and `--check` passes.

## 2026-12-29 — Fold singleton categories after the live-event gate

- **Late link checks no longer leave one-channel shelves after the live-event gate.** `quick-update.yml` and `link-check.yml` now run `scripts/fold_published_singletons.py` right after the gate, before the USA mirror and category shelf are built. A removed event entry can no longer leave a singleton category that fails the offline checks.

## 2026-12-29 — Bound stale offline schedule recovery

- **Recovered offline games no longer stay under Live Now indefinitely.** `scripts/build_live_schedule.py` now records a first-seen time for fixture names recovered from the pool or refused by the gate. A recovered game drops out of `playlists/live-schedule.json` after 24 hours; its key stays tracked while the recovery source still names it, so a later rebuild cannot treat it as new and list it again. Tests cover expiry, the no-return rebuild, fresh entries, and schedules written before this change.

## 2026-12-29 — Version 1.1.44: Live events fixed

- **The Live Events schedule was empty on `main` and in the 1.1.43 builds.** `playlists/live-schedule.json` had 0 games, so the web, Android and macOS bundles shipped an empty Live Events tab. A no-op deep-check gate run had erased the refused-fixture list after the gate removed every event entry from the published playlist; the remaining games sat only in the pre-gate pool (`playlists/PremiumTV_all.m3u` and `playlists/sources/doms9-events.m3u`).
- **The schedule now recovers refused games and keeps them offline.** `scripts/build_live_schedule.py` lists pool-only fixtures as `offline`, and `scripts/live_event_gate.py` keeps the previous refused list when a re-run finds 0 event entries. Regenerating the schedule restored 39 fixtures for the current lineup with no invented kickoff times; the web build carries those 39 fixtures and replaces the whole list when a refreshed schedule arrives.
- **Offline suite and scrapes can run again.** The four failing `tests/test_release_1143.py` checks pass with the restored schedule, so the scheduled scrape is no longer stopped before it starts. The schedule rebuild remains on every scrape, quick update and deep check.
- **Draft release plumbing.** VERSION 1.1.43 → 1.1.44 (`versionCode 101440000`); short release notes under the short-notes rule, README build target, both app READMEs and generated version surfaces moved together. `PUBLISHED_VERSION` and `SITE_VERSION` stay at 1.1.43 until 1.1.44 is published; the support notice and download copy move with publication.

## 2026-12-24 — Version 1.1.43: Live events fixed

- **The shipped bundles carried no fixtures.** Counted on `main`: `playlists/live/USA.m3u` has 4252 entries, 7 of them matchup names, and `playlists/live-schedule.json` has 6 fixtures. The `v1.1.42` tag's schedule document has **0** games, and its playlist has no game feeds, so the installers and the web bundle shipped an empty Live Events tab. `main` and 1.1.43 carry 13 fixtures: the 6 playing games plus the 7 the gate refused. A new test fails when a built bundle has 0 fixtures or the tab renders 0 rows while fixtures exist.
- **A game with no working feed stays listed.** `scripts/live_event_gate.py` still keeps dead feeds out of the playlist, but `scripts/build_live_schedule.py` now merges its refused fixtures back into the schedule as `offline`, and all three clients list them as "stream offline" and do not let them be opened. The tab is therefore never emptied by the gate again.
- **Time filter and servers.** The Live Events tab shows "Live Now", then "Upcoming" with the kickoff date and time; a game older than four hours is hidden. Backup feeds from the "<Category> Backups" playlists now belong to their primary channel as fallback servers; the sidebar order on web, macOS and Android is All Channels, recently watched second, then every other category A-Z, with no Backups category.
- **Release plumbing.** VERSION 1.1.42 → 1.1.43 (`versionCode 101430000`); `PUBLISHED_VERSION`, `SITE_VERSION`, the README, both app READMEs, download site, blocked-build page, Hub and update notice moved together; `docs/data/site.*` regenerated.

## 2026-12-23 — Version 1.1.42: Live events restored

- **Follow-up release on the 1.1.41 theme.** The 2026-12-22 scrape brought a fresh EPG and the deep check patched dead links; the live-event gate kept refusing 6 fixtures with no working feed (5 of 11 entries published). Short release notes and the app build targets now name 1.1.42. The lone USA spare feed is filed under United States Backups so no published playlist has a one-channel category, and the legacy USA feed stays in the warning phase with the notice entry for the updated support window instead of a frozen banner.
- **Release plumbing.** VERSION 1.1.41 → 1.1.42 (`versionCode 101420000`); short release notes under the short-notes rule, and `PUBLISHED_VERSION`, `SITE_VERSION`, the README, both app READMEs, download site, blocked-build page, Hub and update notice (`update-below-newest` now covers through 1.1.41) moved together; `docs/data/site.*` regenerated.

## 2026-12-22 — Source audit (VERSION remains 1.1.41)

- Network probe to VipoTV returned HTTP `000` (`SSL_ERROR_SYSCALL`); VipoTV inspection and Xumo/Whale TV+/STIRR replacement measurements are BLOCKED-NETWORK. No speculative feeds were added.

- Ran `scripts/source_audit.py --probe 6` and `scripts/source_verification.py check`; recorded the full measurement in `docs/SOURCE-AUDIT-2026-12-22.md`. The audit host reported 0/N for all deep samples, so health is inconclusive; verification recorded zero demotions.
- VipoTV and replacement feeds could not be fetched from this environment's restricted outbound network. No speculative source or playlist was added. The audit documents the evidence gap and deferred measurements.
- Confirmed `VERSION` is 1.1.41; no version bump.

## 2026-12-20 — Version 1.1.41: Live events restored

- **The Live Events tab was empty in the 1.1.40 installers.** The 1.1.40 release was built from merge commit `574178577`, whose `playlists/live/USA.m3u` had no game feeds and whose `playlists/live-schedule.json` had zero fixtures (`live/USA.m3u` held one `Chef vs Chef` channel only). The deep checks on 19–20 Dec had pruned expiry-dead live-event feeds, and the scheduled scrapes that would have added fresh games were blocked by the failing offline test. A fresh scrape on 20 Dec (run `50658815855`, publish `b13264066`) restored 21 event entries/17 fixtures, and the 13:40 catch-up (`51551ec00`, run `20261220T182852Z-3059`) restored 32 entries/27 fixtures; the rebuilt web bundle from that tree carries all 32 event channels and 27 schedule games.
- **Release 1.1.41 bundles the restored data.** The walk-through found no parsing or scheduling bug: `build_live_schedule.py`, `build_bundle.py`, the web build and the three apps' `live-events` parsers all group the current fixtures. The cause was stale bundled data in the release tree; cutting 1.1.41 from the fresh `main` ships the 27 fixtures inside the APK, both Mac installers, the Linux builds and the web player.
- **Release plumbing.** VERSION 1.1.40 → 1.1.41 (`versionCode 101410000`); short release notes, README, both app READMEs, download site, blocked-build page, Hub, update notice (`update-below-newest` now covers through 1.1.40) and `PUBLISHED_VERSION`/`SITE_VERSION` moved together; `docs/data/site.*` regenerated.

## 2026-12-19 — Version 1.1.40: Side player and scraper guard

- **Side player verified on all three platforms.** The web contract holds in `web/src/app.js`: `#player-loading` keeps `pointer-events: none`, and one click on the docked picture calls `expandPlayer()` only in the mini state, so controls, transport and the gesture/error overlays keep their own clicks. `npx playwright test test/browser/side-player.spec.cjs` passes on both input modes. Android's docked root `Surface` is focusable only when `expanded`, now pinned in `tests/test_android_110.py` as well as `tests/test_release_1130.py`. macOS has its own picture-click listener that calls `expandPlayer()` in the mini state, covered by `macos/app/test/renderer.test.js`. No expand/collapse animation or dock height changed.
- **#205 hardening: the download-page fallback is loud.** When the newest published stable release is incomplete, `scripts/build_site_data.py` now fails the build with an error naming that release and its missing assets instead of silently promoting an older version. `tests/test_site_data.py` covers a fake incomplete newest release and a complete one.
- **#206 confirmation.** `scripts/schedule_guard.py` dispatches the newest due slot (`max(due, key=start_utc)`), `schedule-guard.yml` also runs on `workflow_run` of "Scrape playlists" and push to main, and `scripts/build_site_data.py` strips the `(catch-up +...)` suffix from `stats.last_run_label`. The newest `playlists/run-history.jsonl` entry in this branch (`20261219T024015Z-3115`, catch-up `+22h 10m`) predates d29e385; no scrape has run after the guard fix yet, so the next cycle must confirm a catch-up delay in minutes.
- **Release plumbing.** VERSION 1.1.39 → 1.1.40 (`versionCode 101400000`); release notes under the short-notes rule, and `PUBLISHED_VERSION`, `SITE_VERSION`, the README, both app READMEs, download site, blocked-build page, Hub and update notice moved with it; the notice's `update-below-newest` rule now covers through 1.1.39. Regenerated `docs/data/site.*` and the feed so the committed copy matches the live API.

## 2026-12-17 — Fold duplicate category spellings

- **Five duplicate category pairs fold onto one label each.** Upstream indexes published case-only duplicates (`GAME SHOWS`, `REALITY`, `EN ESPAÑOL`, `CRIME`) and a punctuation-only `Animals + Nature` alongside `Animals & Nature`. `scripts/categorize.py` now maps those five explicit aliases, including their `Backups` companions, to `Game Shows`, `Reality`, `En Español`, `Crime` and `Animals & Nature`; exact `REALITY` group labels resolve before the broader Lifestyle pattern. `scripts/scraper.py` folds duplicate group titles onto their canonical label and keeps the backup suffix instead of re-judging them by channel name. Other small groups (`Crime Drama`, `True Crime`, `Game Show`, `Daytime + Game Shows`, `Competition Reality`, `Animals`, `Nature`) keep their labels. Tests in `tests/test_categorize.py` and `tests/test_playlist_verification.py` pin the fold; the published playlist, category split, shelf, country/combined playlists, guide and site data were regenerated.

## 2026-12-17 — Fold the Valenciana backup singleton

- **No one-channel category in the published playlist.** The 2026-12-16 deep check left `C. Valenciana Backups` with one spare link while 15 primaries stayed under `C. Valenciana`, so `tests/test_release_1137.py` caught the one-channel group in `playlists/PremiumTV.m3u`. `SINGLETON_FOLDS` now files the region label on `Europe` (like Madrid, Castilla y León, Murcia and Navarra), so the lone spare folds onto `Europe Backups` while the primaries keep their shelf. `tests/test_categorize.py` pins the move, and the published playlist, category split, shelf and site data were regenerated.

## 2026-12-15 — Version 1.1.39: Scrape recovery

- **A fresh successful scrape can open the staleness gate.** The gate compared only *other* runs in `playlists/run-history.jsonl`, so after the last good run (2026-12-10T15:25Z) fell outside the 36-hour window, even a perfect run would still be refused; because the workflow also skipped the commit that records diagnostics while blocked, the history could never gain the entry the gate needed. `scripts/staleness_gate.py` now counts this run's own history entry when it is a covering status, exit code 0 and a completed check, while a failed or unchecked current entry still never counts and the 36-hour limit is unchanged. `tests/test_staleness_gate.py` replaces the old self-exclusion test with the recovery case and pins failed, unchecked, stale and older-fallback cases.
- **The relay descriptor matches the live playlist again.** The 2026-12-14 deep check removed five dead links from `playlists/live/USA.m3u`, leaving 4,240 unique URLs while `relay/relay.json` and `relay/README.md` still said 4,245; both tests in `tests/test_relay_descriptor.py` went red before the scraper could start. The descriptor and README counts were regenerated (4,240 feeds, 774 plain HTTP), and `scripts/sync_relay_descriptor.py` now runs in both the scrape and deep-check workflows before tests and after playlist changes, with the relay files added to their commits, so the descriptor cannot drift again.
- **Android's docked side player no longer has a dead D-pad stop.** 1.1.30 made the player's root `Surface` focusable so the full-screen player could own remote keys, but it stayed focusable in the dock as well — with no focus ring and no OK action, so D-pad focus could land on it and OK did nothing. The root is now focusable only when `expanded`, leaving the dock's picture and its buttons directly reachable. The Kotlin build and emulator gate were not available in this sandbox; the release build and smoke gate verify the change.
- **Release plumbing.** VERSION 1.1.38 → 1.1.39 (`versionCode 101390000`); release notes under the short-notes rule, and `PUBLISHED_VERSION`, `SITE_VERSION`, the README, download site, blocked-build page, Hub, macOS README and update notice moved with it; the notice's `update-below-newest` rule now covers through 1.1.38.
- **The web docked player answers its picture click.** Clicking the picture of the side player did nothing on the web: the connection overlay covered the stage without `pointer-events: none`, so the tap died on an informational spinner, and behind it no stage click handler had ever existed (Android taps through `tvClickable`, macOS through its own listener — verified end to end in a Chromium harness). `#player-loading` now lets clicks through and one click on the docked picture calls `expandPlayer()`, guarded to the mini state so the controls, transport and the interactive gesture/error overlays keep their own clicks. `web/test/browser/side-player.spec.cjs` pins the contract on both input modes: the overlay passes the click, the picture grows the dock, a channel card still changes the channel while the dock holds it, Enter on a card switches, and the switch survives a resize.
- **A refused run still records itself, and the commit push survives the build-log bots.** The gate's own recovery entry (above) is the primary path; the workflow also keeps a second commit step so a run that is refused for another reason still lands STATUS/report/run-history with the seven publish paths excluded — the next cycle then has a fresh entry to compare. Both commit steps retry with `git pull --rebase --autostash -X theirs` and a merge fallback, the loop `android-build.yml` already proved: the build-log bots push to the branch mid-run, and a plain rebase loop lost all three attempts in run 49530761168. `http_error_detail()` makes a refused run's notification print the response body instead of crashing on Python 3.11's `HTTPError.read()`.
- **Schedule guard wording follows the code.** `docs/SCHEDULE-GUARD-2026-12-10.md` now counts the four scrape.yml steps; `December10RegressionTest` keeps reproducing the +14h 09m slot shape, coverage stays bounded to 90 minutes, and dropped slots count as covered only through an explicit guard catch-up.

## 2026-12-10 — The last one-channel categories after the scrape

- **Five one-channel categories are folded.** The 3:07 AM scrape left `playlists/PremiumTV.m3u` with a rail row each for Adelaide, Adelaide Backups, Brisbane, Oceania and R. de Murcia Backups, which `tests/test_release_1137.py` caught. `SINGLETON_FOLDS` now files the two Australian city labels on Australia, Oceania on International and R. de Murcia on Europe, so its lone spare follows to Europe Backups; `tests/test_categorize.py` covers all four moves. The published playlists and the category shelf were rebuilt: 19,827 channels in 169 groups (174 before), with no URL lost.
- **The relay and the site follow the published feeds.** `relay/relay.json` and `relay/README.md` now state the 4,277 unique feeds in `playlists/live/USA.m3u` (the plain-`http://` count moved 775 → 783), the site lineup drops the three retired shelves (106 → 103 categories), and the Categories rebuild checklist in `AGENTS.md` now ends with `build_site_data.py` and its `--check`, so a rebuild cannot leave the site stale again.

## 2026-12-08 — Version 1.1.38: Steadier shelves

- **A country playlist can no longer spend a rail row on one channel.** 1.1.37 folded one-channel categories in the merged playlist, but `playlists/countries/USA.m3u` and the live USA feed only carry one country's channels, so a label with two channels library-wide could still arrive with a single member there — 16 such groups were published. `scraper.write_country_playlists()` now runs `categorize.fold_singleton_groups()` on each country's channels before sorting, and the fold table gained `Drama → Movies` for the one label it did not yet cover. Both USA files were repaired in place with no channel lost (4,473 and 4,472 entries).
- **A retired event link can no longer survive in the category split.** The nightly deep check retires dead event URLs and removes them from `PremiumTV.m3u`, but `playlists/categories/*.m3u` was only rewritten by the scrape pass — so `Sports.m3u` still advertised 44 retired URLs after the check that removed them. `write_category_playlists()` now filters the retired-hash registry (`live_event_gate.load_retired_hashes()`), the split was regenerated from the published playlist, and the deep-check workflow rebuilds the split before it publishes the shelf.
- **The browser filters its library once per change, not per repaint.** `renderChannels()` runs on every keystroke, tab switch and sort, and each run called `health.filterChannels()` over the whole published library. The result is now cached against the library array and the dead-feed Set, both of which are replaced rather than mutated, so a repaint is a lookup. Measured in this sandbox on 19,751 channels: 0.46 ms per call before, 0.00001 ms cached.
- **NFL RedZone is tracked again.** Its two known public feeds answer 404 — the channel only broadcasts during Sunday game windows, and both links are event feeds that expire — so it was dropped from every published list and the hunt reported "no candidates". The priority target now matches `NFL RedZone HD` and `NFL Sunday Ticket RedZone` as well, and its note records the Sunday-window rule so the nightly hunt never publishes an unverified feed. It returns automatically when a feed deep-probes as working.
- **Release plumbing.** VERSION 1.1.37 → 1.1.38 (`versionCode 101380000`); release notes under the short-notes rule, and `PUBLISHED_VERSION`, `SITE_VERSION`, the README, download site, blocked-build page, Hub, macOS README and the update notice moved with it; the notice's `update-below-newest` rule now covers through 1.1.37.

## 2026-12-08 — WGAL: the live door leads again (issues #149–#155)

- **The retired Hearst alias is out of the source.** `d2b9k7mmyhvjw4.cloudfront.net/…/wgalLive-v2/90f3abbf…` answered HTTP 504 `Unable to obtain template playlist` on every probe from 2026-11-25 (issues #149, #150, #152, #153, #154) through 2026-12-08, yet it stayed published as WGAL's first door because a 5xx counts as transient and is never dropped. WGAL now leads with the station's own unsigned Uplynk channel (`content.uplynk.com/channel/f5877…`), which a master → variant → 720p segment probe on 2026-12-08 returned working with a fresh program date-time, and keeps the Local Now door as its single backup. Local Now only answers with its advertising parameters attached, which is why issue #155 could not shorten that URL.
- **The quarantine entry that hid the live door is gone.** The deep check quarantined that Uplynk channel on 2026-12-06 on one `variant HTTP 403`, recorded against a variant URL that carried no playback token, so the scraper treated the only playing door as dead for seven days and kept publishing the 504 alias. The entry was removed after the same URL passed the same master → variant → segment probe, so the channel is published from `playlists/sources/local-channels.m3u` again instead of being filtered out.
- **No published playlist has a one-channel category again.** The BDIX source files its Bangladeshi channels under a bare `Review` label, and in the two USA lists that label held only Biswa Bangla 24 plus its spare feed — two rail rows for one station, which `tests/test_release_1137.py` caught. `SINGLETON_FOLDS` gains `review → International` (the shelf those channels belong on), both USA playlists and the merged playlist were rebuilt with `rebuild_playlists.py` (`--no-categories` for the two USA files) and the `categories/` shelf regenerated: no URL was lost, all three lists report zero one-channel categories, and `tests/test_categorize.py` pins the fold and its spare.
- **A single refused variant can no longer bury a live feed.** A variant URI can carry a short-lived playback token (Uplynk's `?pbs=`) or name the CDN host the provider picked for that one request, so a refusal there does not mean the channel is gone — the player would fetch the master again and follow the variant it is handed then. `link_check.verify_link()` now re-probes a failed variant once against a freshly fetched master before it records anything, so one 403 cannot write a quarantine entry or a deep-check verdict for a feed that plays. A second failure from the fresh master is still recorded exactly as before, and `tests/test_link_check.py` pins both halves: the recovery (and that a recovered link never reaches the quarantine) and the still-refused case.
- **Repaired in place.** `playlists/PremiumTV.m3u`, `playlists/PremiumTV_all.m3u`, `playlists/countries/USA.m3u`, `playlists/live/USA.m3u` and `playlists/categories/NBC.m3u` carry the live door, `playlists/local-channels.json` was regenerated so the apps' local-stations panel points at it, and the `categories/` shelf was rebuilt; `verify_playlists.py --strict` reports 0 problems.
- **What the probes settled for the rest.** Crime 360's published Xumo door still deep-probes working (1080p), so #149/#150 need no change; the Tubi live-news manifests in #151 answer 000 and are not a usable door; localnow.com, verylocal.com and wgal.com/watch-live expose no static manifest beyond the two configured doors.

## 2026-12-06 — Version 1.1.37: Surprise me

- **A Surprise me button on every client.** The web player, the Mac renderer and Android each gain one control: **⤮ Surprise me** opens a channel at random from exactly the list on screen — the category, personal shelf or search result the viewer is browsing, or the whole library on the landing page. The shared rule is small and pure in each tree (`store.js` `surpriseChannel()`, `renderer/surprise.js`, `ui/SurpriseChannel.kt`): a spare feed ("X (Backup 1)") is never picked, because a failover shown as a new channel is not a surprise, and the channel already playing is skipped, so the button always changes the picture. A shelf with nothing else left says so instead of reopening the same stream. The web helper and the macOS helper are covered by `web/test/store.test.cjs` and `macos/app/test/surprise.test.js`; Android's JVM test is `SurpriseChannelTest`.
- **No category has one channel any more.** The published taxonomy keeps whatever label an upstream index shipped when nothing recognisable replaced it, and a handful of those labels only ever fit one stream: "Ambiance" held a Yule log, "Bowling" held Bowling TV, "Tv Shows" held one chat show, "Castilla y León" one regional channel. A player spent a whole rail row on each, and the channel was invisible from the shelf it would otherwise be filed under. `categorize.fold_singleton_groups()` now runs after the primary/backup split: a category with exactly one channel moves that channel to the shelf the fold table names (Animals → Documentary, Bowling → Sports, Latin → Movies, INSPIRATION + FAITH → Religious, and so on), and a lone spare goes to the destination's own Backups group. A destination that does not exist in that library, or a label nobody has filed yet, sends the channel to `Other` instead of inventing another one-channel shelf; curated categories, `Other` and the end-of-support notice entry are never folded.
- **Measured on the published lists.** Before the rebuild, the USA feed had 20 one-channel categories among 86 groups and the world feed 34 among 200. After it: none, with every channel kept (4,155 USA entries, 19,013 world entries) and the group count down to 65 and 166. The world feed also lost labels that only existed as stale upstream spellings. `tests/test_categorize.py` covers the fold table, the backup rule, the `Other` fallback and the curated exemptions, and the release test checks the published playlists themselves.
- **The notice entry stays out of the taxonomy.** The legacy USA feed carries the one sanctioned `tvg-notice="app-update"` entry that every current app drops. A rebuild now leaves it exactly as published (`is_app_notice()` in `assign_categories`, the backup split and the fold) instead of classifying it as a channel — 1.1.36's rebuild path would have moved it into a genre group.
- **Regenerated with the new taxonomy.** `playlists/PremiumTV.m3u`, `playlists/countries/USA.m3u` and `playlists/live/USA.m3u` were rebuilt, the `playlists/categories/` split follows them (the stale `Sports.m3u` that still carried nine retired event URLs is gone), `categories/` was rebuilt from the published order, and `playlists/local-channels.json` follows the rebuilt names. `verify_playlists.py --require-shelf` reports 0 problems and the full Python suite passes.
- **Release plumbing.** VERSION 1.1.36 → 1.1.37 (`versionCode 101370000`), release notes under the short-notes rule, and `PUBLISHED_VERSION`, `SITE_VERSION`, the README, download site, blocked-build page, Hub, macOS README and the update notice moved with it; the notice's `update-below-newest` rule now covers through 1.1.36.

## 2026-12-04 — Version 1.1.36: Live WGAL and source audit

- **A source audit you can re-run.** `scripts/source_audit.py` parses every enabled source the way the scraper does (including `include_groups` / `exclude_groups`), subtracts its siblings, and reports the published addresses only that source carries, plus the same test on normalised channel names. The published playlist cannot answer this question: it is the union every source helped build, so the tool compares each source with that union minus the source. `--probe N` adds a deep sample (master → variant → media segment) through the same verifier `link_check.py` uses; `tests/test_source_audit.py` pins the normalisation, the ownership rules and the verdicts.
- **What the audit found.** `iptv-org` is the backbone: 7,131 of its 11,466 published addresses are its alone. `samsung-tv-plus` (2,680), `plex-live` (2,852), `aria-plus` (1,656) and `free-tv` (1,300) follow. `aria` and `doms9-events` are fully redundant — every address they publish is also carried by a sibling — and stay as resilience, not coverage. `xtemus` is distinct but thin (2 of 6 sampled feeds played here, consistent with its recorded 9.8% rate). A geo-blocked provider can look dead from the wrong host, so health is reported separately and never changes a source's contribution verdict. The full table and the candidates that were measured but not added are in `docs/SOURCE-AUDIT-2026-12-04.md`.
- **WGAL is live from the station's own channel.** The player on `wgal.com/nowcast` exposes an unsigned Uplynk channel (`content.uplynk.com/channel/f5877…`). On 2026-12-04 its 720p media playlist advanced `#EXT-X-MEDIA-SEQUENCE` from 0 to 4 in 20 seconds, carried a fresh program date-time and served a 1.38 MB segment: a live linear feed, not a stored replay. `playlists/sources/local-channels.m3u` now leads with it; the signed Hearst/Uplynk address and Local Now stay behind it as `NBC Backups`, and the three still fold into one channel with one guide id. Between newscasts the station itself runs its NOWCAST loop; no public feed carries NBC primetime, which is a rights boundary rather than a missing URL. The published `PremiumTV_all.m3u` that the 1.1.36 installers bake still carries the old WGAL entry, so the new door reaches the published playlist, and the builds after it, on the next scrape.
- **Three measured sources added.** Local Now (542 entries, 371 channel names new to the published corpus, 8/8 deep sample), Vizio WatchFree+ (482 entries, 124 new names, 8/8) and LG Channels (200 entries, 34 new names, 8/8), plus the LG generator's own XMLTV guide (200 channels, 1,895 programmes) in `epg_sources.fixed`. Cached copies are committed so the first scrape and the audit have a local fallback. Xumo, Whale TV+, STIRR and TCL were measured and held back or rejected with the numbers in the audit doc.
- **The web player can share a channel.** Web 0.2.0 adds a **Share** button to the player that copies an address with `?channel=<id>`; opening that address loads the library and starts the channel, and an unknown key says so instead of guessing. `store.channelParam()` and `store.channelLink()` are pure and covered by `web/test/store.test.cjs`; no other player behaviour changed, and a link carries no viewing history.
- **Release plumbing.** VERSION 1.1.35 → 1.1.36 (`versionCode 101360000`), release notes under the short-notes rule, and the Android/macOS READMEs plus the web edition's own 0.2.0 moved with it.

## 2026-12-03 — Version 1.1.35: Faster library search

- **Typing in the search field costs one pass, not one pass per channel.** The Channels search is library-wide, and it filtered every channel on every keystroke while lower-casing that channel's name, category and country inside the filter — about twelve thousand short strings per letter on the published USA lineup, on the thread that also repaints the grid. Android now builds a `LibrarySearchIndex` once with the library (`LibrarySearch.kt`), the web player hands the same folded text to `S.searchIndex()` (`web/src/store.js`), and the macOS renderer caches one folded string per channel in a `WeakMap`. Nothing about the answer changed: name, category, country and the exact `tvg-chno`, in playlist order, and an empty query still matches nothing.
- **The fields are joined by a newline, so nothing new can match.** A query must sit inside one field; it can no longer be stitched together out of the end of one and the start of the next. `LibrarySearchTest`, the new `store.test.cjs` case and the macOS renderer test all pin the indexed answer against the old one, query by query.
- **Measured, not assumed.** The web player's fold-everything-per-keystroke path took 4.7 ms per keystroke on the published 3,940-channel lineup in this sandbox; folding once per library load takes 1.4 ms and 3.4 ms of one-off work, with byte-identical results. Android's index is the same change in Kotlin; its JVM tests are in `android/app/src/test/kotlin/com/premiumtv/app/ui/LibrarySearchTest.kt` and run in CI (`./gradlew testDebugUnitTest`), because this checkout has no Android SDK.
- **The Android README names the build it ships again.** It still called the APK a "1.1.6 build target" at 1.1.34 — seven minor versions behind every machine-read surface — because `scripts/new_version.py` never rewrote those two prose lines. Both are rewritten and checked now, so the page cannot drift again.
- **The holiday polish is untouched.** The date-gated Christmas look (1 December – 6 January) and the 1.1.33/1.1.34 card heights stay exactly as they were; `tests/test_release_1135.py` pins them along with the release surfaces.
- **Two stale published files that failed the gates are corrected.** `EPG/USA.xml` still listed `plex.tv.IFC.Films.Picks.plex` (one channel, 44 programmes) after the live USA feed dropped it, which failed both `test_android_bundle` and the guide/playlist contract tests — the same drift those tests were written for in 1.1.15. The nightly guide build regenerates the file; this run removes the orphan row and leaves every other listing untouched. `playlists/categories/Sports.m3u` also still carried a retired NBA feed (`tf.futbol-tv.online/timb`, a dead URL in the permanent retired-event registry) that only the biweekly archive sweep patches; it is gone, so the registry check passes on every published playlist.
- **Release plumbing.** VERSION 1.1.34 → 1.1.35 (`versionCode 101350000`); `PUBLISHED_VERSION`, `SITE_VERSION`, the README, download site, blocked-build page, Hub, macOS README and the update notice moved with it, and the notice's `update-below-newest` rule now covers through 1.1.34.

## 2026-12-02 — Version 1.1.34: Holiday polish

- **The Mac app gets the same steady guide scrolling.** Its renderer still carried one `contain-intrinsic-size: auto 140px` for channel cards, guide rows and event cards; because that property reserves an inner size, a guide row reserved about 166px for roughly 98px of card. Cards now reserve their own content heights — 108px, 61px, and 72px for a guide row with the live progress bar — and event grids, which are short, no longer use `content-visibility` at all.
- **Web category cards keep their height between 681 and 1200 pixels.** That breakpoint adds 17px padding over the 105px minimum, so the inner estimate is 69px there, not the 63px desktop value.
- **Everything from 1.1.33 is included.** The loading bar shows its stages on every refresh, web channel and category cards reserve their real heights, web guide rows count the live progress bar, and Android reads the calendar once per loading screen.

## 2026-12-02 — Version 1.1.33: Holiday polish

- **The web loading bar works on every library load again.** 1.1.32 hid `#library-progress` after the first successful load and never un-hid it, so every later Refresh — the toolbar button, the retry card and the live-events refresh — advanced a bar nobody could see. It also hid the element in the same frame as the 100% update, so the completion stage never painted. `progress()` now reveals the bar, and `finishProgress()` holds 100% for 420 ms (the 250 ms transition plus a buffer) before hiding it; a failed load still abandons it without claiming completion.
- **Long grids reserve each card's real height.** 1.1.32 applied one `contain-intrinsic-size: auto 130px` to three different cards. A channel card is about 186px tall, a category card 105px, and a guide row 100px (112px while it shows the live progress bar); because the property reserves an inner size and the browser adds padding and border, the single 130px estimate described none of them, so a long grid's scroll height changed as cards rendered and the scrollbar jumped. Each selector now carries its own content height, with smaller values at 680px and below, and the dead `.movie-card` rule went with the retired tab.
- **Android's loading screen stops reading the calendar every frame.** `christmasSeason()` built a `java.util.Calendar` on every composition, including each recomposition of the loading bar's 220 ms animation, while the library was parsing on the slowest chip in the room. It is now `remember { christmasSeason() }`, the three bauble colours are one top-level list instead of a fresh list per composition, and the motto uses the same curly apostrophe as the Mac and web copy.
- **1.1.25 is documented as no app version.** The GitHub `v1.1.25` release is a pre-release whose only assets are `BUILD-SOURCE-*` and `SHA256SUMS-*`: no APK, no `.dmg`, no `.pkg`. Its page originally described a Spotify preview this tree does not contain (it now carries a correction), so `release-notes-1.1.25.md` — which claimed Android `101250000` and macOS `1.1.25` — is removed. Its Movies & Shows note is held in [`docs/PLANNED-1.2.md`](docs/PLANNED-1.2.md) for the 1.2 line, which takes its number and name when it is cut.
- **The download data's release cache caught up with the release.** `docs/data/releases.src.json` had no `v1.1.32` entry at all, so regenerating `docs/data` from the repository promoted **1.1.31** while the README, the release page and the live site all named 1.1.32 (the Pages workflow refreshes the cache from the Releases API at deploy time, which is why the public page was right). The cache is refreshed from the API, and every local or CI regeneration now promotes the newest complete stable release.
- **The sources were re-checked, not just re-read.** Every configured `github.ref` was compared with its repository's default branch and every GitHub-hosted primary and mirror was fetched on 2026-12-02: all 19 address entries resolve, including `doms9`'s branch actually named `default` and `iptv-org`'s `gh-pages`. The only 404 is `master/index.m3u`, which is exactly why `gh-pages` is configured. No source change was needed.
- **Release plumbing.** VERSION 1.1.32 → 1.1.33 (`versionCode 101330000`); `PUBLISHED_VERSION`, `SITE_VERSION`, the README, download site, blocked-build page, Hub and update notice moved with it, and the generated `docs/data` payload was rebuilt. Python suite 1002, web 48 and macOS 173 — all green.

## 2026-12-01 — Version 1.1.32: Holiday polish

- **Long lists browse and switch snappier.** Off-screen cards, movie tiles, guide rows and category cards now skip layout and paint until they near the viewport (`content-visibility: auto`, the rule the macOS renderer has carried since 1.0.6, now on the web app too). The macOS renderer drops the `transform`/`box-shadow` hover transition and the dead hover lift itself — the 1.0.6 rule had already overridden them, so the transition animated properties that could never change. Android's `LazyVerticalGrid` keeps its `focusRestorer()`.
- **The web loading bar reports real stages again.** It used to sit at ten per cent for the whole library load and jump to 100 only at the end; `loadLibrary()` now advances it through Reading your library → Loading channels → Opening your channels. The macOS splash keeps the moving gold sweep it has carried since 1.1.3 (a test pins it).
- **A temporary Christmas look in every app, through 6 January.** Android's loading screen gains a deep pine palette, a Season's greetings motto suffix and three drawn baubles (holly red, gold, pine green) — no animation, TV-GPU still cheap. The macOS/Linux renderer (the Linux build is the same Electron renderer) and the web app take deep pine surfaces with holly-red accents and a Season's greetings tag line; the web build also retints `theme-color` while the season lasts. The download site and the Hub show a one-line seasonal ribbon. Date-gated from each app's own clock (1 December – 6 January, local time); everything reverts on its own, and the CSS is marked for removal with the app.js gate.
- **The iptv-org backups were repointed at the branch that actually publishes.** The fallback chain (GitHub Contents API and all three mirrors) pointed at `master`, which has no `index.m3u` at all — only the Pages primary could work. All of them now read `gh-pages` (verified blob `1aa1f001…`, 11,590 entries). The four discovery-promoted sources now carry explicit `ref`s (`iprtl/m3u` → `live`, `dor2500/israel-tv-plus` → `master`, the two `main` repos pinned explicitly); the scraper's `main` default had made the first two unfetchable or silently wrong. See [`docs/SOURCE-AUDIT-2026-12-01.md`](docs/SOURCE-AUDIT-2026-12-01.md).
- **M3UPT contributes its official groups again.** `include_groups: ["TV"]` became an exclude list: the dated replay-panel groups (PCNELID, Eixo do Mal, IEGCQT — 494 entries, pirated rebroadcasts) and the six DRM test cards stay out; official Rádios (85), Beachcam (194) and the RTP documentary strands (O Planeta Vivo, 100 ou Mais) now ship. Measured effect: ~288 new official URLs in the corpus, versus 3 under the old filter.
- **No new sources; vbskycn stays as configured.** Its 74 unencoded new URLs must prove themselves in the next CI scrape's link check, as every source does — a dev-sandbox probe cannot reach those hosts (this environment only speaks to GitHub and package registries), so no verdict was invented. doms9 is unchanged: its events feed already flows through the live-events gate, which is where those 327 URLs belong.
- **Release plumbing.** VERSION 1.1.31 → 1.1.32 (`versionCode 101320000`); audit data under `playlists/checks/audit-2026-11-30/` retained for provenance; `tests/test_release_1121.py` and `tests/test_scraper.py` updated for the M3UPT filter. Python suite 990, web 48, macOS 173 — all green. Publish (merge to `main`, then Actions) is still the deliberate step documented in [`docs/RELEASING.md`](docs/RELEASING.md).

## 2026-11-29 — Version 1.1.31: Player info on demand

- **The ⓘ Info button shows the card again.** A remote's OK press on the button arrives as a key press first, and the key-press recall had already put the card up; the button's own action then flipped it back down. It now recalls — show the card, never hide it — so the one button a viewer presses to read the channel cannot do the opposite of its label.
- **A recall restarts the ten-second countdown.** `infoVisible = true` is not a state change when the card is already up, so `LaunchedEffect(infoVisible, …)` never re-ran and the deadline stayed where it was: recall at second nine and the card vanished a second later. Every recall now bumps `infoRecalls`, which the timer keys on, so the card gets its full ten seconds after the last ask — from a key, the button, a tune or a feed-switch notice.
- **One recall path.** `recallInfo()` is the only place the card is shown, so the button, the keys, the tuner and the notices cannot drift apart again. `ChannelSurfingTest` and the new `tests/test_release_1131.py` pin both defects.
- **Released as 1.1.31** (Android `versionCode 101310000`, macOS `1.1.31`).

## 2026-11-29 — Version 1.1.30: Channel surfing

- **The full-screen player can change channel.** A remote's CH+ and CH− keys walk the list the viewer was browsing — the category, personal shelf or search results they opened the channel from — wrapping at both ends so neither key goes dead. `channelSurfTarget` in `ChannelSurfing.kt` is the one rule, and a channel published twice is skipped instead of stalling the key.
- **The number keys tune, through the browser's own tuner.** Digits type into the shared `ChannelNumberOverlay` (the same "TUNE TO CHANNEL" card the browser shows), auto-tune after the same 900 ms pause so 1 then 2 means 12, tune immediately on OK, and cancel on a DPAD move or Back. Lookup is `findChannelByNumber`, not a second implementation.
- **Every surf or tune is confirmed by the channel card**, which names the channel now playing and then removes itself after ten seconds as in 1.1.29. "No channel 99" and "Already on 12" stay in the entry overlay rather than claiming a change that did not happen.
- **Surfing replaces the channel in place.** `AppRoot` swaps the playing channel and keeps the layout — full screen stays full screen, the dock stays docked — and records the new channel under Recently watched. A full-screen player now takes the focus when it grows, so the remote's keys reach it instead of a card in the browser behind it.
- **Released as 1.1.30** (Android `versionCode 101300000`, macOS `1.1.30`).

## 2026-11-29 — One control layer, and Back leaves the picture

- **Media3's controller is off, so nothing doubles up.** The full-screen player had both Media3's built-in controller and the Compose chrome bound to the same view, so a key press could raise a second play/pause and scrubber over the first. The Compose row is now the only control layer, and the view takes no focus, so DPAD reaches those buttons instead of being swallowed by a controller that would never show.
- **The transport Media3 used to draw moved into that row.** Play/pause is always there, and a VOD gets the same ↺ 10s / 10s ↻ skips as the docked bar, with identical labels in both layouts. Mute, the audio-track switcher and ⓘ Info keep their places.
- **The permanent Back hint is gone from the picture.** The line "Press Back to tuck this into the side player" sat along the bottom of every full-screen stream for the whole session. Back is now the last line of the on-demand channel card — shown when a channel opens, recalled by any remote key or ⓘ Info, and gone from the picture after ten seconds — so the behaviour is still explained without text covering the video.
- **The emulator smoke gate marks full screen by the ⓘ Info button**, which is composed in every full-screen state and in neither docked one, instead of by the hint that no longer exists.

## 2026-11-29 — A release with no installers cannot go quiet

- **Publishing now refreshes the download page and checks it.** The publish workflow waited for the APK and the four Mac installers, then asked Pages to redeploy and stopped there — so when 1.1.29's assets arrived after the push-triggered deploy, the site kept advertising 1.1.28 until the deploy was run by hand. It now reads the live `data/site.json` back until it names the new version, asks for a second deploy if the first was cancelled, and fails the job instead of leaving a stale page behind.
- **One definition of a complete release, and it is tested.** `scripts/verify_release_assets.py` names the expected set exactly: `PremiumTV-<version>-debug.apk`, both Mac formats for both architectures, `SHA256SUMS-{android,macos}.txt` and `BUILD-SOURCE-{android,macos}.txt`, with a four-part release borrowing its compatibility alias's Mac files. A draft, a zero-byte upload or a missing file is reported by name; Linux is a note, never a failure.
- **A bare release now fails a run instead of waiting to be noticed.** `.github/workflows/release-verify.yml` runs the check after every Android, macOS and Linux build and once a day, fails with the missing names, and opens (or updates) an issue titled `Release v… is missing installers`; it closes that issue once the set is complete. The release guard still checks ordering only — this checks completeness.
- **The Pages release job and the publish workflow share the check.** Neither keeps its own copy of the required file names, and `docs/RELEASING.md` documents the one script, the live-page confirmation and the daily check.

## 2026-11-29 — Version 1.1.29: Player info on demand

- **The full-screen channel card no longer owns the screen.** Android's player composed the channel name, server, programme and description for the whole session, so it covered score bugs and other on-screen graphics and could not be dismissed — the same complaint 1.1.4 answered for the bottom buttons. It now appears when a channel opens, hides itself after ten seconds, and leaves the picture alone.
- **The card was unreachable once it was gone.** Nothing in the playing screen could call it back, so the only way to read it again was to close the channel and reopen it (or dock the side player). A new **ⓘ Info** button in the top-right control row shows and hides it at any time, and any remote key press reopens it and restarts the ten-second timer. A feed switch, an audio change or an error still reopens it — and those notices are never hidden with it.
- **The card now carries what the other clients already show.** It names the channel number exactly as the remote's quick tune accepts it (`CH 12 · Sports`) and adds the programme that follows (`Next · … · 9:00 PM`), which the macOS player has shown under the picture since 1.0.5 and the Android card never did.
- **Only the Android full-screen player changed.** The docked side panel, the error card, the transport and the macOS and web players keep their layouts; the card is a separate `ChannelInfoCard` composable, so hiding it can never hide a failure message or a control. `tests/test_release_1129.py` pins the timer, both recall paths and that split.
- **1.1.28 was re-verified before this cut.** `python -m unittest discover -s tests` (906 tests), `node --test test/*.test.js` in `macos/app` (173) and `node --test test/*.test.cjs` in `web` (48) pass, and `python scripts/version_sync.py --check` is clean on the 1.1.28 tree.
- **Released as 1.1.29** (Android `versionCode 101290000`, macOS `1.1.29`).

## 2026-11-29 — Version 1.1.28: One-click reports, steadier feeds

- **Report problem files the issue itself.** The error card no longer opens a prefilled GitHub page. Android, macOS and the web player POST the channel, category, server position, feed URL, player message, app version and platform to the deployed report worker, which creates the GitHub issue with a repository token held server-side. Nothing is sent unless the viewer presses the button, and no GitHub account, tab or Submit press is involved. The endpoint, its secret and its limits are in [`report/README.md`](report/README.md).
- **One feed is one issue, and a fix ends it.** The worker fingerprints channel plus feed host and path, so rotating tokens and per-viewer ad ids never look like a new problem; a repeat report adds a sighting to the open issue instead of filing another. A report closed by the fix is answered `resolved` and files nothing for 30 days. [`.github/workflows/channel-reports.yml`](.github/workflows/channel-reports.yml) reads the hidden report block, deep-probes the channel's published feeds, closes the issue with `verified-working` when one plays, and labels it `needs-source` when none does — so the issue leaves the open list only when the channel really works.
- **A frozen live feed reconnects instead of ending on a still frame.** The web and macOS players now watch media progress, not just the initial load: 12 seconds with no second of advancement is treated as a dropped session, the feed is re-opened at the live edge, and after three attempts the channel walks to its next server. This is the class of failure behind long sessions that used to stop after about ten minutes.
- **WGAL and Big Ten Network were re-checked end to end.** WGAL's published URL is now the station's own signed live feed with only its four signing parameters (the old advertising query carried a stale IP and an unrelated Local Now page); the Local Now hyperlocal channel remains the backup, deliberately second because it schedules recent newscasts between live hours. Big Ten Network is now a priority-hunt target with up to four verified backups, and the hunt keeps looking for a second independent server — the public lists carry one URL for it, and a mirror on the same origin is not published as redundancy.
- **The priority hunt refreshed the channels that matter.** 14 verified links were written across Nickelodeon, NickToons, Big Ten Network and NFL Network, each deep-probed (HLS variant plus a real media segment); MeTV and NFL RedZone had no working link this run and are left alone rather than padded with an unverified feed. The concentration of fixes and the missing second Big Ten source are recorded in [`playlists/checks/CHANNEL-HUNT.md`](playlists/checks/CHANNEL-HUNT.md).
- **Released as 1.1.28** (Android `versionCode 101280000`, macOS `1.1.28`).

## 2026-11-27 — Version 1.1.27: Verified live events

- **The live-event gate is part of publication.** Every live-event entry is re-tested with its own `#EXTVLCOPT` headers and a deep HLS variant/media-segment probe before the scrape, quick update or link check can publish it. A fixture with no working feed is refused entirely.
- **The latest merged lineup was gated, not assumed.** 96 event entries across 61 fixtures produced 79 working entries, 17 drops (9 × 404/410, 8 other) and **55 publishable fixtures**; six fixtures were refused. The gate report records every feed and every dropped URL hash.
- **Every app surface got the same fixture set.** `playlists/live-schedule.json` now matches the gate's 55 surviving fixtures exactly, and the Android, macOS and web builders consume that regenerated schedule. The generated playlist, category shelf, local-market directory and download-site payload were rebuilt from the same gated lineup.
- **The gate fails closed and keeps derived feeds in step.** A gate error withholds live events rather than publishing untested feeds; `--sync-derived` removed the same dropped URLs from the USA feed, country playlist, category playlists and shelf in one pass.
- **A comma no longer hides a fixture.** The schedule parser now splits `#EXTINF` at the first comma outside quoted attributes, so competition names such as `[FIBA World Cup Qualification, Europe]` reach the app schedule instead of being silently omitted.
- **Released as 1.1.27** (Android `versionCode 101270000`, macOS `1.1.27`).

## 2026-11-27 — Version 1.1.26: Honest releases, steadier sources

- **The release pages are honest again.** `docs/data/releases.src.json` was stuck at `v1.1.24` — it had no entry for 1.1.25 at all — so the download page and its stable card described an older release than the repository. It is refreshed from GitHub's release API, and the site test now asserts the invariant that matters: the promoted card is the newest **complete published stable** release, and is never a pre-release or a draft. The older-releases list is now sorted by semantic version instead of text, so `v1.1.23` sits above `v1.1.7` instead of below it. The change-log Atom feed's entry ids are now derived from the date and title instead of the entry's position, so adding a release no longer rewrites every older id.
- **1.1.25 is a pre-release, and the copy says so.** GitHub's `v1.1.25` release is titled *Spotify on every screen*; this tree's 1.1.25 notes describe the Movies & Shows tab retirement. Neither is an installable app version — the release has no APK and no Mac installer and is flagged pre-release — so the site and the in-app updater correctly skip it. The README, download-site README, blocked-build page, hub and update notice now say that instead of calling 1.1.25 stable.
- **The stale release-page copy is gone.** `docs/README.md` called 1.1.4 the previous release and said 1.1.0/1.1.1 devices update to 1.1.18; the README still listed 1.0.9 as both apps' stable build target; the blocked-build page's footer named 1.1.20; and the download site's GitHub, raw-playlist, changelog and footer links still used the retired `PremiumTV1` slug. All now name 1.1.26 and the canonical repository.
- **Navigation: a tab is a destination.** The web player used `history.replaceState`, so Back left the app instead of returning to the previous tab. A tab change now pushes a history entry, `popstate` restores the tab named by the hash, and the new section starts at its own heading. Deep links (`#channels`, `#live`, `#guide`, `#settings`) and the existing arrow-key/Home/End tab handling are unchanged.
- **Live events get a dedicated, measured source.** `doms9-events` imports doms9/iptv's `M3U8/events.m3u8`, the live-events half of the same hourly project, separate from its base channel list. Measured on 2026-11-27: 381 entries, 380 unique URLs, 378 not in the published playlist and 376 new to the corpus; 335 entries parse into 176 fixtures, and 48 of those carry more than one feed. GitLab's byte-identical copy is the backup address; Codeberg's copy held 205 of the 381 entries that day and is deliberately not used.
- **Two more reliability moves.** The existing `doms9` source gains its verified GitLab mirror alongside jsDelivr and raw.gitmirror.com, and `felixiptv/streams` (ZeroStreams) joins the monthly discovery candidates with its measurement: 51 entries, all 51 URLs new to the corpus, and a `status.json` last written 2026-10-19 — so the sample check, not the claim, decides. Nothing is published from a candidate until it answers.
- **Released as 1.1.26** (Android `versionCode 101260000`, macOS `1.1.26`). The measurement and the rejected Codeberg copy are recorded in [`docs/SOURCE-HUNT-2026-11-27.md`](docs/SOURCE-HUNT-2026-11-27.md).

## 2026-11-26 — Movies tab retired (moved to the 1.2.x queue)

- **1.1.25 is not an app version.** The `v1.1.25` GitHub release is a pre-release with no APK and no Mac installer, so this note never described an installable build. Its release-notes file is removed and the text below waits in [`docs/PLANNED-1.2.md`](docs/PLANNED-1.2.md) for a 1.2 release, whose number and name are derived when it is cut.
- **The Movies & Shows tab is gone from the web player, macOS and Android.** The navigation is now four sections everywhere — Channels, Live Events, TV guide and Settings — and nothing in any client offers an on-demand shelf.
- **The tab was removed, not hidden.** The web player loses `#tab-movies`, its `#view-movies` section, the shelf renderer, the movie search and genre filters and the `data/vod.json` request; the macOS renderer loses the same section, `renderMovies`, `watchVod`, the shelf filter state and the `meta.vod_catalog` load; Android loses `HomeTab.Movies`, its chip, the `VodShelfScreen` branch and the catalogue load in `HomeScreen`, and keeps only the parser its channel lookup still uses.
- **What stayed is the plumbing a live channel needs.** The player's embed mount, the resume-position store and the transport controls are untouched, so tuning, favorites, recents and live playback behave exactly as in 1.1.24.
- **The catalogue itself is still bundled.** `scripts/vod_catalog.py`, `playlists/vod/` and the `vod-catalog.json` the builders ship are unchanged and unused by the UI, so surfacing it again later needs a view, not a data rebuild.
- **The suite was updated with the feature.** The shelf's browser spec, its macOS renderer and catalogue suites, and the four release tests that asserted the tab existed were removed or rewritten; the checks are now `python -m unittest discover -s tests` (868 tests), `cd macos/app && node --test test/*.test.js` (171) and `cd web && npm test && npm run build` (48).

## 2026-11-25 — Version 1.1.24 published: Broken-feed reports

- **Every app can report the feed that failed.** The player error card now has **Report problem**, which opens a prefilled GitHub issue with the channel, category, server position (for example "2 of 3"), stream URL, the player's own message, app version and platform. Nothing is sent until the viewer presses Submit; there is no report server and no account. Android builds the form in `data/ChannelReport.kt`, while macOS and the web player share `report.js`, so the three surfaces report the same fields.
- **The scrape health report names servers and channels, not just totals.** `playlists/HEALTH.txt` now groups confirmed-dead and unverified links by host (port included) and lists the confirmed-dead channels behind them. `scripts/health_report.py` joins the small run-history record with the per-link details in `playlists/report.json`, and only when the `run_id` matches, so an old report can never describe a newer run. The first run names `epg.provider.plex.tv`, `playlist.xtemus.com` and `jmp2.uk` among the servers with the most failures.
- **BBC America is filed under Entertainment.** The taxonomy's long-tail News pattern matches "BBC", so BBC America sat on the News shelf even though it is an entertainment network. An explicit rule now classifies it as Entertainment, so the next published playlist files it on the Entertainment shelf. BBC News and the BBC's other news services still match News.
- **WGAL, Pluto and pflix were re-checked against the open probe reports.** WGAL's published Uplynk address answers 200 only when its full signed query travels with it; the bare URL returns 504, while the Local Now address of the same Hearst asset answers 200 and remains the backup. Pluto's other advertised addresses (`jmp2.uk/pluto.m3u`, `i.mjh.nz/PlutoTV/us.m3u8` and the raw matthuisman file) all answer 404, so the OwnerPlugins file stays the source. pflix's live catalogue is a Cloudflare-protected web player with no static M3U or public channel API and no BBC America at all, so it is recorded as a reference check, not imported.
- **Released as 1.1.24** (Android `versionCode 101240000`, macOS `1.1.24`).

## 2026-11-25 — Release gate for the packaged local-channel directory

- **The installer, not the repository, is now checked before a release ships.** Both build workflows run `scripts/verify_release_bundle.py` on the built APK and DMG: ZIP prefixes 170–176 must resolve to the Harrisburg, York and Lancaster markets carrying WGAL, CBS 21 and FOX 43, and those channel ids must be present in the packaged playlist. A stale directory fails the build before the installer is uploaded or attached.
- **Both copies in the app are compared.** The check reads `local-channels.json` and `meta.json` from the artifact (APK zip, DMG through `hdiutil` or 7-Zip), requires `meta.local_channels` to match the file the Android app opens, and checks each station's published channel id and stream URL.
- **The gate is tested against real installers and synthetic failures.** Ten new tests cover a stale market, a wrong ZIP prefix, a mismatched meta copy and a missing playlist id; the 1.1.23 APK and DMG pass, and the suite is at 856 tests.

## 2026-11-25 — Version 1.1.23 published: Local channels by location

- **The three affiliates now travel together across the whole viewing area.** The Lancaster, Harrisburg and York markets each list WGAL 8 (NBC), CBS 21 (WHP) and FOX 43 (WPMT), so ZIP prefixes 170–176 return all three stations instead of only the market's home station. A curated `data/local-markets/us-market-affiliates.csv` adds the neighbouring affiliates without moving them out of their own markets, and the directory grows to 162 station entries in 117 markets.
- **The bundled directory carries the new lineup into both apps.** `playlists/local-channels.json` and the site payload are regenerated, and the app picker returns all three stations for 17042, 17101, 17201, 17331, 17401, 17527 and 17603.
- **Released as 1.1.23** (Android `versionCode 101230000`, macOS 1.1.23).

## 2026-11-25 — Version 1.1.21 published: Free provider directory

- **Three sources were added from a measured audit, not a wish list.** The Providers category of the iptv-org `awesome-iptv` directory was read in full (149 discussions, 86 labelled `Free`) and every provider with a static playlist was diffed against this corpus. `m3upt` is the Portuguese playlist of public broadcasters (159 TV entries, 154 HTTPS, 71 URLs new here, 115 new tvg-ids). `tdtchannels` is Spain's TDT catalogue (574 entries, each station with several feeds and its own guide ids). `nexonic-iptv` is verified free-to-air television in 160 countries (4,458 entries, 487 URLs new, largest gaps India, the United States and Russia). The manual checked run that followed published **20,397 unique links and 14,056 entries** (from 19,473 and 13,347), with the three sources working at 88.7%, 76.8% and 91.4%. The audit, every rejection and its measurement are in [`docs/SOURCE-HUNT-2026-11-25.md`](docs/SOURCE-HUNT-2026-11-25.md).
- **A source can declare which upstream groups it contributes.** M3UPT ships television, 85 radio stations, 194 beach cameras, ~290 podcast episodes and six DRM test cards in one file. `include_groups` / `exclude_groups` - the two keys W3U sources already had - now apply to plain M3U sources too, so M3UPT contributes its `TV` group and nothing else; the run report records `group_filter_removed` and `group_filter_groups`, and `STATUS.md` shows the filter next to the source table so a filtered source cannot look like one that shrank.
- **The scrape gate passes again.** `playlists/countries/Macau.m3u` advertised **112 guides** in its header (and the previous run failed the same check on Mauritania with 109): both are countries whose own guide had not been built yet, so they took a fallback that passed every guide any source's header advertised - `free-tv` alone publishes 101, and a player would download all of them before showing one channel. The fallback now keeps the merged guide plus at most two upstream fallbacks.
- **The remaining free providers were rejected with evidence, not silence.** Grade TV, Broadcast Atlas, Open TV Atlas, TV Explorer and Free-TV IPTV re-publish iptv-org with iptv-org ids (three became reference checks so their availability stays visible); Globe TV, GlobeNow.tv and the other web players publish no playlist or are YouTube embeds; FreeIPTV gates everything behind a 24-hour account; and `BuddyChewChew/pluto` measures 459 entries with only **2** channel ids the corpus lacks, every URL a per-session JWT - so it was left out rather than imported as 459 expiring duplicates of channels already carried.
- **The four ad-supported services came from the same reading, and they are the biggest catch.** Working the 86 `Free` entries link by link, the ones that publish a real lineup are Samsung TV Plus, Plex, The Roku Channel and Tubi — and the site that used to republish them, [i.mjh.nz](https://i.mjh.nz/), had its playlists removed under DMCA in 2024 ([#127](https://github.com/matthuisman/i.mjh.nz/issues/127)) and now points at [`BuddyChewChew/app-m3u-generator`](https://github.com/BuddyChewChew/app-m3u-generator). That generator is the source: `samsung-tv-plus` (2,669 entries, 11 regions), `plex-live` (2,889), `roku-channel` (257) and `tubi-live` (176), each measured against the published corpus first — all HTTPS, and 5,867 of the 5,991 addresses were new here, Plex being 2,889 for 2,889 because it geo-gates its own manifests. Each carries jsDelivr and `raw.gitmirror.com` mirrors, and i.mjh.nz keeps the job it can still do here: its Pluto TV and Samsung guides stay in `epg_sources.fixed`.
- **Tubi arrives with a guide.** The same generator publishes `tubi_epg.xml`, and 176 of 176 channel ids match the `tubi_all.m3u` ids — 8,059 programmes — so the Tubi lineup fills its guide rows instead of sitting empty.
- **A conflict had been committed into this changelog, and now a test says so.** 1.1.20's two sections were merged with the markers still in the file, and `test_release_1121.py` fails on any tracked file that carries a marker pair, not only on the changelog. The same file made the previous release's suite bump-safe: `test_release_1120.py` had pinned `VERSION` and `PUBLISHED_VERSION` to the exact string `1.1.20`, so cutting this release broke the last one's tests.
- **The checked run measured all seven, and it is the run that published this release.** 26,274 unique links from 35,698 source entries, 17,001 confirmed working and 17,838 entries published (+5,907 against the previous playlist). Per source, first checked run: m3upt 142/159, tdtchannels 441/574, nexonic-iptv 4,078/4,458, samsung-tv-plus 2,491/2,669, plex-live 1,030 working of 2,889 (1,405 unverified — Plex geo-gates its manifests), roku-channel 254/257 and tubi-live 173/176. M3UPT's group filter dropped its 785 non-television entries (85 radio stations, cameras and podcast items) instead of importing them.
- **A channel that arrives from several providers now lands on the right category card.** Carrying other countries' feeds means 356 published names sit in more than one group at once — "DW" arrives as International, News and United Kingdom — and the download site featured whichever the playlist listed first, so the DW card could point at a country shelf. `build_site_data.py` now prefers the group the brand belongs to, and the site test resolves the same name the same way instead of silently disagreeing with the page.
- **Released as 1.1.21** (Android `versionCode 101210000`, macOS 1.1.21), with the update notice moving to `max_version 1.1.20` and the download surfaces rebuilt.

- **Published, and published incomplete.** [`v1.1.21`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.21) is tagged at the merge that carries all seven sources (`versionCode 101210000`), and its macOS DMGs and PKGs and the Linux AppImage/.deb/tar.xz are attached. **No APK is attached**, and the reason is not the release: `android/app/src/main/kotlin/com/premiumtv/app/ui/LocalChannelsDialog.kt` ended a `when` branch body with a comma, so `:app:compileDebugKotlin` failed on every commit that carried it — which is also why the Android build and its unit tests had been failing on main for the previous releases without anyone reading the log. Installers attach only to the exact commit their tag points at, so that break could not be repaired on 1.1.21 itself; 1.1.22 is the follow-up that finishes it. The download site keeps 1.1.20 live until an APK exists, so nobody is offered an Android build that cannot be installed.

## 2026-11-25 — Free provider directory, finished for Android (1.1.22)

- **A comma stopped the Android build, and one comma fixes it.** `LocalChannelsDialog.kt` ended the `zipHint` `when` expression's second branch with `,` before the next condition. Kotlin reads that comma as the start of another entry and reports `Expecting a when-condition` at `412:124`; `:app:compileDebugKotlin` therefore failed, the APK step never ran, and the log the build publishes to `build-out/build-log.txt` named the file, the line and the column. The branch ends without the comma now.
- **1.1.22 is 1.1.21 for Android.** The seven sources, the `include_groups` support, the guide-header cap, the featured-category fix and the conflict-marker test are unchanged; this release exists so the platform that had no installer gets one, at a tag that points at the commit the APK is built from.
- **The reason it took a whole release is a rule worth keeping.** `.github/workflows/android-build.yml` refuses to upload an APK to a release whose tag points at a different commit, so a later branch build can never overwrite a published installer. Moving `v1.1.21` to a new commit instead would have left its Mac and Linux assets built from a tree its tag did not name.

## 2026-11-23 — Version 1.1.20 published: Many sources, one clock

- **Published.** [`v1.1.20`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.20) is the Latest release (Android `versionCode 101200000`, macOS `1.1.20`) with the smoke-tested APK, **both Mac DMGs and both PKGs**, the Linux AppImage/.deb/tar.xz, every `SHA256SUMS` file and build provenance attached.
- **The Mac installers are back, and the reason they had gone missing is fixed.** `electron-builder` defaults to publishing to the GitHub release itself, which needs `GH_TOKEN` in that step: it exited 1 *after* building every DMG and PKG, so the "Attach the installers" step never ran and recent releases carried no Mac assets. `.github/workflows/macos-build.yml` now builds with `--publish never` (as the Linux job already did) and leaves the upload to its own step; `tests/test_macos_app.py` pins it.
- **The release now has every installer, so the in-app update centre can offer it on all four platforms.** Reaching this state also meant fixing three failures that had turned CI red on `main`: the category shelf silently dropped a category published under two spellings (`Animals & Nature` / `Animals + Nature`, one slug, six lost channels); the "pasted VOD markup" browser test injected a catalogue the service worker answered from cache instead of the network, so the test ran against the wrong file; and the Pages deploy needed `actions: read` to resolve its own uploaded artifact.
- The download site promotes 1.1.20 as the stable card, and the update notice nudges builds through 1.1.19 at it.

## 2026-11-23 — Many sources, one clock (1.1.20)

- **A source now has backup addresses, not one address.** A channel already keeps many feeds so one dead host cannot take it off the shelf; a playlist is treated the same way. `sources.json` gained `mirrors` (other full URLs for the identical file) and `mirror_templates` (`{path}`, `{repo}`, `{ref}`, `{raw_path}` over the source's `github` block), and `fetch_source_text()` tries them in order before its GitHub API fallback and before the run falls back to the cached copy. Seventeen backup addresses now cover the eight GitHub-hosted sources (`aria`, `aria+`, `doms9`, `iptv-org`, `free-tv`, `pluto-us`, `aria-overseas`, `vbskycn-iptv`), most of them jsDelivr and raw.gitmirror.com, which are independent of raw.githubusercontent.com. A run that answered from a backup address records it in `report.json` (`fetch_method`, `mirror_url`) and in the run's issues, so a quiet primary outage is visible instead of silently absorbed; a malformed template is skipped, never fatal (`tests/test_source_redundancy.py`).
- **Two sources were added, measured against the published corpus first.** `aria-overseas` is the non-US half of the aria project's main list (`IPTV-overseas.m3u`, 42 links, all HTTPS) that neither `aria.m3u` nor `aria+.m3u` carries, so a European or Asian feed that disappears from one aria file is still reached. `vbskycn-iptv` is a mainland-China list (CCTV and the provincial networks, 344 links, 159 HTTPS, refreshed continuously) that no configured source had at all; it is a deep backstop rather than a headline source. Both go through the normal scrape, so every link is checked before it is published.
- **The three suggested sites are verified, and honestly not imported.** `xyzstreams.space`, `ppv.st` and `zhangboheng.github.io/Easy-Web-TV-M3u8` publish no static playlist: xyzstreams and ppv.st resolve their streams inside player pages with JavaScript (and ppv.st now redirects readers to `mirrors.st`), and Easy-Web-TV generates its country pages in the browser from the iptv-org API this repository already reads. All three joined `reference_checks`, so their reachability and channel counts appear in every run's STATUS table without pretending to be feeds. The `url_env` escape hatches (`XYZSTREAMS_M3U_URL`, `PPVST_M3U_URL`) let an authorized playlist be added later without a code change.
- **Live Events has a clock, and every kickoff on the tab is read in its zone.** A kickoff is one instant, but "5:45 PM" only means something next to the clock it is read on: the header now shows a ticking clock with its zone name and offset, the next kickoff with a live countdown, and one sentence saying which clock the times are in. Which clock starts from the location the viewer already gave the local-channels shelf — the saved market's longitude picks the band of zones to offer, the device's own zone always leads — and the choice is remembered on the device. An unknown saved zone falls back to the device instead of throwing. The cards, the countdowns and the header all resolve through the same function, so they can never show two different times for one game.
- **One implementation, four surfaces.** The rule lives in `renderer/live-events.js` (`resolveTimeZone`, `zoneOffset`, `clockText`, `kickoffStamp`, `clockLine`) and the widget in the new shared `renderer/live-clock.js`, which the web build copies in unchanged like every other shared policy. Android mirrors it in `data/LiveClock.kt` with a clock row and a remote-friendly zone stepper on the Live Events tab. Pinned by `web/test/live-clock.test.cjs` (7 cases), `LiveClockTest.kt` (11 cases) and `tests/test_release_1120.py`.

## 2026-11-22 — Protect source caches from truncated fetches

- The scraper detects a sudden large drop in a source's parsed entries before overwriting its last good cache. It reports the old and new counts, falls back to the cache and still checks its streams; a later healthy fetch updates the cache normally.
- Operators can accept a verified intentional shrink per source, and can adjust the manual-run thresholds. The guard applies to checked and `--no-check` runs; sources without an independent, sufficiently large cache have no baseline.

## 2026-11-22 — Version 1.1.19 published: Local channels by location

- **The area is every market in reach, not the single nearest one.** 1.1.18 stopped a far market being adopted silently; 1.1.19 finishes the idea. `nearbyMarketsWithDistance()` (Android `data/LocalChannels.kt`) and its mirror in the shared `local-channels.js` return every published market inside the 120 km radius, nearest first, each with its distance in kilometres. The nearest is the answer that gets saved; the others are offered as one-tap alternatives, because the directory publishes several metros as a cluster of markets a short drive apart — Dallas, Fort Worth and Garland are 19–49 km apart, Newark, Paterson and New York City 18–27 km, Oakland, San Francisco and San Jose 16–69 km — and a viewer on the far side of the cluster receives the other market's stations. A fix with nothing in reach is still a different sentence from a far one: the nearest is offered with its distance and never applied.
- **The dialog says how far, and lets the viewer switch.** `LocalChannelsDialog` names the saved market's distance ("Location set to Lancaster, PA, about 12 miles away"), lists the other markets in reach with theirs, and hides that list once the answer is edited by hand. `useNearbyMarket()` switches the saved market without asking the device again.
- **City entry matches the place, not the spelling.** `normalizePlace()` folds accents, punctuation and repeated spaces and reads "Saint" as "St", so "Wilkes Barre" finds the same place as "Wilkes-Barre" and "St. Paul" finds Saint Paul. It is shared by the Android data layer and the desktop/web renderer, so one rule decides it on every screen.
- **The Linux edition ships with this release.** 1.1.18 added the packaging, the CI job and the updater policy, but its release never carried the Linux assets — the installers were built at a later commit than the tag pointed at, and the exact-SHA asset gate kept them off. 1.1.19 is tagged at the commit that builds them, so the AppImage, .deb and tar.xz attach to the same release as the APK and the Mac disk images.
- **Pinned by tests.** A new JVM suite (`LocalChannelsTest.kt`) covers the area list, its ordering and radius, the state filter, the empty-area case, the place folding and the ZIP path; the desktop and web suites gained the same cases against the shared module.

## 2026-11-21 — Version 1.1.18 published: Linux desktops, and location access that actually asks

- **PremiumTV for Linux.** `macos/app/electron-builder.yml` gained a `linux` block (AppImage, .deb and tar.xz for x86-64 and arm64, `executableName: premiumtv`), and `.github/workflows/linux-build.yml` builds, smoke-tests under Xvfb and attaches those installers to the same release as the APK and the Mac disk images. Nothing in the app was Mac-only: the loopback proxy, the baked-in playlist and guide, the vendored players and the renderer all carry over, and the two macOS-specific build steps (codesign in `afterPack`, `productbuild` for the .pkg) were already guarded by `process.platform`. The Linux job is dispatched by the publish workflow but is not waited for, so a Linux failure never holds a release hostage.
- **The updater only offers what this machine can run.** `update-policy.js` resolves the installer per platform (`PremiumTV-<v>-linux-<arch>.AppImage` and `SHA256SUMS-linux.txt`, against `…-mac-<arch>.dmg`/`SHA256SUMS-macos.txt`), and a release without a Linux asset simply offers a Linux app nothing instead of downloading a 130 MB disk image it cannot mount. `openInstaller()` marks the AppImage executable and reveals it in the file manager rather than opening a DMG.
- **macOS asks for location again.** `NSLocationUsageDescription`, `NSLocationWhenInUseUsageDescription` and `NSLocationDefaultAccuracyReduced` are now in the bundle, which is what Electron and Chromium check before they will show the prompt at all: without them `getCurrentPosition()` failed silently into "Location was declined". `describeLocationFailure()` separates the four real outcomes (no usage description, denied, no location service, prompt left unanswered), and a refusal now offers a jump to the right System Settings pane.
- **Android asks the runtime permission, then waits for a fix.** `ACCESS_FINE_LOCATION` joined `ACCESS_COARSE_LOCATION` in the manifest (with optional `uses-feature` declarations, so a TV box without a GPS still installs), and the local-channels dialog no longer reads only `getLastKnownLocation()`, which is empty in the instant after a first grant. `awaitCoordinates()` waits up to eight seconds for one real provider update, reuses a fix younger than ten minutes, and says so when the device has no location provider at all; a permanently-refused permission now offers the app-permission screen, and an ON_RESUME hook recovers a prompt that outlived the dialog.
- **A far market is no longer silently adopted.** The local lineup is sparse (Pennsylvania publishes Philadelphia and Pittsburgh only), so `nearestMarket` alone told someone in Wilkes-Barre "Location set to Philadelphia". All three front ends now share a 120 km rule: inside it the market is applied, outside it the app states the distance and offers an explicit "use it anyway" - never a quiet save.
- **Sources, measured rather than guessed.** `aria+` (1,980 links, 1,655 of them channels the published corpus did not have) and a regenerated Pluto TV US lineup (458 links, 126 new names) joined `sources.json`, with matthuisman's PlutoTV and Samsung TV Plus guides added to `epg_sources.fixed` because their channel ids are the ids those playlists carry. `categorize.py` now treats upstream scratch labels (`TEST`, `IPTV`, `USA Channels`) as non-canonical, so their one-channel categories collapse into the real shelf on the next scrape.

## 2026-11-21 — Version 1.1.17 published: the stutter, and the crashes behind it

- **Opening a channel no longer scans the library.** Every open called `serversFor()` → `liveEventIndex()` → `groupLiveEvents()`, which re-parsed all 3,030 USA channel names with six regular expressions on the UI thread and then re-derived their base names — tens of thousands of regex matches inside the OK press. `ChannelIndex` (`ui/LiveEvents.kt`) is built once per library, on `Dispatchers.Default`, by `TvViewModel`; an open is two hash lookups, and `AppRoot` records the duration in `PerfLog` so Settings can show it.
- **The browser no longer indexes while drawing.** `HomeScreen` used to run `groupLiveEvents` and `liveEventIndex` inside its first composition; it now takes the prepared index and only merges the bundled kickoff times. The Live Events tab says "Preparing the live games…" for the moment before the first index lands instead of claiming the playlist carries no games.
- **Four ways to stop the app are gone.** An initial `FocusRequester.requestFocus()` on a detached node threw `IllegalStateException` (search field, update popup, guide); all call sites now use `FocusRequester.requestFocusSafely()`. The guide clamps a saved cursor to the guide it is drawing (`coerceIn(0, lastIndex)` itself throws on an empty list) and looks rows up with `getOrNull`. `PlayerScreen` indexes its frozen feed list through `feedAt()` instead of `playlist[serverIndex]`, and a media source that cannot be built shows the error card and lets the backup walk continue instead of throwing out of player setup. The `onTracksChanged` layout read is guarded too.
- **A refreshed library cannot hand a lazy list two identical keys.** Compose throws on duplicate lazy keys rather than skipping the row. `data/LibrarySanitize.kt` de-duplicates channel rows (EPG id + URL) and category names at the repository boundary, and the Movies & Shows catalogue by id, so a duplicated upstream row is dropped instead of stopping the app on the next tab switch.
- **The bug check now measures the UI.** Settings → **Check for bugs** gained a **UI work** line: index size and build time, whether the index failed (with the reason), whether an open fell back to the scan, and how long the last open took. `UiWorkSnapshot` in `update/PerfLog.kt` is a handful of longs — no timer, nothing persisted.
- **Diagnosis, for the record.** 1.1.16 shipped and ran with installers; the report was reproducible in code, not in data. The playlist and a freshly built USA bundle were audited too (0 duplicate URLs, 0 lazy-key collisions, 0 EPG entries for unknown channels, 0 blank rows), so the stutter was the UI-thread scan and the crashes were the unguarded paths above. `tests/test_release_1117.py` and two new JVM suites (`ChannelIndexTest`, `LibrarySanitizeTest`) pin the fix.

## 2026-11-21 — Version 1.1.16 published: crash diagnostics, with installers

- **The Android APK compiles.** `1.1.15`'s publish run failed in `compileDebugKotlin`: inserting the crash card between `DiagnosticsCard`'s `@Composable` annotation and its declaration moved the annotation onto the wrong function. Both cards are annotated properly now, and `tests/test_release_1116.py` pins it so the offline suite catches the mistake next time.
- **Generated data is current.** The site payload (`docs/data/*`) and the legacy USA mirror are regenerated, which the repository-checks job compares against their generators.
- **Two asset-less attempts, one installable release.** `1.1.14` (guide drift at the bundle gate) and `1.1.15` (Kotlin annotation) were published but never got installers, so the in-app updater never offered them. `1.1.16` carries the same crash-diagnostics code and is the first release in this series whose APK and Mac installers attach. Earlier tags are not reused.

## 2026-11-21 — Version 1.1.15 published: crash diagnostics, with installers

- **The Android and Mac installers now build.** `v1.1.14` was published but both installer workflows failed before compiling: the Android gate's `test_usa_bundle` caught `EPG/USA.xml` listing 43 guide channels the live USA feed no longer carries. The guide was still scoped to the frozen legacy `playlists/countries/USA.m3u` after the live feed moved on, so every scheduled guide build could re-break the gate. `scripts/epg_build.py` now builds each country guide from `playlists/live/<country>.m3u` when that feed exists, and `EPG/USA.xml` is pruned to the live feed it describes. `1.1.15` carries the same crash-diagnostics code and is the release whose installers attach.
- **Why 1.1.15 and not a rebuilt 1.1.14.** The publish workflow tags the commit it publishes, and an installer attaches only to the tag it built; a fixed commit cannot supply assets to an earlier tag without retagging a published release. `1.1.14` stays on GitHub as an asset-less record, which the in-app updater never offers, and `1.1.15` is the next patch that installs.
- **1.1.14's content ships here unchanged.** Settings shows the last recorded crash with its class, message, time, thread and stack and can clear it; Android and macOS record it on the device and never upload it. The TLS, source-URL and pinned-library work prepared for 1.1.13 is in this release too.

## 2026-11-21 — Version 1.1.14 prepared: crash diagnostics

- **A crash now leaves a record a viewer can send.** 1.1.12 installed a last-chance handler that wrote `last-crash.txt`, but nothing ever read it and app-private storage is unreachable from the UI, so an intermittent crash could still only be reported as "it crashed". `CrashLog` (Android) and `crash-log.js` (macOS) now write, parse, describe and clear the record; Settings shows the class, message, time, thread and the first frames, with one **Clear crash log** action. On macOS the main process records uncaught exceptions, unhandled rejections and `render-process-gone`.
- **Nothing leaves the device.** The record is one local file: no upload, no identifier and no third-party crash service. Clearing it deletes the file, so an old crash stops being reported.
- **The hardened-sources work ships here.** 1.1.13 was prepared but never published or tagged (its release-notes file remains as the record), so its TLS verification for playlist and guide fetches, credential-free source URLs, confined local files, pinned macOS player libraries and CI Node setup are part of this release. Its tag is not reused, the same way the unused 1.1.8/1.1.9 tags were not.
- **Why this release exists, and what it is not.** No crash log, reproduction or filed report existed for the reported 1.1.12 crashes: the repository has no crash reporting, the issue tracker has none, and the Android smoke gate's `crash log` section was empty, so there was no signature to fix and no honest claim to make. This release makes the next occurrence diagnosable; the fix follows the trace, not a guess.

## 2026-11-20 — Version 1.1.13 prepared: hardened sources

- **Control-plane fetches verify TLS.** Playlist sources, GitHub API fallbacks, W3U children, reference pages and XMLTV guides use a default certificate-verifying context. Only live stream probes still allow broken certificates, which is the case the insecure context was written for.
- **Source URLs are locked down.** Configured sources must be `http`/`https` without embedded credentials; relative `local_path` values cannot leave the repository; GitHub fallbacks must be `owner/name` with a relative path. Discovery will not promote this repository as an upstream.
- **Dependencies are pinned.** macOS `hls.js` / `mpegts.js` match the web client's exact versions; Electron, electron-builder and jsdom drop caret/tilde ranges. CI, Pages and the web workflow now use `actions/setup-node@v5`.
- **Frozen legacy feed restored.** The morning scrape had rewritten `playlists/countries/USA.m3u` after support ended; `legacy_sunset.py apply` pinned it again, and the USA bundle completeness test now reads the live feed the apps actually ship.

## 2026-11-20 — Version 1.1.12 published: resilient playback

- Published [`v1.1.12`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.12) as the Latest release (Android `versionCode 101120000`, macOS `1.1.12`) with the smoke-tested APK, all four Mac installers, both `SHA256SUMS` files and build provenance attached. The VERSION-triggered publish workflow created the release, dispatched both installer builds, waited for every asset, and asked Pages to redeploy.
- The download-site copy now names 1.1.12: `docs/README.md`, `docs/blocked/index.html`, `hub/static/index.html`, the root README table and `docs/UPDATES.md`. `SITE_VERSION` and the deep-link tests follow the published installers, and the in-app update notice points builds through 1.1.11 at 1.1.12.

## 2026-11-20 — Version 1.1.12 prepared: resilient playback

- **Bounded recovery on every client.** A shared `PremiumRecovery` policy classifies transient, media and permanent faults; Android, macOS and web retry in place before spending a backup server or walking a failed channel list. Web's player serial ignores stale relay callbacks, and health helpers record whole-failed walks and prefer healthy servers.
- **Safer relay and live probes.** The opt-in Node relay sniffs extensionless `application/octet-stream` HLS playlists, rewrites their relative URLs, and passes real media through byte-for-byte; Android's live probe sends a normalized `Origin` scheme+host+port instead of the embed page.
- **Generated data and CI repair themselves.** `build_live_schedule.py` has a read-only, timestamp-stable `--check`; six data workflows rebuild generated schedules, local markets and site payloads before tests and before commits; Pages and Web checks verify local markets; the legacy support freeze has its own scheduled publication and a deterministic published-date stamp.
- **Android unit tests are hermetic.** Gradle resolves Robolectric's SDK 28 runtime jar and Android 15 compile-resource jar, gives both exact local filenames, and points `robolectric.dependency.dir` at a copied directory, so `TvRepositoryTest` and `VodShelfTest` no longer fetch `android-all` over HTTP during CI.

## 2026-11-15 — Version 1.1.11 published: local channels by location

- Published [`v1.1.11`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.11) as the Latest release (Android `versionCode 101110000`, macOS `1.1.11`) with the smoke-tested APK, all four Mac installers and both `SHA256SUMS` files attached. This is the first release that ships the real market-based local channels: 1.1.10's notes claimed them but the feature was not in the build.
- The nightly scrape had moved the feeds on, so the merge re-applied the A&E rule to the fresh `PremiumTV.m3u` and rebuilt the shelf from it. `AE_EXCEPTIONS` now also keeps History-branded channels A+E does not operate (Viasat History, viju History, History TV18, Beyond History, History and Warfare, Love Crime & History) in Documentary.
- Two gate bugs found while publishing are fixed in the same run: the emulator smoke test timed out on the new one-time location question (it now answers "Skip for now"), and `web/` had two elements sharing `id="player-next"`.

## 2026-11-15 — Version 1.1.11 prepared: local channels by location

- **The web edition answers the same question.** The browser build had no local channels at all, so `web/` now ships `data/local-channels.json` and the shared `shared/local-channels.js`, and the channels page shows a *Your local stations* panel (location, ZIP, state, city, country) with the market's stations as playable buttons; Settings repeats the current answer. Eight new `web/test/local-channels.test.cjs` tests pin the fallback chain and the storage rules.
- **Local channels now resolve to a market, not a state.** `playlists/local-channels.json` (schema 2) carries 89 published markets across 35 states, each with its own map position, ZIP prefix table and station list; the Android and macOS apps match a location fix to the nearest market, a ZIP to its market, and a state or city to the markets there. Four openly licensed reference tables under `data/local-markets/` (2,333 callsigns, 912 ZIP prefixes, 29,542 place names) replace the 14 hard-coded stations the first build shipped. Sources and attribution are documented in `data/local-markets/README.md`.
- **The question is asked once, and declining is a first-class answer.** Android asks after setup (not over a channel that is playing, and not over an update popup) and macOS shows a matching one-time sheet; "Skip for now" is remembered. Location is offered first, then a ZIP code, then a state, and a country field says plainly that local stations are US-only so far.
- **All A+E Networks channels are in one category.** History Channel, History Asia/Latin America, Lifetime, LMN, VICE and Home.Made.Nation moved out of Documentary, Lifestyle and Other into A&E Networks, so Crime 360 no longer sits apart from the rest of the family. The rule lives in `scripts/categorize.py` (`AE_NETWORKS` plus `AE_EXCEPTIONS` for documentaries that merely have a brand word, such as History Hit and True History), and `AE_Channels.m3u`, the live and legacy USA feeds, the per-category playlists and the category shelf were regenerated consistently.
- **New release naming system.** A release now has a number and a derived feature name: `PremiumTV <version> — <feature name>`, where the number is always the next patch and the name is the theme of the change. `docs/RELEASING.md` documents it, `scripts/new_version.py --next` prints the next number and its name, `--feature` supplies the standard name and notes for a themed release, and `--notes-report` shows which historical notes still predate the short-notes rule. "New version" alone still authorises the full bump → notes → publish → verify chain.

## 2026-11-14 — Version 1.1.10 published: local channels and one A&E category

- Version 1.1.7's release was created without installers because the Android build hit a nullable-receiver Kotlin error, four macOS startup tests still clicked the old second category tile, and the packaged-app smoke test evaluated during the window's first navigation. All three are fixed, and the local-channels dialog no longer opens by itself over the home screen after setup; 1.1.10 is the first release that ships the APK and the four Mac installers.
- The 1.1.7 release stays on GitHub as the notes-only record; the tags for 1.1.7 and the unused 1.1.8/1.1.9 are not reused.

## 2026-11-14 — Version 1.1.7 prepared: local channels and one A&E category

- Local channels ask for a location first and fall back to a ZIP, state or country; matches use the new bundled `playlists/local-channels.json`, and Android and macOS keep the answer on the device.
- A&E Networks is now one category: Crime 360, Crime & Investigation and the other A&E shows moved out of Documentary.
- New release naming/trigger rule in [`docs/RELEASING.md`](docs/RELEASING.md) and [`AGENTS.md`](AGENTS.md): “new version” bumps the next patch and short release notes (at most five one-line notes, enforced by `scripts/new_version.py --check-notes`).

## 2026-11-13 — Version 1.1.6 published

- Android and macOS open on categories; choose one to see its channels and logos, or use All channels or search. Back returns to the category picker.
- Added optional on-device viewer setup, preserving existing favorites and history. Multi-profile switching and cloud sync are future work.
- Refreshed the app icons and added a text-free Android TV launcher banner. The web app is unchanged. The APK, Mac installers, and checksums are on the GitHub release.

## 2026-11-08 — 1.1.5 published as the stable (Latest) release

- Published [`v1.1.5`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.5) as the Latest GitHub release (Android `versionCode 101050000`, macOS `1.1.5`). The smoke-tested APK, all four Mac installers (arm64/x64 DMG + PKG) and both `SHA256SUMS` files are attached. Settings → App updates offers it to every build below it.
- GitHub retired the `macos-14` Actions image on 2026-11-02, which cancelled every Mac installer job in ~1s (`macos-14-arm64-us-default is not supported`). The Mac workflow now runs on `macos-15`.

## 2026-11-08 — Version 1.1.5 readiness follow-up

- **Custom addition: channel-number quick tune on Android.** Enter a published numeric channel number, including decimal subchannels when the remote sends a period key; press OK or pause briefly to tune. Repeats are coalesced, Back or D-pad navigation cancels, duplicate numbers follow playlist order, missing numbers get an on-screen message, and the active search field still receives digits.
- **Focus and playback state.** Tab, rail, grid and Live Events focus groups now restore their previous focus stop on re-entry. The shared ExoPlayer's lifecycle observer is keyed to the selected channel so VOD resume positions are not saved under a stale channel id.
- **Startup work reduced.** Removed the Android loading bar's continuously running 30 Hz sheen; its determinate fill still follows real loader progress and no longer causes draw invalidations between stages.
- **Manual inspection.** Added [`docs/RELEASE-1.1.5-INSPECTION.md`](docs/RELEASE-1.1.5-INSPECTION.md) with the app architecture, release workflow and inspected publication state. No playlist/EPG scrape was run as part of this code-only follow-up.

## 2026-11-06 — Version 1.1.5: remote-first Android release, calmer start, sleep timer

- **Remote responsiveness (Android TV).** Focused cards animate in the graphics layer with a 110 ms tween instead of recomposing every frame; the favourite star is no longer a second focus stop on every card (hold OK favourites, or use the side player's ★); the rail, grid, tabs and Live Events rows are focus groups; the amber outline follows each control's own shape with a dark under-stroke, and a focused selected tab darkens instead of putting amber on gold.
- **Guide input.** Holding ◀/▶ folds key auto-repeat into at most one cursor move per 90 ms and cancels the previous reveal job, so reveal coroutines no longer queue behind the remote. Select keys are handled on down and up, and a focus change cancels a pending press.
- **Performance.** Live playback no longer polls the clock twice a second (VOD transport still does), Live Events ticks 1 Hz only while a countdown is visible and re-sorts once a minute, the Guide tab stops remapping every channel once a minute, personal shelves are memoised, and Coil's memory cache is capped at 10% of the heap instead of scaling with `largeHeap`.
- **Loading screen.** One calm composition with real load stages, no invented progress trickle and no rotating tip; the gold sheen is drawn on a Canvas so it invalidates the bar rather than recomposing the screen.
- **Layout.** The browser respects system safe-area insets on phones/tablets, Settings rows stack on narrow windows, and the focus ring is drawn inside bounds so it cannot be clipped at a card edge.
- **New: sleep timer.** Settings → Sleep timer offers Off/30/60/90 minutes; the wall-clock deadline is persisted, closes the player when it arrives and shows a short banner — the control a TV that can play all night was missing.
- **Version plumbing.** `VERSION` is `1.1.5`; Android `versionCode 101050000`, macOS `1.1.5`. It installs over 1.1.4 and every earlier build, and `app-update-notice.json` now nudges every build below 1.1.5.

## 2026-11-06 — Backup coverage widened: unknown-country feeds now count as the same station

- `scripts/categorize.py` now folds duplicate links by cleaned name with an *unknown* country ("International"/blank) treated as a wildcard for a single known country, instead of standing alone as a second channel with no feed to fail over to. Two different known countries still never merge (ESPN2 US vs ESPN2 Brazil stay separate). Rebuilt on the 2026-11-06 15:38 EST scrape: channels with at least one backup went from 979 to 1,138 and published backup feeds from 1,499 to 1,777 (`playlists/checks/BACKUP-AUDIT.md`, 0 problems). Backup numbering stays stable across rebuilds: existing "(Backup N)" tags keep their numbers.
- The Android player's server list (`serversFor`) now matches a channel's backups by base name plus same EPG id **or** same known country, mirroring the repository's folding rule, so wildcard-merged backups are playable as fallback servers. This raises real fallback coverage; it does not guarantee three feeds for every channel or event — most channels still have only one verified stream.
- Added regression tests in `tests/test_categorize.py` and `android/app/src/test/.../LiveEventsTest.kt`; all 597 Python tests pass.

## 2026-11-03 — 1.1.4 published; updater deep links canonicalized

- Published `v1.1.4` (Android `versionCode 101040000`, macOS `1.1.4`) with its release notes, then built and attached the Android APK and the four macOS installers (arm64/x64 DMG + PKG) plus both `SHA256SUMS` files. The release is offered by Settings → App updates to every build below it.
- Replaced the remaining `PremiumTV1` API, raw and release links in the Android and macOS updaters, the update notice document, the bundle builder, the blocked download page and the documentation with the canonical `PremiumTV` repository. GitHub 301s the old slug, so builds already installed on TVs and Macs keep working; new builds no longer depend on the redirect.
- Added `tests/test_deep_links.py`, which pins the updater endpoints, the notice document, the bundle builder, the site generator and the 1.1.4 download links to the canonical repository and fails if the old slug returns.

## 2026-10-31 — Version 1.1.4: full-screen player decluttered (stable patch)

- Removed the bottom overlay buttons from the full-screen Android TV player — Favorite, Side player, Close and the server hop — so they no longer cover score bugs and other on-screen graphics in football and other live sports, and so nothing unclickable sits in front of the stream. Press **Back** to tuck the stream into the side player (it keeps playing while you browse) or close it back to the browser; Mute/Unmute and the Audio track switcher stay in the top corner, and the player's built-in controls appear on interaction and fade away on their own.
- Bumped to `1.1.4` (Android `versionCode 101040000`, macOS `1.1.4`) as a plain patch release — it installs in place over 1.1.3 and every earlier build, and Settings → App updates offers it to every build below it.

## 2026-10-30 — Release automation for 1.1.3

- Aligned playlist verification with the scraper’s three-day deep-check evidence window; stale failures no longer contradict newer checks. Scrape workflows now report verification failures after publishing diagnostics.

- The release publisher explicitly starts Android and macOS builds at the new tag, waits for the APK and four Mac installers, and refreshes the download site only when all are attached. This avoids relying on a release event generated by `GITHUB_TOKEN`, which cannot start those workflows.
- The manual checked scrape completed with 12,168 reachable, 1,746 failed and 2,867 unverified links; see [`playlists/HEALTH.txt`](playlists/HEALTH.txt) for the snapshot and limitations.

## 2026-10-30 — A quieter welcome and channel health for 1.1.3

- Added `playlists/HEALTH.txt`, refreshed after each scrape, with the latest run status, source reachability, working/failed/unverified counts and a clearly defined reachability percentage. It is a snapshot, not a playback or signal-quality guarantee.
- Android and macOS loading screens now share the low-key motto “Good TV, quietly ready.”
- 1.1.3 remains prepared; a published stable release requires the release workflow and completed installers, not just a version bump.

## 2026-10-25 — Version 1.1.3: broadcast audio recovery, moving loading bar, expanded Movies & Shows and transport player (stable)

- **Stable 1.1.3 is prepared** for Android TV / Fire TV (`versionCode 101030000`) and macOS (`1.1.3`). It installs in place over 1.1.2 and every earlier build; tag `v1.1.3`. See [`release-notes-1.1.3.md`](release-notes-1.1.3.md).
- **Silent-channel audio investigation and fix.** Investigated why certain IPTV channels played video with no audio across platforms:
  - *Android (`build.gradle.kts`, `PlayerScreen.kt`):* Broadcast streams carrying AC-3, E-AC-3, DTS or MP2 audio had no software audio decoder on non-Dolby TV sticks/emulators, and secondary silent SAP tracks could win default selection. Added `org.jellyfin.media3:media3-ffmpeg-decoder:1.3.1+2` (`EXTENSION_RENDERER_MODE_ON` + decoder fallback) and `media3-exoplayer-dash:1.4.1`, explicit `AudioAttributes` (`USAGE_MEDIA`, `AUDIO_CONTENT_TYPE_MOVIE`, audio focus), mixed-MIME audio adaptiveness, MPEG-TS `FLAG_ALLOW_NON_IDR_KEYFRAMES | FLAG_DETECT_ACCESS_UNITS`, automatic selection of supported primary audio tracks (`selectPreferredAudioTrackIndex`), automatic backup-server fallback when a live feed has zero decodable audio tracks, and in-player Mute + Audio Track controls.
  - *macOS (`main.js`, `stream-proxy.js`, `player.js`, `app.js`):* Separated `#EXT-X-MEDIA:TYPE=AUDIO` renditions with extensionless URLs were served as raw upstream text without rewriting segment URLs into `session.allowed` (causing `403` segment rejections), upstream segments with `application/octet-stream` lacked audio MIME headers, and variants with unsupported AC-3/E-AC-3 codecs could be picked over AAC variants. Added `#EXTM3U` content sniffing and post-redirect URL checks in `stream-proxy.js`, audio/video MIME inference, Chromium `autoplay-policy=no-user-gesture-required` + `PlatformHEVCDecoderSupport` + explicit window unmute in `main.js`, MSE audio codec filtering + non-SAP selection + a `webkitAudioDecodedByteCount` silent-audio recovery watchdog in `player.js`, and live backup-server hop on persistent silent feeds.
- **Moving gold loading bar.** Both startup screens (`macos/app/src/renderer/app.css` `#splash-bar` and Android `LoadingScreen` in `Components.kt`) now display a smooth moving highlight sweep along the determinate gold progress bar while respecting `prefers-reduced-motion` and Android's `ANIMATOR_DURATION_SCALE`.
- **Movies & Shows expanded to 21 verified items + search, genres, multi-source fallback, and built-in transport player.** `scripts/vod_catalog.py` curates 20 public-domain films and classic TV episodes (plus the bundled `PremiumTV Test Card`), each carrying ordered MP4 `streams` derivatives for automatic backup fallback, probed and recorded in `playlists/vod/vod-catalog.json`, `vod-health.json`, and `FEASIBILITY.md`. Both apps add instant VOD search and genre pills, local playback resume, and a built-in transport bar (`Play / Pause`, `±10s` skip, seek scrubber + clock for VOD, `LIVE` pill for live TV, `Mute`, and `Audio` track switcher) in both docked and full-screen player modes.
- **Derived country playlist hygiene.** `scripts/link_check.py` and `scripts/resort_playlists.py` exempt tiny (`<= 5`-entry) derived `playlists/countries/*.m3u` files from the bulk-removal guard, unlink empty country files (`Bermuda.m3u`, `San_Marino.m3u`), and keep `playlists/countries/README.md` synced automatically.
- **Version plumbing and site data.** `VERSION` bumped to `1.1.3` (`101030000`), `app-update-notice.json` `update-below-newest` bumped to `max_version: "1.1.2"`, and `scripts/version_sync.py`, `android/tools/build_bundle.py`, `macos/app/tools/copy_assets.js`, and `scripts/build_site_data.py` run cleanly.

## 2026-10-24 — Version 1.1.2 is published; the release path and the download site are repaired

- **v1.1.2 is a complete published release.** Tag [`v1.1.2`](https://github.com/cgyegcvcecvoc/PremiumTV/releases/tag/v1.1.2) carries the APK (`15,564,521` bytes, `versionCode 101020000`) and all four Mac installers (`1.1.2` arm64/x64 DMG + PKG, `133–141 MB`), plus both `SHA256SUMS` files and build provenance. Before this, 1.1.2 existed only in the tree: no tag, no APK, no Mac installers — so no installed app could be offered it and the download page had fallen back to 1.0.9.
- **The Android release gate that blocked it is fixed.** `android-build.yml` failed on the 1.1.2 merge with *"the closed side player (live event) not seen within 90 seconds"*: the update popup is a dialog window, so it takes the remote's focus and Back key, and `AppRoot.kt` allowed it above a **docked** channel — exactly where Back is promised to the dock. The popup now shows only when nothing is playing (what `docs/UPDATES.md` already documented). The emulator gate now passes cold launch, Guide, a channel, the server hop, both side-player flips and the Live Events leg.
- **Every fielded version can reach 1.1.2.** Checked against the live release list with the updater's own policy: 1.0.0–1.0.3 (legacy playlist notice) and 1.0.4–1.1.1 (in-app updater) are all offered **1.1.2** on Android and macOS, and 1.1.2 is offered nothing. 1.0.8/1.0.8.1 keep the extreme crash warning, which now says **“Get the newest version”** and follows `/releases/latest` instead of pointing at the superseded `v1.0.9`.
- **Publishing is now a workflow.** New [`.github/workflows/publish-release.yml`](.github/workflows/publish-release.yml) publishes `VERSION` with its release notes, refuses an existing tag, and runs the version-drift check first. The version number could not reach the Releases page by hand any more.
- **The site promotes a release only when it is complete.** The release-triggered Pages job now waits (up to 45 minutes, in its own concurrency group) for the APK and all four Mac installers before redeploying; previously it redeployed immediately and left the previous stable card up until an unrelated data run happened to touch the site.
- **The download site is truthful again.** `docs/data/releases.src.json` was stuck at `v1.0.9`, so the stable card advertised a build two releases behind; it is refreshed (and now carries GitHub's own SHA-256 digests). `docs/blocked/index.html` claimed the **stable** 1.1.1 had been blocked and deleted and pointed at 1.1.0 — it now names the current stable, carries the right `versionCode` and download links, and says plainly that 1.1.0/1.1.1 are ordinary supported releases. `docs/README.md` (still “Current stable: 1.1.0”) and the hub landing page (“Stable 1.1.0”) now describe 1.1.2.
- **The published site address is `/PremiumTV/`.** The repository was renamed on 2026-10-21 and a project Pages URL does not survive a rename, so `/PremiumTV1/` served nothing. `PAGES_URL` (site payload + Atom feed id), `docs/README.md`, `hub/DEPLOY.md` and the workflow summary now use the canonical address; raw/API slugs stay on the old name because GitHub 301s them and installed builds have them baked in.
- **Drift can no longer ship.** `scripts/version_sync.py` also checks `docs/README.md`, `docs/blocked/index.html` and `hub/static/index.html`, and fails a blocked notice rule that links a fixed tag. `tests/test_site_data.py` verifies every download URL against the release cache, that the promoted card is the newest *complete* release, and that the published site address is the canonical one. The macOS suite caught the hub page mentioning a version it must not, which is what delayed the Mac installers by one build.
- **Validation:** emulator smoke gate green on both the branch and the tag; macOS suite `124/124` plus packaged-app smoke on Apple Silicon and Intel (Rosetta); Python suite `557` tests; `version_sync` clean; `verify_playlists.py --strict --require-shelf` 184 playlists, 0 problems; all 9 published download links return `302` (a name that does not exist returns `404`), and `/releases/latest` resolves to `v1.1.2`.

## 2026-10-23 — Version 1.1.2: side-player-first watching and the Movies & Shows test shelf (stable)

- **Stable 1.1.2 is prepared** for Android TV / Fire TV (`versionCode 101020000`) and macOS (`1.1.2`). It installs in place over 1.1.1 and every earlier build; tag `v1.1.2`. See [`release-notes-1.1.2.md`](release-notes-1.1.2.md).
- **A channel now opens in the side player.** `AppRoot.kt` sets `sidePlayer = true` when a channel is picked, so the docked right-hand panel appears first and the browser stays usable beside it; one click (or OK) on the picture, or **⤢ Big screen**, grows the same running stream to full screen. The macOS renderer's `openPlayer()` starts in the same docked state. Back tucks the big screen into the dock and closes the docked panel (it used to leave the app, since nothing listened for the key while docked); ✕ closes from either layout, and Esc does the same on macOS.
- **Movies & Shows becomes a working on-demand shelf.** The 1.1.1 coming-soon page is replaced by a poster grid on both platforms with All / Movies / TV Shows filters; an item plays in the same side player. New `ui/VodShelf.kt` (Android) and `renderMovies()` (macOS) read a bundled catalogue.
- **The catalogue is real and verified.** New `scripts/vod_catalog.py` resolves 10 public-domain Internet Archive films and classic TV episodes, probes each direct MP4 with a range request, and publishes `playlists/vod/vod-catalog.json`, `vod-health.json` and [`FEASIBILITY.md`](playlists/vod/FEASIBILITY.md). All 10 entries answered with playable, seekable media. It is kept separate from the M3U, country playlists and XMLTV guide.
- **Bundle and CSP.** `android/tools/build_bundle.py` ships the catalogue as `bundle/vod-catalog.json` and `meta.vod_catalog`; the macOS CSP allows poster images from `https://archive.org`.
- **Release plumbing.** All version surfaces move to `1.1.2` / `101020000`, `app-update-notice.json` targets every build below 1.1.1, and `build_site_data.py` no longer lists the published stable tags v1.1.0/v1.1.1 as retired.
- **Installers left Git.** The 13 historical APKs, the generated Android checksum and the stray 23 MB `premiumtv-hub-static-site.zip` are no longer tracked; `.gitignore` now carries `*.apk` and the zip rule. The Android workflow still uploads the APK and checksum to the matching release and to Actions, while committing back only the small logs, screenshots and bundle metadata (the log-commit path no longer force-adds the whole folder).
- **The version now has one source.** New [`VERSION`](VERSION) holds the only hand-edited copy. `scripts/version_sync.py` generates `android/version.properties` and the Mac package versions from it, and verifies the README, both app READMEs, `docs/UPDATES.md`, the update notice, the release-notes file, both build workflows, Gradle, `build_bundle.py` and `build_site_data.py`. `release_version.py --current` / `--current-code` expose it to scripts and CI, both build workflows default to it instead of a hardcoded number, and a new CI step plus `tests/test_version_single_source.py` fail on any disagreement.
- **Manual health run on this commit.** A full checked scrape (16,767 unique links, 11,911 working), `verify_playlists.py --strict`, `audit_backups.py --strict` and the offline test suite were run; the structural review is in [`docs/STRUCTURE-AUDIT-2026-10-23.md`](docs/STRUCTURE-AUDIT-2026-10-23.md).

## 2026-10-22 — Version 1.1.1: Live Events crests and countdowns, Movies & Shows (stable)

- **Stable 1.1.1 is published** for Android TV / Fire TV (`versionCode 101010000`) and macOS (`1.1.1`). It installs in place over 1.1.0 and every earlier build, including the retired 1.1.x preview (`101010000` > `100010001`). See [`release-notes-1.1.1.md`](release-notes-1.1.1.md).
- **Live Events now shows official club crests.** Every team name on the tab is paired with its official crest next to the name, on Android and macOS alike; teams without a published crest keep the drawn badge. New `ui/TeamLogo.kt` (Android) and `renderer/live-events.js` (Mac) load the crest with the drawn badge as fallback.
- **"Not live yet" with a real countdown.** Listed games that haven't kicked off stay on the tab with a "Not live yet" pill and a ticking countdown to the scheduled start (`playlists/live-schedule.json`, built by `scripts/build_live_schedule.py` and bundled with the app data by `android/tools/build_bundle.py`); after kickoff the pill reads "NO SIGNAL" until a feed answers, then "LIVE".
- **One card per game.** Feed copies ("… 1", "… 2") of the same matchup merge into a single game card with all of its streams as backups.
- **Movies & Shows (coming soon).** New tab on both platforms opening a polished coming-soon page for the on-demand section landing in a future release; channels and the guide are unchanged.
- **The update notice no longer blocks 1.1.1.** The `retired-preview-1-1` rule was removed from `app-update-notice.json` (a stable release cannot be blocked by a rule matching its own version), and `update-below-newest` now covers every build below 1.1.1, so 1.1.0 installs are nudged to update from Settings → App updates.
- **Validation:** the emulator smoke gate (cold launch, Guide, open a channel, server hop, both side-player flips, close, Live Events) plus the macOS renderer/health/personal suites and the repository Python suite run on this commit.

## 2026-10-22 — Version 1.1.0: side player docked right, automatic server backup, dead channels filtered (stable)

- **Stable 1.1.0 is published** for Android TV / Fire TV (`versionCode 101000000`) and macOS (`1.1.0`). It installs over 1.0.9 and every earlier build, and over the retired 1.1.x preview (`101000000` > `100010001`). See [`release-notes-1.1.0.md`](release-notes-1.1.0.md).
- **The side player is now a docked panel on the right.** `AppRoot.kt` composes the browser in a Row with a reserved dock slot and calls the *same* `PlayerScreen` at the *same* call site for both layouts, so growing the panel to full screen never rebuilds the ExoPlayer or restarts the stream. `PlayerScreen.kt` keeps one Column with a single video call site for the same reason; the panel shows the channel, the now-playing programme, the server it is on and how many automatic backups happened. Tap the picture (or **⤢ Big screen**) to expand; Back tucks it away.
- **Category rail beside the channel pane.** `HomeScreen.kt` replaces the two-level category page with a side-by-side browser: All channels / Recently watched / Favorites / every category on the left, the selected category's channels on the right, each pane with its own sort, and search across the whole library. Categories with nothing left drop out.
- **Automatic server backup, extracted and tested.** New `ServerFallback.kt` holds the walk rules (`autoNextServerIndex`, `hasBackupServer`, notices, status line, exhausted message) with unit tests. The player marks a failed feed (`ChannelHealthStore`), tries known-dead feeds last, advances on error or a 25 s stall, stops honestly at the last server, and hides the channel when every feed failed.
- **Dead channels are filtered out.** New `data/ChannelHealth.kt` records failed feed URLs for seven days, filters them from the browser, keeps a channel that still has a live backup, and exposes Settings → **Restore hidden channels**. The macOS app gains the same behaviour in `renderer/health.js` (localStorage), wired into `visibleChannels()` and the server walk.
- **One amber pointer outline.** `Theme.kt` adds `FocusRing` (`#FFB020`) and `Components.kt` adds `Modifier.focusOutline`, applied to channel cards, tabs, buttons, category rows, guide cells, search and the side player's picture — 3 dp with a soft glow, never confused with brand gold.
- **The animated loading screen is retired, the line bar stays.** Android's `LoadingScreen` and the macOS splash lose the breathing logo, spinner, shimmer, dots and keyframes; the gold bar remains and now reports the repository's real load stages (`TvRepository.loadProgress` → `LoadingScreen(progress = …)`). `app-update-notice.json` no longer blocks 1.1.0 (it only blocks the deleted 1.1.1 preview) and warns every stable build below 1.1.0.
- **The update notice cannot nag a current build.** `update-below-newest` now covers every stable build below 1.1.0 (1.0.4–1.0.9), so both implementations gained the same guard: a `warning`/`end_of_support` rule is skipped when the installed version is not older than the newest stable the updater found. `blocked` rules stay exempt — the deleted 1.1.1 preview is newer by name than 1.1.0 and must still be blocked.
- **Crash hardening.** Clamped server indices, a watchdog that only advances when a backup exists, guarded playback setup, and guarded dead-feed storage that recovers from corrupt or full storage.
- **Validation:** Gradle unit tests plus the emulator smoke gate (cold launch, Guide, open a channel, server hop, both side-player flips, close) must pass before the release is published; the macOS renderer/health/personal suites and the repository's Python suite run on the same commit.

## 2026-10-21 — Version 1.0.8.2 Bridge + Player Hardening + Updater UX Polish (1.0.9 still newest stable)

- **Bridge release 1.0.8.2 for stranded 1.0.8.1 users.** 1.0.8.1's frozen `COMPATIBILITY_ALIASES` listed `1.0.9 → 1.0.8.1`, so its Settings → App updates wrongly said “up to date”. 1.0.8.2 (`versionCode 100080002`, same fixed 1.0.9 code) is *not* in that alias table, so it *is* seen as newer and installs over 1.0.8.1; after it, 1.0.9 appears automatically. This is the last V-style tag — V patches remain retired otherwise. Tag `v1.0.8.2` at `9ca499c` with Android APK built from that commit; Mac has no crash bug and stays on 1.0.9. See [`release-notes-1.0.8.2.md`](release-notes-1.0.8.2.md).
- **Player hardening (non-crash).** `PlayerScreen.kt`: server fallback index now clamped with `coerceIn` so a rapid double-error cannot overshoot, and a 30-second buffering watchdog auto-advances to the next server if a feed stalls silently (geo-block timeout, stuck HLS). Retains the 1.0.9 single-player + surface-rebind invariant.
- **Updater UX polish for the crash cohort.** `UpdateNoticeDialog.kt` (Android) now shows an “Open download page” button for `blocked` builds — one tap opens the GitHub release in the browser, cutting through the “up to date” white lie. `macos/app/src/renderer/app.js` does the same: a `blocked` popup now calls `api.openExternal(releasesUrl)` instead of opening Settings that would lie. `app-update-notice.json` wording updated to mention the bridge and the new button.
- **Site data regenerated** after `v1.0.9` retag and `v1.0.8.2` publish.

## 2026-10-20 — Version 1.0.9: crash-on-watch fixed; V patches retired

- **Fixed: opening a channel could freeze on black or crash the app (Android).** The player created and released a whole media player per server while the video surface stayed attached to the first, already-released player — after a server fallback, a manual server hop or a side-player flip the picture was dead. 1.0.9 keeps one player per watch screen and swaps the stream inside it (`PlayerScreen.kt`), rebinds the surface on every flip, pauses on background, and only releases the player when you leave the screen. See [`release-notes-1.0.9.md`](release-notes-1.0.9.md).
- **1.0.9 is a real release, and the V-patch/alias scheme is retired.** 1.0.9 briefly existed as the same-code compatibility alias of 1.0.8.1; it now ships the fix as a normal three-part release (Android `1.0.9` / `versionCode 100090000`, Mac `1.0.9`). There will be no V2: every future fix is simply the next version. `COMPATIBILITY_ALIASES` keeps only the historical 1.0.7 → 1.0.6.1 mapping in `scripts/release_version.py`, `AppVersions.kt` and `macos/app/src/main/update-policy.js`; four-part versions are still parsed so old tags and installs resolve.
- **Extreme crash warning on 1.0.8 / 1.0.8.1.** `app-update-notice.json` gains a first-position, Android-only `blocked` rule (`crash-on-watch-1-0-8`, 1.0.8–1.0.8.1): affected builds show a red "update now" popup on launch that hard-codes 1.0.9 (their frozen updater reads 1.0.9 as an alias of itself, so `{newest}` would lie) and spells out the manual-install fallback. The v1.0.8/v1.0.8.1 release pages carry the same warning. Mac is excluded — its player never had the defect.
- **Mac: six dead controls fixed.** The ⧉ Side player button, category Sort toolbar, ◀ All categories back button + category-page toolbar, channel sort chips and ⟳ Refresh live games were never collected into the renderer's `els` map, so their `if (els.X)`-guarded handlers never attached and clicking did nothing since 1.0.8 (Escape still tucked the player, hiding it). Found by the new packaged-app watch test below; a regression test now requires every used `els.<name>` to be collected and present in the page.
- **The watch path is now gated on both platforms.** The Android emulator smoke test taps a channel, rides the automatic server fallback, hops servers, flips the side player both ways, closes it, and watches a live-event card; the Mac packaged-app smoke opens a channel and flips its side player too. This exact tap sequence is what shipped broken while every check was green.
- Note for 1.0.8.1 installs: Settings → App updates can wrongly say "up to date" (that build treats 1.0.9 as itself). Install `PremiumTV-1.0.9.apk` from the v1.0.9 release by hand; it installs in place.

## 2026-10-20 — Version 1.0.8 V1 Patch (1.0.8.1): animated loading, hardened diagnostics, V series in stone

- **Stable 1.0.8 V1 Patch is published** (Android `1.0.8.1` → `versionCode 100080001`, alias `1.0.9` → `100090000`; Mac `1.0.9` alias of `1.0.8.1`) and pushed through the in-app updaters: every 1.0.4+ build finds it in Settings → App updates, and 1.0.8 installs it in place over itself. See [`release-notes-1.0.8.1.md`](release-notes-1.0.8.1.md). This patch sets the V series in stone: V1=1.0.8.1, V2=1.0.8.2 … each V increments the fourth number and its versionCode by one and ships an alias (1.0.9, 1.0.10 …) so 1.0.4–1.0.6 updaters still see it.
- **More animated loading screen.** Both platforms now breathe: a drifting gold haze, a halo that pulses around the TV mark, a sweeping shimmer underline, a segmented progress bar with a racing highlight, and pulsing dots beside the title so the TV never looks frozen. Motion is transform/opacity only, so it stays smooth on TV sticks. Reduced-motion users get a static splash.
- **Better bug detection.** Settings → **Check for bugs** runs 11 checks (was 7): channel list, categories, guide, bundle, refresh, updates, version — plus new **Patch chain** (V ordering this patch establishes), **Stream hygiene** (spaces/malformed URLs), **Guide freshness** (window age in days) and **Library health** (empty/oversized categories).
- **Version plumbing:** `scripts/release_version.py` now understands V display (`--display 1.0.8.1` → `1.0.8 V1`), maps aliases for V1–V5 (1.0.9→1.0.8.1 …), and the Mac/Android updaters share the same alias table. The download page and change log now promote only a complete `v1.0.8.1` (with its alias) as the recommended build.
- **No playlist, scraper, guide or refresh logic changes** — the USA lineup + USA guide are unchanged, and the 1.0.7→1.0.6.1 alias mapping stays alongside the new V aliases.

## 2026-10-20 — Version 1.0.8: the all-new look, the side player, and a Live Events revamp (superseded by V1 Patch)

- **Stable 1.0.8 is published** (Android `versionCode 100080000`, Mac `1.0.8`)
  and pushed through the in-app updaters: every 1.0.4+ build finds it in
  Settings → App updates. See [`release-notes-1.0.8.md`](release-notes-1.0.8.md).
- **Categories are a list — and every list sorts.** The download site, the
  hub, the Mac sidebar and the Android Channels tab all read as one row per
  category (name left, small count right). The site's list, the Mac sidebar
  and the Android tab each get a **Sort** control (Published order, A-Z, Z-A,
  biggest first); a category's channels sort by playlist order, A-Z, Z-A or
  channel number.
- **Click a category and you're in it.** The Android Channels tab is a
  two-level browser now: a category list, then the category's own page with a
  back button and its own channel grid. The Mac category page gets an
  explicit **◀ All categories** back button and channel-sort chips.
- **The side player.** Android's **⤢ Side player** and the Mac's **⧉ Side
  player** tuck the running stream into a corner card while the channel
  browser stays up; clicking the corner picture grows it back to the big
  screen, and the card's close button stops playback. The stream never
  restarts across the flip.
- **Live Events gets its own refresh and tells live from dead.** The tab's
  **⟳ Refresh live games** pulls the newest playlist and re-checks every
  game's feeds; each card's pill reads LIVE (a feed answers), CHECKING, or
  NO SIGNAL (every feed silent), with the checked-live count in the subtitle.
  Two-team matchups show drawn team crests — initials in colours derived from
  the team name, so the same team always wears the same badge, offline.
- **Old-build notice wording goes generic.** `app-update-notice.json` now
  says "{newest}" instead of hard-coding 1.0.6.1, so the popup, the blocked
  preview banner and the end-of-support escalation all name whatever the
  newest stable actually is without another edit.

## 2026-10-19 — Missing channels restored: unverified links no longer delete channels (no version change)

- **Root cause:** the scraper published only links marked `alive`. A channel
  whose only feed timed out, answered 403 (geo/auth from the runner) or hit a
  transient 5xx in a single run was marked `unverified` and deleted from
  `PremiumTV.m3u`, every country/category playlist, the live USA feed the apps
  refresh from, and therefore the apps themselves. In the last checked run
  that was 2,710 unverified links; e.g. ESPN (United States), HBO (United
  States), Cartoon Network (United States) and HGTV (United States) had
  vanished, and NickToons hung on a single bare-IP feed.
- **Durable fix (`scripts/scraper.py`):** previously published links that a
  run can only mark unverified now stay published for a 7-day grace window
  (`--retention-days`, state in `playlists/checks/retention.json`, seeded
  from the run that first failed to verify them). Confirmed-dead links —
  including quarantine and deep-check verdicts — are still removed at once,
  and non-HTTP links are never retained. Reports now carry `retained` /
  `retained_links` so the kept-but-unverified set stays visible.
- **Restored now:** 2,237 feeds across ~2,190 stations that had lost every
  feed to an unverified verdict (and were not dead, quarantined or
  deep-check-dead) are back in `playlists/PremiumTV.m3u` (11,640 → 13,877
  entries) and in every derived country, category, A&E and live-USA file, so
  the next in-app refresh brings them back. `verify_playlists.py --strict`
  passes. NickToons is present in the main, Priority, live-USA, USA-shelf and
  Cartoons files with two US feeds.

## 2026-10-19 — Version 1.0.8 (in source): categories as a list, count small on the right

- **Version marked as 1.0.8 in source** (Android `versionCode 100080000`):
  the Gradle, bundle-tool, macOS package and both build-workflow defaults now
  build 1.0.8. It is not a published release yet — the download site promotes
  it only once a complete `v1.0.8` release exists, so 1.0.6.1 (alias 1.0.7)
  stays the recommended download until then. See
  [`release-notes-1.0.8.md`](release-notes-1.0.8.md).
- **Categories are now a list with the channel number small on the right:**
  the download site's category grid and the hub's category chips became
  one-row-per-category lists (name left, small count at the right edge), and
  the Android Channels category headers moved their small count to the right
  edge. The macOS sidebar already used this layout and is unchanged.

## 2026-10-19 — Version 1.0.6.1: Settings 2.0, Check for bugs, preview retired

- **Stable 1.0.6.1 is cut** (Android `versionCode 100060001`, Mac `1.0.6.1`) with
  a four-part version policy: `1.0.6.1` sorts above `1.0.6` and below `1.1.0`.
  The derived code is `MAJOR * 100000000 + MINOR * 1000000 + PATCH * 10000 +
  HOTFIX`, which is above the retired preview's `100010001`, so the new APK
  installs straight over 1.1.1.
- **A 1.0.7 compatibility build ships the same code.** The updater in
  1.0.4–1.0.6 reads only three-part versions, so 1.0.6.1 alone is invisible to
  it. The same tree is published as `v1.0.7` (`versionCode 100070000`) for those
  apps to find in Settings → App updates. `1.0.6.1` stays the recommended
  download; both updaters skip the alias when the installed build is already
  the canonical one. See [`release-notes-1.0.7.md`](release-notes-1.0.7.md).
- **Settings is one compact screen.** A single version/stat card replaces the
  old three headings; **Force refresh**, **Check for update** and **Check for
  bugs** sit in one action row; one status line replaces competing messages;
  sources, URLs, guide window and Reset moved into a collapsible Details panel.
  The Mac Settings screen gets the same structure.
- **New built-in bug check on both platforms.** Offline and read-only, it
  verifies channels, categories, guide, bundle provenance, refresh pipeline,
  update state, installed version and (on Mac) the bundled files and writable
  data folder, reporting every finding as OK / WARN / FAIL.
- **Fresh rescrape before the release.** The scrape workflow re-tested the
  published sources, rebuilt the category shelf and refreshed the guide before
  the release build baked its bundle.
- **The 1.1.x preview is retired.** The `v1.1.1` release and all of its
  installers are deleted, the download page and hub no longer list a preview,
  the `[preview-build]` switch is gone, and `release-notes-1.1.1.md` was removed.
  A new `docs/blocked/` page is the permanent banner for every old 1.1.1 link,
  and `app-update-notice.json` shows a **BUILD RETIRED** banner to anyone still
  running 1.1.0/1.1.1, with the 1.0.6.1 replacement path.
- **Older builds are warned and can upgrade.** Notices now target 0.0.0–1.0.3,
  1.0.4–1.0.6 and 1.1.0–1.1.1 separately. 1.0.5/1.0.6 users can press Update
  now and finish from Settings; support for builds below 1.0.6.1 ends
  **Nov 16, 2026**.
- **Release routing simplified.** Both build workflows default to `1.0.6.1`,
  keep the exact-SHA asset gate for every release, and no longer contain a
  special mutable-preview branch.

## 2026-10-18 — Version 1.0.6: click-to-search, personal shelves, manual server switching

- **Stable 1.0.6 is cut and becomes the default release** (Android
  `versionCode 100000006`); the **1.1.1 Encore Preview is rebuilt from the
  same tree** and stays a pre-release.
- **Search no longer activates on hover/focus.** The Mac field ships
  read-only until clicked (`/` or Enter also activates); the Android field
  only highlights on D-pad focus and opens editing on OK/click. Typing is
  debounced on Mac.
- **Manual server switching:** the player gains ◀ Server / Server ▶ on both
  platforms — jump between a live game's streams or a channel's backup feeds
  yourself (wrapping), on top of the existing automatic fallback.
- **Recently watched + Favorites shelves** lead the Channels tab/sidebar on
  both platforms, persist on-device, newest-first (30 max for Recents), and
  drop channels that leave the playlist.
- **Less stutter:** no 30 s full-grid rebuild on Mac, rAF-coalesced scroll
  paging, `content-visibility` on cards, no hover-lift repaint; gentler
  1.03× focus zoom on Android cards.

## 2026-10-18 — Version 1.0.5: splash, search, placeholder logos, Live Events and multi-server playback

- **Stable 1.0.5 is cut, and the 1.1.1 Encore Preview is rebuilt from the same
  tree.** Both apps open on a launch splash - the drawn PremiumTV television
  mark, a gold spinner and the build's version pinned at the bottom - instead
  of a bare progress wheel.
- **Android gets channel search** (the Mac sidebar already had one): a field
  above the Channels tab filters by name, category, country or channel number,
  and the Mac search now covers the new Live Events tab too.
- **Logo-less channels get a drawn category placeholder** - a ball for Sports,
  a smile for Comedy, a balloon for Kids, a newspaper for News, a cloud for
  Weather and a television set for everything else - on the cards, in the
  guide rows and in the cable grid, replacing the old two-initials fallback.
  The same art shows while remote logos load and when their URLs die.
- **A Live Events tab groups the scrapers' live-game feeds by sport**
  (Soccer, American Football, College Football, NHL Hockey, …): each card
  shows the matchup, a LIVE pill and how many streams carry the game. The
  games join the stable guide's "what's on now" list with the matchup as
  their listing - the event feeds share placeholder EPG ids, so no upstream
  guide ever schedules them - and their channel cards say `LIVE · <sport>`
  instead of "no listing".
- **Multi-server playback:** a game published on more than one stream, and
  any channel with backup feeds (same EPG id, same base name), switches to
  the next server automatically when a feed dies; the player shows "Server
  2 of 3" and only gives up after every server was tried. Implemented on
  ExoPlayer (Android) and the hls.js/mpegts.js chain (macOS).
- **Honest dead ends:** channels with no published schedule say "No listing
  published" instead of a blank, on both platforms.
- Guides: the merged guide already declares every playlist id and matches
  100% of entries exactly (verified against `EPG/PremiumTV.xml`), so this
  release improves what the apps *show* for uncovered channels rather than
  the harvest itself.

## 2026-10-18 — The popup is readable on a TV, and honest about 1.0.4

- **The buttons can no longer fall off the screen.** The first emulator
  screenshot of the popup on a short panel showed the card running past the
  bottom edge with the *Update now* and *Remind me next time* buttons clipped
  away — a message with no way to act on it. The card is now capped to the
  screen height, only the middle paragraph scrolls, and the buttons sit in a
  fixed footer, so the primary action is always one press away.
- **The copy fits, and says so when it does not.** A 1.0.4 build's message is
  shorter now, so the whole thing reads above the buttons on a short panel; when
  a longer notice still overflows, the card says *"D-pad up on the message for
  the rest"* instead of stopping mid-sentence, which read as a bug.
- **1.0.4 is no longer told a newer release is waiting.** Until 1.0.5 exists,
  the newest release on GitHub *is* 1.0.4, so the old single rule produced "You
  are on PremiumTV 1.0.4. The newest release on GitHub is 1.0.4." The notice
  document now carries two ordered rules: `legacy-upgrade` (0.0.0–1.0.3) names
  the release that is waiting, and `last-manual-install` (1.0.4) explains that
  this build is the one that updates itself and when its support ends, without
  claiming a download that does not exist yet.
- **The emulator gate exercises the popup instead of tripping over it.** It
  recognises the dialog, records `build-out/smoke-update-notice.png` as
  evidence, and presses the published dismiss button — read from
  `app-update-notice.json`, including the after-support-ends wording — so the
  gate keeps working on either side of the sunset.

## 2026-10-18 — The notice is actually delivered to installed 1.0.0–1.0.4

- **The warning now reaches builds that have no notice code.** Until today the
  notice only existed in builds made from this code: an installed 1.0.0–1.0.3 had
  nothing to read it, and 1.0.4 shipped before it existed. The one thing they all
  fetch is the USA playlist baked into their bundles, so
  `playlists/countries/USA.m3u` now carries one sanctioned entry — marked
  `tvg-notice="app-update"` — as the first row of the channel list:
  `⚠ UPDATE PremiumTV — support for 1.0.4 and older ends Nov 16, 2026 · the newest
  build updates itself: github.com/…/releases`. It appears under a `PremiumTV
  Notice` group on their next refresh and can be dismissed by updating, which is
  the point.
- **Verified against the shipped parser, not a copy of it.** The exact
  `parsers.js` from the `v1.0.4` tag parses the published file into 2,730
  channels with the notice first; the 1.0.5 parser drops the marker and sees the
  2,729 real channels. Android's parser gets the same behaviour with a Robolectric
  test, and `parseM3u` has a Node test for both cases.
- **Nothing treats the message as a channel.** `link_check.py` never probes the
  releases URL and can no longer patch the entry out as a dead link,
  `verify_playlists.py` excludes it from the group, order, id and dead-link
  checks, and `epg_build.py` never adds it to a guide. `legacy_sunset.py check`
  now fails a publishing run that drops the entry, so the warning cannot quietly
  disappear from the feed before the sunset.
- **The live feed stays clean.** `playlists/live/USA.m3u` — what 1.0.5+ and the
  bundle builder read — never carries the entry, so current builds see the proper
  popup and never a fake channel.
- **`main`'s pipeline is green again.** Two repeated URLs in
  `playlists/PremiumTV.m3u` (an otteravision stream and a UniversMotri feed) were
  failing the offline suite, the Android bundle check and the scrape itself; the
  repository's own dedupe removed them and the `categories/` shelf was rebuilt.
  The live USA feed was also re-synced from the last scrape, which is what the
  38-file shelf drift reported.

## 2026-10-17 — Older builds are told to update, and 1.0.0–1.0.4 get a sunset date

- **A startup popup sends an out-of-date build to GitHub.** Both apps now show a
  dialog when the installed version is inside a published notice's range: what is
  installed, what the newest release is, where to get it, and why it is worth it.
  On Android it floats above every screen except the player and takes focus on the
  primary button, so a remote needs one press; on macOS it is a modal that Esc
  dismisses. **Update now** opens Settings → App updates and re-checks GitHub —
  the installer still downloads only on the Settings button, so the "no background
  downloads" rule holds whichever button started it.
- **The surprise is the update center itself.** The copy says plainly that the
  newest build is the last one anybody has to install by hand: from there
  PremiumTV checks GitHub, downloads the installer once, verifies it against the
  release's SHA-256 file and hands it to the platform's normal installer.
- **Dismissible, but it comes back.** A TV remote can arrive mid-evening, so an
  app that refuses to run would turn "please update" into "your TV is broken". The
  dismissal lasts one launch and is deliberately never persisted — not in
  `SharedPreferences`, not in `update-state.json` — so the notice returns every
  launch until PremiumTV is updated, and one press cannot hide it for good.
- **The wording, the target versions and the sunset date are published, not
  compiled in.** `app-update-notice.json` at the root of the repository is read
  during the same daily check that reads the release list, and cached, so the
  popup is decided before any network call and still appears offline. Changing the
  message, the version range, or silencing every popup with `enabled: false` needs
  no new release. A notice that cannot be read, is oversized, or names a schema
  this build has never seen keeps the last good copy and can never fail the update
  check that already succeeded.
- **End of support escalates itself.** Each rule carries its `after_support_ends`
  wording, so on the day `support_ends_utc` passes the same notice turns from "a
  surprise is waiting" into "this build is frozen" and its accents turn red — with
  no fetch, no rebuild and no remote edit.
- **1.0.0–1.0.4 stop receiving scrape updates 30 days after the first warning.**
  None of them can show this popup: 1.0.0–1.0.3 ship no updater at all (the
  `v1.0.3` tree has neither `AppUpdateManager.kt` nor `updater.js`), and 1.0.4 has
  the update centre but was released before this notice existed. So they can only
  be reached through the one playlist they refresh. 1.0.4 can still escape on its
  own — its Settings → App updates will offer the next release — it just will not
  be told to look; 1.0.0–1.0.3 have no such route, which is why the frozen feed
  carries the message for them. `raw.githubusercontent.com` serves the same bytes to
  every caller and cannot look at a version, so delivery is split in two:
  `playlists/live/USA.m3u` for builds that can still update, and
  `playlists/countries/USA.m3u` for 1.0.0–1.0.4. While support lasts the two are
  identical; on the published date `scripts/legacy_sunset.py` pins the last
  scraped channel list to `playlists/legacy/USA.m3u` and rewrites the legacy feed
  from that pin with one sanctioned notice entry on top. Those builds keep the
  channels that worked that day, see `⚠ UPDATE PremiumTV — support for 1.0.4 and
  older ended Nov 16, 2026 · get the newest free version at github.com/…` as their
  first entry, and stop getting new ones. The frozen feed keeps advertising the
  live `EPG/USA.xml`: what ends is the channel scrape, not the listings.
- **The notice entry can never become a channel.** It is marked
  `tvg-notice="app-update"` and both apps' parsers drop an entry carrying that
  marker, so it cannot reach a channel list, a category, the `categories/` shelf or
  the download site of any build that understands it. Only builds too old to know
  the marker render it — which is exactly who it is for. A 1.0.3-era parser was run
  against a frozen feed to confirm it does.
- **Nothing that must stay current points at the pin.** `build_bundle.py`,
  `build_categories.py`, `build_site_data.py` and `verify_playlists.py` all resolve
  the USA list through `legacy_sunset.live_usa_path()`, so the shelf, the download
  site, the verifier and the next APK follow the live channels on the day the
  legacy feed freezes. Every publishing workflow runs `legacy_sunset.py apply`
  after the playlists are written and before the shelf is built, and
  `legacy_sunset.py check` fails a run when the sunset has been quietly undone.
- **Verification.** 470 Python tests (34 new for the sunset, 13 new for the popup
  contract, and the site-data contract updated for the live USA feed) and 82 Node
  tests (19 new: version targeting, the escalation, the offline startup path, and
  the launch-scoped dismissal).

## 2026-10-17 — PremiumTV 1.0.4: one last manual install, then updates from Settings

- **In-app update center on both platforms.** Settings → App updates now shows
  the installed version, the newest published stable release, the last check and
  a clear status, with **Check for updates**, **Download update** and
  **Install update** (Android) / **Open installer** (Mac). Checking is manual or
  once a day at startup; the installer downloads only when the user asks.
- **No repeated downloads.** A verified installer is stored once per version and
  reused on every later check or button press; after the update is installed,
  the old installer is pruned. The daily check sends GitHub its previous ETag,
  so an unchanged release list is a single `304 Not Modified` response.
- **Stable only, strictly newer, complete.** Both updaters ignore drafts and
  pre-releases, compare versions numerically (`1.0.10` > `1.0.9`), and require
  the platform installer to be attached. An installed preview (1.1.1) is ahead
  of stable 1.0.4 and is never offered an older build. The Mac updater verifies
  the DMG against `SHA256SUMS-macos.txt`; the Android updater verifies the APK
  against `SHA256SUMS-android.txt`, then hands it to Android's package installer
  through a one-file `FileProvider` (with the normal unknown-sources prompt).
- **One signing identity for every APK.** Android only installs an update over
  an app signed by the same certificate. Earlier CI builds each generated a
  fresh random debug key, so 1.0.0–1.0.3 could not update in place. From 1.0.4
  on, every APK is signed with the checked-in long-lived key
  `android/keystore/premiumtv-updates.p12`, and the Android workflow fails the
  build unless the APK certificate matches the pinned fingerprint. 1.0.4 is
  therefore a one-time clean install (uninstall 1.0.3 or older first); later
  releases install straight over it.
- **Release guard.** A new `Release version guard` workflow checks every
  published stable release against the newest stable release. A tag that is not
  above the current stable is converted to a pre-release (so no app can offer
  it) and the run fails with an explanation. Versions and Android versionCodes
  now come from one policy, `scripts/release_version.py`:
  `MAJOR * 100000000 + MINOR * 10000 + PATCH`. 1.0.4 is code `100000004`.
  The guard understands both the REST shape and the camelCase shape emitted by
  `gh release list --json` (`tagName`, `isPrerelease`, `isDraft`), so a release
  that is not above the current stable is actually caught and demoted.
- **Version 1.0.4 is the stable default.** Android and macOS defaults, both
  build workflows, the bundle builder and the download-site data all target
  1.0.4. Both build workflows accept future versions from the release tag or a
  manual version/channel dispatch, and every release builds both platforms.
  Stable builds use the USA scope; pre-releases use the global scope.
- **Encore Preview stays Encore Preview.** The 1.1.1 pre-release keeps its name,
  global lineup and cable-style Guide tab, and now carries the same update
  center. A rebuilt 1.1.1 uses the derived `versionCode 100010001`, so it stays
  installable above stable 1.0.4; the explicit `[preview-build]` switch still
  rebuilds only that existing pre-release.
- **Documentation and downloads.** Added `release-notes-1.0.4.md` and
  `docs/UPDATES.md` (policy plus the process for publishing the next stable
  release), updated both apps' READMEs, the download page and hub copy, and
  added 1.0.4 to the hub's asset mirror list.
- **Channel-lineup preview on the download site.** A new **Channels** section
  is generated from `playlists/PremiumTV.m3u`: unique channels and backup feeds,
  categories and countries, quality labels, a row of recognisable channels
  (ESPN, NFL Network, CNN, HBO, Nickelodeon, Cartoon Network, …), and a
  searchable category grid with sample names and direct links to each published
  category playlist. The counts are read from the playlist, so the page cannot
  advertise a channel the current lineup does not carry.
- **Backup integrity fixed and audited.** Backup feeds are now numbered per
  display name across every identity group, case-insensitively and in a stable
  identity-group order, so two feeds of the same station can no longer publish
  as “X (Backup 1)” and re-running the rebuild no longer renumbers them. The
  rebuild removed the duplicates for Billiard TV, World Poker Tour,
  Moviedome/MOVIEDOME, Pluto TV Sitcoms, Pluto TV Serie and Action Hollywood
  Movies, and rebuilding the result reproduces every name. All 1,424 backup names
  in `PremiumTV.m3u` are unique and each one has a primary channel. The main
  playlist still carries 11,444 entries (10,020 unique channels) with no
  duplicate URLs.
- **Category files cannot drift again.** `scripts/rebuild_playlists.py` now cuts
  every per-category playlist from the *published* order, not the parser’s
  pre-sort input, and deletes category files for groups that disappeared or fell
  below the three-channel threshold. This cleared seven stale playlists
  (`Public_TV`, `Public_TV_Backups`, `Tv_Reality`, `Tv_Reality_Backups`,
  `Online_TV_Backups`, `Family_Backups`, `Global_TV_Backups`) that still held
  channels and guide headers no longer in the lineup; the remaining 81 files
  match `PremiumTV.m3u` entry for entry.
- **Verification snapshot.** `scripts/verify_playlists.py --strict` reports 177
  playlists / 22,974 entries with 0 problems, 0 published links the deep check
  called dead, and all 132 files on the `categories/` shelf in step. Quality
  labels in the main playlist: 2,711 channels at 1080p, 8 at 4K, 2,314 at 720p,
  602 at 576p, 285 at 480p and 3,891 without a resolution tag; 924 channels have
  at least one spare feed.
- **Download checksums describe the file you actually get.** The download page
  preferred a checksum from the checked-in `build-out/` directory, which still
  described an earlier local 1.0.4 APK (16,079,074 bytes) while the published
  release asset is 16,090,467 bytes. `build_site_data.py` now trusts GitHub's
  release digest first and falls back to `build-out/` only when a release has no
  digest; a site test compares every published asset with its release digest.
- **Backup audit is now a repeatable check.** Added
  `scripts/audit_backups.py` and [`playlists/checks/BACKUP-AUDIT.md`](playlists/checks/BACKUP-AUDIT.md).
  It reports unique backup names, orphan feeds, continuous numbering, duplicate
  URLs, quality labels, and whether every `playlists/categories/*.m3u` file is
  an exact slice of the published playlist. Both the scrape and biweekly
  workflows run it with `--strict`, so a future duplicate backup name or a
  stale category file fails the verification step instead of shipping.

## 2026-10-16 — Everyday Polish + Encore Preview

- **Shared loading UX for stable 1.0.3 and preview 1.1.1.** Non-modal activity
  panels show loading/refresh stages, elapsed time, rotating offline tips and
  facts, then a 15-second result. Settings retains the last refresh outcome;
  failed downloads keep the current library. Refresh/reset controls are guarded
  while busy; Mac refresh requests coalesce instead of queueing duplicate work.
- **Encore Preview.** 1.1.1 is renamed “Encore Preview: Cable Guide + Everyday
  Polish”, retains the global cable guide and stays a pre-release. Its Android
  revision uses code 11, above stable code 10 and the original preview code 9.
  Android cannot downgrade code 11 to stable 10 without uninstalling first.
- **Release validation.** Added activity lifecycle, failure preservation,
  duplicate-request and non-modal renderer tests. Both platform build workflows
  retain their unit-test and packaged-app smoke gates. An explicit
  `[preview-build]` push switch rebuilds only the existing 1.1.1 pre-release,
  recording per-platform source manifests without moving the historical tag;
  stable attachments remain exact-SHA guarded.
- **Stable 1.0.3 published as Latest.** Android JVM/emulator checks and Mac
  unit/packaged-app smoke checks passed; the APK, all four Mac installers and
  platform checksums were attached before promoting the release.
- **Both download sites updated.** The Netlify hub now shares the published,
  complete-stable gate with the main site instead of hardcoding 1.0.2. Both
  explain Everyday Polish and Encore. Static APK downloads use release storage
  and authoritative release sizes rather than embedding stale local builds.
  Netlify Drop still requires uploading the rebuilt folder to the existing site.
- **Encore installers published.** The rebuilt APK and all four Mac installers
  passed their unit/emulator/packaged-app gates and replaced the existing 1.1.1
  pre-release assets. The preview remains separate from Latest stable 1.0.3.
- **Manual checked scrape completed.** Run `38969629022` checked 16,722 unique
  links and published 11,453 confirmed-working entries; 2,317 dead and 2,952
  unverified links were excluded. Verification reports zero structural playlist
  or shelf problems. The run carries a warning because three optional sources
  are not configured. An app refresh downloads published data; it is not a
  server scrape. These are point-in-time checks, not uptime guarantees.
- **Final local validation:** 375 Python tests and 46 Mac/website Node tests
  pass. Both versions also passed their Android and Mac CI smoke gates.

## 2026-10-16 — PremiumTV 1.0.3 maintenance + download-site reliability

- **Stable 1.0.3 build prepared.** The Android default now uses `versionName
  1.0.3` / `versionCode 10` (above preview code 9), the macOS package and
  bundle defaults are aligned, and both release workflows accept `v1.0.3` only
  as a full stable release. The USA lineup and list-style guide remain the
  stable scope; the 1.1.1 cable guide stays preview-only. The current published
  stable download remains 1.0.2 until 1.0.3 has its complete asset set.
- **Download site data stays current.** The Pages workflow now runs on
  `CHANGELOG.md`, playlist/report/country/EPG changes and published releases;
  it also runs after scheduled/manual data workflows because their bot commits
  do not trigger push workflows. It refreshes release asset metadata before
  rebuilding. The download page only
  promotes a stable release once the APK and all four Mac installers exist.
  Its live changelog refresh compares entry contents (so editing an existing
  entry also updates open pages), and generated data/Atom timestamps are
  reproducible so `build_site_data.py --check` can work reliably.
- **Public Pages status verified.** The repo is public, but GitHub Pages itself
  is not enabled: the Pages API returns 404, and this integration is denied
  permission to create the site (403). The workflow cannot change that admin
  setting; the owner must set **Settings → Pages → Source: GitHub Actions** once.
- **Manual checked scrape completed.** Run `20261016T103351Z-2912` finished at
  10:38 UTC on October 16. It confirmed 11,365 of 16,628 unique source links,
  reported 2,292 dead and 2,971 unverified candidates, and regenerated the
  175-country set; the scraper correctly marked this as a warning rather than
  claiming every source worked.
- **A full stream and guide check followed.** Deep HLS/segment checks covered
  11,365 unique links across the published playlists: 22,633 of 22,797 playlist
  entries (99.3%) returned playable media. It removed 22 confirmed-dead
  occurrences only, taking `PremiumTV.m3u` from 11,365 to 11,354 entries and
  the USA playlist from 2,682 to 2,679. The 128 unreachable and 14 blocked
  results were retained because a timeout/server error or geo/auth block is not
  proof that a stream is dead. Strict verification passed with no structural
  problems, no known-dead links left published, and all 134 category-shelf
  files in sync. The refreshed merged guide contains 116,992 programmes across
  1,757 of 9,769 playlist channels (18.0% coverage); guide coverage remains an
  upstream limitation, not an app defect.
- **The newest main scrape and post-merge deep check are verified.** The
  scheduled main report `20261016T174225Z-2917` (Actions run
  [38941630689](https://github.com/cgyegcvcecvoc/PremiumTV1/actions/runs/38941630689))
  confirmed 11,459 of 16,627 unique source links, with 2,216 reported dead and
  2,952 unverified across 175 country playlists. This newer scrape was kept
  when resolving PR #47's generated-data conflicts. The main-branch
  [deep-check run 38946889717](https://github.com/cgyegcvcecvoc/PremiumTV1/actions/runs/38946889717)
  then rechecked report `20261016T182340Z-2687`: 22,657 of 22,903 playlist
  entries were playable (98.9%). It removed 46 confirmed-dead occurrences and
  retained 186 unreachable / 14 blocked results. The final `PremiumTV.m3u`
  has 11,398 entries and the USA playlist 2,694. Strict verification found 0
  structural problems, 0 published known-dead links, and all 134
  category-shelf files in sync. The rebuilt merged guide has 113,236 programmes
  across 1,750 of 9,797 channels (17.9% coverage).
- **Final 1.0.3 app builds pass on main, with the APK and sidecar in sync.**
  The post-merge [Android CI run
  38951826549](https://github.com/cgyegcvcecvoc/PremiumTV1/actions/runs/38951826549)
  passed unit tests, emulator cold-launch/relaunch and stable list-Guide smoke
  tests, APK collection, and output publication. At build time,
  `build-out/PremiumTV-1.0.3-debug.apk` contains 2,694 USA channels, 61 groups,
  and 25,529 programmes (426 with guide listings). SHA-256:
  `8fc25ecaefb3148f82d73095d3297a5a5f6000e0fc7af9bb45b98f5e1e33f59c`;
  the sidecar metadata matches the embedded APK metadata. The [macOS CI run
  38949988204](https://github.com/cgyegcvcecvoc/PremiumTV1/actions/runs/38949988204)
  passed unit and packaged-app smoke tests on Apple Silicon and Intel/Rosetta,
  and produced the four x64/arm64 DMG/PKG installers in its Actions artifact.
  They are ad-hoc signed, not notarized. An earlier main Android build
  (38949988205) failed the emulator smoke gate and exposed a publisher bug that
  could update metadata without collecting an APK. PR #49 gated metadata
  publication on both smoke-test and APK-collection success; the subsequent
  main build above passed. These remain tested build outputs, not a published
  1.0.3 release; 1.0.2 remains the public stable-download fallback until a
  complete 1.0.3 release is published.

## 2026-10-15 — 1,999 missing channels restored + public download site

- **The missing channels are cleared out and fixed.** The 2026-10-13 deep
  check resolved HLS variants against the redirector's M3U URL instead of the
  URL that finally served the playlist, so redirector channels (1,344 `jmp2.uk`
  Pluto links plus ~655 others) were quarantined as `variant HTTP 414/404` and
  removed. The checker's writer was fixed that day, but
  `scraper.load_quarantine()` never applied the same rules, so every scrape
  still marked those links dead even when its own check found them alive —
  they could not come back.
  - `scraper.py` now owns the shared rules (`quarantine_reason_is_conclusive`,
    `quarantine_entry_proven_dead`) used by the scraper's reader, the deep
    check's writer and the cleanup's compactor, so the three can never disagree.
  - `playlists/checks/quarantine.json` was compacted under those rules
    (2,682 → 683 proven-dead entries). The 1,999 released links returned to a
    checked re-scrape, which re-verified each one over the network:
    **confirmed-working channels went 9,822 → 11,705 (+1,883 restored)**, dead
    links 3,995 → 2,060, and A&E channels 58 → 67. The deep check that
    followed then re-probed all 11,705 published links with the fixed
    HLS rules — **97.5% answered with playable media** — and patched the 416
    confirmed-dead entries out. Three channels in the briefly-revived Bermuda
    and San Marino playlists were confirmed truly gone (their variant
    playlists 403/404), so those two single-channel country files were cleared
    out again; 175 countries remain. Links that are genuinely gone are
    re-quarantined under the current rules and stay out.
- **New: the public download site** (`docs/`, GitHub Pages at
  [`cgyegcvcecvoc.github.io/PremiumTV1`](https://cgyegcvcecvoc.github.io/PremiumTV1/)):
  - **Apps**: every release asset for the Stable (1.0.2) and Preview (1.1.1)
    channels — Android APK, macOS `.dmg`/`.pkg` for Intel and Apple Silicon —
    with sizes, SHA-256 checksums, install help for Android TV/Fire TV and
    macOS, and links to older releases.
  - **Best working M3U for your country**: the page detects the visitor's
    country in the browser and hands them that country's confirmed-working
    playlist (copy URL, download `.m3u`, QR code, that country's guide URL),
    plus a custom bundle builder that merges any set of country playlists into
    one `.m3u`. All 175 country playlists are listed with live channel counts.
  - **Change log**: the timeline on the page, the Atom feed
    (`data/feed.xml`) to subscribe to, and a live re-fetch of
    `docs/data/changelog.json` so new entries appear without redeploying.
  - Deployed by `.github/workflows/pages.yml`, which regenerates the data and
    publishes `docs/` on every relevant change to `main`. **One manual step
    remains:** creating the Pages site is an admin action GitHub refuses
    `GITHUB_TOKEN` and integration tokens (`403 Resource not accessible by
    integration`), so the repository owner must open
    **Settings → Pages → Source: GitHub Actions** once; the workflow then
    publishes (and its failure summary repeats these instructions). Site data
    is regenerated offline by `python scripts/build_site_data.py`.
- **"Run it now" switches fire again.** The `playlists/logs/run-*.txt` push
  switches (`run-scrape.txt`, `run-deep-check.txt`, `run-epg-build.txt`,
  `run-cleanup.txt`) never triggered outside of `workflow_dispatch`: a push
  block with only `tags-ignore` and `paths` does not evaluate the paths filter
  on branch pushes. All four workflows now declare `branches: ["**"]` like the
  build workflows, which demonstrably fire.
- **Change-log discipline:** this entry is the first under the policy above —
  every future request is recorded here, and the site/feed are regenerated with
  it.

## 2026-10-15 — PremiumTV 1.1.1 pre-release: the Guide tab is a cable-style grid

- **The cable guide is real and visible now.** In the 1.1.1 preview the Guide
  tab of both apps *is* the cable-style grid: channels down the left (number,
  logo, name, category), each channel's shows to the right sized by running
  time, half-hour times across the top for eight hours, a red NOW line, the
  live show outlined, category headings, and a detail strip for the
  highlighted show. Stable 1.0.2 keeps the list-style Guide.
- **Why 1.1.0 did not show it:** its grid was a separate Cable tab gated on the
  *loaded* library's metadata, and an in-place upgrade kept the 1.0.x USA
  download in the cache, which loads before the bundle — so the app showed the
  old lineup and no Cable tab. Both apps now discard a downloaded copy written
  by another version or library scope (with its validators), and the preview
  features always come from the app's own bundle.
- **TV remote:** the grid is one focus stop with a cable-box highlight — up/down
  keep the time column, left/right step one show, OK plays, Back from the
  player returns to the same show, up from the first row returns to the tabs,
  CH+/CH− page, and the remote's GUIDE key opens the guide. Mac: hover and
  arrow keys, sidebar categories filter the grid.
- **Android refresh** parses the guide off the HTTP stream (the 38 MB global XML
  no longer becomes a ~200 MB String), keeps the published category order,
  and no longer blames a "private repository" (the repository is public).
- **Release gating:** `v1.1.1` builds only as a GitHub pre-release (Android
  `versionCode 9`, global scope); a stable-tagged `v1.1.1` is rejected. The
  emulator gate opens the Guide, checks times/channels/shows, drives the D-pad,
  OK and Back, and saves screenshots; the Mac gate opens the Guide grid.

### Maintenance (same day)

- **Deep link check removed working channels.** HLS variants and segments were
  resolved against the M3U link instead of the URL that finally served the
  playlist, so redirectors (jmp2.uk and the mjh.nz hosts) failed every variant
  with 414/404: the 2026-10-13 nightly run removed ~1,700 entries
  (`PremiumTV.m3u` 10,917 → 9,759) and quarantined them. Fixed, and the
  quarantine drops entries recorded under the old rules.
- **"Deep link and guide check" failed on 10-14 and 10-15.** A CDN answering 429
  to segment probes made working links "offline"; `verify_playlists --strict`
  then failed because they were still published. Rate limits, 5xx and timeouts
  one level below a working playlist are now "unreachable" (kept), matching the
  playlist-URL rules.
- **"Biweekly deep cleanup" failed on 10-15.** `--report-suffix "-archives"` was
  parsed by argparse as an option (exit code 2), so the archive sweep never ran;
  the workflow now passes `--report-suffix=-archives`.
- All workflows moved to Node 24 action majors (`checkout@v5`,
  `setup-python@v6`, `setup-node@v5`, `upload-artifact@v6`, `setup-gradle@v5`);
  the scheduled data jobs pin `ubuntu-24.04` ahead of the 2026-10-19
  `ubuntu-latest` → Ubuntu 26.04 move.
- Tests: 361 Python (12 new) and 42 macOS Node (4 new), plus new JVM/Robolectric
  Android tests for the guide model, stale caches and streaming XMLTV parsing.

## 2026-10-14 — PremiumTV 1.0.2 released, 1.1.0 published as a pre-release

- **1.0.2 is the published stable release.** It is the USA lineup + USA guide
  with Android `versionCode 7`, and it carries the parser, playback and
  channel-health fixes prepared earlier the same day (comma-safe `#EXTINF`
  names, strict XMLTV timestamps and repaired non-positive durations, exact
  id+URL backup-stream selection on Mac, correct proxy-session release, newer
  confirmed media probes superseding older quarantine entries).
- **1.1.0 is published as a GitHub pre-release.** Global checked lineup
  (9,788 channels, 89 categories) plus the merged guide (105,319 programmes
  across 1,650 channels) and the optional cable-style guide, which stays gated
  on `preview_features: ["cable-guide"]` so the stable build never shows it.
  Android `versionCode 8`. It must keep the pre-release flag and never becomes
  the default.
- **Android build fix.** The merged preview code called `initialsOf()` from
  `CableGuide.kt` while the helper was file-private in `Components.kt`, so
  `compileDebugKotlin` failed with "Cannot access 'fun initialsOf(...)': it is
  private in file" and the tagged release could not produce an APK. The helper
  is now `internal` and shared by the channel cards and the cable grid. This was
  a visibility-only change; the wire format, bundle and UI are unchanged.
- **Preview header fix, found by the release gate.** The 1.1.0 build passed
  Gradle but failed the emulator cold-launch check. The captured log showed the
  app alive and focused with the global cards on screen — and the header's
  status line missing entirely: with the extra Cable tab and the longer
  `1.1.0-debug · PREVIEW` plaque, the weighted `<count> channels · …` text was
  measured at zero width on a narrow screen. The title, plaque and status line
  now share the first row and the tabs get a scrollable row of their own, so the
  status line always renders and no tab can be clipped. The gate itself was
  resized for the global bundle (explicit adb timeouts, 240s UI window, retried
  dumps) and now saves `build-out/smoke-log.txt` on failure.
- Release CI builds both tagged versions from the release commit and attaches
  the APK, the `.dmg`/`.pkg` installers and the per-platform checksum manifests
  to the matching release page. Offline validation on the release commit: 349
  Python tests, 38 macOS Node tests, and the strict verifier reporting 177
  playlists / 19,650 entries with zero structural problems and zero published
  dead links.

## 2026-10-14 — Prepared 1.0.2 stable and 1.1.0 preview

- Kept **1.0.2** as the default stable target: Android `versionCode 7`, USA
  playlist/guide, and macOS package version 1.0.2. The 1.0.2 release is prepared
  but has not been published.
- Set up **1.1.0** as a separate GitHub pre-release target: Android
  `versionCode 8`, the checked global playlist and merged guide. Workflows only
  build that scope for the 1.1.0 preview and reject a stable-tagged 1.1.0.
- Added an optional cable-style, eight-hour EPG grid to both apps. The tab is
  controlled by bundle metadata (`preview_features: ["cable-guide"]`), so it is
  absent from the stable USA build.
- Fixed M3U display names containing commas and tightened XMLTV timestamp/end
  validation in the builder and app parsers. Fixed Mac duplicate-EPG-ID stream
  selection and reliable proxy-session release; added regression tests.
- Reconciled stale dead-link/quarantine evidence against a later successful
  deep channel-hunt result, so two streams re-proven playable are not falsely
  reported as dead. The verifier now lets newer confirmed media probes supersede
  older quarantine entries.
- Updated the macOS XML parser dependency and release-build configuration.
  Offline validation passes: 349 Python tests, 38 macOS Node tests, and the
  strict verifier (177 playlists, 19,650 entries, zero problems or published
  dead links). Android Gradle/emulator and macOS packaging remain platform-CI
  checks; Java is not available in this sandbox. No release was published.

## 2026-10-13 — PremiumTV 1.0.1 — channel-loading hotfix

- Fixed the Mac renderer retaining an empty startup snapshot after the main
  process finished loading channels. State/progress events now fetch the actual
  library, rebuild the guide index, and ignore stale IPC replies.
- Fixed Mac refresh validators being read from the wrong saved-state field;
  a corrupt cache fallback no longer sends validators for a discarded copy.
- HLS redirects now resolve relative segments and encryption keys against the
  final upstream URL, rather than the original pre-redirect URL.
- Added DOM regression tests, proxy HTTP coverage, five Android/Robolectric
  library tests, Android emulator cold-start/relaunch checks, and real packaged
  Electron smoke tests for Intel and Apple Silicon before installer uploads.
- Version 1.0.1 on both platforms; Android versionCode 6. Platform-specific
  checksum manifests avoid the two build jobs overwriting one shared file.
- Release CI fix (same day): the new Android emulator gate never booted —
  the runner had ~6.7 GB free while a default AVD data partition needs
  ~7.4 GB, so the emulator exited with "Not enough space to create userdata
  partition" and the APK collect/attach steps were silently skipped, leaving
  this release's draft without its Android APK. The Android workflow now
  frees the unused preinstalled toolchains and uses a 2048M AVD data
  partition; the cold-start/relaunch gate passes and the APK attaches.
- Upstream stream availability and private-repository refresh access remain
  external limitations; this patch does not promise every live feed is online.

## 2026-10-12 — PremiumTV 1.0.0 "Marquee" — the first official release

- **A guide for every channel.** New `sources.json` → `epg_sources` curated
  guide registry: `scripts/epg_sources.py` expands one upstream XMLTV URL per
  published country — `https://iptv-epg.org/files/epg-<cc>.xml.gz` (iptv-epg.org,
  76 countries) and `https://epg.pw/xmltv/epg_<CC>.xml.gz` (epg.pw, 21 countries)
  plus epg.pw's one-for-all `epg.xml.gz` and the `epg-us.xml` US guide that was
  picked out for the release — 345 curated feeds across 172 countries. The
  nightly guide check verifies every URL; the guide build merges the working
  ones ahead of the two or three guides a scraped M3U used to advertise, which
  is what left most channels without listings. Result on the release build:
  **1,658 channels with real listings (19.6%) and 99,079 programmes, up from
  172 channels and 10,090 programmes**, and every one of the 8,460 published
  channel ids is declared in the guide — including `epg-us.xml.gz` (13,373
  programmes) and epg.pw's `epg.xml.gz` (1,390 channels matched). Per-country
  guides grow the same way automatically as upstream families publish more
  `epg-<cc>` files; no listings are ever invented for channels no guide
  schedules.
- **Backup feeds share their station's schedule.** Display-name matching is now
  country-aware: when several published ids share one name and one country,
  all of them receive the same verified listings ("Nickelodeon" US backups get
  the US schedule), while same-name channels in other countries never do. The
  country of a per-country source file (`epg_DE.xml.gz`) counts even when the
  channel id has no `.de` suffix, three-letter names ("CNN", "TLC") match
  again, and cross-country names without any country signal stay unmatched
  rather than guessed.
- **Refreshes verified in both apps.** Settings' *Force refresh all now* and
  the automatic WorkManager/timer slots keep passing the contract tests on
  Android (`tests/test_android_refresh.py`) and macOS
  (`tests/test_macos_app.py`, `macos/app/test/*.test.js`): slots mirror the 13
  publishing windows, requests are conditional (ETag/Last-Modified) yet
  manually bypassable, serialized, and installed atomically with a backup
  rollback. Release verification: 343 Python tests + 25 Node tests green, and
  both CI release builds green (Gradle APK with the in-repo Android SDK
  Layoutlib toolchain; electron-builder DMG + PKG for Apple silicon and Intel).
- **Marquee UI on both platforms.** Cinema-gold-on-midnight theme with a
  playbill voice: marquee-plaque brand mark and version tag, gold-underlined
  tabs and category selection, ON-AIR style NOW badges, lifted channel cards,
  "No listing" honesty labels and gold primary actions. Same layouts, same
  D-pad/keyboard behavior, same hidden-overlay fix on the Mac.
- **One official release page.** `v1.0.0` carries the Android APK
  (`versionName 1.0.0`, `versionCode 5`) and the four Mac installers
  (dmg/pkg for Intel and Apple Silicon). Both build workflows attach to the
  same tag and only when the tag points at their own commit. Superseded
  release pages (beta 4, experimental.1) are removed; their Git tags remain.

## 2026-10-12 — release consolidation and Mac experimental display fix

- The Mac player's `#player { display: flex }` and error panel's `display: grid`
  overrode the browser's `[hidden]` display rule. On launch they covered the
  channel browser with the error text and Try Again button. Explicitly honor
  `[hidden]` and test both elements' initial hidden state. Playback now uses
  the original feed URL as a format hint rather than the extensionless loopback
  URL, so HLS and MPEG-TS are tried before native playback where appropriate.
- Publish one **Mac experimental pre-release** (`v1.0.0-experimental.1`) and
  one **Android beta download** (`v1.0.0-beta4`, the default/latest download).
  Superseded release pages are removed, but historical Git tags remain.
  Neither platform is claimed to be a hardware-verified final/stable build;
  the Mac installer is not the default release.
- Build workflows only attach artifacts to their own platform's matching tag
  and commit, so later branch builds cannot silently replace a release asset.

## 2026-10-12 — macOS app (v1.0.0-mac1 preview; historical)

- **A native installer, not a script.** New `macos/` Electron app packaged as a
  `.dmg` and a `.pkg` for macOS 12+ on Intel and Apple Silicon, built by
  `.github/workflows/macos-build.yml` and published to the
  [v1.0.0-mac1 pre-release](https://github.com/cgyegcvcecvoc/PremiumTV1/releases/tag/v1.0.0-mac1).
- **Same behaviour as the Android app.** Channels / Guide / Settings screens,
  bundled USA playlist + guide, loopback playback proxy that sends each entry's
  published referrer/origin/user-agent, and a GitHub-aligned automatic refresh
  (45 min after every publishing slot, ETag/Last-Modified conditional, atomic
  staging swap, force-refresh and reset-to-bundled).
- **Electron pinned to 43.** Electron 44 dropped macOS 12, so the app stays on
  43 and declares `minimumSystemVersion: "12.0"`. Ad-hoc signed, not notarized.
- **Guarded by tests.** `tests/test_macos_app.py` and `macos/app/test/*.test.js`
  cross-check the parsers against `build_bundle.py` and the refresh slots
  against the publishing workflows.

## 2026-10-11 — Android TV beta 4 (v1.0.0-beta4 preview)

- **GitHub-aligned automatic refresh.** Android WorkManager now schedules a
  connected-network check 45 minutes after every daily playlist scrape,
  quick-update and EPG publication slot. The next one-time job is chained after
  each run and survives app exits/reboots; Android may defer it under normal
  background limits.
- **Low-cost unchanged checks.** Automatic runs retain ETag and Last-Modified
  validators, so unchanged playlist/guide files use HTTP 304 instead of being
  transferred up to 13 times per day. A changed playlist forces a complete
  guide read so newly added channel IDs can receive listings immediately.
- **Force refresh all.** Settings now has a true force action that bypasses
  validators and downloads both the complete USA playlist and complete guide.
  It shows in-progress state, next automatic check, last successful refresh and
  the latest result.
- **Safe cache publication.** Foreground and worker operations share one mutex.
  A refresh writes a staging directory and atomically swaps it into place only
  after both files parse; interrupted, partial and malformed updates keep the
  last usable data. Reset clears validators so the next check cannot mistake
  bundled data for an already-downloaded copy.
- **Honest private-repository behavior.** 401/403/404 results retain current
  data and do not trigger rapid retries. Transient timeouts, 408/425/429 and 5xx
  failures receive two WorkManager backoff retries. No GitHub credential is
  embedded or requested.
- **Version/release status.** Source is `1.0.0-beta4`, `versionCode 4`, and CI
  targets the [v1.0.0-beta4 pre-release](https://github.com/cgyegcvcecvoc/PremiumTV1/releases/tag/v1.0.0-beta4).
  **Beta 3 is the current default release; Beta 4 is the new preview** until its
  background behavior is smoke-tested on TV hardware.

## 2026-10-11 — Android TV beta 3 (v1.0.0-beta3; current default release)

- **Channels open sooner.** The repository reads the channel list first and
  publishes the Channels screen while it parses the larger programme guide on
  the IO dispatcher. Guide parsing no longer blocks the first usable channel
  rows.
- **Guide failures are isolated.** Missing or damaged metadata/categories use
  safe fallbacks; an unreadable guide shows a clear notice without taking down
  the channel list. A failure to read the required channel data now offers a
  visible retry action.
- **Smoother browsing.** Channel rows are D-pad focus groups; controls expose
  button semantics and retain the latest click callback. Channel logos share a
  small disk cache and skip per-image fades to reduce repeated work on TV sticks.
- **Version** — `1.0.0-beta3`, `versionCode 3`. The Android build workflow now
  targets the `v1.0.0-beta3` release tag.
- **Release status** — Beta 3 is the
  [current default release](https://github.com/cgyegcvcecvoc/PremiumTV1/releases/tag/v1.0.0-beta3)
  with a CI-built APK. Beta 4 continues separately as the new pre-release.

## 2026-10-11 — Android TV beta 2 (v1.0.0-beta2; superseded by beta 3)

- **Fixed: channels did not load on launch.** The bundled channel list and guide
  were in the APK, but the reader looped on `JsonReader.hasNext()` past the end
  of each file and threw on the last line. The app then reported the data as
  missing and asked for a Python command, which a TV cannot run. Each line is
  now read on its own, a damaged download falls back to the bundled copy, and
  the app's messages no longer mention Python.
- **Version** — `1.0.0-beta2`, `versionCode 2`. Install
  `PremiumTV-1.0.0-beta2-debug.apk`.
- **Unsigned release APK dropped.** An unsigned APK cannot be installed on a
  device, so CI publishes only the debug APK, which installs as-is.
- Rebuilt bundle: 2,217 USA channels in 59 categories; about 9,950 guide
  listings for 167 channels.

## 2026-10-11 — first Android TV app (v1.0.0 beta, superseded by beta 2)

The repository now builds an installable Android app that carries the channel
list and the guide inside the APK, so a TV needs no separate player setup.

- **Project** — [`android/`](android/README.md): Kotlin + Jetpack Compose,
  targeting leanback (Android TV / Google TV / Fire TV) and handhelds from one
  APK. `minSdk 23`, `targetSdk 34`.
- **Bundled data** — 2,158 confirmed-working USA channels in the 59 published
  categories and every guide listing available at build time (about 8,900
  listings covering 158 channels). [`android/tools/build_bundle.py`](android/tools/build_bundle.py)
  converts `playlists/countries/USA.m3u` + `EPG/USA.xml` into JSON Lines the
  app streams with `android.util.JsonReader`, so a TV stick never holds a
  10 MB XML document in memory beside a video decoder.
- **Screens** — category rows, a what's-on-now guide with now/next and
  progress, and settings that refresh from the repository's raw URLs or reset
  to the bundled copy.
- **Playback** — ExoPlayer (Media3), honouring the referrer, origin and
  user-agent a playlist entry publishes through `#EXTVLCOPT` / `#KODIPROP`.
- **D-pad correctness** — focus, the centre/enter keys and taps are each wired
  once, so a card can never be focused-but-unopenable or fire twice on one
  press.
- **Build** — [`.github/workflows/android-build.yml`](.github/workflows/android-build.yml)
  compiles in GitHub Actions: a plain sandbox has no JDK, no Android SDK and no
  route to Maven Central or `dl.google.com`. It publishes a debug-signed,
  installable APK and an unsigned release APK to `build-out/` and to the
  release.
- **Tests** — `tests/test_android_bundle.py` (18 checks) covers header capture,
  timezone normalisation, group ordering, the already-finished listings rule,
  and referential integrity between the bundle's channels and programmes.
  Full suite: 311 passing.

Known limits: USA library only; the world library is not bundled yet. Guide
coverage is whatever the upstream XMLTV sources publish — 158 of 2,158
channels have real listings and the app says so rather than padding. Refresh
returns HTTP 404 while the repository is private.

## 2026-10-10 — verified playlist maintenance and history backfill

The existing deep-check workflow was reviewed as the safe mechanism for pruning broken player feeds. It probes HLS variants and actual media segments, removes only confirmed-dead/invalid links, and protects working streams with minimum-working and maximum-removal thresholds. Timeouts, 5xx responses, resets, and auth/geo blocks are not treated as dead based on one observation. The user-facing player playlist is built from confirmed-working links; the all-links catalogue and source caches remain diagnostic/fallback data, not clean player feeds.

Baseline captured from scraper run `20261010T202102Z-2648` (20:21–20:24 UTC):

- 21,547 source entries; 17,230 unique URLs.
- 10,946 confirmed working; 1,915 confirmed dead; 4,369 unverified.
- 176 country playlists; A&E playlist: 62 confirmed working of 71 unique candidates.
- The same commit's offline verification: 179 published playlists, 0 structural problems, 0 known-dead links present, and 131/131 category-shelf files in sync.
- The latest saved live deep check before this baseline (11:08–11:11 UTC) removed 156 confirmed-dead entries across 27 playlists; it retained 48 unreachable and 12 blocked entries rather than risking false removals. The next live check's results are recorded in the updated Actions report.
- The refreshed merged XMLTV guide declares 9,281 channel IDs but has programme listings for 192 channels (2.1%); guide coverage remains a follow-up item.

### Historical milestones

| Date | Change | Summary |
|---|---|---|
| 2026-09-27 | PRs #1–2 | Scheduled M3U scraper, checked player playlist, all-links catalogue, source snapshots, publication safety threshold, and setup documentation. |
| 2026-09-28 | PRs #3–4 | Append-only run history and diagnostics; separate confirmed-dead from transient/unverified; source audits and monthly discovery with scoring, caps, cooldown, and rollback. |
| 2026-09-29–30 | PRs #5–6 | Country-specific playlists, curated A&E feeds, plain-text logs, steadier New York schedules, and URL/W3U parsing fixes. |
| 2026-10-01 | PR #7 | Tried a single master list with country sections; subsequent taxonomy and country-playlist changes define the current output format. |
| 2026-10-02 | PR #8 | Deep HLS/DASH checks, EPG checks, quarantining, safe dead-link pruning, priority-channel hunting, and stable-link ranking. |
| 2026-10-03 | PRs #10–11 | Guide/workflow integration, live deep audit, and curated Lancaster/Harrisburg-area local channel source. |
| 2026-10-04 | PRs #12, #14 | Merged and country XMLTV guides; canonical categories and backup groups; quick repair/replacement path; NFL Network/RedZone targets. |
| 2026-10-05 | PR #15 | Reconciled branch conflicts into one taxonomy/order; strict verification, safer in-place resorting, guide-header limits, and honest EPG coverage. |
| 2026-10-07 | PRs #16–18 | Generated category shelf; URL deduplication and workflow branch isolation; fixed padded IDs, malformed `+https` URLs, placeholder EPG programmes, orphan guides, and stale shelf files. |
| 2026-10-10 | PR #19 | Added the biweekly archive/deep-clean workflow: check archived/source playlists, rebuild guides and category shelf, re-hunt priority channels, rotate logs, compact quarantine, prune orphans, then verify strictly. |
| 2026-10-11 | app/ | First Android TV app (v1.0.0 beta): bundled USA channel list and guide, D-pad first Compose UI, Media3 playback, GitHub Actions APK build. |

PRs #9 and #13 were superseded/closed rather than discarded: merged-guide work was reconciled into #11/#12, and the taxonomy work from #13 was reconciled with #14 by #15.

## Link quality and safe pruning

- **Keep:** streams that answer and produce playable media; preserve their URLs during re-sorting.
- **Remove:** only confirmed offline or invalid URLs, including links that answer with HTML/empty content or an HLS playlist with no playable media. A repeated-URL duplicate is collapsed to one correctly named entry, not treated as another stream.
- **Recheck, don't guess:** transient network failures and geo/auth restrictions are not equivalent to dead streams. Quarantine and retry help catch persistent failures without losing a stream that works elsewhere or recovers.
- **Protect the file:** `--min-working-ratio` and `--max-remove-ratio` prevent bad network days or unexpectedly large removals from replacing a known-good playlist. Backup promotion is checked before replacement.
- **Current health reports:** [scraper status](playlists/STATUS.md) · [deep link check](playlists/checks/LINK-CHECK.md) · [strict playlist verification](playlists/checks/VERIFY.md) · [guide build](playlists/checks/EPG-BUILD.md).

## Access and limitations

GitHub currently reports this repository as **private**. Its `raw.githubusercontent.com` playlist and guide links cannot be consumed by unauthenticated IPTV players. This change intentionally does not alter repository visibility or sharing; an owner-approved public delivery endpoint is required before using those links in a player. Also, “confirmed working” is a time- and location-specific test, and the 4,369 unverified baseline candidates must not be conflated with confirmed-dead feeds.

The local Git history in this checkout covers 2026-09-27 through 2026-10-10 (151 commits); the Google Doc contains the full available run-history backfill. Some verbose per-URL text logs have been rotated by the repository's cleanup policy, so the append-only JSONL and Git snapshots are the durable audit sources.
