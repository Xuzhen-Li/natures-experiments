#!/usr/bin/env python3
"""Compat tests → art package."""
from __future__ import annotations

import unittest

from art.motifs_emblem import emblem_kind, scene_emblem
from art.motifs_event import event_motif
from art.motifs_period import PERIOD_PALETTE, scene_period
from art.primitives import EM, PW, PH, seed_for


class TestPixelArtCompat(unittest.TestCase):
    def test_seed_stable(self):
        a, b = seed_for("period:cambrian"), seed_for("period:cambrian")
        self.assertEqual(a.random(), b.random())

    def test_period_scene_size(self):
        im = scene_period("jurassic", seed_for("period:jurassic"))
        self.assertEqual(im.size, (PW, PH))

    def test_event_motif_oxygen(self):
        self.assertEqual(event_motif({"id": "goe", "label_en": "Great Oxidation"}), "oxygen")

    def test_event_motif_impact(self):
        self.assertEqual(event_motif({"id": "moon-impact", "label_zh": "月球形成"}), "impact")

    def test_emblem_kind_bird(self):
        self.assertEqual(
            emblem_kind({"id": "passeriformes", "clade": "aves", "label_en": "songbirds"}),
            "bird",
        )

    def test_emblem_rgba(self):
        im = scene_emblem({"id": "bac", "clade": "bac", "color": "#50b478"}, seed_for("emblem:bac"))
        self.assertEqual(im.size, (EM, EM))
        self.assertEqual(im.mode, "RGBA")

    def test_emblems_differ_same_clade(self):
        a = scene_emblem(
            {"id": "rosa", "label_en": "Rosa", "clade": "plantae", "rank": "genus"},
            seed_for("emblem:rosa"),
        )
        b = scene_emblem(
            {"id": "quercus", "label_en": "Quercus", "clade": "plantae", "rank": "genus"},
            seed_for("emblem:quercus"),
        )
        self.assertNotEqual(list(a.getdata()), list(b.getdata()))
        from art.primitives import mono_letters
        self.assertEqual(len(mono_letters({"id": "rosa"})), 3)
        self.assertNotEqual(mono_letters({"id": "rosa"}), mono_letters({"id": "quercus"}))

    def test_all_period_keys_paint(self):
        for pid in PERIOD_PALETTE:
            im = scene_period(pid, seed_for("period:" + pid))
            self.assertEqual(im.size, (PW, PH), pid)


if __name__ == "__main__":
    unittest.main()
