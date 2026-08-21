#!/usr/bin/env python3
"""Info8: 27 globe textures exist on disk (cryogenian/ediacaran included)."""
import json
import os
import unittest
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
GLOBE = os.path.join(ROOT, "vendor", "ancient-earth")
EVO_BASE = os.environ.get("EVO_BASE", "http://127.0.0.1:8790")


class TestTextures(unittest.TestCase):
    def test_all_period_textures_exist(self):
        with open(os.path.join(HERE, "earth_state.json"), encoding="utf-8") as f:
            st = json.load(f)
        missing = []
        ids = []
        for p in st["periods"]:
            ids.append(p["id"])
            tex = p.get("texture")
            if not tex:
                missing.append(p["id"] + ":no-texture")
                continue
            path = os.path.join(GLOBE, tex)
            if not os.path.isfile(path):
                missing.append(p["id"] + ":" + tex)
        self.assertGreaterEqual(len(ids), 27)
        self.assertIn("cryogenian", ids)
        self.assertIn("ediacaran", ids)
        self.assertEqual(missing, [], msg="missing files: " + ", ".join(missing))

    def test_textures_http_200_via_serve_evo(self):
        with open(os.path.join(HERE, "earth_state.json"), encoding="utf-8") as f:
            st = json.load(f)
        try:
            urllib.request.urlopen(EVO_BASE + "/", timeout=2)
        except (urllib.error.URLError, TimeoutError, OSError):
            self.skipTest("serve_evo not running at " + EVO_BASE)
        bad = []
        must = {"cryogenian": False, "ediacaran": False}
        for p in st["periods"]:
            url = EVO_BASE.rstrip("/") + "/vendor/ancient-earth/" + p["texture"]
            try:
                with urllib.request.urlopen(url, timeout=5) as r:
                    if r.status != 200:
                        bad.append(p["id"] + ":" + str(r.status))
            except Exception as e:
                bad.append(p["id"] + ":" + str(e))
            if p["id"] in must:
                must[p["id"]] = True
        self.assertTrue(must["cryogenian"] and must["ediacaran"])
        self.assertEqual(bad, [], msg="GET fail: " + ", ".join(bad))


if __name__ == "__main__":
    unittest.main()
