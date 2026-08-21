#!/usr/bin/env python3
"""Thicken Wave A taxon intros from retrieved OA/S pages (2026-08-20 storm)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"

# Each zh 80–220 汉字; claims only from URLs in sources[].
WAVE_A = {
    "biota": {
        "zh": "生物（Biota）是把细胞生命画在一张系统树上的根概念。读树像读家谱：根是祖先谱系，梢是后裔，分叉表示谱系分裂。现代教材用细菌、古菌、真核三域组织这棵树，并写明树是关系假说，会随新证据改枝。探索页只画现存后裔；灭绝旁支不单独出现。",
        "en": "Biota is the root idea of a cellular tree of life. A phylogeny reads like a family tree: the root is the ancestral lineage, the tips are descendants, and splits mark lineage divergence. Textbooks group life into Bacteria, Archaea, and Eukarya and treat the tree as a revisable hypothesis. This explorer draws living tips; extinct side branches are not separate limbs.",
        "period_hint": "hadean",
        "uncertainty": ["三域根部分支与 LUCA 拓扑仍有讨论"],
        "sources": [
            "https://evolution.berkeley.edu/evolution-101/the-history-of-life-looking-at-the-patterns/understanding-phylogenies/",
            "https://openstax.org/books/biology-2e/pages/20-1-organizing-life-on-earth",
            "https://www.onezoom.org/data_sources.html",
        ],
    },
    "bacteria": {
        "zh": "细菌域是原核两大支之一：无细胞核，却占据几乎所有湿润表面与生物体内外。教材把原核写成地球上最早的细胞生命，并强调它们驱动碳氮循环。蓝细菌属于细菌域中的光合门类，其祖先被写成大气氧化的关键推手。树上只有现存细菌后裔。",
        "en": "Bacteria are one of two prokaryotic domains: no nucleus, yet present on almost every moist surface and inside other organisms. Textbooks treat prokaryotes as Earth’s first cellular life and as drivers of nutrient cycles. Cyanobacteria sit inside Bacteria; ancestral cyanobacteria are written as the agents that began atmospheric oxygenation. Only extant bacterial lineages are drawn.",
        "period_hint": "eoarchean",
        "uncertainty": ["细菌与古菌分歧的数值年代随分子钟模型而变"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/22-introduction",
            "https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity",
            "https://openstax.org/books/biology-2e/pages/22-2-structure-of-prokaryotes-bacteria-and-archaea",
        ],
    },
    "archaea": {
        "zh": "古菌域是 Woese 依据膜与核糖体 RNA 提出的第三域：形态上像细菌，系统上却与真核更近。许多种类是极端环境的爱好者，但教材也写它们出现在普通生境。超过九成原核难以实验室培养，古菌多样性多半靠分子手段看见。树上只画现存枝。",
        "en": "Archaea are the third domain Woese proposed from membrane and rRNA evidence: prokaryotic in form, closer to eukaryotes on the tree. Many are extremophiles, but they also live in ordinary habitats. Over 99 percent of prokaryotes are unculturable; archaeal diversity is often seen only by molecules. Only living lineages appear here.",
        "period_hint": "eoarchean",
        "uncertainty": ["古菌与真核的具体嵌套关系仍在修订"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/22-introduction",
            "https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity",
            "https://openstax.org/books/biology-2e/pages/20-1-organizing-life-on-earth",
        ],
    },
    "eukaryota": {
        "zh": "真核域：细胞有核与复杂细胞器。教材把真核细胞写成远古原核群落的后裔；绿色植物与红藻的质体，来自与蓝细菌的内共生。动物与真菌同属后鞭毛生物，和植物的细胞史不同。宏观动物尚未在元古宙中段登场；细节标待确认。",
        "en": "Eukaryotes have nuclei and complex organelles. Textbooks treat eukaryotic cells as descendants of ancient prokaryotic communities; archaeplastid plastids come from cyanobacterial endosymbiosis. Animals and fungi are opisthokonts, with a different cellular history from plants. Macroscopic animals are later; many timings remain unsettled.",
        "period_hint": "orosirian",
        "uncertainty": ["真核起源时间与具体古菌伙伴仍有争论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity",
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom",
        ],
    },
    "cyanobacteria": {
        "zh": "蓝细菌是细菌域里的光合门类，亦称蓝绿藻，能把阳光写成化学能并释放氧气。教材写：地球前二十亿年大气缺氧，然后蓝细菌祖先开始氧化大气，并打开更高效的需氧代谢。叠层石是微生物席形成的层状沉积，是早期生命的重要记录。树上只见现存蓝细菌。",
        "en": "Cyanobacteria are photosynthetic bacteria, once called blue-green algae. Textbooks say Earth’s first two billion years were anoxic; ancestral cyanobacteria then began oxygenating the air and enabled aerobic metabolism. Stromatolites—layered rocks from microbial mats—are a key early-life record. Only living cyanobacteria are drawn.",
        "period_hint": "siderian",
        "uncertainty": ["产氧光合起源的精确年代仍待确认"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity",
            "https://openstax.org/books/biology-2e/pages/22-2-structure-of-prokaryotes-bacteria-and-archaea",
            "https://eol.org/pages/3223",
        ],
    },
    "animalia": {
        "zh": "动物界是真核里的异养多细胞大支：摄食、多数阶段能运动、细胞无细胞壁。教材把它与真菌一起放进后鞭毛生物，并分成海绵、刺胞、栉水母与两侧对称动物等单系。寒武纪前后海洋是宏观动物登场的经典舞台；灭绝门类不会作为独立死枝画出。",
        "en": "Animals are heterotrophic multicellular eukaryotes: they ingest food, are usually motile at some stage, and lack cell walls. Textbooks place them with fungi in Opisthokonta and split the kingdom into sponges, cnidarians, ctenophores, and bilaterians. Cambrian seas are their classic macroscopic stage; extinct phyla are not drawn as missing limbs.",
        "period_hint": "cambrian",
        "uncertainty": ["栉水母与海绵谁更靠近动物根仍有讨论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom",
            "https://evolution.berkeley.edu/evolution-101/the-history-of-life-looking-at-the-patterns/understanding-phylogenies/",
        ],
    },
    "cnidaria": {
        "zh": "刺胞动物门：辐射或两侧辐射对称、两胚层，约百分之九十九为海生。教材把它分成珊瑚海葵等花虫纲，与水母类的钵水母支。身体只有水螅型或水母型两种方案。探索页上的珊瑚与水母都是现存后裔，不是寒武纪化石复原。",
        "en": "Cnidarians are radial or biradial, diploblastic animals; about 99 percent are marine. Textbooks split them into Anthozoa (corals, anemones) and Medusozoa (jellies and hydrozoans), with polyp and medusa body plans. Corals and jellies here are living descendants, not Cambrian reconstructions.",
        "period_hint": "cambrian",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-2-phylum-cnidaria",
            "https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom",
        ],
    },
    "chordata": {
        "zh": "脊索动物门在某发育阶段共享五件套：脊索、背神经管、咽裂、内柱或甲状腺、肛后尾。门内还有文昌鱼与被囊类两支无脊椎类；脊椎动物是其中最大的现生群。教材把脊椎动物起源放在寒武纪辐射语境。人类仍是脊索动物：尾退化成尾骨。",
        "en": "Chordates share five traits at some life stage: notochord, dorsal nerve cord, pharyngeal slits, endostyle or thyroid, and a post-anal tail. Lancelets and tunicates are invertebrate chordates; vertebrates are the largest living group. Textbooks place vertebrate origins in a Cambrian context. Humans remain chordates: the tail is a coccyx.",
        "period_hint": "cambrian",
        "uncertainty": ["头索与被囊谁更近脊椎动物仍有讨论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
        ],
    },
    "tetrapoda": {
        "zh": "四足类字面是四足，指登陆脊椎动物的谱系：两栖、爬行、鸟与哺乳；有的后裔把四肢改作别用，蛇类甚至次生失去四肢，仍算四足类后裔。颌口类包含鱼类与四足类。羊膜类从四足类再分出，以带四层胚外膜的卵适应陆地。",
        "en": "Tetrapod means four-footed: the land-vertebrate lineage of amphibians, reptiles, birds, and mammals. Some descendants remodel or lose limbs; snakes remain tetrapods by descent. Gnathostomes include fishes and tetrapods. Amniotes split from tetrapods with a four-membrane egg suited to land. Only living tetrapod lineages are drawn.",
        "period_hint": "devonian",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "amniota": {
        "zh": "羊膜类以四层胚外膜的卵（卵黄囊、羊膜、绒毛膜、尿囊）离开对水体产卵的依赖，包括现生的爬行类、鸟类与哺乳类。早期羊膜类很快分成合弓类（通向哺乳）与蜥形类。鳞片、毛发与羽毛都是角蛋白表皮结构的改写。",
        "en": "Amniotes use a four-membrane egg (yolk sac, amnion, chorion, allantois) and include living reptiles, birds, and mammals. Early amniotes split into synapsids (toward mammals) and sauropsids. Scales, hair, and feathers are keratin epidermal rewrites. Only living amniote lineages are drawn.",
        "period_hint": "carboniferous",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-1-chordates",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "insecta": {
        "zh": "昆虫是动物界里会完全或不完全变态的熟悉类群：蝗虫渐变，蝴蝶则让幼虫与成虫分食。教材把许多现生昆虫类群的出现，与白垩纪开花植物多样化写在同一时段，传粉是关键协同。石炭纪煤沼昆虫辐射的细节此处不展开。树上只画现存六足后裔。",
        "en": "Insects are familiar animals with incomplete or complete metamorphosis: grasshoppers molt toward winged adults; butterflies split larva and adult diets. Textbooks place many modern insect groups beside mid-Cretaceous angiosperm diversification and pollination. Carboniferous insect details are not restated here. Only living hexapods are drawn.",
        "period_hint": "carboniferous",
        "uncertainty": ["最早昆虫化石年代未在本批检索中核对"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom",
            "https://openstax.org/books/biology-2e/pages/26-1-evolution-of-seed-plants",
            "https://openstax.org/books/biology-2e/pages/26-4-the-role-of-seed-plants",
        ],
    },
    "dinosauria": {
        "zh": "恐龙是爬行类中一度主宰陆地约一亿五千万年的一支；白垩纪末大灭绝抹去大部分，只留下通向现生鸟类的带羽兽脚类后裔。教材把鸟放进恐龙、再放进蜥臀类的兽脚类，而不是鸟臀类。探索树上没有独立的暴龙死枝，只有鸟这一现存梢。",
        "en": "Dinosaurs dominated land for about 150 million years; the end-Cretaceous extinction removed most, leaving feathered theropod ancestors of living birds. Textbooks nest birds inside Dinosauria, in saurischian theropods—not ornithischians. This tree has no lone T. rex limb, only living bird tips.",
        "period_hint": "triassic",
        "uncertainty": ["白垩纪末灭绝的触发机制教材写为尚未确定"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-introduction",
            "https://openstax.org/books/biology-2e/pages/29-5-birds",
        ],
    },
    "testudines": {
        "zh": "龟鳖类以骨质或软骨壳为特征：背甲并入脊柱与肋骨，腹甲在下，角质盾片覆盖。教材写最早龟鳖大约出现在两亿四千万年前，现生约三百二十五种，全为卵生、无亲代抚育。壳不是表皮贴纸，而是骨骼的一部分。",
        "en": "Turtles are the clade Testudines: a bony or cartilaginous shell. The carapace incorporates backbone and ribs; the plastron is ventral; keratin scutes cover both. Textbooks date the earliest testudines near 240 million years ago, with about 325 living species, all oviparous and without parental care. The shell is skeleton, not a skin sticker.",
        "period_hint": "triassic",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-4-reptiles",
        ],
    },
    "squamata": {
        "zh": "有鳞类是现生非鸟爬行四支之一，包括蜥蜴与蛇。蛇次生失去四肢，仍因祖先有四肢而算四足类后裔。鳞片含角蛋白，减少皮肤失水，是爬行类登陆的关键适应之一。树上只有现存蜥蜴与蛇，没有中生代海生蜥的独立死枝。",
        "en": "Squamates are one of four living non-avian reptile clades: lizards and snakes. Snakes secondarily lost limbs but remain tetrapods by descent. Keratin scales cut water loss, a key land adaptation. Only living lizards and snakes are drawn; Mesozoic marine lizards are not separate dead limbs.",
        "period_hint": "jurassic",
        "uncertainty": ["有鳞类起源的精确年代未在本批检索中逐条核对"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-4-reptiles",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "aves": {
        "zh": "鸟类是陆地脊椎动物中物种数最多的一纲，也是恐龙里仍活着的一支：证据把它放进手盗龙类兽脚类。羽毛并非鸟类独有的发明，兽脚类化石已有同源结构。白垩纪末之后，现生鸟类约近一万种填补天空。家鸽等品种是人工选择，不是树上的新物种枝。",
        "en": "Birds are the most speciose land-vertebrate class and the living dinosaur clade: evidence places them among maniraptoran theropods. Feathers are homologous with structures already present in theropods. After the end-Cretaceous, nearly 10,000 living bird species remain. Fancy pigeon breeds are artificial selection, not new wild species on the tree.",
        "period_hint": "cretaceous",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-5-birds",
            "https://openstax.org/books/biology-2e/pages/29-introduction",
            "https://learn.genetics.utah.edu/content/pigeons/whypigeons/",
        ],
    },
    "mammalia": {
        "zh": "哺乳类以毛发与乳腺为标志，是现生唯一的合弓类。教材把它们写成晚三叠起源、最早化石在早侏罗；现生三支是单孔、有袋与有胎盘。四腔心脏与鸟类收敛，不是同一祖先心脏的直接继承。新生代它们填补了恐龙退出后的许多生态位。",
        "en": "Mammals have hair and mammary glands and are the only living synapsids. Textbooks place their origin in the late Triassic, with the earliest mammal fossils in the early Jurassic; living clades are monotremes, marsupials, and placentals. The four-chambered heart is convergent with birds. In the Cenozoic they filled many roles left after non-avian dinosaurs.",
        "period_hint": "paleogene",
        "uncertainty": [],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-6-mammals",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "primates": {
        "zh": "灵长目包括狐猴、眼镜猴、猴、猿与人，现生种类主要生活在热带与亚热带。教材把人与黑猩猩的分歧写在约六百万年前；人族指那次分裂之后更靠近人的种类。两足行走、脑量增大与完全对掌拇指是教材列出的人科标志。",
        "en": "Primates include lemurs, tarsiers, monkeys, apes, and humans, living mostly in the tropics and subtropics. Textbooks place the human–chimpanzee split near six million years ago; hominins are the species closer to us after that split. Bipedalism, larger brains, and a fully opposable thumb are the listed hominoid markers.",
        "period_hint": "neogene",
        "uncertainty": ["解剖现代人起源路径仍有争论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-7-the-evolution-of-primates",
        ],
    },
    "homo sapiens": {
        "zh": "智人是人科里唯一现存的物种。教材写：直立人之后出现若干常被称作古智人的种类；解剖现代人的起源仍在化石与基因之间争论。尼安德特与丹尼索瓦人被写成智人的堂表亲。树上的智人叶是现存梢，不是整个人族化石走廊。",
        "en": "Homo sapiens is the only living hominin. Textbooks describe archaic humans after H. erectus; the origin of anatomically modern humans remains debated between fossils and genomes. Neanderthals and Denisovans are written as cousins. The sapiens leaf is a living tip, not the whole hominin fossil corridor.",
        "period_hint": "quaternary",
        "uncertainty": ["解剖现代人起源仍有争论"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/29-7-the-evolution-of-primates",
            "https://openstax.org/books/biology-2e/pages/29-chapter-summary",
        ],
    },
    "columba": {
        "zh": "鸽属里达尔文最用力的是家岩鸽。他加入鸽会、自己饲养，用骨骼测量证明极不同品种仍能产可育后代，因而同属一个物种。他把人工选择写成自然选择的类比：人能在几百代里拉出品系，自然在更长时间里也能改写类型。家鸽不是树上多出来的野生物种枝。",
        "en": "Darwin’s pigeon work focused on the domestic rock pigeon. He joined clubs, bred birds, and used skeletons to show that extreme breeds still yield fertile offspring—one species. Artificial selection was his analogy for natural selection: if humans reshape forms in a few hundred generations, nature can do more over longer time. Fancy breeds are not extra wild species on the tree.",
        "period_hint": "quaternary",
        "uncertainty": [],
        "sources": [
            "https://learn.genetics.utah.edu/content/pigeons/whypigeons/",
            "https://education.nationalgeographic.org/resource/natural-selection/",
        ],
    },
    "plantae": {
        "zh": "绿色植物主干来自古色素体类：红藻、绿藻与陆地植物共享一次蓝细菌内共生。维管植物大约出现在晚奥陶，泥盆纪末蕨类、木贼与种子植物已能成林。种子植物靠花粉与种子减少对水的依赖；开花植物保护种子于花果之中。",
        "en": "Green plants sit in Archaeplastida: red algae, green algae, and land plants share a cyanobacterial endosymbiosis. Vascular plants appear in the late Ordovician; by the late Devonian, ferns, horsetails, and seed plants could make forests. Seeds and pollen cut dependence on water; angiosperms enclose seeds in flowers and fruit.",
        "period_hint": "ordovician",
        "uncertainty": ["Cooksonia 是否已有维管组织教材写为无法确定"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/26-1-evolution-of-seed-plants",
        ],
    },
    "fungi": {
        "zh": "真菌是异养吸收者：几丁质细胞壁、以糖原储糖，系统上更近动物而非植物。化石可追到泥盆纪约四亿一千万年前；也有研究把更早线索推到新元古代，教材标为新发现。菌根让植物根系与真菌菌丝互换光合产物与矿质。树上只画现存真菌。",
        "en": "Fungi are absorptive heterotrophs with chitin walls and glycogen stores, closer to animals than to plants. Fossils reach the Devonian near 410 million years; newer work may push earlier into the Neoproterozoic. Mycorrhizae trade photosynthate for minerals between plant roots and fungal hyphae. Only living fungi are drawn.",
        "period_hint": "ordovician",
        "uncertainty": ["最早真菌年代教材并列泥盆与更早的新线索"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/24-1-characteristics-of-fungi",
            "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
        ],
    },
}

LABEL_ZH = {
    "biota": "生物",
    "bacteria": "细菌",
    "archaea": "古菌",
    "eukaryota": "真核",
    "cyanobacteria": "蓝细菌",
    "animalia": "动物",
    "cnidaria": "刺胞动物",
    "chordata": "脊索动物",
    "tetrapoda": "四足类",
    "amniota": "羊膜类",
    "insecta": "昆虫",
    "dinosauria": "恐龙",
    "testudines": "龟鳖",
    "squamata": "有鳞类",
    "aves": "鸟类",
    "mammalia": "哺乳",
    "primates": "灵长类",
    "homo sapiens": "智人",
    "columba": "家鸽",
    "plantae": "植物",
    "fungi": "真菌",
}


def nzh(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


def main() -> None:
    data = json.loads(INTRO.read_text(encoding="utf-8"))
    by_name = data["by_name"]
    for key, rec in WAVE_A.items():
        z = nzh(rec["zh"])
        ew = len(rec["en"].split())
        if z < 80 or z > 220:
            raise SystemExit(f"{key} zh={z} out of 80–220")
        if ew < 40 or ew > 120:
            raise SystemExit(f"{key} en={ew} words out of 40–120")
        if key not in by_name:
            raise SystemExit(f"missing key {key}")
        rec = dict(rec)
        rec["label_zh"] = LABEL_ZH[key]
        by_name[key] = rec
    data["meta"]["version"] = "1.2.0"
    data["meta"]["note"] = (
        "Curated taxon intros. Wave A (index.json names) thickened 2026-08-20 from OpenStax / UE / EOL / ICS-adjacent pages."
    )
    data["meta"]["count"] = len(by_name)
    INTRO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("updated", len(WAVE_A), "intros →", INTRO)


if __name__ == "__main__":
    main()
