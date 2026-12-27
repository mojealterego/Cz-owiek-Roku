"""Validation for the dual-perspective source timeline.

The validator checks structural integrity and source references. It deliberately
does not decide which narrator is correct or infer facts from omitted material.
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from typing import Any


ALLOWED_PRECISIONS = {
    "DAY",
    "MONTH",
    "SEASON",
    "RANGE",
    "NIGHT_WITH_POSSIBLE_CROSSING",
    "UNKNOWN",
}
ALLOWED_CAMPAIGNS = {"andrzej", "weronika"}
ALLOWED_CLAIM_STATUSES = {
    "ALLEGATION_REPORTED_NOT_INDEPENDENTLY_ESTABLISHED",
    "DISPUTED_ACCOUNT",
    "UNVERIFIED_REPORT",
}


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_date(value: Any, precision: Any, where: str) -> list[str]:
    errors: list[str] = []
    if not _is_nonempty_string(value):
        return [f"{where}.value must be a non-empty string"]
    if precision not in ALLOWED_PRECISIONS:
        errors.append(f"{where}.precision is not supported: {precision!r}")
        return errors

    if precision == "DAY" or precision == "NIGHT_WITH_POSSIBLE_CROSSING":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            errors.append(f"{where}.value must use YYYY-MM-DD for {precision}")
        else:
            try:
                date.fromisoformat(value)
            except ValueError:
                errors.append(f"{where}.value is not a valid calendar date")
    elif precision == "MONTH":
        if not re.fullmatch(r"\d{4}-\d{2}", value):
            errors.append(f"{where}.value must use YYYY-MM for MONTH precision")
        else:
            year, month = (int(part) for part in value.split("-"))
            if not 1 <= month <= 12 or year < 1:
                errors.append(f"{where}.value is not a valid month")
    elif precision == "RANGE":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}", value):
            errors.append(f"{where}.value must use YYYY-MM-DD/YYYY-MM-DD for RANGE precision")
        else:
            left, right = value.split("/")
            try:
                start, end = date.fromisoformat(left), date.fromisoformat(right)
                if start > end:
                    errors.append(f"{where}.value range start is after its end")
            except ValueError:
                errors.append(f"{where}.value contains an invalid date")
    elif precision == "SEASON":
        if not re.fullmatch(r"(?:wiosna|lato|jesie[nń]|zima) 20\d{2}", value, re.IGNORECASE):
            errors.append(f"{where}.value must name a Polish season and year")
    elif precision == "UNKNOWN" and value.upper() not in {"UNKNOWN", "NIEUSTALONA", "NIEUSTALONE"}:
        errors.append(f"{where}.value must explicitly state an unknown date")
    return errors


def _index_source_chapters(register: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    errors: list[str] = []
    rows = register.get("chapters")
    if not isinstance(rows, list):
        return {}, ["chapter register must contain a chapters array"]
    indexed: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"chapter register row {index} must be an object")
            continue
        chapter_id = row.get("id")
        if not _is_nonempty_string(chapter_id):
            errors.append(f"chapter register row {index} has no valid id")
            continue
        if chapter_id in indexed:
            errors.append(f"chapter register contains duplicate id {chapter_id}")
            continue
        indexed[chapter_id] = row
    return indexed, errors


def validate_timeline(timeline: dict[str, Any], register: dict[str, Any]) -> list[str]:
    """Return all validation errors; an empty list means structural PASS."""
    errors: list[str] = []
    if not isinstance(timeline, dict):
        return ["timeline root must be a JSON object"]
    if timeline.get("schema_version") != "1.0.0":
        errors.append("schema_version must equal '1.0.0'")
    if timeline.get("task_id") != "SRC-003":
        errors.append("task_id must equal 'SRC-003'")
    if timeline.get("status") not in {"IN_PROGRESS", "COMPLETE"}:
        errors.append("status must be IN_PROGRESS or COMPLETE")

    source_chapters, register_errors = _index_source_chapters(register)
    errors.extend(register_errors)

    scope = timeline.get("scope")
    events = timeline.get("events")
    if not isinstance(scope, dict):
        errors.append("scope must be an object")
        scope = {}
    if not isinstance(events, list):
        errors.append("events must be an array")
        events = []
    if scope.get("main_chapter_count") != 140:
        errors.append("scope.main_chapter_count must equal 140")
    if scope.get("events_registered") != len(events):
        errors.append("scope.events_registered must match len(events)")
    if timeline.get("status") == "IN_PROGRESS" and scope.get("completion_claimed") is not False:
        errors.append("an IN_PROGRESS timeline must not claim completion")
    if timeline.get("status") == "COMPLETE" and scope.get("completion_claimed") is not True:
        errors.append("a COMPLETE timeline must explicitly claim completion")

    seen_ids: set[str] = set()
    seen_months: list[str] = []
    event_ids: set[str] = set()

    for index, event in enumerate(events):
        where = f"events[{index}]"
        if not isinstance(event, dict):
            errors.append(f"{where} must be an object")
            continue
        event_id = event.get("id")
        if not _is_nonempty_string(event_id):
            errors.append(f"{where}.id must be a non-empty string")
        elif event_id in seen_ids:
            errors.append(f"duplicate event id: {event_id}")
        else:
            seen_ids.add(event_id)
            event_ids.add(event_id)

        date_data = event.get("date")
        if not isinstance(date_data, dict):
            errors.append(f"{where}.date must be an object")
        else:
            errors.extend(_validate_date(date_data.get("value"), date_data.get("precision"), f"{where}.date"))
            date_value = date_data.get("value")
            if isinstance(date_value, str) and re.match(r"^20\d{2}-\d{2}", date_value):
                seen_months.append(date_value[:7])

        location = event.get("location")
        if not isinstance(location, dict) or not _is_nonempty_string(location.get("name")) or not _is_nonempty_string(location.get("precision")):
            errors.append(f"{where}.location must include name and precision")

        if not _is_nonempty_string(event.get("classification")):
            errors.append(f"{where}.classification is required")
        if not _is_nonempty_string(event.get("source_alignment")):
            errors.append(f"{where}.source_alignment is required")
        if not _is_nonempty_string(event.get("canonical_rule")):
            errors.append(f"{where}.canonical_rule is required")

        shared = event.get("shared_core")
        if not isinstance(shared, list) or not shared or any(not _is_nonempty_string(item) for item in shared):
            errors.append(f"{where}.shared_core must contain non-empty source-grounded statements")
        differences = event.get("differences")
        if not isinstance(differences, list):
            errors.append(f"{where}.differences must be an array")
        else:
            for d_index, difference in enumerate(differences):
                d_where = f"{where}.differences[{d_index}]"
                if not isinstance(difference, dict):
                    errors.append(f"{d_where} must be an object")
                    continue
                for field in ("topic", "andrzej", "weronika", "assessment"):
                    if not _is_nonempty_string(difference.get(field)):
                        errors.append(f"{d_where}.{field} is required")
        unresolved = event.get("unresolved_questions")
        if not isinstance(unresolved, list) or any(not _is_nonempty_string(item) for item in unresolved):
            errors.append(f"{where}.unresolved_questions must be an array of non-empty strings")

        perspectives = event.get("perspectives")
        if not isinstance(perspectives, list):
            errors.append(f"{where}.perspectives must be an array")
            perspectives = []
        perspective_campaigns: set[str] = set()
        for p_index, perspective in enumerate(perspectives):
            p_where = f"{where}.perspectives[{p_index}]"
            if not isinstance(perspective, dict):
                errors.append(f"{p_where} must be an object")
                continue
            campaign = perspective.get("campaign_id")
            if campaign not in ALLOWED_CAMPAIGNS:
                errors.append(f"{p_where}.campaign_id is invalid: {campaign!r}")
            else:
                if campaign in perspective_campaigns:
                    errors.append(f"{where} has duplicate {campaign} perspective")
                perspective_campaigns.add(campaign)
            chapter_ids = perspective.get("source_chapters")
            if not isinstance(chapter_ids, list) or not chapter_ids:
                errors.append(f"{p_where}.source_chapters must be a non-empty array")
            else:
                for chapter_id in chapter_ids:
                    chapter = source_chapters.get(chapter_id)
                    if chapter is None:
                        errors.append(f"{p_where} references unknown chapter {chapter_id!r}")
                    elif chapter.get("campaign_id") != campaign:
                        errors.append(f"{p_where} references {chapter_id} from the wrong campaign")
                    elif chapter.get("content_role") != "MAIN_CAMPAIGN_CHAPTER":
                        errors.append(f"{p_where} references non-main chapter {chapter_id}")
            if not _is_nonempty_string(perspective.get("account_mode")):
                errors.append(f"{p_where}.account_mode is required")
            if not _is_nonempty_string(perspective.get("summary")):
                errors.append(f"{p_where}.summary is required")
            limitations = perspective.get("limitations")
            if not isinstance(limitations, list) or any(not _is_nonempty_string(item) for item in limitations):
                errors.append(f"{p_where}.limitations must be an array of non-empty strings")

        if perspective_campaigns != ALLOWED_CAMPAIGNS:
            errors.append(f"{where} must preserve both Andrzej and Weronika perspectives")

        refs = event.get("source_refs")
        if not isinstance(refs, list) or len(refs) < 2:
            errors.append(f"{where}.source_refs must contain at least two source references")
            refs = []
        ref_campaigns: set[str] = set()
        ref_chapters: set[str] = set()
        for r_index, source_ref in enumerate(refs):
            r_where = f"{where}.source_refs[{r_index}]"
            if not isinstance(source_ref, dict):
                errors.append(f"{r_where} must be an object")
                continue
            chapter_id = source_ref.get("chapter_id")
            campaign = source_ref.get("campaign_id")
            chapter = source_chapters.get(chapter_id)
            if campaign not in ALLOWED_CAMPAIGNS:
                errors.append(f"{r_where}.campaign_id is invalid")
            else:
                ref_campaigns.add(campaign)
            if chapter is None:
                errors.append(f"{r_where} references unknown chapter {chapter_id!r}")
            else:
                if chapter.get("campaign_id") != campaign:
                    errors.append(f"{r_where} campaign does not match chapter {chapter_id}")
                if chapter.get("content_role") != "MAIN_CAMPAIGN_CHAPTER":
                    errors.append(f"{r_where} references non-main chapter {chapter_id}")
                expected = chapter.get("source_pages_pdf") or {}
                pages = source_ref.get("source_pdf_pages")
                if not isinstance(pages, list) or len(pages) != 2 or any(type(v) is not int for v in pages):
                    errors.append(f"{r_where}.source_pdf_pages must be [start, end]")
                elif pages != [expected.get("start"), expected.get("end")]:
                    errors.append(f"{r_where}.source_pdf_pages does not match chapter register for {chapter_id}")
            if not _is_nonempty_string(source_ref.get("source_status")):
                errors.append(f"{r_where}.source_status is required")
            if not _is_nonempty_string(source_ref.get("account_mode")):
                errors.append(f"{r_where}.account_mode is required")
            if not _is_nonempty_string(source_ref.get("account_summary")):
                errors.append(f"{r_where}.account_summary is required")
            limitations = source_ref.get("limitations")
            if not isinstance(limitations, list) or any(not _is_nonempty_string(item) for item in limitations):
                errors.append(f"{r_where}.limitations must be an array of non-empty strings")
            if isinstance(chapter_id, str):
                ref_chapters.add(chapter_id)
        if ref_campaigns != ALLOWED_CAMPAIGNS:
            errors.append(f"{where}.source_refs must cover both campaigns")
        for perspective in perspectives:
            for chapter_id in perspective.get("source_chapters", []) if isinstance(perspective, dict) else []:
                if chapter_id not in ref_chapters:
                    errors.append(f"{where} perspective chapter {chapter_id} has no matching source_ref")

    if seen_months != sorted(seen_months):
        errors.append("events must be ordered chronologically by YYYY-MM")

    claims = timeline.get("disputed_claims")
    if not isinstance(claims, list):
        errors.append("disputed_claims must be an array")
        claims = []
    claim_ids: set[str] = set()
    for index, claim in enumerate(claims):
        where = f"disputed_claims[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{where} must be an object")
            continue
        claim_id = claim.get("id")
        if not _is_nonempty_string(claim_id) or claim_id in claim_ids:
            errors.append(f"{where}.id must be non-empty and unique")
        else:
            claim_ids.add(claim_id)
        errors.extend(_validate_date(
            (claim.get("claimed_date") or {}).get("value") if isinstance(claim.get("claimed_date"), dict) else None,
            (claim.get("claimed_date") or {}).get("precision") if isinstance(claim.get("claimed_date"), dict) else None,
            f"{where}.claimed_date"
        ))
        if claim.get("appearing_in_event") not in event_ids:
            errors.append(f"{where}.appearing_in_event references an unknown event")
        if claim.get("status") not in ALLOWED_CLAIM_STATUSES:
            errors.append(f"{where}.status must preserve the claim as unverified")
        if not _is_nonempty_string(claim.get("claim_summary")):
            errors.append(f"{where}.claim_summary is required")
        if not _is_nonempty_string(claim.get("handling_rule")):
            errors.append(f"{where}.handling_rule is required")
        chapter_ids = claim.get("source_chapters")
        if not isinstance(chapter_ids, list) or not chapter_ids:
            errors.append(f"{where}.source_chapters must be non-empty")
        else:
            for chapter_id in chapter_ids:
                chapter = source_chapters.get(chapter_id)
                if chapter is None:
                    errors.append(f"{where} references unknown chapter {chapter_id!r}")
                elif chapter.get("content_role") != "MAIN_CAMPAIGN_CHAPTER":
                    errors.append(f"{where} references non-main chapter {chapter_id}")

    return errors


def validate_coverage(coverage: dict[str, Any], timeline: dict[str, Any], register: dict[str, Any]) -> list[str]:
    """Validate all 140 chapter coverage rows and links against source files."""
    errors: list[str] = []
    chapters = coverage.get("chapters")
    if not isinstance(chapters, list):
        return ["coverage.chapters must be an array"]
    source_rows, source_errors = _index_source_chapters(register)
    errors.extend(source_errors)
    main_rows = {key: value for key, value in source_rows.items()
                 if value.get("content_role") == "MAIN_CAMPAIGN_CHAPTER"}
    if len(main_rows) != 140:
        errors.append("chapter register must contain exactly 140 main campaign chapters")
    coverage_by_id: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(chapters):
        where = f"coverage.chapters[{index}]"
        if not isinstance(row, dict):
            errors.append(f"{where} must be an object")
            continue
        chapter_id = row.get("chapter_id")
        if not _is_nonempty_string(chapter_id):
            errors.append(f"{where}.chapter_id must be non-empty")
            continue
        if chapter_id in coverage_by_id:
            errors.append(f"duplicate coverage chapter id {chapter_id}")
            continue
        coverage_by_id[chapter_id] = row
        source = main_rows.get(chapter_id)
        if source is None:
            errors.append(f"coverage references unknown or non-main chapter {chapter_id}")
            continue
        if row.get("campaign_id") != source.get("campaign_id"):
            errors.append(f"coverage campaign mismatch for {chapter_id}")
        expected_pages = [(source.get("source_pages_pdf") or {}).get("start"),
                          (source.get("source_pages_pdf") or {}).get("end")]
        if row.get("pdf_pages") != expected_pages:
            errors.append(f"coverage PDF range mismatch for {chapter_id}")
        if not isinstance(row.get("date_strings"), list) or not isinstance(row.get("exact_dates"), list):
            errors.append(f"coverage date fields must be arrays for {chapter_id}")
    if set(coverage_by_id) != set(main_rows):
        missing = sorted(set(main_rows) - set(coverage_by_id))
        extra = sorted(set(coverage_by_id) - set(main_rows))
        if missing:
            errors.append("coverage missing main chapters: " + ", ".join(missing))
        if extra:
            errors.append("coverage has non-main chapters: " + ", ".join(extra))

    events = timeline.get("events") if isinstance(timeline.get("events"), list) else []
    event_ids = {event.get("id") for event in events if isinstance(event, dict)}
    expected_links: dict[str, set[str]] = {chapter_id: set() for chapter_id in main_rows}
    for event in events:
        if not isinstance(event, dict):
            continue
        event_id = event.get("id")
        for perspective in event.get("perspectives", []):
            if not isinstance(perspective, dict):
                continue
            for chapter_id in perspective.get("source_chapters", []):
                if chapter_id in expected_links and isinstance(event_id, str):
                    expected_links[chapter_id].add(event_id)
    for chapter_id, row in coverage_by_id.items():
        links = row.get("linked_event_ids")
        if not isinstance(links, list) or any(not _is_nonempty_string(x) for x in links):
            errors.append(f"linked_event_ids must be an array of strings for {chapter_id}")
            continue
        if len(links) != len(set(links)):
            errors.append(f"duplicate linked event id for {chapter_id}")
        if set(links) - event_ids:
            errors.append(f"unknown linked event ids for {chapter_id}")
        if set(links) != expected_links.get(chapter_id, set()):
            errors.append(f"stale linked_event_ids for {chapter_id}")
        expected_status = ("PARTIAL_EVENT_ALIGNMENT_REVIEWED" if expected_links.get(chapter_id)
                           else "PENDING_CROSS_CAMPAIGN_ALIGNMENT")
        if row.get("alignment_status") != expected_status:
            errors.append(f"alignment_status mismatch for {chapter_id}")

    summary = coverage.get("summary")
    if not isinstance(summary, dict):
        errors.append("coverage.summary must be an object")
        summary = {}
    linked_count = sum(bool(links) for links in expected_links.values())
    expected_summary = {
        "chapters_with_at_least_one_event_link": linked_count,
        "chapters_pending_cross_campaign_alignment": 140 - linked_count,
    }
    for key, value in expected_summary.items():
        if summary.get(key) != value:
            errors.append(f"coverage.summary.{key} must equal {value}")
    if coverage.get("timeline_event_count") != len(events):
        errors.append("coverage.timeline_event_count must match timeline.events")

    candidates = coverage.get("exact_date_overlap_candidates")
    if not isinstance(candidates, list):
        errors.append("exact_date_overlap_candidates must be an array")
        candidates = []
    candidate_ids: set[str] = set()
    for index, candidate in enumerate(candidates):
        where = f"exact_date_overlap_candidates[{index}]"
        if not isinstance(candidate, dict):
            errors.append(f"{where} must be an object")
            continue
        candidate_id = candidate.get("candidate_id")
        if not _is_nonempty_string(candidate_id) or candidate_id in candidate_ids:
            errors.append(f"{where}.candidate_id must be non-empty and unique")
        else:
            candidate_ids.add(candidate_id)
        pair = candidate.get("source_chapters")
        if not isinstance(pair, list) or len(pair) != 2:
            errors.append(f"{where}.source_chapters must contain two chapter ids")
            continue
        left, right = pair
        if left not in main_rows or right not in main_rows:
            errors.append(f"{where} references unknown or non-main chapters")
            continue
        if main_rows[left].get("campaign_id") == main_rows[right].get("campaign_id"):
            errors.append(f"{where} must compare different campaigns")
        status = candidate.get("status")
        linked_to = candidate.get("linked_event_id")
        if status == "LINKED_TO_REGISTERED_EVENT":
            matching = [
                event for event in events
                if any(left in p.get("source_chapters", []) for p in event.get("perspectives", [])
                       if isinstance(p, dict))
                and any(right in p.get("source_chapters", []) for p in event.get("perspectives", [])
                        if isinstance(p, dict))
            ]
            if linked_to not in {event.get("id") for event in matching}:
                errors.append(f"{where}.linked_event_id does not connect both chapters")
        elif status in {"PENDING_SOURCE_PASSAGE_COMPARISON", "RELATED_SEQUENCE_NOT_SAME_SCENE", "RESOLVED_NO_SHARED_SCENE"}:
            if linked_to is not None:
                errors.append(f"{where} unresolved or non-shared candidate must have null linked_event_id")
            if not _is_nonempty_string(candidate.get("resolution_note")):
                errors.append(f"{where}.resolution_note is required")
        else:
            errors.append(f"{where}.status is unsupported")
    expected_candidate_summary = {
        "exact_date_overlap_candidates": len(candidates),
        "candidates_linked": sum(x.get("status") == "LINKED_TO_REGISTERED_EVENT" for x in candidates),
        "candidates_pending_source_review": sum(x.get("status") == "PENDING_SOURCE_PASSAGE_COMPARISON" for x in candidates),
        "candidates_related_sequence": sum(x.get("status") == "RELATED_SEQUENCE_NOT_SAME_SCENE" for x in candidates),
        "candidates_resolved_no_shared_scene": sum(x.get("status") == "RESOLVED_NO_SHARED_SCENE" for x in candidates),
    }
    for key, value in expected_candidate_summary.items():
        if summary.get(key) != value:
            errors.append(f"coverage.summary.{key} must equal {value}")
    return errors


def validate_files(
    timeline_path: Path,
    register_path: Path,
    coverage_path: Path | None = None,
) -> list[str]:
    try:
        timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot load timeline JSON: {exc}"]
    try:
        register = json.loads(register_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot load chapter register JSON: {exc}"]
    errors = validate_timeline(timeline, register)
    if coverage_path is not None:
        try:
            coverage = json.loads(coverage_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return errors + [f"cannot load coverage JSON: {exc}"]
        errors.extend(validate_coverage(coverage, timeline, register))
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    timeline_path = root / "data" / "perspective_timeline.json"
    register_path = root / "data" / "chapter_register.json"
    coverage_path = root / "data" / "perspective_timeline_coverage.json"
    errors = validate_files(timeline_path, register_path, coverage_path)
    if errors:
        print("SRC-003 TIMELINE VALIDATION: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("SRC-003 TIMELINE VALIDATION: PASS")
    timeline = json.loads(timeline_path.read_text(encoding="utf-8"))
    print(f"Events: {len(timeline['events'])}")
    print(f"Disputed claims kept separate: {len(timeline['disputed_claims'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
