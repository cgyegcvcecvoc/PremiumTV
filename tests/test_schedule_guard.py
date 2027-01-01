"""Offline tests for scripts/schedule_guard.py.

The guard exists because GitHub's scheduler starts `schedule:` crons late (or
drops them). These tests pin the cron maths, the workflow parsing, the coverage
rules and the catch-up decision, all without touching the network.
"""
from __future__ import annotations

import datetime as dt
import io
import json
import re
import sys
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import schedule_guard as guard  # noqa: E402
import scraper  # noqa: E402

UTC = dt.timezone.utc


def at(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def run_entry(started: str, run_type: str, status: str = "warning", exit_code: int = 0,
              run_id: str = "run-1", checked: bool = True) -> dict:
    return {"run_id": run_id, "started_utc": started, "run_type": run_type,
            "status": status, "exit_code": exit_code, "checked": checked}


class CronParsingTest(unittest.TestCase):
    def test_simple_daily_cron(self):
        spec = guard.parse_cron("7 3 * * *")
        self.assertTrue(spec.matches(at("2026-09-29T03:07:00Z")))
        self.assertFalse(spec.matches(at("2026-09-29T03:00:00Z")))
        self.assertFalse(spec.matches(at("2026-09-29T04:07:00Z")))
        self.assertFalse(spec.day_restricted or spec.weekday_restricted)

    def test_lists_ranges_and_steps(self):
        spec = guard.parse_cron("4,24,44 * * * *")
        for minute in (4, 24, 44):
            self.assertTrue(spec.matches(at(f"2026-09-29T13:{minute:02d}:00Z")))
        self.assertFalse(spec.matches(at("2026-09-29T13:00:00Z")))
        stepped = guard.parse_cron("4-59/20 * * * *")
        self.assertEqual(stepped.minutes, frozenset({4, 24, 44}))
        ranged = guard.parse_cron("0 9-17 * * *")
        self.assertEqual(ranged.hours, frozenset(range(9, 18)))

    def test_named_months_and_weekdays(self):
        spec = guard.parse_cron("0 0 * JAN-MAR MON-FRI")
        self.assertTrue(spec.matches(at("2026-01-05T00:00:00Z")))   # a Monday in January
        self.assertFalse(spec.matches(at("2026-06-01T00:00:00Z")))  # June is out of range

    def test_both_day_fields_restricted_is_an_or(self):
        # POSIX cron: 13th of the month OR any Friday.
        spec = guard.parse_cron("0 0 13 * 5")
        self.assertTrue(spec.day_restricted and spec.weekday_restricted)
        self.assertTrue(spec.matches(at("2026-03-13T00:00:00Z")))   # a Friday the 13th
        self.assertTrue(spec.matches(at("2026-04-13T00:00:00Z")))   # a Monday the 13th
        self.assertTrue(spec.matches(at("2026-04-17T00:00:00Z")))   # a Friday, not the 13th
        self.assertFalse(spec.matches(at("2026-04-14T00:00:00Z")))  # neither

    def test_invalid_expressions_are_rejected(self):
        for expression in ("* * * *", "* * * * * *", "60 0 * * *", "0 24 * * *",
                           "0 0 * * 8", "5-1 0 * * *", "0 0 * *", ""):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    guard.parse_cron(expression)


class OccurrenceTest(unittest.TestCase):
    def test_previous_occurrence_converts_local_time_to_utc(self):
        spec = guard.parse_cron("7 3 * * *")
        # 2026-09-29 is EDT (UTC-4), so 03:07 in New York is 07:07 UTC.
        self.assertEqual(guard.previous_occurrence(at("2026-09-29T15:00:00Z"), spec, "America/New_York"),
                         at("2026-09-29T07:07:00Z"))
        # Before today's slot it must return yesterday's.
        self.assertEqual(guard.previous_occurrence(at("2026-09-29T06:00:00Z"), spec, "America/New_York"),
                         at("2026-09-28T07:07:00Z"))

    def test_previous_occurrence_rolls_back_over_est(self):
        spec = guard.parse_cron("7 3 * * *")
        # January is EST (UTC-5).
        self.assertEqual(guard.previous_occurrence(at("2026-01-15T18:00:00Z"), spec, "America/New_York"),
                         at("2026-01-15T08:07:00Z"))

    def test_exact_slot_time_counts_as_that_slot(self):
        spec = guard.parse_cron("23 6 * * *")
        self.assertEqual(guard.previous_occurrence(at("2026-09-29T10:23:00Z"), spec, "America/New_York"),
                         at("2026-09-29T10:23:00Z"))

    def test_spring_forward_hour_is_skipped_not_invented(self):
        # 02:30 does not exist in New York on 2026-03-08 (clocks jump 02:00 -> 03:00).
        # The guard must not invent an instant for it, so the previous real 02:30
        # (7 March, EST) is returned instead of a bogus "02:30" on 8 March.
        spec = guard.parse_cron("30 2 * * *")
        found = guard.previous_occurrence(at("2026-03-08T12:00:00Z"), spec, "America/New_York")
        self.assertIsNotNone(found)
        self.assertLessEqual(found, at("2026-03-08T12:00:00Z"))
        self.assertEqual(found, at("2026-03-07T07:30:00Z"))
        self.assertEqual(found.astimezone(guard._timezone("America/New_York")).strftime("%H:%M"), "02:30")

    def test_crons_outside_the_dst_gap_are_unaffected(self):
        # Every cron this repository actually uses is clear of the 02:00-03:00
        # spring-forward window, so each one still resolves on the day itself.
        for cron, expected in (("7 3 * * *", "2026-03-08T07:07:00Z"),
                               ("23 6 * * *", "2026-03-08T10:23:00Z"),
                               ("41 16 * * *", "2026-03-08T20:41:00Z")):
            with self.subTest(cron=cron):
                found = guard.previous_occurrence(at("2026-03-08T23:00:00Z"),
                                                  guard.parse_cron(cron), "America/New_York")
                self.assertEqual(found, at(expected))

    def test_next_occurrence(self):
        spec = guard.parse_cron("41 16 * * *")
        self.assertEqual(guard.next_occurrence(at("2026-09-29T15:00:00Z"), spec, "America/New_York"),
                         at("2026-09-29T20:41:00Z"))

    def test_unknown_timezone_falls_back_to_utc(self):
        spec = guard.parse_cron("0 3 * * *")
        with redirect_stdout(io.StringIO()):
            found = guard.previous_occurrence(at("2026-09-29T12:00:00Z"), spec, "Mars/Olympus")
        self.assertEqual(found, at("2026-09-29T03:00:00Z"))


class WorkflowParsingTest(unittest.TestCase):
    def test_reads_the_real_scrape_workflow(self):
        slots = guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml")
        # Seven slots a day, roughly every three hours, so a link that dies in
        # the morning is out of the player playlist by the afternoon.
        self.assertEqual([slot.cron for slot in slots],
                         ["7 3 * * *", "23 6 * * *", "41 9 * * *", "53 12 * * *",
                          "41 16 * * *", "17 20 * * *", "29 23 * * *"])
        for slot in slots:
            self.assertEqual(slot.timezone, "America/New_York")
        self.assertEqual([slot.label for slot in slots],
                         ["3:07 AM daily scrape", "6:23 AM recheck", "9:41 AM recheck",
                          "12:53 PM recheck", "4:41 PM final check", "8:17 PM recheck",
                          "11:29 PM overnight recheck"])
        self.assertEqual([slot.run_type for slot in slots],
                         ["regular_check", "recheck", "recheck", "recheck",
                          "final_check", "recheck", "recheck"])

    def test_slots_are_spread_through_the_day(self):
        # The point of the extra slots is that no gap between two consecutive
        # scrapes is much longer than three hours.
        slots = guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml")
        minutes = sorted(sorted(slot.spec.hours)[0] * 60 + sorted(slot.spec.minutes)[0]
                         for slot in slots)
        gaps = [minutes[index + 1] - minutes[index] for index in range(len(minutes) - 1)]
        gaps.append(24 * 60 - minutes[-1] + minutes[0])
        self.assertEqual(len(slots), 7)
        self.assertLessEqual(max(gaps), 4 * 60 + 30)

    def test_no_cron_sits_on_a_busy_minute(self):
        # GitHub's scheduler is most congested at minute 0; the whole point of
        # the off-peak minutes is to stop the multi-hour delays this repo saw.
        for slot in guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml"):
            with self.subTest(cron=slot.cron):
                self.assertNotIn(0, slot.spec.minutes)
                self.assertNotIn(15, slot.spec.minutes)

    def test_every_configured_cron_has_a_known_label(self):
        # Guards against drift between the workflows and SLOT_LABELS: both
        # scrape.yml and discover.yml ask the guard for their run label.
        for workflow in ("scrape.yml", "discover.yml", "legacy-sunset.yml", "link-check.yml"):
            for slot in guard.load_schedule(REPO / ".github" / "workflows" / workflow):
                with self.subTest(workflow=workflow, cron=slot.cron):
                    self.assertIn(slot.cron, guard.SLOT_LABELS)

    def test_monthly_discovery_cron_keeps_its_run_type(self):
        slots = guard.load_schedule(REPO / ".github" / "workflows" / "discover.yml")
        self.assertEqual([slot.cron for slot in slots], ["37 4 1 * *"])
        self.assertEqual(slots[0].label, "monthly new-channel discovery")
        self.assertEqual(scraper.classify_run(slots[0].label), "monthly_discovery")
        self.assertNotIn(0, slots[0].spec.minutes)

    def test_monthly_cron_resolves_to_the_first_of_the_month(self):
        spec = guard.parse_cron("37 4 1 * *")
        found = guard.previous_occurrence(at("2026-09-29T15:00:00Z"), spec, "America/New_York")
        self.assertEqual(found, at("2026-09-01T08:37:00Z"))

    def test_the_biweekly_cleanup_runs_twice_a_month_off_peak(self):
        # The automation contract for biweekly-cleanup.yml: twice a month, never on
        # a congested minute, and in the repository's timezone so DST moves the
        # slot instead of skipping it.
        slots = guard.load_schedule(REPO / ".github" / "workflows" / "biweekly-cleanup.yml")
        self.assertEqual([slot.cron for slot in slots], ["43 7 1,15 * *"])
        slot = slots[0]
        self.assertEqual(slot.timezone, "America/New_York")
        spec = slot.spec
        # Two dated slots are 14-16 days apart and each one covers for the other,
        # which an "every even week" parity trick cannot do once the scheduler
        # drops the single run that mattered.
        self.assertEqual(sorted(spec.days), [1, 15])
        self.assertTrue(spec.day_restricted)
        self.assertNotIn(0, spec.minutes)
        self.assertNotIn(15, spec.minutes)
        self.assertNotIn(30, spec.minutes)
        # 07:43 EDT is 11:43 UTC, and a run mid-month resolves back to the 15th.
        self.assertEqual(guard.previous_occurrence(at("2026-10-10T12:00:00Z"), spec,
                                                   "America/New_York"),
                         at("2026-10-01T11:43:00Z"))
        self.assertEqual(guard.previous_occurrence(at("2026-10-20T12:00:00Z"), spec,
                                                   "America/New_York"),
                         at("2026-10-15T11:43:00Z"))
        # A November run lands on the 1st even though October had 31 days - and it
        # is an hour later in UTC, because 1 November 2026 is the day daylight
        # saving ends: the slot follows New York time, not the clock.
        self.assertEqual(guard.previous_occurrence(at("2026-11-02T12:00:00Z"), spec,
                                                   "America/New_York"),
                         at("2026-11-01T12:43:00Z"))

    def test_parses_a_synthetic_workflow_and_stops_at_the_next_key(self):
        yaml_text = """name: Test
on:
  schedule:
    # a comment inside the block
    - cron: "30 4 1 * *"
      timezone: "America/New_York"
    - cron: "0 12 * * 1-5"

  workflow_dispatch:
    inputs:
      cron: "not a schedule entry"
  repository_dispatch:
    types: [scrape-now]

jobs:
  x:
    steps:
      - run: echo "- cron: \\"99 99 * * *\\""
"""
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "wf.yml"
            path.write_text(yaml_text, encoding="utf-8")
            slots = guard.load_schedule(path)
        self.assertEqual([slot.cron for slot in slots], ["30 4 1 * *", "0 12 * * 1-5"])
        self.assertEqual(slots[0].timezone, "America/New_York")
        self.assertEqual(slots[1].timezone, guard.DEFAULT_TZ)

    def test_label_for_cron_generates_a_fallback(self):
        self.assertEqual(guard.label_for_cron("7 3 * * *"), "3:07 AM daily scrape")
        self.assertEqual(guard.label_for_cron("23 6 * * *"), "6:23 AM recheck")
        self.assertEqual(guard.label_for_cron("41 16 * * *"), "4:41 PM final check")
        self.assertEqual(guard.label_for_cron("30 9 * * *"), "9:30 AM scheduled scrape")
        self.assertEqual(guard.label_for_cron("*/20 * * * *"), "scheduled scrape")
        self.assertEqual(guard.label_for_cron("nonsense"), "scheduled scrape")

    def test_extra_whitespace_in_a_cron_is_normalised(self):
        self.assertEqual(guard.label_for_cron("  7   3  *  * * "), "3:07 AM daily scrape")


class GitHubApiRetryTest(unittest.TestCase):
    class Response:
        def __init__(self, body=b'{"workflow_runs": []}'):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return self.body

    def test_get_retries_a_transient_error_then_recovers(self):
        error = urllib.error.HTTPError(
            "https://api.github.com/test", 503, "unavailable", {"Retry-After": "0"}, None,
        )
        with patch.object(guard.urllib.request, "urlopen",
                          side_effect=[error, self.Response()]) as request, \
             patch.object(guard.time, "sleep") as sleep:
            result = guard.gh_api("https://api.github.com/test")
        self.assertEqual(result, {"workflow_runs": []})
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once_with(0.0)

    def test_post_is_never_retried_when_the_response_might_be_lost(self):
        error = urllib.error.HTTPError(
            "https://api.github.com/test", 503, "unavailable", {}, None,
        )
        with patch.object(guard.urllib.request, "urlopen", side_effect=error) as request, \
             patch.object(guard.time, "sleep") as sleep:
            with self.assertRaises(urllib.error.HTTPError):
                guard.gh_api("https://api.github.com/test", method="POST", payload={"x": 1})
        self.assertEqual(request.call_count, 1)
        sleep.assert_not_called()


class BusyWorkflowTest(unittest.TestCase):
    now = at("2026-09-29T15:00:00Z")

    def status(self, runs):
        with patch.object(guard, "gh_api", return_value={"workflow_runs": runs}):
            return guard.scrape_is_busy("owner/repo", "token", cooldown_minutes=25,
                                        now=self.now)

    def test_recent_queued_run_blocks_a_duplicate(self):
        busy, reason = self.status([{
            "id": 11, "status": "queued", "created_at": "2026-09-29T14:50:00Z",
        }])
        self.assertTrue(busy)
        self.assertIn("queued", reason)

    def test_stale_queued_cron_does_not_block_catch_up_forever(self):
        busy, reason = self.status([{
            "id": 12, "status": "queued", "created_at": "2026-09-29T07:07:00Z",
        }])
        self.assertFalse(busy)
        self.assertIn("superseded", reason)

    def test_running_scrape_is_busy_even_when_its_creation_is_old(self):
        busy, reason = self.status([{
            "id": 13, "status": "in_progress", "created_at": "2026-09-29T07:07:00Z",
            "run_started_at": "2026-09-29T07:08:00Z",
        }])
        self.assertTrue(busy)
        self.assertIn("in_progress", reason)

    def test_a_failed_last_run_is_named_in_the_reason(self):
        # A scrape that fails before the scraper writes no history entry, so the
        # summary must say why publishing is not landing.
        busy, reason = self.status([{
            "id": 15, "status": "completed", "conclusion": "failure",
            "run_started_at": "2026-09-29T13:00:00Z",
        }])
        self.assertFalse(busy)
        self.assertIn("15", reason)
        self.assertIn("failure", reason)
        self.assertIn("not landing", reason)

    def test_recent_completed_run_honours_the_cooldown(self):
        busy, reason = self.status([{
            "id": 14, "status": "completed", "run_started_at": "2026-09-29T14:48:00Z",
        }])
        self.assertTrue(busy)
        self.assertIn("12 min", reason)

    def test_recent_failed_run_does_not_arm_the_cooldown(self):
        # 2026-12-24/25: failed scrapes started every few minutes and kept the
        # guard "busy", deferring the catch-up for hours (+9h 26m, +14h 14m).
        busy, reason = self.status([{
            "id": 16, "status": "completed", "conclusion": "failure",
            "run_started_at": "2026-09-29T14:48:00Z",
            "created_at": "2026-09-29T14:47:00Z",
        }])
        self.assertFalse(busy)
        self.assertIn("failure", reason)
        self.assertIn("not landing", reason)

    def test_recent_cancelled_and_timed_out_runs_do_not_arm_the_cooldown(self):
        for conclusion in ("cancelled", "timed_out", "startup_failure",
                           "action_required"):
            with self.subTest(conclusion=conclusion):
                busy, _reason = self.status([{
                    "id": 17, "status": "completed", "conclusion": conclusion,
                    "run_started_at": "2026-09-29T14:48:00Z",
                }])
                self.assertFalse(busy)

    def test_a_running_or_queued_run_still_blocks_after_a_failure(self):
        busy, reason = self.status([
            {"id": 18, "status": "completed", "conclusion": "failure",
             "run_started_at": "2026-09-29T14:40:00Z"},
            {"id": 19, "status": "in_progress",
             "run_started_at": "2026-09-29T14:57:00Z"},
        ])
        self.assertTrue(busy)
        self.assertIn("in_progress", reason)

    def test_api_failure_fails_closed_until_the_next_guard_cycle(self):
        with patch.object(guard, "gh_api", side_effect=OSError("offline")):
            busy, reason = guard.scrape_is_busy("owner/repo", "token", now=self.now)
        self.assertTrue(busy)
        self.assertIn("retrying next cycle", reason)


class CoverageTest(unittest.TestCase):
    now = at("2026-09-29T15:00:00Z")

    def slot(self, cron="7 3 * * *", label="3:07 AM daily scrape"):
        return guard.Slot(cron=cron, timezone="America/New_York", label=label,
                          run_type=scraper.classify_run(label))

    def states(self, slots, runs, now=None, **kwargs):
        return guard.evaluate(slots, runs, now or self.now, **kwargs)

    def test_uncovered_past_slot_is_overdue(self):
        [slot] = self.states([self.slot()], [])
        self.assertEqual(slot.state, "overdue")
        self.assertEqual(slot.start_utc, at("2026-09-29T07:07:00Z"))
        self.assertAlmostEqual(slot.delay_minutes, 473.0, places=1)

    def test_slot_inside_the_grace_period_is_not_overdue_yet(self):
        [slot] = self.states([self.slot()], [], now=at("2026-09-29T07:10:00Z"))
        self.assertEqual(slot.state, "due-soon")
        self.assertEqual(guard.overdue_slots([slot]), [])

    def test_grace_ends_after_five_minutes(self):
        # Issue #209: a due slot must be dispatched within minutes, not hours.
        self.assertEqual(guard.GRACE_MINUTES, 5)
        [slot] = self.states([self.slot()], [], now=at("2026-09-29T07:12:00Z"))
        self.assertEqual(slot.state, "overdue")

    def test_a_run_inside_the_coverage_window_covers_its_slot(self):
        # 85 minutes late is a normal GitHub delay: still the same slot.
        runs = [run_entry("2026-09-29T08:32:00Z", "regular_check")]
        [slot] = self.states([self.slot()], runs)
        self.assertEqual(slot.state, "covered")
        self.assertAlmostEqual(slot.delay_minutes, 85.0, places=1)

    def test_a_run_past_the_coverage_window_does_not_cover_its_slot(self):
        # 95 minutes late is a different moment in the day; the slot is a gap.
        runs = [run_entry("2026-09-29T08:42:00Z", "regular_check")]
        [slot] = self.states([self.slot()], runs)
        self.assertEqual(slot.state, "overdue")
        self.assertEqual(slot.covered_by, "")

    def test_a_catch_up_dispatched_for_the_slot_covers_it_however_late(self):
        # The guard's own answer to a slot counts as that slot's coverage, so a
        # long outage recovers instead of dispatching for ever.
        late = run_entry("2026-09-29T13:51:00Z", "regular_check")
        late.update({"catch_up": True, "scheduled_for_utc": "2026-09-29T07:07:00Z"})
        [slot] = self.states([self.slot()], [late])
        self.assertEqual(slot.state, "covered")

    def test_a_catch_up_for_a_different_slot_does_not_cover_this_one(self):
        late = run_entry("2026-09-29T13:51:00Z", "regular_check")
        late.update({"catch_up": True, "scheduled_for_utc": "2026-09-29T10:23:00Z"})
        [slot] = self.states([self.slot()], [late])
        self.assertEqual(slot.state, "overdue")

    def test_a_scheduled_run_claiming_the_slot_is_still_bounded(self):
        # A GitHub-delayed *scheduled* run also reports scheduled_for_utc. Only
        # the catch-up flag lets a run escape the coverage window.
        late = run_entry("2026-09-29T13:51:00Z", "regular_check")
        late.update({"catch_up": False, "scheduled_for_utc": "2026-09-29T07:07:00Z"})
        [slot] = self.states([self.slot()], [late])
        self.assertEqual(slot.state, "overdue")

    def test_punctual_run_covers_its_slot(self):
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T07:09:00Z", "regular_check")])
        self.assertEqual(slot.state, "covered")
        self.assertAlmostEqual(slot.delay_minutes, 2.0, places=1)

    def test_failed_run_does_not_cover_a_slot(self):
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T08:00:00Z", "regular_check",
                                                       status="failed", exit_code=1)])
        self.assertEqual(slot.state, "overdue")

    def test_unchecked_run_does_not_cover_a_slot(self):
        # A --no-check merge never publishes PremiumTV.m3u, so it cannot stand in
        # for a scheduled check.
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T08:00:00Z", "regular_check",
                                                       status="unchecked")])
        self.assertEqual(slot.state, "overdue")

    def test_run_of_a_different_type_does_not_cover_the_slot(self):
        # Far enough away that the freshness rule cannot apply either.
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T09:00:00Z", "recheck")])
        self.assertEqual(slot.state, "overdue")

    def test_fresh_checked_run_of_any_type_covers_the_slot(self):
        # A manual re-scrape at 07:45 makes a 07:07 catch-up pointless.
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T07:45:00Z", "manual")])
        self.assertEqual(slot.state, "covered")

    def test_manual_run_just_before_the_slot_covers_it(self):
        [slot] = self.states([self.slot()], [run_entry("2026-09-29T06:40:00Z", "manual")])
        self.assertEqual(slot.state, "covered")
        self.assertLess(slot.delay_minutes, 0)  # started before the slot

    def test_freshness_boundary(self):
        inside = self.states([self.slot()], [run_entry("2026-09-29T07:51:00Z", "manual")])
        outside = self.states([self.slot()], [run_entry("2026-09-29T07:53:00Z", "manual")])
        self.assertEqual(inside[0].state, "covered")    # 44 min after the slot
        self.assertEqual(outside[0].state, "overdue")   # 46 min after the slot

    def test_stale_manual_run_does_not_cover_a_later_slot(self):
        # An 08:00 manual run must not stand in for the 16:41 final check.
        evening = self.slot(cron="41 16 * * *", label="4:41 PM final check")
        [slot] = self.states([evening], [run_entry("2026-09-29T12:00:00Z", "manual")])
        self.assertEqual(slot.state, "overdue")

    def test_fresh_unchecked_run_does_not_cover_the_slot(self):
        [slot] = self.states([self.slot()],
                             [run_entry("2026-09-29T07:30:00Z", "manual", status="unchecked",
                                        checked=False)])
        self.assertEqual(slot.state, "overdue")

    def test_fresh_failed_run_does_not_cover_the_slot(self):
        [slot] = self.states([self.slot()],
                             [run_entry("2026-09-29T07:30:00Z", "manual", status="failed",
                                        exit_code=1)])
        self.assertEqual(slot.state, "overdue")

    def test_freshness_window_is_configurable(self):
        runs = [run_entry("2026-09-29T08:30:00Z", "manual")]
        wide = self.states([self.slot()], runs, freshness_minutes=120)
        narrow = self.states([self.slot()], runs, freshness_minutes=10)
        self.assertEqual(wide[0].state, "covered")
        self.assertEqual(narrow[0].state, "overdue")

    def test_run_from_the_previous_day_does_not_cover_the_slot(self):
        [slot] = self.states([self.slot()], [run_entry("2026-09-28T07:20:00Z", "regular_check")])
        self.assertEqual(slot.state, "overdue")

    def test_slot_far_outside_the_lookback_is_not_due(self):
        monthly = self.slot(cron="30 4 1 * *", label="monthly new-channel discovery")
        [slot] = self.states([monthly], [])
        self.assertEqual(slot.state, "not-due")
        self.assertIsNone(slot.start_utc)

    def test_invalid_cron_is_reported_not_fatal(self):
        [slot] = self.states([guard.Slot(cron="bogus", timezone="America/New_York",
                                         label="x", run_type="manual")], [])
        self.assertEqual(slot.state, "invalid")

    def test_latest_overdue_slot_wins(self):
        slots = self.states([
            self.slot(cron="41 16 * * *", label="4:41 PM final check"),
            self.slot(cron="23 6 * * *", label="6:23 AM recheck"),
            self.slot(cron="7 3 * * *", label="3:07 AM daily scrape"),
        ], [])
        due = guard.overdue_slots(slots)
        self.assertEqual(len(due), 3)
        # At 11:00 EDT the most recently due slot is today's 6:23 AM recheck;
        # that is the one a catch-up should start with, so its label is minutes
        # old instead of yesterday's 4:41 PM final check.
        latest = max(due, key=lambda s: s.start_utc)
        self.assertEqual(latest.label, "6:23 AM recheck")
        self.assertEqual(latest.start_utc, at("2026-09-29T10:23:00Z"))
        # At 19:00 EDT every slot belongs to today; the newest due one is the
        # 4:41 PM final check (the 8:17 PM slot is not due yet).
        today = self.states([
            self.slot(cron="41 16 * * *", label="4:41 PM final check"),
            self.slot(cron="23 6 * * *", label="6:23 AM recheck"),
            self.slot(cron="7 3 * * *", label="3:07 AM daily scrape"),
        ], [], now=at("2026-09-29T23:00:00Z"))
        due_today = guard.overdue_slots(today)
        self.assertEqual(len(due_today), 3)
        self.assertEqual(max(due_today, key=lambda s: s.start_utc).label, "4:41 PM final check")

    def test_a_covering_run_clears_only_its_own_slot(self):
        slots = self.states([
            self.slot(cron="7 3 * * *", label="3:07 AM daily scrape"),
            self.slot(cron="23 6 * * *", label="6:23 AM recheck"),
        ], [run_entry("2026-09-29T08:00:00Z", "regular_check")])
        self.assertEqual([slot.state for slot in slots], ["covered", "overdue"])


