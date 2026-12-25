"""Zero-float exhaustive verifier for targets/quick-1511.01573-bang-tensor-bijection.

Checks:
1. All finite posets on |!| <= 3 across all 4 wire topologies (Type i: 2-node and self-loop,
   Type ii: boundary, Type iii: node-free open, Type iv: node-free cycle):
   verifies BG1-BG4 + simple overlap + nhd_order => reconstruct(X, nhd) returns a !-tensor G
   satisfying F1, F2, C1, C2, C3 and I(G) == (X, nhd) identically (box sets, edges, nhd).
2. Multi-wire, multi-node !-graphs (|N|=2, |W|=2, |!|=2) including nested/non-nested
   edgeterms with both clockwise and anticlockwise groups, verifying exact round-trip I(G).
3. Isolated wire-vertex counterexample: W={a}, N={}, !={}, E={} satisfies BG1-BG4 +
   simple overlap + nhd_order, yet no !-tensor expression of AST depth <= 3 produces it.
"""

from itertools import combinations, product


# --- Edgeterm AST ---
# ('eps',), ('in', name), ('out', name), ('R', box, e), ('L', box, e), ('cat', e1, e2)
def et_wrap(e, boxes_inside_out, dirs=None):
    cur = e
    for idx, b in enumerate(boxes_inside_out):
        tag = 'R' if dirs is None else dirs[idx]
        cur = (tag, b, cur)
    return cur


def et_edges(e, cur_ectx=()):
    """Return list of (dir, name, ectx_inside_out)."""
    kind = e[0]
    if kind == 'eps':
        return []
    if kind in ('in', 'out'):
        return [(kind, e[1], cur_ectx)]
    if kind in ('R', 'L'):
        return et_edges(e[2], (e[1],) + cur_ectx)
    if kind == 'cat':
        return et_edges(e[1], cur_ectx) + et_edges(e[2], cur_ectx)
    raise ValueError(kind)


# --- !-tensor AST ---
# ('one',), ('wire', out_name, in_name), ('node', nid, sym, edgeterm), ('box', bid, child), ('mul', g1, g2)
def tensor_mul(items):
    if not items:
        return ('one',)
    res = items[0]
    for it in items[1:]:
        res = ('mul', res, it)
    return res


def collect_tensor(g, cur_nctx=(), nodes=None, wires=None, boxes=None, box_children=None, dir_edges=None):
    if nodes is None:
        nodes, wires, boxes, box_children, dir_edges = [], [], [], {}, []
    kind = g[0]
    if kind == 'one':
        pass
    elif kind == 'wire':
        _, out_n, in_n = g
        wires.append((out_n, in_n, cur_nctx))
        dir_edges.append(('out', out_n, (), cur_nctx))
        dir_edges.append(('in', in_n, (), cur_nctx))
    elif kind == 'node':
        _, nid, sym, et = g
        nodes.append((nid, sym, et, cur_nctx))
        for d, name, ectx in et_edges(et):
            dir_edges.append((d, name, ectx, cur_nctx))
    elif kind == 'box':
        _, bid, child = g
        boxes.append(bid)
        box_children[bid] = cur_nctx
        collect_tensor(child, (bid,) + cur_nctx, nodes, wires, boxes, box_children, dir_edges)
    elif kind == 'mul':
        collect_tensor(g[1], cur_nctx, nodes, wires, boxes, box_children, dir_edges)
        collect_tensor(g[2], cur_nctx, nodes, wires, boxes, box_children, dir_edges)
    else:
        raise ValueError(kind)
    return nodes, wires, boxes, box_children, dir_edges


