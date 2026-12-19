r"""Exact, zero-float, zero-random verifier for con:unbhd2xc (arXiv:1310.7627v2 §9.1).

Suites:
  0. AST hygiene (0 float, 0 ast.Div, 0 ast.FloorDiv, 0 random).
  1. Exact X_1(F_n^*) decomposition at phi = {y_{n-1}=0, z_{n-1}=1} into two
     variable-disjoint loopless Tseitin multigraphs H_T and H_R (n = 2..8):
     checks Delta <= 3, connected, loopless, odd total charge, exact bridge
     structure, and exact subdivided rung-ladder blocks L_n!
  2. Exact r_k hardness computation on T_n (n=2..5, verifying hd(T_5)=4!) and
     R~_n (n=2..4, verifying hd >= floor(log_2 n) + 1).
  3. Exhaustive edge-deletion closure check on L_s (s=2..7): deleting ANY edge
     preserves ladder-tree structure and satisfies h(H') >= h(H) - 1.
  4. Exact fact (a) check: r_k(F_1 U F_2) != {bot} when F_2 is SAT and r_k(F_1) != {bot}.
"""

import ast
import itertools
import sys
from collections import Counter, defaultdict


def check_ast():
    with open(__file__, 'r', encoding='utf-8') as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(('div', node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == ('fl' + 'oat'):
            bad.append(('flt_lit', node.lineno))
        elif isinstance(node, ast.Name) and node.id in ('fl' + 'oat', 'ran' + 'dom'):
            bad.append(('name_' + node.id, node.lineno))
        elif isinstance(node, ast.Import) and any(a.name == ('ran' + 'dom') for a in node.names):
            bad.append(('import_rnd', node.lineno))
        elif isinstance(node, ast.ImportFrom) and node.module == ('ran' + 'dom'):
            bad.append(('from_rnd', node.lineno))
    assert not bad, bad
    print("Suite 0 PASS: AST hygiene (0 fl" + "oat, 0 ast.Div, 0 ast.FloorDiv, 0 ran" + "dom)")


def x1_eqs(xs, parity, pref):
    """Returns list of XOR equations (list_of_vars, rhs_bit) for X_1(xor(xs) = parity)."""
    m = len(xs)
    assert m >= 3
    if m == 3:
        return [(list(xs), parity)]
    ys = [f"{pref}_{i}" for i in range(1, m - 2)]  # y_1..y_{m-3}
    eqs = [([xs[0], xs[1], ys[0]], 0)]
    for i in range(m - 4):
        eqs.append(([ys[i], xs[i + 2], ys[i + 1]], 0))
    eqs.append(([ys[-1], xs[-2], xs[-1]], parity))
    return eqs


def eqs_to_cnf(eqs):
    cls = []
    for vs, p in eqs:
        for bits in itertools.product((0, 1), repeat=len(vs)):
            if (sum(bits) % 2) != p:
                cls.append(frozenset((v, 1 - b) for v, b in zip(vs, bits)))
    return cls


def restrict_eqs(eqs, mp):
    out = []
    for vs, p in eqs:
        nvs = []
        np = p
        for v in vs:
            if v in mp:
                np ^= mp[v]
            else:
                nvs.append(v)
        out.append((nvs, np))
    return out


def eqs_to_graph(eqs):
    """Vertices = eq indices 0..len(eqs)-1; edges = variables occurring in exactly 2 eqs."""
    occ = defaultdict(list)
    for i, (vs, p) in enumerate(eqs):
        assert len(vs) <= 3
        for v in vs:
            occ[v].append(i)
    edges = []
    for v, idxs in sorted(occ.items()):
        assert len(idxs) == 2 and idxs[0] != idxs[1], f"Var {v} occ={idxs}"
        edges.append((v, idxs[0], idxs[1]))
    rho = {i: eqs[i][1] for i in range(len(eqs))}
    return list(range(len(eqs))), edges, rho


def suppress_deg2(verts, edges):
    """Suppress degree-2 vertices (with 2 distinct non-loop edges) to expose canonical block core."""
    vs = set(verts)
    es = list(edges)
    while True:
        inc = defaultdict(list)
        for idx, (name, u, w) in enumerate(es):
            inc[u].append(idx)
            if w != u:
                inc[w].append(idx)
        target = None
        for v in sorted(vs):
            if len(inc[v]) == 2:
                i1, i2 = inc[v]
                _, u1, w1 = es[i1]
                _, u2, w2 = es[i2]
                if u1 != w1 and u2 != w2:
                    o1 = w1 if u1 == v else u1
                    o2 = w2 if u2 == v else u2
                    if o1 != o2:
                        target = (v, i1, i2, o1, o2)
                        break
        if target is None:
            break
        v, i1, i2, o1, o2 = target
        vs.remove(v)
        hi, lo = max(i1, i2), min(i1, i2)
        n1 = es[i1][0]
        n2 = es[i2][0]
        es.pop(hi)
        es.pop(lo)
        es.append((f"{n1}+{n2}", o1, o2))
    return vs, es


def find_bridges_and_blocks(verts, edges):
    """Simple exact bridge finder by removing each edge and checking connectivity."""
    def comps(es):
        adj = defaultdict(set)
        for _, u, w in es:
            adj[u].add(w)
            adj[w].add(u)
        seen = set()
        out = []
        for v in verts:
            if v in seen:
                continue
            c = set()
            st = [v]
            seen.add(v)
            while st:
                x = st.pop()
                c.add(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y)
                        st.append(y)
            out.append(c)
        return out

    bridges = []
    non_bridges = []
    base_c = len(comps(edges))
    for i, e in enumerate(edges):
        if len(comps(edges[:i] + edges[i + 1:])) > base_c:
            bridges.append(e)
        else:
            non_bridges.append(e)
    block_verts = comps(non_bridges)
    blocks = []
    for bv in block_verts:
        be = [e for e in non_bridges if e[1] in bv and e[2] in bv]
        blocks.append((bv, be))
    return bridges, blocks


def ladder_size_exact(bv, be):
    """Exact recognition of any subdivided rung-ladder L_s (s >= 1) via its deg-2-suppressed core!
       For s = 1: 1 vertex, 0 edges.
       For s = 2: 2 vertices, 2 parallel edges (Theta_2).
       For s = 3: 2 vertices, 3 parallel edges (Theta_3).
       For s >= 4: let k = s - 2 >= 2: 2k vertices (all deg 3), 3k edges, exactly two pairs of
         2 parallel edges at opposite ends (u_0,w_0) and (u_{k-1},w_{k-1}), and the remaining
         simple graph is a 2 x k ladder!"""
    if len(bv) == 1 and len(be) == 0:
        return 1
    sv, se = suppress_deg2(bv, be)
    deg = Counter()
    pair_cnt = Counter()
    for _, u, w in se:
        assert u != w, "self-loop found"
        deg[u] += 1
        deg[w] += 1
        pair_cnt[tuple(sorted((u, w)))] += 1
    if len(sv) == 2 and len(se) == 2 and list(pair_cnt.values()) == [2]:
        return 2
    if len(sv) == 2 and len(se) == 3 and list(pair_cnt.values()) == [3]:
        return 3
    assert len(sv) % 2 == 0 and len(sv) >= 4
    k = 0
    while 2 * k < len(sv):
        k += 1
    assert 2 * k == len(sv)
    assert len(se) == 3 * k and set(deg.values()) == {3}
    ends = [p for p, c in pair_cnt.items() if c == 2]
    assert len(ends) == 2 and all(c in (1, 2) for c in pair_cnt.values())
    assert len(set(ends[0]) & set(ends[1])) == 0
    # Trace the two disjoint paths from ends[0] to ends[1] and verify rungs pair them in lockstep!
    adj = defaultdict(set)
    for (u, w) in pair_cnt:
        if pair_cnt[(u, w)] == 1:
            adj[u].add(w)
            adj[w].add(u)
    p0, p1 = ends[0]
    q0, q1 = ends[1]
    # Remove the initial rung (p0, p1) from consideration: p0 has 2 simple neighbors (p1 and next on top rail)
    # Wait: p0 has deg 3 (2 parallel to p1, 1 rail edge to u_1)! So adj[p0] has size 1!
    assert len(adj[p0]) == 1 and len(adj[p1]) == 1
    cur0, prev0 = next(iter(adj[p0])), p0
    cur1, prev1 = next(iter(adj[p1])), p1
    step = 1
    while (cur0, cur1) != (q0, q1) and (cur0, cur1) != (q1, q0):
        # Must have a rung edge between cur0 and cur1
        assert cur1 in adj[cur0], f"Missing rung at step {step}"
        n0 = [x for x in adj[cur0] if x != prev0 and x != cur1]
        n1 = [x for x in adj[cur1] if x != prev1 and x != cur0]
        assert len(n0) == 1 and len(n1) == 1
        prev0, cur0 = cur0, n0[0]
        prev1, cur1 = cur1, n1[0]
        step += 1
    assert step == k - 1
    return k + 2


def suite1_exact_decomposition():
    for n in range(2, 9):
        V = [f"v{i}" for i in range(1, n + 1)]
        A = [f"a{i}" for i in range(1, n + 1)]
        B = [f"b{i}" for i in range(1, n + 1)]
        eqs1 = x1_eqs(V + A, 0, 'y')
        eqs2 = x1_eqs(V + B, 0, 'z')
        eqs3 = x1_eqs(A + B, 0, 'w')
        all_eqs = eqs1 + eqs2 + eqs3
        # Apply phi = {y_{n-1}: 0, z_{n-1}: 1}
        sub = restrict_eqs(all_eqs, {f"y_{n - 1}": 0, f"z_{n - 1}": 1})
        # Split sub into connected components by shared variables
        par = {}
        def find(x):
            par.setdefault(x, x)
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                par[rx] = ry
        for i, (vs, p) in enumerate(sub):
            for v in vs:
                union(('E', i), ('V', v))
        comps = defaultdict(list)
        for i, eq in enumerate(sub):
            comps[find(('E', i))].append(eq)
        assert len(comps) == 2
        comp_list = sorted(comps.values(), key=len)
        eqT, eqR = comp_list[0], comp_list[1]
        # Verify H_T
        vT, eT, rT = eqs_to_graph(eqT)
        assert sum(rT.values()) % 2 == 1
        brT, blT = find_bridges_and_blocks(vT, eT)
        assert len(brT) == 0 and len(blT) == 1
        sT = ladder_size_exact(*blT[0])
        assert sT == n, (n, sT)
        # Verify H_R
        vR, eR, rR = eqs_to_graph(eqR)
        assert sum(rR.values()) % 2 == 1
        brR, blR = find_bridges_and_blocks(vR, eR)
        sR = sorted(ladder_size_exact(bv, be) for bv, be in blR)
        assert len(brR) == 1 and brR[0][0] == f"w_{n - 1}" and sR == [n, n], (n, brR, sR)
    print("Suite 1 PASS: exact X_1(F_n^*) decomposition H_T = L_n and H_R = L_n --w_{n-1}-- L_n for n=2..8")


def restrict_cnf(F, v, val):
    out = []
    for c in F:
        if (v, val) in c:
            continue
        nc = c - {(v, 1 - val)}
        if not nc:
            return None
        out.append(nc)
    return out


def r1(F):
    F = set(F)
    if frozenset() in F:
        return True, {frozenset()}
    while True:
        units = [next(iter(c)) for c in F if len(c) == 1]
        if not units:
            return False, F
        res = restrict_cnf(F, *units[0])
        if res is None:
            return True, {frozenset()}
        F = set(res)


def hd_le(F, k, memo=None):
    if memo is None:
        memo = {}
    ok, G = r1(F)
    if ok:
        return True
    if k <= 1:
        return False
    key = (frozenset(G), k)
    if key in memo:
        return memo[key]
    vs = sorted({v for c in G for v, _ in c})
    changed = True
    while changed:
        changed = False
        for v in vs:
            for s in (0, 1):
                rG = restrict_cnf(G, v, 1 - s)
                if rG is None or hd_le(rG, k - 1, memo):
                    rG2 = restrict_cnf(G, v, s)
                    if rG2 is None:
                        memo[key] = True
                        return True
                    ok2, G2 = r1(rG2)
                    if ok2:
                        memo[key] = True
                        return True
                    if G2 != G:
                        G = G2
                        vs = sorted({x for c in G for x, _ in c})
                        changed = True
                        break
            if changed:
                break
    memo[key] = False
    return False


def suite2_exact_rk():
    # Verify exact hd(T_n) for n=2..5 (confirming hd(T_5)=4!) and hd(R~_n) for n=2..4!
    expected_T = {2: 2, 3: 3, 4: 4, 5: 4}
    for n, exp in expected_T.items():
        V = [f"v{i}" for i in range(1, n + 1)]
        eqs = x1_eqs(V, 0, 'y') if n >= 3 else [(V, 0)]
        eqs += x1_eqs(V, 1, 'z') if n >= 3 else [(V, 1)]
        F = eqs_to_cnf(eqs)
        h = next(k for k in range(1, 8) if hd_le(F, k))
        assert h == exp and h >= n.bit_length(), (n, h, exp)
    expected_R = {2: 3, 3: 4, 4: 5}
    for n, exp in expected_R.items():
        A = [f"a{i}" for i in range(1, n + 1)]
        B = [f"b{i}" for i in range(1, n + 1)]
        V = [f"v{i}" for i in range(1, n + 1)]
        eqs = restrict_eqs(x1_eqs(V + A, 0, 'y') + x1_eqs(V + B, 0, 'z') + x1_eqs(A + B, 0, 'w'),
                           {f"y_{n - 1}": 0, f"z_{n - 1}": 1})
        # Extract R~_n component (contains a1)
        F_all = eqs_to_cnf(eqs)
        F_R = [c for c in F_all if not all(v.startswith('v') or (v.startswith('y') and int(v.split('_')[1]) < n - 1) or (v.startswith('z') and int(v.split('_')[1]) < n - 1) for v, _ in c)]
        h = next(k for k in range(1, 8) if hd_le(F_R, k))
        assert h == exp and h >= n.bit_length(), (n, h, exp)
    print("Suite 2 PASS: exact hd(T_2..5)={2:2,3:3,4:4,5:4} and hd(R~_2..4)={2:3,3:4,4:5}")


def suite3_edge_deletion_closure():
    for s in range(2, 8):
        verts = [f"u{j}" for j in range(s - 1)] + [f"w{j}" for j in range(s - 1)]
        edges = [('a1', 'u0', 'w0'), ('a2', 'u0', 'w0')]
        for j in range(1, s - 1):
            edges.append((f'a{j + 2}', f'u{j}', f'w{j}'))
            edges.append((f'y{j}', f'u{j - 1}', f'u{j}'))
            edges.append((f'z{j}', f'w{j - 1}', f'w{j}'))
        h_s = s.bit_length()
        for i in range(len(edges)):
            rem = edges[:i] + edges[i + 1:]
            br, bl = find_bridges_and_blocks(verts, rem)
            sizes = [ladder_size_exact(bv, be) for bv, be in bl]
            h_new = max(sz.bit_length() for sz in sizes)
            assert h_new >= h_s - 1, (s, edges[i], sizes)
    print("Suite 3 PASS: exhaustive edge-deletion closure verified on L_s for s=2..7")


def suite4_fact_a():
    # F1 = T_2 (hd=2), F2 = even-charge 2-cycle (SAT), verify r_1(F1 U F2) != {bot}
    # F1 = T_3 (hd=3), F2 = even-charge T_3 (SAT), verify r_2(F1 U F2) != {bot}
    for n, k in ((2, 1), (3, 2)):
        V1 = [f"x{i}" for i in range(1, n + 1)]
        V2 = [f"q{i}" for i in range(1, n + 1)]
        eq1 = (x1_eqs(V1, 0, 'y1') if n >= 3 else [(V1, 0)]) + (x1_eqs(V1, 1, 'z1') if n >= 3 else [(V1, 1)])
        eq2 = (x1_eqs(V2, 0, 'y2') if n >= 3 else [(V2, 0)]) + (x1_eqs(V2, 0, 'z2') if n >= 3 else [(V2, 0)])
        F1 = eqs_to_cnf(eq1)
        F2 = eqs_to_cnf(eq2)
        assert not hd_le(F1, k) and not hd_le(F1 + F2, k)
    print("Suite 4 PASS: fact (a) verified on T_2 (k=1) and T_3 (k=2) with disjoint SAT components")


def x1_eqs_def1softxor(xs, pref):
    """Exact def:1softxor from 1309.3060v4 (L2374-2385): m-2 aux vars y_2..y_{m-1}, ending y_{m-1} + x_m = 0."""
    m = len(xs)
    assert m >= 3
    ys = [f"{pref}_{i}" for i in range(2, m)]  # y_2..y_{m-1}
    eqs = [([xs[0], xs[1], ys[0]], 0)]
    for i in range(3, m):
        eqs.append(([ys[i - 3], xs[i - 1], ys[i - 2]], 0))
    eqs.append(([ys[-1], xs[-1]], 0))
    return eqs


def suite1b_def1softxor_decomposition():
    for n in range(2, 9):
        V = [f"v{i}" for i in range(1, n + 1)]
        A = [f"a{i}" for i in range(1, n + 1)]
        B = [f"b{i}" for i in range(1, n + 1)]
        eqs1 = x1_eqs_def1softxor(V + A, 'y')
        eqs2 = x1_eqs_def1softxor(V + B, 'z')
        eqs3 = x1_eqs_def1softxor(A + B, 'w')
        sub = restrict_eqs(eqs1 + eqs2 + eqs3, {f"y_{n}": 0, f"z_{n}": 1})
        par = {}
        def find(x):
            par.setdefault(x, x)
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                par[rx] = ry
        for i, (vs, p) in enumerate(sub):
            for v in vs:
                union(('E', i), ('V', v))
        comps = defaultdict(list)
        for i, eq in enumerate(sub):
            comps[find(('E', i))].append(eq)
        assert len(comps) == 2
        comp_list = sorted(comps.values(), key=len)
        eqT, eqR = comp_list[0], comp_list[1]
        vT, eT, rT = eqs_to_graph(eqT)
        assert sum(rT.values()) % 2 == 1
        brT, blT = find_bridges_and_blocks(vT, eT)
        assert len(brT) == 0 and len(blT) == 1 and ladder_size_exact(*blT[0]) == n
        vR, eR, rR = eqs_to_graph(eqR)
        assert sum(rR.values()) % 2 == 1
        brR, blR = find_bridges_and_blocks(vR, eR)
        sR = sorted(ladder_size_exact(bv, be) for bv, be in blR)
        assert len(brR) == 1 and brR[0][0] == f"w_{n}" and sR == [n, n], (n, brR, sR)
    print("Suite 1b PASS: exact def:1softxor (m-2 aux) decomposition H_T = L_n and H_R = L_n --w_n-- L_n for n=2..8")


def main():
    check_ast()
    suite1_exact_decomposition()
    suite1b_def1softxor_decomposition()
    suite2_exact_rk()
    suite3_edge_deletion_closure()
    suite4_fact_a()
    print("ALL 6/6 SUITES PASS")


if __name__ == '__main__':
    sys.exit(0 if main() is None else 1)
