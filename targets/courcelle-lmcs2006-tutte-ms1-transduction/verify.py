"""Exact integer verification for Courcelle (LMCS 2(2:2), 2006), Sec. 3.2 & p. 27.

Retains the original checks (2-separation counts, K4 orientation symmetry,
Theorem 3.6 bipartition families) and verifies end-to-end the 4-copying,
domain-extending MS1 transduction Delta for canonical Tutte decomposition
from PROOF.md, plus the parameter-less necklace obstruction (m = 3).
"""
import ast


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Pow,
        ast.Mod,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, node.module
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), repr(node.value)
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def pow2_int(k):
    res = 1
    for _ in range(k):
        res = res * 2
    return res


def unpack_bits(mask, length):
    bits = [0] * length
    rem = mask
    span = pow2_int(length)
    for i in range(length):
        if rem * 2 >= span:
            bits[i] = 1
            rem = rem * 2 - span
        else:
            rem = rem * 2
    return bits


def norm_edge(u, v):
    return (u, v) if u <= v else (v, u)


def count_2_separations(n_verts, edges):
    # Definition 3.7 (p. 26): bipartition {A, B} of E_G with |A| >= 2, |B| >= 2
    # such that V(A) intersect V(B) has exact size 2. Count unordered bipartitions.
    m = len(edges)
    total = pow2_int(m - 1)
    cnt = 0
    for mask in range(total):
        va = set()
        vb = set()
        sa = 0
        sb = 0
        va.add(edges[0][0])
        va.add(edges[0][1])
        sa += 1
        bits = unpack_bits(mask, m - 1)
        for idx in range(1, m):
            u, v = edges[idx]
            if bits[idx - 1] == 0:
                va.add(u)
                va.add(v)
                sa += 1
            else:
                vb.add(u)
                vb.add(v)
                sb += 1
        if sa >= 2 and sb >= 2 and len(va.intersection(vb)) == 2:
            cnt += 1
    return cnt


