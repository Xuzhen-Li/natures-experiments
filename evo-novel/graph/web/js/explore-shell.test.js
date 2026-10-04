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

console.log("ok — explore-shell resolve + text nav");
