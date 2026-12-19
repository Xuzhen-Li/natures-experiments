#!/usr/bin/env python3
"""Explore product audit for 天然实验 · Nature's Experiments.

FAIL blocks ship; WARN is leftover intro work.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import build_species_atlas as atlas_build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
WEB = HERE.parent
GLOBE = ROOT / "vendor" / "ancient-earth"
INTROS = ROOT / "vendor" / "OZtree" / "taxon_intros.json"
SPECIES_DIR = ROOT / "species"
ATLAS_PATH = HERE / "species_atlas.json"
PROBLEM_PATH = HERE / "problem_index.json"
CACHE_PATH = HERE / "oz_static_cache.json"
SPINE_PATH = HERE / "clade_spine.json"
EARTH_PATH = HERE / "earth_state.json"

PAGE_SRC = re.compile(
    r"openstax\.org/books/|evolution\.berkeley\.edu/evolution-101|"
    r"eol\.org/pages/|learn\.genetics\.utah\.edu/content/|"
    r"education\.nationalgeographic\.org/resource/|"
    r"stratigraphy\.org/(chart|news)"
)
HAN = re.compile(r"[\u4e00-\u9fff]")
JSON_FENCE = re.compile(r"```json\r?\n(.*?)```", re.S)
RETIRED_JSON = (
    ("index.json", re.compile(r"(?<!problem_)index\.json")),
    ("outline_v2.json", re.compile(r"outline_v2\.json")),
    ("story_network.json", re.compile(r"story_network\.json")),
)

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


def load_json(p: Path):
    if not p.is_file():
        FAIL.append(f"missing {p.relative_to(ROOT)}")
        return None
    try:
        return json.loads(read(p))
    except json.JSONDecodeError as e:
        FAIL.append(f"invalid JSON {p.relative_to(ROOT)}: {e}")
        return None


def parse_dossier(path: Path) -> dict | None:
    text = read(path)
    blocks = JSON_FENCE.findall(text)
    if not blocks:
        return None
    try:
        rec = json.loads(blocks[-1])
    except json.JSONDecodeError:
        return None
    return rec if isinstance(rec, dict) else None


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
    if "天然实验" not in html or "Nature's Experiments" not in html:
        FAIL.append("explore.html missing 天然实验 · Nature's Experiments brand")
    for tab in ("物种", "地球史", "遗传学问题"):
        if tab not in html:
            FAIL.append(f"missing sheet tab {tab}")
    if "explore.html" not in idx:
        FAIL.append("web/index.html does not point at explore.html")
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


def check_pages() -> None:
    root_index = ROOT / "index.html"
    nojekyll = ROOT / ".nojekyll"
    if not root_index.is_file():
        FAIL.append("missing root index.html for GitHub Pages")
    else:
        text = read(root_index)
        if "evo-novel/graph/web/explore.html" not in text:
            FAIL.append("root index.html does not point at explore.html")
    if not nojekyll.is_file():
        FAIL.append("missing .nojekyll for GitHub Pages")


def check_retired_refs() -> None:
    for rel in (WEB / "explore.html", WEB / "js" / "explore-shell.js"):
        text = read(rel)
        for name, pat in RETIRED_JSON:
            if pat.search(text):
                FAIL.append(f"{rel.relative_to(ROOT)} still references archived {name}")


def check_data() -> None:
    st = load_json(EARTH_PATH)
    thick = load_json(HERE / "period_blurbs_thick.json")
    eco = load_json(HERE / "period_ecology.json")
    intros_obj = load_json(INTROS)
    spine = load_json(SPINE_PATH)
    if st is None or thick is None or eco is None:
        return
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
    if spine is not None and not isinstance(spine, (list, dict)):
        FAIL.append("clade_spine.json is not a JSON list or object")
    if intros_obj is None:
        return
    intros = intros_obj.get("by_name") or {}
    short_b = sorted(k for k, rec in intros.items() if not intro_ready(rec))
    if short_b:
        WARN.append(f"Wave B unready intros: {len(short_b)} (do not pad from memory)")


def check_species_stack() -> None:
    atlas = load_json(ATLAS_PATH)
    problems = load_json(PROBLEM_PATH)
    cache = load_json(CACHE_PATH)
    if atlas is None:
        return
    species = atlas.get("species") or []
    if not isinstance(species, list) or len(species) < 4:
        FAIL.append(f"species_atlas.json species count {len(species) if isinstance(species, list) else 'n/a'} < 4")
        return
    if atlas.get("species_count") is not None and atlas.get("species_count") != len(species):
        FAIL.append("species_atlas.json species_count does not match species list")
    if problems is not None and not (problems.get("problems") or problems.get("topics")):
        FAIL.append("problem_index.json has no problems")
    if cache is not None:
        for key in ("pinpoints_by_ott", "leaves", "nodes"):
            if not cache.get(key):
                FAIL.append(f"oz_static_cache.json missing {key}")

    dossiers: dict[str, Path] = {}
    if not SPECIES_DIR.is_dir():
        FAIL.append("missing species/")
        return
    paths, ranked = atlas_build.discover_dossier_paths()
    if ranked:
        for path in paths:
            rec = parse_dossier(path)
            rel = path.relative_to(ROOT).as_posix()
            if rec is None:
                FAIL.append(f"{rel} is not a valid JSON dossier")
                continue
            keys = set(rec)
            if keys != set(atlas_build.DOSSIER_KEYS):
                FAIL.append(f"{rel} 41-key JSON mismatch")
            sid = rec.get("species_id")
            if not sid:
                FAIL.append(f"{rel} missing species_id")
                continue
            dossiers[str(sid)] = path
            for issue in atlas_build.ranked_markdown_issues(path):
                FAIL.append(issue)
        index_path = SPECIES_DIR / "README.md"
        if not index_path.is_file():
            FAIL.append("missing species/README.md taxonomy index")
        else:
            try:
                records = atlas_build.current_records()
            except Exception as exc:
                FAIL.append("species index rebuild failed: " + str(exc))
                records = []
            if records:
                for issue in atlas_build.species_index_issues(read(index_path), records):
                    FAIL.append(issue)
                fresh = atlas_build.render_species_index(records)
                if read(index_path) != fresh:
                    FAIL.append("species/README.md differs from builder output")
    else:
        for path in sorted(SPECIES_DIR.glob("*.md")):
            if path.name == "README.md":
                continue
            rec = parse_dossier(path)
            if rec is None:
                FAIL.append(f"species/{path.name} is not a valid JSON dossier")
                continue
            sid = rec.get("species_id")
            if not sid:
                FAIL.append(f"species/{path.name} missing species_id")
                continue
            dossiers[str(sid)] = path

    matched = 0
    for row in species:
        sid = row.get("species_id")
        src = row.get("source_file") or ""
        path = dossiers.get(str(sid)) if ranked else (ROOT / src if src else dossiers.get(str(sid)))
        if path is None and src:
            path = ROOT / src
        if path is None or not path.is_file():
            FAIL.append(f"no species dossier for atlas {sid}")
            continue
        rec = parse_dossier(path)
        if rec is None:
            FAIL.append(f"{path.relative_to(ROOT)} is not a valid JSON dossier")
            continue
        if rec.get("species_id") != sid:
            FAIL.append(f"{path.relative_to(ROOT)} species_id {rec.get('species_id')!r} != atlas {sid!r}")
            continue
        if rec.get("sci_name") != row.get("sci_name"):
            FAIL.append(f"{sid} sci_name mismatch between dossier and atlas")
            continue
        if ranked:
            expected_src = path.relative_to(ROOT).as_posix()
            if src and src != expected_src:
                FAIL.append(f"{sid} source_file {src!r} != {expected_src!r}")
            tax = row.get("taxonomy_path")
            if tax != atlas_build.taxonomy_path_for(path):
                FAIL.append(f"{sid} taxonomy_path mismatch")
            if row.get("github_doc_path") != expected_src:
                FAIL.append(f"{sid} github_doc_path mismatch")
        matched += 1
    if matched < 4:
        FAIL.append(f"species/ has {matched} valid dossiers matching species_atlas.json, want >= 4")
    if len(dossiers) < 4:
        FAIL.append(f"species/ has {len(dossiers)} parseable dossiers, want >= 4")


def check_js_gate() -> None:
    js = read(WEB / "js" / "explore-resolve.js")
    if "function introReady" not in js:
        FAIL.append("explore-resolve.js missing introReady")
    if "function formatSourceHtml" not in js:
        FAIL.append("explore-resolve.js missing formatSourceHtml")
    shell = read(WEB / "js" / "explore-shell.js")
    if "formatSourceHtml" not in shell:
        FAIL.append("explore-shell.js does not render source links")
    if 'fetch("data/species_atlas.json")' not in shell:
        FAIL.append("explore-shell.js does not fetch species_atlas.json")
    if 'fetch("data/problem_index.json")' not in shell:
        FAIL.append("explore-shell.js does not fetch problem_index.json")


def run_cmd(cmd: list[str], timeout: int = 60) -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    try:
        r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        FAIL.append("test spawn failed: " + " ".join(cmd) + " :: " + str(e))
        return
    if r.returncode != 0:
        tail = (r.stderr or r.stdout or "").strip().splitlines()[-8:]
        FAIL.append(" ".join(cmd[-2:]) + " failed: " + " | ".join(tail))


def run_tests() -> None:
    cmds: list[tuple[list[str], int]] = [
        ([sys.executable, "-m", "unittest",
          "evo-novel.graph.web.data.test_wave_b_batch1",
          "evo-novel.graph.web.data.test_wave_b_batch2",
          "evo-novel.graph.web.data.test_wave_b_batch3",
          "evo-novel.graph.web.data.test_textures", "-q"], 60),
        ([sys.executable, str(HERE / "test_clade_spine.py")], 60),
        ([sys.executable, str(HERE / "build_species_atlas.py"), "--check"], 180),
        ([sys.executable, str(HERE / "test_species_atlas.py")], 180),
        ([sys.executable, str(HERE / "test_earth_state_layer.py")], 60),
        ([sys.executable, str(ROOT / "vendor" / "OZtree" / "localdb" / "test_zh_names.py")], 60),
        (["node", str(HERE / "test_explore_resolve.js")], 60),
        (["node", str(WEB / "js" / "explore-shell.test.js")], 60),
        (["node", str(WEB / "js" / "evo-seams.test.js")], 60),
    ]
    for cmd, timeout in cmds:
        run_cmd(cmd, timeout=timeout)


def main() -> int:
    check_chrome()
    check_pages()
    check_retired_refs()
    check_data()
    check_species_stack()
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