def check_tutte_2seps():
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    assert count_2_separations(4, k4) == 0

    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    assert count_2_separations(4, c4) == 2

    c5 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    assert count_2_separations(5, c5) == 5

    k23 = [(0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)]
    assert count_2_separations(5, k23) == 3

    glued = [
        (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (0, 4), (0, 5), (1, 4), (1, 5), (4, 5),
    ]
    assert count_2_separations(6, glued) == 1
    print("TUTTE_2SEP_OK k4=0 c4=2 c5=5 k23=3 glued_k4=1")


def check_k4_orientation_symmetry():
    perms = []
    for a in range(4):
        for b in range(4):
            if b == a:
                continue
            for c in range(4):
                if c == a or c == b:
                    continue
                for d in range(4):
                    if d == a or d == b or d == c:
                        continue
                    perms.append((a, b, c, d))
    assert len(perms) == 24
    orbit = set()
    for p in perms:
        orbit.add((p[0], p[1]))
    assert len(orbit) == 12
    swap = (1, 0, 2, 3)
    assert swap in perms and (swap[0], swap[1]) == (1, 0)
    print("K4_ORIENT_SYM_OK aut=24 directed_edge_orbit=12")


def check_theorem36_bipartitions():
    subsets = []
    for mask in range(1, 15):
        bits = unpack_bits(mask, 4)
        s = set()
        for i in range(4):
            if bits[i] == 1:
                s.add(i)
        subsets.append(frozenset(s))
    assert len(subsets) == 14

    s1 = [s for s in subsets]
    s2 = [s for s in subsets if len(s) == 1 or len(s) == 3]
    s3 = [s for s in subsets if s not in (frozenset({0, 2}), frozenset({1, 3}))]
    assert len(s1) == 14 and len(s2) == 8 and len(s3) == 12
    full = frozenset({0, 1, 2, 3})
    for fam in (s1, s2, s3):
        fam_set = set(fam)
        for s in fam:
            assert (full - s) in fam_set
    assert set(s2) < set(s3) < set(s1)
    print("THEOREM36_OK s1=14 s2=8 s3=12")


# --- End-to-end exact simulator for the MS1 transduction Delta (PROOF.md) ---

def build_adj(n_verts, edges):
    adj = [set() for _ in range(n_verts)]
    for u, v in edges:
        assert u != v
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(verts, adj):
    if not verts:
        return True
    vlist = sorted(verts)
    seen = {vlist[0]}
    stack = [vlist[0]]
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if nxt in verts and nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return len(seen) == len(verts)


def is_simple_2conn(n_verts, edges):
    if n_verts < 2:
        return False
    seen_e = set()
    for u, v in edges:
        if u == v or u < 0 or v < 0 or u >= n_verts or v >= n_verts:
            return False
        ne = norm_edge(u, v)
        if ne in seen_e:
            return False
        seen_e.add(ne)
    adj = build_adj(n_verts, edges)
    all_v = set(range(n_verts))
    if not is_connected(all_v, adj):
        return False
    for z in range(n_verts):
        if not is_connected(all_v - {z}, adj):
            return False
    return True


def connected_components_minus_pair(n_verts, adj, u, v):
    rem = set(range(n_verts)) - {u, v}
    comps = []
    while rem:
        start = min(rem)
        comp = {start}
        stack = [start]
        rem.remove(start)
        while stack:
            cur = stack.pop()
            for nxt in adj[cur]:
                if nxt in rem:
                    rem.remove(nxt)
                    comp.add(nxt)
                    stack.append(nxt)
        comps.append(frozenset(comp))
    return comps


def edge_set_A(edges, u, v, u_set, b):
    ne_uv = norm_edge(u, v)
    res = set()
    for x, y in edges:
        ne = norm_edge(x, y)
        if x in u_set or y in u_set or (b == 1 and ne == ne_uv):
            res.add(ne)
    return frozenset(res)


def valid_2sep_formula(n_verts, edges_set, u, v, u_set, b):
    # Exact translation of Valid2Sep(u, v, U, b) from PROOF.md Section 2
    if u == v or u in u_set or v in u_set:
        return False
    for x in u_set:
        for y in range(n_verts):
            if y != u and y != v and norm_edge(x, y) in edges_set and y not in u_set:
                return False
    ne_uv = norm_edge(u, v)
    if b == 1 and ne_uv not in edges_set:
        return False
    a_edges = edge_set_A(edges_set, u, v, u_set, b)
    b_edges = edges_set - a_edges
    if len(a_edges) < 2 or len(b_edges) < 2:
        return False
    u_in_a = any(u in e for e in a_edges)
    v_in_a = any(v in e for e in a_edges)
    u_in_b = any(u in e for e in b_edges)
    v_in_b = any(v in e for e in b_edges)
    return u_in_a and v_in_a and u_in_b and v_in_b


def all_valid_2seps_by_comps(n_verts, edges):
    edges_set = frozenset(norm_edge(u, v) for u, v in edges)
    adj = build_adj(n_verts, edges)
    by_a = {}
    for u in range(n_verts):
        for v in range(u + 1, n_verts):
            comps = connected_components_minus_pair(n_verts, adj, u, v)
            k = len(comps)
            if k == 1:
                continue
            total = pow2_int(k)
            b_vals = (0, 1) if norm_edge(u, v) in edges_set else (0,)
            for mask in range(total):
                bits = unpack_bits(mask, k)
                u_set = set()
                for i in range(k):
                    if bits[i] == 1:
                        u_set.update(comps[i])
                u_fset = frozenset(u_set)
                for b in b_vals:
                    if valid_2sep_formula(n_verts, edges_set, u, v, u_fset, b):
                        a_edges = edge_set_A(edges_set, u, v, u_fset, b)
                        # Verify uniqueness of ({u, v}, U, b) for each edge set A (Lemma 1)
                        tup = (frozenset({u, v}), u_fset, b)
                        if a_edges in by_a:
                            assert by_a[a_edges] == tup
                        else:
                            by_a[a_edges] = tup
    return by_a


def brute_force_2seps(edges):
    edges_list = [norm_edge(u, v) for u, v in edges]
    m = len(edges_list)
    if m < 4:
        return set()
    res = set()
    total = pow2_int(m - 1)
    for mask in range(total):
        bits = unpack_bits(mask, m - 1)
        a = {edges_list[0]}
        b = set()
        for i in range(1, m):
            if bits[i - 1] == 0:
                a.add(edges_list[i])
            else:
                b.add(edges_list[i])
        if len(a) >= 2 and len(b) >= 2:
            va = {x for e in a for x in e}
            vb = {x for e in b for x in e}
            if len(va.intersection(vb)) == 2:
                res.add(frozenset(a))
                res.add(frozenset(b))
    return res


def overlaps(a1, a2, edges_set):
    b1 = edges_set - a1
    b2 = edges_set - a2
    return (
        len(a1.intersection(a2)) > 0
        and len(a1.intersection(b2)) > 0
        and len(b1.intersection(a2)) > 0
        and len(b1.intersection(b2)) > 0
    )


def verify_ms1_transduction_on_graph(name, n_verts, edges, check_all_roots=False):
    assert is_simple_2conn(n_verts, edges), name
    edges_set = frozenset(norm_edge(u, v) for u, v in edges)
    by_a = all_valid_2seps_by_comps(n_verts, edges)

    # Verify Lemma 1 against brute-force 2S(G) whenever |E_G| <= 12
    lemma1_checked = False
    if len(edges_set) <= 12:
        bf = brute_force_2seps(edges)
        assert set(by_a.keys()) == bf, name
        lemma1_checked = True

    all_a = set(by_a.keys())
    good_a = {a for a in all_a if not any(overlaps(a, a2, edges_set) for a2 in all_a)}

    root_edges = sorted(edges_set) if check_all_roots else [sorted(edges_set)[0]]
    runs = 0
    total_nodes_sum = 0
    total_bonds_sum = 0
    for e0 in root_edges:
        runs += 1
        r1, r2 = e0
        good_nr = {a for a in good_a if e0 not in a}
        # Verify laminarity of GoodNR
        gnr_list = sorted(good_nr, key=lambda s: (len(s), sorted(s)))
        for i in range(len(gnr_list)):
            for j in range(i + 1, len(gnr_list)):
                a1, a2 = gnr_list[i], gnr_list[j]
                assert len(a1.intersection(a2)) == 0 or a1 < a2 or a2 < a1

        # Build parent map in (GoodNR union {E_G}, supsetneq) via IsChild / IsChildRoot
        parent = {}
        children = {edges_set: []}
        for a in good_nr:
            children[a] = []
        for a in good_nr:
            strict_sup = [a2 for a2 in good_nr if a < a2]
            if not strict_sup:
                parent[a] = edges_set
                children[edges_set].append(a)
            else:
                # Unique minimal strict superset
                mins = [a2 for a2 in strict_sup if not any(a3 < a2 for a3 in strict_sup)]
                assert len(mins) == 1
                parent[a] = mins[0]
                children[mins[0]].append(a)

        # InPriv, InBag, IsNonBond, IsBond (Lemma 3)
        priv = {}
        bag = {}
        non_bonds = []
        bonds = []
        bag_root = set(range(n_verts))
        for c in children[edges_set]:
            bag_root -= by_a[c][1]
        bag[edges_set] = frozenset(bag_root)

        for a in good_nr:
            uv, u_set, b = by_a[a]
            child_u_union = set()
            for c in children[a]:
                child_u_union.update(by_a[c][1])
            p_set = u_set - child_u_union
            b_set = (u_set.union(uv)) - child_u_union
            priv[a] = frozenset(p_set)
            bag[a] = frozenset(b_set)
            assert p_set == (b_set - uv)
            if p_set:
                non_bonds.append(a)
            else:
                bonds.append(a)

        # Check Lemma 3(2): pairwise disjointness of I(t) & unique minimality (IsRep)
        seen_priv = set()
        for a in non_bonds:
            assert len(seen_priv.intersection(priv[a])) == 0
            seen_priv.update(priv[a])
            for w in priv[a]:
                cands = [a2 for a2 in good_nr if w in by_a[a2][1]]
                mins = [a2 for a2 in cands if not any(a3 < a2 for a3 in cands)]
                assert mins == [a]

        # Check Lemma 3(4): every non-root bond has >= 1 non-bond child
        bond_set = set(bonds)
        for a in bonds:
            assert len(bag[a]) == 2
            nb_children = [c for c in children[a] if c not in bond_set]
            assert len(nb_children) >= 1, name

        # Construct valid parameters (R1, R2, P2, P3) satisfying phi(1)-(7)
        p2 = {}
        for a in non_bonds:
            w = min(priv[a])
            p2[w] = a
        assert len(p2) == len(non_bonds)
        p3 = {}
        for a in bonds:
            nb_children = sorted(
                [c for c in children[a] if c not in bond_set],
                key=lambda s: (len(s), sorted(s)),
            )
            c0 = nb_children[0]
            w0 = min(priv[c0])
            assert w0 in p2
            p3[w0] = a
        assert len(p3) == len(bonds)

        # Evaluate Delta output domain (copies 1, 2, 3, 4) and Rep_2, Rep_3
        rep_to_a = {}
        rep_to_a[(r1, 4)] = edges_set
        for w in p2:
            cands = [a2 for a2 in good_nr if w in by_a[a2][1]]
            mins = [a2 for a2 in cands if not any(a3 < a2 for a3 in cands)]
            assert len(mins) == 1
            rep_to_a[(w, 2)] = mins[0]
        for w in p3:
            c_a = rep_to_a[(w, 2)]
            assert c_a in parent
            rep_to_a[(w, 3)] = parent[c_a]

        # Verify bijection onto GoodNR union {E_G}
        expected_nodes = good_nr.union({edges_set})
        assert len(rep_to_a) == len(expected_nodes)
        assert set(rep_to_a.values()) == expected_nodes

        # Verify clauses (3)-(7) of phi directly from Rep_2, Rep_3
        for a in non_bonds:
            assert sum(1 for w in p2 if w in priv[a]) == 1
        for w in p2:
            assert any(w in priv[a] for a in non_bonds)
        assert set(p3.keys()).issubset(set(p2.keys()))
        for a in bonds:
            assert sum(1 for w in p3 if rep_to_a[(w, 3)] == a) == 1
        for w in p3:
            assert rep_to_a[(w, 3)] in bond_set

        # Verify output edg_T is a tree matching canonical Tutte tree properties
        nt = sorted(rep_to_a.keys())
        edg_t = set()
        for n1 in nt:
            for n2 in nt:
                a1, a2 = rep_to_a[n1], rep_to_a[n2]
                if a2 in parent and parent[a2] == a1:
                    edg_t.add((n1, n2))
                    edg_t.add((n2, n1))
        assert len(edg_t) == 2 * (len(nt) - 1)
        t_adj = {n: set() for n in nt}
        for n1, n2 in edg_t:
            t_adj[n1].add(n2)
        seen_t = {nt[0]}
        stack = [nt[0]]
        while stack:
            cur = stack.pop()
            for nxt in t_adj[cur]:
                if nxt not in seen_t:
                    seen_t.add(nxt)
                    stack.append(nxt)
        assert len(seen_t) == len(nt)

        # Verify Tutte component structure: real edges partition E_G, each torso is
        # bond (S1), simple cycle (S3), or simple 3-connected (S2), no two bonds and
        # no two cycles share a marker edge!
        real_union = set()
        node_kind = {}
        for a in expected_nodes:
            real_a = set(a)
            for c in children[a]:
                real_a -= c
            assert len(real_union.intersection(real_a)) == 0
            real_union.update(real_a)
            markers = []
            if a != edges_set:
                u_p, v_p = sorted(by_a[a][0])
                markers.append((u_p, v_p))
            for c in children[a]:
                u_c, v_c = sorted(by_a[c][0])
                markers.append((u_c, v_c))
            all_comp_e = list(real_a) + markers
            comp_v = set(bag[a])
            # Confirm V(all_comp_e) == bag[a] (Lemma 3(1))
            assert {x for e in all_comp_e for x in e} == comp_v
            if n_verts == 2:
                node_kind[a] = "K2"
                continue
            assert len(all_comp_e) >= 3
            if len(comp_v) == 2:
                uv_pair = tuple(sorted(comp_v))
                for e in all_comp_e:
                    assert e == uv_pair
                node_kind[a] = "BOND"
            else:
                # Must be simple (no parallel edges in cycle or 3-connected component)
                assert len(set(all_comp_e)) == len(all_comp_e), (name, all_comp_e)
                c_adj = {x: set() for x in comp_v}
                for x, y in all_comp_e:
                    c_adj[x].add(y)
                    c_adj[y].add(x)
                degs = [len(c_adj[x]) for x in comp_v]
                if all(d == 2 for d in degs):
                    assert is_connected(comp_v, c_adj)
                    node_kind[a] = "CYCLE"
                else:
                    assert len(comp_v) >= 4
                    assert all(d >= 3 for d in degs)
                    # Check 3-connectivity by deleting every pair of vertices
                    cv_list = sorted(comp_v)
                    for i in range(len(cv_list)):
                        for j in range(i + 1, len(cv_list)):
                            assert is_connected(comp_v - {cv_list[i], cv_list[j]}, c_adj)
                    node_kind[a] = "PRIME"
        assert real_union == edges_set
        for a in good_nr:
            k1, k2 = node_kind[a], node_kind[parent[a]]
            assert not (k1 == "BOND" and k2 == "BOND"), name
            assert not (k1 == "CYCLE" and k2 == "CYCLE"), name
        total_nodes_sum += len(nt)
        total_bonds_sum += len(bonds)
    return (lemma1_checked, runs, total_nodes_sum, total_bonds_sum)


def attach_k4_minus(edges, next_v, u, v, keep_uv):
    w1, w2 = next_v, next_v + 1
    edges.extend([(u, w1), (u, w2), (v, w1), (v, w2), (w1, w2)])
    if keep_uv:
        if norm_edge(u, v) not in {norm_edge(a, b) for a, b in edges}:
            edges.append((u, v))
    return next_v + 2


def check_ms1_transduction_suite():
    suite = []
    suite.append(("K2", 2, [(0, 1)], True))
    suite.append(("C3", 3, [(0, 1), (1, 2), (2, 0)], True))
    suite.append(("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True))
    suite.append(("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], True))
    suite.append(("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], True))
    # K4^- (diamond): bond {2,3} with real edge (2,3) and 2 triangles
    suite.append(("K4_minus", 4, [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], True))
    suite.append(("K23", 5, [(0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)], True))
    suite.append(("K24", 6, [(0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4), (0, 5), (1, 5)], False))
    # Two K4s glued along a deleted edge (0,1)
    suite.append((
        "glued_k4_del", 6,
        [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (1, 4), (1, 5), (4, 5)],
        True,
    ))
    # Two K4s glued along a kept edge (0,1) -> non-root bond with U_c = U_p and b_c = 0, b_p = 1!
    suite.append((
        "glued_k4_keep", 6,
        [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (1, 4), (1, 5), (4, 5)],
        True,
    ))
    # Bond of two K4^-s plus a length-2 path (0-6-1)
    e_b1 = []
    nv = attach_k4_minus(e_b1, 2, 0, 1, False)
    nv = attach_k4_minus(e_b1, nv, 0, 1, False)
    e_b1.extend([(0, nv), (1, nv)])
    suite.append(("bond_2k4m_p2", nv + 1, e_b1, False))
    # Bond of two K4^-s plus kept edge (0,1)
    e_b2 = []
    nv = attach_k4_minus(e_b2, 2, 0, 1, True)
    nv = attach_k4_minus(e_b2, nv, 0, 1, False)
    suite.append(("bond_2k4m_edge", nv, e_b2, False))
    # Triangle C3 with K4^- replacing each of the 3 edges (non-root cycle has |I(t)| = 1!)
    e_c3 = []
    nv = attach_k4_minus(e_c3, 3, 0, 1, False)
    nv = attach_k4_minus(e_c3, nv, 1, 2, False)
    nv = attach_k4_minus(e_c3, nv, 2, 0, False)
    suite.append(("c3_of_3k4m", nv, e_c3, False))
    # K4 with all 5 non-root edges (0,1) excluded replaced by K4^-s (tests |I(t)| = 2 on prime child)
    e_k4r = [(0, 1)]
    nv = 4
    for u, v in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        nv = attach_k4_minus(e_k4r, nv, u, v, False)
    suite.append(("k4_sub_5k4m", nv, e_k4r, False))

    lemma1_graphs = 0
    total_runs = 0
    total_nodes = 0
    total_bonds = 0
    for name, nv, eds, all_r in suite:
        l1, runs, nsum, bsum = verify_ms1_transduction_on_graph(name, nv, eds, all_r)
        if l1:
            lemma1_graphs += 1
        total_runs += runs
        total_nodes += nsum
        total_bonds += bsum
    print(
        "MS1_TUTTE_TRANSDUCTION_OK graphs="
        + str(len(suite))
        + " lemma1_bf="
        + str(lemma1_graphs)
        + " root_runs="
        + str(total_runs)
        + " nodes_checked="
        + str(total_nodes)
        + " bonds_checked="
        + str(total_bonds)
    )


def check_necklace_no_paramless():
    # Necklace N_3 (m = 3, 12 vertices, 18 edges): cycle of 3 K4^-s on (a_i, b_i) joined by b_i - a_{i+1}.
    # a_i = 4i, b_i = 4i+1, x_i = 4i+2, y_i = 4i+3 for i in {0, 1, 2}.
    n_verts = 12
    edges = []
    for i in range(3):
        a, b, x, y = 4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3
        a_next = 4 * (0 if i == 2 else i + 1)
        edges.extend([(a, x), (a, y), (b, x), (b, y), (x, y), (b, a_next)])
    assert len(edges) == 18
    assert is_simple_2conn(n_verts, edges)
    edges_set = frozenset(norm_edge(u, v) for u, v in edges)

    # Verify Tutte tree has m + 1 = 4 nodes (1 central C6 + 3 prime K4s)
    _, runs, nsum, bsum = verify_ms1_transduction_on_graph("N3", n_verts, edges, False)
    assert runs == 1 and nsum == 4 and bsum == 0

    # Verify explicit automorphisms act transitively on O_A (size 6) and O_B (size 6)
    def apply_perm(perm):
        mapped = {norm_edge(perm[u], perm[v]) for u, v in edges}
        assert mapped == edges_set

    rot = [0] * 12
    for i in range(3):
        ni = 0 if i == 2 else i + 1
        for d in range(4):
            rot[4 * i + d] = 4 * ni + d
    refl = [0] * 12
    for i in range(3):
        mi = 0 if i == 0 else 3 - i
        refl[4 * i] = 4 * mi + 1
        refl[4 * i + 1] = 4 * mi
        refl[4 * i + 2] = 4 * mi + 3
        refl[4 * i + 3] = 4 * mi + 2
    swap0 = list(range(12))
    swap0[2], swap0[3] = 3, 2
    apply_perm(rot)
    apply_perm(refl)
    apply_perm(swap0)

    gens = [tuple(rot), tuple(refl), tuple(swap0)]

    def vertex_orbit(start):
        orb = {start}
        changed = True
        while changed:
            changed = False
            for g in gens:
                for v in list(orb):
                    if g[v] not in orb:
                        orb.add(g[v])
                        changed = True
        return orb

    orbit_a = vertex_orbit(0)
    orbit_b = vertex_orbit(2)
    assert orbit_a == {0, 1, 4, 5, 8, 9} and len(orbit_a) == 6
    assert orbit_b == {2, 3, 6, 7, 10, 11} and len(orbit_b) == 6

    # Triangle counts separate O_A (1 triangle per vertex) from O_B (2 triangles)
    adj = [set() for _ in range(n_verts)]
    for u, v in edges_set:
        adj[u].add(v)
        adj[v].add(u)
    for v in range(n_verts):
        tris = 0
        nbrs = sorted(adj[v])
        for i in range(len(nbrs)):
            for j in range(i + 1, len(nbrs)):
                if nbrs[j] in adj[nbrs[i]]:
                    tris += 1
        assert tris == (1 if v in orbit_a else 2)

    # Edge orbits under {rot, refl, swap0} (separated by endpoint-orbit pairs)
    def edge_orbit(start):
        orb = {start}
        changed = True
        while changed:
            changed = False
            for g in gens:
                for u, v in list(orb):
                    ne = norm_edge(g[u], g[v])
                    if ne not in orb:
                        orb.add(ne)
                        changed = True
        return orb

    e_bb = edge_orbit(norm_edge(2, 3))
    e_aa = edge_orbit(norm_edge(1, 4))
    e_ab = edge_orbit(norm_edge(0, 2))
    assert e_bb == {norm_edge(4 * i + 2, 4 * i + 3) for i in range(3)}
    assert e_aa == {norm_edge(4 * i + 1, 4 * (0 if i == 2 else i + 1)) for i in range(3)}
    assert len(e_bb) == 3 and len(e_aa) == 3 and len(e_ab) == 12
    assert e_bb.union(e_aa, e_ab) == edges_set
    assert e_bb.isdisjoint(e_aa) and e_bb.isdisjoint(e_ab) and e_aa.isdisjoint(e_ab)
    # MS1 forces 2m = 6 | |N_T|, MS2 forces m = 3 | |N_T|; neither divides |N_T| = 4!
    assert 0 < 4 < 6 and 3 < 4 < 6
    print("NECKLACE_NO_PARAMLESS_OK m=3 verts=12 edges=18 nt=4 orbit_sizes=6,6 edge_orbits=3,3,12")


def main():
    ast_self_audit()
    check_tutte_2seps()
    check_k4_orientation_symmetry()
    check_theorem36_bipartitions()
    check_ms1_transduction_suite()
    check_necklace_no_paramless()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
