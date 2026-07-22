#!/usr/bin/env python3
"""Verify the local assembler reproduces upstream node_details for the same ids.

Strategy: fetch a live batch from onezoom, ingest it, then assemble from SQLite
(offline=True) and compare the important content sets. We compare as sets/dicts
because ordering is not contractual.
"""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# use a throwaway DB for the test
tmp = tempfile.mkdtemp()
import oz_local_api as api  # noqa: E402
api.DB_PATH = os.path.join(tmp, "test.sqlite")
api._local.__dict__.clear()
api.init_db()

NODE_IDS = [1, 2, 3]
LEAF_IDS = [1, 2, 3, 4, 5]


def as_map(rows, id_idx):
    return {r[id_idx]: r for r in rows}


def main():
    up = api._fetch_upstream(NODE_IDS, LEAF_IDS)
    assert up, "no upstream response (network?)"
    api.ingest(up)

    got = api.assemble([str(i) for i in NODE_IDS], [str(i) for i in LEAF_IDS], offline=True)

    # column headers come from the empty/header call, not the batch call
    hdr = api._fetch_upstream([], [])

    checks = []

    # 1) column headers identical to upstream header call
    for k in ("colnames_nodes", "colnames_leaves", "colnames_images", "colnames_reservations"):
        checks.append((k, hdr.get(k) == got.get(k)))

    # 2) every requested node id present with identical row
    up_nodes = as_map(up.get("nodes", []), 0)
    got_nodes = as_map(got.get("nodes", []), 0)
    nodes_ok = all(nid in got_nodes and got_nodes[nid] == up_nodes[nid] for nid in up_nodes)
    checks.append(("nodes rows match", nodes_ok))

    # 3) every requested leaf id present with identical row (subset: upstream also
    #    returns representative leaves for nodes; we must contain at least those)
    up_leaves = as_map(up.get("leaves", []), 0)
    got_leaves = as_map(got.get("leaves", []), 0)
    leaves_ok = all(lid in got_leaves and got_leaves[lid] == up_leaves[lid] for lid in up_leaves)
    checks.append(("leaves rows superset", leaves_ok))

    # 4) vernacular_by_ott / iucn / pic content sets match for the otts upstream returned
    def set_of(rows):
        return {tuple(r) for r in rows}

    for k in ("vernacular_by_ott", "leafIucn"):
        up_set = set_of(up.get(k, []))
        got_set = set_of(got.get(k, []))
        checks.append((k + " superset", up_set.issubset(got_set)))

    # pics: compare by ott->row
    up_pic = {r[0]: r for r in up.get("leafPic", [])}
    got_pic = {r[0]: r for r in got.get("leafPic", [])}
    pic_ok = all(o in got_pic and got_pic[o] == up_pic[o] for o in up_pic)
    checks.append(("leafPic match", pic_ok))

    ok = all(v for _, v in checks)
    for name, v in checks:
        print(("PASS " if v else "FAIL ") + name)
    print("\nRESULT:", "ALL PASS" if ok else "FAILURES PRESENT")
    print("db rows -> nodes:%d leaves:%d vern_ott:%d iucn:%d pic:%d" % (
        api.db().execute("SELECT count(*) FROM node").fetchone()[0],
        api.db().execute("SELECT count(*) FROM leaf").fetchone()[0],
        api.db().execute("SELECT count(*) FROM vern_ott").fetchone()[0],
        api.db().execute("SELECT count(*) FROM iucn").fetchone()[0],
        api.db().execute("SELECT count(*) FROM pic").fetchone()[0],
    ))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