class December10RegressionTest(unittest.TestCase):
    """The coverage bug behind the 2026-12-10 gap, in its exact shape.

    playlists/run-history.jsonl for that day holds two checked runs: the 03:07
    daily scrape at 23:22:37Z (15h late) and the 20:17 recheck at 15:25:50Z the
    next afternoon (14h 09m late). The old 24-hour coverage window counted the
    second as covering 2026-12-10T01:17:00Z, so the guard's table showed the slot
    covered and no catch-up was ever dispatched.
    """

    WORKFLOW = REPO / ".github" / "workflows" / "scrape.yml"
    HISTORY = [
        {"run_id": "20261209T232237Z-3226", "started_utc": "2026-12-09T23:22:37Z",
         "label": "3:07 AM daily scrape", "run_type": "regular_check",
         "status": "warning", "exit_code": 0, "checked": True},
        {"run_id": "20261210T152550Z-3730", "started_utc": "2026-12-10T15:25:50Z",
         "label": "8:17 PM recheck", "run_type": "recheck",
         "status": "warning", "exit_code": 0, "checked": True},
    ]

    def slots(self, now):
        return guard.evaluate(guard.load_schedule(self.WORKFLOW), self.HISTORY, now)

    def test_the_evening_slot_is_a_gap_not_coverage(self):
        evening = next(s for s in self.slots(at("2026-12-10T15:35:00Z")) if s.cron == "17 20 * * *")
        self.assertEqual(evening.start_utc, at("2026-12-10T01:17:00Z"))
        self.assertEqual(evening.state, "overdue")
        self.assertEqual(evening.covered_by, "")
        self.assertGreater(evening.delay_minutes, 800)

    def test_the_overnight_slot_is_not_covered_by_a_run_15_hours_late(self):
        # At 23:30 UTC on 12-09 the 3:07 AM slot (08:07Z) is 15h 23m old. The
        # 23:22:37Z daily scrape started 15h 16m late and the old rule counted it
        # as covering this slot.
        nightly = next(s for s in self.slots(at("2026-12-09T23:30:00Z")) if s.cron == "7 3 * * *")
        self.assertEqual(nightly.start_utc, at("2026-12-09T08:07:00Z"))
        self.assertEqual(nightly.covered_by, "")
        self.assertEqual(nightly.state, "overdue")

    def test_a_guard_catch_up_for_that_slot_does_cover_it(self):
        # The recovery path: the guard answers the gap with a named catch-up, and
        # that run clears the slot without loosening the rule for scheduled runs.
        catch_up = dict(self.HISTORY[1], catch_up=True,
                        scheduled_for_utc="2026-12-10T01:17:00Z")
        slots = guard.evaluate(guard.load_schedule(self.WORKFLOW),
                               [self.HISTORY[0], catch_up], at("2026-12-10T15:35:00Z"))
        evening = next(s for s in slots if s.cron == "17 20 * * *")
        self.assertEqual(evening.state, "covered")
        self.assertEqual(evening.covered_by, "20261210T152550Z-3730")

    def test_the_freshness_rule_is_what_kept_the_table_looking_healthy(self):
        # The 15:25:50 run started 44.8 minutes after the 9:41 AM slot, inside
        # the 45-minute freshness window: one slot covered, the sixteen hours
        # before it invisible.
        morning = next(s for s in self.slots(at("2026-12-10T15:35:00Z")) if s.cron == "41 9 * * *")
        self.assertEqual(morning.start_utc, at("2026-12-10T14:41:00Z"))
        self.assertEqual(morning.covered_by, "20261210T152550Z-3730")

    def test_the_gap_is_dispatchable_and_the_catch_up_clears_it(self):
        due = guard.overdue_slots(self.slots(at("2026-12-10T15:35:00Z")))
        self.assertIn("17 20 * * *", [slot.cron for slot in due])


