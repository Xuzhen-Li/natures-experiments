#!/usr/bin/env python3
"""Build clade_spine.json: one origin time and one verified local OTT per clade.

The seed roster is SEED_KEYS. Rows are the union of taxon_intros keys and
clade-lanes.md. If the archived novel graph index.json is still present, its
taxa (scientific_name / clade / taxon) are also unioned. Names are resolved
with one node scan and, for binomials only, one leaf scan. ott is never invented.
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
INTROS_PATH = ROOT / "vendor" / "OZtree" / "taxon_intros.json"
INDEX_PATH = ROOT / "evo-novel" / "graph" / "index.json"
LANES_PATH = ROOT / "evo-novel" / "canon" / "clade-lanes.md"
LIFE_PATH = ROOT / "evo-novel" / "canon" / "life-history.md"
SQLITE_PATH = ROOT / "vendor" / "OZtree" / "localdb" / "oz.sqlite"
OUT_PATH = HERE / "clade_spine.json"

OZ_SOURCE = "OneZoom node date (local oz.sqlite)"

# Ages copied only from a sentence in that intro's sources. Never invent.
# Applied only when oz_node and canon both leave origin_ma null.
TEXT_ORIGINS = {
    "cyanobacteria": {
        "origin_ma": 2600,
        "url": "https://openstax.org/books/biology-2e/pages/22-2-structure-of-prokaryotes-bacteria-and-archaea",
        "quote": (
            "The work further suggests that stromatolites that formed prior to the "
            "advent of cyanobacteria (about 2.6 billion years ago) photosynthesized "
            "in an anoxic environment and that because of the modifications of the "
            "Terrabacteria for land (resistance to drying and the possession of "
            "compounds that protect the organism from excess light), photosynthesis "
            "using oxygen may be closely linked to adaptations to survive on land."
        ),
    },
    "mollusca": {
        "origin_ma": 550,
        "url": "https://ucmp.berkeley.edu/taxa/inverts/mollusca/mollusca.php",
        "quote": (
            "They also have a very long and rich fossil record going back more than "
            "550 million years, making them one of the most common types of organism "
            "used by paleontologists to study the history of life."
        ),
    },
}

# Output order: clade-lanes spine, then taxon_intros keys not already listed.
SEED_KEYS = [
    "mol", "bac", "arc", "euk", "plantae", "fungi", "metazoa", "arthropoda",
    "chordata", "tetrapoda", "amniota", "dinosauria", "aves", "mammalia",
    "primates", "homo", "anthropocene", "xeno",
    "biota", "bacteria", "archaea", "eukaryota", "animalia", "vertebrata",
    "columba", "insecta", "mollusca", "cnidaria", "porifera", "cyanobacteria",
    "embryophyta", "magnoliopsida", "viridiplantae", "opisthokonta",
    "choanoflagellata", "ctenophora", "platyhelminthes", "annelida", "nematoda",
    "echinodermata", "hemichordata", "cephalochordata", "tunicata",
    "actinopterygii", "sarcopterygii", "chondrichthyes", "amphibia", "reptilia",
    "testudines", "squamata", "crocodylia", "theropoda", "chiroptera", "carnivora",
    "artiodactyla", "rodentia", "cetacea", "hominidae", "pan", "homo sapiens",
    "gymnospermae", "pinophyta", "bryophyta", "lycopodiophyta", "polypodiopsida",
    "ascomycota", "basidiomycota", "proteobacteria", "firmicutes", "actinobacteria",
    "euryarchaeota", "asgardarchaeota", "chelicerata", "crustacea", "myriapoda",
    "brachiopoda", "bryozoa", "tardigrada", "foraminifera", "dinoflagellata",
    "ciliophora", "alveolata", "amoebozoa", "rhodophyta", "chlorophyta",
    "angiospermae", "monocots", "eudicots", "synapsida", "sauropsida",
    "lissamphibia", "passeriformes", "hexapoda", "osteichthyes", "streptophyta",
    "charophyta", "ginkgoales", "cycadales", "apicomplexa", "oomycota",
    "radiolaria", "onychophora", "rotifera", "glaucophyta",
]

# Pin a local ott when several nodes share a scientific name and popularity
# picks the wrong clade. Checked against oz.sqlite; never invented.
OTT_OVERRIDE = {
    "ctenophora": 641212,
}
OTT_OVERRIDE_NOTE = {
    "ctenophora": (
        "Two local nodes are named Ctenophora. The higher-popularity ott 1043126 "
        "is a crane-fly genus under Tipulidae (Insecta) and was not used. This row "
        "uses ott 641212, the OneZoom node Ctenophora under Metazoa"
    ),
}

# Non-default lookup / canon. sci_name None means this key is not a taxon.
# synonyms are tried only when the exact scientific name is absent.
# canon: ("lane", lane_id) | ("lane", lane_id, clause) | ("event", anchor)
LOOKUP = {
    "mol": {"sci_name": None},
    "bac": {
        "sci_name": "Bacteria",
        "synonyms": ("Eubacteria",),
        "syn_note": (
            "Lane bac is the bacterial domain. The exact name Bacteria is absent "
            "in local oz.sqlite; Eubacteria is the standard synonym of that domain."
        ),
    },
    "arc": {"sci_name": "Archaea", "synonyms": ("Archaebacteria",)},
    "euk": {"sci_name": "Eukaryota"},
    "anthropocene": {"sci_name": None},
    "xeno": {"sci_name": None},
    "bacteria": {
        "synonyms": ("Eubacteria",),
        "syn_note": (
            "The exact name Bacteria is absent in local oz.sqlite; Eubacteria is "
            "the standard synonym of the bacterial domain."
        ),
        "canon": ("lane", "bac"),
    },
    "archaea": {
        "synonyms": ("Archaebacteria",),
        "canon": ("lane", "arc"),
        "caution": "The often-cited ott 996421 is not in this sqlite.",
    },
    "eukaryota": {"canon": ("lane", "euk")},
    "animalia": {
        "synonyms": ("Metazoa",),
        "syn_note": (
            "The exact name Animalia is absent in local oz.sqlite; Metazoa is the "
            "standard equivalent clade."
        ),
    },
    "plantae": {
        "synonyms": ("Archaeplastida",),
        "syn_note": (
            "The exact name Plantae is absent in local oz.sqlite. ott 543 is a "
            "liverwort leaf (Leptoscyphus physocalyx) and was not used. Archaeplastida "
            "is the local node for the red-algal, green-plant, and land-plant clade "
            "described in this project's plantae text."
        ),
    },
    "viridiplantae": {
        "synonyms": ("Chloroplastida",),
        "syn_note": (
            "The exact name Viridiplantae is absent in local oz.sqlite; Chloroplastida "
            "is the standard synonym of that green-plant clade."
        ),
    },
    "gymnospermae": {
        "synonyms": ("Acrogymnospermae",),
        "syn_note": (
            "The exact name Gymnospermae is absent in local oz.sqlite; Acrogymnospermae "
            "is the standard name of the crown gymnosperm clade."
        ),
    },
    "ginkgoales": {
        "synonyms": ("Ginkgoidae",),
        "syn_note": (
            "The exact name Ginkgoales is absent in local oz.sqlite; Ginkgoidae is "
            "the subclass-rank equivalent of the ginkgo clade in this tree "
            "(alongside Cycadidae and Gnetidae)."
        ),
    },
    "cycadales": {
        "synonyms": ("Cycadidae",),
        "syn_note": (
            "The exact name Cycadales is absent in local oz.sqlite; Cycadidae is "
            "the subclass-rank equivalent of the cycad clade in this tree."
        ),
    },
    "choanoflagellata": {
        "synonyms": ("Choanoflagellida",),
        "syn_note": (
            "The exact name Choanoflagellata is absent in local oz.sqlite; "
            "Choanoflagellida is the local spelling of the choanoflagellate clade."
        ),
    },
    "lycopodiophyta": {
        "synonyms": ("Lycopodiopsida",),
        "syn_note": (
            "The exact name Lycopodiophyta is absent in local oz.sqlite; "
            "Lycopodiopsida is the class-rank name of the lycophyte clade."
        ),
    },
    "oomycota": {
        "synonyms": ("Peronosporomycetes",),
        "syn_note": (
            "The exact name Oomycota is absent in local oz.sqlite; Peronosporomycetes "
            "is the class-rank name of the oomycete clade."
        ),
    },
    "artiodactyla": {
        "synonyms": ("Cetartiodactyla",),
        "syn_note": (
            "The exact name Artiodactyla is absent in local oz.sqlite; Cetartiodactyla "
            "is the monophyletic even-toed-ungulate clade including whales, which is "
            "how this project's artiodactyla text defines the group."
        ),
    },
    "osteichthyes": {
        "synonyms": ("Euteleostomi",),
        "syn_note": (
            "The exact name Osteichthyes is absent in local oz.sqlite; Euteleostomi "
            "is the local bony-vertebrate clade (ray-fins and lobe-fins, including tetrapods)."
        ),
    },
    "lissamphibia": {
        "synonyms": ("Amphibia",),
        "syn_note": (
            "The exact name Lissamphibia is absent in local oz.sqlite; Amphibia is "
            "the local crown-amphibian node (older than nested Batrachia)."
        ),
    },
    "angiospermae": {
        "synonyms": ("Magnoliopsida",),
        "syn_note": (
            "The exact name Angiospermae is absent in local oz.sqlite; Magnoliopsida "
            "is the local flowering-plant node (larger than Magnoliidae and Mesangiospermae), "
            "matching this project's magnoliopsida text."
        ),
    },
    "embryophyta": {
        "canon": ("lane", "plantae", "登陆"),
        "extra_note": "The often-cited ott 5342317 is not in this sqlite.",
    },
    "homo sapiens": {"canon": ("lane", "homo", "sapiens")},
    "biota": {"canon": ("event", "origin-of-life")},
    "dinosauria": {
        "caution": "The often-cited ott 90215 is not in this sqlite. Archosauria and Aves were not reused.",
    },
    "cyanobacteria": {
        "extra_note": "The often-cited ott 877769 is not in this sqlite.",
    },
    "pinophyta": {
        "caution": (
            "Pinales, Cupressales, and Araucariales are separate orders in this tree, "
            "so none was used as Pinophyta. Pinidae is absent."
        ),
    },
    "rhodophyta": {
        "caution": (
            "Rhodophyceae is a narrower class here (Porphyridiophyceae is a separate node) "
            "and was not used as Rhodophyta."
        ),
    },
    "radiolaria": {
        "caution": (
            "Polycystinea is only a subgroup, and Retaria also includes foraminifera; "
            "neither was used as Radiolaria."
        ),
    },
    "charophyta": {
        "caution": "Streptophyta includes land plants and was not used as Charophyta.",
    },
    "crustacea": {
        "caution": "Pancrustacea includes hexapods and was not used as Crustacea.",
    },
    "reptilia": {
        "caution": "Sauropsida is a separate spine key and was not reused.",
    },
    "synapsida": {
        "caution": "Mammalia is the crown, not this stem clade, and was not reused.",
    },
    "theropoda": {
        "caution": "Aves is a separate spine key and was not reused.",
    },
    "homo": {
        "caution": "The Homo sapiens leaf is a different row and was not used as the genus.",
    },
    "monocots": {
        "sci_name": "Liliopsida",
        "synonyms": ("Monocotyledoneae", "Petrosaviidae"),
    },
    "eudicots": {
        "sci_name": "Eudicots",
        "synonyms": ("eudicotyledons", "Pentapetalae"),
    },
    "firmicutes": {"synonyms": ("Bacillota",)},
    "proteobacteria": {"synonyms": ("Pseudomonadota",)},
    "asgardarchaeota": {"synonyms": ("Asgardarchaeia", "Asgard")},
}

_RANGE = re.compile(
    r"(\d+(?:\.\d+)?)\s*[\u2012\u2013\u2014\-]\s*(\d+(?:\.\d+)?)\s*(Ga|Ma|ka)\b",
    re.IGNORECASE,
)
_SINGLE = re.compile(r"(\d+(?:\.\d+)?)\s*(Ga|Ma|ka)\b", re.IGNORECASE)


def tidy(n):
    """Snap binary float dust; whole numbers become int."""
    if n is None:
        return None
    n = round(float(n), 6)
    if n == int(n):
        return int(n)
    return n


def _scale(unit: str, number: str) -> float:
    n = float(number)
    u = unit.lower()
    if u == "ga":
        return n * 1000.0
    if u == "ka":
        return n * 0.001
    return n


def ages_ma(text: str) -> list[float]:
    """Every explicit Ga/Ma/ka age in text, converted to Ma.

    A range like 4.1–3.5 Ga gives both endpoints. The shared unit is not
    left attached only to the second number.
    """
    if not text:
        return []
    vals: list[float] = []
    masked = list(text)
    for m in _RANGE.finditer(text):
        vals.append(_scale(m.group(3), m.group(1)))
        vals.append(_scale(m.group(3), m.group(2)))
        for i in range(m.start(), m.end()):
            masked[i] = " "
    for m in _SINGLE.finditer("".join(masked)):
        vals.append(_scale(m.group(2), m.group(1)))
    return vals


def older_ma(text: str):
    vals = ages_ma(text)
    if not vals:
        return None
    return tidy(max(vals))


def clause_text(cell: str, needle: str | None) -> str:
    if not needle:
        return cell
    parts = re.split(r"[；;]", cell)
    hits = [p for p in parts if needle.casefold() in p.casefold()]
    return " ".join(hits)


def latin_name(key: str) -> str:
    parts = key.split(" ")
    head = parts[0][:1].upper() + parts[0][1:]
    if len(parts) == 1:
        return head
    return head + " " + " ".join(p.lower() for p in parts[1:])


def parse_lane_cells(text: str) -> dict[str, str]:
    """clade id -> raw first-appearance cell from the lane table."""
    out: dict[str, str] = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        key = cells[0]
        if not key or key == "clade" or set(key) <= set("-: "):
            continue
        out[key] = cells[3]
    return out


def event_line(text: str, anchor: str) -> str:
    for line in text.splitlines():
        if anchor in line and line.strip().startswith("|"):
            return line
    raise SystemExit(f"life-history.md has no table row for {anchor}")


def source_keys() -> set[str]:
    intros = json.loads(INTROS_PATH.read_text(encoding="utf-8"))["by_name"]
    keys = set(intros)
    lanes = parse_lane_cells(LANES_PATH.read_text(encoding="utf-8"))
    keys.update(lanes)
    if INDEX_PATH.is_file():
        index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
        for node in index.get("nodes") or []:
            clade = (node.get("clade") or "").strip()
            if clade:
                keys.add(clade)
            sci = (node.get("scientific_name") or "").strip().lower()
            if sci:
                keys.add(sci)
            taxon = node.get("taxon")
            if isinstance(taxon, str) and taxon.strip():
                keys.add(taxon.strip().lower())
    return keys


def _check_seed() -> None:
    keys = source_keys()
    seed = SEED_KEYS
    if len(seed) != len(set(seed)):
        dupes = sorted({k for k in seed if seed.count(k) > 1})
        raise SystemExit(f"duplicate seed keys: {dupes}")
    missing = sorted(keys - set(seed))
    extra = sorted(set(seed) - keys)
    if missing or extra:
        raise SystemExit(f"seed != source union; missing={missing} extra={extra}")
    unknown = sorted(set(LOOKUP) - set(seed))
    if unknown:
        raise SystemExit(f"LOOKUP keys not in seed: {unknown}")
    for key, rec in TEXT_ORIGINS.items():
        if key not in seed:
            raise SystemExit(f"TEXT_ORIGINS key not in seed: {key}")
        if rec.get("origin_ma") is None or not rec.get("url") or not str(rec.get("quote") or "").strip():
            raise SystemExit(f"TEXT_ORIGINS {key} needs origin_ma, url, and quote")


def spec_for(key: str) -> dict:
    spec = dict(LOOKUP.get(key) or {})
    if "sci_name" not in spec:
        spec["sci_name"] = latin_name(key)
    spec.setdefault("synonyms", ())
    spec.setdefault("syn_note", "")
    spec.setdefault("canon", None)
    spec.setdefault("caution", "")
    spec.setdefault("extra_note", "")
    return spec


def wanted_names() -> set[str]:
    names: set[str] = set()
    for key in SEED_KEYS:
        spec = spec_for(key)
        if spec["sci_name"]:
            names.add(spec["sci_name"])
        names.update(spec["synonyms"])
    return {n for n in names if n}


def scan_table(con: sqlite3.Connection, table: str, names: set[str]) -> dict[str, list[dict]]:
    """One pass over `table`. Node name/age are row[4]/row[3]; leaf name is row[3]."""
    if not names:
        return {}
    lowered = sorted({n.casefold() for n in names})
    marks = ",".join("?" * len(lowered))
    if table == "node":
        sql = (
            "SELECT ott, json_extract(row, '$[2]'), json_extract(row, '$[3]'), "
            f"json_extract(row, '$[4]') FROM node "
            f"WHERE lower(json_extract(row, '$[4]')) IN ({marks})"
        )
    elif table == "leaf":
        sql = (
            "SELECT ott, json_extract(row, '$[2]'), NULL, "
            f"json_extract(row, '$[3]') FROM leaf "
            f"WHERE lower(json_extract(row, '$[3]')) IN ({marks})"
        )
    else:
        raise SystemExit(f"unknown table {table}")
    grouped: dict[str, list[dict]] = {}
    for ott, pop, age, name in con.execute(sql, lowered):
        if not name or ott is None:
            continue
        hit = {
            "ott": int(ott),
            "pop": float(pop) if pop is not None else 0.0,
            "age": tidy(age) if table == "node" else None,
            "name": name,
            "table": table,
        }
        grouped.setdefault(name.casefold(), []).append(hit)
    return grouped


def choose(hits: list[dict]) -> tuple[dict, list[dict]] | tuple[None, list]:
    usable = [h for h in hits if h.get("ott") is not None]
    if not usable:
        return None, []
    usable.sort(key=lambda h: (-(h["pop"] or 0.0), int(h["ott"])))
    return usable[0], usable


def lookup_name(node_ix, leaf_ix, sci: str | None, synonyms: tuple[str, ...]):
    """Prefer an exact node name, then a listed synonym node, then a species leaf."""
    if sci:
        best, all_hits = choose(node_ix.get(sci.casefold(), []))
        if best:
            return best, all_hits, False
        for syn in synonyms:
            best, all_hits = choose(node_ix.get(syn.casefold(), []))
            if best:
                return best, all_hits, True
        if " " in sci:
            best, all_hits = choose(leaf_ix.get(sci.casefold(), []))
            if best:
                return best, all_hits, False
    return None, [], False


def load_checked(con: sqlite3.Connection, hit: dict) -> dict:
    """Re-read the winning row so oz_name and age come from the JSON array itself."""
    table = hit["table"]
    row = con.execute(f"SELECT row FROM {table} WHERE ott=?", (hit["ott"],)).fetchone()
    if row is None:
        raise SystemExit(f"ott {hit['ott']} disappeared from {table}")
    arr = json.loads(row[0])
    if table == "node":
        name, age = arr[4], tidy(arr[3])
    else:
        name, age = arr[3], None
    if (name or "").casefold() != hit["name"].casefold():
        raise SystemExit(f"ott {hit['ott']} name {name!r} != scan {hit['name']!r}")
    return {"ott": int(hit["ott"]), "name": name, "age": age, "table": table}


def canon_for(key: str, spec: dict, lanes: dict[str, str], life: str):
    """Return (age_ma, source, raw_cell) or (None, None, None)."""
    canon = spec.get("canon")
    if canon is None and key in lanes:
        canon = ("lane", key)
    if not canon:
        return None, None, None
    kind = canon[0]
    if kind == "lane":
        lane_id = canon[1]
        needle = canon[2] if len(canon) > 2 else None
        cell = lanes.get(lane_id)
        if cell is None:
            raise SystemExit(f"{key} canon lane {lane_id} missing")
        text = clause_text(cell, needle)
        age = older_ma(text)
        return age, f"evo-novel/canon/clade-lanes.md#{lane_id}", text if age is not None else cell
    if kind == "event":
        anchor = canon[1]
        line = event_line(life, anchor)
        age = older_ma(line)
        return age, f"evo-novel/canon/life-history.md#{anchor}", line
    raise SystemExit(f"bad canon spec for {key}: {canon}")


def join_notes(parts: list[str]) -> str | None:
    cleaned = [p.strip().rstrip(".") for p in parts if p and p.strip()]
    if not cleaned:
        return None
    return ". ".join(cleaned) + "."


def build_rows(con: sqlite3.Connection) -> list[dict]:
    intros = json.loads(INTROS_PATH.read_text(encoding="utf-8"))["by_name"]
    lanes = parse_lane_cells(LANES_PATH.read_text(encoding="utf-8"))
    life = LIFE_PATH.read_text(encoding="utf-8")
    names = wanted_names()
    binomials = {n for n in names if " " in n}
    node_ix = scan_table(con, "node", names)
    leaf_ix = scan_table(con, "leaf", binomials)

    pending: list[dict] = []
    for key in SEED_KEYS:
        spec = spec_for(key)
        sci = spec["sci_name"]
        hit, all_hits, used_syn = lookup_name(node_ix, leaf_ix, sci, tuple(spec["synonyms"]))
        forced = OTT_OVERRIDE.get(key)
        if forced is not None:
            picked = next((h for h in all_hits if h["ott"] == forced), None)
            if picked is None:
                raise SystemExit(f"{key} override ott {forced} is not a local node named {sci}")
            hit = picked
        checked = load_checked(con, hit) if hit else None
        canon_age, canon_source, canon_cell = canon_for(key, spec, lanes, life)
        oz_age = checked["age"] if checked else None
        text = TEXT_ORIGINS.get(key)
        if oz_age is not None:
            origin, kind, source = oz_age, "oz_node", OZ_SOURCE
            used_canon = False
        elif canon_age is not None:
            origin, kind, source = canon_age, "canon", canon_source
            used_canon = True
        elif text and text.get("origin_ma") is not None:
            origin, kind, source = tidy(text["origin_ma"]), "text", text["url"]
            used_canon = False
        else:
            origin, kind, source = None, None, None
            used_canon = False
        intro = intros.get(key) or {}
        label = intro.get("label_zh") or None
        signpost = intro.get("period_hint") or None
        pending.append({
            "key": key,
            "sci_name": sci,
            "label_zh": label,
            "ott": checked["ott"] if checked else None,
            "oz_name": checked["name"] if checked else None,
            "oz_age_ma": oz_age,
            "origin_ma": origin,
            "origin_kind": kind,
            "origin_source": source,
            "_used_syn": used_syn,
            "_all_hits": all_hits,
            "_spec": spec,
            "_used_canon": used_canon,
            "_canon_cell": canon_cell or "",
            "_canon_source": canon_source,
            "signpost_period": signpost,
        })

    by_ott: dict[int, list[str]] = {}
    for row in pending:
        if row["ott"] is not None:
            by_ott.setdefault(row["ott"], []).append(row["key"])

    rows = []
    for row in pending:
        spec = row["_spec"]
        parts: list[str] = []
        if row["_used_syn"] and spec["syn_note"]:
            parts.append(spec["syn_note"])
        if row["sci_name"] is None:
            parts.append("Not a OneZoom taxon")
        elif row["ott"] is None:
            tried = [row["sci_name"], *spec["synonyms"]]
            parts.append("No local OneZoom node named " + " / ".join(tried))
            if spec["caution"]:
                parts.append(spec["caution"])
        elif spec["caution"]:
            parts.append(spec["caution"])
        if spec["extra_note"]:
            parts.append(spec["extra_note"])
        if row["_used_canon"] and row["_canon_source"] != f"evo-novel/canon/clade-lanes.md#{row['key']}":
            clause = ""
            canon = spec.get("canon") or ()
            if len(canon) > 2:
                clause = f", clause {canon[2]!r}"
            parts.append(f"Canon age from {row['_canon_source']}{clause}")
        if row["_used_canon"] and "[待确认]" in (row["_canon_cell"] or ""):
            parts.append("Source age is marked [待确认]; the older bound was used")
        if row["origin_kind"] == "text":
            quoted = TEXT_ORIGINS[row["key"]]["quote"]
            parts.append("Quoted age: " + quoted)
        hits = row["_all_hits"]
        forced = OTT_OVERRIDE.get(row["key"])
        if len(hits) > 1 and forced is not None and row["ott"] == forced:
            parts.append(OTT_OVERRIDE_NOTE[row["key"]])
        elif len(hits) > 1:
            others = []
            for h in hits:
                if h["ott"] == row["ott"]:
                    continue
                age = "null" if h["age"] is None else str(h["age"])
                others.append(f"ott {h['ott']} age {age}")
            parts.append(
                f"{len(hits)} local nodes are named {row['oz_name']}; "
                f"kept the higher-popularity ott {row['ott']} "
                f"(others: {'; '.join(others)})"
            )
        mates = [k for k in by_ott.get(row["ott"], []) if k != row["key"]] if row["ott"] is not None else []
        if mates:
            parts.append(
                "Shares OneZoom ott "
                + str(row["ott"])
                + " with key "
                + ", ".join(sorted(mates))
            )
        if row["origin_ma"] is None and not any("[待确认]" in p for p in parts):
            parts.append("[待确认]")
        note = join_notes(parts)
        if row["origin_ma"] is None and (not note or "[待确认]" not in note):
            note = join_notes(parts + ["[待确认]"])
        rows.append({
            "key": row["key"],
            "sci_name": row["sci_name"],
            "label_zh": row["label_zh"],
            "ott": row["ott"],
            "oz_name": row["oz_name"],
            "oz_age_ma": row["oz_age_ma"],
            "origin_ma": row["origin_ma"],
            "origin_kind": row["origin_kind"],
            "origin_source": row["origin_source"],
            "signpost_period": row["signpost_period"],
            "note": note,
        })
    return rows


def build() -> list[dict]:
    _check_seed()
    con = sqlite3.connect(f"file:{SQLITE_PATH}?mode=ro&immutable=1", uri=True)
    try:
        con.execute("PRAGMA query_only=ON")
        rows = build_rows(con)
    finally:
        con.close()
    OUT_PATH.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return rows


def main() -> int:
    rows = build()
    with_ott = sum(1 for r in rows if r["ott"] is not None)
    kinds: dict[str, int] = {}
    for r in rows:
        kinds[str(r["origin_kind"])] = kinds.get(str(r["origin_kind"]), 0) + 1
    print(f"wrote {OUT_PATH.name} rows={len(rows)} ott={with_ott} no_ott={len(rows) - with_ott} kinds={kinds}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
