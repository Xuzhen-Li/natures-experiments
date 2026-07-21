/* Headless unit tests for fractal-tree.js layout + index. Run: node fractal-tree.test.js */
var g = {};
global.window = undefined;
require("./fractal-tree.js");
var FT = global.FractalTree;

var fails = 0;
function ok(cond, msg) { if (!cond) { console.error("FAIL:", msg); fails++; } else { console.log("ok  :", msg); } }

// small synthetic tree:
//   luca -> a,b ; a -> a1,a2,a3 ; b -> b1
var nodes = [
  { id: "luca", label_en: "LUCA" },
  { id: "a", label_en: "A" }, { id: "b", label_en: "B" },
  { id: "a1", label_en: "A1" }, { id: "a2", label_en: "A2" }, { id: "a3", label_en: "A3" },
  { id: "b1", label_en: "B1" }
];
var edges = [
  ["luca", "a", "solid", "descent"], ["luca", "b", "solid", "descent"],
  ["a", "a1", "solid", "descent"], ["a", "a2", "solid", "descent"], ["a", "a3", "solid", "descent"],
  ["b", "b1", "solid", "descent"],
  ["a", "b", "dash", "hgt"]   // must be ignored (no second parent for b)
];

var idx = FT.buildIndex(nodes, edges);
ok(idx.root === "luca", "root is luca");
ok(idx.parent.b === "luca", "dash edge ignored: b's parent stays luca");
ok(idx.tips.luca === 4, "luca has 4 tips (a1,a2,a3,b1), got " + idx.tips.luca);
ok(idx.tips.a === 3, "a has 3 tips");
ok(idx.tips.b === 1, "b has 1 tip");
ok(idx.depth.a1 === 2, "a1 depth 2");
ok(idx.children.a.length === 3, "a has 3 children");

FT.layout(idx, {});
var allFinite = idx.order.every(function (id) {
  var n = idx.byId[id];
  return Number.isFinite(n.x) && Number.isFinite(n.y);
});
ok(allFinite, "all coordinates finite");

// leaves must be spatially separated (fractal fan, no exact overlaps)
var leafIds = idx.order.filter(function (id) { return !idx.children[id].length; });
var minGap = Infinity;
for (var i = 0; i < leafIds.length; i++)
  for (var j = i + 1; j < leafIds.length; j++) {
    var p = idx.byId[leafIds[i]], q = idx.byId[leafIds[j]];
    minGap = Math.min(minGap, Math.hypot(p.x - q.x, p.y - q.y));
  }
ok(minGap > 1, "distinct leaves separated (minGap=" + minGap.toFixed(1) + ")");

// subtree bounding radius: root >= any child, leaf == 0
ok(idx.brad.luca >= idx.brad.a && idx.brad.luca >= idx.brad.b, "root brad is largest");
ok(idx.brad.a1 === 0, "leaf brad is 0");
ok(idx.bounds.maxX > idx.bounds.minX, "bounds have width");

// determinism: same input -> identical coords
var idx2 = FT.layout(FT.buildIndex(nodes, edges), {});
var same = idx.order.every(function (id) {
  return idx.byId[id].x === idx2.byId[id].x && idx.byId[id].y === idx2.byId[id].y;
});
ok(same, "layout is deterministic");

console.log(fails === 0 ? "\nALL PASS" : "\n" + fails + " FAILED");
process.exit(fails === 0 ? 0 : 1);
