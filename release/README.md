# Release E2E — evidence-based acceptance

**No release is authorized by a green CI check alone.** Green CI means only that the gate assessment tool and present stage tests passed.

Run `python -m release.e2e_gate --repo-root . --out /tmp/moty_e2e_status.json`.
Unit tests: `python -m unittest release.test_e2e_gate -v`.

## Acceptance controls
The report separates **technical greyboxes** from chapter-by-chapter **approved production**. It requires **143** production scenes: 70 for Andrzej and 73 for Weronika (70 core chapters plus the three-chapter Akt Łaski). Andrzej scenes use `godot/scenes/chapters/ch_NN.tscn` with reviewed evidence at `release/evidence/chapters/CHNN.json`. Weronika scenes use `godot/scenes/campaigns/weronika/chapters/ch_NN.tscn` with reviewed evidence at `release/evidence/campaigns/weronika/chapters/WER-CHNN.json`. Both campaign indexes must be valid; completing only Andrzej cannot pass. Other gates include world geometry and historical validation, approved book excerpts, children's recordings/permissions, finished art, full bilingual content, 3 DLC, Android device QA and FPS/RAM, signed release APK and privacy/licensing review.

Evidence file format (not provided with approved values):
```json
{
  "gate": "world_1_to_1",
  "status": "APPROVED",
  "reviewer": "Full identity of human reviewer",
  "evidence_url": "https://trusted-system.example.org/review/123",
  "verified_utc": "2026-10-21T10:00:00Z"
}
```

Reviewers must independently verify claims, signed artifacts, provenance, dates and performance. The gate only performs a schema/file check; it does not cryptographically authenticate remote evidence URLs. Never invent `APPROVED` records or publish private material. A fully green report still requires a final independent human release review.

## Current state
CH01 is a mobile-compatible Andrzej greybox; WER-CH01 has a first source-mapped interaction slice. Both still require runtime and device acceptance. The Android artifact is a **debug** build. There are no accepted production chapters for both campaigns (70 Andrzej + 73 Weronika) or verified historical full 1:1 cities. No physical Android benchmark or release-signed APK is present. Therefore production readiness is **NOT_READY**, regardless of debug APK success.
