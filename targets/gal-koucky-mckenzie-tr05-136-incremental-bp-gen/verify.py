"""Exact pure-stdlib verification of PROOF.md for GKM05/GKM08 incremental vs unrestricted BPs.

Uses ONLY pure Python exact integers, itertools, and exact integer math.{comb,factorial}.
Zero floats, complex, '/', '**', pow(), random, float math, or third-party packages.
"""

import itertools
from math import comb, factorial


def ipow(base, exp):
    """Exact integer exponentiation without '**' or pow()."""
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * b
        b = b * b
        e >>= 1
    return result


def ilog2_floor(x):
    """Exact floor(log_2(x)) for positive integer x."""
    assert x >= 1
    return x.bit_length() - 1


def build_pyramid(h):
    """Cook's Pyramid DAG Pi_h of height h >= 2, topologically ordered 1..n (root = n)."""
    coords = []
    for r in range(h, 0, -1):
        for c in range(1, r + 1):
            coords.append((r, c))
    idx = {}
    for pos, rc in enumerate(coords):
        idx[rc] = pos + 1
    n = len(coords)
    children = {}
    for r, c in coords:
        u = idx[(r, c)]
        if r == h:
            children[u] = ()
        else:
            children[u] = (idx[(r + 1, c)], idx[(r + 1, c + 1)])
    root = idx[(1, 1)]
    assert root == n
    return n, root, children


def build_binary_tree(h):
    """Complete binary tree T^h of height h >= 2 (n = 2^h - 1), topologically ordered 1..n."""
    n = (1 << h) - 1
    children = {}
    for x in range(1, n + 1):
        u = n + 1 - x
        if 2 * x <= n:
            children[u] = (n + 1 - (2 * x), n + 1 - (2 * x + 1))
        else:
            children[u] = ()
    return n, n, children


def exact_sliding_pebbling_number(n, root, children):
    """Exact BFS over bitmasks computing p_slide(G) for Definition 3.1."""
    child_masks = [0] * (n + 1)
    for u in range(1, n + 1):
        cm = 0
        for v in children[u]:
            cm |= 1 << (v - 1)
        child_masks[u] = cm
    root_bit = 1 << (root - 1)

    def achievable(cap):
        visited = bytearray(1 << n)
        queue = [0]
        head = 0
        visited[0] = 1
        while head < len(queue):
            mask = queue[head]
            head += 1
            if mask & root_bit:
                return True
            pop = mask.bit_count()
            # 1) Remove any single pebble (generates all subsets)
            rem = mask
            while rem:
                lsb = rem & -rem
                nxt = mask ^ lsb
                if not visited[nxt]:
                    visited[nxt] = 1
                    queue.append(nxt)
                rem ^= lsb
            # 2) Place pebble on u whose children are pebbled (with optional drop if at cap)
            for u in range(1, n + 1):
                bit_u = 1 << (u - 1)
                if mask & bit_u:
                    continue
                if (mask & child_masks[u]) == child_masks[u]:
                    if pop < cap:
                        nxt = mask | bit_u
                        if not visited[nxt]:
                            visited[nxt] = 1
                            queue.append(nxt)
                    else:
                        rem2 = mask
                        while rem2:
                            lsb = rem2 & -rem2
                            nxt = (mask ^ lsb) | bit_u
                            if not visited[nxt]:
                                visited[nxt] = 1
                                queue.append(nxt)
                            rem2 ^= lsb
        return False

    for cap in range(1, n + 1):
        if achievable(cap):
            return cap
    raise AssertionError("Root unreachable in pebbling")


