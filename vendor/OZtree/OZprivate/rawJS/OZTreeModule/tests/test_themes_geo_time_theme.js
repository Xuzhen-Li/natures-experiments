/**
 * Usage: npx babel-tape-runner OZprivate/rawJS/OZTreeModule/tests/test_themes_geo_time_theme.js
 * Verifies the geological theme resolves node -> period colour through the same
 * function shape the engine's color_theme.get_color() invokes.
 */
import geo_theme from '../src/themes/geo_time_theme.js';
import { geo_color_for_ma, geo_for_ma } from '../src/factory/geo_time.js';
import test from 'tape';

function node(age, richness) {
  return { lengthbr: age, richness_val: richness == null ? 2 : richness, upnode: null };
}

function mute_rgb(rgb, sat) {
  const g = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2];
  return [
    Math.round(g + (rgb[0] - g) * sat),
    Math.round(g + (rgb[1] - g) * sat),
    Math.round(g + (rgb[2] - g) * sat),
  ];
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

// ---- time-cursor ("growth silhouette") mode --------------------------------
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

test('geo theme: cursor mode nearly hides lineages not yet originated (future)', function (t) {
  // A clade whose ancestor split (upnode.lengthbr) is 100 Ma didn't exist at 200 Ma.
  var n = { lengthbr: 50, is_leaf: false, upnode: { lengthbr: 100 } };
  withCursor(200, function () {
    var c = geo_theme.branch.stroke(n);
    t.ok(/rgba\(255,255,255,0\.0?2/.test(c) || /rgba\(255,255,255,0\.02/.test(c),
         'not-yet-originated branch nearly invisible at 200 Ma cursor: ' + c);
    t.ok(c.indexOf('0.02') >= 0, 'future alpha ≈ 0.02: ' + c);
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
    if (node.lengthbr > 0) return node.lengthbr;
    if (node.upnode && node.upnode.lengthbr > 0) return node.upnode.lengthbr;
    return 0;
  }
});

test('geo theme: cursor mode mutes an edge that has already split further (past skeleton)', function (t) {
  // Same node as above, but cursor=200 Ma is younger than this node's own split (300 Ma)
  var n = { lengthbr: 300, is_leaf: false, upnode: { lengthbr: 500 } };
  withCursor(200, function () {
    var c = geo_theme.branch.stroke(n);
    var rgb = geo_for_ma(300).rgb;
    var muted = mute_rgb(rgb, 0.35);
    var expect = 'rgba(' + muted[0] + ',' + muted[1] + ',' + muted[2] + ',0.7)';
    t.equal(c, expect, 'already-split edge shows muted period-hue past skeleton: ' + c);
    t.notOk(/rgba\(150,138,122/.test(c), 'past is no longer flat warm grey');
  });
  t.end();
});

test('geo theme: "future" and "past" fades are visually distinct from each other', function (t) {
  var futureNode = { lengthbr: 50, is_leaf: false, upnode: { lengthbr: 100 } };
  var pastNode = { lengthbr: 300, is_leaf: false, upnode: { lengthbr: 500 } };
  withCursor(200, function () {
    var future = geo_theme.branch.stroke(futureNode);
    var past = geo_theme.branch.stroke(pastNode);
    t.notEqual(future, past, 'future (not-yet-born) and past (already-split) use different colours: ' + future + ' vs ' + past);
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
