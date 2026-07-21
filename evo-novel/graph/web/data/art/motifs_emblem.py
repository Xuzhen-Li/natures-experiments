from __future__ import annotations
import math
import re
from PIL import Image
from art.primitives import (
    EM, blend, fill_ellipse, fill_rect, put, hsv_rgb, id_hash_int, color_from_id,
    mono_letters, draw_mono,
)
CLADE_RING = {
    "bac": (80, 180, 120), "arc": (140, 100, 200), "euk": (100, 160, 220),
    "fungi": (180, 120, 90), "plantae": (60, 160, 80), "metazoa": (200, 140, 100),
    "porifera": (160, 140, 180), "cnidaria": (220, 100, 140), "ctenophora": (180, 160, 220),
    "arthropoda": (200, 150, 60), "mol": (140, 160, 180), "chordata": (80, 140, 200),
    "tetrapoda": (90, 160, 100), "amniota": (120, 150, 90), "dinosauria": (100, 140, 70),
    "aves": (90, 130, 200), "mammalia": (170, 130, 90), "primates": (190, 140, 100),
    "homo": (210, 170, 130),
}

SILHOUETTE_BY_CLADE = {
    "bac": "cell", "arc": "cell", "euk": "cell", "fungi": "mushroom",
    "plantae": "leaf", "metazoa": "blob", "porifera": "sponge",
    "cnidaria": "jelly", "ctenophora": "jelly", "arthropoda": "bug",
    "mol": "shell", "chordata": "fish", "tetrapoda": "quad",
    "amniota": "quad", "dinosauria": "dino", "aves": "bird",
    "mammalia": "mammal", "primates": "primate", "homo": "human",
}