def verify_suite1_pebbling():
    """Suite 1: Exact p_slide(Pi_h)=h, p_slide(T^h)=h, Pyramid cut lemma, Lemma 3.2(2)."""
    for h in (2, 3, 4, 5):
        n, root, children = build_pyramid(h)
        p = exact_sliding_pebbling_number(n, root, children)
        assert p == h
    for h in (2, 3):
        n, root, children = build_binary_tree(h)
        p = exact_sliding_pebbling_number(n, root, children)
        assert p == h

    # Exhaustive check of Pyramid cut-path construction (Lemma 3.3) for h = 2..7
    for h in range(2, 8):
        for bits in itertools.product((0, 1), repeat=h - 1):
            p_col = [1]
            for b in bits:
                p_col.append(p_col[-1] + b)
            c_star = p_col[h - 1]
            path_set = set()
            for r in range(1, h + 1):
                path_set.add((r, p_col[r - 1]))
            leaf_u = (h, c_star)
            used = {leaf_u}
            count_q = 0
            for c in range(1, h + 1):
                if c == c_star:
                    continue
                if c < c_star:
                    r_c = max(r for r in range(1, h) if p_col[r - 1] == c)
                    q_path = [(r, c) for r in range(h, r_c, -1)]
                    target = (r_c, p_col[r_c - 1])
                else:
                    d_c = h - c
                    r_c = max(r for r in range(1, h) if r - p_col[r - 1] == d_c)
                    q_path = [(r, r - d_c) for r in range(h, r_c, -1)]
                    target = (r_c, p_col[r_c - 1])
                assert target in path_set and target != leaf_u
                full = q_path + [target]
                for a, b in zip(full, full[1:]):
                    assert a[0] == b[0] + 1 and (a[1] == b[1] or a[1] == b[1] + 1)
                q_set = set(q_path)
                for r, col in q_path:
                    assert 1 <= r <= h and 1 <= col <= r
                    assert (r, col) not in path_set
                assert used.isdisjoint(q_set)
                used |= q_set
                count_q += 1
            assert count_q == h - 1

    # Verify Lemma 3.2(2): adding dummy leaf to in-degree-1 vertices never decreases p_slide
    # Build a test DAG on 6 nodes mixing in-degree 1 and 2
    ch_mixed = {1: (), 2: (), 3: (1,), 4: (1, 2), 5: (3, 4), 6: (5,)}
    p_orig = exact_sliding_pebbling_number(6, 6, ch_mixed)
    # Add dummy leaf 7 as second child of in-degree-1 vertices (3 and 6)
    ch_ext = {1: (), 2: (), 7: (), 3: (1, 7), 4: (1, 2), 5: (3, 4), 6: (5, 7)}
    p_ext = exact_sliding_pebbling_number(7, 6, ch_ext)
    assert p_ext >= p_orig
    print("[OK] Suite 1: Exact p_slide(Pi_2..5, T^2..3), Pyramid cut lemma (h=2..7), Lemma 3.2(2)")


def build_schema(n, root, children, k):
    """Build exact element naming and verify zero overlaps across Types (i)-(iv)."""
    int_nodes = [u for u in range(1, n + 1) if children[u]]
    leaf_nodes = [u for u in range(1, n + 1) if not children[u]]
    m = (n + 1) + n * k + 2 * k * len(int_nodes)
    assert m <= 3 * k * n + n + 1

    node_elem = {}
    arc_elem = {}
    cur = n + 2
    for u in range(1, n + 1):
        for a in range(1, k + 1):
            if u == root and a == 1:
                node_elem[(u, a)] = m
            else:
                node_elem[(u, a)] = cur
                cur += 1
    for u in int_nodes:
        for iota in (1, 2):
            for a in range(1, k + 1):
                arc_elem[(u, iota, a)] = cur
                cur += 1
    assert cur == m
    elems = set(range(1, n + 2)) | set(node_elem.values()) | set(arc_elem.values())
    assert elems == set(range(1, m + 1))

    pairs = {}
    for u in range(1, n + 1):
        pair = (1, u)
        assert pair not in pairs
        pairs[pair] = ("i", u)
    for w in leaf_nodes:
        pair = (2, w + 1)
        assert pair not in pairs
        pairs[pair] = ("ii", w)
    for u in int_nodes:
        v1, v2 = children[u]
        assert v1 != v2
        for iota, v in ((1, v1), (2, v2)):
            for a in range(1, k + 1):
                pair = (u + 1, node_elem[(v, a)])
                assert pair not in pairs
                pairs[pair] = ("iii", u, iota, a)
    for u in int_nodes:
        for b1 in range(1, k + 1):
            for b2 in range(1, k + 1):
                pair = (arc_elem[(u, 1, b1)], arc_elem[(u, 2, b2)])
                assert pair not in pairs
                pairs[pair] = ("iv", u, b1, b2)

    return m, int_nodes, leaf_nodes, node_elem, arc_elem, pairs


def make_table_const(n, children, k, schema, c_vec):
    _, int_nodes, leaf_nodes, node_elem, arc_elem, _ = schema
    table = {}
    for u in range(1, n + 1):
        table[(1, u)] = u + 1
    for w in leaf_nodes:
        table[(2, w + 1)] = node_elem[(w, c_vec[w])]
    for u in int_nodes:
        v1, v2 = children[u]
        for iota, v in ((1, v1), (2, v2)):
            for a in range(1, k + 1):
                table[(u + 1, node_elem[(v, a)])] = arc_elem[(u, iota, a)]
    for u in int_nodes:
        for b1 in range(1, k + 1):
            for b2 in range(1, k + 1):
                table[(arc_elem[(u, 1, b1)], arc_elem[(u, 2, b2)])] = node_elem[(u, c_vec[u])]
    return table


def make_table_aff(n, children, k, schema, s_vec):
    _, int_nodes, leaf_nodes, node_elem, arc_elem, _ = schema
    table = {}
    for u in range(1, n + 1):
        table[(1, u)] = u + 1
    for w in leaf_nodes:
        table[(2, w + 1)] = node_elem[(w, s_vec[w])]
    for u in int_nodes:
        v1, v2 = children[u]
        for iota, v in ((1, v1), (2, v2)):
            for a in range(1, k + 1):
                table[(u + 1, node_elem[(v, a)])] = arc_elem[(u, iota, a)]
    for u in int_nodes:
        for b1 in range(1, k + 1):
            for b2 in range(1, k + 1):
                val = ((b1 - 1) + (b2 - 1) + (s_vec[u] - 1)) % k + 1
                table[(arc_elem[(u, 1, b1)], arc_elem[(u, 2, b2)])] = node_elem[(u, val)]
    c_vec = {}
    for u in range(1, n + 1):
        if not children[u]:
            c_vec[u] = s_vec[u]
        else:
            v1, v2 = children[u]
            c_vec[u] = ((c_vec[v1] - 1) + (c_vec[v2] - 1) + (s_vec[u] - 1)) % k + 1
    return table, c_vec


