#!/usr/bin/env node
/** Resolve table + simple MD + graph paths for explore-shell. */
var assert = require("assert");
var R = require("./explore-resolve.js");
var T = require("./explore-time.js");
var Shell = require("./explore-shell.js");

var cases = [
  ["", "", null, false],
  ["#home", "", null, false],
  ["#story", "", null, true],
  ["#deeptime", "", null, false],
  ["#tree", "", null, false],
  ["#earth", "", null, false],
  ["#overview", "", null, false],
  ["", "?period=cambrian", "cambrian", false],
  ["#period=hadean", "", "hadean", false]
];

cases.forEach(function (row) {
  var got = R.resolveExploreEntry(row[0], row[1]);
  assert.strictEqual(got.view, "explore", row[0] + " view");
  assert.strictEqual(got.periodId, row[2], row[0] + " period");
  assert.strictEqual(got.openAside, row[3], row[0] + " aside");
  assert.strictEqual(got.knownHash, true, row[0] + " known");
});

assert.strictEqual(R.resolveGraphPath("../chapters/final/ch005-goe.md"), "../../chapters/final/ch005-goe.md");
assert.strictEqual(R.resolveGraphPath("hubs/hub-luca.md"), "../hubs/hub-luca.md");
assert.strictEqual(R.resolveGraphPath("asides/as-beagle-atoll.md"), "../asides/as-beagle-atoll.md");
assert.strictEqual(R.resolveGraphPath(null), null);

var md = R.renderSimpleMd("---\ntitle: x\n---\n# Title\n\nHello\nworld\n\n## Sub\n");
assert.ok(md.indexOf("<pre") < 0, "no pre");
assert.ok(md.indexOf("<h3>Title</h3>") >= 0, "h1 -> h3");
assert.ok(md.indexOf("<p>Hello<br>world</p>") >= 0, "paragraphs");

assert.strictEqual(T.cursorMaFor([{ from_ma: 4000 }, { from_ma: 0 }], 0), 4000);
assert.strictEqual(T.cursorMaFor([{ from_ma: 4000 }, { from_ma: 0 }], 1), 0);
assert.strictEqual(T.periodQueryId("?period=cambrian", ""), "cambrian");
assert.strictEqual(T.indexOfPeriod([{ id: "a" }, { id: "b" }], "b"), 1);

var ext = T.buildExtinctionIndex(
  [{ id: "permian" }, { id: "triassic" }],
  [{ period_before: "permian", period_after: "triassic", name_zh: "P-T" }]
);
assert.ok(ext.afterById.triassic);
assert.strictEqual(ext.ticks.length, 1);

var essay = "正文到此。阅读提示：把滑轨拖到最左。分项速写——大气：缺氧。";
assert.strictEqual(R.stripEssayMeta(essay), "正文到此。");
assert.strictEqual(R.stripEssayMeta("无标记短文。"), "无标记短文。");
assert.ok(R.stripEssayMeta("A. Reading note: skip").indexOf("Reading") < 0);

var u = R.uniqueUncertainty([
  "树上仅为现存后裔；灭绝旁支不单独画出",
  "根部分支仍有讨论",
  "树上仅为现存后裔；细节标 [待确认]"
]);
assert.deepStrictEqual(u, ["根部分支仍有讨论"]);
assert.ok(R.SITE_CAVEAT.indexOf("现存后裔") >= 0);

