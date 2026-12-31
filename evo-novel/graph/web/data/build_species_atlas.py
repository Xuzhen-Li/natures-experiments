#!/usr/bin/env python3
"""Build species_atlas.json, problem_index.json, and oz_static_cache.json.

Discovers the four formal dossiers from the 7-rank Linnaean tree
species/*/*/*/*/*/*/*/README.md when those files exist; otherwise falls back
to flat species/*.md (excluding species/README.md). Validates the 02 schema
against local oz.sqlite (?mode=ro&immutable=1) and earth_state.json, then
writes the three page artifacts. When 7-rank files are present, also writes
the auto-generated species/README.md taxonomy index. Does not modify dossier
Markdown bodies or oz.sqlite.

Run from anywhere:
  python3 evo-novel/graph/web/data/build_species_atlas.py
  python3 evo-novel/graph/web/data/build_species_atlas.py --check
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPECIES_DIR = ROOT / "species"
SQLITE_PATH = ROOT / "vendor" / "OZtree" / "localdb" / "oz.sqlite"
ZH_PATH = ROOT / "vendor" / "OZtree" / "localdb" / "zh_names.json"
EARTH_PATH = HERE / "earth_state.json"
SPINE_PATH = HERE / "clade_spine.json"
ATLAS_PATH = HERE / "species_atlas.json"
PROBLEM_PATH = HERE / "problem_index.json"
CACHE_PATH = HERE / "oz_static_cache.json"
SPECIES_INDEX_PATH = SPECIES_DIR / "README.md"

SCHEMA_VERSION = "02-2026-12-19"
BRAND = "天然实验 · Nature's Experiments"
GENERATOR = "build_species_atlas.py"
JSON_FENCE = re.compile(r"```json\r?\n(.*?)```", re.S)
RANKED_README_GLOB = "*/*/*/*/*/*/*/README.md"
LIVE_EXPLORE = "https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html"
LIVE_SITE = "https://xuzhen-li.github.io/natures-experiments/"
MERMAID_FENCE = re.compile(r"```mermaid\r?\n(.*?)```", re.S)
WIKI_960 = re.compile(r"https://upload\.wikimedia\.org/wikipedia/commons/[^\s)\"']*960px-[^\s)\"']+")
WIKI_1024 = re.compile(r"/1024px-")
COMMONS_FILE = re.compile(r"https://commons\.wikimedia\.org/wiki/File:")
SAFE_SOURCE_FILE = re.compile(r"^species/[A-Za-z0-9_./-]+\.md$")

SPECIES_FILES = (
    ("giraffe", "giraffe.md"),
    ("welwitschia-mirabilis", "welwitschia-mirabilis.md"),
    ("turritopsis-dohrnii", "turritopsis-dohrnii.md"),
    ("moloch-horridus", "moloch-horridus.md"),
)
SPECIES_ORDER = (
    "giraffa-camelopardalis",
    "welwitschia-mirabilis",
    "turritopsis-dohrnii",
    "moloch-horridus",
    "heterocephalus-glaber",
    "neoceratodus-forsteri",
    "chaenocephalus-aceratus",
    "riftia-pachyptila",
    "sapria-himalayana",
    "amanita-phalloides",
    "avicennia-marina",
    "phyllobates-terribilis",
    "elysia-chlorotica",
    "calypte-anna",
    "apis-mellifera",
    "ramazzottius-varieornatus",
    "octopus-bimaculoides",
    "dionaea-muscipula",
    "rosa-canina",
    "ophioglossum-reticulatum",
    "branchiostoma-floridae",
    "petromyzon-marinus",
    "ginglymostoma-cirratum",
    "scyliorhinus-canicula",
    "callorhinchus-milii",
    "xenopus-tropicalis",
    "gadus-morhua",
    "photocorynus-spiniceps",
    "leptonychotes-weddellii",
    "strongylocentrotus-purpuratus",
    "eptatretus-burgeri",
    "danio-rerio",
    "gallus-gallus",
    "rousettus-aegyptiacus",
    "vicugna-pacos",
    "hippocampus-erectus",
)
SHORT_ALIAS = {
    "giraffa-camelopardalis": "giraffe",
}
INTAKE_LABEL_ZH = {
    "classic_solved": "已解经典",
    "emerging_model": "新兴模型",
    "understudied_experiment": "待解天然实验",
}

# 02 §3.9: 34 required + 7 optional-valued keys. Every dossier JSON writes all 41.
DOSSIER_KEYS = (
    "schema_version",
    "species_id",
    "sci_name",
    "display_species",
    "common_zh",
    "common_en",
    "kingdom_or_clade",
    "intake_type",
    "synonyms",
    "ncbi_taxid",
    "oz_ott",
    "oz_name",
    "oz_table",
    "oz_rank",
    "oz_age_ma",
    "oz_note",
    "origin_ma",
    "origin_kind",
    "origin_source",
    "origin_quote",
    "earth_periods",
    "habitat_biome",
    "iucn_status",
    "retrieved_on",
    "authors",
    "hook_title",
    "documentary_story",
    "earth_context",
    "life_history",
    "extreme_traits",
    "anatomy_physiology",
    "genome_profile",
    "experimental_tractability",
    "close_negative_controls",
    "distant_convergent_peers",
    "convergent_search_note",
    "solved_mechanisms",
    "open_genetic_puzzles",
    "problem_tags",
    "sources",
    "pending_notes",
)

INTAKE_TYPES = ("classic_solved", "emerging_model", "understudied_experiment")

# 02 §3.7.3 controlled vocabulary, table order.
PROBLEM_TAGS = (
    {
        "id": "regeneration",
        "label_zh": "再生",
        "label_en": "regeneration",
        "description_zh": "损伤后器官或附肢如何重建，哪些近缘失去了这种能力",
    },
    {
        "id": "cancer_resistance",
        "label_zh": "抗癌 / 肿瘤抑制",
        "label_en": "cancer resistance",
        "description_zh": "大体型、长寿或高再生背景下如何压低肿瘤发生",
    },
    {
        "id": "cardiovascular_extreme",
        "label_zh": "极端心血管",
        "label_en": "cardiovascular extreme",
        "description_zh": "高血压、长颈供血、潜水心率等循环极限",
    },
    {
        "id": "desiccation_tolerance",
        "label_zh": "耐脱水 / 复苏",
        "label_en": "desiccation tolerance",
        "description_zh": "失水后仍能存活或复苏的细胞与个体机制",
    },
    {
        "id": "longevity",
        "label_zh": "长寿",
        "label_en": "longevity",
        "description_zh": "寿命显著超出近缘的遗传与生理基础",
    },
    {
        "id": "dormancy",
        "label_zh": "休眠 / 滞育",
        "label_en": "dormancy",
        "description_zh": "代谢压低、季节或胁迫休眠、复苏时序",
    },
    {
        "id": "polyploidy",
        "label_zh": "多倍性",
        "label_en": "polyploidy",
        "description_zh": "全基因组加倍及其对表型、减数分裂、基因表达的影响",
    },
    {
        "id": "genome_expansion",
        "label_zh": "基因组巨型化",
        "label_en": "genome expansion",
        "description_zh": "C 值或组装长度极端增大，重复序列与调控后果",
    },
    {
        "id": "genome_reduction",
        "label_zh": "基因组缩小 / 丢失",
        "label_en": "genome reduction",
        "description_zh": "寄生、共生或极端精简导致的基因与内含子丢失",
    },
    {
        "id": "extreme_metabolism",
        "label_zh": "极端代谢",
        "label_en": "extreme metabolism",
        "description_zh": "高血糖、低代谢、特殊能量底物、季节性代谢重编程",
    },
    {
        "id": "hypoxia_tolerance",
        "label_zh": "缺氧耐受",
        "label_en": "hypoxia tolerance",
        "description_zh": "潜水、高原、淤泥、潮间带低氧下的存活",
    },
    {
        "id": "cold_tolerance",
        "label_zh": "极寒耐受",
        "label_en": "cold tolerance",
        "description_zh": "冰点下膜稳定性、抗冻、过冷却",
    },
    {
        "id": "symbiosis",
        "label_zh": "特殊共生",
        "label_en": "symbiosis",
        "description_zh": "固氮、光合共生、专性菌群等跨物种整合",
    },
    {
        "id": "terrestrialization",
        "label_zh": "登陆 / 陆生适应",
        "label_en": "terrestrialization",
        "description_zh": "从水生到陆生或二次回到极端陆地环境的结构与基因变化",
    },
    {
        "id": "secondary_metabolism",
        "label_zh": "特殊次生代谢",
        "label_en": "secondary metabolism",
        "description_zh": "毒素、防御化合物、药用分子的合成与调控",
    },
    {
        "id": "sensory_extreme",
        "label_zh": "极端感官或生物电",
        "label_en": "sensory extreme",
        "description_zh": "电感受、回声定位、红外、极端视觉等",
    },
    {
        "id": "appendage_innovation",
        "label_zh": "附肢或角的创新",
        "label_en": "appendage innovation",
        "description_zh": "角、鳍改肢、特殊附肢的发育与再生（鹿角等）",
    },
    {
        "id": "salinity_tolerance",
        "label_zh": "极端盐度耐受",
        "label_en": "salinity tolerance",
        "description_zh": "高盐或快速盐度变化下的渗透调节",
    },
    {
        "id": "immune_innovation",
        "label_zh": "免疫与脾脏创新",
        "label_en": "immune & spleen innovation",
        "description_zh": "适应性免疫受体、脾脏与淋巴器官起源、树突状细胞分工及天然免疫缺失代偿",
    },
    {
        "id": "development_reproduction",
        "label_zh": "发育与繁殖",
        "label_en": "development and reproduction",
        "description_zh": "身体结构和组织如何形成，发育如何响应环境，以及有性生殖和交配如何进行",
    },
)
PROBLEM_TAG_IDS = tuple(row["id"] for row in PROBLEM_TAGS)

# Copied from vendor/OZtree/localdb/oz_local_api.py COLNAMES so the baked
# node_details rows stay identical to /API/node_details.json.
COLNAMES = {
    "colnames_leaves": {
        "name": 3,
        "price": 5,
        "popularity": 2,
        "extinction_date": 4,
        "ott": 1,
        "id": 0,
    },
    "colnames_images": {"rating": 3, "src_id": 1, "ott": 0, "src": 2},
    "colnames_nodes": {
        "{pic}8": 21,
        "iucnDD": 6,
        "id": 0,
        "iucnCR": 11,
        "iucnEN": 10,
        "iucnVU": 9,
        "{pic}1": 14,
        "{pic}2": 15,
        "{pic}3": 16,
        "{pic}4": 17,
        "{pic}5": 18,
        "{pic}6": 19,
        "{pic}7": 20,
        "iucnEX": 13,
        "ott": 1,
        "iucnEW": 12,
        "iucnNT": 8,
        "name": 4,
        "age": 3,
        "popularity": 2,
        "iucnNE": 5,
        "iucnLC": 7,
    },
    "colnames_reservations": {
        "verified_kind": 1,
        "verified_more_info": 3,
        "verified_url": 4,
        "verified_name": 2,
        "OTT_ID": 0,
    },
}
NODE_PIC_IDX = [COLNAMES["colnames_nodes"]["{pic}%d" % i] for i in range(1, 9)]
LEAF_NAME_IDX = COLNAMES["colnames_leaves"]["name"]
NODE_NAME_IDX = COLNAMES["colnames_nodes"]["name"]
NODE_AGE_IDX = COLNAMES["colnames_nodes"]["age"]


class BuildError(Exception):
    pass


def fail(msg: str) -> None:
    raise BuildError(msg)


def sqlite_uri(path: Path) -> str:
    return f"file:{path.resolve()}?mode=ro&immutable=1"


def connect_ro(path: Path = SQLITE_PATH) -> sqlite3.Connection:
    if not path.is_file():
        fail(f"oz.sqlite missing: {path}")
    return sqlite3.connect(sqlite_uri(path), uri=True)


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def dump_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def repo_relative(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def dossier_label(md_path: Path) -> str:
    try:
        return repo_relative(md_path)
    except ValueError:
        return md_path.name


def parse_dossier_json(md_path: Path) -> dict:
    text = md_path.read_text(encoding="utf-8")
    blocks = JSON_FENCE.findall(text)
    label = dossier_label(md_path)
    if not blocks:
        fail(f"{label}: no ```json block")
    try:
        obj = json.loads(blocks[-1])
    except json.JSONDecodeError as exc:
        fail(f"{label}: JSON parse error: {exc}")
    if not isinstance(obj, dict):
        fail(f"{label}: JSON root must be an object")
    return obj


def ranked_dossier_paths() -> list[Path]:
    if not SPECIES_DIR.is_dir():
        return []
    return sorted(SPECIES_DIR.glob(RANKED_README_GLOB), key=lambda p: p.as_posix())


def flat_dossier_paths() -> list[Path]:
    if not SPECIES_DIR.is_dir():
        return []
    by_name = {p.name: p for p in SPECIES_DIR.glob("*.md") if p.name != "README.md"}
    ordered = []
    for _slug, filename in SPECIES_FILES:
        if filename in by_name:
            ordered.append(by_name.pop(filename))
    ordered.extend(sorted(by_name.values(), key=lambda p: p.name))
    return ordered


def discover_dossier_paths() -> tuple[list[Path], bool]:
    """Return (paths, ranked). Ranked files win exclusively when any exist."""
    ranked = ranked_dossier_paths()
    if ranked:
        return ranked, True
    return flat_dossier_paths(), False


def taxonomy_path_for(path: Path) -> list[str]:
    try:
        rel = path.resolve().relative_to(SPECIES_DIR.resolve())
    except ValueError:
        fail(f"{dossier_label(path)}: not under species/")
        raise AssertionError("unreachable")
    parts = rel.parts
    if len(parts) != 8 or parts[-1] != "README.md":
        fail(f"{dossier_label(path)}: expected 7-rank species/.../README.md")
    ranks = list(parts[:-1])
    if any((not part) or part in (".", "..") for part in ranks):
        fail(f"{dossier_label(path)}: invalid taxonomy folder name")
    return ranks


def unique_aliases(values: list[str]) -> list[str]:
    out = []
    seen = set()
    for raw in values:
        alias = str(raw or "").strip()
        if not alias or alias in seen:
            continue
        seen.add(alias)
        out.append(alias)
    return out


def aliases_for(rec: dict, path: Path, ranked: bool) -> list[str]:
    sid = str(rec["species_id"])
    aliases = [sid]
    short = SHORT_ALIAS.get(sid)
    if short:
        aliases.append(short)
    if ranked:
        folder = path.parent.name
        aliases.extend(
            [
                folder,
                folder.replace("_", "-"),
                folder.lower(),
                folder.replace("_", "-").lower(),
            ]
        )
    else:
        aliases.append(path.stem)
    return unique_aliases(aliases)


def public_slug(rec: dict) -> str:
    sid = str(rec["species_id"])
    return SHORT_ALIAS.get(sid, sid)


def ranked_markdown_issues(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    label = dossier_label(path)
    issues = []
    try:
        rec = parse_dossier_json(path)
    except BuildError as exc:
        return [str(exc)]
    keys = set(rec)
    expected = set(DOSSIER_KEYS)
    if keys != expected:
        issues.append(f"{label}: 41-key JSON mismatch")
    if not WIKI_960.search(text):
        issues.append(f"{label}: missing Wikimedia 960px image URL")
    if WIKI_1024.search(text):
        issues.append(f"{label}: Wikimedia 1024px thumbnail is not allowed")
    if not COMMONS_FILE.search(text):
        issues.append(f"{label}: missing Wikimedia Commons File: page link")
    if "摄影" not in text and "作者" not in text:
        issues.append(f"{label}: missing image author credit")
    if "许可" not in text and "CC" not in text:
        issues.append(f"{label}: missing image license credit")
    if not MERMAID_FENCE.search(text):
        issues.append(f"{label}: missing Mermaid block")
    if "<details>" not in text or "</details>" not in text:
        issues.append(f"{label}: 41-key JSON must sit inside <details>")
    return issues


def species_index_issues(index_text: str, records: list[dict]) -> list[str]:
    issues = []
    if "七级分类学物种档案总索引（界 / 门 / 纲 / 目 / 科 / 属 / 种）" not in index_text:
        issues.append("species/README.md missing taxonomy index header")
    if "../README.md" not in index_text:
        issues.append("species/README.md missing link back to ../README.md")
    if LIVE_SITE not in index_text:
        issues.append("species/README.md missing live site link")
    if "Reptilia" not in index_text or "Squamata" not in index_text or "GBIF" not in index_text:
        issues.append("species/README.md missing GBIF squamate taxonomy note")
    for rec in records:
        sid = rec["species_id"]
        src = rec["_source_file"]
        slug = rec["_slug"]
        if rec["sci_name"] not in index_text:
            issues.append(f"species/README.md missing sci_name {rec['sci_name']}")
        if rec["common_zh"] not in index_text:
            issues.append(f"species/README.md missing common_zh {rec['common_zh']}")
        if str(rec["oz_ott"]) not in index_text:
            issues.append(f"species/README.md missing OTT {rec['oz_ott']}")
        rel = src[len("species/") :] if src.startswith("species/") else src
        if rel not in index_text and src not in index_text:
            issues.append(f"species/README.md missing GitHub doc path for {sid}")
        deep = f"{LIVE_EXPLORE}#species={slug}"
        if deep not in index_text:
            issues.append(f"species/README.md missing live deep-link for {slug}")
        for tag in rec.get("problem_tags") or []:
            if tag not in index_text:
                issues.append(f"species/README.md missing problem_tag {tag} for {sid}")
    return issues


def _tree_insert(node: dict, ranks: list[str], rec: dict) -> None:
    cur = node
    for rank in ranks:
        kids = cur.setdefault("children", {})
        cur = kids.setdefault(rank, {"children": {}, "rec": None})
    cur["rec"] = rec


def _tree_lines(node: dict, prefix_parts: list[str], indent: int) -> list[str]:
    lines = []
    children = node.get("children") or {}
    for name in sorted(children):
        child = children[name]
        rec = child.get("rec")
        pad = "  " * indent
        href_parts = prefix_parts + [name]
        if rec is not None:
            rel = rec["_source_file"]
            if rel.startswith("species/"):
                rel = rel[len("species/") :]
            label = rec.get("sci_name") or name.replace("_", " ")
            lines.append(f"{pad}- [{label}]({rel})")
        else:
            lines.append(f"{pad}- [{name}]({'/'.join(href_parts)}/)")
            lines.extend(_tree_lines(child, href_parts, indent + 1))
    return lines


def render_species_index(records: list[dict]) -> str:
    tree: dict = {"children": {}, "rec": None}
    for rec in records:
        ranks = rec.get("_taxonomy_path") or []
        if len(ranks) == 7:
            _tree_insert(tree, ranks, rec)
    tree_md = "\n".join(_tree_lines(tree, [], 0))
    rows = []
    for rec in records:
        src = rec["_source_file"]
        rel = src[len("species/") :] if src.startswith("species/") else src
        tags = ", ".join(f"`{t}`" for t in (rec.get("problem_tags") or []))
        intake = rec.get("intake_type") or ""
        intake_zh = INTAKE_LABEL_ZH.get(intake, intake)
        slug = rec["_slug"]
        rows.append(
            "| {zh} | *{sci}* | {ott} | {tier} | {tags} | [阅读档案]({rel}) | [在生命树中打开 ↗]({live}#species={slug}) |".format(
                zh=rec.get("common_zh") or "",
                sci=rec.get("sci_name") or "",
                ott=rec.get("oz_ott"),
                tier=f"{intake_zh} (`{intake}`)",
                tags=tags,
                rel=rel,
                live=LIVE_EXPLORE,
                slug=slug,
            )
        )
    table = "\n".join(rows)
    return (
        "# 七级分类学物种档案总索引（界 / 门 / 纲 / 目 / 科 / 属 / 种）\n"
        "\n"
        f"[返回仓库首页](../README.md) · [打开互动生命树 ↗]({LIVE_SITE})\n"
        "\n"
        "本目录按林奈七级分类阶元存放全部物种图文档案：`species/<界>/<门>/<纲>/<目>/<科>/<属>/<种>/README.md`。\n"
        "为便于博物学与教学统一浏览，有鳞类目录保留传统的 `Reptilia`（纲）/ `Squamata`（目）；"
        "由于爬行纲在系统发育上属于并系群，GBIF Backbone 将 `Squamata` 升为纲级，相关差异已在对应物种档案中注明。\n"
        "\n"
        "## 分类目录树\n"
        "\n"
        f"{tree_md}\n"
        "\n"
        "## 已收录物种速览\n"
        "\n"
        "| 中文名 | 学名 | OTT | 研究成熟度 | 遗传学问题标签 | GitHub 图文档案 | 互动生命树 |\n"
        "|--------|------|-----|------------|----------------|-----------------|------------|\n"
        f"{table}\n"
    )


def period_ids() -> list[str]:
    earth = load_json(EARTH_PATH)
    ids = [p["id"] for p in earth.get("periods") or []]
    if len(ids) != 27:
        fail(f"earth_state.json periods count {len(ids)} != 27")
    return ids


def lookup_ott(con: sqlite3.Connection, ott: int) -> dict:
    leaf = con.execute("SELECT id, ott, row FROM leaf WHERE ott=?", (ott,)).fetchone()
    node = con.execute("SELECT id, ott, row FROM node WHERE ott=?", (ott,)).fetchone()
    if leaf and node:
        fail(f"ott {ott} is in both leaf and node")
    if leaf:
        row = json.loads(leaf[2])
        return {
            "table": "leaf",
            "id": int(leaf[0]),
            "ott": int(leaf[1]),
            "row": row,
            "name": row[LEAF_NAME_IDX],
            "ozid": -int(leaf[0]),
            "age": None,
        }
    if node:
        row = json.loads(node[2])
        return {
            "table": "node",
            "id": int(node[0]),
            "ott": int(node[1]) if node[1] is not None else None,
            "row": row,
            "name": row[NODE_NAME_IDX],
            "ozid": int(node[0]),
            "age": row[NODE_AGE_IDX],
        }
    fail(f"ott {ott} missing from oz.sqlite leaf/node")
    raise AssertionError("unreachable")


def lookup_node_id(con: sqlite3.Connection, node_id: int) -> dict:
    row = con.execute("SELECT id, ott, row FROM node WHERE id=?", (node_id,)).fetchone()
    if not row:
        fail(f"node id {node_id} missing from oz.sqlite")
    parsed = json.loads(row[2])
    return {
        "table": "node",
        "id": int(row[0]),
        "ott": int(row[1]) if row[1] is not None else None,
        "row": parsed,
        "name": parsed[NODE_NAME_IDX],
        "ozid": int(row[0]),
        "age": parsed[NODE_AGE_IDX],
    }


def lookup_leaf_id(con: sqlite3.Connection, leaf_id: int) -> dict | None:
    row = con.execute("SELECT id, ott, row FROM leaf WHERE id=?", (leaf_id,)).fetchone()
    if not row:
        return None
    parsed = json.loads(row[2])
    return {
        "table": "leaf",
        "id": int(row[0]),
        "ott": int(row[1]) if row[1] is not None else None,
        "row": parsed,
        "name": parsed[LEAF_NAME_IDX],
        "ozid": -int(row[0]),
        "age": None,
    }


def lookup_leaf_by_ott(con: sqlite3.Connection, ott: int) -> dict | None:
    row = con.execute("SELECT id, ott, row FROM leaf WHERE ott=?", (ott,)).fetchone()
    if not row:
        return None
    parsed = json.loads(row[2])
    return {
        "table": "leaf",
        "id": int(row[0]),
        "ott": int(row[1]),
        "row": parsed,
        "name": parsed[LEAF_NAME_IDX],
        "ozid": -int(row[0]),
        "age": None,
    }


def zh_by_ott() -> dict[str, str]:
    try:
        raw = load_json(ZH_PATH).get("by_ott") or {}
    except OSError:
        raw = {}
    return {str(k): v for k, v in raw.items() if v}


def inject_zh_vernaculars(vern_rows: list, otts: set[int], names: dict[str, str]) -> list:
    """Same algorithm as oz_local_api._inject_zh_vernaculars."""
    if not names or not otts:
        return vern_rows
    wanted = {str(o) for o in otts if str(o) in names}
    if not wanted:
        return vern_rows
    kept = []
    seen = set()
    for ott, vern in vern_rows:
        key = str(ott)
        if key in wanted:
            if key not in seen:
                kept.append([int(key), names[key]])
                seen.add(key)
            continue
        kept.append([ott, vern])
    for key in sorted(wanted - seen, key=lambda x: int(x)):
        kept.insert(0, [int(key), names[key]])
    return kept


def pinpoint_response(ott: int, ozid: int) -> dict:
    """Exact default /API/pinpoints.json/@=<ott> body observed from onezoom.org."""
    return {
        "lang": "en",
        "results": [
            {
                "pinpoint": f"@={ott}",
                "ozid": ozid,
                "ott": ott,
            }
        ],
    }


def collect_control_otts(rec: dict) -> list[tuple[int, str, str]]:
    out = []
    for row in rec.get("close_negative_controls") or []:
        out.append((int(row["oz_ott"]), row.get("oz_name"), "close_negative_controls"))
    for row in rec.get("distant_convergent_peers") or []:
        out.append((int(row["oz_ott"]), row.get("oz_name"), "distant_convergent_peers"))
    return out


def validate_dossier(
    slug: str,
    path: Path,
    rec: dict,
    con: sqlite3.Connection,
    periods: set[str],
    ranked: bool,
) -> None:
    label = dossier_label(path)
    keys = set(rec)
    expected = set(DOSSIER_KEYS)
    if keys != expected:
        missing = sorted(expected - keys)
        extra = sorted(keys - expected)
        fail(f"{label}: top-level keys mismatch missing={missing} extra={extra}")
    if rec["schema_version"] != SCHEMA_VERSION:
        fail(f"{label}: schema_version {rec['schema_version']!r}")
    if rec["intake_type"] not in INTAKE_TYPES:
        fail(f"{label}: intake_type {rec['intake_type']!r}")
    tags = rec["problem_tags"]
    if not isinstance(tags, list) or not (1 <= len(tags) <= 5):
        fail(f"{label}: problem_tags must have 1–5 items")
    if len(tags) != len(set(tags)):
        fail(f"{label}: duplicate problem_tags")
    bad_tags = [t for t in tags if t not in PROBLEM_TAG_IDS]
    if bad_tags:
        fail(f"{label}: problem_tags not in {len(PROBLEM_TAG_IDS)}-tag vocabulary: {bad_tags}")
    earth = rec["earth_periods"]
    if not isinstance(earth, list) or not earth:
        fail(f"{label}: earth_periods empty")
    bad_periods = [p for p in earth if p not in periods]
    if bad_periods:
        fail(f"{label}: earth_periods not in earth_state.json: {bad_periods}")
    hit = lookup_ott(con, int(rec["oz_ott"]))
    if hit["table"] != rec["oz_table"]:
        fail(f"{label}: oz_table {rec['oz_table']!r} != sqlite {hit['table']!r}")
    if hit["name"] != rec["oz_name"]:
        fail(f"{label}: oz_name {rec['oz_name']!r} != sqlite {hit['name']!r}")
    if rec["oz_table"] == "leaf" and rec["oz_age_ma"] is not None:
        fail(f"{label}: leaf oz_age_ma must be null")
    if not rec.get("close_negative_controls"):
        fail(f"{label}: close_negative_controls empty")
    for ott, oz_name, field in collect_control_otts(rec):
        chit = lookup_ott(con, ott)
        if oz_name and chit["name"] != oz_name:
            fail(f"{label}: {field} ott {ott} oz_name {oz_name!r} != sqlite {chit['name']!r}")
    source_file = repo_relative(path)
    if not SAFE_SOURCE_FILE.match(source_file):
        fail(f"{label}: unsafe source_file {source_file!r}")
    if ranked:
        ranks = taxonomy_path_for(path)
        expected_folder = str(rec["sci_name"]).replace(" ", "_")
        if ranks[-1] != expected_folder:
            fail(f"{label}: species folder {ranks[-1]!r} != {expected_folder!r}")
        issues = ranked_markdown_issues(path)
        if issues:
            fail(issues[0])
        rec["_taxonomy_path"] = ranks
        rec["_github_doc_path"] = source_file
    else:
        if slug != path.stem:
            fail(f"slug {slug} != filename stem {path.name}")
        rec["_taxonomy_path"] = None
        rec["_github_doc_path"] = None
    rec["_source_file"] = source_file
    rec["_slug"] = public_slug(rec)
    rec["_aliases"] = aliases_for(rec, path, ranked)
    rec["_ranked"] = ranked
    rec["_path"] = path


def load_species(con: sqlite3.Connection) -> list[dict]:
    periods = set(period_ids())
    paths, ranked = discover_dossier_paths()
    if not paths:
        fail("no species dossiers found")
    records = []
    seen_ids = set()
    for path in paths:
        if not path.is_file():
            fail(f"missing {path}")
        rec = parse_dossier_json(path)
        sid = rec.get("species_id")
        if not sid:
            fail(f"{dossier_label(path)}: missing species_id")
        if sid in seen_ids:
            fail(f"duplicate species_id {sid}")
        seen_ids.add(sid)
        slug = public_slug(rec) if ranked else path.stem
        if not ranked:
            expected = {filename: file_slug for file_slug, filename in SPECIES_FILES}
            if path.name in expected and expected[path.name] != path.stem:
                fail(f"slug {expected[path.name]} != filename stem {path.name}")
            slug = path.stem
        validate_dossier(slug, path, rec, con, periods, ranked)
        records.append(rec)
    if ranked:
        order = {sid: i for i, sid in enumerate(SPECIES_ORDER)}
        records.sort(key=lambda r: (order.get(r["species_id"], 99), r["_source_file"]))
    if len(records) < 4:
        fail(f"expected at least 4 species, got {len(records)}")
    alias_owner = {}
    for rec in records:
        for alias in rec["_aliases"]:
            prev = alias_owner.get(alias)
            if prev and prev != rec["species_id"]:
                fail(f"by_slug alias {alias!r} maps to both {prev} and {rec['species_id']}")
            alias_owner[alias] = rec["species_id"]
    return records


def public_record(rec: dict) -> dict:
    out = {k: rec[k] for k in DOSSIER_KEYS}
    out["source_file"] = rec["_source_file"]
    if rec.get("_taxonomy_path"):
        out["taxonomy_path"] = list(rec["_taxonomy_path"])
        out["github_doc_path"] = rec["_github_doc_path"]
    return out


def build_atlas(records: list[dict], generated_at: str) -> dict:
    species = [public_record(r) for r in records]
    by_ott = {}
    by_slug = {}
    by_period = {pid: [] for pid in period_ids()}
    for rec, pub in zip(records, species):
        sid = pub["species_id"]
        by_ott[str(pub["oz_ott"])] = sid
        for alias in rec.get("_aliases") or [rec["_slug"], sid]:
            by_slug[alias] = sid
        for pid in pub["earth_periods"]:
            by_period[pid].append(sid)
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "brand": BRAND,
        "species_count": len(species),
        "species": species,
        "by_ott": by_ott,
        "by_slug": by_slug,
        "by_period": by_period,
        "generator": GENERATOR,
    }


def build_problem_index(records: list[dict], generated_at: str) -> dict:
    problems = []
    for spec in PROBLEM_TAGS:
        slugs = []
        otts = []
        for rec in records:
            if spec["id"] in rec["problem_tags"]:
                slugs.append(rec["_slug"])
                otts.append(rec["oz_ott"])
        problems.append(
            {
                "id": spec["id"],
                "label_zh": spec["label_zh"],
                "label_en": spec["label_en"],
                "description_zh": spec["description_zh"],
                "species_slugs": slugs,
                "species_otts": otts,
                "count": len(slugs),
            }
        )
    by_intake = {k: 0 for k in INTAKE_TYPES}
    for rec in records:
        by_intake[rec["intake_type"]] += 1
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "brand": BRAND,
        "problem_count": len(PROBLEM_TAGS),
        "problems": problems,
        "by_intake_type": by_intake,
        "generator": GENERATOR,
    }


def spine_otts() -> list[int]:
    rows = load_json(SPINE_PATH)
    otts = []
    seen = set()
    for row in rows:
        ott = row.get("ott")
        if ott is None:
            continue
        ott = int(ott)
        if ott not in seen:
            seen.add(ott)
            otts.append(ott)
    return otts


def curated_otts(records: list[dict]) -> list[int]:
    seen = set()
    out = []
    for ott in spine_otts():
        if ott not in seen:
            seen.add(ott)
            out.append(ott)
    for rec in records:
        for ott in [int(rec["oz_ott"])] + [c[0] for c in collect_control_otts(rec)]:
            if ott not in seen:
                seen.add(ott)
                out.append(ott)
    return out


def rows_for_otts(con: sqlite3.Connection, table: str, col: str, otts: list[int], order: str = "") -> list:
    if not otts:
        return []
    q = "SELECT %s FROM %s WHERE ott IN (%s) %s" % (col, table, ",".join("?" * len(otts)), order)
    return [list(r) for r in con.execute(q, otts)]


def build_cache(records: list[dict], con: sqlite3.Connection, generated_at: str) -> dict:
    otts = curated_otts(records)
    pinpoints_by_ott = {}
    leaves = {}
    nodes = {}
    ott_index = {}
    baked_otts: set[int] = set()

    def add_leaf(hit: dict) -> None:
        leaves[str(hit["id"])] = hit["row"]
        if hit["ott"] is not None:
            baked_otts.add(int(hit["ott"]))

    def add_node(hit: dict) -> None:
        nodes[str(hit["id"])] = hit["row"]
        if hit["ott"] is not None:
            baked_otts.add(int(hit["ott"]))

    for ott in otts:
        hit = lookup_ott(con, ott)
        pinpoints_by_ott[str(ott)] = pinpoint_response(ott, hit["ozid"])
        ott_index[str(ott)] = {
            "table": hit["table"],
            "id": hit["id"],
            "ozid": hit["ozid"],
            "name": hit["name"],
        }
        if hit["table"] == "leaf":
            add_leaf(hit)
        else:
            add_node(hit)

    # Root / biota backbone, even if already present via ott 93302.
    root = lookup_node_id(con, 1)
    add_node(root)

    # High-level named nodes that carry an age and sit on the spine.
    spine = load_json(SPINE_PATH)
    for row in spine:
        if row.get("ott") is None:
            continue
        if row.get("oz_age_ma") is None:
            continue
        hit = lookup_ott(con, int(row["ott"]))
        if hit["table"] == "node":
            add_node(hit)

    # Representative thumbnail leaves referenced by baked nodes, matching
    # oz_local_api.assemble() which pulls leaf rows for node pic otts.
    pic_otts = []
    for row in nodes.values():
        for idx in NODE_PIC_IDX:
            if idx < len(row) and row[idx]:
                pic_otts.append(int(row[idx]))
    for pic_ott in pic_otts:
        leaf = lookup_leaf_by_ott(con, pic_ott)
        if leaf:
            add_leaf(leaf)

    zh_names = zh_by_ott()
    vern = rows_for_otts(con, "vern_ott", "ott,vern", sorted(baked_otts), "ORDER BY rowid")
    vern = inject_zh_vernaculars(vern, baked_otts, zh_names)
    names = []
    for row in nodes.values():
        if row[NODE_NAME_IDX]:
            names.append(row[NODE_NAME_IDX])
    for row in leaves.values():
        if row[LEAF_NAME_IDX]:
            names.append(row[LEAF_NAME_IDX])
    vernacular_by_name = []
    if names:
        q = "SELECT name,vern FROM vern_name WHERE name IN (%s) ORDER BY name, vern" % ",".join("?" * len(names))
        vernacular_by_name = [list(r) for r in con.execute(q, names)]

    leaf_iucn = rows_for_otts(con, "iucn", "ott,status", sorted(baked_otts), "ORDER BY ott")
    leaf_pic = []
    reservations = []
    tours = []
    if baked_otts:
        ott_list = sorted(baked_otts)
        placeholders = ",".join("?" * len(ott_list))
        leaf_pic = [
            json.loads(r[0])
            for r in con.execute(
                f"SELECT row FROM pic WHERE ott IN ({placeholders}) ORDER BY ott", ott_list
            )
        ]
        reservations = [
            json.loads(r[0])
            for r in con.execute(
                f"SELECT row FROM reservation WHERE ott IN ({placeholders}) ORDER BY ott",
                ott_list,
            )
        ]
        tours = [
            [r[0], json.loads(r[1])]
            for r in con.execute(
                f"SELECT ott,js FROM tours WHERE ott IN ({placeholders}) ORDER BY ott",
                ott_list,
            )
        ]

    zh_subset = {k: zh_names[k] for k in sorted(zh_names, key=lambda x: int(x) if str(x).isdigit() else 0) if k in {str(o) for o in baked_otts} or k in zh_names}

    cache = {
        "version": 1,
        "generated_at": generated_at,
        "pinpoints_by_ott": pinpoints_by_ott,
        "leaves": leaves,
        "nodes": nodes,
        "lang": "en",
        "colnames_leaves": COLNAMES["colnames_leaves"],
        "colnames_nodes": COLNAMES["colnames_nodes"],
        "colnames_images": COLNAMES["colnames_images"],
        "colnames_reservations": COLNAMES["colnames_reservations"],
        "ott_index": ott_index,
        "vernacular_by_ott": vern,
        "vernacular_by_name": vernacular_by_name,
        "leafIucn": leaf_iucn,
        "leafPic": leaf_pic,
        "reservations": reservations,
        "tours_by_ott": tours,
        "zh_names_by_ott": {k: zh_names[k] for k in zh_names},
        "zh_names_baked": {k: v for k, v in zh_subset.items() if k in {str(o) for o in baked_otts}},
    }
    return cache


def strip_generated_at(obj):
    if isinstance(obj, dict):
        return {k: strip_generated_at(v) for k, v in obj.items() if k != "generated_at"}
    if isinstance(obj, list):
        return [strip_generated_at(v) for v in obj]
    return obj


def build_all(generated_at: str | None = None) -> tuple[dict, dict, dict]:
    generated_at = generated_at or utc_now()
    con = connect_ro()
    try:
        records = load_species(con)
        atlas = build_atlas(records, generated_at)
        problems = build_problem_index(records, generated_at)
        cache = build_cache(records, con, generated_at)
        build_all.records = records  # type: ignore[attr-defined]
    finally:
        con.close()
    return atlas, problems, cache


def current_records() -> list[dict]:
    records = getattr(build_all, "records", None)
    if records is None:
        build_all(generated_at="RECORDS")
        records = getattr(build_all, "records", None)
    if not records:
        fail("species records unavailable")
    return records


def ranked_mode() -> bool:
    _paths, ranked = discover_dossier_paths()
    return ranked


def write_outputs(atlas: dict, problems: dict, cache: dict) -> None:
    ATLAS_PATH.write_text(dump_json(atlas), encoding="utf-8")
    PROBLEM_PATH.write_text(dump_json(problems), encoding="utf-8")
    CACHE_PATH.write_text(dump_json(cache), encoding="utf-8")
    if ranked_mode():
        SPECIES_INDEX_PATH.write_text(render_species_index(current_records()), encoding="utf-8")


def check_outputs() -> None:
    atlas, problems, cache = build_all(generated_at="CHECK")
    for path, fresh in (
        (ATLAS_PATH, atlas),
        (PROBLEM_PATH, problems),
        (CACHE_PATH, cache),
    ):
        if not path.is_file():
            fail(f"--check missing {path.name}")
        disk = load_json(path)
        if strip_generated_at(disk) != strip_generated_at(fresh):
            fail(f"--check {path.name} differs from rebuild")
    if ranked_mode():
        if not SPECIES_INDEX_PATH.is_file():
            fail("--check missing species/README.md")
        fresh_index = render_species_index(current_records())
        disk_index = SPECIES_INDEX_PATH.read_text(encoding="utf-8")
        if disk_index != fresh_index:
            fail("--check species/README.md differs from rebuild")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="rebuild and compare with disk JSON")
    args = ap.parse_args(argv)
    try:
        if args.check:
            check_outputs()
            extra = " species/README.md" if ranked_mode() else ""
            print("check PASS species_atlas.json problem_index.json oz_static_cache.json" + extra)
            return 0
        atlas, problems, cache = build_all()
        write_outputs(atlas, problems, cache)
        cache_bytes = CACHE_PATH.stat().st_size
        extra = "  species/README.md" if ranked_mode() else ""
        print(
            "wrote %s species=%d  %s problems=%d  %s pinpoints=%d leaves=%d nodes=%d bytes=%d%s"
            % (
                ATLAS_PATH.name,
                atlas["species_count"],
                PROBLEM_PATH.name,
                problems["problem_count"],
                CACHE_PATH.name,
                len(cache["pinpoints_by_ott"]),
                len(cache["leaves"]),
                len(cache["nodes"]),
                cache_bytes,
                extra,
            )
        )
        if cache_bytes >= 1_000_000:
            fail(f"oz_static_cache.json is {cache_bytes} bytes; target < 1 MB")
        return 0
    except BuildError as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
