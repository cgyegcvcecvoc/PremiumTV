# Why the 2026-12-10 scrape slot ran 14 hours late — root cause

Tracking issue: the schedule-guard diagnosis filed with this change. This note is
the evidence and the comment to paste; the repository cannot post the comment
itself from a build agent.

## What the run history shows

`playlists/run-history.jsonl`, every record from 2026-12-09 onward:

| Run ID | Slot label | Intended UTC | Actual start | Delay | Status |
|---|---|---|---|---:|---|
| `20261208T055039Z-3027` | 12:53 PM recheck | 2026-12-07T17:53Z | 2026-12-08T05:50:39Z | +11h 58m | warning |
| `20261208T222954Z-3058` | 6:23 AM recheck | 2026-12-08T11:23Z | 2026-12-08T22:29:54Z | +11h 07m | warning |
| `20261209T232237Z-3226` | 3:07 AM daily scrape | 2026-12-09T08:07Z | 2026-12-09T23:22:37Z | +15h 16m | warning |
| `20261210T152550Z-3730` | 8:17 PM recheck | 2026-12-10T01:17Z | 2026-12-10T15:25:50Z | **+14h 09m** | warning |

Only four runs in four days: every other slot produced no record at all, and
the 8:17 PM recheck was the last run that published `PremiumTV.m3u`.

## What the guard reported

`python scripts/schedule_guard.py report` on 2026-12-12 14:16 UTC, before the
fix:

| Intended (New York) | Cron | Intended UTC | Started | Delay | State |
|---|---|---|---|---:|---|
| 2026-12-11 09:41 AM EST | `41 9 * * *` | 2026-12-11 14:41 UTC | | +23h 35m | overdue |
| 2026-12-11 12:53 PM EST | `53 12 * * *` | 2026-12-11 17:53 UTC | | +20h 23m | overdue |
| 2026-12-11 04:41 PM EST | `41 16 * * *` | 2026-12-11 21:41 UTC | | +16h 35m | overdue |
| 2026-12-11 08:17 PM EST | `17 20 * * *` | 2026-12-12 01:17 UTC | | +12h 59m | overdue |
| 2026-12-11 11:29 PM EST | `29 23 * * *` | 2026-12-12 04:29 UTC | | +9h 47m | overdue |
| 2026-12-12 03:07 AM EST | `7 3 * * *` | 2026-12-12 08:07 UTC | | +6h 09m | overdue |
| 2026-12-12 06:23 AM EST | `23 6 * * *` | 2026-12-12 11:23 UTC | | +2h 53m | overdue |

On 2026-12-10 the same command printed the 8:17 PM slot as **covered** by
`20261210T152550Z-3730`, with a delay of `+14h 09m` in the "Started" column. That
is the accounting bug: a slot marked covered by a run that started fourteen hours
later, and the sixteen hours between the two runs counted as verified.

## Three faults, in order of impact

1. **The scheduled guard was always a dry run.** In
   `.github/workflows/schedule-guard.yml` the step read
   `DRY_RUN: ${{ inputs.dry_run }}` and then ran
   `if [ "${DRY_RUN:-true}" = "true" ]; then args+=(--dry-run); fi`.
   `inputs.*` is **empty** on a `schedule` event, so the guard fell back to
   `true` and every automatic cycle reported `would dispatch ... (dry run)` and
   exited 0. The workflow run history confirms it: every scrape run is
   `event: schedule`; not one is `repository_dispatch`. The dispatch path has
   never run once.

2. **Coverage was unbounded within 24 hours.** `covering_run()` accepted a run
   of the slot's own type that started up to 24 hours after the slot. A delayed
   run therefore "covered" a slot it never covered, and the guard saw no
   uncovered slot. `GRACE_MINUTES` (12) and `COOLDOWN_MINUTES` (25) only shape
   the dispatch decision; they never bounded the coverage window, and
   `FRESHNESS_MINUTES` (45) was the *only* real bound — which is why a run that
   landed 44.8 minutes after the 9:41 AM slot kept the table looking healthy.

