"""Pure-integer AST-audited verifier for SCG-SS on bounded-treewidth multigraphs.

Checks:
  1. AST audit: imports == {'ast'}, zero floats, Add/Sub/Mult only in
     BinOp/AugAssign, no bitwise Invert, no float/complex/eval/exec/pow/divmod
     names.
  2. Tree-decomposition axioms, contraction TD validity (Lemma 1(3)), edge bound
     |E_s(H)| <= k * (n_H - 1), and nice-TD invariants (including non-trivial
     Join nodes).
  3. Direct brute-force audit of the DP state P_t[pi](x) at EVERY node of the
     nice tree decomposition on representative multigraphs with Join nodes,
     parallel edges, and bridges.
  4. Exact comparison of DP + deletion-contraction SCG-SS values kappa_e(G) and
     term-by-term q_s(e) = c_s(G/e) - c_s(G\\e) against brute-force enumeration:
       - All 43 connected labeled simple graphs on n = 2, 3, 4.
       - All connected loopless multigraphs on n = 2 (M <= 6) and n = 3 (M <= 5),
         plus self-loop variants (L = 1, 2).
       - Structured tw = 2 multigraphs with Join nodes, parallel edges, loops,
         bridges (Prop 5.7), pseudo-trees (Prop 5.2), and Example 5.8 / Fig. 1
         of arXiv:0906.3643v1.
  5. Larger tw = 2 multigraphs (exact efficiency sum kappa_e = M!, symmetry,
     self-loops, bridge identity).
"""

