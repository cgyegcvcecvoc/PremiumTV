# Queued for 1.2.x

This file holds release-note material that has **no official app version**. A
1.2 release takes its number and its release name from the naming system when it
is cut (`python scripts/new_version.py --next`); neither is assigned here on
purpose. Do not invent a name for the material below before then.

## What 1.1.25 actually is

Verified against GitHub on 2026-12-02:

- `v1.1.25` is a **pre-release**. Its only assets are `BUILD-SOURCE-android.txt`,
  `BUILD-SOURCE-linux.txt`, `BUILD-SOURCE-macos.txt`, `SHA256SUMS-android.txt`,
  `SHA256SUMS-linux.txt` and `SHA256SUMS-macos.txt`.
- It carries **no APK and no Mac installer** (no `.dmg`, no `.pkg`), so it was
  never an installable Android or macOS build.
- Its page is titled *PremiumTV 1.1.25 — Spotify on every screen* and originally
  described a Spotify preview that this repository does not contain; the page
  now carries a correction pointing at this plan.

There is therefore no official 1.1.25 app version: no release notes file, no
Android `versionCode 101250000` build and no macOS `1.1.25` build. The download
page and the in-app updater skip the pre-release, and `release-notes-1.1.25.md`
was removed so nothing in this tree can claim one.

## Movies & Shows tab retirement

The text that used to be filed under 1.1.25, waiting for the 1.2 line:

- The Movies & Shows tab is removed from the web player, macOS and Android.
- Four sections remain: Channels, Live Events, TV guide and Settings.
- The on-demand catalogue stays bundled and unused; surfacing it again needs a
  view, not a data rebuild.

The removal itself is already in the tree (no current client renders the tab).
What waits here is the **release note**, which will be published with the first
1.2 release under that release's derived name.