def closure_table(table):
    """Exact fixpoint closure <{1}>_T (missing pairs map to 1)."""
    gen = {1}
    changed = True
    while changed:
        changed = False
        snap = list(gen)
        for x in snap:
            for y in snap:
                z = table.get((x, y), 1)
                if z not in gen:
                    gen.add(z)
                    changed = True
    return gen


def check_det_bp_acyclic_and_complete(nodes, start, accept, reject, queries, transitions, m):
    """Verify BP satisfies TR05-136 Def 2.1 for deterministic m-way BP."""
    assert start in nodes and accept in nodes and reject in nodes
    assert accept not in queries and reject not in queries
    non_sinks = nodes - {accept, reject}
    assert set(queries.keys()) == non_sinks
    # Check exact out-degree m with labels 1..m
    for u in non_sinks:
        assert len(transitions[u]) == m
        for z in range(1, m + 1):
            assert z in transitions[u]
            assert transitions[u][z] in nodes
    # Acyclicity check via Kahn's algorithm
    indeg = {u: 0 for u in nodes}
    adj = {u: [] for u in nodes}
    for u in non_sinks:
        for z in range(1, m + 1):
            v = transitions[u][z]
            adj[u].append(v)
            indeg[v] += 1
    q = [u for u in nodes if indeg[u] == 0]
    visited = 0
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        visited += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    assert visited == len(nodes), "Deterministic BP contains a cycle!"


def eval_det_bp(start, accept, reject, queries, transitions, table):
    cur = start
    while cur != accept and cur != reject:
        x, y = queries[cur]
        z = table.get((x, y), 1)
        cur = transitions[cur][z]
    return cur == accept


def build_det_bp_const(root, schema):
    """Exact size-3 deterministic unrestricted m-way BP for G_{G,k} (Proposition 5.1(1))."""
    m, _, _, _, arc_elem, _ = schema
    start = "q0"
    accept = "ACCEPT"
    reject = "REJECT"
    nodes = {start, accept, reject}
    queries = {start: (arc_elem[(root, 1, 1)], arc_elem[(root, 2, 1)])}
    transitions = {start: {z: (accept if z == m else reject) for z in range(1, m + 1)}}
    check_det_bp_acyclic_and_complete(nodes, start, accept, reject, queries, transitions, m)
    assert len(nodes) == 3
    return nodes, start, accept, reject, queries, transitions


def build_det_bp_aff(n, root, children, k, schema):
    """Exact layered size-((n-1)k+3) deterministic unrestricted BP for A_{G,k} (Prop. 5.1(2))."""
    m, _, _, node_elem, arc_elem, _ = schema
    mu = {u: 0 for u in range(1, n + 1)}
    mu[root] = 1 % k
    for u in range(n, 0, -1):
        for v in children[u]:
            mu[v] = (mu[v] + mu[u]) % k

    start = (1, 0)
    accept = "ACCEPT"
    reject = "REJECT"
    nodes = {start, accept, reject}
    for u in range(2, n + 1):
        for r in range(k):
            nodes.add((u, r))
    assert len(nodes) == (n - 1) * k + 3
    assert len(nodes) < m

    queries = {}
    transitions = {}
    for node in nodes:
        if node == accept or node == reject:
            continue
        u, r = node
        if not children[u]:
            queries[node] = (2, u + 1)
        else:
            queries[node] = (arc_elem[(u, 1, 1)], arc_elem[(u, 2, 1)])
        trans = {z: reject for z in range(1, m + 1)}
        for a in range(1, k + 1):
            r_next = (r + mu[u] * (a - 1)) % k
            if u < n:
                nxt = (u + 1, r_next)
            else:
                nxt = accept if r_next == 0 else reject
            trans[node_elem[(u, a)]] = nxt
        transitions[node] = trans

    check_det_bp_acyclic_and_complete(nodes, start, accept, reject, queries, transitions, m)
    return nodes, start, accept, reject, queries, transitions


