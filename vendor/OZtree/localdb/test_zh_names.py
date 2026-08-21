#!/usr/bin/env python3
"""Chinese vernacular injection: first vernacular_by_ott row is label_zh."""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import oz_local_api as api  # noqa: E402

CYANO_OTT = 877769
CYANO_ZH = "蓝细菌"


class ZhInject(unittest.TestCase):
    def setUp(self):
        self._old_db = api.DB_PATH
        self._old_zh = api._ZH_BY_OTT
        tmp = tempfile.mkdtemp()
        api.DB_PATH = os.path.join(tmp, "t.sqlite")
        if getattr(api._local, "conn", None) is not None:
            try:
                api._local.conn.close()
            except Exception:
                pass
            api._local.conn = None
        api.init_db()
        api._ZH_BY_OTT = {str(CYANO_OTT): CYANO_ZH}
        row = [None] * 22
        row[0] = 1
        row[1] = CYANO_OTT
        row[4] = "Cyanobacteria"
        c = api.db()
        c.execute(
            "INSERT INTO node(id,ott,row) VALUES(?,?,?)",
            (1, CYANO_OTT, json.dumps(row)),
        )
        c.execute(
            "INSERT INTO vern_ott(ott,vern) VALUES(?,?)",
            (CYANO_OTT, "cyanobacteria"),
        )
        c.commit()

    def tearDown(self):
        api.DB_PATH = self._old_db
        api._ZH_BY_OTT = self._old_zh
        if getattr(api._local, "conn", None) is not None:
            try:
                api._local.conn.close()
            except Exception:
                pass
            api._local.conn = None

    def test_cyano_vernacular_is_zh(self):
        got = api.assemble(["1"], [], offline=True)
        vern = [v for o, v in got["vernacular_by_ott"] if int(o) == CYANO_OTT]
        self.assertTrue(vern, "missing cyano vernacular")
        self.assertEqual(vern[0], CYANO_ZH)
        self.assertNotIn("cyanobacteria", vern)


if __name__ == "__main__":
    unittest.main()
