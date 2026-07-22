/**
 * Usage: npx babel-tape-runner OZprivate/rawJS/OZTreeModule/tests/test_factory_geo_time.js
 */
import { GEO, period_for_ma, eon_for_ma, geo_for_ma, geo_color_for_ma } from '../src/factory/geo_time.js';
import test from 'tape';

test('geo_time: period boundary lookup', function (t) {
  // Cambrian is 538.8 -> 486.9 Ma in our table.
  t.equal(period_for_ma(500).id, 'cambrian', '500 Ma is Cambrian');
  // Just inside the young edge (to_ma is exclusive lower bound -> belongs to next period)
  t.equal(period_for_ma(486.9).id, 'ordovician', '486.9 Ma (Cambrian/Ordovician boundary) resolves young-side to Ordovician');
  // Old edge is inclusive -> 538.8 belongs to Cambrian, not Ediacaran
  t.equal(period_for_ma(538.8).id, 'cambrian', '538.8 Ma inclusive old edge is Cambrian');
  // Quaternary youngest
  t.equal(period_for_ma(1).id, 'quaternary', '1 Ma is Quaternary');
  // 66 Ma is the K-Pg boundary (Paleogene from_ma == Cretaceous to_ma); by the
  // inclusive-old-edge convention it resolves young-side to Paleogene.
  t.equal(period_for_ma(66).id, 'paleogene', '66 Ma (K-Pg boundary) resolves young-side to Paleogene');
  t.equal(period_for_ma(66.1).id, 'cretaceous', '66.1 Ma is Cretaceous');
  t.equal(period_for_ma(65).id, 'paleogene', '65 Ma is Paleogene');
  t.end();
});

test('geo_time: pre-period dates fall back to eon', function (t) {
  // 3000 Ma predates the oldest period (Siderian 2500) -> Archean eon.
  t.equal(period_for_ma(3000), null, '3000 Ma has no period');
  t.equal(eon_for_ma(3000).id, 'archean', '3000 Ma is Archean eon');
  t.equal(geo_for_ma(3000).id, 'archean', 'geo_for_ma falls back to eon');
  t.equal(geo_for_ma(500).id, 'cambrian', 'geo_for_ma prefers period when available');
  t.end();
});

test('geo_time: adjacent periods have distinct colours', function (t) {
  const seen = {};
  let dup = 0;
  GEO.periods.forEach(function (p) { if (seen[p.color]) dup++; seen[p.color] = 1; });
  t.equal(dup, 0, 'all 22 periods have unique colours');
  t.equal(GEO.periods.length, 22, '22 periods present');
  t.end();
});

test('geo_time: colour helper format + zero/NaN guards', function (t) {
  t.equal(geo_color_for_ma(0), 'rgb(150,150,150)', 'present-day (0 Ma) -> grey');
  t.equal(geo_color_for_ma(NaN), 'rgb(150,150,150)', 'NaN -> grey');
  t.ok(/^rgb\(\d+,\d+,\d+\)$/.test(geo_color_for_ma(500)), 'rgb() format for a dated node');
  t.ok(/^rgba\(\d+,\d+,\d+,0\.5\)$/.test(geo_color_for_ma(500, 0.5)), 'rgba() with alpha');
  t.end();
});