class DispatchPayloadTest(unittest.TestCase):
    def test_a_dispatch_names_the_slot_and_claims_the_catch_up(self):
        with patch.object(guard, "gh_api") as api:
            guard.dispatch_scrape("owner/repo", "t0ken", "8:17 PM recheck (catch-up +14h 09m)",
                                  "2026-12-10T01:17:00Z")
        self.assertEqual(api.call_args.kwargs["method"], "POST")
        payload = api.call_args.kwargs["payload"]
        self.assertEqual(payload["event_type"], "scrape-now")
        self.assertTrue(payload["client_payload"]["catch_up"])
        self.assertEqual(payload["client_payload"]["scheduled_for"], "2026-12-10T01:17:00Z")


class ScheduledDispatchContractTest(unittest.TestCase):
    """The guard workflow must be able to dispatch from its schedule trigger."""

    WORKFLOW = (REPO / ".github" / "workflows" / "schedule-guard.yml").read_text(encoding="utf-8")

    def test_the_scheduled_cycle_requires_a_dispatch(self):
        self.assertIn("EVENT_NAME: ${{ github.event_name }}", self.WORKFLOW)
        self.assertIn('if [ "$EVENT_NAME" != "workflow_dispatch" ]; then', self.WORKFLOW)
        self.assertIn("--require-dispatch", self.WORKFLOW)

    def test_an_empty_input_is_not_a_dry_run_on_schedule(self):
        # `inputs.dry_run` is empty on a schedule event. The old line defaulted
        # that empty value to true, so every automatic cycle was a dry run that
        # exited 0 - the silent dispatch failure behind the 2026-12-10 gap.
        self.assertNotIn('if [ "${DRY_RUN:-true}" = "true" ]; then args+=(--dry-run); fi',
                         self.WORKFLOW)
        self.assertIn('elif [ "${DRY_RUN:-true}" = "true" ]; then', self.WORKFLOW)

    def test_the_crons_and_timezones_are_untouched(self):
        slots = guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml")
        self.assertEqual([slot.cron for slot in slots], [
            "7 3 * * *", "23 6 * * *", "41 9 * * *", "53 12 * * *",
            "41 16 * * *", "17 20 * * *", "29 23 * * *"])
        self.assertTrue(all(slot.timezone == "America/New_York" for slot in slots))

    def test_the_guard_cron_checks_every_five_minutes_off_peak(self):
        # Issue #209: the guard's every-5-minute off-peak cron already matches
        # GRACE_MINUTES, so a due slot is noticed within one grace period. More
        # coverage comes from workflow_run completions, not more cron lines.
        matches = re.findall(r'- cron: "([^"]+)"', self.WORKFLOW)
        self.assertEqual(len(matches), 1,
                         "one every-5-minute cron already matches the five-minute grace")
        spec = guard.parse_cron(matches[0])
        for busy in (0, 15, 30, 45):
            self.assertNotIn(busy, spec.minutes,
                             f"the guard cron must avoid minute {busy}")
        ordered = sorted(spec.minutes)
        gaps = [b - a for a, b in zip(ordered, ordered[1:])]
        gaps.append(60 - ordered[-1] + ordered[0])
        self.assertLessEqual(max(gaps), 5)
        self.assertEqual(guard.GRACE_MINUTES, 5)

    def test_other_workflow_completions_also_wake_the_guard(self):
        # Issue #209: keep push + workflow_run triggers and wake on every other
        # repository workflow, not only the scrape, so any completion between
        # two scrape slots is another chance to catch up.
        self.assertIn("workflow_run:", self.WORKFLOW)
        self.assertIn("push:", self.WORKFLOW)
        for name in ("Scrape playlists", "Quick playlist update",
                     "Deep link and guide check",
                     "Build merged and country EPG guides",
                     "Channel reports"):
            with self.subTest(workflow=name):
                self.assertIn(f"- {name}", self.WORKFLOW)
        names = set()
        for workflow in sorted((REPO / ".github" / "workflows").glob("*.yml")):
            match = re.search(r"^name:\s*(.+)$", workflow.read_text(encoding="utf-8"), re.M)
            if match:
                names.add(match.group(1).strip())
        names.discard("Schedule guard")
        missing = sorted(name for name in names if f"- {name}" not in self.WORKFLOW)
        self.assertEqual([], missing,
                         "every other workflow completion should wake the guard")


