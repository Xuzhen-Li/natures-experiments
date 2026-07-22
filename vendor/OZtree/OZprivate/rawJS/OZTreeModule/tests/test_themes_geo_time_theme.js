/**
 * Usage: npx babel-tape-runner OZprivate/rawJS/OZTreeModule/tests/test_themes_geo_time_theme.js
 * Verifies the geological theme resolves node -> period colour through the same
 * function shape the engine's color_theme.get_color() invokes.
 */
import geo_theme from '../src/themes/geo_time_theme.js';
import { geo_color_for_ma } from '../src/factory/geo_time.js';
import test from 'tape';

function node(age, richness) {
  return { lengthbr: age, richness_val: richness == null ? 2 : richness, upnode: null };
}

test('geo theme: branch stroke is a callable returning period colour', function (t) {
  t.equal(typeof geo_theme.branch.stroke, 'function', 'branch.stroke is node-dependent');
  t.equal(geo_theme.branch.stroke(node(500)), geo_color_for_ma(500), 'branch coloured by 500 Ma (Cambrian)');
  t.notEqual(geo_theme.branch.stroke(node(500)), geo_theme.branch.stroke(node(300)),
             'Cambrian vs Carboniferous branches differ in colour');
  t.end();
});

test('geo theme: terminal branch inherits parent date', function (t) {
  var parent = node(150);          // Jurassic
  var leaf = { lengthbr: 0, richness_val: 1, upnode: parent };
  t.equal(geo_theme.branch.stroke(leaf), geo_color_for_ma(150),
          'a 0-age leaf uses its parent (Jurassic) colour, not grey');
  t.end();
});

test('geo theme: leaf + interior colour funcs resolve', function (t) {
  t.equal(typeof geo_theme.leaf.inside.fill, 'function', 'leaf inside fill is dynamic');
  t.equal(typeof geo_theme.interior.circle.fill, 'function', 'collapsed-clade circle fill is dynamic');
  t.equal(geo_theme.leaf.inside.fill(node(66.1)), geo_color_for_ma(66.1), 'leaf coloured by its date');
  t.end();
});

// ---- time-cursor ("tree through time") mode --------------------------------
function withCursor(ma, fn) {
  var prev = global.window ? global.window.OZ_TIME_CURSOR_MA : undefined;
  if (!global.window) global.window = {};
  global.window.OZ_TIME_CURSOR_MA = ma;
  try { fn(); } finally { global.window.OZ_TIME_CURSOR_MA = prev; }
}

test('geo theme: cursor disabled (default/0) behaves exactly like persistent mode', function (t) {
  t.equal(geo_theme.branch.stroke(node(500)), geo_color_for_ma(500), 'no cursor -> full colour');
  withCursor(0, function () {
    t.equal(geo_theme.branch.stroke(node(500)), geo_color_for_ma(500), 'cursor=0 (today) -> full colour, cursor mode off');
  });
  t.end();
});

test('geo theme: cursor mode fades lineages not yet originated', function (t) {
  // A clade whose ancestor split (upnode.lengthbr) is 100 Ma didn't exist at 200 Ma.
  var n = { lengthbr: 50, is_leaf: false, upnode: { lengthbr: 100 } };
  withCursor(200, function () {
    var c = geo_theme.branch.stroke(n);
    t.ok(/rgba\(190,190,190,/.test(c), 'not-yet-originated branch fades to grey at 200 Ma cursor: ' + c);
  });
  t.end();
});

test('geo theme: cursor mode keeps full colour for the live crossing edge', function (t) {
  // Parent split at 500 Ma (Cambrian); this node itself splits further at 300 Ma.
  // At cursor=400 Ma the lineage is undivided (500 >= 400 >= 300) -> still "live".
  var n = { lengthbr: 300, is_leaf: false, upnode: { lengthbr: 500 } };
  withCursor(400, function () {
    t.equal(geo_theme.branch.stroke(n), geo_color_for_ma(branchMaOf(n)),
            'live crossing edge keeps its own period colour at cursor=400 Ma');
  });
  t.end();

  function branchMaOf(node) {
    // mirrors geo_time_theme's private branch_ma(): own date, else parent's.
    if (node.lengthbr > 0) return node.lengthbr;
    if (node.upnode && node.upnode.lengthbr > 0) return node.upnode.lengthbr;
    return 0;
  }
});

test('geo theme: cursor mode fades an edge that has already split further by then', function (t) {
  // Same node as above, but cursor=200 Ma is younger than this node's own split (300 Ma)
  // -> the "live" lineage at 200 Ma is one of this node's descendants, not this edge.
  var n = { lengthbr: 300, is_leaf: false, upnode: { lengthbr: 500 } };
  withCursor(200, function () {
    var c = geo_theme.branch.stroke(n);
    t.ok(/rgba\(190,190,190,/.test(c), 'already-split-further edge fades at cursor=200 Ma: ' + c);
  });
  t.end();
});

test('geo theme: cursor mode keeps leaves (terminal, always-live) coloured all the way to the present', function (t) {
  var parent = { lengthbr: 150 }; // Jurassic
  var leaf = { lengthbr: 0, is_leaf: true, upnode: parent };
  withCursor(1, function () { // 1 Ma: leaf's terminal lineage has existed since 150 Ma
    t.equal(geo_theme.leaf.inside.fill(leaf), geo_color_for_ma(150), 'leaf stays live (colour) near-present');
  });
  t.end();
});
