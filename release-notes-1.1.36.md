# PremiumTV 1.1.36 — Live WGAL and source audit

Android `1.1.36` / versionCode `101360000` · macOS `1.1.36`.

- The source audit is now a script and a report: each source is measured by the feeds only it carries.
- WGAL 8 leads with its own unsigned live channel; the signed feed and Local Now stay as backups.
- Three measured sources join: Local Now, Vizio WatchFree+ and LG Channels, with the LG guide.
- The web player shares a channel link; opening it starts that channel after the library loads.
- Audit findings: aria and doms9-events are fully redundant and stay as backups, not coverage.
