/**
 * PoE-inspired talent-tree layout: hub wheels + radial child rings.
 * Interaction patterns only — no GGG art/IP (see research/storm/storm-poe-skilltree-ux.md).
 */
(function (global) {
  "use strict";

  function buildIndex(pack) {
    var byId = {}, children = {}, parent = {}, tips = {};
    (pack.tree_nodes || []).forEach(function (n) {
      byId[n.id] = n;
      children[n.id] = [];
    });
    (pack.edges || []).forEach(function (e) {
      if (e[2] === "dash") return;
      if (!byId[e[0]] || !byId[e[1]]) return;
      parent[e[1]] = e[0];
      children[e[0]].push(e[1]);
    });
    Object.keys(children).forEach(function (id) {
      children[id].sort(function (a, b) {
        return ((byId[a].label_en || a)).localeCompare(byId[b].label_en || b);
      });
    });
    function tipN(id) {
      if (tips[id] != null) return tips[id];
      var ch = children[id] || [];
      if (!ch.length) { tips[id] = 1; return 1; }
      var s = 0;
      ch.forEach(function (c) { s += tipN(c); });
      tips[id] = Math.max(1, s);
      return tips[id];
    }
    Object.keys(byId).forEach(tipN);
    return { byId: byId, children: children, parent: parent, tips: tips };
  }

  /**
   * Baked tidy-cladogram x,y are tight (leaf rows ~10.6 world-units apart),
   * but emblems span 28-52 world-units, so neighbors overlap at every zoom
   * (overlap ratio is scale-invariant). Spread coordinates here so leaf rows
   * clear the largest routine emblem. Y is the crowded axis, so it gets the
   * bigger factor; X (depth columns) only needs mild breathing room.
   */
  var SCALE_X = 1.5;
  var SCALE_Y = 3.4;

  function layoutFromPack(idx) {
    var pos = {};
    Object.keys(idx.byId).forEach(function (id) {
      var n = idx.byId[id];
      pos[id] = {
        x: (n.x != null ? n.x : 0) * SCALE_X,
        y: (n.y != null ? n.y : 0) * SCALE_Y,
        depth: n.depth != null ? n.depth : 0
      };
    });
    return { pos: pos, root: idx.byId.luca ? "luca" : Object.keys(idx.byId)[0] };
  }

  /** Place nodes as nested wheels (PoE cluster feel). Legacy — overlaps at full scale. */
  function layoutWheels(idx, rootId) {
    var pos = {};
    var root = rootId && idx.byId[rootId] ? rootId : "luca";
    if (!idx.byId[root]) root = Object.keys(idx.byId)[0];

    function ringRadius(id, depth) {
      var n = idx.tips[id] || 1;
      var ch = (idx.children[id] || []).length;
      if (!ch) return 0;
      // larger subtrees → wider wheels
      return 70 + Math.sqrt(n) * 14 + Math.min(ch, 12) * 6 - depth * 4;
    }

    function place(id, x, y, a0, a1, depth) {
      pos[id] = { x: x, y: y, depth: depth };
      var kids = idx.children[id] || [];
      if (!kids.length) return;
      var R = ringRadius(id, depth);
      var weights = kids.map(function (c) { return Math.sqrt(idx.tips[c] || 1); });
      var sum = weights.reduce(function (a, b) { return a + b; }, 0) || 1;
      // full wheel for hubs; fan for deep nodes
      var span = (depth === 0 || (idx.byId[id].rank_w || 9) <= 2)
        ? Math.PI * 2
        : Math.max(Math.PI * 0.55, a1 - a0);
      var start = (depth === 0 || (idx.byId[id].rank_w || 9) <= 2)
        ? -Math.PI / 2
        : (a0 + a1) / 2 - span / 2;
      var ang = start;
      kids.forEach(function (c, i) {
        var w = span * (weights[i] / sum);
        var mid = ang + w / 2;
        var cx = x + Math.cos(mid) * R;
        var cy = y + Math.sin(mid) * R;
        place(c, cx, cy, mid - w / 2, mid + w / 2, depth + 1);
        ang += w;
      });
    }

    place(root, 0, 0, 0, Math.PI * 2, 0);
    return { pos: pos, root: root };
  }

  function nodeTier(n) {
    var rw = n.rank_w != null ? n.rank_w : 9;
    if (rw <= 1) return "keystone";
    if (rw <= 3) return "notable";
    if (rw <= 6) return "medium";
    return "small";
  }

  global.PoeTree = {
    buildIndex: buildIndex,
    layoutWheels: layoutWheels,
    layoutFromPack: layoutFromPack,
    nodeTier: nodeTier,
    SCALE_X: SCALE_X,
    SCALE_Y: SCALE_Y
  };
})(typeof window !== "undefined" ? window : global);
