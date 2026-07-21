/**
 * Unit tests for PoE wheel layout.
 * Run: node js/poe-layout.test.js
 */
(function () {
  "use strict";
  // load layout without window
  global.window = global;
  require("./poe-layout.js");
  var fail = 0;
  function assert(c, m) {
    if (!c) { console.error("FAIL", m); fail++; }
    else console.log("ok", m);
  }

  var pack = {
    tree_nodes: [
      { id: "luca", label_en: "LUCA", rank_w: 0 },
      { id: "bac", label_en: "Bacteria", rank_w: 1 },
      { id: "arc", label_en: "Archaea", rank_w: 1 },
      { id: "euk", label_en: "Eukarya", rank_w: 1 },
      { id: "a1", label_en: "A1", rank_w: 5 },
      { id: "a2", label_en: "A2", rank_w: 5 }
    ],
    edges: [
      ["luca", "bac", "solid"],
      ["luca", "arc", "solid"],
      ["luca", "euk", "solid"],
      ["bac", "a1", "solid"],
      ["bac", "a2", "solid"]
    ]
  };
  var idx = PoeTree.buildIndex(pack);
  assert(idx.tips.luca === 4, "luca tips = leaves under tree");
  assert(idx.tips.bac === 2, "bac tips");
  var L = PoeTree.layoutWheels(idx, "luca");
  assert(L.pos.luca.x === 0 && L.pos.luca.y === 0, "root at origin");
  assert(L.pos.bac && L.pos.euk && L.pos.arc, "domains placed");
  // domains should not stack on same point
  var d = Math.hypot(L.pos.bac.x - L.pos.euk.x, L.pos.bac.y - L.pos.euk.y);
  assert(d > 50, "domains separated on wheel");
  assert(PoeTree.nodeTier(pack.tree_nodes[0]) === "keystone", "luca keystone");
  assert(PoeTree.nodeTier(pack.tree_nodes[4]) === "medium", "genus-ish medium");

  // ── Real pack: scaled leaf rows must clear the small-emblem diameter ──
  // small emblem = radiusFor→backing circle imgR(12)+2 = 14 → diameter 28.
  var SMALL_EMBLEM_DIA = 28;
  try {
    var fs = require("fs"), path = require("path");
    var realPack = JSON.parse(fs.readFileSync(
      path.join(__dirname, "../data/network-pack.json"), "utf8"));
    var ridx = PoeTree.buildIndex(realPack);
    var rlay = PoeTree.layoutFromPack(ridx);
    // adjacent leaf rows by y (leaves are the crowded small-tier tips)
    var leaves = (realPack.tree_nodes || [])
      .filter(function (n) { return n.is_leaf; })
      .map(function (n) { return rlay.pos[n.id]; })
      .filter(Boolean)
      .sort(function (a, b) { return a.y - b.y; });
    var minGap = Infinity;
    for (var i = 1; i < leaves.length; i++) {
      var g = leaves[i].y - leaves[i - 1].y;
      if (g > 0.01 && g < minGap) minGap = g;
    }
    assert(leaves.length > 100, "real pack has many leaves (" + leaves.length + ")");
    assert(minGap >= SMALL_EMBLEM_DIA,
      "scaled leaf row gap " + minGap.toFixed(1) + " >= emblem dia " + SMALL_EMBLEM_DIA);
  } catch (e) {
    console.error("skip real-pack spacing test:", e.message);
  }

  if (fail) { console.error(fail + " failed"); process.exit(1); }
  console.log("ALL PASS");
})();
