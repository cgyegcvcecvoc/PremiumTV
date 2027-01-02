# Paced retry of unverified links

- **Run:** `20270101T163655Z-3101` — 6:23 AM recheck (catch-up +5h 13m)
- **Scope:** 11,073 unverified rows; 11,063 unique URLs after active quarantine.
- **Probed this slice:** 6,438; **evidence total:** 6,438 of 11,063; **not probed:** 4,625.
- **Complete:** no.
- **Probe:** link_check.verify_link deep=True (HLS variant and media segment); timeout=8s; retries=1; priority lanes jmp2.uk, epg.provider.plex.tv (paced, 12 workers each); other hosts 32 workers, 4 per host; slice caps jmp2.uk=1,200; prefix order plu, rok, stvp; no playlist writes.
- **Playlist action:** None. No playlist was changed and no unverified link was published.

## Plan

- Start with the priority hosts: `jmp2.uk`, `epg.provider.plex.tv`.
- Priority lanes start first; other hosts run in a separate pool so a paced lane cannot be starved by the shared queue.
- Pace each priority host with its own limiter: `epg.provider.plex.tv` 1 request(s) per 1.6s (1.6s per slot); `jmp2.uk` 5 request(s) per 10.6s (2.12s per slot).
- Deep-probe with `link_check.verify_link(..., deep=True)`; a 429, timeout, 403 or other inconclusive answer stays unverified.
- Never write a playlist or publish an unverified link. Published links that return offline are flagged only for a later deep-check patch.
- Cap expensive hosts and keep the unprobed remainder in the evidence file; run again with `--resume` to continue.
- Remaining plan: 4,625 `jmp2.uk` links need 4 more slice(s) at 1,200 probes each. The slot pacing alone is 2.7 hours; deep-fetch latency makes it longer.

## Outcomes

| Outcome | Links |
|---|---:|
| working | 2,182 |
| offline | 2,029 |
| blocked | 1,328 |
| unreachable | 883 |
| unsupported | 16 |
| invalid | 0 |

## Top 25 hosts by probed count

| Host | Probed | Statuses |
|---|---:|---|
| `jmp2.uk` | 1,200 | working: 1,185, offline: 15 |
| `epg.provider.plex.tv` | 1,170 | working: 865, offline: 304, unreachable: 1 |
| `live-manifest.production-public.tubi.io` | 140 | blocked: 140 |
| `i.mjh.nz` | 105 | working: 39, offline: 5, blocked: 29, unreachable: 32 |
| `31.148.48.15` | 70 | unreachable: 70 |
| `92.114.85.87` | 57 | offline: 57 |
| `d1zqtf09wb8nt5.cloudfront.net` | 50 | blocked: 50 |
| `ranapkz.site` | 48 | blocked: 48 |
| `app24.jagobd.com.bd` | 42 | blocked: 42 |
| `live20.bozztv.com` | 37 | unreachable: 37 |
| `141.94.193.53` | 36 | unreachable: 36 |
| `213.91.179.28` | 35 | offline: 35 |
| `95.143.42.59` | 35 | offline: 35 |
| `209.61.12.77` | 34 | offline: 34 |
| `359.tangi.st` | 34 | working: 34 |
| `rundle.tv` | 33 | working: 12, unreachable: 21 |
| `playlist.xtemus.com` | 32 | offline: 18, blocked: 3, unreachable: 11 |
| `etvserv.xyz` | 31 | offline: 31 |
| `94.21.17.223` | 27 | offline: 27 |
| `mumt03.tangotv.in` | 27 | blocked: 27 |
| `vs-cmaf-pushb-uk-live.akamaized.net` | 26 | blocked: 26 |
| `stream.mcquack.net` | 24 | blocked: 24 |
| `94.130.33.171` | 23 | offline: 23 |
| `bantel-cdn1.iptvperu.tv` | 23 | offline: 23 |
| `ve-cmaf-push-uk-live.akamaized.net` | 23 | blocked: 23 |

## Not probed in this pass (still unverified)

| Host | Unprobed links |
|---|---:|
| `jmp2.uk` | 4,625 |

## Notes

- **Published links confirmed offline:** 104. They stay published until a separate deep-check patch; this pass does not delete them.
- **Working links not published:** 441. They are evidence only; no working link was published by this pass.
- **Unverified remaining after this pass:** 6,852 (2,227 probed but not verified + 4,625 not probed).
- **Evidence file:** `playlists/checks/link-retry-2027-01-01.json`.
