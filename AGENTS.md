# Agent guide — PremiumTV

## “New version” means the whole release

When the user says **“new version”**, do the complete release workflow in
[`docs/RELEASING.md`](docs/RELEASING.md): work out the number and the feature
name, bump `VERSION`, write short release notes and a short changelog entry,
push, publish, and verify the installers attached. Do not ask what version
number to use and do not invent a fourth part.

The naming system (1.1.12+) is two derived names, never invented ones:

```bash
python scripts/new_version.py --next        # 1.1.12 -> 1.1.13, versionCode, the known themes
python scripts/new_version.py --feature local-channels   # standard name + notes
```

- **Number:** always the next patch (`1.1.12` → `1.1.13`); a minor bump is a
  recorded decision, not a default.
- **Release name:** `PremiumTV <version> — <feature name>`, where the feature
  name is the one-to-five-word theme of the change (the phrase the changelog
  entry opens with). A follow-up to a release reuses that release's name.
- **Tag:** `v<version>`. **Release notes:** one heading, one build-target line,
  at most five notes, each under 110 characters — enforced by
  `python scripts/new_version.py --check-notes <version>`.

“New version” alone authorises the bump, the notes, the commit, the publish and
the support-notice move; nothing has to be spelled out for an agent.

## Local channels (1.1.7+, market-aware from 1.1.11)

Local stations are data, not hard-coded UI. `scripts/build_local_channels.py`
reads `playlists/live/USA.m3u` plus the reference tables in
`data/local-markets/` (callsign → market, market → city/position, ZIP prefix →
state/point, place → position; sources and licences are in that folder's
README) and writes `playlists/local-channels.json`: markets with their stations,
a ZIP prefix table, state and city lists, and a country list. The Android
(`data/LocalChannels.kt`) and macOS (`renderer/local-channels.js`) apps resolve a
location fix, a ZIP code, a state, a city or a country against that document;
the answer is stored on the device only. Regenerate it after a scrape and check
it:

```bash
python scripts/build_local_channels.py
python scripts/build_local_channels.py --check
```

## Categories

`scripts/categorize.py` is the one taxonomy. A+E Networks is one brand group: its
flagship channels (A&E, History, Lifetime, LMN, FYI, VICE, Crime + Investigation)
and its FAST channels (Crime 360, Cold Case Files, The First 48, Storage Wars,
Hoarders, 60 Days In, Home.Made.Nation) all belong on the A&E Networks shelf, with
`AE_EXCEPTIONS` keeping documentaries that merely use a brand word (History Hit,
True History) in Documentary. After changing classification rules, rebuild the
published playlists and shelf:

```bash
python scripts/rebuild_playlists.py
# If you also rebuild playlists/live/USA.m3u, regenerate its legacy copy with
# `python scripts/legacy_sunset.py apply`. Do not run rebuild_playlists.py on
# playlists/countries/USA.m3u: legacy_sunset.py generates that file, and a
# rebuild rewrites its header so it no longer matches the live feed byte for
# byte (tests/test_legacy_sunset.py).
python scripts/build_categories.py
python scripts/build_site_data.py
python scripts/build_site_data.py --check
python -m unittest tests.test_categorize
```

## Channel reports

The player's **Report problem** button posts to `report/worker.js` (deployed at
`https://premiumtv-reports-ceecjc.freebuff.site`), which files the GitHub issue
for the viewer. When the optional `GITHUB_TOKEN` Sites secret is set it files
the issue directly; otherwise it queues the report in its D1 binding `DB`, and
`scripts/report_queue.py` (the filing job in `.github/workflows/channel-reports.yml`,
every ten minutes on the default branch) creates the same labelled issue with
the workflow's built-in token. The worker and the filer fingerprint channel + feed
host/path, so rotating tokens never open a second issue, and a closed report
suppresses a new one for 30 days. `scripts/report_intake.py`
(`.github/workflows/channel-reports.yml`) is the reader: it deep-probes the
published feeds, closes the issue with `verified-working` when one plays, and
labels `needs-source` otherwise. Never move a token into a client, a playlist,
a release note or this repository. Tests: `node --test report/test/report.test.js`,
`python -m unittest tests.test_report_queue` and
`python -m unittest tests.test_report_intake`.

## iOS app (iPhone and iPad)

`ios/` is a native SwiftUI client for the same playlist and guide (iOS 17+,
AVPlayer/AVKit, no third-party packages, bundle `com.premiumtv.app`). Two of its
files are generated, never edited by hand:

```bash
python3 ios/tools/build_project.py --write          # xcodeproj + the ATS block
python3 ios/tools/build_project.py --check          # what ios-build.yml runs
python3 ios/tools/build_project.py --check-project  # the project only (tests)
```

`ios/PremiumTV.xcodeproj/project.pbxproj` is derived from the Swift files that
exist, so a new screen is in the target the moment the generator runs; `--check`
fails when a file is missing from it. The `NSExceptionDomains` block in
`ios/PremiumTV/Resources/Info.plist` is derived from the published playlists
(`categories/USA.m3u`, `playlists/live/USA.m3u`, `playlists/local-channels.json`):
it holds one exception per host those files reach over `http://` and nothing
else. `NSAllowsArbitraryLoads` is absent on purpose and the generator refuses to
write the plist if it appears. `scrape.yml` and `quick-update.yml` regenerate and
`--check` it before they commit, so a published host reaches the app on the same
run that publishes it; `ios-build.yml` enforces the same check on a pull request
that edits a playlist.

The version comes from `VERSION` through the generator (`MARKETING_VERSION`).
The build is a simulator build with `CODE_SIGNING_ALLOWED = NO`: it needs no
certificate, profile or secret, and none may be added to this repository. The
parser ports must stay in step with their Kotlin originals —
`M3uParser.kt`, `XmlTvParser.kt`, `LocalChannels.kt`, `LiveEvents.kt`,
`CategoryOrder.kt` and `ChannelReport.kt` — and `tests/test_ios_app.py` holds
the report-body parity check.

## Checks

- Python: `python -m unittest discover -s tests`
- macOS logic: `cd macos/app && node --test test/*.test.js` (after `npm ci`)
- Web player: `cd web && npm test` (then `npm run build`)
- Relay: `node --test relay/test/relay.test.js` (stdlib only, no `npm install`)
- Version drift: `python scripts/version_sync.py --check`
- iOS project/ATS drift: `python3 ios/tools/build_project.py --check`
  (part of `tests/test_ios_app.py`)
- Generated data must match its generator. `playlists/local-channels.json`
  comes from `scripts/build_local_channels.py`, and `docs/data/site.*` from
  `scripts/build_site_data.py --check`. Both are regenerated by the data
  workflows before they commit; a stale copy fails the *next* scheduled run,
  not the one that broke it, which is how the 2026-11-16 scrapes wedged.
- The "Workers Builds: premiumtv1" check is a Cloudflare app, not repository CI.
  It is green on main and red on non-main branches, so ignore it there and do
  not chase it.
- The Android app needs the Android SDK/Gradle; do not claim a Kotlin build
  passed if it was not run.

## Browser playback

The web client plays what a browser can read. When a feed is blocked by policy
rather than by the provider (plain HTTP on a secure page, a required
`Referer`/`Origin`/`User-Agent`, a missing CORS header) the optional
[`relay/`](relay/README.md) service can carry it — but only for URLs in the
published playlist, and it ships disabled. Never widen `isRelayable()` or the
allowlist to make a demo work.
