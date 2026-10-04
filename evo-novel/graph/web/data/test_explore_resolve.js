#!/usr/bin/env node
/** Spine origins and destination OTTs for explore-resolve.js. */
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

var spine = JSON.parse(fs.readFileSync(path.join(HERE, "clade_spine.json"), "utf8"));
var earth = JSON.parse(fs.readFileSync(path.join(HERE, "earth_state.json"), "utf8"));
var intros = JSON.parse(fs.readFileSync(path.join(ROOT, "vendor", "OZtree", "taxon_intros.json"), "utf8"));
var index = JSON.parse(fs.readFileSync(path.join(ROOT, "evo-novel", "graph", "index.json"), "utf8"));
var periods = earth.periods;
R.loadCladeSpine(spine);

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
  assertDests(p.id, intros, index.nodes || []);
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

var atlas = R.assembleAtlasHtml({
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
assert.ok(atlas.indexOf("恐龙兴起") >= 0, "null-ott name text stays");
assert.ok(atlas.indexOf('data-fly-name="dinosauria"') < 0, "spine ott null is not a fly link");
assert.ok(atlas.indexOf('data-fly-name="fungi"') >= 0, "spine ott name is a fly link");
assert.ok(atlas.indexOf('data-period="triassic"') >= 0, "period name still links");

console.log("ok — explore-resolve spine origins");
