# NFL status — 2026-12-23

Verdicts for the NFL channels the 2026-12-23 order asked about: is each one
**actively working right now**, with the URL, or not. Probes ran on a GitHub
Actions runner at **2026-12-23 ~16:34–16:37 UTC** (the agent sandbox cannot
reach stream hosts directly): the two published feeds through
`scripts/link_check.py`'s deep check (HLS variant + real media segment), the
RedZone hunt through `scripts/channel_hunt.py --report-only`, and the embed
pages through plain HTTP as recorded in
`docs/SOURCE-HUNT-2026-12-23-livelive24.md`.

## NFL Network — actively working (both published feeds)

Both feeds published in `playlists/sources/priority-channels.m3u` were
re-probed end to end and **both played**:

| Feed | Status | Evidence |
|---|---|---|
| `http://23.237.104.27:8080/USA_NFL_NETWORK/index.m3u8` | **working** | HTTP 200, HLS master → variant `tracks-v1a1/mono.m3u8` (5,700 kbps), first segment downloaded and validated (65,536 bytes) |
| `http://saveukraine.only4.tv/7927/video.m3u8?token=saveUkrain&checkedby:alliptvlinks.com` | **working** | HTTP 200, HLS variant (210 kbps) resolving through `err-ru.sulfat.li` → segment validated (65,536 bytes) |

**Verdict: NFL Network is actively working** — both of its published feeds
play right now. Caveat on the second feed: it is low bitrate (210 kbps) and
its variant resolves to a `…/vod/…` path on a different host than the
playlist URL; it answers today but is the weaker of the two.

## NFL RedZone — not working as a direct stream

- **Published feeds: 0.** Confirmed again today: no `NFL RedZone` /
  `NFLREDZONE` entry in `playlists/PremiumTV.m3u` or
  `playlists/PremiumTV_all.m3u` (the 2026-12-21 hunt's finding still holds).
- **Hunt run:** `scripts/channel_hunt.py --channel NFLREDZONE
  --channel skysportsaction --report-only` on 2026-12-23 — **0 candidates
  found** for NFL RedZone (no match in the local corpus, none in the
  configured upstream indexes; GitHub code search for `"NFL RedZone"`
  returned HTTP 429 both attempts this run, so that leg was rate-limited, not
  empty by design). Report: `playlists/checks/CHANNEL-HUNT.md`.
- **Embed page:** `https://livelive24.com/live24tv.html?id=NFLREDZONE`
  returns 200 and is frameable (no `X-Frame-Options`, no `frame-ancestors`),
  with its player resolved to `https://wideiptv.top/player/NFLREDZONE`.

**Verdict: NFL RedZone is not actively working as a direct stream** — there
is no published feed and today's hunt verified none. The frameable embed page
is the only thing that plays today, and it is recorded in
`playlists/embed-candidates.json` as the basis for an embed-only backup
channel (no `backup_for` — there is no direct stream to back up).

## Sky Sports Action (`skysportsaction`) — not configured, not published

- **Not a configured hunt target:** `sources.json → priority_channels.targets`
  has no Sky Sports Action entry, so `--channel skysportsaction` filtered to
  no target and the hunt ran only NFL RedZone. (The two ids the order named
  were passed in the same command; only `NFLREDZONE` matched a target.)
- **Published feeds: 0** in `playlists/PremiumTV.m3u`. The pool
  (`playlists/PremiumTV_all.m3u`) does carry unpublished candidates —
  `http://stream.bottledesk.net/p/AQNASgYGemc/index.m3u8` (Sky Sports Action),
  `http://200.115.120.1:8000/play/ca82266/index.m3u8`, and a
  `SkySportsNFL.uk@SD` stmify feed with a Referer/UA pair — none verified in
  this pass because the channel is not a hunt target.
- **Embed page:** `id=skysportsaction` loads and is frameable; note the
  catalogue uses this one id for both `"Sky Sports NFL"` and
  `"Sky Sports Action"` (see the livelive24 doc's mislabel section).

**Verdict: Sky Sports Action is not actively working in the published
playlist** — no published feed, no hunt configured. If it is wanted, the
first step is adding it to `priority_channels.targets`; the pool already
holds candidates to verify.

## Summary

| Channel | Actively working? | Where |
|---|---|---|
| NFL Network | **Yes** — both published feeds play | `priority-channels.m3u` (URLs above) |
| NFL RedZone | **No** direct stream; frameable embed page only | embed: `live24tv.html?id=NFLREDZONE` |
| Sky Sports Action | **No** published feed; pool candidates unverified | not a configured target |