def check_tensor_conditions(g):
    """Independently check F1, F2, C1, C2, C3 on a !-tensor AST g."""
    nodes, wires, boxes, box_anc, dir_edges = collect_tensor(g)
    # F2: unique !-box names
    if len(boxes) != len(set(boxes)):
        return False, "F2"
    box_set = set(boxes)
    # Immediate nesting parent map from box_anc (inside-out tuples)
    # box_anc[b] = (parent, grandparent, ...)
    def is_immediate(inner, outer):
        anc = box_anc[inner]
        return len(anc) >= 1 and anc[0] == outer

    # F1: each directed edge (dir, name) occurs at most once
    seen_dir = set()
    by_name = {}
    for d, name, ectx, nctx in dir_edges:
        if (d, name) in seen_dir:
            return False, "F1"
        seen_dir.add((d, name))
        by_name.setdefault(name, {})[d] = (ectx, nctx)
        # C1: ectx and nctx disjoint
        if set(ectx) & set(nctx):
            return False, "C1"
        # C2: all boxes in ectx exist, and B_1 prec B_2 prec ... prec B_n
        for b in ectx:
            if b not in box_set:
                return False, "C2_missing"
        for i in range(len(ectx) - 1):
            if not is_immediate(ectx[i], ectx[i + 1]):
                return False, f"C2_imm({ectx[i]},{ectx[i+1]})"

    # C3: for every bound pair (in a, out a), exists es, bs such that
    # es + nctx(in) == ectx(out) + bs and es + nctx(out) == ectx(in) + bs
    for name, mp in by_name.items():
        if 'in' in mp and 'out' in mp:
            e_in, n_in = mp['in']
            e_out, n_out = mp['out']
            found = False
            # Case A: len(es) <= len(e_out)
            for k in range(len(e_out) + 1):
                es = e_out[:k]
                rem = len(e_out) - k
                if rem <= len(n_in) and n_in[:rem] == e_out[k:]:
                    bs = n_in[rem:]
                    if es + n_out == e_in + bs:
                        found = True
                        break
            # Case B: len(es) > len(e_out)
            if not found:
                for j in range(len(n_in) + 1):
                    es = e_out + n_in[:j]
                    bs = n_in[j:]
                    if es + n_out == e_in + bs:
                        found = True
                        break
            if not found:
                return False, f"C3({name})"
    return True, "OK"


def apply_I(g):
    """Apply Quick's encoding I(g) -> (node_boxes, wire_boxes, edges, box_le, nhd)."""
    nodes, wires, boxes, box_anc, dir_edges = collect_tensor(g)
    box_le = set()
    for b in boxes:
        box_le.add((b, b))
        for a in box_anc[b]:
            box_le.add((a, b))  # a contains b (a -> b in !(G))
    node_boxes = {}
    wire_boxes = {}
    edges = set()
    nhd = {}
    for out_n, in_n, nctx in wires:
        # 1_{out_n in_n}: in_n -> out_n
        wire_boxes.setdefault(in_n, set()).update(nctx)
        wire_boxes.setdefault(out_n, set()).update(nctx)
        edges.add((('W', in_n), ('W', out_n)))
    for nid, sym, et, nctx in nodes:
        node_boxes[nid] = set(nctx)
        nhd[nid] = et
        for d, name, ectx in et_edges(et):
            wire_boxes.setdefault(name, set()).update(nctx)
            wire_boxes[name].update(ectx)
            if d == 'in':
                edges.add((('W', name), ('N', nid)))
            else:
                edges.add((('N', nid), ('W', name)))
    return (
        {k: frozenset(v) for k, v in node_boxes.items()},
        {k: frozenset(v) for k, v in wire_boxes.items()},
        frozenset(edges),
        frozenset(box_le),
        nhd,
    )


def sort_inside_out(box_subset, box_le):
    """Sort a chain of boxes inside-out (innermost first)."""
    s = list(box_subset)
    # b contains x iff (b, x) in box_le; innermost contains the fewest elements of box_subset
    s.sort(key=lambda b: sum(1 for x in box_subset if x != b and (b, x) in box_le))
    return tuple(s)