# Curated taxon-id → representative silhouette. Keyed to the real ids in the
# pack so a reader can tell the group at a glance (cat/dog/bear/whale, beetle/
# butterfly/ant, snail/clam/octopus, fern/conifer/ginkgo, …). Ids not listed
# fall back to keyword rules then the clade default.
KIND_BY_ID = {
    # ── Mammals ──
    "carnivora": "cat", "felidae": "cat", "canidae": "dog", "ursidae": "bear",
    "mustelidae": "dog",
    "perissodactyla": "horse", "equidae": "horse",
    "proboscidea": "elephant", "elephantidae": "elephant",
    "artiodactyla": "bovid", "bovidae": "bovid", "cervidae": "deer",
    "cetacea": "whale", "delphinidae": "whale", "balaenopteridae": "whale",
    "chiroptera": "bat", "vespertilionidae": "bat", "pteropodidae": "bat",
    "rodentia": "rodent", "muridae": "rodent", "cricetidae": "rodent", "sciuridae": "rodent",
    "lagomorpha": "rabbit", "leporidae": "rabbit", "ochotonidae": "rabbit",
    "eulipotyphla": "rodent", "soricidae": "rodent", "talpidae": "rodent", "erinaceidae": "rodent",
    "macropodidae": "kangaroo", "phascolarctidae": "bear",
    "bradypodidae": "sloth", "myrmecophagidae": "anteater",
    "pholidota": "anteater", "manidae": "anteater", "pilosa": "sloth",
    "sirenia": "seal", "trichechidae": "seal", "dugongidae": "seal",
    "primates": "primate", "strepsirrhini": "primate", "lemuridae": "primate",
    "lorisidae": "primate", "galagidae": "primate", "cheirogaleidae": "primate",
    "indriidae": "primate", "daubentoniidae": "primate",
    "haplorhini": "monkey", "simiiformes": "monkey", "platyrrhini": "monkey",
    "cebidae": "monkey", "atelidae": "monkey", "pitheciidae": "monkey",
    "aotidae": "monkey", "callitrichidae": "monkey", "catarrhini": "monkey",
    "cercopithecoidea": "monkey", "cercopithecidae": "monkey",
    "hominoidea": "ape", "hylobatidae": "ape", "hominidae": "ape", "homininae": "ape",
    "pongo": "ape", "gorilla": "ape", "pan": "ape", "g-hylobatidae": "ape",
    # ── Birds ──
    "accipitriformes": "raptor", "accipitridae": "raptor", "falconiformes": "raptor",
    "falconidae": "raptor", "cathartiformes": "raptor", "cathartidae": "raptor",
    "strigiformes": "owl", "strigidae": "owl",
    "anseriformes": "waterfowl", "anatidae": "waterfowl",
    "sphenisciformes": "penguin", "spheniscidae": "penguin",
    "psittaciformes": "parrot", "psittacidae": "parrot",
    "piciformes": "woodpecker", "picidae": "woodpecker", "ramphastidae": "parrot",
    "apodiformes": "hummingbird", "trochilidae": "hummingbird",
    "struthioniformes": "ratite", "struthionidae": "ratite",
    "tinamiformes": "ratite", "tinamidae": "ratite",
    "phoenicopteriformes": "flamingo", "phoenicopteridae": "flamingo",
    "ciconiiformes": "heron", "ciconiidae": "heron", "ardeidae": "heron",
    "gruiformes": "heron", "gruidae": "heron", "pelecaniformes": "heron", "pelecanidae": "heron",
    # ── Reptiles ──
    "testudines": "turtle", "testudinidae": "turtle", "cheloniidae": "turtle",
    "crocodilia": "croc", "crocodylidae": "croc", "alligatoridae": "croc", "archosauria": "croc",
    "squamata": "snake", "colubridae": "snake", "viperidae": "snake",
    "lepidosauria": "lizard", "gekkonidae": "lizard", "rhynchocephalia": "lizard",
    "sphenodontidae": "lizard", "sauropsida": "lizard",
    # ── Amphibians ──
    "anura": "frog", "ranidae": "frog", "bufonidae": "frog", "amphibia": "frog",
    "caudata": "salamander", "salamandridae": "salamander",
    "gymnophiona": "worm", "caeciliidae": "worm",
    # ── Fish / early chordates ──
    "chondrichthyes": "shark", "elasmobranchii": "shark", "holocephali": "shark",
    "sarcopterygii": "coelacanth", "coelacanthiformes": "coelacanth",
    "latimeriidae": "coelacanth", "dipnoi": "fish",
    "myxini": "lamprey", "petromyzontida": "lamprey",
    "actinopterygii": "fish", "teleostei": "fish", "holostei": "fish",
    "chondrostei": "fish", "osteichthyes": "fish",
    # ── Arthropods ──
    "coleoptera": "beetle", "scarabaeidae": "beetle",
    "lepidoptera": "butterfly", "nymphalidae": "butterfly", "pieridae": "butterfly",
    "sphingidae": "butterfly",
    "hymenoptera": "bee", "apidae": "bee", "formicidae": "ant",
    "diptera": "fly", "culicidae": "fly",
    "odonata": "dragonfly", "libellulidae": "dragonfly", "aeshnidae": "dragonfly",
    "orthoptera": "grasshopper", "acrididae": "grasshopper", "gryllidae": "grasshopper",
    "mantodea": "mantis", "mantidae": "mantis",
    "blattodea": "roach", "blattidae": "roach", "termitidae": "roach",
    "hemiptera": "cicada", "cicadidae": "cicada", "aphididae": "cicada", "pentatomidae": "cicada",
    "araneae": "spider", "araneidae": "spider", "salticidae": "spider",
    "acari": "spider", "ixodidae": "spider", "opiliones": "spider", "pycnogonida": "spider",
    "scorpiones": "scorpion", "scorpionidae": "scorpion",
    "decapoda": "crab", "portunidae": "crab", "merostomata": "crab",
    "palaemonidae": "shrimp", "amphipoda": "shrimp", "gammaridae": "shrimp",
    "isopoda": "shrimp", "armadillidiidae": "shrimp", "malacostraca": "shrimp",
    "chilopoda": "centipede", "diplopoda": "millipede",
    "trilobita": "trilobite", "insecta": "bug",
    # ── Molluscs ──
    "mollusca": "snail", "gastropoda": "snail", "bivalvia": "clam",
    "cephalopoda": "octopus", "polyplacophora": "chiton",
    "brachiopoda": "clam",
    # ── Echinoderms ──
    "echinodermata": "starfish", "asteroidea": "starfish", "ophiuroidea": "starfish",
    "echinoidea": "urchin", "holothuroidea": "seacucumber", "crinoidea": "crinoid",
    # ── Cnidaria / basal ──
    "cnidaria": "jelly", "scyphozoa": "jelly", "cubozoa": "jelly", "staurozoa": "jelly",
    "anthozoa": "coral", "hydrozoa": "anemone",
    "porifera": "sponge", "ctenophora": "jelly", "ectoprocta": "coral",
    "placozoa": "blob", "xenacoelomorpha": "flatworm",
    # ── Worms ──
    "platyhelminthes": "flatworm", "turbellaria": "flatworm", "trematoda": "flatworm",
    "cestoda": "flatworm", "monogenea": "flatworm",
    "nematoda": "worm", "nematomorpha": "worm", "nemertea": "worm",
    "onychophora": "worm", "priapulida": "worm", "sipuncula": "worm",
    "annelida": "earthworm", "polychaeta": "earthworm", "oligochaeta": "earthworm",
    "hirudinea": "leech", "tardigrada": "tardigrade",
    # ── Plants ──
    "rhodophyta": "redalga",
    "chlorophyta": "greenalga", "charophyta": "greenalga", "glaucophyta": "greenalga",
    "bryophyta": "moss", "marchantiophyta": "moss", "anthocerotophyta": "moss", "bryophytes": "moss",
    "lycopodiophyta": "clubmoss",
    "polypodiophyta": "fern", "polypodiopsida": "fern", "marattiopsida": "fern", "psilotopsida": "fern",
    "equisetopsida": "horsetail",
    "cycadales": "cycad", "cycadaceae": "cycad",
    "ginkgoales": "ginkgo", "ginkgoaceae": "ginkgo",
    "coniferales": "conifer", "pinaceae": "conifer", "cupressaceae": "conifer",
    "gnetales": "conifer", "gnetaceae": "conifer", "ephedraceae": "conifer",
    "gymnosperms": "conifer", "spermatophyta": "seed",
    "poales": "grass", "poaceae": "grass",
    "arecales": "palm", "arecaceae": "palm",
    "asparagales": "orchid", "orchidaceae": "orchid",
    "caryophyllales": "cactus", "cactaceae": "cactus",
    "nymphaeales": "waterlily", "nymphaeaceae": "waterlily",
    "fagales": "tree", "fagaceae": "tree", "betulaceae": "tree", "juglandaceae": "tree",
    "angiosperms": "flower", "magnoliids": "flower",
    # ── Microbes ──
    "spirochaetes": "spiral", "deinococcus-thermus": "coccus",
    "cyanobacteria": "greenalga",
}


