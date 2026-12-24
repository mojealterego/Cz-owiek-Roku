import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class WeronikaCampaignDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = json.loads((ROOT / "data" / "weronika_chapter_index.json").read_text(encoding="utf-8"))
        cls.opening = json.loads((ROOT / "data" / "weronika_ch01.json").read_text(encoding="utf-8"))

    def test_index_has_seventy_main_chapters_and_three_supplemental(self):
        self.assertEqual(self.index["core_chapters"], 70)
        self.assertEqual(len(self.index["chapters"]), 73)
        self.assertEqual([x["number"] for x in self.index["chapters"]], list(range(1, 74)))
        self.assertEqual([x["number"] for x in self.index["chapters"] if x["act"] == "AKT ŁASKI"], [71, 72, 73])

    def test_act_boundaries_match_book_contents(self):
        chapters = self.index["chapters"]
        self.assertTrue(all(x["act"] == "I" for x in chapters[0:14]))
        self.assertTrue(all(x["act"] == "II" for x in chapters[14:41]))
        self.assertTrue(all(x["act"] == "III" for x in chapters[41:62]))
        self.assertTrue(all(x["act"] == "IV" for x in chapters[62:70]))

    def test_only_first_chapter_is_marked_as_greybox_slice(self):
        self.assertEqual(self.index["chapters"][0]["implementation_status"], "GREYBOX_SLICE_PENDING_RUNTIME_TEST")
        self.assertTrue(all(x["implementation_status"] == "NOT_IMPLEMENTED" for x in self.index["chapters"][1:]))

    def test_chapter_one_source_and_canonical_beats(self):
        self.assertEqual(self.opening["source"]["status"], "SOURCE_VERIFIED")
        self.assertEqual(self.opening["source"]["pdf_pages"], list(range(20, 29)))
        beat_ids = [x["id"] for x in self.opening["canonical_beats"]]
        self.assertEqual(beat_ids, [f"WER-CH01-B{i:02d}" for i in range(1, 8)])
        self.assertEqual(self.opening["canonical_beats"][0]["source_pdf_page"], 21)
        self.assertEqual(self.opening["canonical_beats"][-1]["source_pdf_page"], 28)

    def test_choice_branches_converge_without_changing_canonical_outcome(self):
        choice = self.opening["choice"]
        self.assertEqual(choice["options"], ["OBSERVE_STAGE", "FOCUS_ON_ZUZIA"])
        self.assertTrue(choice["canonical_outcome_locked"])
        self.assertEqual(choice["convergence"], "WER-CH01-B06")

if __name__ == "__main__":
    unittest.main()