def verify_suite2_encodings_and_upper_bounds():
    """Suite 2: Exhaustive closure & deterministic unrestricted BP verification."""
    configs = [
        ("Pi_2", build_pyramid(2), 2),
        ("Pi_2", build_pyramid(2), 3),
        ("Pi_3", build_pyramid(3), 2),
        ("Pi_3", build_pyramid(3), 3),
        ("T^3", build_binary_tree(3), 2),
    ]
    total_instances = 0
    for _, (n, root, children), k in configs:
        schema = build_schema(n, root, children, k)
        m, int_nodes, _, node_elem, arc_elem, _ = schema
        bp_c = build_det_bp_const(root, schema)
        bp_a = build_det_bp_aff(n, root, children, k, schema)
        for vals in itertools.product(range(1, k + 1), repeat=n):
            vec = {u: vals[u - 1] for u in range(1, n + 1)}
            # Constant-table
            tc = make_table_const(n, children, k, schema, vec)
            s_act = closure_table(tc)
            s_exp = (
                set(range(1, n + 2))
                | {node_elem[(u, vec[u])] for u in range(1, n + 1)}
                | {arc_elem[(u, iota, vec[children[u][iota - 1]])]
                   for u in int_nodes for iota in (1, 2)}
            )
            assert s_act == s_exp
            assert (m in s_act) == (vec[root] == 1)
            assert eval_det_bp(bp_c[1], bp_c[2], bp_c[3], bp_c[4], bp_c[5], tc) == (m in s_act)

            # Affine
            ta, c_vec = make_table_aff(n, children, k, schema, vec)
            sa_act = closure_table(ta)
            sa_exp = (
                set(range(1, n + 2))
                | {node_elem[(u, c_vec[u])] for u in range(1, n + 1)}
                | {arc_elem[(u, iota, c_vec[children[u][iota - 1]])]
                   for u in int_nodes for iota in (1, 2)}
            )
            assert sa_act == sa_exp
            assert (m in sa_act) == (c_vec[root] == 1)
            assert eval_det_bp(bp_a[1], bp_a[2], bp_a[3], bp_a[4], bp_a[5], ta) == (m in sa_act)
            total_instances += 2
    print(f"[OK] Suite 2: Verified closures & unrestricted det-BPs across {total_instances} instances")


def closure_triples(triples):
    gen = {1}
    changed = True
    while changed:
        changed = False
        for x, y, z in triples:
            if x in gen and y in gen and z not in gen:
                gen.add(z)
                changed = True
    return gen


def excise_cycles(start, edges, walk):
    """Excise any directed cycles from a walk, returning a simple path with same endpoints."""
    # Record vertex sequence v_0, v_1, ..., v_r
    simple_verts = [start]
    simple_edges = []
    pos_map = {start: 0}
    for eidx in walk:
        u, v, _ = edges[eidx]
        assert u == simple_verts[-1]
        if v in pos_map:
            cut = pos_map[v]
            # Remove vertices/edges after cut
            for old_v in simple_verts[cut + 1:]:
                del pos_map[old_v]
            simple_verts = simple_verts[:cut + 1]
            simple_edges = simple_edges[:cut]
        else:
            pos_map[v] = len(simple_verts)
            simple_verts.append(v)
            simple_edges.append(eidx)
    return simple_edges, simple_verts[-1]


