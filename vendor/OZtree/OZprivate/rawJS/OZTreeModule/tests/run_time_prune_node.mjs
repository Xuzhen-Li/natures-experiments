import { should_prune_node, collect_unpruned } from "../src/projection/time_prune.js";
import assert from "node:assert";

function tree() {
  const root = { name: "root", lengthbr: 1000, upnode: null, children: [] };
  const mid = { name: "mid", lengthbr: 400, upnode: root, children: [] };
  const tip = { name: "tip", lengthbr: 50, upnode: mid, children: [] };
  root.children.push(mid);
  mid.children.push(tip);
  return { root, mid, tip };
}
const { root, mid, tip } = tree();
assert.strictEqual(should_prune_node(root, 0), false);
assert.deepStrictEqual(collect_unpruned(root, 0, []).map((n) => n.name), ["root", "mid", "tip"]);
assert.strictEqual(should_prune_node(mid, 500), false);
assert.strictEqual(should_prune_node(tip, 500), true);
assert.deepStrictEqual(collect_unpruned(root, 500, []).map((n) => n.name), ["root", "mid"]);
assert.deepStrictEqual(collect_unpruned(root, 2000, []).map((n) => n.name), ["root"]);
console.log("ok — time prune");
