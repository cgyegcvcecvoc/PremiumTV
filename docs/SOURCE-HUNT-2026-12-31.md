# Source hunt — 2026-12-31 (FMHY live-TV/sports pass)

Date: 2026-12-31 (UTC). Branch: `freebuff/c508cb1c12069f8705b67c8e`. Version: `1.1.51`.

This pass audits the live-TV and live-sports entries in FMHY's
[`docs/video.md`](https://github.com/fmhy/edit/blob/main/docs/video.md) plus the
related FMHY entries named in the request (MyAsianTV, PenguPlay,
SPELUNKR/BackWhenTV, TiviMate/OwnTV, and the DaddyLiveHD hub `dlstreams.pk`).
Every audited entry gets one verdict in this document. Reachable entries were
added to `playlists/embed-candidates.json` with `"status": "candidate"`; no
candidate entered a playlist, because no direct stream URL was confirmed for
the candidate pages. Confirmed direct/embed providers were wired as optional
`url_env` sources in `sources.json` and `.github/workflows/scrape.yml`.

## Source and method

- **FMHY source:** `https://raw.githubusercontent.com/fmhy/edit/main/docs/video.md`,
  commit `100259d9d1772ee557483011f3dba645b262b882` dated `2026-12-31T06:42:02Z`.
  Sections read: Live TV (lines 504–537, 32 entries) and Live Sports (lines
  541–603, 57 entries). Total 89 entries; Pluto is skipped because `pluto-us`
  is already in `sources.json`.
- **Probe:** `curl -L` with a desktop browser user agent, 15 s timeout, from the
  sandbox on 2026-12-31 between 19:44 and 20:15 UTC. For each URL the probe
  recorded the HTTP status, final URL, `X-Frame-Options`, CSP `frame-ancestors`
  and `cf-mitigated`. Whole-page probes never bypass a challenge and never use
  a login.
- **Verdicts:**
  - `live` — the host answers with a stream, player, catalogue or app page.
    A host that answers with a Cloudflare challenge (HTTP 403,
    `cf-mitigated: challenge`) is counted as live because the host answers, but
    the note says the player was not content-verified by curl and no direct URL
    was confirmed.
  - `dead` — every probed mirror failed (no answer, timeout, DNS error or
    origin 5xx).
  - `guide-only` — the host answers but serves only listings, schedule/guide
    pages, player software, addons or resource posts; it has no own streams or
    playlist.
- **Skip rule:** entries already in `sources.json` are skipped. Only Pluto
  (`pluto-us`) matched. EasyWebTV is a reference check, not a source, so it is
  kept in the tables below.
- **Counts:** 89 FMHY entries probed. Excluding Pluto, the 88 verdict rows below
  are **80 live**, **6 guide-only** and **2 dead**. The named entries table has
  23 rows (Pluto skipped) plus the `dlstreams.pk` hub row.

## Named entries in this pass

| Entry | URL | Category | Verdict | Note |
|---|---|---|---|---|
| DaddyLive TV | https://thedaddy.li/ · https://daddylive.pk/ | TV / Sports | live | `thedaddy.li` 301 to `dlstreams.pk` (DaddyLiveHD hub, 200); `daddylive.pk` 200 mirror directory; 901 24/7 channels; frameable player pages; no static M3U found. |
| NTV | https://ntv.st/ · https://ntvstream.top/ · https://ntvx.link/ | TV / Sports / Aggregator | live | `ntv.st` and `ntvstream.top` land on `/matches/raptor` (200); catalogue API `/api/get-matches`; `ntvx.link` backup-domain index (200); no static M3U or direct embed URL confirmed. |
| TitanTV | https://titantv.com/ | Live TV Listings / TV Schedule | guide-only | 200 listings/schedule page; no streams or playlist. |
| Famelack | https://famelack.com/ | TV / Sports / Globe Style | live | 200; data API `data.famelack.com/v2/tv/categories/all.json` lists channels with HLS stream URLs; no static M3U or embed page confirmed. |
| EasyWebTV / IPTV Web | https://zhangboheng.github.io/Easy-Web-TV-M3u8/routes/tv.html · https://iptv-web.app/ | TV / Sports | live | Both 200; EasyWebTV (already a reference check) loads the configured `iptv-org` index; IPTV Web is frame-denied (XFO DENY); no new feed. |
| kool.to / huhu.to / vavoo.to / oha.to | https://kool.ws/ · https://huhu.to/ · https://vavoo.to/ · https://oha.to/ | TV / Sports / European | live | All 200 (`vavoo.to` redirects to `geil.to`); same Vuma TV web app; no static M3U or embed URL confirmed. |
| 1TUbe | https://www.1tube.org/live-tv | TV / Sports | live | 200; the live-tv page loads `iptv-org` `index.m3u` (already a configured source); no new feed. |
| Live24 | https://hesgoal.team/ · https://livelive24.st/ | TV / Sports | live | Both 200; confirmed M3U at `https://hesgoal.team/api/sports_data/all_sports.m3u8` (valid `#EXTM3U`, 10,252 bytes); wired as optional `live24-feed`. |
| TVNow | https://tvnow.st/ | TV / Sports | live | 200; `/api/channels` lists 175 channels with direct playback `.m3u8` URLs; no static playlist or embed page; frame-denied (XFO DENY). |
| Matchora | https://matchora.st/channels | TV / Sports | live | 200; 1,583 sports channels; embed `https://matchora.st/embed/channel/1004550` (TNT Sports 5) 200 with CSP `frame-ancestors *`; wired as optional `matchora-feed`. |
| OnDemand | https://ondemand.st/livetv · https://www.90minutes.pro/ | TV / Sports | live | Both 200; `/api/streams` returns per-event embed URLs but no raw m3u8; CSP restricts framing to provider domains; sample embed returned 403 on a direct re-probe. |
| FreeTVGarden | https://freetvgarden.com/ | TV / Sports | live | 200; reads the configured `iptv-org` `index.m3u`; no new feed. |
| TV Explorer | https://tvexplorer.live/ | TV / Sports | live | 200; Firebase-backed player over `iptv-org` data; XFO SAMEORIGIN; no M3U or embed URL confirmed. |
| Watched | https://watched.cx/live | TV / Sports | live | 200; signup required; XFO SAMEORIGIN plus CSP; no M3U or embed URL confirmed. |
| CXtv | https://www.cxtvlive.com/ | TV / Sports | live | HTTP 403 Cloudflare challenge (`cf-mitigated: challenge`; XFO SAMEORIGIN); host alive, player not content-verified by curl; no direct URL confirmed. |
| Rive | https://www.rivestream.app/iptv (and 3 mirrors) | TV / Sports | live | All four mirrors return Cloudflare challenge 403; host alive, player not content-verified; no static M3U or embed URL confirmed. |
| vipotv | https://vipotv.com/ | TV / Sports | live | HTTP 403 Cloudflare challenge; host alive, player not content-verified; no static M3U or embed URL confirmed. |
| PenguPlay | https://pengu.uk/ | TV / Sports / Addons | guide-only | `pengu.uk` 302 to `/web/index.html` (200), a Jellyfin web client; addon/portal page, no own stream or playlist. |
| SportOnTV | https://sportontv.stream/ | TV / Sports | live | 200; match schedule; Watch links open `new3/player.html?id=<shareId>` (JS player); no static M3U or direct embed URL confirmed. |
| SPELUNKR / BackWhenTV | https://spelunkr.tv/ · https://www.backwhentv.com/tv/ | TV / Sports / Classic TV | live | SPELUNKR 200 (Internet Archive synchronized streams; XFO SAMEORIGIN); BackWhenTV `/tv/` 200 says Web Player Retired and points to the RetroGuide player (200), root 200; no M3U. |
| MyAsianTV | https://myasiantv.com.bz/ | Movies / TV | live | 200; Asian drama/movie catalogue; not a live channel source; no live M3U or embed URL confirmed. |
| BINTV | https://www.bintv.app/ | Live Sports | guide-only | 200; describes itself as an independent sports listing directory with external destinations (links `tim-streams.com`); no own streams or M3U. |
| TiviMate / OwnTV | https://tivimate.com/ · https://github.com/ahXN00/OwnTV | Tools / IPTV Players | guide-only | Both 200; media players that take a user-supplied playlist; no streams or playlist of their own. |

### DaddyLiveHD hub (`dlstreams.pk`)

| Host | URL | Category | Verdict | Note |
|---|---|---|---|---|
| DaddyLiveHD hub | https://dlstreams.pk/ | TV / Sports hub | live | Named in the pass as the hub behind DaddyLive TV; 200; `thedaddy.li` redirects here, `daddylive.pk` mirrors it; 901 channels on `/24-7-channels.php`; `watch.php?id=51` (ABC USA) embeds `/player/stream-51.php` (200, 661 KB, no XFO/CSP, frameable); no static M3U found (common paths 404). |

## Confirmed direct/embed URLs and source wiring

| Provider | Confirmed URL | Kind | `sources.json` entry | Secret (`.github/workflows/scrape.yml`) | Result |
|---|---|---|---|---|---|
| Live24 | https://hesgoal.team/api/sports_data/all_sports.m3u8 | M3U playlist | `live24-feed` (`"optional": true`, `"url_env": "LIVE24_M3U_URL"`) | `LIVE24_M3U_URL` | Valid `#EXTM3U` (10,252 bytes) with per-stream Referer/User-Agent `#EXTVLCOPT` lines; the `livelive24.st` mirror path returns the same bytes. Stays `not_configured` until the secret holds an authorized direct playlist URL. |
| DaddyLiveHD | https://dlstreams.pk/player/stream-51.php | iframe player page | `daddylive-feed` (`"optional": true`, `"url_env": "DADDYLIVE_M3U_URL"`) | `DADDYLIVE_M3U_URL` | HTTP 200, no X-Frame-Options or CSP; recorded in `embed-candidates.json` as `ABC USA (DaddyLive)` with `"status": "candidate"`. No static M3U exists, so the secret awaits an authorized direct playlist URL. |
| Matchora | https://matchora.st/embed/channel/1004550 | iframe embed page | `matchora-feed` (`"optional": true`, `"url_env": "MATCHORA_M3U_URL"`) | `MATCHORA_M3U_URL` | HTTP 200, CSP `frame-ancestors *`; recorded in `embed-candidates.json` as `TNT Sports 5 (Matchora)` with `"status": "candidate"`. No static M3U exists, so the secret awaits an authorized direct playlist URL. |

All three entries use the same optional shape as `eja-tv-feed` (`type: m3u`,
`enabled: true`, `optional: true`, `url_env`) and carry no `url`; the scraper
reports them as `not_configured` until the matching repository secret is set.
No secret value is stored in the repository; no embed page is used as a source
URL, and `tests/test_embed_channels.py` keeps `livelive24` out of `sources.json`.

## Embed candidates added (all `"status": "candidate"`)

`playlists/embed-candidates.json` now has 29 records: the 7 livelive24 trial
records from 2026-12-23 plus 22 FMHY candidates marked `"status": "candidate"`.
Each new record has `channel_name`, `url`, `country`, `category`, `frameable`,
`status`, `provider`, `source` and `note`.

| Candidate | URL | Frameable | Note |
|---|---|---|---|
| ABC USA (DaddyLive) | https://dlstreams.pk/player/stream-51.php | true | Confirmed DaddyLiveHD player page (channel id 51); candidate only, no M3U. |
| NTV | https://ntv.st/ | true | Match catalogue and mirrors; no static M3U or embed URL confirmed. |
| Famelack | https://famelack.com/ | true | JSON data API lists channel HLS URLs; no static M3U or embed page. |
| IPTV Web | https://iptv-web.app/ | false | Directory; frame-denied; EasyWebTV uses the configured `iptv-org` index. |
| kool.to (Vuma TV) | https://kool.ws/ | true | Vuma TV web app; no static M3U or embed URL confirmed. |
| huhu.to (Vuma TV) | https://huhu.to/ | true | Same Vuma TV web app. |
| vavoo.to (Vuma TV) | https://vavoo.to/ | true | Redirects to `geil.to`; same Vuma TV web app. |
| oha.to (Vuma TV) | https://oha.to/ | true | Same Vuma TV web app. |
| 1TUbe | https://www.1tube.org/live-tv | true | Loads `iptv-org` `index.m3u`; no new feed. |
| Live24 | https://hesgoal.team/ | true | Confirmed M3U wired as `live24-feed`; page recorded as candidate. |
| TVNow | https://tvnow.st/ | false | 175 channels with HLS URLs in `/api/channels`; frame-denied; no M3U. |
| TNT Sports 5 (Matchora) | https://matchora.st/embed/channel/1004550 | true | Confirmed embed page with `frame-ancestors *`; no static M3U. |
| OnDemand | https://ondemand.st/livetv | false | Embed-only API; CSP restricts framing; sample embed returned 403. |
| FreeTVGarden | https://freetvgarden.com/ | true | Loads `iptv-org` `index.m3u`; no new feed. |
| TV Explorer | https://tvexplorer.live/ | false | Firebase player over `iptv-org`; SAMEORIGIN. |
| Watched | https://watched.cx/live | false | Signup required; SAMEORIGIN plus CSP. |
| CXtv | https://www.cxtvlive.com/ | false | Cloudflare challenge; player not content-verified. |
| Rive | https://www.rivestream.app/iptv | false | All four mirrors Cloudflare challenge; player not content-verified. |
| vipotv | https://vipotv.com/ | false | Cloudflare challenge; player not content-verified. |
| SportOnTV | https://sportontv.stream/ | true | Schedule; JS player pages `new3/player.html?id=<shareId>`; no direct URL confirmed. |
| SPELUNKR | https://spelunkr.tv/ | false | Internet Archive stream browser; SAMEORIGIN; no M3U. |
| MyAsianTV | https://myasiantv.com.bz/ | true | Drama/movie site, not a live channel source. |

Not added as candidates: TitanTV, PenguPlay, BINTV, TiviMate/OwnTV
(guide-only), Pluto (already a source), BackWhenTV (its web player is retired
and points to RetroGuide), and the dead entries below. BackWhenTV's root page
is reachable and is covered by the SPELUNKR candidate note; no separate record
was added because its player is retired.

## Dead entries

| Entry | URL | Category | Probe | Note |
|---|---|---|---|---|
| WatchSports | https://watchsports.to/ | Live Sports | HTTP 523 | Origin unreachable; no working mirror; marked dead, not added anywhere. |
| Cinevid (`cinevid.link`) | https://cinevid.link/ | Live Sports | no response/timeout | Probe returned `000`; the separate Live TV `Cinevid` entry at `cinevid.sbs/channels` answers 200 and is live. |

## Skipped (already in `sources.json`)

- **Pluto** — https://pluto.tv/live-tv — already `pluto-us` in `sources.json`.
  Not repeated in the candidate, source or verdict-row lists.

## Full FMHY Live TV + Live Sports verdict table

One row per FMHY entry from the commit above, excluding Pluto. For entries with
several mirrors all URLs are shown; a Cloudflare 403 is a live host with an
unverified player, as stated in the method.

| Entry | URL | Category | Verdict | Note |
|---|---|---|---|---|
| TVCL | https://www.tvchannellists.com/ | Live TV | guide-only | TV Channel Index. Probe: HTTP 403. Guide/listing/player only; no stream or playlist. |
| NTV | https://ntv.st/<br>https://ntvstream.top/ | Live TV | live | Sports / Aggregator. Probe: 200. |
| DaddyLive TV | https://thedaddy.li/<br>https://daddylive.pk/ | Live TV | live | Sports. Probe: 200. |
| Famelack | https://famelack.com/ | Live TV | live | Sports / Globe Style. Probe: 200. |
| EasyWebTV | https://zhangboheng.github.io/Easy-Web-TV-M3u8/routes/tv.html<br>https://iptv-web.app/ | Live TV | live | Sports. Probe: 200. |
| TitanTV | https://titantv.com/ | Live TV | guide-only | Live TV Listings / TV Schedule. Probe: 200. Guide/listing/player only; no stream or playlist. |
| kool.to | https://kool.ws/<br>https://huhu.to/<br>https://vavoo.to/<br>https://oha.to/ | Live TV | live | Sports / European. Probe: 200. |
| 1TUbe | https://www.1tube.org/live-tv | Live TV | live | Sports. Probe: 200. |
| isLiberty | https://isliberty.org/ | Live TV | live | FMHY Live TV entry. Probe: 200. |
| Live24 | https://hesgoal.team/<br>https://livelive24.st/ | Live TV | live | Sports. Probe: 200. |
| TVNow | https://tvnow.st/ | Live TV | live | Sports. Probe: 200. |
| Matchora | https://matchora.st/channels | Live TV | live | Sports. Probe: 200. |
| Xumo Play | https://play.xumo.com/networks | Live TV | live | FMHY Live TV entry. Probe: 200. |
| OnDemand | https://ondemand.st/livetv<br>https://www.90minutes.pro/ | Live TV | live | Sports. Probe: 200. |
| FreeTVGarden | https://freetvgarden.com/ | Live TV | live | Sports / Globe Style. Probe: 200. |
| TV Explorer | https://tvexplorer.live/ | Live TV | live | Sports. Probe: 200. |
| Cinevid | https://cinevid.sbs/channels | Live TV | live | FMHY Live TV entry. Probe: 200. |
| Watched | https://watched.cx/live | Live TV | live | Sports / Signup Required. Probe: 200. |
| CXtv | https://www.cxtvlive.com/ | Live TV | live | Sports. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| WatchTVs | https://watchtvs.live/ | Live TV | live | FMHY Live TV entry. Probe: 200. |
| Rive | https://www.rivestream.app/iptv<br>https://rivestream.st/iptv<br>https://rivestream.pro/iptv<br>https://rivestream.cz/iptv | Live TV | live | Sports. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| Global Free TV | https://www.globalfreetv.com/ | Live TV | live | FMHY Live TV entry. Probe: 200. |
| vipotv | https://vipotv.com/ | Live TV | live | Sports. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| SquidTV | https://www.squidtv.net/ | Live TV | live | FMHY Live TV entry. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| TVAtlas | https://tvatlas.app/ | Live TV | live | FMHY Live TV entry. Probe: 200. |
| AwardStreams | https://awardstreams.pages.dev/ | Live TV | live | Live Award Shows. Probe: 200. |
| Puffer | https://puffer.stanford.edu/ | Live TV | live | San Fran TV / Requires Sign-Up. Probe: 200. |
| TV.Jest | https://tv.jest.one/<br>https://worldnews24.tv/ | Live TV | live | News. Probe: 200. |
| election.run | https://election.run/ | Live TV | live | Multi-Stream Election Streams / News. Probe: 200. |
| SHOWROOM | https://showroom-live.com/ | Live TV | live | Live Performance Broadcasts. Probe: 200. |
| Koryo TV | https://koryo.tv/<br>https://kcnawatch.us/korea-central-tv-livestream | Live TV | live | North Korean Live TV. Probe: 200. |
| Sports Calendars / Resources | https://www.reddit.com/r/FREEMEDIAHECKYEAH/wiki/misc#wiki_.25BA_sports | Live Sports | guide-only | FMHY guide/listing entry. Probe: HTTP 403. Guide/listing/player only; no stream or playlist. |
| TimStreams | https://tim-streams.com/<br>https://timstreams.co.rw/ | Live Sports | live | Live Events. Probe: 200. |
| StreamCorner | https://strmcrnr.st/<br>https://streamcorner.foo/<br>https://streamcorner.cloud/<br>https://beacons.ai/streamcorner<br>http://discord.gg/vV6rRFtWhW | Live Sports | live | FMHY Live Sports entry. Probe: 403 Cloudflare challenge; 200; HTTP 403. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| StreamFree | https://strmfree.pk/<br>https://strmfree.st/<br>https://streamfree.top/<br>https://strmfree.link/<br>https://discord.gg/XkkAQ2PEDz | Live Sports | live | FMHY Live Sports entry. Probe: 200; no response/timeout. |
| PPV.ST | https://ppv.st/<br>https://ppv.tj<br>https://ppv.rw/<br>https://ppv.ms/<br>https://ppv.bi/<br>https://ppvs.pk/<br>https://ppv.ug/ | Live Sports | live | Live Events. Probe: 200. |
| SportsBite | https://sportsbite.org/<br>https://sportsbite.org/<br>https://t.me/+Zo7CoigxqRczMjRk<br>https://discord.gg/Qg7uRXWAhU | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| AuraSports | https://aurasports.live/<br>https://aurasports.xyz/<br>https://aurasports.biz/<br>https://discord.gg/NPuBAJZy7Y | Live Sports | live | FMHY Live Sports entry. Probe: 200; 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| offside | https://offside.st/<br>https://beacons.ai/offsidemirror<br>https://discord.com/invite/pyw4vQNDXC | Live Sports | live | FMHY Live Sports entry. Probe: 200; HTTP 403. |
| sports4u | https://sports4u.st/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| DaddyLive | https://thedaddy.li/<br>https://daddylive.pk/<br>https://t.me/+8uBUT1-0B741NTll | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| StreamSports99 | https://streamsports99.is<br>https://streamsports99.website/<br>https://streamsports99.is/vpns<br>https://discord.gg/sUwU528aRn | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| OnDemand | https://ondemand.st/<br>https://www.90minutes.pro/ | Live Sports | live | Sports. Probe: 200. |
| PitSport | https://pitsport.st/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Matchora | https://matchora.st/<br>https://discord.gg/FSnRxxK733 | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| WatchSports | https://watchsports.su/ | Live Sports | dead | FMHY Live Sports entry (unreachable). Probe: HTTP 523. No working mirror answered; marked dead. |
| Full90 | https://full90.org/<br>https://t.me/full90org<br>https://discord.gg/nZAqgx85y | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| BINTV | https://www.bintv.app<br>https://discord.com/invite/fp3EQjFAJQ | Live Sports | guide-only | FMHY guide/listing entry. Probe: 200. Guide/listing/player only; no stream or playlist. |
| xyzstreams | https://xyzstreams.space/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Strumyk | https://strumyk.pk/<br>https://strims24.st/<br>https://strumyk.domains/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Reedstreams | https://reedstreams.pk/<br>https://reedstreams.st/ | Live Sports | live | Stream Aggregator. Probe: 200. |
| CMVTV | http://cmvhw.pages.dev/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| RoxieStreams | https://roxiestreams.su/<br>https://roxiestreams.info/<br>https://roxiestreams.biz/<br>https://roxiestreams.cc/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Futbol-X | https://www.futbol-x.xyz/<br>https://www.futbol-x.top/ | Live Sports | live | Live Events. Probe: 200. |
| NTV | https://ntv.cx/<br>https://ntvs.cx/<br>https://discord.gg/uY3ud5gcpW | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| LiveTV | https://livetv.sx/enx/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| ScoreZone TV | https://scorezonetv.cv/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Cinevid | https://cinevid.link/ | Live Sports | dead | FMHY Live Sports entry (unreachable). Probe: no response/timeout. No working mirror answered; marked dead. |
| StreamUltras | https://streamultrashq.com/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| DaddyLiveHD | https://daddylive.mov/<br>https://daddylive.app/<br>https://daddylive.li/<br>https://rentry.co/daddylivehd<br>https://t.me/addlist/khVpZrgJToIxNTJl<br>https://discord.gg/qc4jksxk7a | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Live24 | https://livelive24.st/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Sportsurge | https://v2.sportsurge.net/ | Live Sports | live | FMHY Live Sports entry. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| TotalSportek | https://totalsport-ek.st/<br>https://sportsurges.st/<br>https://discord.com/invite/mdEsarNMyF | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Tap4Sport | https://tap4sport.st/<br>http://tap4sport.link/ | Live Sports | live | FMHY Live Sports entry. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| GuruXsports | https://gurux.sportsguru.st/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Fantastic Soda | https://fantasticsoda.com/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| FSL | https://freestreams-live1k.pk/<br>https://discord.gg/eXXJzDPchU | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Streami | https://streamic.st/<br>https://rentry.co/Streami | Live Sports | live | FMHY Live Sports entry. Probe: no response/timeout; 200. |
| SportOnTV | https://sportontv.stream/<br>https://discord.gg/YhQPSSMps2<br>https://sotproxy.ext.io | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| FalconStreams | https://falconstreams.st/<br>https://discord.gg/FPgKwtXcYV | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| CricHD | https://crichd.es/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| TheTVApp | https://thetvapp.plus/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| F1 Live | https://flive.st/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Rerace | https://www.rerace.lol/sports/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| FCTV33 | https://www.fctv33go.casa/<br>https://t.me/madplay77_b | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| VIP Box Sports | https://vipleague.li/<br>https://olympiclive.me/<br>https://fbstream.st/<br>https://rentry.co/vipbox-mirrors | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| FawaNews | http://www.fawanews.sc/ | Live Sports | live | FMHY Live Sports entry. Probe: 200. |
| Baked.live | https://baked.live/ | Live Sports | live | MMA / Wrestling. Probe: 200. |
| Guide TV | https://guidetv.live/ | Live Sports | live | Football. Probe: 200. |
| NBAMonster | https://nbamonster.com/ | Live Sports | live | Basketball. Probe: 200. |
| OnHockey | https://onhockey.tv/ | Live Sports | live | Hockey. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| RacingLap | https://racinglap.net/ | Live Sports | live | Motorsports. Probe: 200. |
| OvertakeFans | https://overtakefans.com/ | Live Sports | live | Motorsports. Probe: 403 Cloudflare challenge. Host reachable behind Cloudflare; player unverified by curl; no direct URL. |
| FreeF1 | https://www.freef1.online/ | Live Sports | live | Motorsports. Probe: 200. |
| NontonGP | https://esp32.nontonx.com/ | Live Sports | live | Motorcycle Racing. Probe: 200. |
| r/rugbystreams | https://www.reddit.com/r/rugbystreams/ | Live Sports | guide-only | Rugby. Probe: HTTP 403. Guide/listing/player only; no stream or playlist. |
| Live Snooker Guide | https://redd.it/1ibz2yz | Live Sports | guide-only | Snooker. Probe: HTTP 403. Guide/listing/player only; no stream or playlist. |
| Tiz-Cycling | https://tiz-cycling.tv/ | Live Sports | live | Cycling. Probe: 200. |

## What changed in this pass

- Created `docs/SOURCE-HUNT-2026-12-31.md` (this file).
- `playlists/embed-candidates.json` — added 22 `"status": "candidate"` records.
- `sources.json` — added optional `live24-feed`, `daddylive-feed`,
  `matchora-feed` with `url_env` secrets; updated `updated_utc`.
- `.github/workflows/scrape.yml` — wired `LIVE24_M3U_URL`,
  `DADDYLIVE_M3U_URL`, `MATCHORA_M3U_URL`.
- `README.md`, `CHANGELOG.md`, `release-notes-1.1.51.md`, `VERSION` and build
  targets — release 1.1.51 (`FMHY live TV sources`), source docs updated.
- `playlists/logs/run-epg-build.txt` — appended the 2026-12-31 guide rebuild
  trigger line for `.github/workflows/epg-build.yml`.
- Scraper outputs, playlists rebuild, `playlists/STATUS.md` counts and site
  data — refreshed by the checks listed in the PR.

## What this does not claim

- No Cloudflare-challenged site (CXtv, Rive, vipotv, SquidTV and the
  Cloudflare-backed sports sites in the full table) was content-verified; a
  browser check is required before using it.
- No candidate page is imported into any playlist; candidate records are not
  read by the scraper.
- No secret value was added, so the three new optional sources stay
  `not_configured` until the repository owner sets an authorized direct
  playlist URL in Actions secrets.
- The local repository does not rewrite `EPG/*.xml`; the appended trigger line
  makes `.github/workflows/epg-build.yml` run the guide rebuild after push.
- FMHY entries outside the Live TV and Live Sports sections, except the
  related entries named in this pass, were not audited.
