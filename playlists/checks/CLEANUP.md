# Repository cleanup

- **Run:** repository cleanup (`20261221T115136Z-552`)
- **Started:** 2026-12-21T11:51:36Z | **Finished:** 2026-12-21T11:51:36Z | **Duration:** 0.44s
- **Outcome:** **CLEAN**
- **Space freed:** 525 KB
- **Append-only logs trimmed:** 0 file(s), 0 run block(s) dropped (budget: the last 30 runs and 2500 lines per file)
- **Files removed: 1** (orphaned guides, swap files, caches)
- **Problems left for a maintainer:** 0

The biweekly run does the deep, slow sweep: `link_check.py --archives` re-tests and prunes the playlists no daily run patches (the priority playlist, the per-category playlists, the `categories/` shelf and the local source copies), then this report covers the repository itself. Removing dead channels stays `link_check.py`'s job; this tool never edits a playlist entry.

## Logs

| Log | Lines | Run blocks | Dropped | Size before | Size after |
|---|---:|---:|---:|---:|---:|
| `link-check-edits.txt` | 2263 | 5 | 0 | 249 KB | 249 KB |
| `epg-check-edits.txt` | 60 | 30 | 0 | 2 KB | 2 KB |
| `epg-build-edits.txt` | 2412 | 9 | 0 | 161 KB | 161 KB |
| `log-edits.txt` | 2348 | 30 | 0 | 361 KB | 361 KB |

## Guide currency

- Merged guide `EPG/PremiumTV.xml`: 59 MB, 3461 channel(s) with a listing in the live window - current
- Quarantine: 692 read, 692 kept, 0 dropped

## Removed

- `scripts/__pycache__`

Nothing needs a maintainer: every artifact is current and no orphan was found.