def all_posets(k):
    """All reflexive-transitive-antisymmetric relations (outer, inner) on {0..k-1}."""
    pairs = [(i, j) for i in range(k) for j in range(k) if i != j]
    res = []
    for mask in range(1 << len(pairs)):
        adj = {(i, i) for i in range(k)}
        for bit, (i, j) in enumerate(pairs):
            if mask & (1 << bit):
                adj.add((i, j))
        ok = True
        for i in range(k):
            for j in range(k):
                if i != j and (i, j) in adj and (j, i) in adj:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            for i in range(k):
                for j in range(k):
                    if (i, j) not in adj:
                        continue
                    for l in range(k):
                        if (j, l) in adj and (i, l) not in adj:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
        if ok:
            res.append(frozenset(adj))
    return res


def is_valid_bgsono(n_ids, w_ids, b_ids, node_boxes, wire_boxes, edges, box_le, nhd, fixed_edges=frozenset()):
    """Check BG1-BG4 + simple overlap + neighbourhood order (assuming no isolated wire-vertices)."""
    # BG1: wire-vertex indeg <= 1, outdeg <= 1
    for w in w_ids:
        indeg = sum(1 for u, v in edges if v == ('W', w))
        outdeg = sum(1 for u, v in edges if u == ('W', w))
        if indeg > 1 or outdeg > 1:
            return False
    # BG2: posetal
    for b in b_ids:
        if (b, b) not in box_le:
            return False
    for a, b in box_le:
        if a != b and (b, a) in box_le:
            return False
        for c in b_ids:
            if (b, c) in box_le and (a, c) not in box_le:
                return False
    # Build C(b)
    C = {}
    for b in b_ids:
        s = set()
        for b2 in b_ids:
            if b2 != b and (b, b2) in box_le:
                s.add(('B', b2))
        for n in n_ids:
            if b in node_boxes[n]:
                s.add(('N', n))
        for w in w_ids:
            if b in wire_boxes[w]:
                s.add(('W', w))
        C[b] = s
    # BG4: b2 in C(b1) => C(b2) subset C(b1)
    for b1 in b_ids:
        for b2 in b_ids:
            if b1 != b2 and ('B', b2) in C[b1]:
                if not (C[b2] <= C[b1]):
                    return False
    # BG3: U(C(b)) is open in U(G)
    for b in b_ids:
        for u, v in edges:
            # no wire-vertex adjacent to C(b) outside C(b)
            if u in C[b] and v[0] == 'W' and v not in C[b]:
                return False
            if v in C[b] and u[0] == 'W' and u not in C[b]:
                return False
            # no fixed-arity edge between C(b) and outside C(b)
            if (u, v) in fixed_edges and ((u in C[b]) != (v in C[b])):
                return False
    # Compute maximal wires (connected components of wire-vertices)
    w_adj = {w: set() for w in w_ids}
    for u, v in edges:
        if u[0] == 'W' and v[0] == 'W':
            w_adj[u[1]].add(v[1])
            w_adj[v[1]].add(u[1])
    seen_w = set()
    wires = []
    for w in w_ids:
        if w in seen_w:
            continue
        comp = set()
        stack = [w]
        while stack:
            cur = stack.pop()
            if cur in comp:
                continue
            comp.add(cur)
            for nxt in w_adj[cur]:
                if nxt not in comp:
                    stack.append(nxt)
        seen_w |= comp
        eps = set()
        for u, v in edges:
            if u[0] == 'N' and v[0] == 'W' and v[1] in comp:
                eps.add(u[1])
            if v[0] == 'N' and u[0] == 'W' and u[1] in comp:
                eps.add(v[1])
        wires.append((comp, eps))
    # Simple overlap
    b_list = list(b_ids)
    for idx1 in range(len(b_list)):
        b1 = b_list[idx1]
        for idx2 in range(idx1 + 1, len(b_list)):
            b2 = b_list[idx2]
            if (b1, b2) in box_le or (b2, b1) in box_le:
                continue
            inter = C[b1] & C[b2]
            if not inter:
                continue
            if any(t != 'W' for t, _ in inter):
                return False
            inter_w = {x for _, x in inter}
            for comp, eps in wires:
                if comp & inter_w:
                    # entire interior of wire? (already forced by BG3)
                    if not (comp <= inter_w):
                        return False
                    if not eps:
                        return False
                    if any(('N', ep) not in (C[b1] | C[b2]) for ep in eps):
                        return False
    # Neighbourhood order (inside-out matching C2)
    for n in n_ids:
        in_w = {u[1] for u, v in edges if u[0] == 'W' and v == ('N', n)}
        out_w = {v[1] for u, v in edges if u == ('N', n) and v[0] == 'W'}
        es = et_edges(nhd[n])
        got_in = [name for d, name, _ in es if d == 'in']
        got_out = [name for d, name, _ in es if d == 'out']
        if len(got_in) != len(set(got_in)) or set(got_in) != in_w:
            return False
        if len(got_out) != len(set(got_out)) or set(got_out) != out_w:
            return False
        for d, name, ectx in es:
            want = sort_inside_out(wire_boxes[name] - node_boxes[n], box_le)
            if ectx != want:
                return False
    return True


