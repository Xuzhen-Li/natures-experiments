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