class CatchUpLabelTest(unittest.TestCase):
    def test_catch_up_labels_keep_their_run_type(self):
        # The guard appends "(catch-up +6h 51m)"; classify_run must still work.
        cases = {
            "3:07 AM daily scrape (catch-up +6h 51m)": "regular_check",
            "6:23 AM recheck (catch-up +1h 02m)": "recheck",
            "4:41 PM final check (catch-up +41m)": "final_check",
        }
        for label, run_type in cases.items():
            with self.subTest(label=label):
                self.assertEqual(scraper.classify_run(label), run_type)
                self.assertLessEqual(len(label), 80)

    def test_format_delay(self):
        self.assertEqual(guard.format_delay(None), "-")
        self.assertEqual(guard.format_delay(0), "+0m")
        self.assertEqual(guard.format_delay(41), "+41m")
        self.assertEqual(guard.format_delay(122), "+2h 02m")
        self.assertEqual(guard.format_delay(-5), "-5m")


class ReportTest(unittest.TestCase):
    def test_report_markdown_lists_every_slot(self):
        now = at("2026-09-29T15:00:00Z")
        slots = guard.evaluate(
            guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml"),
            [run_entry("2026-09-29T07:20:00Z", "regular_check", run_id="abc123")],
            now,
        )
        markdown = guard.make_report_markdown(slots, now, False, "idle", "")
        self.assertIn("## Schedule guard", markdown)
        self.assertIn("| Intended (New York) | Cron | Intended UTC | Started | Delay | State |", markdown)
        self.assertIn("`7 3 * * *`", markdown)
        self.assertIn("covered", markdown)
        self.assertIn("abc123", markdown)
        self.assertIn("**Overdue slots:**", markdown)

    def test_report_shows_the_2026_12_10_gap_as_overdue(self):
        # The shape that was hidden: one stale run and a slot sixteen hours older
        # than it, printed as overdue rather than covered.
        now = at("2026-12-10T15:35:00Z")
        slots = guard.evaluate(
            guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml"),
            [run_entry("2026-12-10T15:25:50Z", "recheck", run_id="late")],
            now,
        )
        markdown = guard.make_report_markdown(slots, now, False, "idle", "")
        self.assertIn("| overdue |", markdown)
        self.assertIn("+14h 18m", markdown)

    def test_report_mentions_a_dispatch(self):
        now = at("2026-09-29T15:00:00Z")
        slots = guard.evaluate(guard.load_schedule(REPO / ".github" / "workflows" / "scrape.yml"), [], now)
        markdown = guard.make_report_markdown(slots, now, False, "idle", "6:23 AM recheck (catch-up +4h 37m)")
        self.assertIn("**Catch-up dispatched:** 6:23 AM recheck (catch-up +4h 37m)", markdown)