def build_nbp_pi3(k, variant="valid"):
    """Build nondeterministic BP for Pi_3 (k=2):
    - variant='valid': valid semantic-incremental NBP with unlabeled edges;
    - variant='cheat_cyclic': merges c4 at bottleneck eval5 AND includes a harmless directed cycle.
    """
    n, root, children = build_pyramid(3)
    schema = build_schema(n, root, children, k)
    m, _, _, node_elem, arc_elem, _ = schema
    edges = []
    start = ("init", 1)
    accept = "ACCEPT"
    for u in range(1, n + 1):
        nxt = ("init", u + 1) if u < n else ("leaf1",)
        edges.append((("init", u), nxt, (1, u, u + 1)))
    for c1 in range(1, k + 1):
        edges.append((("leaf1",), ("copy1", c1), (2, 2, node_elem[(1, c1)])))
        edges.append((("copy1", c1), ("leaf2", c1), (5, node_elem[(1, c1)], arc_elem[(4, 1, c1)])))
        for c2 in range(1, k + 1):
            edges.append((("leaf2", c1), ("copy2a", c1, c2), (2, 3, node_elem[(2, c2)])))
            edges.append((("copy2a", c1, c2), ("copy2b", c1, c2), (5, node_elem[(2, c2)], arc_elem[(4, 2, c2)])))
            edges.append((("copy2b", c1, c2), ("eval4", c1, c2), (6, node_elem[(2, c2)], arc_elem[(5, 1, c2)])))
            for c4 in range(1, k + 1):
                edges.append((
                    ("eval4", c1, c2),
                    ("copy4", c2, c4),
                    (arc_elem[(4, 1, c1)], arc_elem[(4, 2, c2)], node_elem[(4, c4)]),
                ))
    if variant == "valid":
        for c2 in range(1, k + 1):
            for c4 in range(1, k + 1):
                edges.append((("copy4", c2, c4), ("unlab", c2, c4), (7, node_elem[(4, c4)], arc_elem[(6, 1, c4)])))
                edges.append((("unlab", c2, c4), ("leaf3", c2, c4), None))
                for c3 in range(1, k + 1):
                    edges.append((("leaf3", c2, c4), ("copy3", c2, c3, c4), (2, 4, node_elem[(3, c3)])))
                    edges.append((("copy3", c2, c3, c4), ("eval5", c2, c3, c4), (6, node_elem[(3, c3)], arc_elem[(5, 2, c3)])))
                    for c5 in range(1, k + 1):
                        edges.append((
                            ("eval5", c2, c3, c4),
                            ("copy5", c4, c5),
                            (arc_elem[(5, 1, c2)], arc_elem[(5, 2, c3)], node_elem[(5, c5)]),
                        ))
        for c4 in range(1, k + 1):
            for c5 in range(1, k + 1):
                edges.append((("copy5", c4, c5), ("eval6", c4, c5), (7, node_elem[(5, c5)], arc_elem[(6, 2, c5)])))
                edges.append((("eval6", c4, c5), accept, (arc_elem[(6, 1, c4)], arc_elem[(6, 2, c5)], m)))
    else:
        # Bottleneck-merging cheat (merges c4 into ('leaf3', c2)) + directed cycle on ('eval5', c2, c3)
        for c2 in range(1, k + 1):
            for c4 in range(1, k + 1):
                edges.append((("copy4", c2, c4), ("leaf3", c2), (7, node_elem[(4, c4)], arc_elem[(6, 1, c4)])))
        for c2 in range(1, k + 1):
            for c3 in range(1, k + 1):
                edges.append((("leaf3", c2), ("copy3", c2, c3), (2, 4, node_elem[(3, c3)])))
                edges.append((("copy3", c2, c3), ("eval5", c2, c3), (6, node_elem[(3, c3)], arc_elem[(5, 2, c3)])))
                # Add a directed cycle ('eval5', c2, c3) -> ('cyc', c2, c3) -> ('eval5', c2, c3)
                edges.append((("eval5", c2, c3), ("cyc", c2, c3), None))
                edges.append((("cyc", c2, c3), ("eval5", c2, c3), (1, 1, 2)))
                for c5 in range(1, k + 1):
                    edges.append((
                        ("eval5", c2, c3),
                        ("copy5", c5),
                        (arc_elem[(5, 1, c2)], arc_elem[(5, 2, c3)], node_elem[(5, c5)]),
                    ))
        for c5 in range(1, k + 1):
            edges.append((("copy5", c5), ("guess4", c5), (7, node_elem[(5, c5)], arc_elem[(6, 2, c5)])))
            for c4 in range(1, k + 1):
                edges.append((("guess4", c5), ("eval6", c4, c5), None))
                edges.append((("eval6", c4, c5), accept, (arc_elem[(6, 1, c4)], arc_elem[(6, 2, c5)], m)))

    nodes = {start, accept}
    for u, v, _ in edges:
        nodes.add(u)
        nodes.add(v)
    return n, root, children, schema, nodes, start, accept, edges


def extract_pebbling(n, root, children, schema, edges, path):
    """Exact pebbling extractor of Theorem 4.2 Step 3."""
    _, int_nodes, _, _, _, pairs = schema
    parents = {u: [] for u in range(1, n + 1)}
    for u in int_nodes:
        for v in children[u]:
            parents[v].append(u)
    q_edges = []
    for pos, eidx in enumerate(path):
        _, _, lab = edges[eidx]
        if lab is None:
            continue
        info = pairs.get((lab[0], lab[1]))
        if info is not None and info[0] in ("ii", "iv"):
            q_edges.append((pos, info[1]))
            if info[1] == root:
                break
    assert q_edges and q_edges[-1][1] == root
    m_q = len(q_edges)
    c_seq = []
    for t in range(m_q):
        ct = set()
        for w in range(1, n + 1):
            if not any(q_edges[s][1] == w for s in range(t)):
                continue
            ok = False
            for sp in range(t, m_q):
                if q_edges[sp][1] in parents[w]:
                    ok = True
                    break
                if q_edges[sp][1] == w:
                    break
            if ok:
                ct.add(w)
        c_seq.append(ct)
    c_seq.append({root})
    assert c_seq[0] == set() and root in c_seq[-1]
    for t in range(m_q):
        u_q = q_edges[t][1]
        assert c_seq[t + 1] <= c_seq[t] | {u_q}
        if u_q in c_seq[t + 1] and children[u_q]:
            assert set(children[u_q]) <= c_seq[t]
    best_t = max(range(m_q), key=lambda t: len(c_seq[t]))
    pos_r = q_edges[best_t][0]
    r_state = edges[path[pos_r]][0]
    return c_seq, pos_r, r_state, c_seq[best_t]


