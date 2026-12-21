#!/usr/bin/env node
/** Spine origins, atlas OTTs, and control reverse lookup for explore-resolve.js. */
var assert = require("assert");
var fs = require("fs");
var path = require("path");

var HERE = __dirname;
var ROOT = path.resolve(HERE, "..", "..", "..", "..");
var RESOLVE = path.join(HERE, "..", "js", "explore-resolve.js");
var SHELL = path.join(HERE, "..", "js", "explore-shell.js");
var R = require(RESOLVE);

var src = fs.readFileSync(RESOLVE, "utf8");
["periodFromMa", "originMaForIntro", "isFutureClade", "futureCladeMessage"].forEach(function (name) {
  var n = src.split("function " + name).length - 1;
  assert.strictEqual(n, 1, name + " defined " + n + " times");
});

var shell = fs.readFileSync(SHELL, "utf8");
assert.ok(shell.indexOf('fetch("data/clade_spine.json")') >= 0, "shell fetches clade_spine.json");
assert.ok(shell.indexOf("loadCladeSpine") >= 0, "shell loads the spine");
assert.ok(shell.indexOf('fetch("data/species_atlas.json")') >= 0, "shell fetches species_atlas.json");
assert.ok(shell.indexOf('fetch("data/problem_index.json")') >= 0, "shell fetches problem_index.json");
assert.ok(shell.indexOf('fetch("data/earth_state.json")') >= 0, "shell fetches earth_state.json");
assert.ok(shell.indexOf("../index.json") < 0, "shell no longer fetches index.json");
assert.ok(shell.indexOf("outline_v2.json") < 0, "shell no longer fetches outline_v2.json");
assert.ok(shell.indexOf("story_network.json") < 0, "shell no longer fetches story_network.json");

var spine = JSON.parse(fs.readFileSync(path.join(HERE, "clade_spine.json"), "utf8"));
var earth = JSON.parse(fs.readFileSync(path.join(HERE, "earth_state.json"), "utf8"));
var intros = JSON.parse(fs.readFileSync(path.join(ROOT, "vendor", "OZtree", "taxon_intros.json"), "utf8"));
var atlas = JSON.parse(fs.readFileSync(path.join(HERE, "species_atlas.json"), "utf8"));
var problems = JSON.parse(fs.readFileSync(path.join(HERE, "problem_index.json"), "utf8"));
var periods = earth.periods;
R.loadCladeSpine(spine);
R.loadSpeciesAtlas(atlas);
R.loadProblemIndex(problems);

function row(key) {
  for (var i = 0; i < spine.length; i++) {
    if (spine[i].key === key) return spine[i];
  }
  return null;
}

function intro(key, hint) {
  return { key: key, period_hint: hint, label_zh: key };
}

assert.strictEqual(R.originMaForIntro("mammalia", periods), 180);
assert.ok(!R.isFutureClade(intro("mammalia", "paleogene"), 170, periods), "mammalia live at 170 Ma");
assert.strictEqual(R.originMaForIntro("fungi", periods), 950);
assert.ok(!R.isFutureClade(intro("fungi", "ordovician"), 900, periods), "fungi live at 900 Ma");
assert.strictEqual(R.originMaForIntro("opisthokonta", periods), 1350);
assert.ok(R.isFutureClade(intro("opisthokonta", "statherian"), 1500, periods), "opisthokonta future at 1500 Ma");
var opisMsg = R.futureCladeMessage(intro("opisthokonta", "statherian"), 1500, periods);
assert.ok(opisMsg && opisMsg.indexOf("延展纪") >= 0, "period containing 1350 Ma: " + opisMsg);
assert.ok(opisMsg.indexOf("固结纪") < 0, "do not name period_hint when origin is on the spine: " + opisMsg);

var pin = row("pinophyta");
assert.ok(pin && pin.origin_ma == null, "pinophyta spine origin stays null");
var permian = null;
periods.forEach(function (p) { if (p.id === "permian") permian = p; });
assert.ok(permian && typeof permian.from_ma === "number", "permian from_ma");
assert.strictEqual(
  R.originMaForIntro(intro("pinophyta", "permian"), periods),
  permian.from_ma,
  "null spine origin falls back to period_hint"
);
assert.ok(R.isFutureClade(intro("pinophyta", "permian"), permian.from_ma + 1, periods));
assert.ok(!R.isFutureClade(intro("pinophyta", "permian"), permian.from_ma, periods));
var pinMsg = R.futureCladeMessage(intro("pinophyta", "permian"), permian.from_ma + 1, periods);
assert.ok(pinMsg && pinMsg.indexOf(permian.name_zh) >= 0, "null spine origin keeps period_hint: " + pinMsg);
var skewed = [
  { id: "wide", name_zh: "宽纪", from_ma: 400, to_ma: 0 },
  { id: "permian", name_zh: "二叠纪", from_ma: permian.from_ma, to_ma: 0 }
];
var hintMsg = R.futureCladeMessage(intro("pinophyta", "permian"), permian.from_ma + 1, skewed);
assert.ok(hintMsg && hintMsg.indexOf("二叠纪") >= 0, hintMsg);
assert.ok(hintMsg.indexOf("宽纪") < 0, "hint path must not use the period that merely contains the hint start: " + hintMsg);

