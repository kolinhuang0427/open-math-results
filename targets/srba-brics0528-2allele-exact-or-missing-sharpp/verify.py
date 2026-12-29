#!/usr/bin/env python3
"""Pure-integer, AST-audited verifier for srba-brics0528-2allele-exact-or-missing-sharpp.

Verifies Theorem 1 and Corollary 1:
- All pedigree axioms (disjoint sexes, unique family per child, |phi(f)|=1, acyclic,
  4 generations, connected mating graph, zero inbreeding loops, exact-or-missing G_t).
- Exact zygote table over 2 alleles {A, B} and 3 alleles {A, B, C} (zero allele leakage).
- Direct full backtracking count on constructed pedigrees for small instances.
- Exact per-assignment variable+gadget count product matching sum_{I in IS(H)} 3^{t * e(V \\ I)}.
- Exact division-free pure-integer Lagrange interpolation identity recovering |IS(H)|.
"""

import ast
import sys


def audit_self():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Float/complex constant forbidden: " + repr(node.value))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("Forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("Forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("Forbidden UnaryOp: Invert")
    expected = {"ast", "sys"}
    if imports != expected:
        raise AssertionError("Unexpected imports: " + repr(sorted(imports)))
    print("AST_AUDIT_OK nodes=" + str(node_count) + " imports=" + str(sorted(imports)))


def all_genotypes(alleles):
    gs = []
    for i in range(len(alleles)):
        for j in range(i, len(alleles)):
            gs.append((alleles[i], alleles[j]))
    return gs


def is_valid_zygote(gp, gm, gc):
    c0, c1 = gc
    for ap in gp:
        for am in gm:
            pair = (ap, am) if ap <= am else (am, ap)
            if pair == (c0, c1):
                return True
    return False


def pow3(k):
    res = 1
    for _ in range(k):
        res *= 3
    return res


def all_subsets(n):
    res = [()]
    for i in range(n):
        more = []
        for s in res:
            more.append(s + (i,))
        res.extend(more)
    return [frozenset(s) for s in res]


def count_is_and_poly(n, edges):
    """Brute-force independent sets of H and coefficients c_j of P(X) = sum c_j X^j."""
    m = len(edges)
    coeffs = [0] * (m + 1)
    total_is = 0
    for I in all_subsets(n):
        ok = True
        uncovered = 0
        for u, v in edges:
            in_u = u in I
            in_v = v in I
            if in_u and in_v:
                ok = False
                break
            if (not in_u) and (not in_v):
                uncovered += 1
        if ok:
            total_is += 1
            coeffs[uncovered] += 1
    assert sum(coeffs) == total_is
    return total_is, coeffs


def eval_poly(coeffs, x):
    acc = 0
    xp = 1
    for c in coeffs:
        acc += c * xp
        xp *= x
    return acc


def build_pedigree(n, edges, t, alleles):
    """Build (M, F, families, G) for H=({0..n-1}, edges) and copy count t."""
    G_all = tuple(all_genotypes(alleles))
    AA = ("A", "A")
    AB = ("A", "B")
    assert AA in G_all and AB in G_all

    M = set()
    F = set()
    families = []  # list of (father, mother, child)
    G = {}

    for x in range(n):
        fx = ("f", x)
        mx = ("m", x)
        vx = ("v", x)
        M.add(fx)
        M.add(vx)
        F.add(mx)
        G[fx] = (AA,)
        G[mx] = (AB,)
        G[vx] = G_all
        families.append((fx, mx, vx))

    for e_idx in range(len(edges)):
        x, y = edges[e_idx]
        assert x != y
        for j in range(t):
            s = ("s", e_idx, j)
            sp = ("sp", e_idx, j)
            a = ("a", e_idx, j)
            b = ("b", e_idx, j)
            c = ("c", e_idx, j)
            F.add(s)
            F.add(sp)
            M.add(a)
            F.add(b)
            F.add(c)
            G[s] = (AA,)
            G[sp] = (AA,)
            G[a] = G_all
            G[b] = G_all
            G[c] = (AB,)
            families.append((("v", x), s, a))
            families.append((("v", y), sp, b))
            families.append((a, b, c))

    return M, F, families, G


def check_pedigree_axioms(M, F, families, G, alleles, expect_n, expect_m, expect_t):
    G_all_len = len(all_genotypes(alleles))
    assert M.isdisjoint(F)
    V = M.union(F)
    assert len(V) == 3 * expect_n + 5 * expect_m * expect_t
    assert len(families) == expect_n + 3 * expect_m * expect_t
    assert set(G.keys()) == V
    for u in V:
        gu_len = len(G[u])
        assert gu_len == 1 or gu_len == G_all_len

    seen_children = set()
    seen_couples = set()
    parents_of = {}
    adj = {}
    for u in V:
        adj[u] = set()

    for p, m, c in families:
        assert p in M and m in F and c in V
        assert c not in seen_children
        seen_children.add(c)
        couple = (p, m)
        assert couple not in seen_couples
        seen_couples.add(couple)
        parents_of[c] = (p, m)
        fnode = ("FAM", p, m)
        adj[fnode] = set()
        for w in (p, m, c):
            adj[w].add(fnode)
            adj[fnode].add(w)

    # Check acyclicity and exact generation count = 4 (longest chain has 4 nodes)
    depth = {}

    def get_depth(u):
        if u in depth:
            val = depth[u]
            assert val > 0, "Cycle detected at " + repr(u)
            return val
        depth[u] = 0  # in progress
        if u not in parents_of:
            depth[u] = 1
        else:
            p, m = parents_of[u]
            dp = get_depth(p)
            dm = get_depth(m)
            depth[u] = (dp if dp >= dm else dm) + 1
        return depth[u]

    max_gen = 0
    for u in V:
        d = get_depth(u)
        if d > max_gen:
            max_gen = d
    assert max_gen == 4

    # Check zero inbreeding loops (no mating couple shares a common ancestor incl. self)
    anc_cache = {}

    def get_anc(u):
        if u in anc_cache:
            return anc_cache[u]
        s = set()
        s.add(u)
        if u in parents_of:
            p, m = parents_of[u]
            s = s.union(get_anc(p))
            s = s.union(get_anc(m))
        anc_cache[u] = frozenset(s)
        return anc_cache[u]

    for p, m, _c in families:
        assert get_anc(p).isdisjoint(get_anc(m))

    # Check mating graph connectedness (BFS)
    start = next(iter(V))
    visited = set()
    visited.add(start)
    queue = [start]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        for nxt in adj[cur]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    assert len(visited) == len(V) + len(families)


def brute_force_pedigree_count(M, F, families, G):
    """Exact backtracking count over ALL complete consistent assignments of (P, G)."""
    V_list = sorted(M.union(F), key=lambda x: repr(x))
    fixed = {}
    free = []
    for u in V_list:
        if len(G[u]) == 1:
            fixed[u] = G[u][0]
        else:
            free.append(u)

    # Order free variables: level 1 ('v') then level 2 ('a','b')
    v_vars = [u for u in free if u[0] == "v"]
    ab_vars = [u for u in free if u[0] != "v"]
    order = v_vars + ab_vars

    fams_by_node = {}
    for u in V_list:
        fams_by_node[u] = []
    for fam in families:
        for w in fam:
            fams_by_node[w].append(fam)

    assign = dict(fixed)

    def check_local(u):
        for p, m, c in fams_by_node[u]:
            if p in assign and m in assign and c in assign:
                if not is_valid_zygote(assign[p], assign[m], assign[c]):
                    return False
        return True

    # Verify all fixed-only families first
    for p, m, c in families:
        if p in assign and m in assign and c in assign:
            if not is_valid_zygote(assign[p], assign[m], assign[c]):
                return 0

    count = [0]

    def dfs(idx):
        if idx == len(order):
            count[0] += 1
            return
        u = order[idx]
        for g in G[u]:
            assign[u] = g
            if check_local(u):
                dfs(idx + 1)
        del assign[u]

    dfs(0)
    return count[0]


def factorized_pedigree_count(n, edges, t, alleles):
    """Independently compute count via brute-force variable choices and brute-force gadget counts."""
    G_all = all_genotypes(alleles)
    AA = ("A", "A")
    AB = ("A", "B")
    # Brute-force gadget multiplicity table over (gv_x, gv_y) in G_all x G_all
    v_opts = [g for g in G_all if is_valid_zygote(AA, AB, g)]
    assert set(v_opts) == {AA, AB}
    gadget_count = {}
    for gx in v_opts:
        a_opts = [g for g in G_all if is_valid_zygote(gx, AA, g)]
        for gy in v_opts:
            b_opts = [g for g in G_all if is_valid_zygote(gy, AA, g)]
            cnt = 0
            for ga in a_opts:
                for gb in b_opts:
                    if is_valid_zygote(ga, gb, AB):
                        cnt += 1
            gadget_count[(gx, gy)] = cnt
    assert gadget_count[(AA, AA)] == 0
    assert gadget_count[(AA, AB)] == 1
    assert gadget_count[(AB, AA)] == 1
    assert gadget_count[(AB, AB)] == 3

    total = 0
    for I in all_subsets(n):
        prod = 1
        for x, y in edges:
            gx = AA if x in I else AB
            gy = AA if y in I else AB
            gc = gadget_count[(gx, gy)]
            for _ in range(t):
                prod *= gc
            if prod == 0:
                break
        total += prod
    return total


def verify_lagrange_identity(m, ys, expect_is):
    """Verify P(1) * prod |D_t| == sum (-1)^{t-1} y_t * N_t * prod_{r!=t} |D_r|."""
    num_pts = m + 1
    assert len(ys) == num_pts
    xs = [pow3(t) for t in range(1, num_pts + 1)]
    Ns = []
    abs_Ds = []
    for t_idx in range(num_pts):
        nt = 1
        dt = 1
        xt = xs[t_idx]
        for s_idx in range(num_pts):
            if s_idx == t_idx:
                continue
            xs_s = xs[s_idx]
            nt *= xs_s - 1
            diff = xt - xs_s
            dt *= diff if diff >= 0 else -diff
        Ns.append(nt)
        abs_Ds.append(dt)

    common_D = 1
    for dt in abs_Ds:
        common_D *= dt

    rhs = 0
    for t_idx in range(num_pts):
        other_D = 1
        for r_idx in range(num_pts):
            if r_idx != t_idx:
                other_D *= abs_Ds[r_idx]
        term = ys[t_idx] * Ns[t_idx] * other_D
        if is_odd(t_idx):
            rhs -= term
        else:
            rhs += term

    lhs = expect_is * common_D
    assert lhs == rhs, "Lagrange identity failed"


def is_odd(k):
    odd = False
    for _ in range(k):
        odd = not odd
    return odd


def check_zygote_tables():
    for alleles in (("A", "B"), ("A", "B", "C")):
        G_all = all_genotypes(alleles)
        AA = ("A", "A")
        AB = ("A", "B")
        v_opts = [g for g in G_all if is_valid_zygote(AA, AB, g)]
        assert set(v_opts) == {AA, AB}
        table = {}
        for gx in v_opts:
            a_opts = [g for g in G_all if is_valid_zygote(gx, AA, g)]
            for gy in v_opts:
                b_opts = [g for g in G_all if is_valid_zygote(gy, AA, g)]
                c = 0
                for ga in a_opts:
                    for gb in b_opts:
                        if is_valid_zygote(ga, gb, AB):
                            c += 1
                table[(gx, gy)] = c
        assert table == {(AA, AA): 0, (AA, AB): 1, (AB, AA): 1, (AB, AB): 3}
    print("ZYGOTE_TABLES_OK k2=3_genotypes k3=6_genotypes zero_leakage=True")


def verify_graph(name, n, edges, expect_is, bt_max_t):
    m = len(edges)
    is_cnt, coeffs = count_is_and_poly(n, edges)
    assert is_cnt == expect_is
    ys = []
    bt_checked = 0
    for t in range(1, m + 2):
        M, F, families, G = build_pedigree(n, edges, t, ("A", "B"))
        check_pedigree_axioms(M, F, families, G, ("A", "B"), n, m, t)
        f_cnt = factorized_pedigree_count(n, edges, t, ("A", "B"))
        p_cnt = eval_poly(coeffs, pow3(t))
        assert f_cnt == p_cnt
        assert f_cnt >= 1
        if t <= bt_max_t:
            bt_cnt = brute_force_pedigree_count(M, F, families, G)
            assert bt_cnt == p_cnt
            bt_checked += 1
        ys.append(p_cnt)
    verify_lagrange_identity(m, ys, is_cnt)
    # Also check 3-allele independence at t=1 (with full backtracking when small)
    if m <= 3:
        M3, F3, fam3, G3 = build_pedigree(n, edges, 1, ("A", "B", "C"))
        check_pedigree_axioms(M3, F3, fam3, G3, ("A", "B", "C"), n, m, 1)
        f3 = factorized_pedigree_count(n, edges, 1, ("A", "B", "C"))
        assert f3 == ys[0]
        if bt_max_t >= 1 and m <= 2:
            bt3 = brute_force_pedigree_count(M3, F3, fam3, G3)
            assert bt3 == ys[0]
    print(
        "GRAPH_OK " + name
        + " n=" + str(n) + " m=" + str(m)
        + " IS=" + str(is_cnt)
        + " pts=" + str(m + 1)
        + " bt_checks=" + str(bt_checked)
        + " y1=" + str(ys[0])
    )


def main():
    audit_self()
    check_zygote_tables()
    verify_graph("K2", 2, [(0, 1)], 3, 2)
    verify_graph("P3", 3, [(0, 1), (1, 2)], 5, 3)
    verify_graph("K3", 3, [(0, 1), (1, 2), (0, 2)], 4, 1)
    verify_graph("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 7, 1)
    verify_graph("K3_pendant", 4, [(0, 1), (1, 2), (0, 2), (2, 3)], 7, 1)
    verify_graph("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 11, 0)
    verify_graph("K4_minus_e", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 6, 0)
    verify_graph("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 5, 0)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