def verify_suite3_splicing_and_nbp():
    """Suite 3: Direct verification of Theorem 4.2 on valid and cyclic adversarial NBPs."""
    k = 2
    for family in ("constant", "affine"):
        # 1) Valid semantic-incremental NBP
        n, root, children, schema, nodes, start, accept, edges = build_nbp_pi3(k, "valid")
        m, int_nodes, _, node_elem, arc_elem, _ = schema
        adj = {u: [] for u in nodes}
        for idx, (u, v, lab) in enumerate(edges):
            adj[u].append((v, idx, lab))

        a_f = {}
        buckets = {}
        yes_count = 0
        for vals in itertools.product(range(1, k + 1), repeat=n):
            vec = {u: vals[u - 1] for u in range(1, n + 1)}
            if family == "constant":
                table = make_table_const(n, children, k, schema, vec)
                c_vec = vec
            else:
                table, c_vec = make_table_aff(n, children, k, schema, vec)
            # Track all simple paths followed by table to compute A_F(u)
            stack = [(start, frozenset(), [])]
            seen_states = set()
            accept_path = None
            while stack:
                u, trip, path = stack.pop()
                if u == accept and accept_path is None:
                    accept_path = path
                key = (u, trip)
                if key in seen_states:
                    continue
                seen_states.add(key)
                gen = closure_triples(trip)
                if u not in a_f:
                    a_f[u] = set(gen)
                else:
                    a_f[u] &= gen
                for v, eidx, lab in adj[u]:
                    if lab is None:
                        stack.append((v, trip, path + [eidx]))
                    elif table.get((lab[0], lab[1]), 1) == lab[2]:
                        stack.append((v, trip | {lab}, path + [eidx]))
            if c_vec[root] == 1:
                assert accept_path is not None
                yes_count += 1
                _, pos_r, r_state, c_set = extract_pebbling(n, root, children, schema, edges, accept_path)
                assert len(c_set) >= 3 and root not in c_set
                c_tup = tuple(sorted(c_set)[:3])
                bkey = (r_state, c_tup)
                if bkey not in buckets:
                    buckets[bkey] = set()
                outside = tuple(c_vec[u] for u in range(1, n) if u not in c_tup)
                assert outside not in buckets[bkey]
                buckets[bkey].add(outside)
            else:
                assert accept_path is None
        assert yes_count == ipow(k, n - 1)
        # Verify Definition 2.3 (F-semantic incrementality)
        for u, _, lab in edges:
            if lab is not None and u in a_f:
                assert lab[0] in a_f[u] and lab[1] in a_f[u]
        assert (len(nodes) - 1) * comb(n - 1, 3) >= ipow(k, 3)

        # 2) Adversarial cyclic bottleneck-merging NBP: constructively witness violation via Splicing Lemma!
        n, root, children, schema, nodes, start, accept, edges = build_nbp_pi3(k, "cheat_cyclic")
        m, int_nodes, _, node_elem, arc_elem, _ = schema
        adj = {u: [] for u in nodes}
        for idx, (u, v, lab) in enumerate(edges):
            adj[u].append((v, idx, lab))
        parents = {u: [] for u in range(1, n + 1)}
        for u in int_nodes:
            for iota, v in ((1, children[u][0]), (2, children[u][1])):
                parents[v].append((u, iota))

        cheat_buckets = {}
        for vals in itertools.product(range(1, k + 1), repeat=n):
            vec = {u: vals[u - 1] for u in range(1, n + 1)}
            if family == "constant":
                table = make_table_const(n, children, k, schema, vec)
                c_vec = vec
            else:
                table, c_vec = make_table_aff(n, children, k, schema, vec)
            if c_vec[root] != 1:
                continue
            # Find an individually-incremental accepting walk that genuinely traverses the cycle once
            stack = [(start, [], frozenset({1}), False)]
            seen_s = set()
            accept_walk = None
            while stack:
                u, path, gen, did_cyc = stack.pop()
                if u == accept and did_cyc:
                    accept_walk = path
                    break
                key = (u, gen, did_cyc)
                if key in seen_s:
                    continue
                seen_s.add(key)
                for v, eidx, lab in adj[u]:
                    next_cyc = did_cyc or (isinstance(v, tuple) and v[0] == "cyc")
                    if lab is None:
                        stack.append((v, path + [eidx], gen, next_cyc))
                    elif table.get((lab[0], lab[1]), 1) == lab[2] and lab[0] in gen and lab[1] in gen:
                        stack.append((v, path + [eidx], gen | {lab[2]}, next_cyc))
            assert accept_walk is not None
            _, pos_r, r_state, c_set = extract_pebbling(n, root, children, schema, edges, accept_walk)
            c_tup = tuple(sorted(c_set)[:3])
            bkey = (r_state, c_tup)
            if bkey not in cheat_buckets:
                cheat_buckets[bkey] = {}
            outside = tuple(c_vec[u] for u in range(1, n) if u not in c_tup)
            if outside not in cheat_buckets[bkey]:
                cheat_buckets[bkey][outside] = []
            cheat_buckets[bkey][outside].append((c_vec, table, accept_walk, pos_r))

        witnessed = 0
        cycles_excised = 0
        for (r_state, c_tup), by_out in cheat_buckets.items():
            for outside, grp in by_out.items():
                if len(grp) >= 2:
                    c_i, t_i, walk_i, pos_i = grp[0]
                    c_j, t_j, walk_j, pos_j = grp[1]
                    diff_d = {w for w in c_tup if c_i[w] != c_j[w]}
                    assert diff_d
                    watched = set()
                    for w in diff_d:
                        watched.add(node_elem[(w, c_i[w])])
                        for u, iota in parents[w]:
                            watched.add(arc_elem[(u, iota, c_i[w])])
                    beta_i = walk_i[pos_i:]
                    a_star = None
                    for off, eidx in enumerate(beta_i):
                        lab = edges[eidx][2]
                        if lab is not None and (lab[0] in watched or lab[1] in watched):
                            a_star = off
                            break
                    assert a_star is not None
                    gamma = walk_j[:pos_j] + beta_i[:a_star]
                    e_star = beta_i[a_star]
                    s_star, _, lab_star = edges[e_star]
                    # Excise cycles to obtain a simple path gamma' in paths_F(s*)
                    gamma_simple, end_v = excise_cycles(start, edges, gamma)
                    assert end_v == s_star
                    if len(gamma_simple) < len(gamma):
                        cycles_excised += 1
                    # Verify T^J follows every edge of gamma_simple
                    triples_g = set()
                    cur = start
                    for eidx in gamma_simple:
                        u_bp, v_bp, lab = edges[eidx]
                        assert u_bp == cur
                        if lab is not None:
                            assert t_j.get((lab[0], lab[1]), 1) == lab[2]
                            triples_g.add(lab)
                        cur = v_bp
                    assert cur == s_star
                    gen_g = closure_triples(triples_g)
                    assert (lab_star[0] not in gen_g) or (lab_star[1] not in gen_g)
                    witnessed += 1
        assert witnessed == 16 and cycles_excised == 16
    print("[OK] Suite 3: Valid NBP (A_F & injectivity) + cyclic adversarial Splicing Lemma (32/32 violations & cycles excised)")