# 3x5 pixel font rows (bits = columns L→R)
def _token_hit(blob: str, key: str) -> bool:
    """Substring match; short keys need token boundaries (avoid plantae⊃ant)."""
    if len(key) <= 3:
        return re.search(rf"(^|[^a-z0-9]){re.escape(key)}([^a-z0-9]|$)", blob) is not None
    return key in blob


def emblem_kind(node: dict) -> str:
    nid = (node.get("id") or "").lower()
    clade = node.get("clade") or ""
    zh = node.get("label_zh") or ""
    en = (node.get("label_en") or "").lower()
    blob = nid + " " + en
    # curated id → representative silhouette (highest priority)
    if nid in KIND_BY_ID:
        return KIND_BY_ID[nid]
    if nid in ("luca", "root", "tol"):
        return "cell"
    if nid in ("bac", "arc", "euk") or clade in ("bac", "arc"):
        return "cell" if clade == "arc" or nid in ("arc", "euk", "luca") else "rod"
    if nid == "fungi" or clade == "fungi":
        return "mushroom"
    if nid == "plantae":
        return "seed"
    overrides = [
        (("bird", "aves", "passer", "falco", "owl"), "bird"),
        (("dino", "saur", "tyranno", "raptor"), "dino"),
        (("fish", "shark", "teleost", "chondrich"), "fish"),
        (("mammal", "canis", "felis", "bos", "equus"), "mammal"),
        (("homo", "human", "sapiens", "neander"), "human"),
        (("primate", "ape", "lemur", "homin"), "primate"),
        (("fern", "moss", "lycopod"), "fern"),
        (("flower", "rosa", "orchid", "aster", "magnoli"), "flower"),
        (("tree", "oak", "pine", "conifer", "ginkgo"), "tree"),
        (("grass", "poa", "bamboo"), "grass"),
        (("fungi", "mushroom", "yeast", "asco", "basidio"), "mushroom"),
        (("insect", "beetle", "formic", "apis", "lepid", "diptera", "coleopter"), "bug"),
        (("spider", "scorp", "tick"), "spider"),
        (("crab", "lobster", "crust"), "crab"),
        (("snake", "serp", "lizard"), "snake"),
        (("frog", "amphib", "toad"), "frog"),
        (("cyano", "proteobact", "firmicut"), "cell"),
        (("trilob",), "trilobite"),
        (("coral", "anemone"), "jelly"),
        (("sponge",), "sponge"),
        (("whale", "dolphin", "cetace"), "whale"),
        (("bat",), "bat"),
    ]
    for keys, kind in overrides:
        if any(_token_hit(blob, k) for k in keys):
            return kind
    if "真菌" in zh:
        return "mushroom"
    if "鸟" in zh:
        return "bird"
    if "恐龙" in zh:
        return "dino"
    if "哺乳" in zh:
        return "mammal"
    if "昆虫" in zh:
        return "bug"
    # family/order suffix fallbacks so unlisted taxa still read by big group
    if clade == "plantae":
        if nid.endswith(("aceae", "ales")):
            return "flower"   # flowering-plant family/order default
        return "leaf"
    if clade == "aves":
        return "bird"
    if clade in ("mammalia",):
        return "mammal"
    if clade == "arthropoda":
        return "bug"
    if clade == "primates":
        return "monkey"
    return SILHOUETTE_BY_CLADE.get(clade, "blob")


