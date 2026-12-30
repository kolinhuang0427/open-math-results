"""Pure-integer verification of the exact IFF characterization of generalized
line graphs L(H, f) with competition number k(L(H, f)) = 1
(Boram Park and Yoshio Sano, DMTCS Vol. 14:2, 2012, pp. 1-10, Section 3, p. 9).

Strict whitelist: imports ['ast', 'sys'], exact integer Add/Sub/Mult only,
no augmented assignments, no floats/divisions/mods/powers/shifts/bitwise ops.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    imp = sorted(imports)
    assert imp == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == ["Not", "USub"]
    assert fconsts == 0
    assert open_calls == 1
    return imp, sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def build_glg(h_verts, h_edges, f_map):
    verts = []
    ev = []
    for u, v in h_edges:
        e = (u, v) if u < v else (v, u)
        verts.append(e)
        ev.append(e)
    cp_map = {}
    for v in sorted(h_verts):
        m = f_map.get(v, 0)
        if m > 0:
            grp = []
            for i in range(m):
                a = ("x", v, i)
                b = ("y", v, i)
                verts.append(a)
                verts.append(b)
                grp.append((a, b))
            cp_map[v] = grp
    idx = {verts[i]: i for i in range(len(verts))}
    n = len(verts)
    adj = [set() for _ in range(n)]

    def ae(a, b):
        ia, ib = idx[a], idx[b]
        if ia != ib:
            adj[ia].add(ib)
            adj[ib].add(ia)

    for i in range(len(ev)):
        u1, v1 = ev[i]
        for j in range(i + 1, len(ev)):
            u2, v2 = ev[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                ae(ev[i], ev[j])
    for v, grp in cp_map.items():
        all_q = []
        for a, b in grp:
            all_q.append(a)
            all_q.append(b)
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                a1, b1 = grp[i]
                a2, b2 = grp[j]
                ae(a1, a2)
                ae(a1, b2)
                ae(b1, a2)
                ae(b1, b2)
        for e in ev:
            if e[0] == v or e[1] == v:
                for qv in all_q:
                    ae(e, qv)
    return n, [frozenset(s) for s in adj], verts


def is_simplicial(v, adj):
    nb = adj[v]
    for u in nb:
        if not (nb - {u}).issubset(adj[u]):
            return False
    return True


def maximal_cliques_in(adj, allowed):
    out = []

    def bk(r, p, x):
        if not p and not x:
            out.append(frozenset(r))
            return
        cand_piv = p.union(x)
        piv = None
        best = -1
        for u in cand_piv:
            cnt = len(p.intersection(adj[u]))
            if cnt > best:
                best = cnt
                piv = u
        branch = list(p - adj[piv])
        for v in branch:
            nb = adj[v]
            bk(r.union({v}), p.intersection(nb), x.intersection(nb))
            p = p - {v}
            x = x.union({v})

    bk(set(), set(allowed), set())
    return out


def clique_edges(clq):
    lst = sorted(clq)
    out = set()
    for i in range(len(lst)):
        a = lst[i]
        for j in range(i + 1, len(lst)):
            out.add((a, lst[j]))
    return out


def verify_dag_competition(n, adj, wit, num_iso):
    tot = n + num_iso
    arcs = []
    for target, clq in wit:
        t = target
        for u in clq:
            arcs.append((u, t))
    indeg = [0] * tot
    out = [[] for _ in range(tot)]
    in_nb = [[] for _ in range(tot)]
    for u, v in arcs:
        out[u].append(v)
        in_nb[v].append(u)
        indeg[v] = indeg[v] + 1
    q = [v for v in range(tot) if indeg[v] == 0]
    head = 0
    while head < len(q):
        u = q[head]
        head = head + 1
        for w in out[u]:
            indeg[w] = indeg[w] - 1
            if indeg[w] == 0:
                q.append(w)
    if head != tot:
        return False
    ce = set()
    for x in range(tot):
        nb = in_nb[x]
        for i in range(len(nb)):
            for j in range(i + 1, len(nb)):
                a, b = nb[i], nb[j]
                if a != b:
                    ce.add((a, b) if a < b else (b, a))
    ge = set()
    for u in range(n):
        for v in adj[u]:
            if u < v:
                ge.add((u, v))
    return ce == ge


def exact_k_le_1(n, adj):
    """Independent exact reverse-topological solver for k(G) <= 1."""
    all_e = set()
    for u in range(n):
        for v in adj[u]:
            if u < v:
                all_e.add((u, v))
    if not all_e:
        return True, []
    all_v = frozenset(range(n))
    all_ef = frozenset(all_e)
    memo_fail = set()

    def dfs(rem, uncov):
        if not uncov:
            return []
        if not rem:
            return None
        key = (rem, uncov)
        if key in memo_fail:
            return None
        ready = []
        for v in rem:
            ok = True
            for a, b in uncov:
                if a == v or b == v:
                    ok = False
                    break
            if ok:
                ready.append(v)
        if not ready:
            memo_fail.add(key)
            return None
        tried = []
        ready.sort(key=lambda v: (len(adj[v].intersection(rem)), v))
        for v in ready:
            nb_r = adj[v].intersection(rem)
            cnb_r = adj[v].union({v}).intersection(rem)
            dup = False
            for u in tried:
                if adj[u].intersection(rem) == nb_r:
                    dup = True
                    break
                if adj[u].union({u}).intersection(rem) == cnb_r:
                    dup = True
                    break
            if dup:
                continue
            tried.append(v)
            nrem = rem - {v}
            scored = []
            for clq in maximal_cliques_in(adj, nrem):
                ce = clique_edges(clq).intersection(uncov)
                if ce:
                    scored.append((len(ce), clq, ce))
            scored.sort(key=lambda item: item[0], reverse=True)
            for _, clq, ce in scored:
                res = dfs(nrem, uncov - ce)
                if res is not None:
                    return [(v, tuple(sorted(clq)))] + res
        memo_fail.add(key)
        return None

    iso = [v for v in range(n) if not adj[v]]
    if not iso:
        simp = [v for v in range(n) if is_simplicial(v, adj)]
        if not simp:
            return False, None
        seen_cz = set()
        for v0 in simp:
            cz = adj[v0].union({v0})
            if cz in seen_cz:
                continue
            seen_cz.add(cz)
            res = dfs(all_v, all_ef - clique_edges(cz))
            if res is not None:
                return True, [(n, tuple(sorted(cz)))] + res
        return False, None
    for cz in maximal_cliques_in(adj, all_v):
        ce = clique_edges(cz)
        if not ce:
            continue
        res = dfs(all_v, all_ef - ce)
        if res is not None:
            return True, [(n, tuple(sorted(cz)))] + res
    return False, None


def exact_k_eq_0(n, adj):
    """Exact check for k(G) == 0."""
    all_e = set()
    for u in range(n):
        for v in adj[u]:
            if u < v:
                all_e.add((u, v))
    if not all_e:
        return True
    all_v = frozenset(range(n))
    all_ef = frozenset(all_e)
    memo_fail = set()

    def dfs(rem, uncov):
        if not uncov:
            return True
        key = (rem, uncov)
        if key in memo_fail:
            return False
        ready = []
        for v in rem:
            ok = True
            for a, b in uncov:
                if a == v or b == v:
                    ok = False
                    break
            if ok:
                ready.append(v)
        if not ready:
            memo_fail.add(key)
            return False
        for v in ready:
            nrem = rem - {v}
            for clq in maximal_cliques_in(adj, nrem):
                ce = clique_edges(clq).intersection(uncov)
                if ce and dfs(nrem, uncov - ce):
                    return True
        memo_fail.add(key)
        return False

    return dfs(all_v, all_ef)


def connected_comp_k(h_verts, h_edges, f_map):
    """Exact O(|V(H)| + |E(H)|) theorem for connected (H, f) -> (k_val, num_iso_contrib)."""
    if not h_edges:
        v = h_verts[0]
        fv = f_map.get(v, 0)
        if fv == 0:
            return None, 0
        if fv == 1:
            return None, 2
        return 2, 0
    if len(h_edges) == 1:
        u, v = h_edges[0]
        fu, fv = f_map.get(u, 0), f_map.get(v, 0)
        if fu == 0 and fv == 0:
            return None, 1
        if fu <= 1 and fv <= 1:
            return 1, 0
        return 2, 0

    adj = {v: set() for v in h_verts}
    for u, v in h_edges:
        adj[u].add(v)
        adj[v].add(u)
    s0 = {v for v in h_verts if f_map.get(v, 0) == 0}
    s1 = {v for v in h_verts if f_map.get(v, 0) == 1}
    s2 = {v for v in h_verts if f_map.get(v, 0) >= 2}
    l0 = {v for v in s0 if len(adj[v]) == 1}

    has_tri_seed = False
    for u in s0:
        if len(adj[u]) != 2:
            continue
        nu = list(adj[u])
        a, b = nu[0], nu[1]
        if (b in adj[a]) and (a in s0) and (b in s0) and (len(adj[a]) == 2 or len(adj[b]) == 2):
            has_tri_seed = True
            break

    if not s2:
        if s1 or l0 or has_tri_seed:
            return 1, 0
        return 2, 0

    for u, v in h_edges:
        if u in s1 and v in s1:
            return 1, 0

    if has_tri_seed:
        return 1, 0

    light = s0.union(s1)
    unseen = set(light)
    while unseen:
        start = unseen.pop()
        comp = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in unseen:
                    unseen.remove(w)
                    comp.add(w)
                    stack.append(w)
        if not comp.intersection(s1.union(l0)):
            continue
        ec = 0
        for u, v in h_edges:
            if u in comp and v in comp:
                ec = ec + 1
        cost = len(comp - s1.union(l0))
        if ec - cost >= 1:
            return 1, 0
    return 2, 0


def theorem_k_glg(h_verts, h_edges, f_map):
    """Exact theorem for any finite simple vertex-weighted graph (H, f)."""
    adj = {v: set() for v in h_verts}
    for u, v in h_edges:
        adj[u].add(v)
        adj[v].add(u)
    unseen = set(h_verts)
    comp_ks = []
    iso_r = 0
    while unseen:
        start = unseen.pop()
        comp = [start]
        stack = [start]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w in unseen:
                    unseen.remove(w)
                    comp.append(w)
                    stack.append(w)
        cset = set(comp)
        c_edges = [(u, v) for u, v in h_edges if u in cset and v in cset]
        ck, ci = connected_comp_k(comp, c_edges, f_map)
        if ck is not None:
            comp_ks.append(ck)
        iso_r = iso_r + ci
    if not comp_ks:
        return 0
    val = min(comp_ks) - iso_r
    return val if val > 0 else 0


def has_thm25_dag(n, adj, z1_in, z2_in):
    """Exhaustive check whether an acyclic digraph D exists with
    C(D) = G union {z1, z2} and fixed N^-_D(z1) = z1_in, N^-_D(z2) = z2_in."""
    all_e = set()
    for u in range(n):
        for v in adj[u]:
            if u < v:
                all_e.add((u, v))
    c1 = clique_edges(z1_in)
    c2 = clique_edges(z2_in)
    if (not c1.issubset(all_e)) or (not c2.issubset(all_e)):
        return False
    all_v = frozenset(range(n))
    uncov0 = frozenset(all_e - c1 - c2)
    memo_fail = set()

    def dfs(rem, uncov):
        if not uncov:
            return True
        key = (rem, uncov)
        if key in memo_fail:
            return False
        ready = []
        for v in rem:
            ok = True
            for a, b in uncov:
                if a == v or b == v:
                    ok = False
                    break
            if ok:
                ready.append(v)
        if not ready:
            memo_fail.add(key)
            return False
        for v in ready:
            nrem = rem - {v}
            for clq in maximal_cliques_in(adj, nrem):
                ce = clique_edges(clq).intersection(uncov)
                if ce and dfs(nrem, uncov - ce):
                    return True
        memo_fail.add(key)
        return False

    return dfs(all_v, uncov0)


def main():
    imp, binops, augops, unops, fconsts, open_calls, nodes = ast_self_audit(sys.argv[0])

    # 1. Exhaustive verification against independent exact solver (n <= 10)
    families = [
        ("K1", [0], []),
        ("K2", [0, 1], [(0, 1)]),
        ("P3", [0, 1, 2], [(0, 1), (1, 2)]),
        ("K3", [0, 1, 2], [(0, 1), (1, 2), (2, 0)]),
        ("P4", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)]),
        ("K13", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)]),
        ("C4", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("paw", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)]),
        ("diam", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3), (2, 3)]),
    ]
    checked_conn = 0
    k0_cnt = 0
    k1_cnt = 0
    k2_cnt = 0
    k2_simp_cnt = 0
    for name, hv, he in families:
        f_map = {}

        def bt(i):
            nonlocal checked_conn, k0_cnt, k1_cnt, k2_cnt, k2_simp_cnt
            if i == len(hv):
                n, adj, _ = build_glg(hv, he, f_map)
                if n > 10:
                    return
                pred_k = theorem_k_glg(hv, he, f_map)
                if n == 0:
                    assert pred_k == 0
                    k0_cnt = k0_cnt + 1
                    checked_conn = checked_conn + 1
                    return
                is_le1, wit = exact_k_le_1(n, adj)
                if is_le1:
                    assert verify_dag_competition(n, adj, wit, 1)
                if pred_k == 0:
                    assert exact_k_eq_0(n, adj), name
                    k0_cnt = k0_cnt + 1
                elif pred_k == 1:
                    assert is_le1 and not exact_k_eq_0(n, adj), name
                    k1_cnt = k1_cnt + 1
                elif pred_k == 2:
                    assert not is_le1, name
                    k2_cnt = k2_cnt + 1
                    if any(is_simplicial(v, adj) for v in range(n)):
                        k2_simp_cnt = k2_simp_cnt + 1
                else:
                    raise AssertionError("bad pred_k")
                checked_conn = checked_conn + 1
                return
            v = hv[i]
            for w in (0, 1, 2):
                f_map[v] = w
                bt(i + 1)

        bt(0)

    # 2. Example 2.9 VoR typo check: Fig. 3 (0,0,2,1) -> k=2 vs body text (0,0,1,2) -> k=1
    assert theorem_k_glg([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {2: 2, 3: 1}) == 2
    assert theorem_k_glg([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {2: 1, 3: 2}) == 1
    n29a, a29a, _ = build_glg([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {2: 2, 3: 1})
    n29b, a29b, _ = build_glg([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {2: 1, 3: 2})
    ok29a, _ = exact_k_le_1(n29a, a29a)
    ok29b, w29b = exact_k_le_1(n29b, a29b)
    assert (not ok29a) and ok29b and verify_dag_competition(n29b, a29b, w29b, 1)

    # 3. Boundary cases (11 k=1, 6 k=2)
    extra_k1 = [
        ("K13_fig4", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)], {3: 2}),
        ("K14_00022", [0, 1, 2, 3, 4], [(0, 1), (0, 2), (0, 3), (0, 4)], {3: 2, 4: 2}),
        ("K15_000222", [0, 1, 2, 3, 4, 5], [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], {3: 2, 4: 2, 5: 2}),
        ("K3+l_0002", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)], {3: 2}),
        ("K3+l_0003", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)], {3: 3}),
        ("K3+2l_00200b", [0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 0), (0, 3), (1, 4)], {2: 2}),
        ("K3+l_0120", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)], {1: 1, 2: 2}),
        ("C4+2l_002000", [0, 1, 2, 3, 4, 5], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 5)], {2: 2}),
        ("P4_0102", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {1: 1, 3: 2}),
        ("K3_112", [0, 1, 2], [(0, 1), (1, 2), (2, 0)], {0: 1, 1: 1, 2: 2}),
        ("K13_0003", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)], {3: 3}),
    ]
    extra_k2 = [
        ("K13_0022", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)], {2: 2, 3: 2}),
        ("K3+l_0020", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)], {2: 2}),
        ("K3+l_0030", [0, 1, 2, 3], [(0, 1), (1, 2), (2, 0), (0, 3)], {2: 3}),
        ("C4+l_00200", [0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)], {2: 2}),
        ("bowtie_h", [0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)], {2: 2}),
        ("K13_2011", [0, 1, 2, 3], [(0, 1), (0, 2), (0, 3)], {0: 2, 2: 1, 3: 1}),
    ]
    for ename, hv, he, fm in extra_k1:
        assert theorem_k_glg(hv, he, fm) == 1, ename
        n, adj, _ = build_glg(hv, he, fm)
        if n <= 10:
            ok, wit = exact_k_le_1(n, adj)
            assert ok and verify_dag_competition(n, adj, wit, 1), ename
    for ename, hv, he, fm in extra_k2:
        assert theorem_k_glg(hv, he, fm) == 2, ename
        n, adj, _ = build_glg(hv, he, fm)
        if n <= 10:
            ok, _ = exact_k_le_1(n, adj)
            assert not ok, ename

    # 4. Constructive acyclic DAG witnesses for n > 10 (K14_00022, K15_000222, K3_112)
    def check_named_wit(hv, he, fm, wit_named):
        n, adj, verts = build_glg(hv, he, fm)
        vidx = {verts[i]: i for i in range(n)}
        vidx["z"] = n
        wit = [(vidx[t], tuple(vidx[u] for u in clq)) for t, clq in wit_named]
        assert verify_dag_competition(n, adj, wit, 1)

    check_named_wit(
        [0, 1, 2, 3, 4],
        [(0, 1), (0, 2), (0, 3), (0, 4)],
        {3: 2, 4: 2},
        [
            ("z", ((0, 1), (0, 2), (0, 3), (0, 4))),
            ((0, 1), ((0, 4), ("y", 4, 0), ("y", 4, 1))),
            ((0, 2), ((0, 4), ("x", 4, 0), ("x", 4, 1))),
            ((0, 4), (("x", 4, 0), ("y", 4, 1))),
            (("x", 4, 0), ((0, 3), ("y", 3, 0), ("y", 3, 1))),
            (("y", 4, 1), ((0, 3), ("x", 3, 0), ("x", 3, 1))),
            ((0, 3), (("y", 4, 0), ("x", 4, 1))),
            (("y", 4, 0), (("x", 3, 0), ("y", 3, 1))),
            (("x", 3, 0), (("y", 3, 0), ("x", 3, 1))),
        ],
    )
    check_named_wit(
        [0, 1, 2, 3, 4, 5],
        [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)],
        {3: 2, 4: 2, 5: 2},
        [
            ("z", ((0, 1), (0, 2), (0, 3), (0, 4), (0, 5))),
            ((0, 1), ((0, 5), ("y", 5, 0), ("y", 5, 1))),
            ((0, 2), ((0, 5), ("x", 5, 0), ("x", 5, 1))),
            ((0, 5), (("x", 5, 0), ("y", 5, 1))),
            (("x", 5, 0), ((0, 4), ("y", 4, 0), ("y", 4, 1))),
            (("y", 5, 1), ((0, 4), ("x", 4, 0), ("x", 4, 1))),
            ((0, 4), (("x", 4, 0), ("y", 4, 1))),
            (("x", 4, 0), ((0, 3), ("y", 3, 0), ("y", 3, 1))),
            (("y", 4, 1), ((0, 3), ("x", 3, 0), ("x", 3, 1))),
            ((0, 3), (("y", 5, 0), ("x", 5, 1))),
            (("y", 5, 0), (("y", 4, 0), ("x", 4, 1))),
            (("x", 5, 1), (("x", 3, 0), ("y", 3, 1))),
            (("y", 4, 0), (("y", 3, 0), ("x", 3, 1))),
        ],
    )
    check_named_wit(
        [0, 1, 2],
        [(0, 1), (1, 2), (2, 0)],
        {0: 1, 1: 1, 2: 2},
        [
            ("z", ((0, 1), (0, 2), ("x", 0, 0))),
            (("x", 0, 0), ((0, 1), (0, 2), ("y", 0, 0))),
            (("y", 0, 0), ((0, 1), (1, 2), ("x", 1, 0))),
            (("x", 1, 0), ((0, 1), (1, 2), ("y", 1, 0))),
            ((0, 1), ((0, 2), (1, 2), ("x", 2, 0), ("x", 2, 1))),
            (("y", 1, 0), ((0, 2), (1, 2), ("y", 2, 0), ("y", 2, 1))),
            ((0, 2), (("x", 2, 0), ("y", 2, 1))),
            ((1, 2), (("y", 2, 0), ("x", 2, 1))),
        ],
    )

    # 5. Disconnected generalized line graphs: max(0, min_i k(G_i) - r)
    disc_cases = [
        ("CP2+K1", [0, 1, 2], [(1, 2)], {0: 2}, 1),
        ("CP2+I2", [0, 1], [], {0: 2, 1: 1}, 0),
        ("CP2+CP2", [0, 1], [], {0: 2, 1: 2}, 2),
        ("CP2+CP2+K1", [0, 1, 2, 3], [(2, 3)], {0: 2, 1: 2}, 1),
        ("K3f2+P3f2", [0, 1, 2, 3, 4, 5], [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5)], {2: 2, 5: 2}, 2),
        ("K3f2+K2", [0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 0), (3, 4)], {2: 2}, 1),
        ("K2f2+K13f2", [0, 1, 2, 3, 4, 5], [(0, 1), (2, 3), (2, 4), (2, 5)], {1: 2, 5: 2}, 1),
        ("I2_only", [0], [], {0: 1}, 0),
        ("empty", [0], [], {}, 0),
    ]
    disc_ok = 0
    for dname, hv, he, fm, exp_k in disc_cases:
        pk = theorem_k_glg(hv, he, fm)
        assert pk == exp_k, dname
        n, adj, _ = build_glg(hv, he, fm)
        if n <= 10:
            if exp_k == 0:
                assert exact_k_eq_0(n, adj), dname
            elif exp_k == 1:
                ok, wit = exact_k_le_1(n, adj)
                assert ok and verify_dag_competition(n, adj, wit, 1) and not exact_k_eq_0(n, adj), dname
            else:
                ok, _ = exact_k_le_1(n, adj)
                assert not ok, dname
        disc_ok = disc_ok + 1

    # 6. Regression checks: Park & Sano (2012) Theorem 2.5 counterexamples
    # (a) Connected nonzero f: H = P3 (0-1-2), f = (0, 0, 2), e = 01 (the f0 in Thm. 2.10(i) proof on f=(1,1,2))
    n25a, a25a, v25a = build_glg([0, 1, 2], [(0, 1), (1, 2)], {2: 2})
    idx25a = {v25a[i]: i for i in range(n25a)}
    assert not has_thm25_dag(n25a, a25a, {idx25a[(0, 1)]}, {idx25a[(0, 1)], idx25a[(1, 2)]})
    # (b) Disconnected f == 0: H = K2 disjoint C4, f == 0, e = 01 in K2
    n25b, a25b, v25b = build_glg([0, 1, 2, 3, 4, 5], [(0, 1), (2, 3), (3, 4), (4, 5), (5, 2)], {})
    idx25b = {v25b[i]: i for i in range(n25b)}
    assert not has_thm25_dag(n25b, a25b, {idx25b[(0, 1)]}, {idx25b[(0, 1)]})

    print(
        "AST_SELF_AUDIT=PASS imports=" + str(imp)
        + " binops=" + str(binops)
        + " augops=" + str(augops)
        + " unops=" + str(unops)
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )
    print(
        "CLEAN_PARK12_GLG_COMP1_OK conn_checked=" + str(checked_conn)
        + " k0=" + str(k0_cnt)
        + " k1=" + str(k1_cnt)
        + " k2=" + str(k2_cnt)
        + " k2_simp=" + str(k2_simp_cnt)
        + " extra=" + str(len(extra_k1) + len(extra_k2))
        + " wits=3 disc=" + str(disc_ok)
        + " ex29_typo=verified"
        + " thm25_cex=2"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