var fs = require("fs");
var path = require("path");
var earth = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/earth_state.json"), "utf8"));
assert.strictEqual(earth.periods.length, 27, "27 ICS stops");
earth.periods.forEach(function (p) {
  var hex = T.icsColor(p.id);
  assert.notStrictEqual(hex, T.ICS_FALLBACK, p.id + " has ICS colour");
  assert.ok(/^#[0-9A-Fa-f]{6}$/.test(hex), p.id + " is hex");
});
assert.strictEqual(T.icsColor("not-a-period"), T.ICS_FALLBACK);
assert.strictEqual(T.icsColor(""), T.ICS_FALLBACK);
var swatched = T.swatchPeriods([{ id: "cambrian" }]);
assert.strictEqual(swatched[0].band_color, T.ICS_COLOR.cambrian);

var GATE_EN = "Textbooks treat the tree as a revisable hypothesis and this explorer draws living tips only, never extinct side branches as missing limbs on the spiral. Claims stay on an OpenStax chapter page rather than a site homepage. A stub without enough English words must not pass the science gate.";
var GATE_SRC = ["https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity"];
var introsFix = {
  by_name: {
    cyanobacteria: {
      zh: "蓝细菌是细菌域里的光合门类，亦称蓝绿藻，能把阳光写成化学能并释放氧气。教材写地球前二十亿年大气缺氧，然后祖先开始氧化大气。叠层石是微生物席形成的层状沉积。树上只见现存蓝细菌。",
      en: GATE_EN,
      label_zh: "蓝细菌",
      period_hint: "siderian",
      sources: GATE_SRC
    },
    bacteria: {
      zh: "细菌域是原核两大支之一：无细胞核，却占据几乎所有湿润表面。教材把原核写成地球上最早的细胞生命，并强调它们驱动碳氮循环。蓝细菌属于细菌域中的光合门类。树上只有现存细菌后裔。细节标待确认。",
      en: GATE_EN,
      label_zh: "细菌",
      period_hint: "eoarchean",
      sources: GATE_SRC
    }
  }
};
var dests = R.destinationsForPeriod("siderian", introsFix, [
  { period_id: "siderian", scientific_name: "Cyanobacteria", ott: 877769, title: "GOE 旁白" },
  { period_id: "quaternary", scientific_name: "Columba", ott: 938415, title: "家鸽" }
]);
assert.strictEqual(dests.length, 1);
assert.strictEqual(dests[0].ott, 877769);
assert.strictEqual(dests[0].label, "蓝细菌");
assert.strictEqual(R.destinationsForPeriod("eoarchean", introsFix, []).length, 1);
assert.strictEqual(R.destinationsForPeriod("hadean", introsFix, []).length, 0);
assert.strictEqual(R.destinationsForPeriod("", introsFix, []).length, 0);

var periodsFix = [
  { id: "eoarchean", name_zh: "始太古代", name_en: "Eoarchean", from_ma: 4031, to_ma: 3600 },
  { id: "siderian", name_zh: "成铁纪", name_en: "Siderian", from_ma: 2500, to_ma: 2300,
    blurb_zh: "氧起来了。", ecology: { detail_zh: "成铁纪海水中的铁被氧化。", atmosphere_zh: "氧开始积累。" } }
];
var thickFix = { siderian: { zh: "成铁纪紧接大氧化：蓝细菌改写大气。" } };
var catalog = R.buildNavCatalog(periodsFix, introsFix, [
  { period_id: "siderian", scientific_name: "Cyanobacteria", ott: 877769, title: "GOE 旁白" }
]);
var linked = R.linkifyNav("成铁纪的蓝细菌不是短名。", catalog);
assert.ok(linked.indexOf("data-period=\"siderian\"") >= 0, "period link");
assert.ok(linked.indexOf("data-fly-name=\"cyanobacteria\"") >= 0, "taxon link");
assert.ok(!/蓝<button[^>]*>细菌/.test(linked), "no split 蓝细菌");
assert.ok(R.linkifyNav("<x>", catalog).indexOf("<x>") < 0, "escape");
assert.ok(R.linkifyNav("无匹配字", catalog).indexOf("navlink") < 0, "no false link");
var blocks = R.assemblePeriodBlocks(periodsFix[1], {
  thick: thickFix, intros: introsFix, nodes: [], periods: periodsFix
});
assert.ok(blocks.length >= 4, "thick + essay + eco + neighbor");
assert.ok(blocks.join("").indexOf("蓝细菌") >= 0);
assert.ok(R.assembleAtlasHtml({
  periods: periodsFix, intros: introsFix, nodes: [], thick: thickFix
}).indexOf("guide-era") >= 0);

assert.strictEqual(R.introLabel(introsFix.by_name.cyanobacteria), "蓝细菌");
assert.strictEqual(R.zhHead("真核域：细胞有核。"), "真核域");
assert.ok(R.introReady(introsFix.by_name.cyanobacteria), "ready intro");
assert.ok(!R.introReady({ zh: "缓步动物很小。", en: "Short.", sources: GATE_SRC }), "short zh");
assert.ok(!R.introReady({
  zh: introsFix.by_name.bacteria.zh, en: GATE_EN, sources: ["https://tree.opentreeoflife.org/"]
}), "homepage source");
assert.ok(R.formatSourceHtml(GATE_SRC).indexOf("href=") >= 0, "source link");
assert.ok(R.formatSourceHtml(["javascript:alert(1)"]).indexOf("href") < 0, "no javascript href");

var stubCat = R.buildNavCatalog([], {
  by_name: { tardigrada: { zh: "缓步动物：微小。", en: "Tiny.", sources: ["https://tree.opentreeoflife.org/"] } }
}, []);
assert.ok(R.linkifyNav("缓步动物在苔藓里。", stubCat).indexOf("navlink") < 0, "unready not linked");
assert.strictEqual(R.destinationsForPeriod("cambrian", {
  by_name: { tardigrada: { zh: "缓步动物：微小。", period_hint: "cambrian", en: "Tiny.", sources: GATE_SRC } }
}, []).length, 0, "unready dest dropped");

var eras = [
  { id: "cambrian", name_zh: "寒武纪", from_ma: 538.8 },
  { id: "triassic", name_zh: "三叠纪", from_ma: 251.9 }
];
var mammal = {
  zh: introsFix.by_name.bacteria.zh,
  en: GATE_EN,
  label_zh: "哺乳",
  period_hint: "triassic",
  sources: GATE_SRC
};
assert.strictEqual(R.originMaForIntro(mammal, eras), 251.9);
assert.ok(R.isFutureClade(mammal, 538.8, eras), "cambrian cursor → mammal future");
assert.ok(!R.isFutureClade(mammal, 200, eras), "later cursor → mammal live");
assert.ok(!R.isFutureClade(mammal, 0, eras), "present cursor allows all");
assert.ok(!R.isFutureClade(null, 538.8, eras), "unknown intro allowed");
var hint = R.futureCladeMessage(mammal, 538.8, eras);
assert.ok(hint && hint.indexOf("三叠纪") >= 0 && hint.indexOf("哺乳") >= 0, "future hook copy");
assert.strictEqual(R.futureCladeMessage(mammal, 0, eras), null);

var tv = R.timeViewPoints({
  by_name: {
    mammalia: mammal,
    tardigrada: { zh: "短", en: "Tiny.", period_hint: "cambrian", sources: GATE_SRC }
  }
}, eras, [{ scientific_name: "Mammalia", ott: 244265 }]);
assert.strictEqual(tv.length, 1, "only ready intros with origin");
assert.strictEqual(tv[0].ott, 244265);
assert.strictEqual(R.timeViewVisible(tv, 538.8).length, 0, "cambrian hides mammals");
assert.strictEqual(R.timeViewVisible(tv, 200).length, 1, "later cursor shows mammals");
assert.strictEqual(R.timeViewVisible(tv, 0).length, 1, "present shows all");

var badgeLabels = {
  climate: { greenhouse: "温室" },
  ice: { none: "无冰盖" },
  sea: { high: "高" }
};
var o2Off = Shell.periodBadgesHtml({
  climate: "greenhouse", ice: "none", sea_level: "high", o2_pct: 2, o2_badge: false
}, badgeLabels);
assert.ok(o2Off.indexOf("O₂") < 0, "o2 badge hidden when o2_badge false");
var o2On = Shell.periodBadgesHtml({
  climate: "greenhouse", ice: "none", sea_level: "high", o2_pct: 21, o2_badge: true
}, badgeLabels);
assert.ok(o2On.indexOf("O₂ ≈ 21%") >= 0, "o2 badge shown when o2_badge true");

var fakeLayers = [
  { text: "甲", kind: "first_appearance", source: "src-a" },
  { text: "乙", kind: "event", source: "src-b", url: "https://example.org/e" },
  { text: "丙<script>", kind: "environment", source: "src-c" }
];
var layerHtml = Shell.layerCluesHtml(fakeLayers);
assert.strictEqual((layerHtml.match(/<li>/g) || []).length, 3, "layer list N items");
assert.ok(layerHtml.indexOf("这一纪的线索") >= 0, "layer heading");
assert.ok(layerHtml.indexOf("首现") >= 0 && layerHtml.indexOf("事件") >= 0 && layerHtml.indexOf("环境") >= 0, "kind labels");
var lifeHtml = Shell.layerCluesHtml([{ text: "光合", kind: "life" }]);
assert.ok(lifeHtml.indexOf('class="layer-kind">生物<') >= 0, "life kind label");
var unkHtml = Shell.layerCluesHtml([{ text: "别的", kind: "mystery" }]);
assert.ok(unkHtml.indexOf("layer-kind") < 0, "unknown kind has no label");
assert.ok(unkHtml.indexOf("别的") >= 0, "unknown kind keeps text");
assert.ok(layerHtml.indexOf('href="https://example.org/e"') >= 0, "layer source url");
assert.ok(layerHtml.indexOf('rel="noopener"') >= 0, "layer source rel");
assert.ok(layerHtml.indexOf("<script>") < 0, "layer text escaped");
assert.strictEqual(Shell.layerCluesHtml([]), "", "empty layer renders nothing");
assert.ok(Shell.layerCluesHtml([]).indexOf("这一纪的线索") < 0, "empty layer renders no heading");
assert.ok(Shell.layerCluesHtml(null).indexOf("线索") < 0, "null layer renders no heading");

var linkedSrc = Shell.formatLinkedSources(
  ["Berner 2001"],
  { "Berner 2001": { label: "Berner GEOCARB", url: "https://example.org/berner" } },
  R.formatSourceHtml
);
assert.ok(linkedSrc.indexOf("<a ") >= 0, "sources_link url becomes an a");
assert.ok(linkedSrc.indexOf('href="https://example.org/berner"') >= 0, "sources_link href");
assert.ok(linkedSrc.indexOf("Berner GEOCARB") >= 0, "sources_link label");
assert.ok(linkedSrc.indexOf('target="_blank"') >= 0 && linkedSrc.indexOf("noopener") >= 0, "sources_link blank");
var plainSrc = Shell.formatLinkedSources(
  ["plain cite"],
  { "plain cite": { label: "ignored label", url: null } },
  R.formatSourceHtml
);
assert.ok(plainSrc.indexOf("<a") < 0, "null sources_link url stays plain");
assert.ok(plainSrc.indexOf("plain cite") >= 0, "null url keeps the source string");
assert.ok(Shell.formatLinkedSources(
  ["cite"],
  { cite: { label: "nope", url: "javascript:alert(1)" } },
  R.formatSourceHtml
).indexOf("href") < 0, "sources_link rejects javascript url");

var keptLead = Shell.dropDuplicateLead(
  ["另一段导语，不是正文。", "正文很长。"],
  "正文很长。后面还有。",
  "正文很长。"
);
assert.strictEqual(keptLead[0], "另一段导语，不是正文。", "different lead kept");
var droppedLead = Shell.dropDuplicateLead(
  ["氧起来了。", "成铁纪。氧起来了。铁沉淀。"],
  "成铁纪。氧起来了。铁沉淀。阅读提示：略",
  "成铁纪。氧起来了。铁沉淀。"
);
assert.strictEqual(droppedLead[0], "成铁纪。氧起来了。铁沉淀。", "prefix lead dropped");
var essayKept = Shell.dropDuplicateLead(
  ["成铁纪。氧起来了。", "大气缺氧。"],
  "成铁纪。氧起来了。阅读提示：略",
  "成铁纪。氧起来了。"
);
assert.strictEqual(essayKept[0], "成铁纪。氧起来了。", "essay itself kept");

var extHtml = Shell.extinctionLineHtml({
  extinction: {
    name_zh: "奥陶纪末大灭绝",
    genus_loss_pct: "~49–57%",
    species_loss_pct: "~85–86%",
    source: "Stanley 2016"
  }
});
assert.ok(extHtml.indexOf("奥陶纪末大灭绝：属损失 ~49–57%，种损失 ~85–86%") >= 0, "extinction line");
assert.ok(extHtml.indexOf("Stanley 2016") >= 0, "extinction source");
assert.ok(extHtml.indexOf("更多见来源") < 0, "short single citation stays whole");
assert.strictEqual(Shell.extinctionLineHtml({}), "", "no extinction line");
var longCite = "Wikipedia, 'Extinction event' (aggregates Stanley 2016 PNAS doi:10.1073/pnas.1613094113 + primary lit.) — en.wikipedia.org/wiki/Extinction_event";
var longSrc = longCite + "；U.S. National Park Service, 'Mass Extinctions Through Geologic Time'";
var extLong = Shell.extinctionLineHtml({
  extinction: {
    name_zh: "奥陶纪末大灭绝",
    genus_loss_pct: "~49–57%",
    species_loss_pct: "~85–86%",
    source: longSrc
  }
});
assert.ok(longCite.length > 60, "fixture citation is long");
assert.ok(extLong.indexOf(longCite.slice(0, 60) + "…") >= 0, "first citation truncated");
assert.ok(extLong.indexOf(longCite) < 0, "full first citation not in the sheet line");
assert.ok(extLong.indexOf("National Park") < 0, "later citations hidden on the line");
assert.ok(extLong.indexOf("（更多见来源）") >= 0, "more-sources hint");
var extFull = Shell.extinctionSourceFullHtml(longSrc);
assert.ok(extFull.indexOf(longCite) >= 0 && extFull.indexOf("National Park") >= 0, "来源 tab keeps the full list");
assert.ok(extFull.indexOf("<br>") >= 0, "full list is one citation per line");

var fakePeriod = {
  id: "x",
  ecology: { detail_zh: "测试纪正文。", atmosphere_zh: "大气一句。" },
  layer_zh: [{ text: "线索一", kind: "event", source: "canon" }],
  extinction: { name_zh: "测试灭绝", genus_loss_pct: "1%", species_loss_pct: "2%", source: "s" }
};
var prose = Shell.periodProseHtml(fakePeriod, {
  thick: {}, intros: { by_name: {} }, nodes: [], periods: [fakePeriod]
}, [], R);
assert.ok(prose.indexOf("测试纪正文") >= 0, "essay stays");
assert.ok(prose.indexOf("这一纪的线索") >= 0 && prose.indexOf("线索一") >= 0, "clues under essay");
assert.ok(prose.indexOf("这一纪的线索") < prose.indexOf("大气一句"), "clues before ecology lines");
assert.ok(prose.indexOf("测试灭绝：属损失 1%，种损失 2%") >= 0, "extinction in sheet prose");
var bare = Shell.periodProseHtml({
  id: "y", ecology: { detail_zh: "只有正文。" }, layer_zh: []
}, { thick: {}, intros: { by_name: {} }, nodes: [], periods: [] }, [], R);
assert.ok(bare.indexOf("这一纪的线索") < 0, "empty layer in prose has no heading");
var dupProse = Shell.periodProseHtml({
  id: "z",
  ecology: { detail_zh: "重复导语在正文里。后续。" }
}, {
  thick: { z: { zh: "重复导语" } },
  intros: { by_name: {} },
  nodes: [],
  periods: []
}, [], R);
assert.ok(dupProse.indexOf("<p>重复导语</p>") < 0, "duplicate lead paragraph dropped");
assert.ok(dupProse.indexOf("重复导语在正文里") >= 0, "essay kept after dropping lead");

var toast = Shell.openExtinctionToast("ordovician");
assert.strictEqual(toast.open, true);
assert.strictEqual(toast.periodId, "ordovician");
var toastStay = Shell.nextExtinctionToast(toast, "ordovician");
assert.strictEqual(toastStay.open, true, "same period keeps the toast");
var toastLeave = Shell.nextExtinctionToast(toast, "silurian");
assert.strictEqual(toastLeave.open, false, "other period closes the toast");
assert.strictEqual(toastLeave.periodId, null);
assert.strictEqual(Shell.nextExtinctionToast({ periodId: null, open: false }, "jurassic").open, false, "closed toast stays closed");
assert.strictEqual(Shell.openExtinctionToast("").open, false);

var atlas = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/species_atlas.json"), "utf8"));
var problems = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/problem_index.json"), "utf8"));
R.loadSpeciesAtlas(atlas);
R.loadProblemIndex(problems);

assert.strictEqual(R.atlasSpeciesList().length, atlas.species_count, "curated species count matches atlas");
assert.ok(R.atlasSpeciesList().length >= 9, "expanded multi-family species loaded");
assert.strictEqual(R.speciesByOtt(768674).common_zh, "长颈鹿");
assert.strictEqual(R.speciesById("giraffe").species_id, "giraffa-camelopardalis");
assert.strictEqual(R.intakeLabelZh("classic_solved"), "已解经典");
assert.strictEqual(R.intakeLabelZh("emerging_model"), "新兴模型");
assert.strictEqual(R.intakeLabelZh("understudied_experiment"), "待解天然实验");
assert.strictEqual(R.resolveTreeOtt(768674).kind, "focal");
var okapi = R.resolveTreeOtt(207426);
assert.strictEqual(okapi.kind, "control", "okapi is a control ott");
assert.strictEqual(okapi.hits[0].focal_zh, "长颈鹿");
assert.strictEqual(okapi.hits[0].role, "close");
var desert = R.resolveTreeOtt(671419);
assert.strictEqual(desert.kind, "control");
assert.ok(desert.hits.some(function (h) { return h.focal_zh.indexOf("澳洲棘蜥") >= 0; }), "desert horned lizard maps to moloch");
assert.strictEqual(R.problemList().length, problems.problems.length, "controlled problem count matches index");
assert.strictEqual(
  problems.by_intake_type.classic_solved,
  atlas.species.filter(function (s) { return s.intake_type === "classic_solved"; }).length
);
assert.strictEqual(R.speciesForPeriod("neogene").length >= 1, true);
assert.strictEqual(R.speciesForPeriod("hadean").length, 0);
assert.strictEqual(R.atlasDestinationsForPeriod("quaternary", 3).length, 3);
assert.strictEqual(
  R.speciesMatchingFilter("understudied_experiment", null).length,
  atlas.species.filter(function (s) { return s.intake_type === "understudied_experiment"; }).length
);
assert.strictEqual(R.speciesMatchingFilter("all", "cardiovascular_extreme")[0].common_zh, "长颈鹿");

var giraffe = R.speciesByOtt(768674);
var dossier = Shell.speciesDossierHtml(giraffe, { resolve: R, periods: earth.periods });
assert.ok(dossier.indexOf("长颈鹿") >= 0, "dossier chinese name");
assert.ok(dossier.indexOf("<i>Giraffa camelopardalis</i>") >= 0, "scientific name italic");
assert.ok(dossier.indexOf(giraffe.documentary_story.slice(0, 20)) >= 0, "documentary story");
assert.ok(dossier.indexOf("在生命树中定位") >= 0, "locate button");
var headerHtml = dossier.split('<section class="layer-doc">')[0];
assert.ok(headerHtml.indexOf("在生命树中定位") >= 0, "header keeps one locate button");
assert.ok(headerHtml.indexOf(">定位生命树<") < 0, "header has no duplicate locate button");
assert.ok(dossier.indexOf('data-fly-pp="@=768674"') >= 0, "pinpoint @=OTT");
assert.ok(dossier.indexOf("近缘阴性对照") >= 0 && dossier.indexOf("霍加狓") >= 0, "close control");
assert.ok(dossier.indexOf("远缘趋同对照") >= 0 && dossier.indexOf("鸵鸟") >= 0, "distant control");
assert.ok(dossier.indexOf("飞去生命树") >= 0, "control fly button");
assert.ok(dossier.indexOf("layer-deep") >= 0, "deep layer details");
assert.ok(dossier.indexOf("[推测]") >= 0, "speculation badge");
assert.ok(dossier.indexOf("FGFRL1") >= 0, "solved mechanism gene");
assert.ok(dossier.indexOf("verbatim") >= 0, "verbatim quote block");
assert.ok(dossier.indexOf("待确认") >= 0, "pending badge visible");
assert.ok(dossier.indexOf('data-problem="cardiovascular_extreme"') >= 0, "problem chip");
assert.ok(dossier.indexOf('data-period="neogene"') >= 0, "period jump");

var moloch = R.speciesById("moloch-horridus");
var molochHtml = Shell.speciesDossierHtml(moloch, { resolve: R, periods: earth.periods });
assert.ok(molochHtml.indexOf("目前尚无已阐明的分子遗传机制，属于待解天然实验") >= 0, "empty mechanism callout");
assert.ok(molochHtml.indexOf('data-deep-tab="puzzles"') >= 0, "empty mechanism jumps to open puzzles");
assert.ok(molochHtml.indexOf("中部须蜥") >= 0 && molochHtml.indexOf("沙漠角蜥") >= 0, "moloch controls");
assert.ok(dossier.indexOf("基础与基因组") >= 0 && dossier.indexOf("对照对比") >= 0, "deep sub-tabs");
assert.ok(dossier.indexOf("已解机制") >= 0 && dossier.indexOf("一手来源") >= 0, "mechanism and source tabs");
assert.ok(dossier.indexOf("焦点种 ↔ 对照种") >= 0, "flight bar");
assert.ok(dossier.indexOf("显示出处 [S]") >= 0, "citation toggle");
assert.ok(Shell.formatProse(giraffe.documentary_story, { showCitations: false }).indexOf("[S1]") < 0, "default dossier hides inline citations");
assert.ok(dossier.indexOf("undefined") < 0, "dossier has no undefined dumps");
assert.ok(molochHtml.indexOf("undefined") < 0, "moloch dossier has no undefined dumps");

var switcher = Shell.speciesSwitcherHtml(R.atlasSpeciesList(), "giraffa-camelopardalis", R);
assert.ok(switcher.indexOf("长颈鹿") >= 0 && switcher.indexOf("百岁兰") >= 0, "switcher names");
assert.ok(switcher.indexOf("灯塔水母") >= 0 && switcher.indexOf("澳洲棘蜥") >= 0, "switcher all four");
assert.ok(switcher.indexOf("已解经典") >= 0 && switcher.indexOf("新兴模型") >= 0, "maturity badges");

var hitHtml = Shell.controlHitsHtml(okapi.hits, { sci: "Okapia johnstoni", ott: 207426 });
assert.ok(hitHtml.indexOf("这是【长颈鹿】的近缘阴性对照") >= 0, "control reverse banner");
assert.ok(hitHtml.indexOf('data-open-species="giraffa-camelopardalis"') >= 0, "open focal dossier");

var hadeanList = Shell.periodSpeciesHtml("hadean", R, earth.periods);
assert.ok(hadeanList.indexOf("本纪暂未收录物种档案") >= 0, "empty period fallback");
assert.ok(hadeanList.indexOf("长颈鹿") >= 0, "empty period still lists curated anchors");
var neoList = Shell.periodSpeciesHtml("neogene", R, earth.periods);
assert.ok(neoList.indexOf("长颈鹿") >= 0 && neoList.indexOf("读档案") >= 0, "period species cards");

var problemHtml = Shell.problemTabHtml(R, { intake: "all", tag: "" });
assert.strictEqual((problemHtml.match(/data-problem-filter="/g) || []).length, problems.problems.length, "all controlled tags rendered");
assert.ok(problemHtml.indexOf("全部 (" + R.atlasSpeciesList().length + ")") >= 0, "maturity all pill");
assert.ok(problemHtml.indexOf("secondary_metabolism") >= 0 && problemHtml.indexOf("salinity_tolerance") >= 0 && problemHtml.indexOf("immune_innovation") >= 0, "all controlled tags rendered");
var filtered = Shell.problemTabHtml(R, { intake: "classic_solved", tag: "cardiovascular_extreme" });
assert.ok(filtered.indexOf("长颈鹿") >= 0, "filter keeps giraffe");
assert.ok(filtered.indexOf("灯塔水母") < 0, "filter drops unmatched species");

var hybrid = Shell.apiChromeState(false, "hybrid");
assert.strictEqual(hybrid.error, false);
assert.strictEqual(hybrid.badge, "线上探索模式");
var local = Shell.apiChromeState(true, null);
assert.strictEqual(local.error, false);
assert.strictEqual(local.badge, "本机离线模式");
var localMode = Shell.apiChromeState(false, "local");
assert.strictEqual(localMode.badge, "本机离线模式");
var down = Shell.apiChromeState(false, null);
assert.strictEqual(down.error, true, "error only when neither local nor hybrid");

var html = fs.readFileSync(path.join(__dirname, "../explore.html"), "utf8");
assert.ok(html.indexOf("天然实验 · Nature's Experiments") >= 0, "brand title");
assert.ok(html.indexOf("物种档案") >= 0 && html.indexOf(">地球史<") >= 0 && html.indexOf(">遗传学问题<") >= 0, "three tabs");
assert.ok(html.indexOf('id="nodeToast"') >= 0, "node toast container");
assert.ok(html.indexOf('id="quickDock"') >= 0 && html.indexOf("遗传学问题 (" + problems.problems.length + ")") >= 0, "quick dock");
assert.ok(html.indexOf('id="btnEarth"') >= 0 && html.indexOf('id="earthTrigger"') >= 0, "earth dock controls");
assert.ok(html.indexOf("地球 © Ian Webster · 古地理 C.R. Scotese/PALEOMAP") >= 0, "earth attribution");
assert.ok(html.indexOf('id="paneTree"') >= 0 && html.indexOf('id="paneEarth"') >= 0, "tree and earth panes stay");
assert.ok(html.indexOf('id="scrub"') >= 0, "period scrubber stays");
assert.ok(html.indexOf('id="scrub" type="range" min="0" max="26" step="1" value="26"') >= 0, "scrub defaults to Present");
assert.ok(!/type=["']search["']/.test(html), "no search box");

var css = fs.readFileSync(path.join(__dirname, "../css/explore.css"), "utf8");
assert.ok(/\.species-switch\s*\{[^}]*flex-wrap:\s*wrap/.test(css), "species switcher wraps");

assert.strictEqual(Shell.defaultStartIndex(earth.periods, null), earth.periods.length - 1, "no override starts at Present");
assert.strictEqual(earth.periods[Shell.defaultStartIndex(earth.periods, null)].id, "quaternary");
assert.strictEqual(Shell.defaultStartIndex(earth.periods, "hadean"), 0, "explicit hadean still wins");
assert.strictEqual(Shell.defaultStartIndex(earth.periods, "cambrian"), T.indexOfPeriod(earth.periods, "cambrian"));
assert.strictEqual(Shell.needsPresentJump(0, 27), true, "hadean needs jump before flying a living species");
assert.strictEqual(Shell.needsPresentJump(26, 27), false, "already Present stays put");

var shellSrc = fs.readFileSync(path.join(__dirname, "explore-shell.js"), "utf8");
assert.ok(shellSrc.indexOf('fetch("../index.json")') < 0, "no index.json fetch");
assert.ok(shellSrc.indexOf("outline_v2.json") < 0, "no outline fetch");
assert.ok(shellSrc.indexOf("story_network.json") < 0, "no story network fetch");
assert.ok(shellSrc.indexOf('fetch("../../../API/node_details.json?leaf_ids=1")') >= 0, "relative API probe");
assert.ok(shellSrc.indexOf("/API/node_details.json?leaf_ids=1") >= 0, "API path present");
assert.ok(shellSrc.indexOf('fetch("/API/node_details.json?leaf_ids=1")') < 0, "no root-absolute API probe");
assert.ok(shellSrc.indexOf("evo-tree-mode") >= 0, "listen for tree mode");
assert.ok(shellSrc.indexOf('fetch("data/species_atlas.json")') >= 0, "load atlas");
assert.ok(shellSrc.indexOf('fetch("data/problem_index.json")') >= 0, "load problem index");
assert.ok(shellSrc.indexOf("defaultStartIndex(clock.getPeriods(), want)") >= 0, "boot uses Present default");
assert.ok(shellSrc.indexOf("ensurePresentForLivingFly") >= 0, "species fly jumps to Present when needed");
assert.ok(shellSrc.indexOf("if (entry.openAside) openSheet(\"species\");") >= 0, "drawer stays closed unless hash asks");
assert.ok(shellSrc.indexOf("else openSheet(\"species\");") < 0, "boot no longer forces the drawer open");

function visibleText(html) {
  return String(html || "").replace(/<[^>]+>/g, "");
}
function strayBrackets(html) {
  var text = visibleText(html)
    .replace(/\[待确认\]/g, "")
    .replace(/\[推测\]/g, "");
  return /[\[\]]/.test(text);
}

R.atlasSpeciesList().forEach(function (sp) {
  var cleanStory = Shell.formatProse(sp.documentary_story, { showCitations: false });
  var cleanCtx = Shell.formatProse(sp.earth_context, { showCitations: false });
  assert.ok(cleanStory.indexOf("[S") < 0, sp.species_id + " story hides citations");
  assert.ok(cleanCtx.indexOf("[S") < 0, sp.species_id + " earth context hides citations");
  assert.ok(!strayBrackets(cleanStory), sp.species_id + " story has no stray brackets");
  assert.ok(!strayBrackets(cleanCtx), sp.species_id + " earth context has no stray brackets");
  if (String(sp.earth_context || "").indexOf("[待确认]") >= 0) {
    assert.ok(cleanCtx.indexOf("[待确认]") >= 0, sp.species_id + " keeps [待确认]");
  }
  assert.ok(visibleText(cleanStory).indexOf("。 ") < 0, sp.species_id + " story has no space after 。");
  assert.ok(visibleText(cleanCtx).indexOf("。 ") < 0, sp.species_id + " earth context has no space after 。");
  var cited = Shell.formatProse(sp.documentary_story, { showCitations: true });
  assert.ok(cited.indexOf('class="cite-ref"') >= 0, sp.species_id + " citation chips");
  assert.ok(/data-source-id="S\d+"/.test(cited), sp.species_id + " safe data-source-id");
  assert.ok(cited.indexOf("[S") < 0, sp.species_id + " citation mode does not leave raw markers");
});

var citeCombo = Shell.formatProse("对照写成姐妹群。[S1][S4] 仍标 [待确认]。", { showCitations: false });
assert.ok(citeCombo.indexOf("[S1]") < 0 && citeCombo.indexOf("[S4]") < 0, "hides [S1][S4]");
assert.ok(citeCombo.indexOf("[待确认]") >= 0, "keeps [待确认] beside stripped cites");
assert.ok(!strayBrackets(citeCombo), "combo strip leaves no stray brackets");
var citeOn = Shell.formatProse("对照写成姐妹群。[S1][S4]", { showCitations: true });
assert.ok(citeOn.indexOf('data-source-id="S1"') >= 0 && citeOn.indexOf('data-source-id="S4"') >= 0, "citation chips for S1 and S4");
var citeComma = Shell.formatProse("买麻藤不具两片终身叶。[S1, S2]", { showCitations: true });
assert.ok(citeComma.indexOf('data-source-id="S1"') >= 0 && citeComma.indexOf('data-source-id="S2"') >= 0, "comma citation expands");

var ordinary = Shell.nodeToastHtml(
  { sci: "Cyanobacteria", ott: 877769, ma: 2400, isLeaf: false },
  { resolve: R, intro: { label_zh: "蓝细菌", zh: introsFix.by_name.cyanobacteria.zh, en: GATE_EN, sources: GATE_SRC } }
);
assert.ok(ordinary.indexOf("蓝细菌") >= 0, "toast uses intro Chinese name");
assert.ok(ordinary.indexOf("<i>Cyanobacteria</i>") >= 0, "toast italic scientific name");
assert.ok(ordinary.indexOf("OTT 877769") >= 0, "toast ott");
assert.ok(ordinary.indexOf("查 NCBI 基因组") >= 0 && ordinary.indexOf("Wikipedia") >= 0, "toast researcher links");
assert.ok(ordinary.indexOf("https://www.ncbi.nlm.nih.gov/datasets/genome/?taxon=Cyanobacteria") >= 0, "ncbi genome url");
assert.ok(ordinary.indexOf("https://en.wikipedia.org/wiki/Cyanobacteria") >= 0, "wikipedia url");
assert.ok(ordinary.indexOf('rel="noopener noreferrer"') >= 0, "toast links noopener");
assert.ok(ordinary.indexOf("打开所属档案") < 0, "ordinary node has no dossier button");

var okapiToast = Shell.nodeToastHtml(
  { sci: "Okapia johnstoni", ott: 207426, ma: 0, isLeaf: true, iucn: "EN" },
  { resolve: R }
);
assert.ok(okapiToast.indexOf("长颈鹿的近缘阴性对照") >= 0, "control reverse lookup pill");
assert.ok(okapiToast.indexOf("打开所属档案") >= 0, "control toast opens focal dossier");
assert.ok(okapiToast.indexOf('data-open-species="giraffa-camelopardalis"') >= 0, "control toast focal id");
assert.ok(okapiToast.indexOf("IUCN EN") >= 0, "toast iucn pill");
assert.ok(okapiToast.indexOf(encodeURIComponent("Okapia johnstoni")) >= 0, "ncbi encodes spaces");
assert.ok(R.ncbiGenomeUrl("Okapia johnstoni").indexOf("Okapia%20johnstoni") >= 0, "ncbiGenomeUrl encodes");
assert.ok(R.wikipediaUrl("Okapia johnstoni").indexOf("Okapia_johnstoni") >= 0, "wikipediaUrl underscores spaces");

var xssToast = Shell.nodeToastHtml(
  { sci: '"><script>alert(1)</script>', ott: 1, ma: 0, isLeaf: true },
  { resolve: R }
);
assert.ok(xssToast.indexOf("<script>") < 0, "toast escapes script in names");
assert.ok(Shell.formatProse('<img src=x onerror=alert(1)>[S1]', { showCitations: true }).indexOf("<img") < 0, "formatProse escapes html");
assert.ok(Shell.esc("<b>x</b>").indexOf("<b>") < 0, "esc blocks tags");
assert.ok(R.isSafeHttpUrl("javascript:alert(1)") === false, "javascript url rejected");
assert.ok(Shell.formatLinkedSources(
  ["cite"],
  { cite: { label: "nope", url: "javascript:alert(1)" } },
  R.formatSourceHtml
).indexOf("href") < 0, "javascript source url stays unlinked");
assert.ok(R.ncbiGenomeUrl("javascript:alert(1)").indexOf("https://www.ncbi.nlm.nih.gov/") === 0, "ncbi helper stays on https");
assert.ok(R.wikipediaUrl("javascript:alert(1)").indexOf("https://en.wikipedia.org/") === 0, "wiki helper stays on https");

var spine = JSON.parse(fs.readFileSync(path.join(__dirname, "../data/clade_spine.json"), "utf8"));
R.loadCladeSpine(spine);
assert.strictEqual(R.spineLabelByOtt(244265), "哺乳", "mammalia spine label");
var spineToast = Shell.nodeToastHtml(
  { sci: "Mammalia", ott: 244265, ma: 180, isLeaf: false },
  { resolve: R, spineLabel: R.spineLabelByOtt(244265) }
);
assert.ok(spineToast.indexOf("哺乳") >= 0, "toast shows spine Chinese label");
assert.ok(css.indexOf("#sheetBody .deep-tabs") >= 0 && /#sheetBody \.deep-tabs\s*\{[^}]*position:\s*static/.test(css), "deep tabs stay in normal flow");
assert.ok(/\.flight-bar\s*\{[^}]*position:\s*sticky/.test(css), "flight bar remains sticky");
assert.ok(/html,\s*body\s*\{[^}]*overflow:\s*hidden/.test(css) || (/html\s*\{[^}]*overflow:\s*hidden/.test(css) && /body\s*\{[^}]*overflow:\s*hidden/.test(css)), "html and body hide overflow");
assert.ok(/#sheet\s*\{[^}]*visibility:\s*hidden/.test(css), "closed sheet is visibility hidden");
assert.ok(/body\.sheet-open #sheet\s*\{[^}]*visibility:\s*visible/.test(css), "open sheet is visible");
assert.ok(/body\.sheet-open #quickDock\s*\{[^}]*visibility:\s*hidden/.test(css), "open drawer hides quick dock");
assert.ok(/body\.sheet-open #nodeToast\s*\{[^}]*bottom:\s*24px/.test(css), "toast sits lower when dock hidden");

var nestedTap = Shell.treeTapPayloadFromMessage({
  type: "evo-tree-tap",
  payload: { sci: "Fungi", ott: 352914, ma: 950, isLeaf: false }
});
assert.strictEqual(nestedTap.sci, "Fungi");
assert.strictEqual(nestedTap.ott, 352914);
var flatTap = Shell.treeTapPayloadFromMessage({
  type: "evo-tree-tap", sci: "Mammalia", ott: 244265, ma: 180, isLeaf: false
});
assert.strictEqual(flatTap.sci, "Mammalia");
assert.strictEqual(flatTap.ott, 244265);
var nestedToast = Shell.nodeToastHtml(nestedTap, { resolve: R, spineLabel: "真菌" });
assert.ok(nestedToast.indexOf("(未命名)") < 0, "nested tap is named");
assert.ok(nestedToast.indexOf("<i>Fungi</i>") >= 0, "nested tap scientific name");
var flatToast = Shell.nodeToastHtml(flatTap, { resolve: R, spineLabel: "哺乳" });
assert.ok(flatToast.indexOf("(未命名)") < 0, "flat tap is named");
assert.ok(flatToast.indexOf("哺乳") >= 0, "flat tap spine label");

assert.strictEqual(Shell.parseSpeciesQuery("#species=moloch-horridus", ""), "moloch-horridus");
assert.strictEqual(Shell.parseSpeciesQuery("", "?species=giraffe"), "giraffe");
assert.strictEqual(Shell.parseSpeciesQuery("#species=Giraffa_camelopardalis", ""), "Giraffa_camelopardalis");
assert.strictEqual(Shell.parseSpeciesQuery("#species=<script>", ""), null, "xss hash rejected");
assert.strictEqual(Shell.parseSpeciesQuery("", "?species=<script>"), null, "xss query rejected");
assert.strictEqual(Shell.isSafeSpeciesSlug("<script>"), false);
assert.strictEqual(Shell.lookupSpeciesSlug("moloch-horridus", atlas).species_id, "moloch-horridus");
assert.strictEqual(Shell.lookupSpeciesSlug("giraffe", atlas).species_id, "giraffa-camelopardalis");
assert.strictEqual(Shell.lookupSpeciesSlug("Giraffa_camelopardalis", atlas).species_id, "giraffa-camelopardalis");
assert.strictEqual(Shell.lookupSpeciesSlug("GIRAFFE", atlas).species_id, "giraffa-camelopardalis");
assert.strictEqual(Shell.lookupSpeciesSlug("116307", atlas).species_id, "moloch-horridus");
assert.strictEqual(Shell.lookupSpeciesSlug("<script>", atlas), null);
assert.strictEqual(Shell.periodOverrideId("#period=hadean", ""), "hadean");
assert.strictEqual(Shell.periodOverrideId("#species=moloch-horridus", ""), null);
assert.ok(dossier.indexOf("在 GitHub 查看图文版 ↗") >= 0, "github illustrated doc link");
assert.ok(dossier.indexOf("https://github.com/Xuzhen-Li/natures-experiments/blob/main/" + giraffe.source_file) >= 0, "github blob uses source_file");
assert.ok(Shell.githubDocHref("species/../etc/passwd.md") === "", "github href rejects parent path");
assert.ok(Shell.githubDocHref("javascript:alert(1)") === "", "github href rejects javascript");
assert.ok(shellSrc.indexOf("hashchange") >= 0, "listen for hashchange");
assert.ok(shellSrc.indexOf("parseSpeciesQuery") >= 0, "parse species deep link");
assert.ok(shellSrc.indexOf("applySpeciesDeepLinkFromLocation") >= 0, "apply species deep link on boot");
assert.ok(shellSrc.indexOf("flySpeciesWhenReady") >= 0, "fly once the tree is ready");
assert.ok(shellSrc.indexOf('openSheet("species")') >= 0, "deep link opens species drawer");

console.log("ok — explore-shell resolve + text nav");
