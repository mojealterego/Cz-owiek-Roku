"""Evidence-first E2E acceptance gate for THE BETTER NARATIVE."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

ANDRZEJ_CHAPTERS = 70
WERONIKA_CORE_CHAPTERS = 70
WERONIKA_SUPPLEMENTAL_CHAPTERS = 3
WERONIKA_CHAPTERS = WERONIKA_CORE_CHAPTERS + WERONIKA_SUPPLEMENTAL_CHAPTERS
CAMPAIGN_CHAPTERS = {"andrzej": ANDRZEJ_CHAPTERS, "weronika": WERONIKA_CHAPTERS}
TOTAL_CHAPTERS = 70  # Compatibility alias: Andrzej's four-act book.
TOTAL_REQUIRED_CHAPTERS = sum(CAMPAIGN_CHAPTERS.values())
ACTS = {"I": (1, 14), "II": (15, 41), "III": (42, 62), "IV": (63, 70)}
MANDATORY = (
    "chapters", "world_1_to_1", "historical_locations",
    "approved_book_assets", "child_recordings_and_consent",
    "art_animation", "bilingual_content", "three_dlc",
    "physical_android_qa", "mobile_performance",
    "release_signed_apk", "privacy_legal_review",
)
EVIDENCE = "release/evidence"


def _load(path: Path) -> dict[str, Any] | None:
    if not path.is_file() or path.stat().st_size > 64 * 1024:
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeError, OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _manually_accepted(document: Any, key: str) -> bool:
    if not isinstance(document, dict):
        return False
    return (
        document.get("gate") == key
        and document.get("status") == "APPROVED"
        and isinstance(document.get("reviewer"), str)
        and len(document["reviewer"].strip()) >= 4
        and isinstance(document.get("evidence_url"), str)
        and document["evidence_url"].startswith("https://")
        and len(document["evidence_url"]) > 18
        and isinstance(document.get("verified_utc"), str)
        and bool(re.fullmatch(
            r"20[0-9]{2}-[01][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9]Z",
            document["verified_utc"],
        ))
    )


def _valid_index(document: Any, campaign: str) -> bool:
    if not isinstance(document, dict):
        return False
    chapters = document.get("chapters")
    if not isinstance(chapters, list) or len(chapters) != CAMPAIGN_CHAPTERS[campaign]:
        return False
    if [item.get("number") for item in chapters if isinstance(item, dict)] != list(
        range(1, CAMPAIGN_CHAPTERS[campaign] + 1)
    ):
        return False
    if campaign == "andrzej":
        return document.get("total_chapters") == ANDRZEJ_CHAPTERS
    supplemental = document.get("supplemental_act")
    return (
        document.get("core_chapters") == WERONIKA_CORE_CHAPTERS
        and isinstance(supplemental, dict)
        and supplemental.get("chapters") == [71, 72, 73]
        and all(chapters[index].get("act") == "AKT ŁASKI" for index in (70, 71, 72))
    )


def _chapter_paths(root: Path, campaign: str, number: int) -> tuple[Path, Path, str, str]:
    if campaign == "andrzej":
        return (
            root / "godot" / "scenes" / "chapters" / f"ch_{number:02d}.tscn",
            root / EVIDENCE / "chapters" / f"CH{number:02d}.json",
            f"chapter_{number:02d}",
            f"AND-CH{number:02d}",
        )
    return (
        root / "godot" / "scenes" / "campaigns" / "weronika" / "chapters" / f"ch_{number:02d}.tscn",
        root / EVIDENCE / "campaigns" / "weronika" / "chapters" / f"WER-CH{number:02d}.json",
        f"weronika_chapter_{number:02d}",
        f"WER-CH{number:02d}",
    )


def inspect(root: Path) -> dict[str, Any]:
    root = root.resolve()
    godot = root / "godot"
    fixture = godot / "scenes" / "main.tscn"
    main_path = godot / "scripts" / "main.gd"
    state_path = godot / "scripts" / "narrative_state.gd"
    main_source = main_path.read_text(encoding="utf-8") if main_path.is_file() else ""
    state_source = state_path.read_text(encoding="utf-8") if state_path.is_file() else ""
    andrzej_demo = (
        fixture.is_file() and bool(main_source) and bool(state_source)
        and "func _enter_world()" in main_source
        and "func _commit_choice(" in main_source
        and "CAMERA" in state_source
    )
    weronika_manifest = _load(root / "data" / "weronika_ch01.json")
    weronika_demo = (
        andrzej_demo
        and "weronika_inspect_locations" in main_source
        and "OBSERVE_STAGE" in state_source
        and isinstance(weronika_manifest, dict)
        and weronika_manifest.get("chapter_id") == "WER-CH01"
    )

    indexes = {
        "andrzej": _load(root / "data" / "chapter_index.json"),
        "weronika": _load(root / "data" / "weronika_chapter_index.json"),
    }
    index_validity = {
        campaign: _valid_index(indexes[campaign], campaign)
        for campaign in CAMPAIGN_CHAPTERS
    }

    historical = root / "docs" / "WORLD_1_TO_1_SPECIFICATION.md"
    map_sources = [
        godot / "data" / "world" / "cieszyn_rynek_osm_2026" / "manifest.json",
        godot / "data" / "world" / "cesky_tesin_center_osm_2026" / "manifest.json",
    ]
    manifest_status: list[dict[str, Any]] = []
    for path in map_sources:
        entry = _load(path)
        if entry is None:
            continue
        manifest_status.append({
            "city_id": entry.get("city_id"),
            "source_features": entry.get("source_features"),
            "tile_count": entry.get("tile_count"),
            "source_year": entry.get("historical_year"),
            "history_verified": entry.get("facades_historical_status") == "VERIFIED",
            "terrain_available": entry.get("terrain_status") not in (None, "", "MISSING"),
        })

    approved_by_campaign: dict[str, list[str]] = {key: [] for key in CAMPAIGN_CHAPTERS}
    for campaign, total in CAMPAIGN_CHAPTERS.items():
        for number in range(1, total + 1):
            scene, evidence, evidence_key, label = _chapter_paths(root, campaign, number)
            if scene.is_file() and _manually_accepted(_load(evidence), evidence_key):
                approved_by_campaign[campaign].append(label)
    approved_count_by_campaign = {key: len(value) for key, value in approved_by_campaign.items()}
    approved_total = sum(approved_count_by_campaign.values())
    approved_labels = approved_by_campaign["andrzej"] + approved_by_campaign["weronika"]

    gates: dict[str, dict[str, Any]] = {}
    for gate in MANDATORY:
        document = _load(root / EVIDENCE / f"{gate}.json")
        manually = _manually_accepted(document, gate)
        technical = True
        if gate == "chapters":
            technical = (
                all(index_validity.values())
                and approved_count_by_campaign == CAMPAIGN_CHAPTERS
            )
        elif gate == "world_1_to_1":
            technical = bool(historical.is_file() and len(manifest_status) >= 2
                and all(v["history_verified"] and v["terrain_available"] for v in manifest_status))
        elif gate == "release_signed_apk":
            technical = (root / "release" / "verified_release_sha256.txt").is_file()
        elif gate in ("physical_android_qa", "mobile_performance"):
            technical = (root / EVIDENCE / "physical_android_qa.json").is_file()
        gates[gate] = {
            "status": "PASS" if (manually and technical) else "BLOCKED",
            "human_review_present": manually,
            "technical_evidence_present": technical,
        }
    blocked = [key for key, value in gates.items() if value["status"] == "BLOCKED"]
    greybox_by_campaign = {
        "andrzej": 1 if andrzej_demo else 0,
        "weronika": 1 if weronika_demo else 0,
    }
    return {
        "schema_version": 2,
        "project": "THE_BETTER_NARATIVE",
        "assessment_kind": "EVIDENCE_BASED_DUAL_CAMPAIGN_RELEASE_GATE",
        "ready_for_production": not blocked,
        "status": "READY_FOR_HUMAN_RELEASE_REVIEW" if not blocked else "NOT_READY",
        "chapter_count_required": TOTAL_REQUIRED_CHAPTERS,
        "chapter_count_required_by_campaign": CAMPAIGN_CHAPTERS,
        "chapter_3d_greybox_count": sum(greybox_by_campaign.values()),
        "chapter_3d_greybox_count_by_campaign": greybox_by_campaign,
        "chapter_production_approved_count": approved_total,
        "chapter_production_approved_count_by_campaign": approved_count_by_campaign,
        "chapter_production_approved": approved_labels,
        "campaign_index_validity": index_validity,
        "source_basemap_fragments": manifest_status,
        "source_data_full_city_verified": bool(manifest_status and all(
            v["history_verified"] and v["terrain_available"] for v in manifest_status)),
        "gates": gates,
        "blocked_gate_count": len(blocked),
        "blocked_gates": blocked,
        "note": (
            "Both campaign indices and all 143 individual production scenes are required: "
            "70 Andrzej chapters and 73 Weronika chapters including Akt Łaski. "
            "A green assessment is not a physical-device benchmark or final release approval. "
            "APPROVED evidence URLs still require independent human verification."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    report = inspect(args.repo_root)
    encoded = json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(encoded, encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
