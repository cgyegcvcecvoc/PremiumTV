# Repository cleanup

- **Run:** repository cleanup (`20270102T164210Z-941`)
- **Started:** 2027-01-02T16:42:10Z | **Finished:** 2027-01-02T16:42:11Z | **Duration:** 0.6s
- **Outcome:** **CLEAN**
- **Space freed:** 8392 KB
- **Append-only logs trimmed:** 4 file(s), 487 run block(s) dropped (budget: the last 30 runs and 2500 lines per file)
- **Files removed: 1** (orphaned guides, swap files, caches)
- **Problems left for a maintainer:** 0

The biweekly run does the deep, slow sweep: `link_check.py --archives` re-tests and prunes the playlists no daily run patches (the priority playlist, the per-category playlists, the `categories/` shelf and the local source copies), then this report covers the repository itself. Removing dead channels stays `link_check.py`'s job; this tool never edits a playlist entry.

## Logs

| Log | Lines | Run blocks | Dropped | Size before | Size after |
|---|---:|---:|---:|---:|---:|
| `link-check-edits.txt` | 12880 | 25 | 20 | 1467 KB | 214 KB |
| `epg-check-edits.txt` | 98 | 49 | 19 | 4 KB | 2 KB |
| `epg-build-edits.txt` | 78168 | 302 | 293 | 5279 KB | 164 KB |
| `log-edits.txt` | 14082 | 185 | 155 | 1791 KB | 419 KB |

## Guide currency

- Merged guide `EPG/PremiumTV.xml`: 49 MB, 3374 channel(s) with a listing in the live window - current
- Quarantine: 1449 read, 1449 kept, 0 dropped

## Removed

- `scripts/__pycache__`

Nothing needs a maintainer: every artifact is current and no orphan was found.