def verify_suite4_padding():
    """Suite 4: Exact verification of Padding Lemma 5.5 from m_0=14 (Pi_2, k=2) to m=17."""
    n, root, children = build_pyramid(2)
    k = 2
    schema = build_schema(n, root, children, k)
    m0, _, _, node_elem, arc_elem, _ = schema
    assert m0 == 14
    m = 17
    phi = {x: (m if x == m0 else x) for x in range(1, m0 + 1)}
    phi_inv = {v: u for u, v in phi.items()}

    # Build a semantic-incremental NBP P on [m] with an extra branch that generates padding element 15
    # via (1, 1) = 15 (unreachable by any padded instance) and then queries (15, 1) = 1, plus an edge
    # (2, 2) = 16 (output outside phi([m_0])). Both are deleted cleanly by Lemma 5.5!
    edges_p = [
        ("s0", "s1", (1, 1, 2)),
        ("s0", "pad_u", (1, 1, 15)),
        ("pad_u", "pad_v", (15, 1, 1)),
        ("s1", "s2", (1, 2, 3)),
        ("s2", "s3", (1, 3, 4)),
        ("s3", "s3b", None),
        ("s3b", "dead_out", (2, 2, 16)),
    ]
    for c1 in (1, 2):
        e1 = phi[node_elem[(1, c1)]]
        a1 = phi[arc_elem[(3, 1, c1)]]
        edges_p.append(("s3b", ("c1", c1), (2, 2, e1)))
        edges_p.append((("c1", c1), ("l2", c1), (4, e1, a1)))
        for c2 in (1, 2):
            e2 = phi[node_elem[(2, c2)]]
            a2 = phi[arc_elem[(3, 2, c2)]]
            edges_p.append((("l2", c1), ("c2", c1, c2), (2, 3, e2)))
            edges_p.append((("c2", c1, c2), ("r", c1, c2), (4, e2, a2)))
            edges_p.append((("r", c1, c2), "ACCEPT", (a1, a2, m)))

    # Apply Lemma 5.5 transformation P -> P_0 (delete edges with {a,b,c} not subset of phi([m_0]))
    phi_img = set(phi.values())
    edges_p0 = []
    for u, v, lab in edges_p:
        if lab is None:
            edges_p0.append((u, v, None))
            continue
        a, b, c = lab
        if a in phi_img and b in phi_img and c in phi_img:
            edges_p0.append((u, v, (phi_inv[a], phi_inv[b], phi_inv[c])))

    def compute_a_f_and_check_inc(edge_list, tbls):
        adj_loc = {}
        for idx, (u, v, lab) in enumerate(edge_list):
            adj_loc.setdefault(u, []).append((v, idx, lab))
        a_f = {}
        for tbl in tbls:
            stack = [("s0", frozenset())]
            seen = set()
            while stack:
                u, trip = stack.pop()
                if (u, trip) in seen:
                    continue
                seen.add((u, trip))
                gen = closure_triples(trip)
                if u not in a_f:
                    a_f[u] = set(gen)
                else:
                    a_f[u] &= gen
                for v, _, lab in adj_loc.get(u, []):
                    if lab is None:
                        stack.append((v, trip))
                    elif tbl.get((lab[0], lab[1]), 1) == lab[2]:
                        stack.append((v, trip | {lab}))
        for u, _, lab in edge_list:
            if lab is not None and u in a_f:
                assert lab[0] in a_f[u] and lab[1] in a_f[u]

    tables_0 = []
    tables_hat = []
    for vals in itertools.product((1, 2), repeat=3):
        vec = {1: vals[0], 2: vals[1], 3: vals[2]}
        t0 = make_table_const(n, children, k, schema, vec)
        t_hat = {}
        for (x, y), z in t0.items():
            t_hat[(phi[x], phi[y])] = phi[z]
        c0 = closure_table(t0)
        ch = closure_table(t_hat)
        assert ch == {phi[x] for x in c0}
        tables_0.append(t0)
        tables_hat.append(t_hat)

        def accepts(edge_list, tbl):
            adj_loc = {}
            for u, v, lab in edge_list:
                adj_loc.setdefault(u, []).append((v, lab))
            st = ["s0"]
            vis = {"s0"}
            while st:
                u = st.pop()
                if u == "ACCEPT":
                    return True
                for v, lab in adj_loc.get(u, []):
                    if v not in vis and (lab is None or tbl.get((lab[0], lab[1]), 1) == lab[2]):
                        vis.add(v)
                        st.append(v)
            return False

        ans_p = accepts(edges_p, t_hat)
        ans_p0 = accepts(edges_p0, t0)
        assert ans_p == ans_p0 == (m0 in c0)

    # Verify semantic incrementality holds on BOTH P (over padded instances) and P_0 (over base instances)
    compute_a_f_and_check_inc(edges_p, tables_hat)
    compute_a_f_and_check_inc(edges_p0, tables_0)
    print("[OK] Suite 4: Verified Padding Lemma 5.5 closure, equivalence, & semantic incrementality (m_0=14 -> m=17)")