var bySpine = {};
spine.forEach(function (r) { bySpine[r.key] = r; });

function assertDests(periodId, introPack, nodes) {
  R.destinationsForPeriod(periodId, introPack, nodes, 0).forEach(function (d) {
    var key = String(d.name || "").trim().toLowerCase().replace(/[_-]+/g, " ").replace(/\s+/g, " ");
    var hit = bySpine[key];
    assert.ok(hit && hit.ott != null, "chip without spine ott: " + d.name);
    assert.strictEqual(d.ott, hit.ott, d.name);
  });
}

periods.forEach(function (p) {
  assertDests(p.id, intros, []);
});

var GATE_EN = "Textbooks treat the tree as a revisable hypothesis and this explorer draws living tips only, never extinct side branches as missing limbs on the spiral. Claims stay on an OpenStax chapter page rather than a site homepage. A stub without enough English words must not pass the science gate.";
var GATE_ZH = "蓝细菌是细菌域里的光合门类，亦称蓝绿藻，能把阳光写成化学能并释放氧气。教材写地球前二十亿年大气缺氧，然后祖先开始氧化大气。叠层石是微生物席形成的层状沉积。树上只见现存蓝细菌。";
var GATE_SRC = ["https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity"];
var fake = {
  by_name: {
    rhodophyta: { zh: GATE_ZH, en: GATE_EN, label_zh: "红藻", period_hint: "stenian", sources: GATE_SRC },
    fungi: { zh: GATE_ZH, en: GATE_EN, label_zh: "真菌", period_hint: "ordovician", sources: GATE_SRC },
    dinosauria: { zh: GATE_ZH, en: GATE_EN, label_zh: "恐龙", period_hint: "triassic", sources: GATE_SRC }
  }
};
assert.strictEqual(R.destinationsForPeriod("stenian", fake, [], 0).length, 0, "rhodophyta has no spine ott");
assert.strictEqual(R.destinationsForPeriod("triassic", fake, [
  { period_id: "triassic", scientific_name: "Dinosauria", ott: 90215, title: "恐龙" }
], 0).length, 0, "dinosauria node ott is not a spine ott");
var fungiChips = R.destinationsForPeriod("ordovician", fake, [
  { period_id: "ordovician", scientific_name: "Fungi", ott: 1, oz_pinpoint: "@Fungi=1", title: "真菌" }
], 0);
assert.strictEqual(fungiChips.length, 1);
assert.strictEqual(fungiChips[0].ott, 352914);
assert.strictEqual(fungiChips[0].pinpoint, null, "stale pinpoint is not used");

var atlasHtml = R.assembleAtlasHtml({
  periods: [{
    id: "triassic",
    name_zh: "三叠纪",
    name_en: "Triassic",
    from_ma: 251.9,
    to_ma: 201.4,
    blurb_zh: "三叠纪里恐龙兴起，真菌仍在。",
    ecology: {}
  }],
  intros: fake,
  nodes: [],
  thick: {}
});
assert.ok(atlasHtml.indexOf("恐龙兴起") >= 0, "null-ott name text stays");
assert.ok(atlasHtml.indexOf('data-fly-name="dinosauria"') < 0, "spine ott null is not a fly link");
assert.ok(atlasHtml.indexOf('data-fly-name="fungi"') >= 0, "spine ott name is a fly link");
assert.ok(atlasHtml.indexOf('data-period="triassic"') >= 0, "period name still links");

