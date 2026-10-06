#!/usr/bin/env python3
"""Explore product audit: FAIL blocks ship; WARN is Wave B leftover."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
WEB = HERE.parent
GLOBE = ROOT / "vendor" / "ancient-earth"
INTROS = ROOT / "vendor" / "OZtree" / "taxon_intros.json"
INDEX = ROOT / "evo-novel" / "graph" / "index.json"

PAGE_SRC = re.compile(
    r"openstax\.org/books/|evolution\.berkeley\.edu/evolution-101|"
    r"eol\.org/pages/|learn\.genetics\.utah\.edu/content/|"
    r"education\.nationalgeographic\.org/resource/|"
    r"stratigraphy\.org/(chart|news)"
)
HAN = re.compile(r"[\u4e00-\u9fff]")

FAIL: list[str] = []
WARN: list[str] = []


def nzh(s: str) -> int:
    return len(HAN.findall(s or ""))


def intro_ready(rec: dict) -> bool:
    if nzh(rec.get("zh") or "") < 80:
        return False
    ew = len((rec.get("en") or "").split())
    if ew < 40:
        return False
    return any(PAGE_SRC.search(u or "") for u in rec.get("sources") or [])


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def check_chrome() -> None:
    html = read(WEB / "explore.html")
    css = read(WEB / "css" / "explore.css")
    idx = read(WEB / "index.html")
    if "maximum-scale" in html:
        FAIL.append("explore.html sets maximum-scale")
    if re.search(r'role=["\']search["\']|type=["\']search["\']|搜类群', html):
        FAIL.append("explore.html has a search box")
    if 'id="btnSheet"' not in html or ">读<" not in html:
        FAIL.append("bar is missing 读")
    for tab in ("导读", "本纪", "此类群", "旁白", "来源"):
        if tab not in html:
            FAIL.append(f"missing sheet tab {tab}")
    if "explore.html" not in idx:
        FAIL.append("index.html does not point at explore.html")
    if "--sheet-w: 480px" not in css:
        FAIL.append("explore.css --sheet-w is not 480px")
    if "min-height: 44px" not in css:
        FAIL.append("bar buttons lack 44px min-height")
    if "Cinzel" in css or "--lava" in css:
        FAIL.append("explore.css reintroduced dead tokens")
    if "focus-visible" not in css:
        FAIL.append("explore.css missing focus-visible")
    local = read(ROOT / "vendor" / "OZtree" / "local.html")
    if "EVO_EMBED" not in local:
        FAIL.append("local.html missing EVO_EMBED")
    for key in ("search_sponsor_api", "tour_list_api", "tour_search_api"):
        m = re.search(key + r"\s*:\s*['\"]([^'\"]+)['\"]", local)
        if not m:
            FAIL.append("local.html missing " + key)
        elif "onezoom.org" in m.group(1):
            FAIL.append("local.html " + key + " still points at onezoom.org")


def check_data() -> None:
    st = json.loads(read(HERE / "earth_state.json"))
    thick = json.loads(read(HERE / "period_blurbs_thick.json"))
    eco = json.loads(read(HERE / "period_ecology.json"))
    intros = json.loads(read(INTROS))["by_name"]
    idx = json.loads(read(INDEX))
    periods = st.get("periods") or []
    ids = [p["id"] for p in periods]
    if len(ids) != 27:
        FAIL.append(f"earth_state periods={len(ids)} want 27")
    eco_p = eco.get("periods", eco)
    thick_p = {k: v for k, v in thick.items() if k != "meta"} if isinstance(thick, dict) else {}
    for p in periods:
        pid = p["id"]
        if pid not in thick_p:
            FAIL.append(f"thick blurb missing {pid}")
        rec = eco_p.get(pid) if isinstance(eco_p, dict) else None
        if not isinstance(rec, dict) or not isinstance(rec.get("uncertainty"), list):
            FAIL.append(f"ecology uncertainty missing {pid}")
        tex = p.get("texture")
        if not tex or not (GLOBE / tex).is_file():
            FAIL.append(f"texture missing {pid}:{tex}")
        if not p.get("sources"):
            FAIL.append(f"earth_state sources missing {pid}")
    wave_a = sorted({
        n["scientific_name"].lower()
        for n in idx.get("nodes", [])
        if n.get("scientific_name")
    })
    if len(wave_a) < 18:
        FAIL.append(f"index scientific_name count {len(wave_a)} < 18")
    unready_a = [k for k in wave_a if k not in intros or not intro_ready(intros[k])]
    if unready_a:
        FAIL.append("Wave A not ready: " + ", ".join(unready_a))
    bad_lab = [
        k for k in wave_a
        if k in intros and not (1 <= nzh(intros[k].get("label_zh") or "") <= 8)
    ]
    if bad_lab:
        FAIL.append("Wave A missing short label_zh: " + ", ".join(bad_lab))
    short_b = sorted(
        k for k, rec in intros.items()
        if k not in wave_a and not intro_ready(rec)
    )
    if short_b:
        WARN.append(f"Wave B unready intros: {len(short_b)} (do not pad from memory)")


def check_js_gate() -> None:
    js = read(WEB / "js" / "explore-resolve.js")
    if "function introReady" not in js:
        FAIL.append("explore-resolve.js missing introReady")
    if "function formatSourceHtml" not in js:
        FAIL.append("explore-resolve.js missing formatSourceHtml")
    shell = read(WEB / "js" / "explore-shell.js")
    if "formatSourceHtml" not in shell:
        FAIL.append("explore-shell.js does not render source links")


def run_tests() -> None:
    cmds = [
        [sys.executable, "-m", "unittest",
         "evo-novel.graph.web.data.test_wave_a_intros",
         "evo-novel.graph.web.data.test_wave_b_batch1",
         "evo-novel.graph.web.data.test_wave_b_batch2",
         "evo-novel.graph.web.data.test_wave_b_batch3",
         "evo-novel.graph.web.data.test_index_tree_hooks",
         "evo-novel.graph.web.data.test_period_gaps",
         "evo-novel.graph.web.data.test_textures", "-q"],
        [sys.executable, str(HERE / "test_clade_spine.py")],
        [sys.executable, str(HERE / "test_story_network.py")],
        [sys.executable, str(HERE / "build_story_network.py"), "--check"],
        [sys.executable, str(HERE / "test_check_outline_v2.py")],
        [sys.executable, str(HERE / "check_outline_v2.py")],
        [sys.executable, str(HERE / "build_outline_v2_json.py"), "--check"],
        ["node", str(HERE / "test_outline_period_stories.js")],
        [sys.executable, str(HERE / "test_earth_state_layer.py")],
        [sys.executable, str(HERE / "place_chapters.py"), "--check"],
        [sys.executable, str(HERE / "test_place_chapters.py")],
        [sys.executable, str(ROOT / "vendor" / "OZtree" / "localdb" / "test_zh_names.py")],
        ["node", str(HERE / "test_explore_resolve.js")],
        ["node", str(WEB / "js" / "explore-shell.test.js")],
        ["node", str(WEB / "js" / "evo-seams.test.js")],
    ]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    for cmd in cmds:
        try:
            r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as e:
            FAIL.append("test spawn failed: " + " ".join(cmd) + " :: " + str(e))
            continue
        if r.returncode != 0:
            tail = (r.stderr or r.stdout or "").strip().splitlines()[-8:]
            FAIL.append(" ".join(cmd[-2:]) + " failed: " + " | ".join(tail))


def main() -> int:
    check_chrome()
    check_data()
    check_js_gate()
    run_tests()
    for w in WARN:
        print("WARN", w)
    if FAIL:
        for f in FAIL:
            print("FAIL", f)
        print(f"audit FAIL  {len(FAIL)} fail / {len(WARN)} warn")
        return 1
    print(f"audit PASS  0 fail / {len(WARN)} warn")
    return 0


if __name__ == "__main__":
    sys.exit(main())
