#!/usr/bin/env python3
"""Wave B batch 1: thicken period-essay signposts from OpenStax Biology 2e pages."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"

# Claims only from listed page URLs. zh 80–220 汉字; en 40–120 words.
WAVE_B = {
    "porifera": {
        "zh": "海绵动物门是教材里最简单的多细胞动物之一：成体固着，幼体有鞭毛能游。身体布满进水孔，水流经中央腔再从出水口离开，负责摄食、排泄与气体交换。领细胞既抽水又吞噬微粒，形态接近领鞭毛虫，教材据此写海绵与领鞭毛虫可能共祖。至少五千个已命名种；探索页只画现存海绵后裔。",
        "en": "Sponges are among the simplest multicellular animals in the textbook: adults are sessile, larvae swim with flagella. Ostia let water into a spongocoel and out an osculum, serving feeding, excretion, and gas exchange. Choanocytes pump water and phagocytose particles; they resemble choanoflagellates, so the book treats sponges and choanoflagellates as close relatives. At least 5,000 named species. Only living sponge lineages are drawn.",
        "period_hint": "ediacaran",
        "uncertainty": ["Parazoa 与真后生动物的分歧年代教材写逾十亿年，数值待确认"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-1-phylum-porifera",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "arthropoda": {
        "zh": "节肢动物门以几丁质外骨骼与关节附肢为标志，蜕皮后脱壳生长。教材称已知种约一百一十三万，约占已知物种百分之八十五，昆虫是其中最大一纲。身体分节；亚门包括螯肢、多足、甲壳与六足，三叶虫已全部灭绝。寒武纪起它们已在化石里极多样。树上只见现存后裔。",
        "en": "Arthropods have a chitinous exoskeleton and jointed appendages; they molt, then shed the old cuticle. The textbook lists about 1,134,000 described species, roughly 85 percent of known species, with insects the largest class. The body is segmented. Living subphyla include chelicerates, myriapods, crustaceans, and hexapods; trilobites are extinct. They were already diverse in Cambrian fossils. Only extant lineages are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["未描述的节肢动物种数教材写还有数百万，属估计"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-6-superphylum-ecdysozoa-arthropods",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "mollusca": {
        "zh": "软体动物门是现生种数第二多的动物门：近十万现生种、约八万化石种，教材估计约四分之一已知海生种是软体动物。共同方案是腹足、内脏团与外套膜；多数有齿舌，双壳类除外；外套膜常分泌碳酸钙壳。包括腹足、双壳与头足等纲。树上只画现存枝。",
        "en": "Mollusca is the second-largest animal phylum: nearly 100,000 living species and about 80,000 extinct ones; the textbook estimates that about 25 percent of known marine species are mollusks. The shared plan is a muscular foot, a visceral mass, and a mantle; most have a radula except bivalves; the mantle often secretes a calcium-carbonate shell. Classes include gastropods, bivalves, and cephalopods. Only living lineages are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["软体动物各纲之间的相互关系教材写仍在修订"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-4-superphylum-lophotrochozoa-mollusks-and-annelids",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "annelida": {
        "zh": "环节动物门是真分节蠕虫，约两万两千种，栖于海、淡水与潮湿陆地。体节内外对应、器官重复，即异律分节。教材分多毛类与寡毛类；蚯蚓和水蛭组成多毛类之内的一支，故多毛类作为整体是并系。水蛭缺刚毛、两端有吸盘。树上只见现存蠕虫。",
        "en": "Annelids are truly segmented worms: about 22,000 species in marine, freshwater, and humid terrestrial habitats. Metamerism repeats structures in internally partitioned segments. The textbook lists polychaetes and oligochaetes; earthworms and leeches form a clade inside polychaetes, so Polychaeta as a whole is paraphyletic. Leeches lack setae and have suckers. Only living annelids are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["环节动物内部拓扑随分子证据仍有调整"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-4-superphylum-lophotrochozoa-mollusks-and-annelids",
            "https://openstax.org/books/biology-2e/pages/28-chapter-summary",
        ],
    },
    "echinodermata": {
        "zh": "棘皮动物门约七千现生种，全为海生底栖：海星、海胆、海参、蛇尾与海百合。成体五辐对称，内骨骼由钙质骨板组成，外包表皮。独特的水管系统驱动管足，用于运动与取食。幼体却是两侧对称。它们与脊索动物同属后口动物。树上只画现存棘皮。",
        "en": "Echinoderms comprise about 7,000 living, exclusively marine bottom-dwellers: sea stars, urchins, cucumbers, brittle stars, and crinoids. Adults are pentaradial; a calcareous ossicle endoskeleton sits under the epidermis. A unique water-vascular system drives tube feet for walking and feeding. Larvae are bilateral. They share Deuterostomia with chordates. Only living echinoderms are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["成体五辐对称如何从两侧幼体发育而来，细节仍在讨论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-7-superphylum-deuterostomia",
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
        ],
    },
    "vertebrata": {
        "zh": "脊椎动物亚门以颅与（多数种类的）脊柱得名。脊索在胚胎诱导神经管，成体多被椎骨取代。教材写现生种逾六万两千，传统纲包括无颌、软骨鱼、硬骨鱼、两栖、爬行、鸟与哺乳；现代支序把鸟放进爬行。寒武纪化石如 Haikouella 被写成头索与脊椎之间的中间型。树上只见现存脊椎。",
        "en": "Vertebrates are named for a cranium and, in most, a vertebral column. The notochord induces the neural tube in the embryo and is later replaced by vertebrae. The textbook lists more than 62,000 living species and traditional classes from jawless fishes to mammals; cladists place birds inside Reptilia. Cambrian Haikouella is written as an intermediate between cephalochordates and vertebrates. Only living vertebrates are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["盲鳗有颅无真正脊柱，是否算脊椎动物仍有分类争议"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
            "https://openstax.org/books/biology-2e/pages/28-7-superphylum-deuterostomia",
        ],
    },
    "osteichthyes": {
        "zh": "硬骨鱼类以骨质骨骼为标志，现生约三万种，是教材里最大的脊椎动物纲。几乎都有骨细胞维持的磷酸钙基质；少数如鲟鱼次生地变回软骨骨。鳃室有鳃盖；多数还有从消化道衍生的鳔，与肺鱼及陆生脊椎的肺同源。现生两支是辐鳍与肉鳍。树上只画现存硬骨鱼。",
        "en": "Osteichthyes, the bony fishes, have an ossified skeleton: about 30,000 living species, the largest vertebrate class in the textbook. Most keep a calcium-phosphate matrix made by osteocytes; a few, such as sturgeons, secondarily have cartilaginous skeletons. An operculum covers the gills. Many have a swim bladder derived from the gut, homologous with lungfish and tetrapod lungs. Living clades are ray-finned and lobe-finned fishes. Only living bony fishes are drawn.",
        "period_hint": "devonian",
        "uncertainty": ["硬骨鱼是否应作并系（含四足类）因系统学处理而异"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-2-fishes",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "embryophyta": {
        "zh": "陆地植物又称有胚植物：雌配子体保护并营养胚胎。教材把它们放进古色素体类，与红藻、绿藻共享一次蓝细菌内共生。登陆要对付干燥、缺少浮力与紫外线；成功方案包括世代交替、顶端分生组织、蜡质角质层与木质素。已编目植物逾三十万种，其中二十六万以上是种子植物。树上只见现存陆地植物。",
        "en": "Land plants are embryophytes: the female gametophyte protects and nourishes the embryo. The textbook places them in Archaeplastida with red and green algae, sharing one cyanobacterial endosymbiosis. Life on land meant drought, no buoyancy, and ultraviolet light; answers include alternation of generations, apical meristems, a waxy cuticle, and lignin. More than 300,000 catalogued plants, over 260,000 of them seed plants. Only living land plants are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["绿藻是否全部算植物界，教材列出多种定义"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
            "https://openstax.org/books/biology-2e/pages/20-1-organizing-life-on-earth",
        ],
    },
    "hominidae": {
        "zh": "人科是灵长目里的大猿与人。教材据化石与人猿 DNA 写人与黑猩猩约在六百万年前分开。人族指这次分裂之后更靠近人的支系。与其他人科相比，人族标志包括两足行走、脑量增大与能对指小指的完全对掌拇指。现生只剩智人这一支；灭绝旁支不单独画出。",
        "en": "Hominidae includes the great apes and humans. The textbook, using fossils and human–chimpanzee DNA, places the split at about six million years ago. Hominins are the species after that split that are closer to humans than to chimpanzees. Marker traits versus other hominoids include bipedalism, a larger brain, and a fully opposable thumb that can touch the little finger. Homo sapiens is the only surviving species; extinct side branches are not drawn as dead twigs.",
        "period_hint": "neogene",
        "uncertainty": ["人族内部化石种的祖先—旁支关系随新标本仍在改写"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-7-the-evolution-of-primates",
            "https://openstax.org/books/biology-2e/pages/29-6-mammals",
        ],
    },
    "primates": {
        "zh": "灵长目属于有胎盘哺乳：狐猴、眼镜猴、猴、猿与人。教材写它们多半来自树栖祖先，特征包括立体视觉、扁平指甲取代爪、每胎通常一仔，以及身体趋向直立。两大支是卷鼻（原猴多数）与简鼻（眼镜猴与类人猿）。猿在中新世非洲由狭鼻类演化。树上只画现存灵长类。",
        "en": "Primates are placental mammals: lemurs, tarsiers, monkeys, apes, and humans. The textbook treats them as descendants of arboreal ancestors, with stereoscopic vision, flattened nails instead of claws, typically one young per pregnancy, and a trend toward an upright body. Two groups are strepsirrhines and haplorhines. Apes evolved from catarrhines in Africa in the Miocene. Only living primates are drawn.",
        "period_hint": "paleogene",
        "uncertainty": ["原猴与类人猿的早期化石校准仍有争论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-7-the-evolution-of-primates",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
}

LABEL_ZH = {
    "porifera": "海绵",
    "arthropoda": "节肢动物",
    "mollusca": "软体动物",
    "annelida": "环节动物",
    "echinodermata": "棘皮动物",
    "vertebrata": "脊椎动物",
    "osteichthyes": "硬骨鱼",
    "embryophyta": "陆地植物",
    "hominidae": "人科",
    "primates": "灵长类",
}


def nzh(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


def main() -> None:
    data = json.loads(INTRO.read_text(encoding="utf-8"))
    by_name = data["by_name"]
    for key, rec in WAVE_B.items():
        z = nzh(rec["zh"])
        ew = len(rec["en"].split())
        if z < 80 or z > 220:
            raise SystemExit(f"{key} zh={z} out of 80–220")
        if ew < 40 or ew > 120:
            raise SystemExit(f"{key} en={ew} words out of 40–120")
        rec = dict(rec)
        rec["label_zh"] = LABEL_ZH[key]
        by_name[key] = rec
    data["meta"]["version"] = "1.3.0"
    data["meta"]["note"] = (
        "Curated taxon intros. Wave A 2026-08-20; Wave B batch 1 (period-essay signposts) 2026-08-21 from OpenStax Biology 2e pages."
    )
    data["meta"]["count"] = len(by_name)
    INTRO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("updated", len(WAVE_B), "intros →", INTRO)


if __name__ == "__main__":
    main()
