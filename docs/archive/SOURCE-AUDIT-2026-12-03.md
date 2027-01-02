# Source audit — 2026-12-03: WGAL and BTN

Follow-up to the [2026-12-01 source audit](SOURCE-AUDIT-2026-12-01.md), focused on whether a durable, authorized public feed is available for WGAL or Big Ten Network (BTN). This pass checked the configured sources, retained playlist snapshots, current public listings, and official service guidance. It did not fetch media segments or hold a stream open; an HLS manifest/segment check is treated only as point-in-time reachability, not as proof of live content or sustained playback.

## WGAL — Tubi is a lead, not a verified static feed

The configured local source remains the Hearst/Uplynk (CloudFront) station feed plus a Local Now backup in [`playlists/sources/local-channels.m3u`](../playlists/sources/local-channels.m3u). Its source notes distinguish the two: Local Now can schedule recent newscasts between live hours, so it is an availability backup, not proof of a continuous live simulcast. WGAL's [official Nowcast page](https://www.wgal.com/nowcast) says viewers can watch live when News 8 is on the air; between live broadcasts, the most recent newscast is on demand.

Tubi's [official WGAL Very Lancaster 8 listing](https://tubitv.com/live/603917) is present and search-visible as a Live TV channel with a guide. That confirms a Tubi channel listing, but the page/player did not expose a usable stream in this audit, and the listing alone does not show whether the current program is a live WGAL newscast, a scheduled repeat, or other Very Local programming.

A prior public playlist snapshot, [`playlists/checks/audit-2026-11-30/sources/tubi-live.m3u`](../playlists/checks/audit-2026-11-30/sources/tubi-live.m3u), contained a `WGAL Very Lancaster 8` entry (`tvg-id=603917`) with a Tubi-hosted manifest. The current cached Tubi source, [`playlists/sources/tubi-live.m3u`](../playlists/sources/tubi-live.m3u), and the current output from the public [playlist generator](https://github.com/BuddyChewChew/app-m3u-generator/blob/main/playlists/tubi_all.m3u) no longer contain that entry. The old line came from a third-party playlist, not an official Tubi M3U export; no current, durable Tubi manifest was independently verified.

Historical probes recorded in [issue #154](https://github.com/cgyegcvcecvoc/PremiumTV/issues/154) found the Local Now master returned HTTP 200 with three HLS variants in three attempts, while the CloudFront/Uplynk primary returned 504 in a final check. Those are intermittent manifest responses, not evidence of sustained viewing. **Decision:** retain the existing two configured endpoints, do not add the old Tubi manifest, and correct the README to name the configured Hearst/Uplynk and Local Now feeds and describe the backup's replay behavior.

## BTN — one short probe does not establish durability

The current priority playlist and the matching BTN entries in `aria-plus`, `doms9`, and `iptv-org` all resolve to the same raw-IP URL; they are not independent backups. The Dec. 3 channel-hunt run [`20261203T071846Z-3554`](../playlists/checks/channel-hunt.json) reported one BTN candidate and one passing probe: HLS variant plus a 65,536-byte media-segment response in 0.168 seconds. This confirms only that the URL answered at that moment. It does not establish that the segment was live programming, that playback lasts beyond the roughly ten minutes already noted in [`sources.json`](../sources.json), or that the raw-IP source is authorized; no sustained test was attempted on that unattributed URL.

BTN's [official streaming FAQ](https://btn.com/btn-faq/) describes the linear network simulcast through FOX Sports for BTN subscribers and distinguishes B1G+ as coverage of non-televised events. FOX's [FOX One FAQ](https://www.foxsports.com/fox-sports-fox-one-faqs) lists BTN among FOX One's live channels and documents TV-provider sign-in or direct subscription. These are licensed viewing paths, not open static M3U feeds.

**Decision:** no alternate public, authorized BTN manifest was verified, so none was added. Keep the existing entry marked unstable; do not treat the daily segment probe as an extended-playback test.

## Repository changes

- Updated the README's local-channel table and source inventory to match the four stations and provider endpoints actually configured, removed the stale WJAC entry, and clarified the Local Now backup's replay behavior.
- No playlist/source URL changed. The audit itself made no version bump; the README correction it produced ships with 1.1.35, the release whose notes name it.
