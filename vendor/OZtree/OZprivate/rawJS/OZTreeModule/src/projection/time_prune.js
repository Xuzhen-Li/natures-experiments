/** Time-camera hard prune: skip subtrees that have not originated yet. */

function cursor_ma() {
  const c = (typeof window !== "undefined") ? window.OZ_TIME_CURSOR_MA : null;
  return (typeof c === "number" && c > 0) ? c : null;
}

/** True iff this node is not yet born at cursorMa (cursor older than parent split). */
export function should_prune_node(node, cursorMa) {
  if (!(cursorMa > 0) || !node) return false;
  const parentMa = (node.upnode && node.upnode.lengthbr > 0) ? node.upnode.lengthbr : Infinity;
  return cursorMa > parentMa;
}

export function should_prune_current(node) {
  return should_prune_node(node, cursor_ma());
}

/** Test helper: walk children, drop future subtrees. */
export function collect_unpruned(node, cursorMa, out) {
  if (!node || should_prune_node(node, cursorMa)) return out;
  out.push(node);
  const kids = node.children || [];
  for (let i = 0; i < kids.length; i++) collect_unpruned(kids[i], cursorMa, out);
  return out;
}