import ast


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast"}
    found_imports = set()
    allowed_ops = (ast.Add, ast.Sub, ast.Mult)
    banned_names = {"float", "complex", "eval", "exec", "__import__", "pow", "divmod"}
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                found_imports.add(node.module)
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                raise AssertionError("float constant forbidden: " + repr(node.value))
            if tname == "complex":
                raise AssertionError("complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_ops):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_ops):
                raise AssertionError("forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("bitwise Invert forbidden")
    if found_imports != allowed_imports:
        raise AssertionError("unexpected imports: " + repr(found_imports))
    print("AST_AUDIT_OK nodes=" + str(count))


# ---------------------------------------------------------------------------
# Basic pure-integer helpers (no /, //, %, **, <<, >>)
# ---------------------------------------------------------------------------

def fact_table(m):
    res = [1]
    i = 1
    while i <= m:
        res.append(res[-1] * i)
        i += 1
    return res


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    if len(out) == 0:
        return [0]
    return out


def poly_add(a, b):
    la = len(a)
    lb = len(b)
    n = la if la >= lb else lb
    out = [0] * n
    i = 0
    while i < n:
        va = a[i] if i < la else 0
        vb = b[i] if i < lb else 0
        out[i] = va + vb
        i += 1
    return poly_trim(out)


def poly_mul(a, b):
    if (len(a) == 1 and a[0] == 0) or (len(b) == 1 and b[0] == 0):
        return [0]
    la = len(a)
    lb = len(b)
    out = [0] * (la + lb - 1)
    i = 0
    while i < la:
        ai = a[i]
        if ai != 0:
            j = 0
            while j < lb:
                bj = b[j]
                if bj != 0:
                    out[i + j] += ai * bj
                j += 1
        i += 1
    return poly_trim(out)


def poly_one_plus_x_pow(exp):
    p = [1]
    i = 0
    while i < exp:
        p = poly_mul(p, [1, 1])
        i += 1
    return p


def poly_one_plus_x_pow_minus_one(exp):
    p = poly_one_plus_x_pow(exp)
    p[0] = p[0] - 1
    return poly_trim(p)


def poly_coeff(p, s):
    if 0 <= s < len(p):
        return p[s]
    return 0


def norm_edge(u, v):
    if u <= v:
        return (u, v)
    return (v, u)


# ---------------------------------------------------------------------------
# Multigraph representation: (n, edges) where vertices are 0..n-1 and
# edges is a list of (u, v) pairs with u <= v (u == v for self-loops).
# ---------------------------------------------------------------------------

def is_connected(n, edges):
    if n <= 1:
        return True
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].append(v)
            adj[v].append(u)
    seen = [False] * n
    seen[0] = True
    stack = [0]
    count = 1
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if not seen[nxt]:
                seen[nxt] = True
                count += 1
                stack.append(nxt)
    return count == n


def connected_components_map(verts, edges):
    """Return canonical partition (tuple of sorted tuples) of verts."""
    adj = {}
    for v in verts:
        adj[v] = []
    for u, v in edges:
        if u != v:
            adj[u].append(v)
            adj[v].append(u)
    seen = set()
    comps = []
    for v in sorted(verts):
        if v not in seen:
            seen.add(v)
            stack = [v]
            comp = [v]
            while stack:
                cur = stack.pop()
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        comp.append(nxt)
                        stack.append(nxt)
            comps.append(tuple(sorted(comp)))
    return tuple(sorted(comps))


def split_loops_and_bundles(edges):
    loops = 0
    bundle_map = {}
    for u, v in edges:
        if u == v:
            loops += 1
        else:
            e = norm_edge(u, v)
            if e in bundle_map:
                bundle_map[e] += 1
            else:
                bundle_map[e] = 1
    return loops, bundle_map


def delete_edge(n, edges, idx):
    return n, edges[:idx] + edges[idx + 1:]


def contract_edge(n, edges, idx):
    u, v = edges[idx]
    assert u != v
    if u > v:
        u, v = v, u
    # Merge v into u; relabel vertices > v down by 1.
    relabel = {}
    for x in range(n):
        if x < v:
            relabel[x] = x
        elif x == v:
            relabel[x] = u
        else:
            relabel[x] = x - 1
    new_edges = []
    i = 0
    while i < len(edges):
        if i != idx:
            a, b = edges[i]
            new_edges.append(norm_edge(relabel[a], relabel[b]))
        i += 1
    return n - 1, new_edges, relabel


# ---------------------------------------------------------------------------
# Set partitions over a bag
# ---------------------------------------------------------------------------

def canonical_part(blocks):
    cleaned = []
    for b in blocks:
        if b:
            cleaned.append(tuple(sorted(b)))
    cleaned.sort()
    return tuple(cleaned)


def part_merge(pi, u, v):
    bu = -1
    bv = -1
    i = 0
    while i < len(pi):
        if u in pi[i]:
            bu = i
        if v in pi[i]:
            bv = i
        i += 1
    assert bu >= 0 and bv >= 0
    if bu == bv:
        return pi
    new_blocks = []
    merged = list(pi[bu]) + list(pi[bv])
    i = 0
    while i < len(pi):
        if i != bu and i != bv:
            new_blocks.append(pi[i])
        i += 1
    new_blocks.append(tuple(sorted(merged)))
    return canonical_part(new_blocks)


def part_join(pi1, pi2):
    blocks = []
    for b in pi1:
        blocks.append(set(b))
    for b in pi2:
        bs = set(b)
        merged = set(bs)
        keep = []
        for cur in blocks:
            if cur.intersection(merged):
                merged = merged.union(cur)
            else:
                keep.append(cur)
        keep.append(merged)
        blocks = keep
    return canonical_part([tuple(sorted(b)) for b in blocks])


def part_forget(pi, v):
    """Return None if {v} is a singleton block, else restriction removing v."""
    new_blocks = []
    found = False
    for b in pi:
        if v in b:
            found = True
            if len(b) == 1:
                return None
            rem = [x for x in b if x != v]
            new_blocks.append(tuple(rem))
        else:
            new_blocks.append(b)
    assert found
    return canonical_part(new_blocks)


def part_introduce(pi, v):
    blocks = list(pi)
    blocks.append((v,))
    return canonical_part(blocks)


# ---------------------------------------------------------------------------
# Tree decomposition construction (exact for small/structured graphs),
# contraction preservation, validation, and nice-TD builder.
# ---------------------------------------------------------------------------

def validate_td(n, edges, bags, tree_edges, k_bound):
    num_t = len(bags)
    assert num_t >= 1
    # Check tree structure (connected and |tree_edges| == num_t - 1)
    assert len(tree_edges) == num_t - 1
    adj = [[] for _ in range(num_t)]
    for a, b in tree_edges:
        assert 0 <= a < num_t and 0 <= b < num_t and a != b
        adj[a].append(b)
        adj[b].append(a)
    seen = [False] * num_t
    seen[0] = True
    stack = [0]
    cnt = 1
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if not seen[nxt]:
                seen[nxt] = True
                cnt += 1
                stack.append(nxt)
    assert cnt == num_t
    # Width bound
    max_w = 0
    for bag in bags:
        w = len(bag) - 1
        if w > max_w:
            max_w = w
        for x in bag:
            assert 0 <= x < n
    assert max_w <= k_bound
    # Axiom 1: cover all vertices
    all_v = set()
    for bag in bags:
        all_v = all_v.union(set(bag))
    assert all_v == set(range(n))
    # Axiom 2: cover all edges
    for u, v in edges:
        found = False
        for bag in bags:
            if u in bag and v in bag:
                found = True
                break
        assert found
    # Axiom 3: running intersection
    for x in range(n):
        nodes_x = [i for i in range(num_t) if x in bags[i]]
        nodes_x_set = set(nodes_x)
        s0 = nodes_x[0]
        vis = {s0}
        stk = [s0]
        while stk:
            cur = stk.pop()
            for nxt in adj[cur]:
                if nxt in nodes_x_set and nxt not in vis:
                    vis.add(nxt)
                    stk.append(nxt)
        assert vis == nodes_x_set
    return max_w


def contract_td(bags, tree_edges, relabel):
    new_bags = []
    for bag in bags:
        nb = frozenset(relabel[x] for x in bag)
        new_bags.append(nb)
    return new_bags, list(tree_edges)


def bag_td_trivial(n):
    """Exact single-bag TD of width n - 1 (used for n <= 4)."""
    return [frozenset(range(n))], []


def build_nice_td(n, bundle_map, raw_bags, raw_tree_edges):
    """Convert any valid TD of (V, E_s) into a nice TD with singleton root
    and Introduce-edge-bundle nodes.

    Node tuple format: dict with keys:
      'kind': 'leaf' | 'intro_v' | 'forget_v' | 'join' | 'intro_e'
      'bag': frozenset of vertices
      'children': list of child node IDs
      'v': vertex (for intro_v / forget_v)
      'bundle': (u, v, mult) (for intro_e)
    """
    num_raw = len(raw_bags)
    adj = [[] for _ in range(num_raw)]
    for a, b in raw_tree_edges:
        adj[a].append(b)
        adj[b].append(a)

    # Root at node 0 and orient into a rooted tree.
    children_raw = [[] for _ in range(num_raw)]
    visited = [False] * num_raw
    visited[0] = True
    stack = [0]
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if not visited[nxt]:
                visited[nxt] = True
                children_raw[cur].append(nxt)
                stack.append(nxt)

    # Assign each simple edge bundle uniquely to one raw bag containing {u, v}.
    assigned = [[] for _ in range(num_raw)]
    for e in sorted(bundle_map.keys()):
        u, v = e
        mu = bundle_map[e]
        placed = False
        idx = 0
        while idx < num_raw:
            if u in raw_bags[idx] and v in raw_bags[idx]:
                assigned[idx].append((u, v, mu))
                placed = True
                break
            idx += 1
        assert placed

    nodes = []

    def add_node(kind, bag, children, v=None, bundle=None):
        nid = len(nodes)
        nodes.append({
            "kind": kind,
            "bag": frozenset(bag),
            "children": list(children),
            "v": v,
            "bundle": bundle,
        })
        return nid

    def make_chain(child_id, from_bag, to_bag):
        """Build Forget then Introduce-vertex chain from from_bag to to_bag."""
        cur_id = child_id
        cur_bag = set(from_bag)
        to_set = set(to_bag)
        for v in sorted(cur_bag - to_set):
            cur_bag.remove(v)
            cur_id = add_node("forget_v", cur_bag, [cur_id], v=v)
        for v in sorted(to_set - cur_bag):
            cur_bag.add(v)
            cur_id = add_node("intro_v", cur_bag, [cur_id], v=v)
        return cur_id

    def build_subtree(r):
        rbag = raw_bags[r]
        ch = children_raw[r]
        if not ch:
            # Start from empty leaf, introduce all vertices of rbag.
            cur_id = add_node("leaf", frozenset(), [])
            cur_id = make_chain(cur_id, frozenset(), rbag)
        elif len(ch) == 1:
            sub_id = build_subtree(ch[0])
            cur_id = make_chain(sub_id, raw_bags[ch[0]], rbag)
        else:
            # Binarize via Join nodes on rbag.
            sub_ids = []
            for c in ch:
                cid = build_subtree(c)
                cid = make_chain(cid, raw_bags[c], rbag)
                sub_ids.append(cid)
            cur_id = sub_ids[0]
            i = 1
            while i < len(sub_ids):
                cur_id = add_node("join", rbag, [cur_id, sub_ids[i]])
                i += 1
        # Attach assigned edge-bundles right above cur_id (bag is still rbag).
        for b in assigned[r]:
            cur_id = add_node("intro_e", rbag, [cur_id], bundle=b)
        return cur_id

    root_id = build_subtree(0)
    # Reduce root bag to a singleton {v*}.
    rbag = nodes[root_id]["bag"]
    assert len(rbag) >= 1
    rlist = sorted(rbag)
    v_star = rlist[0]
    root_id = make_chain(root_id, rbag, frozenset([v_star]))
    return nodes, root_id


def validate_nice_td(n, bundle_map, nodes, root_id, k_bound):
    assert len(nodes[root_id]["bag"]) == 1
    # Check reachable from root, tree property, node rules, unique bundles.
    seen_bundles = {}
    seen_nodes = set()
    v_sets = {}
    e_sets = {}
    join_count = 0
    forget_count = 0
    max_bag = 0

    def dfs(nid):
        nonlocal join_count, forget_count, max_bag
        assert nid not in seen_nodes
        seen_nodes.add(nid)
        nd = nodes[nid]
        bag = nd["bag"]
        if len(bag) > max_bag:
            max_bag = len(bag)
        kind = nd["kind"]
        ch = nd["children"]
        if kind == "leaf":
            assert len(ch) == 0 and len(bag) == 0
            v_sets[nid] = set()
            e_sets[nid] = set()
        elif kind == "intro_v":
            assert len(ch) == 1
            c = ch[0]
            dfs(c)
            v = nd["v"]
            assert v not in nodes[c]["bag"]
            assert bag == nodes[c]["bag"].union({v})
            assert v not in v_sets[c]
            v_sets[nid] = v_sets[c].union({v})
            e_sets[nid] = set(e_sets[c])
        elif kind == "forget_v":
            forget_count += 1
            assert len(ch) == 1
            c = ch[0]
            dfs(c)
            v = nd["v"]
            assert v in nodes[c]["bag"]
            assert bag == (nodes[c]["bag"] - {v})
            v_sets[nid] = set(v_sets[c])
            e_sets[nid] = set(e_sets[c])
        elif kind == "intro_e":
            assert len(ch) == 1
            c = ch[0]
            dfs(c)
            assert bag == nodes[c]["bag"]
            u, v, mu = nd["bundle"]
            assert u != v and u in bag and v in bag and mu >= 1
            e = norm_edge(u, v)
            assert e not in seen_bundles
            seen_bundles[e] = mu
            v_sets[nid] = set(v_sets[c])
            e_sets[nid] = e_sets[c].union({e})
        elif kind == "join":
            join_count += 1
            assert len(ch) == 2
            c1, c2 = ch[0], ch[1]
            dfs(c1)
            dfs(c2)
            assert bag == nodes[c1]["bag"] and bag == nodes[c2]["bag"]
            assert v_sets[c1].intersection(v_sets[c2]) == set(bag)
            assert not e_sets[c1].intersection(e_sets[c2])
            v_sets[nid] = v_sets[c1].union(v_sets[c2])
            e_sets[nid] = e_sets[c1].union(e_sets[c2])
        else:
            raise AssertionError("unknown kind: " + kind)

    dfs(root_id)
    assert max_bag - 1 <= k_bound
    assert v_sets[root_id] == set(range(n))
    assert seen_bundles == bundle_map
    # Verify edge bound |E_s| <= k * (n - 1)
    assert len(bundle_map) <= k_bound * (n - 1)
    return join_count, forget_count, v_sets, e_sets


# ---------------------------------------------------------------------------
# DP algorithm (Theorem 1) + deletion-contraction SCG-SS (Theorem 2)
# ---------------------------------------------------------------------------

def run_dp_all_tables(nodes, root_id):
    tables = {}

    def solve(nid):
        nd = nodes[nid]
        kind = nd["kind"]
        bag = nd["bag"]
        ch = nd["children"]
        tbl = {}
        if kind == "leaf":
            tbl[()] = [1]
        elif kind == "intro_v":
            c_tbl = solve(ch[0])
            v = nd["v"]
            for pi, poly in c_tbl.items():
                tbl[part_introduce(pi, v)] = list(poly)
        elif kind == "intro_e":
            c_tbl = solve(ch[0])
            u, v, mu = nd["bundle"]
            factor = poly_one_plus_x_pow_minus_one(mu)
            for pi, poly in c_tbl.items():
                if pi in tbl:
                    tbl[pi] = poly_add(tbl[pi], poly)
                else:
                    tbl[pi] = list(poly)
                merged = part_merge(pi, u, v)
                prod = poly_mul(poly, factor)
                if merged in tbl:
                    tbl[merged] = poly_add(tbl[merged], prod)
                else:
                    tbl[merged] = prod
        elif kind == "forget_v":
            c_tbl = solve(ch[0])
            v = nd["v"]
            for pi, poly in c_tbl.items():
                res = part_forget(pi, v)
                if res is not None:
                    if res in tbl:
                        tbl[res] = poly_add(tbl[res], poly)
                    else:
                        tbl[res] = list(poly)
        elif kind == "join":
            t1 = solve(ch[0])
            t2 = solve(ch[1])
            for pi1, p1 in t1.items():
                for pi2, p2 in t2.items():
                    j = part_join(pi1, pi2)
                    prod = poly_mul(p1, p2)
                    if j in tbl:
                        tbl[j] = poly_add(tbl[j], prod)
                    else:
                        tbl[j] = prod
        else:
            raise AssertionError("bad node kind")
        # Trim and drop zero entries for canonical storage.
        clean = {}
        for pi, poly in tbl.items():
            tp = poly_trim(poly)
            if not (len(tp) == 1 and tp[0] == 0):
                clean[pi] = tp
        tables[nid] = clean
        return clean

    solve(root_id)
    v_star = sorted(nodes[root_id]["bag"])[0]
    root_part = ((v_star,),)
    return tables, tables[root_id].get(root_part, [0])


def dp_connected_poly(n, edges, raw_bags, raw_tree_edges, k_bound):
    """Compute C(G; x) for any multigraph G with given TD of width <= k_bound."""
    if n == 0:
        return [0]
    loops, bundle_map = split_loops_and_bundles(edges)
    if n == 1:
        return poly_one_plus_x_pow(loops)
    if not is_connected(n, edges):
        return [0]
    validate_td(n, list(bundle_map.keys()), raw_bags, raw_tree_edges, k_bound)
    nodes, root_id = build_nice_td(n, bundle_map, raw_bags, raw_tree_edges)
    validate_nice_td(n, bundle_map, nodes, root_id, k_bound)
    _, loopless_poly = run_dp_all_tables(nodes, root_id)
    return poly_mul(loopless_poly, poly_one_plus_x_pow(loops))


def dp_scg_ss(n, edges, raw_bags, raw_tree_edges, k_bound):
    """Compute exact integer kappa_e(G) for every edge e in edges, plus q_vecs."""
    m = len(edges)
    if n <= 1 or not is_connected(n, edges):
        return [0] * m, {}
    facts = fact_table(m)
    kappas = [0] * m
    q_vecs = {}
    # Cache by canonical undirected endpoint pair (u, v) for parallel copies.
    pair_cache = {}
    i = 0
    while i < m:
        u, v = edges[i]
        if u == v:
            kappas[i] = 0
            q_vecs[i] = [0] * m
        else:
            key = norm_edge(u, v)
            if key not in pair_cache:
                nd, ed = delete_edge(n, edges, i)
                nc, ec, relabel = contract_edge(n, edges, i)
                cbags, ctree = contract_td(raw_bags, raw_tree_edges, relabel)
                p_del = dp_connected_poly(nd, ed, raw_bags, raw_tree_edges, k_bound)
                p_con = dp_connected_poly(nc, ec, cbags, ctree, k_bound)
                qv = []
                kap = 0
                s = 0
                while s < m:
                    qs = poly_coeff(p_con, s) - poly_coeff(p_del, s)
                    assert qs >= 0
                    qv.append(qs)
                    kap += facts[s] * facts[m - 1 - s] * qs
                    s += 1
                pair_cache[key] = (kap, qv)
            kap, qv = pair_cache[key]
            kappas[i] = kap
            q_vecs[i] = list(qv)
        i += 1
    return kappas, q_vecs


# ---------------------------------------------------------------------------
# Brute-force reference (direct SCG definition, zero bitwise ops)
# ---------------------------------------------------------------------------

def brute_connected_poly(n, edges):
    m = len(edges)
    poly = [0] * (m + 1)
    chosen = []

    def rec(idx):
        if idx == m:
            if is_connected(n, chosen):
                poly[len(chosen)] += 1
            return
        rec(idx + 1)
        chosen.append(edges[idx])
        rec(idx + 1)
        chosen.pop()

    rec(0)
    return poly_trim(poly)


def brute_scg_ss(n, edges):
    """Direct brute-force Shapley-Shubik values kappa_e and q_s(e)."""
    m = len(edges)
    facts = fact_table(m)
    kappas = [0] * m
    q_vecs = {}
    i = 0
    while i < m:
        q_vecs[i] = [0] * m
        i += 1
    chosen = [False] * m

    def rec(idx, cur_size):
        if idx == m:
            sub = [edges[j] for j in range(m) if chosen[j]]
            v_s = 1 if is_connected(n, sub) else 0
            if v_s == 1:
                j = 0
                while j < m:
                    if chosen[j]:
                        sub_wo = [edges[t] for t in range(m) if chosen[t] and t != j]
                        if not is_connected(n, sub_wo):
                            kappas[j] += facts[cur_size - 1] * facts[m - cur_size]
                            q_vecs[j][cur_size - 1] += 1
                    j += 1
            return
        chosen[idx] = False
        rec(idx + 1, cur_size)
        chosen[idx] = True
        rec(idx + 1, cur_size + 1)
        chosen[idx] = False

    rec(0, 0)
    return kappas, q_vecs


def brute_audit_dp_nodes(n, edges, raw_bags, raw_tree_edges, k_bound):
    """Verify P_t[pi](x) against brute force over ALL 2^{|E_t|} subsets at EVERY node."""
    loops, bundle_map = split_loops_and_bundles(edges)
    assert loops == 0
    validate_td(n, list(bundle_map.keys()), raw_bags, raw_tree_edges, k_bound)
    nodes, root_id = build_nice_td(n, bundle_map, raw_bags, raw_tree_edges)
    join_cnt, forget_cnt, v_sets, e_sets = validate_nice_td(
        n, bundle_map, nodes, root_id, k_bound
    )
    tables, root_poly = run_dp_all_tables(nodes, root_id)

    for nid in range(len(nodes)):
        bag = sorted(nodes[nid]["bag"])
        bag_set = set(bag)
        vt = sorted(v_sets[nid])
        et_keys = sorted(e_sets[nid])
        # Expand bundles in E_t to individual parallel edges.
        et_edges = []
        for e in et_keys:
            mu = bundle_map[e]
            j = 0
            while j < mu:
                et_edges.append(e)
                j += 1
        bf = {}
        chosen = []

        def rec(idx):
            if idx == len(et_edges):
                comps = connected_components_map(vt, chosen)
                # Check (I2): every component intersects bag.
                ok = True
                for comp in comps:
                    hit = False
                    for x in comp:
                        if x in bag_set:
                            hit = True
                            break
                    if not hit:
                        ok = False
                        break
                if ok:
                    pi = canonical_part([
                        tuple(x for x in comp if x in bag_set) for comp in comps
                    ])
                    sz = len(chosen)
                    if pi not in bf:
                        bf[pi] = {}
                    bf[pi][sz] = bf[pi].get(sz, 0) + 1
                return
            rec(idx + 1)
            chosen.append(et_edges[idx])
            rec(idx + 1)
            chosen.pop()

        rec(0)
        bf_poly = {}
        for pi, d in bf.items():
            max_d = max(d.keys())
            arr = [0] * (max_d + 1)
            for sz, cnt in d.items():
                arr[sz] = cnt
            bf_poly[pi] = poly_trim(arr)
        assert tables[nid] == bf_poly, (
            "DP table mismatch at node " + str(nid) + " kind=" + nodes[nid]["kind"]
        )
    assert root_poly == brute_connected_poly(n, edges)
    return len(nodes), join_cnt, forget_cnt


# ---------------------------------------------------------------------------
# Graph generators (no bitwise ops)
# ---------------------------------------------------------------------------

def all_labeled_connected_simple(n):
    pairs = []
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            pairs.append((i, j))
            j += 1
        i += 1
    out = []
    chosen = []

    def rec(idx):
        if idx == len(pairs):
            if is_connected(n, chosen):
                out.append(list(chosen))
            return
        rec(idx + 1)
        chosen.append(pairs[idx])
        rec(idx + 1)
        chosen.pop()

    rec(0)
    return out


def all_loopless_multigraphs(n, max_m):
    pairs = []
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            pairs.append((i, j))
            j += 1
        i += 1
    out = []
    mults = [0] * len(pairs)

    def rec(idx, used):
        if idx == len(pairs):
            if used == 0:
                return
            edges = []
            p = 0
            while p < len(pairs):
                c = 0
                while c < mults[p]:
                    edges.append(pairs[p])
                    c += 1
                p += 1
            if is_connected(n, edges):
                out.append(edges)
            return
        cap = max_m - used
        c = 0
        while c <= cap:
            mults[idx] = c
            rec(idx + 1, used + c)
            c += 1
        mults[idx] = 0

    rec(0, 0)
    return out


def check_graph_against_brute(n, edges, raw_bags, raw_tree_edges, k_bound):
    m = len(edges)
    facts = fact_table(m)
    dp_k, dp_q = dp_scg_ss(n, edges, raw_bags, raw_tree_edges, k_bound)
    bf_k, bf_q = brute_scg_ss(n, edges)
    assert dp_k == bf_k, "kappa mismatch: " + repr((n, edges, dp_k, bf_k))
    assert dp_q == bf_q, "q_vec mismatch: " + repr((n, edges, dp_q, bf_q))
    # Exact efficiency: sum kappa_e = M!
    total = 0
    i = 0
    while i < m:
        total += dp_k[i]
        if edges[i][0] == edges[i][1]:
            assert dp_k[i] == 0
        i += 1
    assert total == facts[m]
    # Parallel-edge symmetry
    seen_pair = {}
    i = 0
    while i < m:
        e = norm_edge(edges[i][0], edges[i][1])
        if e in seen_pair:
            assert dp_k[i] == seen_pair[e]
        else:
            seen_pair[e] = dp_k[i]
        i += 1


def check_pseudotree_formula(n, mults):
    """Verify Prop 5.2 (PropSStree) closed form from arXiv:0906.3643v1."""
    assert len(mults) == n - 1
    edges = []
    i = 0
    while i < n - 1:
        c = 0
        while c < mults[i]:
            edges.append((i, i + 1))
            c += 1
        i += 1
    # Path TD of width 1
    bags = [frozenset([i, i + 1]) for i in range(n - 1)]
    tree_edges = [(i, i + 1) for i in range(n - 2)]
    m = len(edges)
    facts = fact_table(m)
    dp_k, _ = dp_scg_ss(n, edges, bags, tree_edges, 1)
    # Closed form for underlying edge i: prod_{j != i} ((1+x)^{s_j} - 1)
    pos = 0
    i = 0
    while i < n - 1:
        poly = [1]
        j = 0
        while j < n - 1:
            if j != i:
                poly = poly_mul(poly, poly_one_plus_x_pow_minus_one(mults[j]))
            j += 1
        # Note: in a permutation where i_k is pivotal, the r edges before i_k
        # contain no parallel copy of i (e_r choices, r! orders), and ALL
        # remaining (m - r - 1) edges (including the s_i - 1 other copies of i)
        # follow i_k in any (m - r - 1)! order. (Fixes a minor typo in v1
        # Prop 5.2 line 468, which wrote (s - r - s_i)! instead of (s - r - 1)!.)
        expected = 0
        r = n - 2
        while r <= m - mults[i]:
            expected += poly_coeff(poly, r) * facts[r] * facts[m - r - 1]
            r += 1
        c = 0
        while c < mults[i]:
            assert dp_k[pos + c] == expected
            c += 1
        pos += mults[i]
        i += 1


def check_bridge_formula(n_a, edges_a, bags_a, te_a, n_b, edges_b, bags_b, te_b, k_bound):
    """Verify Prop 5.7 (bridge SS formula) from arXiv:0906.3643v1."""
    # Glue vertex 0 of A to vertex 0 of B via bridge (0, n_a).
    edges = list(edges_a)
    for u, v in edges_b:
        edges.append((u + n_a, v + n_a))
    bridge_idx = len(edges)
    edges.append((0, n_a))
    bags = list(bags_a)
    offset = len(bags_a)
    for b in bags_b:
        bags.append(frozenset(x + n_a for x in b))
    te = list(te_a)
    for x, y in te_b:
        te.append((x + offset, y + offset))
    # Find bag in A containing 0 and bag in B containing 0.
    ba = [i for i in range(len(bags_a)) if 0 in bags_a[i]][0]
    bb = [i for i in range(len(bags_b)) if 0 in bags_b[i]][0] + offset
    b_idx = len(bags)
    bags.append(frozenset([0, n_a]))
    te.append((ba, b_idx))
    te.append((b_idx, bb))

    n_tot = n_a + n_b
    m_a = len(edges_a)
    m_b = len(edges_b)
    m_tot = len(edges)
    facts = fact_table(m_tot)

    pa = dp_connected_poly(n_a, edges_a, bags_a, te_a, k_bound)
    pb = dp_connected_poly(n_b, edges_b, bags_b, te_b, k_bound)
    expected = 0
    ia = n_a - 1
    while ia <= m_a:
        jb = n_b - 1
        while jb <= m_b:
            expected += (
                poly_coeff(pa, ia)
                * poly_coeff(pb, jb)
                * facts[ia + jb]
                * facts[m_a + m_b - ia - jb]
            )
            jb += 1
        ia += 1

    dp_k, _ = dp_scg_ss(n_tot, edges, bags, te, k_bound)
    assert dp_k[bridge_idx] == expected
    tot = 0
    for val in dp_k:
        tot += val
    assert tot == facts[m_tot]


def main():
    ast_audit(__file__)

    # 1. Direct DP-node invariant audit on graphs exercising all 5 node types
    #    (Leaf, intro_v, intro_e with mult >= 2, forget_v, join) and Root.
    node_audit_cases = [
        # Diamond K4 - e (tw = 2, central edge (0,1), triangles (0,1,2) and (0,1,3))
        (
            4,
            [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3)],
            [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3])],
            [(0, 1), (0, 2)],
            2,
            1,
        ),
        # Book B3: three triangles sharing (0, 1) (tw = 2, 2 joins)
        (
            5,
            [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)],
            [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3]), frozenset([0, 1, 4])],
            [(0, 1), (0, 2), (0, 3)],
            2,
            2,
        ),
        # K3 glued to C4 along (0, 1) (tw = 2, with join + mult >= 2)
        (
            5,
            [(0, 1), (0, 2), (1, 2), (0, 3), (3, 4), (1, 4), (3, 4)],
            [
                frozenset([0, 1]),
                frozenset([0, 1, 2]),
                frozenset([0, 1, 3]),
                frozenset([1, 3, 4]),
            ],
            [(0, 1), (0, 2), (2, 3)],
            2,
            1,
        ),
        # Bridge between two triangles (tw = 2, no parallel edge, 0 joins)
        (
            6,
            [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (4, 5), (3, 5)],
            [
                frozenset([0, 1, 2]),
                frozenset([0, 3]),
                frozenset([3, 4, 5]),
            ],
            [(0, 1), (1, 2)],
            2,
            0,
        ),
        # C4 with parallel edge (tw = 2)
        (
            4,
            [(0, 1), (0, 1), (1, 2), (2, 3), (0, 3), (0, 3)],
            [frozenset([0, 1, 2]), frozenset([0, 2, 3])],
            [(0, 1)],
            2,
            0,
        ),
    ]
    total_nodes_audited = 0
    total_joins_audited = 0
    for n, edges, bags, te, kb, min_joins in node_audit_cases:
        n_nodes, j_cnt, _ = brute_audit_dp_nodes(n, edges, bags, te, kb)
        assert j_cnt >= min_joins, "expected join node >= " + str(min_joins)
        total_nodes_audited += n_nodes
        total_joins_audited += j_cnt
    print(
        "DP_NODE_AUDIT_OK cases="
        + str(len(node_audit_cases))
        + " nodes="
        + str(total_nodes_audited)
        + " joins="
        + str(total_joins_audited)
    )

    # 2. Exhaustive all connected labeled simple graphs on n = 2, 3, 4
    counts_simple = []
    for n in (2, 3, 4):
        graphs = all_labeled_connected_simple(n)
        bags, te = bag_td_trivial(n)
        for g in graphs:
            check_graph_against_brute(n, g, bags, te, n - 1)
        counts_simple.append(len(graphs))
    assert counts_simple == [1, 4, 38]
    print(
        "EXHAUSTIVE_SIMPLE_OK n2="
        + str(counts_simple[0])
        + " n3="
        + str(counts_simple[1])
        + " n4="
        + str(counts_simple[2])
    )

    # 3. Exhaustive connected loopless multigraphs on n=2 (M<=6), n=3 (M<=5),
    #    plus self-loop variants (L = 1, 2).
    m2_graphs = all_loopless_multigraphs(2, 6)
    b2, t2 = bag_td_trivial(2)
    loop_checks = 0
    for g in m2_graphs:
        check_graph_against_brute(2, g, b2, t2, 1)
        if len(g) <= 5:
            check_graph_against_brute(2, g + [(0, 0)], b2, t2, 1)
            loop_checks += 1
        if len(g) <= 4:
            check_graph_against_brute(2, g + [(0, 0), (1, 1)], b2, t2, 1)
            loop_checks += 1

    m3_graphs = all_loopless_multigraphs(3, 5)
    b3, t3 = bag_td_trivial(3)
    for g in m3_graphs:
        check_graph_against_brute(3, g, b3, t3, 2)
        if len(g) <= 4:
            check_graph_against_brute(3, g + [(0, 0)], b3, t3, 2)
            loop_checks += 1
            check_graph_against_brute(3, g + [(0, 0), (2, 2)], b3, t3, 2)
            loop_checks += 1
    print(
        "EXHAUSTIVE_MULTI_OK n2="
        + str(len(m2_graphs))
        + " n3="
        + str(len(m3_graphs))
        + " loop_variants="
        + str(loop_checks)
    )

    # 4. Structured tw = 2 multigraphs with Join nodes, loops, bridges,
    #    K3 glued to C4, and Example 5.8 / Fig. 1 (GraphExampleBoth) from arXiv:0906.3643v1.
    structured_cases = [
        # Diamond with parallel edges and self-loop (Join)
        (
            4,
            [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 2)],
            [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3])],
            [(0, 1), (0, 2)],
            2,
        ),
        # Book B3 with parallel edge (2 Joins)
        (
            5,
            [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4), (0, 4)],
            [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3]), frozenset([0, 1, 4])],
            [(0, 1), (0, 2), (0, 3)],
            2,
        ),
        # Two C4s sharing edge (0,1) with self-loop (Join)
        (
            6,
            [(0, 1), (0, 2), (2, 3), (3, 1), (0, 4), (4, 5), (5, 1), (5, 5)],
            [
                frozenset([0, 1]),
                frozenset([0, 1, 2]),
                frozenset([1, 2, 3]),
                frozenset([0, 1, 4]),
                frozenset([1, 4, 5]),
            ],
            [(0, 1), (1, 2), (0, 3), (3, 4)],
            2,
        ),
        # Series-parallel multigraph with bridge + parallel edges + loops
        (
            5,
            [(0, 1), (0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (3, 4), (3, 3)],
            [frozenset([0, 1, 2]), frozenset([2, 3]), frozenset([3, 4])],
            [(0, 1), (1, 2)],
            2,
        ),
        # Two K3s joined by a double bridge
        (
            6,
            [(0, 1), (1, 2), (0, 2), (2, 3), (2, 3), (3, 4), (4, 5), (3, 5)],
            [frozenset([0, 1, 2]), frozenset([2, 3]), frozenset([3, 4, 5])],
            [(0, 1), (1, 2)],
            2,
        ),
        # K3 glued to C4 along (0, 1) with parallel edge (tw = 2, Join)
        (
            5,
            [(0, 1), (0, 2), (1, 2), (0, 3), (3, 4), (1, 4), (3, 4)],
            [
                frozenset([0, 1]),
                frozenset([0, 1, 2]),
                frozenset([0, 1, 3]),
                frozenset([1, 3, 4]),
            ],
            [(0, 1), (0, 2), (2, 3)],
            2,
        ),
        # Exact Example 5.8 / Fig. 1 (GraphExampleBoth): triangle (2, 1, 1) + pendant 3
        (
            4,
            [(0, 1), (0, 1), (1, 2), (0, 2), (2, 3), (2, 3), (2, 3)],
            [frozenset([0, 1, 2]), frozenset([2, 3])],
            [(0, 1)],
            2,
        ),
        # Additional GraphExampleBoth-style multigraph (triangle 3, 2, 1 + pendant 1)
        (
            4,
            [(0, 1), (0, 1), (0, 1), (1, 2), (1, 2), (0, 2), (2, 3)],
            [frozenset([0, 1, 2]), frozenset([2, 3])],
            [(0, 1)],
            2,
        ),
        # K4 with a parallel edge and self-loop (tw = 3)
        (
            4,
            [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (3, 3)],
            [frozenset([0, 1, 2, 3])],
            [],
            3,
        ),
    ]
    for n, edges, bags, te, kb in structured_cases:
        check_graph_against_brute(n, edges, bags, te, kb)
    # Explicitly verify Example 5.8 Banzhaf values eta = [14,14,28,28,10,10,10]
    # and exact Shapley-Shubik values kappa = [600,600,1272,1272,432,432,432].
    ex58_edges = [(0, 1), (0, 1), (1, 2), (0, 2), (2, 3), (2, 3), (2, 3)]
    ex58_k, ex58_q = dp_scg_ss(4, ex58_edges, [frozenset([0, 1, 2]), frozenset([2, 3])], [(0, 1)], 2)
    ex58_eta = [sum(ex58_q[i]) for i in range(len(ex58_edges))]
    assert ex58_eta == [14, 14, 28, 28, 10, 10, 10], "ex58 eta mismatch: " + repr(ex58_eta)
    assert ex58_k == [600, 600, 1272, 1272, 432, 432, 432], "ex58 kappa mismatch: " + repr(ex58_k)
    print("STRUCTURED_BRUTE_OK count=" + str(len(structured_cases)) + " ex58_eta=" + str(ex58_eta))

    # 5. Pseudo-tree closed form (Prop 5.2) and Bridge formula (Prop 5.7)
    pseudotree_cases = [
        (2, [5]),
        (3, [1, 1]),
        (3, [2, 3]),
        (4, [1, 2, 3]),
        (5, [2, 1, 2, 1]),
        (6, [2, 2, 2, 2, 2]),
    ]
    for n, mults in pseudotree_cases:
        check_pseudotree_formula(n, mults)

    check_bridge_formula(
        3, [(0, 1), (1, 2), (0, 2), (0, 1)], [frozenset([0, 1, 2])], [],
        4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)],
        [frozenset([0, 1, 2]), frozenset([0, 1, 3])], [(0, 1)],
        2,
    )
    check_bridge_formula(
        4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (1, 2)],
        [frozenset([0, 1, 2]), frozenset([0, 2, 3])], [(0, 1)],
        3, [(0, 1), (1, 2), (0, 2), (0, 0), (1, 2)], [frozenset([0, 1, 2])], [],
        2,
    )
    print(
        "PSEUDOTREE_AND_BRIDGE_OK pseudotrees="
        + str(len(pseudotree_cases))
        + " bridges=2"
    )

    # 6. Larger tw = 2 multigraphs (no brute force; verify exact efficiency,
    #    symmetry, self-loop = 0, and Prop 5.7 bridge identity).
    # Fan/ladder on n = 8 with parallel edges and self-loops (M = 16).
    n_big = 8
    edges_big = [
        (0, 1), (0, 1), (1, 2), (0, 2),
        (2, 3), (1, 3), (3, 4), (2, 4),
        (4, 5), (3, 5), (5, 6), (4, 6),
        (6, 7), (5, 7), (6, 7), (4, 4),
    ]
    bags_big = [
        frozenset([0, 1, 2]),
        frozenset([1, 2, 3]),
        frozenset([2, 3, 4]),
        frozenset([3, 4, 5]),
        frozenset([4, 5, 6]),
        frozenset([5, 6, 7]),
    ]
    te_big = [(i, i + 1) for i in range(5)]
    kb_big, _ = dp_scg_ss(n_big, edges_big, bags_big, te_big, 2)
    f_big = fact_table(len(edges_big))[len(edges_big)]
    assert sum(kb_big) == f_big
    assert kb_big[0] == kb_big[1] and kb_big[12] == kb_big[14]
    assert kb_big[15] == 0
    # Book B5 (5 triangles sharing (0, 1), tw = 2, 4 Join nodes, n = 7, M = 13)
    edges_b5 = [(0, 1), (0, 1)]
    bags_b5 = [frozenset([0, 1])]
    te_b5 = []
    p = 2
    while p <= 6:
        edges_b5.append((0, p))
        edges_b5.append((1, p))
        bags_b5.append(frozenset([0, 1, p]))
        te_b5.append((0, p - 1))
        p += 1
    edges_b5.append((6, 6))
    kb_b5, _ = dp_scg_ss(7, edges_b5, bags_b5, te_b5, 2)
    assert sum(kb_b5) == fact_table(len(edges_b5))[len(edges_b5)]
    assert kb_b5[0] == kb_b5[1]
    assert kb_b5[-1] == 0
    # All 10 petal edges are symmetric!
    first_petal = kb_b5[2]
    i = 2
    while i < 12:
        assert kb_b5[i] == first_petal
        i += 1
    # Bridged two-diamond multigraph (n = 8, M = 13, tw = 2) checked vs Prop 5.7
    check_bridge_formula(
        4, [(0, 1), (0, 1), (0, 2), (1, 2), (0, 3), (1, 3)],
        [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3])], [(0, 1), (0, 2)],
        4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 2)],
        [frozenset([0, 1]), frozenset([0, 1, 2]), frozenset([0, 1, 3])], [(0, 1), (0, 2)],
        2,
    )
    # Disconnected and n = 1 edge cases
    d_k, _ = dp_scg_ss(3, [(0, 1)], [frozenset([0, 1]), frozenset([2])], [(0, 1)], 1)
    assert d_k == [0]
    one_k, _ = dp_scg_ss(1, [(0, 0), (0, 0)], [frozenset([0])], [], 0)
    assert one_k == [0, 0]
    print("LARGE_TW2_OK strip_n=8 strip_m=16 book5_n=7 book5_m=13 bridged_n=8 bridged_m=13")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