def verify_suite5_integer_inequalities():
    """Suite 5: Exact integer verification of Lemma 5.2 and Corollaries 5.3, 5.4, 5.6."""
    # Lemma 5.2: 3^h * h! >= h^h for h = 1..50
    for h in range(1, 51):
        assert ipow(3, h) * factorial(h) >= ipow(h, h)

    # Corollary 5.3(1): Pyramid Pi_h, k = 6h, h = 2..40
    m_vals = {}
    for h in range(2, 42):
        n = h * (h + 1) // 2
        v_int = h * (h - 1) // 2
        k = 6 * h
        m_h = (n + 1) + n * k + 2 * k * v_int
        # Check closed form: 2*m(h) == 18*h^3 - 5*h^2 + h + 2
        assert 2 * m_h == 18 * ipow(h, 3) - 5 * h * h + h + 2
        assert m_h < 9 * ipow(h, 3)
        assert (n - 1) * k + 3 < m_h
        assert n - 1 < h * h
        assert comb(n - 1, h) < ipow(3 * h, h)
        assert ipow(k, h) > ipow(2, h) * comb(n - 1, h)
        m_vals[h] = m_h
        if h > 2:
            assert m_h - m_vals[h - 1] == 27 * (h - 1) * (h - 1) + 22 * (h - 1) + 7
            assert m_h > m_vals[h - 1]
    assert m_vals[2] == 64

    # Corollary 5.6(1): Padding coverage for every integer m in [64, 5000]
    for m in range(64, 5001):
        h = max(hh for hh in range(2, 41) if m_vals[hh] <= m)
        assert m_vals[h] <= m < m_vals[h + 1]
        assert m < 9 * ipow(h + 1, 3)

    # Corollary 5.4: TreeGEN_{h,k} exact parameter arithmetic for ell in {16, 20, 24, 32, 48, 64, 128}
    for ell in (16, 20, 24, 32, 48, 64, 128):
        log_ell = ilog2_floor(ell)
        h = ell // (2 * log_ell)
        assert h >= 2
        assert 8 * h <= ell
        k = 1 << ell
        n = (1 << h) - 1
        v_int = (1 << (h - 1)) - 1
        m = (n + 1) + n * k + 2 * k * v_int
        assert m == ((1 << (h + 1)) - 3) * k + (1 << h)
        assert m < (1 << (2 * ell))
        # Verify exact binomial inequality comb(2^h - 2, h) < 2^(h^2) and k^h > 2^(h*(ell-h)) * comb(2^h-2, h)
        c_bin = comb((1 << h) - 2, h)
        assert c_bin < (1 << (h * h))
        assert ipow(k, h) > (1 << (h * (ell - h))) * c_bin
        assert 8 * (ell - h) >= 7 * ell
    print("[OK] Suite 5: Exact integer bounds for Lemma 5.2 & Corollaries 5.3, 5.4, 5.6 verified")


def main():
    verify_suite1_pebbling()
    verify_suite2_encodings_and_upper_bounds()
    verify_suite3_splicing_and_nbp()
    verify_suite4_padding()
    verify_suite5_integer_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
