#!/usr/bin/env python3
"""Wave B batch 2: dest-gap periods + high-traffic signposts, OpenStax pages only."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"

WAVE_B = {
    "rhodophyta": {
        "zh": "红藻门几乎全无鞭毛，从单细胞到大型海藻都有。第二层细胞壁含琼脂与琼脂糖的原料。红色来自辅助色素藻红蛋白，常盖过叶绿素的绿。糖类贮在细胞质而非质体。热带海水里可出现在二百六十米深处。生活史是少见的两世代交替，含两个孢子体阶段。树上只画现存红藻。",
        "en": "Red algae, or rhodophytes, almost all lack flagella and range from unicells to large seaweeds. A second wall supplies agarose and agar. Red phycoerythrins often hide chlorophyll’s green. They store carbohydrates in the cytoplasm, not the plastid. Some tropical forms occur at 260 meters. Their life cycle is an unusual alternation of generations with two sporophyte phases. Only living red algae are drawn.",
        "period_hint": "stenian",
        "uncertainty": ["红藻最早化石年代教材未给数值"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
        ],
    },
    "chlorophyta": {
        "zh": "绿藻是教材里最繁盛的藻类，质体结构接近陆地植物，糖贮在质体内。它们与有胚植物共祖的证据充分。绿藻分绿藻门与轮藻类：轮藻更近陆地植物。绿藻门多在淡水与湿土，是浮游常见成员。衣藻有眼点与一对前鞭毛；团藻是五百到六万细胞的群体；石莼已是真正多细胞。树上只见现存绿藻。",
        "en": "Green algae are the most abundant algal group in the textbook. Chloroplast structure resembles land plants, and they store carbohydrates in the plastid. A relatively recent shared ancestor with land plants is well supported. They split into chlorophytes and charophytes; charophytes are closest to land plants. Chlorophytes mostly inhabit fresh water and damp soil and are common plankton. Chlamydomonas has an eyespot and two anterior flagella; Volvox colonies hold 500 to 60,000 cells; Ulva is truly multicellular. Only living green algae are drawn.",
        "period_hint": "tonian",
        "uncertainty": ["绿藻是否全部算植物界，教材列出多种定义"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/25-2-green-algae-precursors-of-land-plants",
        ],
    },
    "glaucophyta": {
        "zh": "灰藻是古色素体类里很小的一支。教材写它们值得看，是因为叶绿体还留着祖先蓝细菌细胞壁的肽聚糖残迹。它们与红藻一样，把糖贮在细胞质而非质体。现生种类少，却把一次蓝细菌内共生的中间状态留在细胞里。探索页只画现存灰藻，不复原那次内共生现场。",
        "en": "Glaucophytes are a small Archaeplastida clade. The textbook flags them because their chloroplasts still retain peptidoglycan remnants of the ancestral cyanobacterial wall. Like red algae, they store carbohydrates in the cytoplasm rather than the plastid. Living diversity is small, yet the cell keeps a snapshot of primary cyanobacterial endosymbiosis. Only living glaucophytes are drawn; the ancient engulfment is not reconstructed.",
        "period_hint": "ectasian",
        "uncertainty": ["灰藻与红绿藻的精确分支顺序仍随分子树改写"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
        ],
    },
    "opisthokonta": {
        "zh": "后鞭毛生物因鞭毛细胞有一根后鞭毛得名：别的原生生物鞭毛在前、把细胞拉走，它们被推着走。成员包括真菌、动物，以及动物形的领鞭毛虫。领鞭毛虫约二百四十四个已描述种，单细胞或群体，顶端鞭毛围着微绒毛收缩领，用来滤食细菌。海绵领细胞有相似滤食，教材据此写可能的动物联系。树上只见现存后裔。",
        "en": "Opisthokonts are named for a single posterior flagellum: other protists pull with anterior flagella, these are pushed. The clade includes fungi, animals, and animal-like choanoflagellates. About 244 described choanoflagellate species are unicellular or colonial; an apical flagellum sits in a microvillar collar that filters bacteria. Sponge collar cells feed similarly, so the book suggests a possible animal link. Only living lineages are drawn.",
        "period_hint": "statherian",
        "uncertainty": ["领鞭毛虫是否像全部动物的共祖，教材写的是假说"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom",
        ],
    },
    "choanoflagellata": {
        "zh": "领鞭毛虫是后鞭毛生物里最像动物的原生生物。约二百四十四个已描述种，单细胞或群体。一根顶生鞭毛被微绒毛领圈住，水流经过领时把细菌滤下吞掉。海绵的领细胞用同一套滤食。教材写它们被认为像海绵、也许像全部动物的共祖。探索页只画现存种，不把寒武纪海绵画成它们的身体。",
        "en": "Choanoflagellates are the most animal-like protists among opisthokonts. About 244 described species are unicellular or colonial. A single apical flagellum sits in a contractile microvillar collar that filters bacteria for ingestion. Sponge choanocytes use a similar mechanism. The textbook says they are believed to resemble the common ancestor of sponges and perhaps all animals. Only living species are drawn; Cambrian sponges are not their bodies.",
        "period_hint": "calymmian",
        "uncertainty": ["与海绵的具体姐妹关系随分子树仍有调整"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/28-1-phylum-porifera",
        ],
    },
    "proteobacteria": {
        "zh": "变形菌门是韦斯一九八七年据基因组核苷酸相似、从「紫色细菌及其亲戚」划出的革兰氏阴性大支。教材把它分成甲乙丙丁戊五纲，既有人体正常微生物群，也有许多病原。甲纲里有根瘤菌等固氮者，也有立克次体一类必须进宿主细胞的种类。树上只见现存变形菌，不把太古宙细菌画成这一门。",
        "en": "Proteobacteria are the gram-negative phylum Woese proposed in 1987 from genomic sequence similarity, once called purple bacteria and their relatives. The textbook splits them into alpha through epsilon classes. They include members of the normal human microbiota and many pathogens. Alphaproteobacteria include nitrogen-fixing Rhizobium and obligate intracellular Rickettsia. Only living proteobacteria are drawn; Archean cells are not this named phylum.",
        "period_hint": "neoarchean",
        "uncertainty": ["把门名回推到新太古代只是探索页路标，不是化石定年"],
        "sources": [
            "https://openstax.org/books/microbiology/pages/4-2-proteobacteria",
            "https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity",
        ],
    },
    "myriapoda": {
        "zh": "多足亚门是节肢动物里腿特别多的一支：名字像有千腿，实际常见十到七百五十条。约一万六千种，几乎全陆生、喜湿，常见蜈蚣与马陆。蜈蚣每节一对步足，第一节特化成毒爪，全为捕食者。马陆相邻体节愈合，每倍节两对足，多食植物或碎屑。志留到泥盆的巨型多足类已全部灭绝。树上只画现存后裔。",
        "en": "Myriapods are many-legged arthropods. The name suggests thousands of legs; typical counts run from 10 to 750. About 16,000 species are almost all terrestrial and prefer humidity; millipedes and centipedes are the familiar ones. Centipedes have one pair of legs per segment, poison claws on the first segment, and are predators. Millipedes have two pairs per diplosegment and eat plants or detritus. Giant Silurian–Devonian myriapod-like arthropods are extinct. Only living lineages are drawn.",
        "period_hint": "silurian",
        "uncertainty": ["志留巨型种类与现生四纲的精确关系教材未展开"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-6-superphylum-ecdysozoa-arthropods",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "nematoda": {
        "zh": "线虫动物门是蜕皮动物里种类极多的一支：三胚层、两侧对称、假体腔，横切面圆，有口有肛。角质膜富胶原与几丁质，蜕皮生长。已描述种逾两万八千，其中约一万六千寄生；教材转述线虫学家估计未分类者或逾百万。它们几乎占满所有生境。肌肉只有纵肌，运动呈鞭打状。树上只见现存线虫。",
        "en": "Nematodes are a huge ecdysozoan phylum: triploblastic, bilateral, pseudocoelomate, circular in cross-section, with a mouth and anus. A collagen-and-chitin cuticle is molted. More than 28,000 species are described, about 16,000 parasitic; nematologists guess over a million unnamed. They occupy nearly every habitat. Only longitudinal muscles produce a whiplike beat. Only living roundworms are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["未描述种数逾百万是估计，不是清点"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-5-superphylum-ecdysozoa-nematodes-and-tardigrades",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "chondrichthyes": {
        "zh": "软骨鱼纲约一千种：鲨、鳐、魟与少数银鲛。有颌、成对鳍，骨骼是软骨。教材写它们约三亿七千万年前出现于泥盆纪早中期，或由硬骨质的盾皮鱼类演化，故软骨骨骼是次生的。多数海生；鲨无中性浮力机构，须连续游以免下沉。探索页只画现存软骨鱼，不复原盾皮鱼。",
        "en": "Chondrichthyes comprise about 1,000 species: sharks, rays, skates, and a few chimaeras. They are jawed fishes with paired fins and a cartilaginous skeleton. The textbook places their origin about 370 million years ago in the early or middle Devonian, perhaps from bony placoderms, so cartilage is a secondary lightening. Most are marine. Sharks lack neutral buoyancy and must swim to stay up. Only living cartilaginous fishes are drawn; placoderms are extinct.",
        "period_hint": "devonian",
        "uncertainty": ["软骨鱼是否由盾皮鱼直接传下，教材写的是被认为"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-2-fishes",
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
        ],
    },
    "actinopterygii": {
        "zh": "辐鳍鱼纲是硬骨鱼两支之一：鳍由一扇细骨支撑。金枪鱼、鲈、鳟、鲑都在这里。教材写它们约占全部脊椎动物种的一半。现生硬骨鱼绝大多数属于这一支。鳃室有鳃盖；许多还有鳔。探索页上的日常鱼类几乎都是辐鳍后裔，不是泥盆纪盾皮鱼。",
        "en": "Actinopterygii, the ray-finned fishes, are one of two living bony-fish clades. Fins are supported by a fan of slender bones. Tuna, bass, trout, and salmon sit here. The textbook says they represent about half of all vertebrate species. Most living bony fishes belong to this clade. An operculum covers the gills; many have a swim bladder. Everyday fishes on this tree are living ray-fins, not Devonian placoderms.",
        "period_hint": "devonian",
        "uncertainty": ["「约占脊椎动物一半」是教材现生统计，不是泥盆纪比例"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-2-fishes",
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
        ],
    },
    "sarcopterygii": {
        "zh": "肉鳍鱼纲的鳍肉质、呈叶状，内部骨头的类型与排列接近早期四足类的肢骨。现生只剩几种肺鱼，以及一度以为已灭绝、后来在非洲与马达加斯加之间被发现的腔棘鱼；现生腔棘鱼已描述两种。教材把硬骨鱼写成辐鳍加肉鳍。树上只画现存肉鳍，不画已灭的泥盆过渡型。",
        "en": "Sarcopterygii have fleshy, lobed fins whose internal bones match the type and arrangement of early tetrapod limbs. Living members are a few lungfishes and coelacanths, once thought extinct until specimens were found between Africa and Madagascar; two living coelacanth species are described. The textbook splits bony fishes into ray-finned and lobe-finned clades. Only living lobe-fins are drawn; Devonian intermediates are not separate twigs.",
        "period_hint": "devonian",
        "uncertainty": ["现生腔棘鱼种数以教材「两种」为准，后续修订待确认"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-2-fishes",
            "https://openstax.org/books/biology-2e/pages/29-3-amphibians",
        ],
    },
    "amphibia": {
        "zh": "两栖纲是四足脊椎：蛙、蝾螈与蚓螈。名称近于「双重生活」，指许多种类的变态，以及生活史必须绑在水边。生殖离不开水。教材写它们在泥盆纪演化，是最早的陆地四足类，形态在过去三亿五千万年变化不大。现生约六千七百七十种，全属滑体两栖亚纲。树上只见现存两栖。",
        "en": "Amphibians are tetrapod vertebrates: frogs, salamanders, and caecilians. The name loosely means dual life—metamorphosis in many, and a life cycle tied to water. They cannot stray far from water to breed. The textbook says they evolved in the Devonian as the earliest terrestrial tetrapods and have changed little in about 350 million years. About 6,770 living species sit in Lissamphibia. Only living amphibians are drawn.",
        "period_hint": "carboniferous",
        "uncertainty": ["早期四足类是否都算现生两栖纲，系统学处理不同"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-3-amphibians",
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
        ],
    },
    "gymnospermae": {
        "zh": "裸子植物的意思是裸露的种子：种子不包在子房里，只被孢子叶部分遮蔽。教材写它们在二叠较干的时期出现，三叠成为优势类群，中生代是优势门类。现生四门：松柏最多，苏铁、银杏只剩银杏一种，买麻藤位置未定。异孢，常靠风传粉。树上只画现存裸子植物。",
        "en": "Gymnosperms means naked seeds: seeds are not enclosed in an ovary, only partly sheltered by sporophylls. The textbook says they appeared in the drier Permian, dominated in the Triassic, and were the dominant phylum in the Mesozoic. Living groups are four phyla: conifers are the largest; cycads; Ginkgo as a single species; gnetophytes remain phylogenetically unsettled. They are heterosporous and often wind-pollinated. Only living gymnosperms are drawn.",
        "period_hint": "permian",
        "uncertainty": ["买麻藤与被子植物的远近，教材并列两种假说"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/26-2-gymnosperms",
            "https://openstax.org/books/biology-2e/pages/26-chapter-summary",
        ],
    },
}

LABEL_ZH = {
    "rhodophyta": "红藻",
    "chlorophyta": "绿藻",
    "glaucophyta": "灰藻",
    "opisthokonta": "后鞭毛生物",
    "choanoflagellata": "领鞭毛虫",
    "proteobacteria": "变形菌",
    "myriapoda": "多足类",
    "nematoda": "线虫",
    "chondrichthyes": "软骨鱼",
    "actinopterygii": "辐鳍鱼",
    "sarcopterygii": "肉鳍鱼",
    "amphibia": "两栖类",
    "gymnospermae": "裸子植物",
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
    data["meta"]["version"] = "1.4.0"
    data["meta"]["note"] = (
        "Wave A 2026-08-20; Wave B batch 1 2026-08-21; batch 2 dest-gap + fishes/amphibia/gymnosperms 2026-08-21."
    )
    data["meta"]["count"] = len(by_name)
    INTRO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("updated", len(WAVE_B), "intros →", INTRO)


if __name__ == "__main__":
    main()