def draw_sil(px, kind, cx, cy, color, variant=0, size=EM):
    w = h = size
    v = variant % 4
    from art.sil_taxa import TAXA_SIL
    if kind in TAXA_SIL:
        TAXA_SIL[kind](px, cx, cy, color, v, w, h)
        return
    if kind == "cell":
        a, b = [(9, 6), (7, 9), (10, 5), (8, 8)][v]
        fill_ellipse(px, cx, cy, a, b, color, w, h)
        fill_ellipse(px, cx - 2, cy - 2, 2, 2, blend(color, (255, 255, 255), 0.45), w, h)
        if v % 2:
            for i in range(1, 7):
                put(px, cx + a + i, cy + int(math.sin(i + v) * 2), color, w, h)
    elif kind == "mushroom":
        fill_ellipse(px, cx, cy - 4 - v, 9 + v, 5 + v // 2, color, w, h)
        fill_rect(px, cx - 1 - v // 2, cy - 2, cx + 2 + v // 2, cy + 10, blend(color, (80, 60, 40), 0.3), w, h)
    elif kind == "leaf":
        if v == 0:
            fill_ellipse(px, cx, cy, 7, 12, color, w, h)
            for i in range(-10, 11):
                put(px, cx, cy + i, blend(color, (20, 40, 20), 0.4), w, h)
        elif v == 1:
            for dx in (-6, 0, 6):
                fill_ellipse(px, cx + dx, cy + abs(dx) // 2, 4, 7, color, w, h)
        elif v == 2:
            for i in range(14):
                put(px, cx, cy - 6 + i, color, w, h)
                put(px, cx - 1, cy - 4 + i, blend(color, (0, 0, 0), 0.2), w, h)
        else:
            fill_ellipse(px, cx - 4, cy - 2, 5, 5, color, w, h)
            fill_ellipse(px, cx + 4, cy - 2, 5, 5, color, w, h)
            fill_ellipse(px, cx, cy + 4, 7, 8, color, w, h)
    elif kind == "grass":
        for i in range(5 + v):
            x = cx - 8 + i * 4
            for k in range(10 + v):
                put(px, x + (k % 2), cy + 8 - k, color, w, h)
    elif kind == "fern":
        for i in range(12):
            put(px, cx, cy + 6 - i, color, w, h)
            put(px, cx - 2 - i // 3 - v, cy + 4 - i, color, w, h)
            put(px, cx + 2 + i // 3 + v, cy + 4 - i, color, w, h)
    elif kind == "flower":
        n = 5 + v
        for i in range(n):
            ang = i * (math.pi * 2 / n)
            fill_ellipse(px, cx + int(math.cos(ang) * 6), cy + int(math.sin(ang) * 6), 3, 3, color, w, h)
        fill_ellipse(px, cx, cy, 3, 3, (255, 220, 80), w, h)
    elif kind == "tree":
        fill_rect(px, cx - 1, cy - 2, cx + 2, cy + 12, (90, 60, 35), w, h)
        if v == 0:
            fill_ellipse(px, cx, cy - 8, 10, 9, color, w, h)
        elif v == 1:
            for i in range(14):
                half = 1 + i // 2
                fill_rect(px, cx - half, cy - 14 + i, cx + half + 1, cy - 13 + i, color, w, h)
        elif v == 2:
            fill_ellipse(px, cx - 4, cy - 6, 7, 7, color, w, h)
            fill_ellipse(px, cx + 4, cy - 4, 7, 7, color, w, h)
        else:
            fill_ellipse(px, cx, cy - 6, 11, 6, color, w, h)
            fill_ellipse(px, cx, cy - 12, 7, 5, color, w, h)
    elif kind == "blob":
        fill_ellipse(px, cx, cy, 10 + v, 8, color, w, h)
    elif kind == "sponge":
        fill_ellipse(px, cx, cy, 9, 11, color, w, h)
        for i in range(6 + v):
            put(px, cx - 5 + (i * 3) % 11, cy - 4 + (i * 2) % 10, blend(color, (0, 0, 0), 0.4), w, h)
    elif kind == "jelly":
        fill_ellipse(px, cx, cy - 4, 10, 7, color, w, h)
        for i in range(-6, 7, 2 + v):
            for k in range(8):
                put(px, cx + i, cy + 2 + k, color, w, h)
    elif kind == "bug":
        fill_ellipse(px, cx, cy, 8 + v // 2, 5, color, w, h)
        fill_ellipse(px, cx - 8, cy, 4, 3 + v // 2, blend(color, (40, 30, 20), 0.2), w, h)
        for i in range(3):
            put(px, cx - 2 + i * 3, cy + 5 + i % 2, color, w, h)
    elif kind == "spider":
        fill_ellipse(px, cx, cy, 5, 5, color, w, h)
        for side in (-1, 1):
            for i in range(4):
                for k in range(6):
                    put(px, cx + side * (4 + k), cy - 4 + i * 2 + k // 3, color, w, h)
    elif kind == "crab":
        fill_ellipse(px, cx, cy, 9, 5, color, w, h)
        fill_ellipse(px, cx - 10, cy - 2, 4, 3, color, w, h)
        fill_ellipse(px, cx + 10, cy - 2, 4, 3, color, w, h)
    elif kind == "shell":
        fill_ellipse(px, cx, cy, 10, 8, color, w, h)
        for i in range(4 + v):
            fill_ellipse(px, cx - i, cy, 8 - i, 6 - i // 2, blend(color, (40, 40, 50), i / 6), w, h)
    elif kind == "fish":
        fill_ellipse(px, cx, cy, 11, 5 + v // 2, color, w, h)
        put(px, cx + 6, cy - 1, (255, 255, 220), w, h)
        for i in range(5):
            put(px, cx - 12 - i, cy + (i % 2) - 1, blend(color, (20, 20, 40), 0.3), w, h)
    elif kind == "whale":
        fill_ellipse(px, cx, cy, 13, 6, color, w, h)
        fill_ellipse(px, cx + 10, cy - 1, 5, 3, color, w, h)
    elif kind == "bat":
        fill_ellipse(px, cx, cy, 4, 4, color, w, h)
        for side in (-1, 1):
            for i in range(8):
                put(px, cx + side * (3 + i), cy - 2 + int(math.sin(i) * 3), color, w, h)
    elif kind == "snake":
        for i in range(16):
            put(px, cx - 8 + i, cy + int(math.sin(i * 0.7 + v) * 3), color, w, h)
            put(px, cx - 8 + i, cy + 1 + int(math.sin(i * 0.7 + v) * 3), color, w, h)
        fill_ellipse(px, cx + 8, cy, 3, 2, color, w, h)
    elif kind == "frog":
        fill_ellipse(px, cx, cy, 8, 6, color, w, h)
        fill_ellipse(px, cx - 4, cy - 4, 3, 3, color, w, h)
        fill_ellipse(px, cx + 4, cy - 4, 3, 3, color, w, h)
        put(px, cx - 4, cy - 4, (255, 255, 200), w, h)
        put(px, cx + 4, cy - 4, (255, 255, 200), w, h)
    elif kind == "trilobite":
        fill_ellipse(px, cx, cy, 9, 6, color, w, h)
        fill_ellipse(px, cx - 7, cy, 4, 4, blend(color, (40, 30, 20), 0.2), w, h)
        for i in range(-4, 5, 2):
            fill_rect(px, cx + i - 1, cy - 4, cx + i + 1, cy + 5, blend(color, (0, 0, 0), 0.25), w, h)
    elif kind == "quad":
        fill_ellipse(px, cx, cy, 9, 6, color, w, h)
        fill_ellipse(px, cx + 7, cy - 3 - v, 4, 3, color, w, h)
        fill_rect(px, cx - 5, cy + 4, cx - 2, cy + 11, blend(color, (40, 30, 20), 0.3), w, h)
        fill_rect(px, cx + 2, cy + 4, cx + 5, cy + 11, blend(color, (40, 30, 20), 0.3), w, h)
    elif kind == "dino":
        fill_ellipse(px, cx, cy + 2, 10, 5, color, w, h)
        fill_ellipse(px, cx + 9, cy - 3 - v, 4, 3, color, w, h)
        put(px, cx + 12, cy - 4 - v, (255, 240, 180), w, h)
        for i in range(7 + v):
            put(px, cx - 10 - i, cy + 1 + i // 2, color, w, h)
    elif kind == "bird":
        fill_ellipse(px, cx, cy, 7, 3 + v // 2, color, w, h)
        put(px, cx + 7, cy, (220, 150, 50), w, h)
        for i in range(5 + v):
            put(px, cx - 2 - i, cy - 1 - i // 2, blend(color, (255, 255, 255), 0.2), w, h)
    elif kind == "mammal":
        fill_ellipse(px, cx, cy, 9, 6, color, w, h)
        fill_ellipse(px, cx + 7, cy - 2, 4, 3, color, w, h)
        if v == 0:
            fill_ellipse(px, cx + 6, cy - 6, 2, 3, color, w, h)
        elif v == 1:
            fill_ellipse(px, cx + 5, cy - 7, 3, 4, color, w, h)
        elif v == 2:
            put(px, cx + 9, cy - 1, (255, 240, 200), w, h)
            put(px, cx + 10, cy, (255, 240, 200), w, h)
        else:
            for i in range(5):
                put(px, cx - 10 - i, cy + 1, color, w, h)
        put(px, cx + 9, cy - 3, (255, 240, 200), w, h)
        fill_rect(px, cx - 4, cy + 5, cx - 1, cy + 11, blend(color, (40, 30, 20), 0.3), w, h)
        fill_rect(px, cx + 2, cy + 5, cx + 5, cy + 11, blend(color, (40, 30, 20), 0.3), w, h)
    elif kind == "primate":
        fill_ellipse(px, cx, cy, 7, 8, color, w, h)
        fill_ellipse(px, cx, cy - 8, 5, 5, blend(color, (220, 180, 140), 0.5), w, h)
        put(px, cx - 2, cy - 9, (30, 20, 15), w, h)
        put(px, cx + 2, cy - 9, (30, 20, 15), w, h)
    elif kind == "human":
        fill_ellipse(px, cx, cy - 8, 4, 4, (220, 180, 140), w, h)
        fill_rect(px, cx - 3, cy - 4, cx + 4, cy + 6, color, w, h)
        fill_rect(px, cx - 3, cy + 6, cx - 1, cy + 14, (50, 50, 60), w, h)
        fill_rect(px, cx + 2, cy + 6, cx + 4, cy + 14, (50, 50, 60), w, h)
    else:
        fill_ellipse(px, cx, cy, 8, 8, color, w, h)


def _parse_hex_color(s, fallback=(122, 144, 168)):
    if not s or not str(s).startswith("#") or len(str(s)) < 7:
        return fallback
    hx = str(s).lstrip("#")
    try:
        return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))
    except ValueError:
        return fallback


def rank_frame(px, rank, cx, cy, rim, inner_bg, accent):
    r = rank or ""
    if r in ("domain", "kingdom", "supergroup"):
        for rad, c in ((30, rim), (28, (18, 14, 10))):
            for y in range(cy - rad, cy + rad + 1):
                half = int(rad * (1 - abs(y - cy) / rad * 0.45))
                fill_rect(px, cx - half, y, cx + half + 1, y + 1, c, EM, EM)
        fill_ellipse(px, cx, cy, 24, 24, accent, EM, EM)
        fill_ellipse(px, cx, cy, 21, 21, inner_bg, EM, EM)
    elif r in ("phylum", "division", "class", "clade"):
        fill_rect(px, cx - 28, cy - 28, cx + 29, cy + 29, rim, EM, EM)
        fill_rect(px, cx - 26, cy - 26, cx + 27, cy + 27, (18, 14, 10), EM, EM)
        fill_rect(px, cx - 23, cy - 23, cx + 24, cy + 24, accent, EM, EM)
        fill_rect(px, cx - 20, cy - 20, cx + 21, cy + 21, inner_bg, EM, EM)
    elif r in ("order", "family", "suborder"):
        for y in range(-28, 29):
            half = 28 - abs(y)
            fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, rim, EM, EM)
        for y in range(-24, 25):
            half = 24 - abs(y)
            fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, accent, EM, EM)
        for y in range(-20, 21):
            half = 20 - abs(y)
            fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, inner_bg, EM, EM)
    else:
        fill_ellipse(px, cx, cy, 30, 30, rim, EM, EM)
        fill_ellipse(px, cx, cy, 28, 28, (18, 14, 10), EM, EM)
        fill_ellipse(px, cx, cy, 25, 25, accent, EM, EM)
        fill_ellipse(px, cx, cy, 22, 22, inner_bg, EM, EM)


def fill_pattern(px, cx, cy, rad, pattern, color, w=EM, h=EM):
    p = pattern % 4
    for y in range(cy - rad, cy + rad + 1):
        for x in range(cx - rad, cx + rad + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 > rad * rad:
                continue
            if p == 0 and (x + y) % 4 == 0:
                put(px, x, y, color, w, h)
            elif p == 1 and x % 3 == 0:
                put(px, x, y, color, w, h)
            elif p == 2 and y % 3 == 0:
                put(px, x, y, color, w, h)
            elif p == 3 and (x % 4 == 0 and y % 4 == 0):
                put(px, x, y, color, w, h)


def scene_emblem(node, rng):
    nid = node.get("id") or "x"
    clade = node.get("clade") or ""
    clade_ring = CLADE_RING.get(clade) or _parse_hex_color(node.get("color"))
    body = color_from_id(nid, s=0.68, v=0.95)
    hi = id_hash_int(nid)
    variant = hi % 4
    pattern = (hi >> 2) % 4
    img = Image.new("RGBA", (EM, EM), (0, 0, 0, 0))
    px = img.load()
    cx = cy = EM // 2
    rank_frame(px, node.get("rank") or "", cx, cy, (212, 176, 106), (22, 18, 14), clade_ring)
    fill_pattern(px, cx, cy, 18, pattern, blend(body, (0, 0, 0), 0.55))
    kind = emblem_kind(node)
    draw_sil(px, kind, cx, cy - 2, body, variant=variant)
    letters = mono_letters(node)
    draw_mono(px, letters, cx - 8, cy + 14, (255, 236, 180), scale=1)
    fill_rect(px, cx + 18, cy - 22, cx + 24, cy - 16, clade_ring, EM, EM)
    fill_ellipse(px, cx - 10, cy - 14, 2, 2, (255, 255, 255), EM, EM)
    return img


