#!/usr/bin/env python3
"""Plain asserts for species dossiers and the three atlas artifacts.

Run from anywhere: python3 evo-novel/graph/web/data/test_species_atlas.py
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import build_species_atlas as atlas

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPECIES_DIR = ROOT / "species"
SQLITE_PATH = ROOT / "vendor" / "OZtree" / "localdb" / "oz.sqlite"
EARTH_PATH = HERE / "earth_state.json"
SPINE_PATH = HERE / "clade_spine.json"
ATLAS_PATH = HERE / "species_atlas.json"
PROBLEM_PATH = HERE / "problem_index.json"
CACHE_PATH = HERE / "oz_static_cache.json"

FOCAL = (
    ("giraffe", "giraffe.md", "giraffa-camelopardalis", 768674, "Giraffa camelopardalis", "classic_solved"),
    ("welwitschia-mirabilis", "welwitschia-mirabilis.md", "welwitschia-mirabilis", 47947, "Welwitschia mirabilis", "classic_solved"),
    ("turritopsis-dohrnii", "turritopsis-dohrnii.md", "turritopsis-dohrnii", 566397, "Turritopsis dohrnii", "emerging_model"),
    ("moloch-horridus", "moloch-horridus.md", "moloch-horridus", 116307, "Moloch horridus", "understudied_experiment"),
    ("heterocephalus-glaber", "heterocephalus-glaber.md", "heterocephalus-glaber", 1048195, "Heterocephalus glaber", "classic_solved"),
    ("neoceratodus-forsteri", "neoceratodus-forsteri.md", "neoceratodus-forsteri", 773500, "Neoceratodus forsteri", "classic_solved"),
    ("chaenocephalus-aceratus", "chaenocephalus-aceratus.md", "chaenocephalus-aceratus", 708977, "Chaenocephalus aceratus", "classic_solved"),
    ("riftia-pachyptila", "riftia-pachyptila.md", "riftia-pachyptila", 954033, "Riftia pachyptila", "classic_solved"),
    ("sapria-himalayana", "sapria-himalayana.md", "sapria-himalayana", 1053599, "Sapria himalayana", "classic_solved"),
    ("amanita-phalloides", "amanita-phalloides.md", "amanita-phalloides", 545199, "Amanita phalloides", "classic_solved"),
    ("avicennia-marina", "avicennia-marina.md", "avicennia-marina", 77591, "Avicennia marina", "classic_solved"),
    ("phyllobates-terribilis", "phyllobates-terribilis.md", "phyllobates-terribilis", 451900, "Phyllobates terribilis", "emerging_model"),
    ("elysia-chlorotica", "elysia-chlorotica.md", "elysia-chlorotica", 388568, "Elysia chlorotica", "emerging_model"),
    ("calypte-anna", "calypte-anna.md", "calypte-anna", 810756, "Calypte anna", "classic_solved"),
    ("apis-mellifera", "apis-mellifera.md", "apis-mellifera", 461645, "Apis mellifera", "classic_solved"),
    ("ramazzottius-varieornatus", "ramazzottius-varieornatus.md", "ramazzottius-varieornatus", 320817, "Ramazzottius varieornatus", "classic_solved"),
    ("octopus-bimaculoides", "octopus-bimaculoides.md", "octopus-bimaculoides", 609510, "Octopus bimaculoides", "classic_solved"),
    ("dionaea-muscipula", "dionaea-muscipula.md", "dionaea-muscipula", 14971, "Dionaea muscipula", "classic_solved"),
    ("rosa-canina", "rosa-canina.md", "rosa-canina", 333885, "Rosa canina", "classic_solved"),
    ("ophioglossum-reticulatum", "ophioglossum-reticulatum.md", "ophioglossum-reticulatum", 901720, "Ophioglossum reticulatum", "understudied_experiment"),
    ("branchiostoma-floridae", "branchiostoma-floridae.md", "branchiostoma-floridae", 176532, "Branchiostoma floridae", "classic_solved"),
    ("petromyzon-marinus", "petromyzon-marinus.md", "petromyzon-marinus", 227494, "Petromyzon marinus", "classic_solved"),
    ("ginglymostoma-cirratum", "ginglymostoma-cirratum.md", "ginglymostoma-cirratum", 400227, "Ginglymostoma cirratum", "classic_solved"),
    ("scyliorhinus-canicula", "scyliorhinus-canicula.md", "scyliorhinus-canicula", 1026500, "Scyliorhinus canicula", "emerging_model"),
    ("callorhinchus-milii", "callorhinchus-milii.md", "callorhinchus-milii", 550662, "Callorhinchus milii", "classic_solved"),
    ("xenopus-tropicalis", "xenopus-tropicalis.md", "xenopus-tropicalis", 940184, "Xenopus tropicalis", "classic_solved"),
    ("gadus-morhua", "gadus-morhua.md", "gadus-morhua", 114170, "Gadus morhua", "classic_solved"),
    ("photocorynus-spiniceps", "photocorynus-spiniceps.md", "photocorynus-spiniceps", 3630306, "Photocorynus spiniceps", "emerging_model"),
    ("leptonychotes-weddellii", "leptonychotes-weddellii.md", "leptonychotes-weddellii", 175259, "Leptonychotes weddellii", "classic_solved"),
    ("strongylocentrotus-purpuratus", "strongylocentrotus-purpuratus.md", "strongylocentrotus-purpuratus", 564702, "Strongylocentrotus purpuratus", "classic_solved"),
    ("eptatretus-burgeri", "eptatretus-burgeri.md", "eptatretus-burgeri", 852668, "Eptatretus burgeri", "classic_solved"),
    ("danio-rerio", "danio-rerio.md", "danio-rerio", 1005914, "Danio rerio", "classic_solved"),
    ("gallus-gallus", "gallus-gallus.md", "gallus-gallus", 153563, "Gallus gallus", "classic_solved"),
    ("rousettus-aegyptiacus", "rousettus-aegyptiacus.md", "rousettus-aegyptiacus", 813034, "Rousettus aegyptiacus", "classic_solved"),
    ("vicugna-pacos", "vicugna-pacos.md", "vicugna-pacos", 906301, "Vicugna pacos", "classic_solved"),
    ("hippocampus-erectus", "hippocampus-erectus.md", "hippocampus-erectus", 630161, "Hippocampus erectus", "classic_solved"),
)
RANKED_TAXA = {
    "giraffa-camelopardalis": [
        "Animalia", "Chordata", "Mammalia", "Artiodactyla", "Giraffidae", "Giraffa", "Giraffa_camelopardalis",
    ],
    "welwitschia-mirabilis": [
        "Plantae", "Tracheophyta", "Gnetopsida", "Welwitschiales", "Welwitschiaceae", "Welwitschia", "Welwitschia_mirabilis",
    ],
    "turritopsis-dohrnii": [
        "Animalia", "Cnidaria", "Hydrozoa", "Anthoathecata", "Oceaniidae", "Turritopsis", "Turritopsis_dohrnii",
    ],
    "moloch-horridus": [
        "Animalia", "Chordata", "Reptilia", "Squamata", "Agamidae", "Moloch", "Moloch_horridus",
    ],
    "heterocephalus-glaber": [
        "Animalia", "Chordata", "Mammalia", "Rodentia", "Bathyergidae", "Heterocephalus", "Heterocephalus_glaber",
    ],
    "neoceratodus-forsteri": [
        "Animalia", "Chordata", "Dipneusti", "Ceratodontiformes", "Neoceratodontidae", "Neoceratodus", "Neoceratodus_forsteri",
    ],
    "chaenocephalus-aceratus": [
        "Animalia", "Chordata", "Actinopterygii", "Perciformes", "Channichthyidae", "Chaenocephalus", "Chaenocephalus_aceratus",
    ],
    "riftia-pachyptila": [
        "Animalia", "Annelida", "Polychaeta", "Sabellida", "Siboglinidae", "Riftia", "Riftia_pachyptila",
    ],
    "sapria-himalayana": [
        "Plantae", "Tracheophyta", "Magnoliopsida", "Malpighiales", "Rafflesiaceae", "Sapria", "Sapria_himalayana",
    ],
    "amanita-phalloides": [
        "Fungi", "Basidiomycota", "Agaricomycetes", "Agaricales", "Amanitaceae", "Amanita", "Amanita_phalloides",
    ],
    "avicennia-marina": [
        "Plantae", "Tracheophyta", "Magnoliopsida", "Lamiales", "Acanthaceae", "Avicennia", "Avicennia_marina",
    ],
    "phyllobates-terribilis": [
        "Animalia", "Chordata", "Amphibia", "Anura", "Dendrobatidae", "Phyllobates", "Phyllobates_terribilis",
    ],
    "elysia-chlorotica": [
        "Animalia", "Mollusca", "Gastropoda", "Sacoglossa", "Plakobranchidae", "Elysia", "Elysia_chlorotica",
    ],
    "calypte-anna": [
        "Animalia", "Chordata", "Aves", "Apodiformes", "Trochilidae", "Calypte", "Calypte_anna",
    ],
    "apis-mellifera": [
        "Animalia", "Arthropoda", "Insecta", "Hymenoptera", "Apidae", "Apis", "Apis_mellifera",
    ],
    "ramazzottius-varieornatus": [
        "Animalia", "Tardigrada", "Eutardigrada", "Parachela", "Ramazzottiidae", "Ramazzottius", "Ramazzottius_varieornatus",
    ],
    "octopus-bimaculoides": [
        "Animalia", "Mollusca", "Cephalopoda", "Octopoda", "Octopodidae", "Octopus", "Octopus_bimaculoides",
    ],
    "dionaea-muscipula": [
        "Plantae", "Tracheophyta", "Magnoliopsida", "Caryophyllales", "Droseraceae", "Dionaea", "Dionaea_muscipula",
    ],
    "rosa-canina": [
        "Plantae", "Tracheophyta", "Magnoliopsida", "Rosales", "Rosaceae", "Rosa", "Rosa_canina",
    ],
    "ophioglossum-reticulatum": [
        "Plantae", "Tracheophyta", "Polypodiopsida", "Ophioglossales", "Ophioglossaceae", "Ophioglossum", "Ophioglossum_reticulatum",
    ],
    "branchiostoma-floridae": [
        "Animalia", "Chordata", "Leptocardii", "Amphioxiformes", "Branchiostomatidae", "Branchiostoma", "Branchiostoma_floridae",
    ],
    "petromyzon-marinus": [
        "Animalia", "Chordata", "Petromyzonti", "Petromyzontiformes", "Petromyzontidae", "Petromyzon", "Petromyzon_marinus",
    ],
    "ginglymostoma-cirratum": [
        "Animalia", "Chordata", "Elasmobranchii", "Orectolobiformes", "Ginglymostomatidae", "Ginglymostoma", "Ginglymostoma_cirratum",
    ],
    "scyliorhinus-canicula": [
        "Animalia", "Chordata", "Elasmobranchii", "Carcharhiniformes", "Scyliorhinidae", "Scyliorhinus", "Scyliorhinus_canicula",
    ],
    "callorhinchus-milii": [
        "Animalia", "Chordata", "Holocephali", "Chimaeriformes", "Callorhinchidae", "Callorhinchus", "Callorhinchus_milii",
    ],
    "xenopus-tropicalis": [
        "Animalia", "Chordata", "Amphibia", "Anura", "Pipidae", "Xenopus", "Xenopus_tropicalis",
    ],
    "gadus-morhua": [
        "Animalia", "Chordata", "Actinopterygii", "Gadiformes", "Gadidae", "Gadus", "Gadus_morhua",
    ],
    "photocorynus-spiniceps": [
        "Animalia", "Chordata", "Actinopterygii", "Lophiiformes", "Linophrynidae", "Photocorynus", "Photocorynus_spiniceps",
    ],
    "leptonychotes-weddellii": [
        "Animalia", "Chordata", "Mammalia", "Carnivora", "Phocidae", "Leptonychotes", "Leptonychotes_weddellii",
    ],
    "strongylocentrotus-purpuratus": [
        "Animalia", "Echinodermata", "Echinoidea", "Camarodonta", "Strongylocentrotidae", "Strongylocentrotus", "Strongylocentrotus_purpuratus",
    ],
    "eptatretus-burgeri": [
        "Animalia", "Chordata", "Myxini", "Myxiniformes", "Myxinidae", "Eptatretus", "Eptatretus_burgeri",
    ],
    "danio-rerio": [
        "Animalia", "Chordata", "Actinopterygii", "Cypriniformes", "Danionidae", "Danio", "Danio_rerio",
    ],
    "gallus-gallus": [
        "Animalia", "Chordata", "Aves", "Galliformes", "Phasianidae", "Gallus", "Gallus_gallus",
    ],
    "rousettus-aegyptiacus": [
        "Animalia", "Chordata", "Mammalia", "Chiroptera", "Pteropodidae", "Rousettus", "Rousettus_aegyptiacus",
    ],
    "vicugna-pacos": [
        "Animalia", "Chordata", "Mammalia", "Artiodactyla", "Camelidae", "Vicugna", "Vicugna_pacos",
    ],
    "hippocampus-erectus": [
        "Animalia", "Chordata", "Actinopterygii", "Syngnathiformes", "Syngnathidae", "Hippocampus", "Hippocampus_erectus",
    ],
}


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def load(path: Path):
    check(path.is_file(), f"missing {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def connect():
    return sqlite3.connect(atlas.sqlite_uri(SQLITE_PATH), uri=True)


def discovered():
    paths, ranked = atlas.discover_dossier_paths()
    check(paths, "no species dossiers discovered")
    by_id = {}
    for path in paths:
        rec = atlas.parse_dossier_json(path)
        sid = rec.get("species_id")
        check(sid, f"{path} missing species_id")
        check(sid not in by_id, f"duplicate species_id {sid}")
        by_id[sid] = (path, rec)
    return paths, ranked, by_id


def lookup(con, ott: int):
    leaf = con.execute("SELECT id, row FROM leaf WHERE ott=?", (ott,)).fetchone()
    node = con.execute("SELECT id, row FROM node WHERE ott=?", (ott,)).fetchone()
    check(not (leaf and node), f"ott {ott} in both leaf and node")
    if leaf:
        row = json.loads(leaf[1])
        return "leaf", int(leaf[0]), row, row[3], -int(leaf[0])
    if node:
        row = json.loads(node[1])
        return "node", int(node[0]), row, row[4], int(node[0])
    raise AssertionError(f"ott {ott} missing from oz.sqlite")


def test_dossiers():
    period_ids = {p["id"] for p in load(EARTH_PATH)["periods"]}
    check(len(period_ids) == 27, period_ids)
    paths, ranked, by_id = discovered()
    check(len(paths) == len(FOCAL), f"expected {len(FOCAL)} dossiers, got {len(paths)}")
    if ranked:
        check(all(p.name == "README.md" for p in paths), "ranked discovery must read README.md only")
        check(not any(p.parent == SPECIES_DIR for p in paths), "ranked mode must ignore flat species/*.md")
    else:
        check(all(p.parent == SPECIES_DIR and p.name != "README.md" for p in paths), "flat fallback")
    con = connect()
    try:
        for slug, filename, species_id, ott, sci, intake in FOCAL:
            check(species_id in by_id, f"missing dossier for {species_id}")
            path, rec = by_id[species_id]
            label = atlas.dossier_label(path)
            check(set(rec) == set(atlas.DOSSIER_KEYS), f"{label} keys {sorted(set(rec) ^ set(atlas.DOSSIER_KEYS))}")
            check(len(rec) == 41, f"{label} key count {len(rec)}")
            check(rec["species_id"] == species_id, rec["species_id"])
            check(rec["oz_ott"] == ott, rec["oz_ott"])
            check(rec["sci_name"] == sci, rec["sci_name"])
            check(rec["intake_type"] == intake, rec["intake_type"])
            check(rec["schema_version"] == atlas.SCHEMA_VERSION, rec["schema_version"])
            tags = rec["problem_tags"]
            check(1 <= len(tags) <= 5, tags)
            for tag in tags:
                check(tag in atlas.PROBLEM_TAG_IDS, f"{label} bad tag {tag}")
            for pid in rec["earth_periods"]:
                check(pid in period_ids, f"{label} bad period {pid}")
            table, _id, _row, name, _ozid = lookup(con, ott)
            check(table == rec["oz_table"], f"{label} table")
            check(name == rec["oz_name"], f"{label} oz_name {name!r}")
            if rec["oz_table"] == "leaf":
                check(rec["oz_age_ma"] is None, f"{label} leaf age")
            check(rec["close_negative_controls"], f"{label} missing close controls")
            for ctrl in rec["close_negative_controls"] + rec["distant_convergent_peers"]:
                ctable, _cid, _crow, cname, _cozid = lookup(con, int(ctrl["oz_ott"]))
                check(cname == ctrl["oz_name"], f"{label} control {ctrl['oz_ott']} {cname!r} != {ctrl['oz_name']!r}")
                check(ctable in ("leaf", "node"), ctable)
            if ranked:
                ranks = atlas.taxonomy_path_for(path)
                check(ranks == RANKED_TAXA[species_id], ranks)
                issues = atlas.ranked_markdown_issues(path)
                check(not issues, issues)
                text = path.read_text(encoding="utf-8")
                check("<details>" in text and "```json" in text, f"{label} JSON details wrap")
            else:
                check(path == SPECIES_DIR / filename, path)
                check(slug == Path(filename).stem, slug)
    finally:
        con.close()


def test_atlas_files():
    atlas_obj = load(ATLAS_PATH)
    problem_obj = load(PROBLEM_PATH)
    cache = load(CACHE_PATH)
    check(atlas_obj["schema_version"] == atlas.SCHEMA_VERSION, atlas_obj["schema_version"])
    check(atlas_obj["brand"] == atlas.BRAND, atlas_obj["brand"])
    check(atlas_obj["species_count"] == len(FOCAL), atlas_obj["species_count"])
    check(isinstance(atlas_obj["generated_at"], str) and atlas_obj["generated_at"], "generated_at")
    check(len(atlas_obj["species"]) == len(FOCAL), len(atlas_obj["species"]))
    for key in ("by_ott", "by_slug", "by_period"):
        check(isinstance(atlas_obj[key], dict) and atlas_obj[key], key)

    period_ids = [p["id"] for p in load(EARTH_PATH)["periods"]]
    check(set(atlas_obj["by_period"]) == set(period_ids), atlas_obj["by_period"].keys())

    by_id = {row["species_id"]: row for row in atlas_obj["species"]}
    _paths, ranked, dossiers = discovered()
    con = connect()
    try:
        for slug, filename, species_id, ott, sci, intake in FOCAL:
            path, rec = dossiers[species_id]
            pub = by_id[species_id]
            source_file = atlas.repo_relative(path)
            check(pub["source_file"] == source_file, pub["source_file"])
            extra = set(pub) - set(atlas.DOSSIER_KEYS) - {"source_file"}
            if ranked:
                check(extra == {"taxonomy_path", "github_doc_path"}, extra)
                check(pub["taxonomy_path"] == RANKED_TAXA[species_id], pub.get("taxonomy_path"))
                check(pub["github_doc_path"] == source_file, pub.get("github_doc_path"))
            else:
                check(extra == set(), extra)
                check(pub["source_file"] == f"species/{filename}", pub["source_file"])
            for key in atlas.DOSSIER_KEYS:
                check(pub[key] == rec[key], f"{species_id} field {key} drifted from Markdown JSON")
            check(atlas_obj["by_ott"][str(ott)] == species_id, atlas_obj["by_ott"])
            check(atlas_obj["by_slug"][slug] == species_id, atlas_obj["by_slug"])
            check(atlas_obj["by_slug"][species_id] == species_id, atlas_obj["by_slug"])
            if ranked:
                folder = RANKED_TAXA[species_id][-1]
                check(atlas_obj["by_slug"][folder] == species_id, atlas_obj["by_slug"])
                check(atlas_obj["by_slug"][folder.replace("_", "-")] == species_id, atlas_obj["by_slug"])
            for pid in rec["earth_periods"]:
                check(species_id in atlas_obj["by_period"][pid], f"{species_id} missing from by_period[{pid}]")
            check(pub["intake_type"] == intake, pub["intake_type"])
            check(pub["sci_name"] == sci, pub["sci_name"])
            table, lid, row, name, ozid = lookup(con, ott)
            check(str(ott) in cache["pinpoints_by_ott"], f"cache missing pinpoint {ott}")
            pp = cache["pinpoints_by_ott"][str(ott)]
            check(pp["lang"] == "en", pp)
            check(pp["results"][0]["ott"] == ott, pp)
            check(pp["results"][0]["ozid"] == ozid, pp)
            check(pp["results"][0]["pinpoint"] == f"@={ott}", pp)
            if table == "leaf":
                check(str(lid) in cache["leaves"], f"cache missing leaf {lid}")
                check(cache["leaves"][str(lid)] == row, f"leaf row mismatch {lid}")
            else:
                check(str(lid) in cache["nodes"], f"cache missing node {lid}")
                check(cache["nodes"][str(lid)] == row, f"node row mismatch {lid}")
            for ctrl in rec["close_negative_controls"] + rec["distant_convergent_peers"]:
                cott = int(ctrl["oz_ott"])
                ctable, cid, crow, _cname, cozid = lookup(con, cott)
                check(str(cott) in cache["pinpoints_by_ott"], f"cache missing control pinpoint {cott}")
                cpp = cache["pinpoints_by_ott"][str(cott)]
                check(cpp["results"][0]["ozid"] == cozid, cpp)
                if ctable == "leaf":
                    check(cache["leaves"][str(cid)] == crow, f"control leaf {cid}")
                else:
                    check(cache["nodes"][str(cid)] == crow, f"control node {cid}")
    finally:
        con.close()

    problems = problem_obj["problems"]
    check(problem_obj["problem_count"] == len(atlas.PROBLEM_TAGS), problem_obj["problem_count"])
    check(len(problems) == len(atlas.PROBLEM_TAGS), len(problems))
    check([p["id"] for p in problems] == list(atlas.PROBLEM_TAG_IDS), [p["id"] for p in problems])
    for spec, row in zip(atlas.PROBLEM_TAGS, problems):
        check(row["id"] == spec["id"], row)
        check(row["label_zh"] == spec["label_zh"], row)
        check(row["label_en"] == spec["label_en"], row)
        check(row["description_zh"] == spec["description_zh"], row)
        check(row["count"] == len(row["species_slugs"]) == len(row["species_otts"]), row)
        check(row["count"] >= 0, row)
    empty = [p["id"] for p in problems if p["count"] == 0]
    check(not empty, f"expected all {len(atlas.PROBLEM_TAGS)} problem tags covered, still empty: {empty}")
    intake = problem_obj["by_intake_type"]
    check(set(intake) == set(atlas.INTAKE_TYPES), intake)
    expected_intake = {t: sum(1 for row in FOCAL if row[5] == t) for t in atlas.INTAKE_TYPES}
    for t, cnt in expected_intake.items():
        check(intake[t] == cnt, f"intake {t}: {intake[t]} != {cnt}")

    check(cache["version"] == 1, cache["version"])
    check(isinstance(cache["generated_at"], str) and cache["generated_at"], "cache generated_at")
    for key in ("pinpoints_by_ott", "leaves", "nodes"):
        check(isinstance(cache[key], dict) and cache[key], key)

    spine = load(SPINE_PATH)
    spine_otts = sorted({int(r["ott"]) for r in spine if r.get("ott") is not None})
    con = connect()
    try:
        for ott in spine_otts:
            table, lid, row, _name, ozid = lookup(con, ott)
            check(str(ott) in cache["pinpoints_by_ott"], f"spine ott {ott} missing pinpoint")
            check(cache["pinpoints_by_ott"][str(ott)]["results"][0]["ozid"] == ozid, ott)
            if table == "leaf":
                check(str(lid) in cache["leaves"], f"spine leaf {lid} ott {ott}")
                check(cache["leaves"][str(lid)][1] == ott, cache["leaves"][str(lid)])
            else:
                check(str(lid) in cache["nodes"], f"spine node {lid} ott {ott}")
                check(cache["nodes"][str(lid)][1] == ott, cache["nodes"][str(lid)])
        check("1" in cache["nodes"], "root node id 1 missing")
        check(cache["nodes"]["1"][1] == 93302, cache["nodes"]["1"][:5])
    finally:
        con.close()

    # zh_names injection: curated clade labels that exist in zh_names.json
    zh = load(ROOT / "vendor" / "OZtree" / "localdb" / "zh_names.json")["by_ott"]
    first_vern = {}
    for ott, name in cache.get("vernacular_by_ott") or []:
        first_vern.setdefault(str(ott), name)
    for ott_str, label in zh.items():
        if ott_str in cache["pinpoints_by_ott"]:
            check(
                first_vern.get(ott_str) == label,
                f"zh inject {ott_str}: {first_vern.get(ott_str)!r} != {label!r}",
            )

    size = CACHE_PATH.stat().st_size
    check(size < 1_000_000, f"oz_static_cache.json {size} bytes exceeds 1 MB")

    # Live-format pinpoints: giraffe leaf ozid is negative leaf id.
    giraffe_pp = cache["pinpoints_by_ott"]["768674"]
    check(giraffe_pp == {"lang": "en", "results": [{"pinpoint": "@=768674", "ozid": -886240, "ott": 768674}]}, giraffe_pp)


def test_rebuild_matches_disk():
    fresh_atlas, fresh_problems, fresh_cache = atlas.build_all(generated_at="TEST")
    disk_atlas = load(ATLAS_PATH)
    disk_problems = load(PROBLEM_PATH)
    disk_cache = load(CACHE_PATH)
    check(atlas.strip_generated_at(disk_atlas) == atlas.strip_generated_at(fresh_atlas), "species_atlas.json stale")
    check(atlas.strip_generated_at(disk_problems) == atlas.strip_generated_at(fresh_problems), "problem_index.json stale")
    check(atlas.strip_generated_at(disk_cache) == atlas.strip_generated_at(fresh_cache), "oz_static_cache.json stale")
    if atlas.ranked_mode():
        index_path = atlas.SPECIES_INDEX_PATH
        check(index_path.is_file(), "missing species/README.md")
        fresh_index = atlas.render_species_index(atlas.current_records())
        disk_index = index_path.read_text(encoding="utf-8")
        check(disk_index == fresh_index, "species/README.md stale")
        issues = atlas.species_index_issues(disk_index, atlas.current_records())
        check(not issues, issues)


def main():
    test_dossiers()
    test_atlas_files()
    test_rebuild_matches_disk()
    extra = " + species/README.md" if atlas.ranked_mode() else ""
    print(f"ok {len(FOCAL)} species dossiers + species_atlas.json + problem_index.json + oz_static_cache.json" + extra)


if __name__ == "__main__":
    main()