3. **The guard's own cron is unreliable, and failed scrapes are invisible.**
   Fifteen `Schedule guard` runs over seven days is roughly two a day, not
   seventy-two: GitHub throttles or drops the 20-minute schedule too. Separately,
   every scrape since 2026-12-10T19:56Z has failed in *Run offline scraper tests*
   — before the scraper writes a history entry — so nothing in the repository
   recorded that publishing had stopped. Two of the four failures in that suite at
   the time were unrelated to this task; the Electron pin (issue #180) is fixed in
   the same work order and the remaining two are called out in the pull request.

## The fix

- `schedule_guard.py`: a scheduled run covers a slot only if it started within
  `COVERAGE_WINDOW_MINUTES` (90) of the slot. The window is shorter than the
  tightest gap between slots (196 minutes), so one run can never stand in for
  two. A catch-up the guard dispatched *for* that slot still covers it however
  late it starts: the dispatch carries `catch_up: true` and the slot's
  `scheduled_for_utc`, and the run history records both. GitHub's own delayed
  runs carry no such claim, so they can no longer hide a gap — and a long outage
  still recovers instead of dispatching for ever.
- `schedule_guard.py`: `--require-dispatch` exits 3 when a due slot could not be
  dispatched, and a failed last scrape is named in the summary, so a broken
  safety net is red instead of green.
- `schedule-guard.yml`: the dispatch mode comes from `github.event_name`, not
  from an input that is empty on schedule events. Scheduled cycles require a
  dispatch; only a manual run defaults to report-only.
- `scripts/staleness_gate.py` + four steps in `scrape.yml`: the next scheduled
  run refuses to publish when the previous successful checked run is older than
  36 hours, keeps the committed playlists and guides, still commits its own
  diagnostics (the second commit step, added 2026-12-14 after issue #191 showed
  that a refused run which never commits its `run-history.jsonl` entry wedges
  the 36h comparison for ever), and files (or comments on) an issue.
- `tests/test_schedule_guard.py`: `December10RegressionTest` reproduces the exact
  history shape; `ScheduledDispatchContractTest` pins the workflow contract.

Unchanged, on purpose: the seven cron expressions and their `timezone:` keys.
They are correct; the failure was in coverage accounting and dispatch.

## Comment to paste on the tracking issue

> **Root cause: the scheduled guard never dispatched, and coverage was
> unbounded.**
>
> 1. `schedule-guard.yml` read `DRY_RUN: ${{ inputs.dry_run }}` and defaulted an
>    empty value to `true`. `inputs.*` is empty on `schedule` events, so every
>    automatic cycle ran `--dry-run` and exited 0. The workflow history has no
>    `repository_dispatch` scrape run at all — the catch-up path never executed.
> 2. `covering_run()` accepted a run of the slot's type that started up to 24
>    hours late. `20261210T152550Z-3730` (scheduled 2026-12-10T01:17Z, started
>    15:25:50Z, +14h 09m) was counted as covering the 8:17 PM slot. The 45-minute
>    freshness rule then covered the 9:41 AM slot 44.8 minutes after it, so the
>    table showed no gap while sixteen hours had no verified check.
> 3. The guard's own 20-minute cron fires about twice a day on this repository,
>    and every scrape since 2026-12-10T19:56Z has failed in *Run offline scraper
>    tests* before writing a history entry, so nothing recorded that publishing
>    had stopped.
>
> Fixed: coverage is bounded to 90 minutes (`COVERAGE_WINDOW_MINUTES`) for
> scheduled runs; only a catch-up the guard dispatched for a slot (recorded with
> `catch_up: true` and the slot's `scheduled_for_utc`) may cover it later than
> that. The guard derives its dispatch mode from `github.event_name` and fails
> with exit 3 when a due slot cannot be dispatched; a failed last scrape is named
> in its summary,
> and `scrape.yml` now refuses to publish when the previous successful run is
> older than 36 hours, keeping the committed playlists and filing an issue.
> Regression test: `tests/test_schedule_guard.py::December10RegressionTest`.
> Evidence: `docs/SCHEDULE-GUARD-2026-12-10.md`.
