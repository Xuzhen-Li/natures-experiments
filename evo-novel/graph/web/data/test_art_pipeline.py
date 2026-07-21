#!/usr/bin/env python3
"""Acceptance tests for art.pipeline (design §6)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from art import ART_VER
from art.motifs_emblem import emblem_kind, scene_emblem
from art.motifs_event import event_motif
from art.motifs_period import PERIOD_PALETTE, scene_period
from art.primitives import EM, PACK_JSON, seed_for


class TestArtPipeline(unittest.TestCase):
    def test_art_ver(self):
        self.assertEqual(ART_VER, "2.0.0")

    def test_seed_stable(self):
        a, b = seed_for("period:cambrian"), seed_for("period:cambrian")
        self.assertEqual(a.random(), b.random())

    def test_kind_traps(self):
        self.assertEqual(emblem_kind({"id": "luca"}), "cell")
        self.assertEqual(emblem_kind({"id": "bac", "clade": "bac", "label_zh": "细菌域"}), "cell")
        self.assertEqual(emblem_kind({"id": "plantae", "clade": "plantae"}), "leaf")
        self.assertEqual(emblem_kind({"id": "fungi", "clade": "fungi"}), "mushroom")

    def test_emblems_differ_same_clade(self):
        a = scene_emblem(
            {"id": "rosa", "label_en": "Rosa", "clade": "plantae", "rank": "genus"},
            seed_for("emblem:rosa"),
        )
        b = scene_emblem(
            {"id": "quercus", "label_en": "Quercus", "clade": "plantae", "rank": "genus"},
            seed_for("emblem:quercus"),
        )
        self.assertEqual(a.size, (EM, EM))
        self.assertNotEqual(list(a.getdata()), list(b.getdata()))

    def test_event_motif(self):
        self.assertEqual(event_motif({"id": "moon-impact", "label_en": "Moon"}), "impact")
        self.assertEqual(event_motif({"id": "goe", "label_en": "Great Oxidation"}), "oxygen")

    def test_all_period_themes(self):
        for pid in PERIOD_PALETTE:
            im = scene_period(pid, seed_for("period:" + pid))
            self.assertEqual(im.size, (200, 150), pid)

    def test_pack_art_files_if_present(self):
        if not PACK_JSON.exists():
            self.skipTest("no pack")
        pack = json.loads(PACK_JSON.read_text(encoding="utf-8"))
        art = pack.get("meta", {}).get("art") or {}
        if art.get("version") != ART_VER:
            self.skipTest("pack not yet regenerated at " + ART_VER)
        web = PACK_JSON.parents[1]  # graph/web
        missing = []
        for n in pack.get("tree_nodes") or []:
            t = n.get("thumb")
            if t and not (web / t).exists():
                missing.append(t)
        for e in pack.get("events") or []:
            t = e.get("art")
            if t and not (web / t).exists():
                missing.append(t)
        self.assertEqual(missing[:5], [], f"missing files e.g. {missing[:5]}")
        self.assertEqual(art.get("emblems"), len(pack["tree_nodes"]))


if __name__ == "__main__":
    unittest.main()
