#!/usr/bin/env python3
"""Wave B batch 3: rhyacian dest + arthropod/protist/plant signposts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INTRO = ROOT / "vendor" / "OZtree" / "taxon_intros.json"

WAVE_B = {
    "firmicutes": {
        "zh": "探索页把厚壁菌门当路标，对应教材里的低 G+C 革兰氏阳性菌：DNA 中鸟嘌呤加胞嘧啶低于百分之五十。梭菌纲属于这一组，多为杆状专性厌氧者，产芽孢，活在富有机质的土壤与水底沉积。氧气对专性厌氧者是毒药。教材把大氧化写成一次大灭绝：多数细胞扛不住活性氧。把门名挂在层侵纪只作文路标，不把现生梭菌画成太古宙物种。",
        "en": "This explorer uses Firmicutes as a signpost for the textbook’s low G+C gram-positive bacteria: less than 50 percent guanine plus cytosine. Clostridia sit in that group: mostly rod-shaped obligate anaerobes that form endospores in organic-rich soils and aquatic sediments. Oxygen is a poison to obligate anaerobes. The textbook writes the Great Oxygenation Event as a massive extinction: most cells could not survive reactive oxygen species. The Rhyacian pin is a signpost, not a claim that living clostridia are Archean species.",
        "period_hint": "rhyacian",
        "uncertainty": ["把门名挂到层侵纪只是探索页路标，不是化石定年"],
        "sources": [
            "https://openstax.org/books/microbiology/pages/4-4-gram-positive-bacteria",
            "https://openstax.org/books/microbiology/pages/9-2-oxygen-requirements-for-microbial-growth",
            "https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen",
        ],
    },
    "euryarchaeota": {
        "zh": "广古菌门含产甲烷菌与极端嗜盐菌等几纲。产甲烷菌能在氢气存在时把二氧化碳还原成甲烷，可生活在冰下到沸泉的极端温度。嗜盐菌生活在接近饱和的盐水，有的用菌视紫红质捕光。教材写古菌现有五个主要门。树上只画现存广古菌，不复原太古宙大气的甲烷工厂。",
        "en": "Euryarchaeota includes methanogen classes and Halobacteria. Methanogens reduce carbon dioxide to methane in the presence of hydrogen and can reproduce from below freezing to boiling. Halobacteria live in near-saturated brine; some harvest light with bacteriorhodopsin. The textbook currently lists five major archaeal phyla. Only living euryarchaeotes are drawn; an Archean methane factory is not reconstructed.",
        "period_hint": "eoarchean",
        "uncertainty": ["古菌门数教材写目前五个，未研究类群可能更多"],
        "sources": [
            "https://openstax.org/books/microbiology/pages/4-6-archaea",
            "https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen",
        ],
    },
    "tardigrada": {
        "zh": "缓步动物门俗称水熊，一千种以上，多数不到一毫米。圆柱身体，四对短腿带爪，几丁质角质膜会蜕。它们能进入隐生状态，抵抗干燥、低温、真空、高压与辐射，代谢可停数年，失水可达百分之九十九。教材把抗性归因于独特蛋白代替细胞内的水。树上只见现存缓步类。",
        "en": "Tardigrades, or water bears, comprise over 1,000 species, most under 1 mm. A cylindrical body has four pairs of stubby clawed legs and a molted chitinous cuticle. They enter cryptobiosis and resist desiccation, cold, vacuum, high pressure, and radiation; metabolism can pause for years, and they may lose up to 99 percent of their water. The textbook credits unique proteins that replace cellular water. Only living tardigrades are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["寒武是否已有缓步类，教材未给化石定年"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-5-superphylum-ecdysozoa-nematodes-and-tardigrades",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "chelicerata": {
        "zh": "螯肢亚门包括鲎、蜘蛛、蝎、蜱螨等，估计约七万七千种，多数陆生。身体分前体与后体，没有通常意义上的头。第一对附肢是螯肢，像爪或牙；第二对是须肢。它们次生地失去了触角。水生种类用鳃，陆生用气管或书肺。三叶虫或与它们更近，已全部灭绝。树上只画现存螯肢类。",
        "en": "Chelicerates include horseshoe crabs, spiders, scorpions, ticks and mites: an estimated 77,000 species, mostly terrestrial. The body has a prosoma and opisthosoma, usually without a distinct head. The first appendages are chelicerae; the second are pedipalps. Antennae were secondarily lost. Aquatic species have gills; terrestrial ones use tracheae or book lungs. Trilobites may be closest relatives and are extinct. Only living chelicerates are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["三叶虫与螯肢类的远近教材写的是很可能"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-6-superphylum-ecdysozoa-arthropods",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "crustacea": {
        "zh": "甲壳亚门是水生节肢动物里最占优势的一支：海生种约七万，也包括潮虫等少数陆生种类。典型特征是两对触角、大颚，以及分叉的双枝型附肢。多数种类头胸愈合，被甲壳覆盖。外骨骼蜕皮生长，水生种类常掺碳酸钙。循环开放，呼吸色素主要是血蓝蛋白。树上只见现存甲壳。",
        "en": "Crustaceans are the dominant aquatic arthropods: about 70,000 marine species, plus a few terrestrial ones such as wood lice. Typical traits are two pairs of antennae, mandibles, and biramous appendages. Head and thorax often fuse under a carapace. The chitinous exoskeleton is molted; many aquatic forms add calcium carbonate. Circulation is open; hemocyanin is the main respiratory pigment. Only living crustaceans are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["现生甲壳是否仍作独立亚门，教材按五亚门写"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-6-superphylum-ecdysozoa-arthropods",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "hexapoda": {
        "zh": "六足亚门以三对足得名，身体分头、胸、腹。胸部三节各一对足；有翅类还在中胸与后胸长翅。翅的起源教材称为尚未解决的新发生：不像脊椎动物的翅由前肢改来。有翅昆虫已存在超过四亿两千五百万年。到石炭纪，若干有翅目（古翅类）已经出现，其中多数现已灭绝。树上只画现存六足类。",
        "en": "Hexapods are named for six legs. The body has a head, thorax, and abdomen. Each of three thoracic segments bears a pair of legs; winged groups also have wings on the meso- and metathorax. Wing origins are an unsolved de novo problem in the textbook, unlike vertebrate wings remade from forelimbs. Winged insects existed over 425 million years ago. By the Carboniferous several paleopteran orders had appeared; most are now extinct. Only living hexapods are drawn.",
        "period_hint": "devonian",
        "uncertainty": ["翅如何从无到有，教材明确写尚未解决"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/28-6-superphylum-ecdysozoa-arthropods",
            "https://openstax.org/books/biology-2e/pages/28-introduction",
        ],
    },
    "foraminifera": {
        "zh": "有孔虫是根足超类里的单细胞异养原生生物，体长从约二十微米到数厘米，有时像微型蜗牛。多孔壳由有机质建成、常被碳酸钙硬化。伪足从孔伸出，用来移动、取食、收集造壳材料。它们多与沙粒为伴，海生或淡水。死后壳体下沉，参与把碳锁进深海。树上只见现存有孔虫。",
        "en": "Foraminiferans are unicellular heterotrophic rhizarians, from about 20 micrometers to several centimeters, sometimes resembling tiny snails. Porous tests are built of organic material and typically hardened with calcium carbonate. Pseudopodia extend through the pores to move, feed, and gather building material. They usually live with sand in marine or freshwater habitats. Dead tests sink and help lock carbon in the deep sea. Only living forams are drawn.",
        "period_hint": "cambrian",
        "uncertainty": ["现生有孔虫与寒武化石类群是否一一对应，未在该页展开"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/23-introduction",
        ],
    },
    "radiolaria": {
        "zh": "放射虫是根足超类另一支：玻璃质二氧化硅外壳，辐射或两侧对称。针状伪足由微管支撑，从细胞向外辐射，用来捕捉食物。死亡后壳体沉到洋底，可堆积成百米厚。保存下来的放射虫在化石记录里非常常见。探索页只画现存放射虫，不把百米厚的硅质软泥画成活树。",
        "en": "Radiolarians are rhizarians with glassy silica exteriors of radial or bilateral symmetry. Needle-like, microtubule-supported pseudopods radiate from the cell and catch food. Dead shells sink and may accumulate in 100-meter-thick deposits. Preserved radiolarians are very common in the fossil record. Only living radiolarians are drawn; the ooze itself is not a living branch.",
        "period_hint": "cambrian",
        "uncertainty": ["壳体堆积厚度随地点而变，百米是教材举例"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists",
            "https://openstax.org/books/biology-2e/pages/23-introduction",
        ],
    },
    "pinophyta": {
        "zh": "松柏门是现生裸子植物里种类最多的一门：松、云杉、冷杉、雪松、红杉、紫杉。典型是高树，叶呈鳞片或针状，厚角质层减少蒸腾，雪易滑落。多数常绿，寒季仍能低速光合。木材只有管胞、没有导管，称软木。少数落叶，如落羽杉与落叶松。树上只见现存松柏。",
        "en": "Conifers are the largest living gymnosperm phylum: pines, spruces, firs, cedars, sequoias, and yews. Typical forms are tall trees with scale- or needle-like leaves, a thick cuticle, and snow that slides off. Most are evergreen and keep low-level photosynthesis in cold months. Wood has tracheids but no vessels, so it is called softwood. A few are deciduous, such as bald cypress and larch. Only living conifers are drawn.",
        "period_hint": "permian",
        "uncertainty": ["松柏、苏铁、银杏三门彼此并不近缘；买麻藤位置未定"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/26-2-gymnosperms",
            "https://openstax.org/books/biology-2e/pages/26-chapter-summary",
        ],
    },
    "angiospermae": {
        "zh": "被子植物同时具花与果，是多数陆地生态系统里的优势植物，约占全部植物种的百分之九十。花扩大传粉可能，尤其是与昆虫的协同。果在发育中保护胚，并帮助散布。教材写它们出现于中生代，后来成为陆地植被的主宰。探索页只画现存开花植物，不复原第一朵花。",
        "en": "Angiosperms bear flowers and fruit. They dominate most terrestrial ecosystems and comprise about 90 percent of plant species. Flowers expand pollination options, especially with insects. Fruits protect the embryo and aid dispersal. The textbook says they appeared in the Mesozoic and later became the dominant land vegetation. Only living flowering plants are drawn; the first flower is not reconstructed.",
        "period_hint": "cretaceous",
        "uncertainty": ["第一批被子植物的精确年代该页只写中生代"],
        "sources": [
            "https://openstax.org/books/biology-2e/pages/26-chapter-summary",
            "https://openstax.org/books/biology-2e/pages/26-2-gymnosperms",
        ],
    },
}

LABEL_ZH = {
    "firmicutes": "厚壁菌",
    "euryarchaeota": "广古菌",
    "tardigrada": "缓步类",
    "chelicerata": "螯肢类",
    "crustacea": "甲壳类",
    "hexapoda": "六足类",
    "foraminifera": "有孔虫",
    "radiolaria": "放射虫",
    "pinophyta": "松柏",
    "angiospermae": "开花植物",
}


def nzh(s: str) -> int:
    return sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")


def main() -> None:
    data = json.loads(INTRO.read_text(encoding="utf-8"))
    by_name = data["by_name"]
    for key, rec in WAVE_B.items():
        z, ew = nzh(rec["zh"]), len(rec["en"].split())
        if z < 80 or z > 220:
            raise SystemExit(f"{key} zh={z}")
        if ew < 40 or ew > 120:
            raise SystemExit(f"{key} en={ew}")
        rec = dict(rec)
        rec["label_zh"] = LABEL_ZH[key]
        by_name[key] = rec
    data["meta"]["version"] = "1.5.0"
    data["meta"]["note"] = "Wave B batch 3 (rhyacian dest + arthropod/protist/plant) 2026-08-22."
    data["meta"]["count"] = len(by_name)
    INTRO.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("updated", len(WAVE_B), "intros")


if __name__ == "__main__":
    main()