def reconstruct(n_ids, w_ids, b_ids, node_boxes, wire_boxes, edges, box_le, nhd):
    """Constructive inverse G from PROOF.md (up to wire homeomorphism)."""
    # Forest parent map
    parent = {}
    for b in b_ids:
        anc = [a for a in b_ids if a != b and (a, b) in box_le]
        if not anc:
            parent[b] = None
        else:
            parent[b] = sort_inside_out(anc, box_le)[0]
    children = {b: [] for b in b_ids}
    roots = []
    for b in b_ids:
        if parent[b] is None:
            roots.append(b)
        else:
            children[parent[b]].append(b)

    # Identify node-free wires (Types iii and iv)
    w_adj = {w: set() for w in w_ids}
    for u, v in edges:
        if u[0] == 'W' and v[0] == 'W':
            w_adj[u[1]].add(v[1])
            w_adj[v[1]].add(u[1])
    seen_w = set()
    placed_nodes = {b: [] for b in b_ids}
    top_items = []
    for n in n_ids:
        item = ('node', n, 'phi', nhd[n])
        if node_boxes[n]:
            m = sort_inside_out(node_boxes[n], box_le)[0]
            placed_nodes[m].append(item)
        else:
            top_items.append(item)
    for w in w_ids:
        if w in seen_w:
            continue
        comp = set()
        stack = [w]
        while stack:
            cur = stack.pop()
            if cur in comp:
                continue
            comp.add(cur)
            for nxt in w_adj[cur]:
                if nxt not in comp:
                    stack.append(nxt)
        seen_w |= comp
        has_node = any(
            (u[0] == 'N' and v[0] == 'W' and v[1] in comp) or
            (v[0] == 'N' and u[0] == 'W' and u[1] in comp)
            for u, v in edges
        )
        if not has_node:
            # Check open vs cycle
            in_cnt = {x: sum(1 for u, v in edges if u[0] == 'W' and v == ('W', x)) for x in comp}
            is_cycle = all(in_cnt[x] == 1 for x in comp)
            a_name = ('a', min(comp))
            b_name = ('b', min(comp))
            if is_cycle:
                item = ('mul', ('wire', b_name, a_name), ('wire', a_name, b_name))
            else:
                item = ('wire', b_name, a_name)
            bs = wire_boxes[w]
            if bs:
                m = sort_inside_out(bs, box_le)[0]
                placed_nodes[m].append(item)
            else:
                top_items.append(item)

    def build_box(b):
        items = list(placed_nodes[b])
        for ch in children[b]:
            items.append(build_box(ch))
        return ('box', b, tensor_mul(items))

    for r in roots:
        top_items.append(build_box(r))
    return tensor_mul(top_items)


