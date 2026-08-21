#!/usr/bin/env python3
"""Tests for story-graph tree hooks (Info1 / Info5)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import index_tree_hooks as hooks  # noqa: E402


class TestIndexTreeHooks(unittest.TestCase):
    def test_every_node_has_valid_hook(self):
        errs = hooks.all_hook_errors()
        self.assertEqual(errs, [], msg="\n".join(errs))

    def test_period_ids_exist(self):
        periods = hooks.period_ids()
        self.assertIn("cambrian", periods)
        self.assertIn("hadean", periods)
        self.assertGreaterEqual(len(periods), 20)

    def test_story_names_have_intros(self):
        missing = hooks.intro_gaps()
        self.assertEqual(missing, [], msg="missing intros: " + ", ".join(missing))

    def test_aside_paths_exist(self):
        index = hooks.load_json(hooks.INDEX)
        root = os.path.dirname(hooks.INDEX)
        missing = []
        asides = 0
        for n in index.get("nodes", []):
            if n.get("kind") != "aside":
                continue
            asides += 1
            rel = n.get("path") or ""
            if not rel or not os.path.isfile(os.path.join(root, rel)):
                missing.append(n.get("id", "?"))
        self.assertGreaterEqual(asides, 6)
        self.assertEqual(missing, [], msg="aside path missing: " + ", ".join(missing))


if __name__ == "__main__":
    unittest.main()
