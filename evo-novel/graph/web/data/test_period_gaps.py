#!/usr/bin/env python3
"""Info7: period uncertainty present; story period_ids hit earth_state."""
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))


class TestPeriodGaps(unittest.TestCase):
    def test_every_ecology_has_uncertainty_list(self):
        with open(os.path.join(HERE, "period_ecology.json"), encoding="utf-8") as f:
            eco = json.load(f)
        periods = eco.get("periods", eco)
        missing = []
        for k, v in periods.items():
            if not isinstance(v, dict):
                continue
            u = v.get("uncertainty")
            if not isinstance(u, list):
                missing.append(k)
        self.assertEqual(missing, [])

    def test_story_period_ids_in_earth_state(self):
        with open(os.path.join(ROOT, "evo-novel", "graph", "index.json"), encoding="utf-8") as f:
            idx = json.load(f)
        with open(os.path.join(HERE, "earth_state.json"), encoding="utf-8") as f:
            st = json.load(f)
        ids = {p["id"] for p in st["periods"]}
        miss = [n["id"] for n in idx["nodes"] if n.get("period_id") not in ids]
        self.assertEqual(miss, [])


if __name__ == "__main__":
    unittest.main()
