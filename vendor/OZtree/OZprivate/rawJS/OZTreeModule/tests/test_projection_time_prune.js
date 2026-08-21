/**
 * Usage: npx babel-tape-runner OZprivate/rawJS/OZTreeModule/tests/test_projection_time_prune.js
 */
import { should_prune_node, collect_unpruned } from '../src/projection/time_prune.js';
import test from 'tape';

function tree() {
  const root = { name: "root", lengthbr: 1000, upnode: null, children: [] };
  const mid = { name: "mid", lengthbr: 400, upnode: root, children: [] };
  const tip = { name: "tip", lengthbr: 50, upnode: mid, children: [] };
  root.children.push(mid);
  mid.children.push(tip);
  return { root, mid, tip };
}

test('time prune: present cursor keeps the whole tree', function (t) {
  const { root, mid, tip } = tree();
  t.equal(should_prune_node(root, 0), false);
  t.deepEqual(collect_unpruned(root, 0, []).map((n) => n.name), ["root", "mid", "tip"]);
  t.end();
});

test('time prune: cursor between root and mid drops the tip', function (t) {
  const { root, mid, tip } = tree();
  t.equal(should_prune_node(root, 500), false, "root never future");
  t.equal(should_prune_node(mid, 500), false, "mid live at 500");
  t.equal(should_prune_node(tip, 500), true, "tip not born at 500");
  t.deepEqual(collect_unpruned(root, 500, []).map((n) => n.name), ["root", "mid"]);
  t.end();
});

test('time prune: deep-past cursor keeps only the root', function (t) {
  const { root } = tree();
  t.deepEqual(collect_unpruned(root, 2000, []).map((n) => n.name), ["root"]);
  t.end();
});
