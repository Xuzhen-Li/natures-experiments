#!/usr/bin/env python3
"""Wave B batch 3: length, page-level sources, label_zh."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"

BATCH3 = (
    "firmicutes",
    "euryarchaeota",
    "tardigrada",
    "chelicerata",
    "crustacea",
    "hexapoda",
    "foraminifera",
    "radiolaria",
    "pinophyta",
    "angiospermae",
)


def nzh(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


class WaveBBatch3(unittest.TestCase):
    def test_batch3_length_and_sources(self):
        intros = json.loads(INTRO.read_text(encoding="utf-8"))["by_name"]
        for name in BATCH3:
            rec = intros[name]
            z = nzh(rec["zh"])
            ew = len(rec["en"].split())
            self.assertGreaterEqual(z, 80, name)
            self.assertLessEqual(z, 220, name)
            self.assertGreaterEqual(ew, 40, name)
            self.assertLessEqual(ew, 120, name)
            src = rec.get("sources") or []
            self.assertTrue(
                any("openstax.org/books/" in s for s in src),
                name + " needs OpenStax page URL",
            )
            lab = rec.get("label_zh") or ""
            self.assertGreaterEqual(nzh(lab), 1, name + " label_zh")
            self.assertLessEqual(nzh(lab), 8, name + " label_zh")

    def test_rhyacian_dest_ready(self):
        intros = json.loads(INTRO.read_text(encoding="utf-8"))["by_name"]
        rec = intros["firmicutes"]
        self.assertEqual(rec.get("period_hint"), "rhyacian")
        self.assertGreaterEqual(nzh(rec["zh"]), 80)
        self.assertTrue(any("openstax.org/books/" in s for s in rec.get("sources") or []))


if __name__ == "__main__":
    unittest.main()
