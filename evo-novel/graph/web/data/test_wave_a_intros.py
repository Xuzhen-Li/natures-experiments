#!/usr/bin/env python3
"""Wave A intros: 80–220 汉字 and page-level sources."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"
INDEX = ROOT / "evo-novel" / "graph" / "index.json"


def nzh(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


class WaveAIntros(unittest.TestCase):
    def test_wave_a_length_and_sources(self):
        intros = json.loads(INTRO.read_text(encoding="utf-8"))["by_name"]
        names = {
            n["scientific_name"].lower()
            for n in json.loads(INDEX.read_text(encoding="utf-8"))["nodes"]
            if n.get("scientific_name")
        }
        self.assertGreaterEqual(len(names), 18)
        for name in names:
            rec = intros[name]
            z = nzh(rec["zh"])
            ew = len(rec["en"].split())
            self.assertGreaterEqual(z, 80, name)
            self.assertLessEqual(z, 220, name)
            self.assertGreaterEqual(ew, 40, name)
            self.assertLessEqual(ew, 120, name)
            src = rec.get("sources") or []
            self.assertTrue(src, name)
            self.assertTrue(
                any("openstax.org" in s or "evolution.berkeley.edu" in s
                    or "learn.genetics.utah.edu" in s or "eol.org/pages/" in s
                    for s in src),
                name + " needs a page-level S/A URL",
            )
            lab = rec.get("label_zh") or ""
            self.assertGreaterEqual(nzh(lab), 1, name + " label_zh")
            self.assertLessEqual(nzh(lab), 8, name + " label_zh")


if __name__ == "__main__":
    unittest.main()
