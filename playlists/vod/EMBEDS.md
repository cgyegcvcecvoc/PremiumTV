# HTML embeds — live-TV backup channels (VOD shelf: removed)

> **The Movies & Shows shelf was removed from the web player in an earlier
> version.** Its leftovers — `scripts/vod_shelf.py`, `scripts/vod_catalog.py`
> and `playlists/vod/embed-sources.json` — are reference only: they document
> how the old shelf wired its iframes and must not be used to revive a VOD
> shelf. This file now carries the rule that is actually in force, plus the
> iframe machinery both the old shelf and the current channels share.

## The rule

**Embeds are allowed for live-TV backup channels**: a channel that has no
working direct stream, or a fallback that sits beside one. The iframe rules
are unchanged — HTTPS `<iframe src="…">` only, a fresh frame built by the
player (never provider-supplied markup, `srcdoc`, handlers or wrapper
elements), and only providers you have checked. The commercial film-mirror
exclusion below still applies to **film catalogues**:

This repository does **not** ship embeds from commercial streaming mirrors in
a film catalogue. `lookmovie2.to` and similar mirrors host copyrighted films
without licences, their embed URLs are unstable by design (they rotate per
host and per session), and they routinely serve pop-under and redirect scripts
inside the iframe. Wiring one into a published catalogue would put that
directly in front of every viewer, on every platform, with no way to know when
it switched. A live-channel embed page is a different object: it is one
checked page for one channel, recorded with its probe result in
`docs/SOURCE-HUNT-2026-12-23-livelive24.md`, and the hook below exists so a
provider can be added deliberately, per channel, by someone who has checked
it.

## Live-TV backup channels

A channel with no direct stream — or with one that keeps failing — gets an
iframe fallback in `playlists/embed-channels.json`:

| Field | What it is |
|---|---|
| `id` | stable id (the provider page's own id, e.g. `NFLREDZONE`) |
| `name`, `group`, `logo` | grid identity; used only when the row is standalone |
| `embed` | `https://…` — the provider page the player frames |
| `embed_kind` | `iframe` |
| `provider` | label shown in the player, e.g. `livelive24` |
| `backup_for` | the direct-stream channel this backs up, or `null` (standalone: no direct stream exists at all) |

How the pieces fit:

- **The scraper never reads this file.** `scripts/scraper.py` handles streams
  only; embed pages carry no m3u8 to verify.
- **`web/tools/build.py` merges it into the web library**: entries with
  `backup_for` attach their fields to that channel's row (so the player can
  fall back), and a `null` entry becomes its own grid row with the embed page
  as its url (NFL RedZone — zero published feeds).
- **`scripts/build_site_data.py` carries it in the site payload**
  (`payload.embed_channels`, with `backs_up` resolved against the published
  lineup), so the download page sees it next to the channel it backs up.
- **Android skips embed channels, exactly as it skipped the VOD shelf**:
  ExoPlayer cannot render an iframe. `android/tools/build_bundle.py` never
  reads the file, and a channel with a direct stream keeps playing it there.
- **`scripts/link_check.py` checks an embed by fetching the page** — HTTP
  200, the page contains a player/iframe, and no `X-Frame-Options` or
  `frame-ancestors` restriction — not by probing an m3u8. The report gives
  embeds their own statuses (`embed-working`, `embed-offline`,
  `embed-unreachable`, `embed-blocked`).
- **`scripts/report_intake.py` treats embed channels like stream channels**:
  a report on an embed URL goes through the same check → label → close loop.

## What the players do with an embed

- **A direct stream always goes first.** When the channel also has a url, the
  player walks the servers (and the relay) as usual and mounts the iframe only
  after every direct server fails — or immediately, when the channel has no
  direct stream at all (its url *is* the embed page).
- The iframe replaces the `<video>` element inside the same player stage, so
  the docked/expanded/full-screen layouts are unchanged.
- While the iframe owns the stage the seek bar, back/forward, audio-track,
  PiP and AirPlay controls are hidden: they drive a `<video>` element that is
  not in use. A backup channel whose direct stream is playing keeps every
  control.
- Resume is never recorded for embed playback — the page cannot read the
  playback position out of a cross-origin iframe, and inventing one would
  leave a wrong "Resume at 42:10" badge on the card. Direct-stream playback
  still records a position.
- "Open original ↗" points at whatever is on screen: the provider's player
  page while the iframe is up, the stream itself while the video plays.

## Content-Security-Policy

An embed is only as reachable as the page's CSP allows. The web
(`web/src/index.html`) and macOS (`macos/app/src/renderer/index.html`)
pages permit HTTPS iframes:

```
frame-src 'self' https:
```

`https:` is deliberately broad: a live backup can come from any checked
provider, and a fixed allow-list would mean a code change for every new
source. It still blocks `javascript:`, `data:` and plain-HTTP frames, and
`object-src 'none'`, `base-uri 'none'` and `form-action 'none'` are
unchanged. This rule is verified, not widened, by the embed work.

## Adding another embed provider

For a live channel: probe the page yourself (status, iframe present, no frame
denial — the exact checks `link_check.py` runs), then add the record to
`playlists/embed-channels.json` with `backup_for` naming the direct channel
it backs up (`null` when there is no direct stream), and rebuild:

```sh
python3 scripts/build_site_data.py       # payload.embed_channels
cd web && python3 tools/build.py         # data/channels.json
```

The old shelf's `playlists/vod/embed-sources.json` hook (`kind: "iframe"`
with `url`, or `kind: "html"` with an HTTPS `<iframe src>`, `primary: true`
to go first) remains documented in git history only — it belongs to the
removed VOD shelf and is not part of this flow.
