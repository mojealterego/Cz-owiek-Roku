"""Mutation and regression tests for SRC-003 perspective timeline validation."""
from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from perspective_timeline import validate_coverage, validate_timeline


ROOT = Path(__file__).resolve().parents[1]
TIMELINE_PATH = ROOT / "data" / "perspective_timeline.json"
REGISTER_PATH = ROOT / "data" / "chapter_register.json"


class PerspectiveTimelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.timeline = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
        cls.register = json.loads(REGISTER_PATH.read_text(encoding="utf-8"))
        cls.coverage = json.loads(
            (ROOT / "data" / "perspective_timeline_coverage.json").read_text(encoding="utf-8")
        )

    def assert_rejected(self, timeline: dict, expected_fragment: str) -> None:
        errors = validate_timeline(timeline, self.register)
        self.assertTrue(
            any(expected_fragment in error for error in errors),
            msg=f"Expected {expected_fragment!r} in errors, got: {errors}",
        )

    def test_current_source_timeline_passes(self) -> None:
        self.assertEqual(validate_timeline(self.timeline, self.register), [])

    def test_current_chapter_coverage_passes(self) -> None:
        self.assertEqual(
            validate_coverage(self.coverage, self.timeline, self.register),
            [],
        )

    def test_missing_main_chapter_coverage_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.coverage)
        candidate["chapters"] = candidate["chapters"][1:]
        errors = validate_coverage(candidate, self.timeline, self.register)
        self.assertTrue(any("coverage is missing main chapters" in error for error in errors))

    def test_stale_event_link_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.coverage)
        row = next(item for item in candidate["chapters"] if item["linked_event_ids"])
        row["linked_event_ids"].append("EVT-NOT-REGISTERED")
        errors = validate_coverage(candidate, self.timeline, self.register)
        self.assertTrue(any("unknown linked event ids" in error for error in errors))

    def test_resolved_candidate_cannot_be_relinked_without_source_evidence(self) -> None:
        candidate = copy.deepcopy(self.coverage)
        row = next(
            item for item in candidate["exact_date_overlap_candidates"]
            if item["status"] == "RESOLVED_NO_SHARED_SCENE"
        )
        row["status"] = "LINKED_TO_REGISTERED_EVENT"
        row["linked_event_id"] = self.timeline["events"][0]["id"]
        errors = validate_coverage(candidate, self.timeline, self.register)
        self.assertTrue(any("does not connect both chapters" in error for error in errors))
 
    def test_resolved_no_shared_scene_requires_evidence_note(self) -> None:
        candidate = copy.deepcopy(self.coverage)
        row = next(
            item for item in candidate["exact_date_overlap_candidates"]
            if item["status"] == "RESOLVED_NO_SHARED_SCENE"
        )
        row["resolution_note"] = ""
        errors = validate_coverage(candidate, self.timeline, self.register)
        self.assertTrue(any("resolution_note is required" in error for error in errors))

    def test_related_sequence_must_not_be_merged_as_same_scene(self) -> None:
        candidate = copy.deepcopy(self.coverage)
        row = next(
            item for item in candidate["exact_date_overlap_candidates"]
            if item["status"] == "RELATED_SEQUENCE_NOT_SAME_SCENE"
        )
        row["linked_event_id"] = self.timeline["events"][0]["id"]
        errors = validate_coverage(candidate, self.timeline, self.register)
        self.assertTrue(any("must have null linked_event_id" in error for error in errors))

    def test_duplicate_event_id_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][1]["id"] = candidate["events"][0]["id"]
        self.assert_rejected(candidate, "duplicate event id")

    def test_unknown_chapter_reference_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["perspectives"][0]["source_chapters"] = ["AND-CH999"]
        self.assert_rejected(candidate, "unknown chapter")

    def test_cross_campaign_chapter_reference_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["perspectives"][0]["source_chapters"] = ["WER-CH01"]
        self.assert_rejected(candidate, "wrong campaign")

    def test_incorrect_physical_pdf_page_range_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["source_refs"][0]["source_pdf_pages"] = [1, 2]
        self.assert_rejected(candidate, "does not match chapter register")

    def test_both_perspectives_are_required(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["perspectives"] = [
            p for p in candidate["events"][0]["perspectives"]
            if p["campaign_id"] == "andrzej"
        ]
        self.assert_rejected(candidate, "must preserve both Andrzej and Weronika")

    def test_invalid_calendar_date_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["date"] = {
            "value": "2025-02-31",
            "precision": "DAY",
            "exact_day": "INVALID",
        }
        self.assert_rejected(candidate, "is not a valid calendar date")

    def test_missing_canonical_rule_is_rejected(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        del candidate["events"][0]["canonical_rule"]
        self.assert_rejected(candidate, "canonical_rule is required")

    def test_disputed_threat_is_not_promoted_to_fact(self) -> None:
        claim = self.timeline["disputed_claims"][0]
        self.assertEqual(
            claim["status"],
            "ALLEGATION_REPORTED_NOT_INDEPENDENTLY_ESTABLISHED",
        )
        self.assertEqual(
            claim["appearing_in_event"],
            "EVT-2025-06-COURT-RESTRICTION-HEARING",
        )
        self.assertTrue(
            any(
                "19 marca 2024" in event["source_alignment"]
                or event["id"] == claim["appearing_in_event"]
                for event in self.timeline["events"]
            )
        )

    def test_in_progress_timeline_cannot_claim_completion(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["scope"]["completion_claimed"] = True
        self.assert_rejected(candidate, "must not claim completion")

    def test_source_reference_must_have_a_matching_perspective(self) -> None:
        candidate = copy.deepcopy(self.timeline)
        candidate["events"][0]["perspectives"][0]["source_chapters"] = ["AND-CH01", "AND-CH02"]
        self.assert_rejected(candidate, "has no matching source_ref")


if __name__ == "__main__":
    unittest.main(verbosity=2)