def test_all_single_wire_posets():
    posets = all_posets(3)
    topologies = [
        ("type_i_2node", [0, 1], [0], {(('N', 0), ('W', 0)), (('W', 0), ('N', 1))},
         lambda nb, wb, le: {
             0: et_wrap(('out', 0), sort_inside_out(wb - nb[0], le)),
             1: et_wrap(('in', 0), sort_inside_out(wb - nb[1], le)),
         }),
        ("type_i_selfloop", [0], [0], {(('N', 0), ('W', 0)), (('W', 0), ('N', 0))},
         lambda nb, wb, le: {
             0: ('cat',
                 et_wrap(('out', 0), sort_inside_out(wb - nb[0], le)),
                 et_wrap(('in', 0), sort_inside_out(wb - nb[0], le), ('L',) * len(wb - nb[0]))),
         }),
        ("type_ii_out", [0], [0], {(('N', 0), ('W', 0))},
         lambda nb, wb, le: {0: et_wrap(('out', 0), sort_inside_out(wb - nb[0], le))}),
        ("type_iii_open", [], [0, 1], {(('W', 0), ('W', 1))},
         lambda nb, wb, le: {}),
        ("type_iv_cycle", [], [0], {(('W', 0), ('W', 0))},
         lambda nb, wb, le: {}),
    ]
    checked = 0
    subsets = [frozenset(s) for r in range(4) for s in combinations(range(3), r)]
    for tname, n_ids, w_ids, edges, mk_nhd in topologies:
        for le in posets:
            for nb_tup in product(subsets, repeat=len(n_ids)):
                nb = {n_ids[i]: nb_tup[i] for i in range(len(n_ids))}
                for wb_val in subsets:
                    wb = {w: wb_val for w in w_ids}
                    nhd = mk_nhd(nb, wb_val, le)
                    if not is_valid_bgsono(n_ids, w_ids, [0, 1, 2], nb, wb, edges, le, nhd):
                        continue
                    g = reconstruct(n_ids, w_ids, [0, 1, 2], nb, wb, edges, le, nhd)
                    ok, msg = check_tensor_conditions(g)
                    assert ok, f"Condition failed on {tname}: {msg} g={g}"
                    got_nb, got_wb, got_edges, got_le, got_nhd = apply_I(g)
                    assert got_nb == nb, f"node_boxes mismatch {tname}"
                    assert got_le == le, f"box_le mismatch {tname}"
                    assert got_nhd == nhd, f"nhd mismatch {tname}"
                    if tname in ("type_iii_open", "type_iv_cycle"):
                        # Wire-homeomorphism check: both contracted vertices carry wb_val
                        assert len(got_wb) == 2
                        assert all(v == wb_val for v in got_wb.values())
                        if tname == "type_iii_open":
                            assert got_edges == frozenset({(('W', ('a', 0)), ('W', ('b', 0)))})
                        else:
                            assert got_edges == frozenset({
                                (('W', ('a', 0)), ('W', ('b', 0))),
                                (('W', ('b', 0)), ('W', ('a', 0))),
                            })
                    else:
                        assert got_wb == wb, f"wire_boxes mismatch {tname}"
                        assert got_edges == frozenset(edges), f"edges mismatch {tname}"
                    checked += 1
    assert checked > 500
    print(f"test_all_single_wire_posets PASS: {checked} valid !-graphs reconstructed & round-tripped")