class CommandLineTest(unittest.TestCase):
    workflow = REPO / ".github" / "workflows" / "scrape.yml"

    def capture(self, argv):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = guard.main(argv)
        self.assertEqual(code, 0)
        return buffer.getvalue()

    def test_label_for(self):
        out = self.capture(["--workflow", str(self.workflow), "label-for", "--cron", "23 6 * * *"])
        self.assertEqual(out.strip(), "6:23 AM recheck")

    def test_scheduled_for_uses_the_workflow_timezone(self):
        out = self.capture(["--workflow", str(self.workflow), "scheduled-for", "--cron", "7 3 * * *"])
        moment = guard.parse_iso(out.strip())
        self.assertIsNotNone(moment)
        local = moment.astimezone(guard._timezone("America/New_York"))
        self.assertEqual((local.hour, local.minute), (3, 7))
        self.assertLessEqual(moment, dt.datetime.now(UTC))

    def test_report_command_runs_offline(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text(
                json.dumps(run_entry("2026-09-29T13:51:00Z", "regular_check")) + "\n", encoding="utf-8")
            out = self.capture(["--workflow", str(self.workflow), "--history", str(history), "report"])
        self.assertIn("## Schedule guard", out)

    def test_check_dry_run_never_dispatches(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            summary = Path(temp) / "summary.md"
            out = self.capture([
                "--workflow", str(self.workflow), "--history", str(history),
                "--summary-file", str(summary), "--dry-run", "--no-api", "check",
            ])
            self.assertIn("would dispatch catch-up", out)
            self.assertIn("(dry run)", out)
            self.assertTrue(summary.exists(), "the step summary must be written")
            self.assertIn("## Schedule guard", summary.read_text(encoding="utf-8"))
        self.assertIn("3:07 AM daily scrape", out)

    def test_require_dispatch_fails_when_it_cannot_dispatch(self):
        # A scheduled guard whose dispatch cannot be sent must be red, not green.
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                code = guard.main(["--workflow", str(self.workflow), "--history", str(history),
                                   "--require-dispatch", "--no-api", "check"])
        self.assertEqual(code, 3)

    def test_a_refused_dispatch_fails_the_step(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("", encoding="utf-8")
            with patch.object(guard, "dispatch_scrape", side_effect=urllib.error.HTTPError(
                    "https://api.github.com/dispatches", 403, "Forbidden", {}, None)):
                with redirect_stdout(io.StringIO()):
                    code = guard.main(["--workflow", str(self.workflow), "--history", str(history),
                                       "--repo", "owner/repo", "--token", "t",
                                       "--require-dispatch", "--no-api", "check"])
        self.assertEqual(code, 3)

    def test_a_text_stream_dispatch_error_still_fails_the_step(self):
        # HTTPError.read() answers str when the error wraps a text stream
        # (Python 3.11 substitutes io.StringIO() for a missing fp), so the
        # detail extraction must not assume bytes. The step still exits 3 and
        # the response body still reaches the log instead of an
        # AttributeError traceback.
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("", encoding="utf-8")
            error = urllib.error.HTTPError(
                "https://api.github.com/dispatches", 403, "Forbidden", {},
                io.StringIO("rate limit exceeded"))
            with patch.object(guard, "dispatch_scrape", side_effect=error):
                buffer = io.StringIO()
                with redirect_stdout(buffer):
                    code = guard.main(["--workflow", str(self.workflow), "--history", str(history),
                                       "--repo", "owner/repo", "--token", "t",
                                       "--require-dispatch", "--no-api", "check"])
        self.assertEqual(code, 3)
        self.assertIn("rate limit exceeded", buffer.getvalue())

    def test_a_dry_run_never_fails_the_step(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                code = guard.main(["--workflow", str(self.workflow), "--history", str(history),
                                   "--dry-run", "--require-dispatch", "--no-api", "check"])
        self.assertEqual(code, 0)

    def test_check_reports_nothing_to_do_when_covered(self):
        now = dt.datetime.now(UTC)
        # Build a history entry that covers whichever slot is most recently due.
        slots = guard.evaluate(guard.load_schedule(self.workflow), [], now)
        due = guard.overdue_slots(slots)
        self.assertTrue(due, "expected at least one overdue slot for this test")
        runs = [run_entry(slot.start_utc.isoformat(timespec="seconds").replace("+00:00", "Z"),
                          slot.run_type, run_id=f"cover-{i}")
                for i, slot in enumerate(guard.evaluate(guard.load_schedule(self.workflow), [], now))]
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("".join(json.dumps(run) + "\n" for run in runs), encoding="utf-8")
            out = self.capture([
                "--workflow", str(self.workflow), "--history", str(history),
                "--dry-run", "--no-api", "check",
            ])
        self.assertIn("no overdue slots", out)
        self.assertNotIn("would dispatch", out)


class DeepCheckScheduleTest(unittest.TestCase):
    """The nightly deep link/guide check is covered by the same guard."""

    WORKFLOW = REPO / ".github" / "workflows" / "link-check.yml"

    def test_schedule_exposes_one_nightly_deep_check_slot(self):
        slots = guard.load_schedule(self.WORKFLOW)
        self.assertEqual(len(slots), 1)
        slot = slots[0]
        self.assertEqual(slot.cron, "13 1 * * *")
        self.assertEqual(slot.timezone, "America/New_York")
        self.assertEqual(slot.label, "1:13 AM nightly deep check")
        self.assertEqual(slot.run_type, "deep_check")
        self.assertEqual(scraper.classify_run(slot.label), "deep_check")
        self.assertEqual(scraper.classify_run("nightly deep link check"), "deep_check")
        self.assertNotIn(0, slot.spec.minutes)
        self.assertNotIn(15, slot.spec.minutes)
        self.assertNotIn(30, slot.spec.minutes)
        self.assertNotIn(45, slot.spec.minutes)

    def test_workflow_accepts_deep_check_dispatch_and_records_run_history(self):
        text = self.WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("repository_dispatch:", text)
        self.assertIn("types: [deep-check-now]", text)
        self.assertIn("github.event.client_payload.label", text)
        self.assertIn("github.event.client_payload.scheduled_for", text)
        self.assertIn('"run_type": "deep_check"', text)
        self.assertIn("playlists/run-history.jsonl", text)
        self.assertIn("github.run_id", text)
        self.assertIn('"catch_up"', text)

    def test_label_and_scheduled_for_commands_know_the_deep_check_slot(self):
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(guard.main(["--workflow", str(self.WORKFLOW), "label-for",
                                         "--cron", "13 1 * * *"]), 0)
        self.assertEqual(out.getvalue().strip(), "1:13 AM nightly deep check")
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(guard.main(["--workflow", str(self.WORKFLOW), "scheduled-for",
                                         "--cron", "13 1 * * *"]), 0)
        moment = guard.parse_iso(out.getvalue().strip())
        self.assertIsNotNone(moment)
        local = moment.astimezone(guard._timezone("America/New_York"))
        self.assertEqual((local.hour, local.minute), (1, 13))


class DeepCheckCoverageTest(unittest.TestCase):
    WORKFLOW = REPO / ".github" / "workflows" / "link-check.yml"
    # 2026-12-31 10:00 EST: the 2026-12-31 01:13 EST (06:13 UTC) slot is 3h47m old.
    NOW = at("2026-12-31T15:00:00Z")

    def deep_run(self, started: str, run_id: str = "deep-1", **extra) -> dict:
        entry = {"run_id": run_id, "started_utc": started,
                 "run_type": "deep_check", "label": "1:13 AM nightly deep check",
                 "status": "success", "exit_code": 0, "checked": True}
        entry.update(extra)
        return entry

    def states(self, runs, now=None, **kwargs):
        return guard.evaluate(guard.load_schedule(self.WORKFLOW), runs,
                              now or self.NOW, **kwargs)

    def test_deep_slot_is_overdue_without_a_deep_check_run(self):
        [slot] = self.states([])
        self.assertEqual(slot.start_utc, at("2026-12-31T06:13:00Z"))
        self.assertEqual(slot.state, "overdue")
        self.assertEqual(slot.covered_by, "")

    def test_a_late_but_successful_deep_check_covers_its_night(self):
        # The 2026-12-25 run started 7h30m after its slot and still did the job;
        # a deep check answers the slot it started after, up to the next daily
        # slot.
        runs = [self.deep_run("2026-12-31T13:43:23Z", run_id="deep-late")]
        [slot] = self.states(runs)
        self.assertEqual(slot.state, "covered")
        self.assertEqual(slot.covered_by, "deep-late")
        self.assertAlmostEqual(slot.delay_minutes, 450.4, places=1)

    def test_a_fresh_scrape_run_does_not_cover_the_deep_check_slot(self):
        # A shallow scrape within the scrape freshness window still did not
        # probe HLS variants or media segments.
        scrape = run_entry("2026-12-31T06:30:00Z", "regular_check", run_id="scrape-1")
        [slot] = self.states([scrape])
        self.assertEqual(slot.state, "overdue")

    def test_a_failed_deep_check_run_does_not_cover_the_slot(self):
        runs = [self.deep_run("2026-12-31T07:00:00Z", status="failed", exit_code=1)]
        [slot] = self.states(runs)
        self.assertEqual(slot.state, "overdue")

    def test_a_deep_check_up_to_four_hours_before_the_next_slot_covers_it(self):
        # A manual run just before the nightly slot is fresh enough for that
        # night, so the guard does not dispatch a duplicate minutes later.
        now = at("2027-01-01T06:20:00Z")
        runs = [self.deep_run("2027-01-01T04:45:00Z", run_id="deep-manual")]
        [slot] = self.states(runs, now=now)
        self.assertEqual(slot.start_utc, at("2027-01-01T06:13:00Z"))
        self.assertEqual(slot.state, "covered")

    def test_a_deep_check_older_than_the_freshness_window_does_not_cover(self):
        now = at("2027-01-01T06:20:00Z")
        runs = [self.deep_run("2026-12-31T20:00:00Z", run_id="deep-stale")]
        [slot] = self.states(runs, now=now)
        self.assertEqual(slot.start_utc, at("2027-01-01T06:13:00Z"))
        self.assertEqual(slot.state, "overdue")

    def test_one_deep_check_cannot_cover_two_consecutive_nights(self):
        # A run started 3h13m before the next midnight slot is fresh enough for
        # that night, but the 20-hour late window must end before it starts so
        # the same run cannot also answer the previous night.
        run = self.deep_run("2027-01-02T03:00:00Z", run_id="deep-once")
        [previous] = self.states([run], now=at("2027-01-02T03:30:00Z"))
        self.assertEqual(previous.start_utc, at("2027-01-01T06:13:00Z"))
        self.assertEqual(previous.state, "overdue")
        [current] = self.states([run], now=at("2027-01-02T06:20:00Z"))
        self.assertEqual(current.start_utc, at("2027-01-02T06:13:00Z"))
        self.assertEqual(current.state, "covered")
        self.assertEqual(current.covered_by, "deep-once")

    def test_a_deep_check_catch_up_covers_its_named_slot(self):
        late = self.deep_run("2027-01-01T05:00:00Z", catch_up=True,
                             scheduled_for_utc="2026-12-31T06:13:00Z")
        # With both windows shrunk to zero only the catch-up claim can cover it.
        [slot] = self.states([late], deep_coverage_window_minutes=0,
                             deep_freshness_minutes=0)
        self.assertEqual(slot.state, "covered")
        self.assertEqual(slot.covered_by, "deep-1")
        late["catch_up"] = False
        [slot] = self.states([late], deep_coverage_window_minutes=0,
                             deep_freshness_minutes=0)
        self.assertEqual(slot.state, "overdue")

    def test_deep_check_dispatch_uses_the_deep_check_now_event(self):
        with patch.object(guard, "gh_api") as api:
            guard.dispatch_deep_check("owner/repo", "t0ken",
                                      "1:13 AM nightly deep check (catch-up +22h 00m)",
                                      "2026-12-31T06:13:00Z")
        self.assertEqual(api.call_args.kwargs["method"], "POST")
        payload = api.call_args.kwargs["payload"]
        self.assertEqual(payload["event_type"], "deep-check-now")
        self.assertTrue(payload["client_payload"]["catch_up"])
        self.assertEqual(payload["client_payload"]["scheduled_for"],
                         "2026-12-31T06:13:00Z")
        self.assertIn("nightly deep check", payload["client_payload"]["label"])

    def test_overdue_deep_slot_dispatches_deep_check_now(self):
        slot = guard.Slot(cron="13 1 * * *", timezone="America/New_York",
                          label="1:13 AM nightly deep check", run_type="deep_check",
                          workflow="link-check.yml",
                          start_utc=at("2026-12-31T06:13:00Z"),
                          delay_minutes=300.0, state="overdue")
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text("", encoding="utf-8")
            with patch.object(guard, "evaluate", return_value=[slot]), \
                 patch.object(guard, "dispatch_deep_check") as dispatch_deep, \
                 patch.object(guard, "dispatch_scrape") as dispatch_scrape, \
                 redirect_stdout(io.StringIO()):
                code = guard.main(["--workflow", str(self.WORKFLOW),
                                   "--history", str(history),
                                   "--repo", "owner/repo", "--token", "t0ken",
                                   "--no-api", "check"])
        self.assertEqual(code, 0)
        dispatch_deep.assert_called_once()
        dispatch_scrape.assert_not_called()
        _repo, _token, label, scheduled_for = dispatch_deep.call_args.args
        self.assertEqual(label, "1:13 AM nightly deep check (catch-up +5h 00m)")
        self.assertEqual(scheduled_for, "2026-12-31T06:13:00Z")

    def test_check_reports_the_deep_slot_covered_after_a_run(self):
        now = dt.datetime.now(UTC)
        started = now.isoformat(timespec="seconds").replace("+00:00", "Z")
        runs = [self.deep_run(started, run_id="deep-today")]
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            history.write_text(json.dumps(runs[0]) + "\n", encoding="utf-8")
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                # Shared options after the sub-command are accepted too.
                code = guard.main(["--workflow", str(self.WORKFLOW),
                                   "--history", str(history),
                                   "check", "--dry-run", "--no-api"])
        self.assertEqual(code, 0)
        output = buffer.getvalue()
        self.assertIn("1:13 AM nightly deep check", output)
        self.assertIn("state=covered", output)
        self.assertNotIn("would dispatch catch-up deep check", output)

    def test_check_dry_run_covers_both_schedules_by_default(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            summary = Path(temp) / "summary.md"
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = guard.main(["--history", str(history),
                                   "--summary-file", str(summary),
                                   "check", "--dry-run", "--no-api"])
            markdown = summary.read_text(encoding="utf-8")
        self.assertEqual(code, 0)
        output = buffer.getvalue()
        self.assertIn("3:07 AM daily scrape", output)
        self.assertIn("1:13 AM nightly deep check", output)
        self.assertIn("**Deep-check workflow:**", markdown)
        self.assertIn("`13 1 * * *`", markdown)

    def test_single_workflow_report_does_not_print_the_unselected_scrape_line(self):
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "run-history.jsonl"
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = guard.main(["--workflow", str(self.WORKFLOW),
                                   "--history", str(history), "report"])
        self.assertEqual(code, 0)
        output = buffer.getvalue()
        self.assertNotIn("**Scrape workflow:**", output)
        self.assertIn("**Deep-check workflow:**", output)

    def test_deep_check_busy_check_queries_the_link_check_workflow(self):
        with patch.object(guard, "scrape_is_busy",
                          return_value=(False, "idle")) as busy:
            self.assertEqual(guard.deep_check_is_busy("owner/repo", "t0ken"),
                             (False, "idle"))
        self.assertEqual(busy.call_args.kwargs["workflow"], "link-check.yml")
        self.assertEqual(busy.call_args.kwargs["cooldown_minutes"],
                         guard.DEEP_CHECK_COOLDOWN_MINUTES)

    def test_deep_check_catch_up_label_stays_under_80_characters(self):
        label = "1:13 AM nightly deep check (catch-up +22h 59m)"
        self.assertEqual(scraper.classify_run(label), "deep_check")
        self.assertLessEqual(len(label), 80)


if __name__ == "__main__":
    unittest.main()
