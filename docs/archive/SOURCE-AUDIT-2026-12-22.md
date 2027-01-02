# Source audit — 2026-12-22

Version constant: `VERSION` is **1.1.41** (not 1.1.40). No version was changed.

Network probe (one call): `curl -sS -o /dev/null -w '%{http_code}' https://vipotv.com/ --max-time 20` returned HTTP code `000` with `SSL_ERROR_SYSCALL`. Internet-dependent steps are **BLOCKED-NETWORK**. Source audit probes did run (not blocked): `python scripts/source_audit.py --probe 6`; all deep samples were 0/N. Corpus at measurement: **28,345 unique addresses / 16,924 channel names** in `playlists/PremiumTV_all.m3u`.

| source | entries | unique | pub | excl | exname | health | verdict |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `local-channels` | 5 | 5 | 5 | 5 | 5 | failing (0/5) | distinct |
| `priority-channels` | 15 | 15 | 15 | 7 | 2 | failing (0/6) | distinct |
| `ae-networks` | 51 | 51 | 51 | 33 | 16 | failing (0/6) | distinct |
| `curated-channels` | 5 | 5 | 5 | 2 | 0 | failing (0/5) | redundant |
| `aria` | 216 | 204 | 204 | 0 | 0 | failing (0/6) | redundant |
| `aria-plus` | 2048 | 1991 | 1991 | 1675 | 762 | failing (0/6) | distinct |
| `doms9` | 395 | 393 | 393 | 289 | 222 | failing (0/6) | distinct |
| `xtemus` | 112 | 112 | 112 | 112 | 43 | failing (0/6) | distinct |
| `iptv-org` | 11597 | 11597 | 11597 | 6999 | 5766 | failing (0/6) | distinct |
| `free-tv` | 2202 | 2178 | 2178 | 1390 | 761 | failing (0/6) | distinct |
| `pluto-us` | 473 | 473 | 473 | 473 | 87 | failing (0/6) | distinct |
| `aria-overseas` | 41 | 41 | 41 | 21 | 4 | failing (0/6) | distinct |
| `vbskycn-iptv` | 317 | 315 | 315 | 312 | 20 | failing (0/6) | distinct |
| `m3upt` | 457 | 457 | 457 | 373 | 323 | failing (0/6) | distinct |
| `tdtchannels` | 575 | 575 | 575 | 304 | 207 | failing (0/6) | distinct |
| `nexonic-iptv` | 4723 | 4723 | 4723 | 632 | 41 | failing (0/6) | distinct |
| `samsung-tv-plus` | 2708 | 2708 | 2708 | 2697 | 754 | failing (0/6) | distinct |
| `plex-live` | 2888 | 2888 | 2888 | 2888 | 280 | failing (0/6) | distinct |
| `roku-channel` | 258 | 258 | 258 | 254 | 76 | failing (0/6) | distinct |
| `tubi-live` | 276 | 276 | 276 | 274 | 91 | failing (0/6) | distinct |
| `localnow` | 542 | 542 | 542 | 542 | 371 | failing (0/6) | distinct |
| `vizio-watchfree` | 482 | 478 | 478 | 478 | 130 | failing (0/6) | distinct |
| `lg-channels` | 201 | 183 | 183 | 177 | 32 | failing (0/6) | distinct |

## What the audit says

**Pulling their weight:** sources classified distinct have exclusive published addresses; the largest measured contributions are iptv-org (6,999), Plex Live (2,888), Samsung TV Plus (2,697), aria-plus (1,675), free-tv (1,390), and Local Now (542). Names-only exclusivity is lower for several large lists, so address exclusivity should not be read as wholly unique programming.

**Redundant:** `aria` (204 unique published addresses, zero exclusive) and `curated-channels` (5 addresses, zero exclusive names). They remain configured; this audit does not authorize disabling them.

**Thin but distinct:** `local-channels` and `priority-channels` are small but contribute exclusive names. `xtemus` is 112/112 exclusive addresses, although today's probe gives no health evidence.

**Failing:** all deep samples report 0/N. Treat this as a probe-host-wide failure, not evidence that every provider died; notably geo-restricted Pluto/Plex must not be demoted based on this. Re-run from an appropriate network before interpreting health.

## Verification run

`python scripts/source_verification.py check` completed as run `20261222T124843Z-3282`: **0 demotions**. Every configured source with at least 10 probes is at or above 10%; `doms9-events` remains disabled from its prior three-strike evidence. `local-channels` and `curated-channels` had only 5 probes each and are insufficient-history. No source was manually changed.

## VipoTV and replacement candidates

VipoTV could not be responsibly classified or sampled in this environment: outbound access is restricted to GitHub, codeload.github.com, api.github.com, registry.npmjs.org, pypi.org, and files.pythonhosted.org; `vipotv.com` is outside that allowlist. Consequently no channel pages were fetched, no stream URLs were observed, and no claims about HLS, tokens, expiry, live sequence, ownership, or overlap can be made. **No playlist or reference check was added on unverified assumptions.** Path 3 is therefore deferred, rather than fabricating an embed-only finding.

Replacement candidates Xumo, Whale TV+, and STIRR were not added: this run had no permitted way to fetch their feeds and repeat the corpus overlap/deep-sample measurements. Prior 2026-12-04 measurements remain historical, not a substitute for the requested current measurement. `doms9-events` retains its already-recorded three-strike demotion; hourly refresh/event gating has not been shown to repair its 0.4% verification result, and no replacement has been verified in this run.