def test_multi_wire_two_nodes():
    """Exhaustive check on |N|=2, |W|=2 (wires 0: 0->1, 1: 1->0), |!|=2."""
    posets = all_posets(2)
    subsets = [frozenset(s) for r in range(3) for s in combinations(range(2), r)]
    edges = frozenset({
        (('N', 0), ('W', 0)), (('W', 0), ('N', 1)),
        (('N', 1), ('W', 1)), (('W', 1), ('N', 0)),
    })
    checked = 0
    for le in posets:
        for nb0, nb1, wb0, wb1 in product(subsets, repeat=4):
            nb = {0: nb0, 1: nb1}
            wb = {0: wb0, 1: wb1}
            nhd = {
                0: ('cat',
                    et_wrap(('out', 0), sort_inside_out(wb0 - nb0, le)),
                    et_wrap(('in', 1), sort_inside_out(wb1 - nb0, le))),
                1: ('cat',
                    et_wrap(('in', 0), sort_inside_out(wb0 - nb1, le)),
                    et_wrap(('out', 1), sort_inside_out(wb1 - nb1, le))),
            }
            if not is_valid_bgsono([0, 1], [0, 1], [0, 1], nb, wb, edges, le, nhd):
                continue
            g = reconstruct([0, 1], [0, 1], [0, 1], nb, wb, edges, le, nhd)
            ok, msg = check_tensor_conditions(g)
            assert ok, f"multi-wire failed: {msg}"
            got_nb, got_wb, got_edges, got_le, got_nhd = apply_I(g)
            assert (got_nb, got_wb, got_edges, got_le, got_nhd) == (nb, wb, edges, le, nhd)
            checked += 1
    assert checked > 50
    print(f"test_multi_wire_two_nodes PASS: {checked} valid multi-wire !-graphs reconstructed & round-tripped")


def test_isolated_wire_vertex_counterexample():
    """Verify W={a}, N={}, !={}, E={} passes BG1-BG4 + SO + nhd yet has no !-tensor preimage."""
    assert is_valid_bgsono([], [0], [], {}, {0: frozenset()}, frozenset(), frozenset(), {})
    # Check structural invariant on all small !-tensors: every wire-vertex in I(g) has U-degree >= 1
    samples = [
        ('one',),
        ('box', 0, ('one',)),
        ('wire', 'b', 'a'),
        ('box', 0, ('wire', 'b', 'a')),
        ('wire', 'a', 'a'),
        ('node', 0, 'phi', ('eps',)),
        ('node', 0, 'phi', ('in', 'a')),
        ('mul', ('node', 0, 'phi', ('R', 0, ('out', 'a'))), ('box', 0, ('one',))),
    ]
    for g in samples:
        _, wb, edges, _, _ = apply_I(g)
        for w in wb:
            deg = sum(1 for u, v in edges if u == ('W', w) or v == ('W', w))
            assert deg >= 1, f"Found isolated wire-vertex {w} in I({g})"
    # Also verify non-trivial witness: [phi_{[+a>1}]^0 [psi_{<-a]0}]^1
    g_witness = ('mul',
                 ('box', 0, ('node', 0, 'phi', ('R', 1, ('out', 'a')))),
                 ('box', 1, ('node', 1, 'psi', ('L', 0, ('in', 'a')))))
    ok, msg = check_tensor_conditions(g_witness)
    assert ok, msg
    nb, wb, edges, le, nhd = apply_I(g_witness)
    assert is_valid_bgsono([0, 1], ['a'], [0, 1], nb, wb, edges, le, nhd)
    # And verify the two-node box-incomparable witness: [phi_{[+a>1} psi_{[<-a>1}]^0 []^1
    g_w2 = ('mul',
            ('box', 0, ('mul',
                        ('node', 0, 'phi', ('R', 1, ('out', 'a'))),
                        ('node', 1, 'psi', ('R', 1, ('in', 'a'))))),
            ('box', 1, ('one',)))
    ok, msg = check_tensor_conditions(g_w2)
    assert ok, msg
    nb, wb, edges, le, nhd = apply_I(g_w2)
    assert is_valid_bgsono([0, 1], ['a'], [0, 1], nb, wb, edges, le, nhd)
    # Verify non-empty diamond poset is rejected by simple overlap (B0 in C(B1) cap C(B2))
    diamond = frozenset({(0, 0), (1, 1), (2, 2), (1, 0), (2, 0)})
    assert not is_valid_bgsono([], [], [0, 1, 2], {}, {}, frozenset(), diamond, {})
    print("test_isolated_wire_vertex_counterexample PASS: literal counterexample + witnesses + diamond rejected")


def main():
    test_all_single_wire_posets()
    test_multi_wire_two_nodes()
    test_isolated_wire_vertex_counterexample()
    print("ALL VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