assert.strictEqual(atlas.species.length, atlas.species_count);
assert.ok(atlas.species.length >= 9, "expected expanded multi-family atlas");
assert.strictEqual(R.speciesByOtt(1048195).common_zh, "裸鼹鼠");
assert.strictEqual(R.speciesByOtt(773500).common_zh, "澳洲肺鱼");
assert.strictEqual(R.speciesByOtt(708977).common_zh, "南极鳄冰鱼");
assert.strictEqual(R.speciesByOtt(954033).common_zh, "巨型管虫");
assert.strictEqual(R.speciesByOtt(1053599).common_zh, "喜马拉雅寄生花");
assert.strictEqual(R.speciesByOtt(545199).common_zh, "毒鹅膏");
assert.strictEqual(R.speciesByOtt(77591).common_zh, "白骨壤");
assert.strictEqual(R.speciesByOtt(451900).common_zh, "金色箭毒蛙");
assert.strictEqual(R.speciesByOtt(388568).common_zh, "绿叶海天牛");
assert.strictEqual(R.speciesByOtt(810756).common_zh, "安氏蜂鸟");
assert.strictEqual(R.speciesByOtt(461645).common_zh, "西方蜜蜂");
assert.strictEqual(R.speciesByOtt(320817).common_zh, "横纲水熊虫");
assert.strictEqual(R.speciesByOtt(609510).common_zh, "加州双斑蛸");
assert.strictEqual(R.speciesByOtt(14971).common_zh, "捕蝇草");
assert.strictEqual(R.speciesByOtt(768674).sci_name, "Giraffa camelopardalis");
assert.strictEqual(R.speciesByOtt(47947).common_zh, "百岁兰");
assert.strictEqual(R.speciesByOtt(566397).intake_type, "emerging_model");
assert.strictEqual(R.speciesByOtt(116307).solved_mechanisms.length, 0);
assert.strictEqual(R.speciesById("giraffe").oz_ott, 768674);

var okapiHits = R.controlsForOtt(207426);
assert.ok(okapiHits.length >= 1, "okapi reverse lookup");
assert.strictEqual(okapiHits[0].role, "close");
assert.strictEqual(okapiHits[0].focal_id, "giraffa-camelopardalis");
var pogonaHits = R.controlsForOtt(913382);
assert.ok(pogonaHits.some(function (h) { return h.focal_id === "moloch-horridus" && h.role === "close"; }));
var phrynoHits = R.controlsForOtt(671419);
assert.ok(phrynoHits.some(function (h) { return h.focal_id === "moloch-horridus" && h.role === "distant"; }));

assert.strictEqual(R.flyLinkBlocked({ name: "Giraffa camelopardalis", ott: 768674 }), false, "atlas ott stays flyable");
assert.strictEqual(R.flyLinkBlocked({ name: "Okapia johnstoni", ott: 207426 }), false, "control ott stays flyable");
assert.strictEqual(R.flyLinkBlocked({ name: "dinosauria" }), true, "null spine ott still blocked");

var neo = R.atlasDestinationsForPeriod("neogene", 0);
assert.ok(neo.some(function (d) { return d.ott === 768674 && d.pinpoint === "@=768674"; }), "giraffe neogene dest");
assert.strictEqual(R.speciesForPeriod("cambrian")[0].species_id, "turritopsis-dohrnii");
assert.strictEqual(problems.problems.length, 18);
assert.ok(R.problemById("desiccation_tolerance").count >= 3, "desiccation_tolerance includes welwitschia, moloch, tardigrade");
assert.strictEqual(R.speciesMatchingFilter("emerging_model", "regeneration")[0].common_zh, "灯塔水母");

var catalog = R.buildNavCatalog(periods, intros, []);
var linked = R.linkifyNav("新近纪的长颈鹿值得一看。", catalog);
assert.ok(linked.indexOf("data-fly-ott=\"768674\"") >= 0, "atlas common name flies");

assert.strictEqual(R.resolveTreeOtt(877769).kind, "other", "ordinary ott is not curated");
assert.strictEqual(R.ncbiGenomeUrl("Giraffa camelopardalis"),
  "https://www.ncbi.nlm.nih.gov/datasets/genome/?taxon=Giraffa%20camelopardalis");
assert.strictEqual(R.wikipediaUrl("Giraffa camelopardalis"),
  "https://en.wikipedia.org/wiki/Giraffa_camelopardalis");
assert.strictEqual(R.isSafeHttpUrl("https://doi.org/10.1126/sciadv.abe9459"), true);
assert.strictEqual(R.isSafeHttpUrl("javascript:alert(1)"), false);
assert.strictEqual(R.ncbiGenomeUrl(""), "");
assert.ok(R.ncbiGenomeUrl('"><script>').indexOf("%3Cscript%3E") >= 0, "ncbi encodes markup");

assert.strictEqual(R.escapeHtml('a"b\'c<d>'), "a&quot;b&#39;c&lt;d&gt;", "escapeHtml quotes");
assert.strictEqual(R.spineLabelByOtt(244265), "哺乳", "spine label by ott");
assert.strictEqual(R.spineLabelByOtt(844192), "细菌", "shared ott prefers labeled spine row");
assert.strictEqual(R.spineRowByOtt(352914).key, "fungi");

console.log("ok — explore-resolve spine origins");
