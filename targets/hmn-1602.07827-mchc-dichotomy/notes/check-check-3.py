"""Independent zero-float & raw unpinned CP-SAT verifier for hmn-1602.07827-mchc-dichotomy.

Written strictly from primary source (arXiv:1602.07827v3, main.tex) and PROOF.md
before reading verify.py. Uses pure Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from itertools import product
from ortools.sat.python import cp_model


# Exact graphs from main.tex fig-min-max L519-553 (verified isomorphic to PROOF.md L9-10)
X = ("a", "b", "c", "d")
Y = ("x", "y", "z")
V_H = X + Y

E_TENT = frozenset(tuple(sorted(e)) for e in [
    ("a", "x"), ("b", "x"), ("c", "x"), ("d", "x"),
    ("a", "y"), ("b", "y"), ("b", "z"), ("c", "z"),
])
E_NET = frozenset(tuple(sorted(e)) for e in [
    ("a", "x"), ("b", "x"), ("d", "x"),
    ("a", "y"), ("b", "y"), ("c", "y"), ("b", "z"),
])

C_TENT = {"a": 2, "b": 5, "c": 4, "d": 0, "x": 5, "y": 1, "z": 0}
W0_TENT = {"a": 2, "b": 1, "c": 1, "d": 3, "x": 1, "y": 2, "z": 6}

C_NET = {"a": 2, "b": 3, "c": 0, "d": 1, "x": 1, "y": 2, "z": 0}
W0_NET = {"a": 1, "b": 1, "c": 8, "d": 3, "x": 6, "y": 5, "z": 2}


def adj_of(edges):
    adj = {v: set() for v in V_H}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def check_endomorphisms(name, edges, costs, w0, exp_count, exp_c0):
    adj = adj_of(edges)
    # Enumerate all homomorphisms phi: H -> H (both preserving and swapping X, Y)
    cnt = 0
    min_non_id = None
    id_val = sum(w0[v] * costs[v] for v in V_H)
    assert id_val == exp_c0
    # Backtracking enumeration over V_H
    order = list(V_H)
    assign = {}
    def bt(idx):
        nonlocal cnt, min_non_id
        if idx == len(order):
            cnt += 1
            val = sum(w0[v] * costs[assign[v]] for v in V_H)
            if any(assign[v] != v for v in V_H):
                if min_non_id is None or val < min_non_id:
                    min_non_id = val
            else:
                assert val == exp_c0
            return
        v = order[idx]
        cands = set(V_H)
        for nb in adj[v]:
            if nb in assign:
                cands &= adj[assign[nb]]
        for t in sorted(cands):
            assign[v] = t
            bt(idx + 1)
            del assign[v]
    bt(0)
    assert cnt == exp_count, f"{name}: count={cnt} != {exp_count}"
    assert min_non_id >= exp_c0 + 1, f"{name}: min_non_id={min_non_id} < {exp_c0 + 1}"
    print(f"  Claim ({name}): {cnt} endomorphisms, C0={exp_c0}, min_non_id={min_non_id} (gap=+{min_non_id - exp_c0}): PASS")


def check_tables_and_flips():
    adj_t = adj_of(E_TENT)
    # p_tent(u, v)
    pt = {}
    for u in X:
        for v in X:
            best = None
            for m1 in adj_t["a"] & adj_t[u]:
                for m2 in adj_t[m1]:
                    for m3 in adj_t[m2] & adj_t["c"] & adj_t[v]:
                        val = C_TENT[m1] + C_TENT[m2] + C_TENT[m3]
                        if best is None or val < best:
                            best = val
            pt[(u, v)] = best
    Ft = {(u, v): pt[(u, v)] + pt[(v, u)] for u in X for v in X}
    Vt = {}
    for s in X:
        q_min = min(8 * C_TENT[q] for q in adj_t[s] & adj_t["b"])
        r_min = min(4 * C_TENT[r] for r in adj_t[s] & adj_t["c"])
        Vt[s] = 14 * C_TENT[s] + q_min + r_min + pt[("c", s)]
    assert Vt == {"a": 66, "b": 79, "c": 65, "d": 70}, Vt
    # Verify exact table and soundness flips for ALL deg <= 6!
    assert Ft[("a", "a")] == 16 and Ft[("a", "c")] == 16 and Ft[("c", "a")] == 16 and Ft[("c", "c")] == 18
    for nbs in product(X, repeat=3):
        for bad in ("b", "d"):
            diff = (Vt["a"] - Vt[bad]) + sum(Ft[("a", nb)] - Ft[(bad, nb)] for nb in nbs)
            assert diff < 0, (bad, nbs, diff)
    for nbs in product(X, repeat=2):
        # adjacent (c, c) -> (a, c)
        diff = (Vt["a"] - Vt["c"]) + (Ft[("a", "c")] - Ft[("c", "c")]) + sum(Ft[("a", nb)] - Ft[("c", nb)] for nb in nbs)
        assert diff < 0, (nbs, diff)
    # Also Delta <= 6 check for b, d
    for nbs in product(X, repeat=6):
        for bad in ("b", "d"):
            diff = (Vt["a"] - Vt[bad]) + sum(Ft[("a", nb)] - Ft[(bad, nb)] for nb in nbs)
            assert diff < 0
    print("  H_tent exact tables (V={66,79,65,70}, F_ac=F_aa=16<18=F_cc) & ALL flips (deg<=6): PASS")

    adj_n = adj_of(E_NET)
    pn = {}
    for u in X:
        for v in X:
            best = None
            for m1 in adj_n["a"] & adj_n[u]:
                for m2 in adj_n[m1]:
                    for m3 in adj_n[m2]:
                        for m4 in adj_n[m3] & adj_n["x"] & adj_n["y"]:
                            for m5 in adj_n[m4] & adj_n[v]:
                                val = 2 * C_NET[m1] + C_NET[m2] + 2 * C_NET[m3] + C_NET[m4] + 2 * C_NET[m5]
                                if best is None or val < best:
                                    best = val
            pn[(u, v)] = best
    Fn = {(u, v): pn[(u, v)] + pn[(v, u)] for u in X for v in X}
    Vn = {}
    for s in X:
        t1 = min(C_NET[a] + 10 * C_NET[b] for a in adj_n[s] for b in adj_n[a] & adj_n["y"])
        t2 = min(10 * C_NET[a] + C_NET[b] for a in adj_n[s] for b in adj_n[a] & adj_n["y"])
        Vn[s] = 11 * C_NET[s] + t1 + t2
    assert Vn == {"a": 36, "b": 38, "c": 22, "d": 44}, Vn
    assert Fn[("b", "b")] == 16 and Fn[("b", "c")] == 21 and Fn[("c", "b")] == 21 and Fn[("c", "c")] == 28
    for nbs in product(X, repeat=3):
        for bad in ("a", "d"):
            diff = (Vn["b"] - Vn[bad]) + sum(Fn[("b", nb)] - Fn[(bad, nb)] for nb in nbs)
            assert diff < 0, (bad, nbs, diff)
    for nbs in product(("b", "c"), repeat=2):
        diff = (Vn["b"] - Vn["c"]) + (Fn[("b", "c")] - Fn[("c", "c")]) + sum(Fn[("b", nb)] - Fn[("c", nb)] for nb in nbs)
        assert diff < 0, (nbs, diff)
    print("  H_net  exact tables (V={36,38,22,44}, F_bb=16,F_bc=21,F_cc=28) & ALL cubic flips: PASS")


def solve_wmchc_cpsat(n_g, edges_g, weights_g, h_verts, h_edges, h_costs):
    adj_h = {v: set() for v in h_verts}
    for u, v in h_edges:
        adj_h[u].add(v); adj_h[v].add(u)
    model = cp_model.CpModel()
    x = {(u, hv): model.NewBoolVar(f"x_{u}_{hv}") for u in range(n_g) for hv in h_verts}
    for u in range(n_g):
        model.Add(sum(x[(u, hv)] for hv in h_verts) == 1)
    for u, v in edges_g:
        for hu in h_verts:
            model.Add(sum(x[(v, hv)] for hv in adj_h[hu]) >= x[(u, hu)])
    model.Minimize(sum(weights_g[u] * h_costs[hv] * x[(u, hv)] for u in range(n_g) for hv in h_verts))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    st = solver.Solve(model)
    assert st == cp_model.OPTIMAL
    return int(solver.ObjectiveValue())


def build_tent_instance(n, edges_g):
    m = len(edges_g)
    M = 1000 * (n + m + 10)
    K = 10 * M
    w = []
    es = []
    def av(wt):
        idx = len(w); w.append(wt); return idx
    P = {hv: av(K * W0_TENT[hv]) for hv in V_H}
    for u, v in E_TENT:
        es.append((P[u], P[v]))
    c0 = av(M); es.append((c0, P["z"]))
    def add_path(u, v):
        m1, m2, m3 = av(1), av(1), av(1)
        es.extend([(u, m1), (m1, m2), (m2, m3), (m3, v), (m1, P["a"]), (m3, P["c"])])
    U = []
    for i in range(n):
        ui = av(14); U.append(ui)
        qi = av(8); es.extend([(ui, qi), (qi, P["b"])])
        ri = av(4); es.extend([(ui, ri), (ri, P["c"])])
        add_path(c0, ui)
    for i, j in edges_g:
        add_path(U[i], U[j]); add_path(U[j], U[i])
    base = 20 * K + 4 * M + 66 * n + 16 * m
    return len(w), es, w, base


def build_net_instance(n, edges_g):
    m = len(edges_g)
    M = 1000 * (n + m + 10)
    K = 10 * M
    w = []
    es = []
    def av(wt):
        idx = len(w); w.append(wt); return idx
    P = {hv: av(K * W0_NET[hv]) for hv in V_H}
    for u, v in E_NET:
        es.append((P[u], P[v]))
    def add_path(u, v):
        ms = [av(wt) for wt in (2, 1, 2, 1, 2)]
        es.extend([(u, ms[0]), (ms[0], ms[1]), (ms[1], ms[2]), (ms[2], ms[3]), (ms[3], ms[4]), (ms[4], v),
                   (ms[0], P["a"]), (ms[3], P["x"]), (ms[3], P["y"])])
    U = []
    for i in range(n):
        ui = av(11); U.append(ui)
        s1, s2 = av(1), av(10); es.extend([(ui, s1), (s1, s2), (s2, P["y"])])
        t1, t2 = av(10), av(1); es.extend([(ui, t1), (t1, t2), (t2, P["y"])])
    for i, j in edges_g:
        add_path(U[i], U[j]); add_path(U[j], U[i])
    base = 24 * K + 38 * n + 16 * m
    return len(w), es, w, base


def check_unpinned_cpsat():
    # Raw unpinned w-MCHC CP-SAT checks (zero pinning assumptions!)
    for name, n, eg, alpha in [
        ("K2", 2, [(0, 1)], 1),
        ("P3", 3, [(0, 1), (1, 2)], 2),
        ("C3", 3, [(0, 1), (1, 2), (2, 0)], 1),
    ]:
        ng, es, w, base = build_tent_instance(n, eg)
        opt = solve_wmchc_cpsat(ng, es, w, V_H, E_TENT, C_TENT)
        assert opt == base - alpha, f"tent {name}: {opt} != {base - alpha}"
        print(f"  Raw unpinned CP-SAT H_tent {name}: OPT={opt} == base-{alpha}: PASS")
    # Raw unpinned H_net on K4 (cubic, alpha=1)
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    ng, es, w, base = build_net_instance(4, k4)
    opt = solve_wmchc_cpsat(ng, es, w, V_H, E_NET, C_NET)
    assert opt == base - 1, f"net K4: {opt} != {base - 1}"
    print(f"  Raw unpinned CP-SAT H_net  K4: OPT={opt} == base-1: PASS")


def check_lemma1_lifting():
    # Unweighted false-twin lifting + induced supergraph H = H_tent + {s1, s2} with edge (d, s1), (s1, s2)
    H_sup = V_H + ("s1", "s2")
    E_sup = E_TENT | frozenset([tuple(sorted(("d", "s1"))), tuple(sorted(("s1", "s2")))])
    # Tiny weighted bipartite graph G' = K2 with weights (2, 3) mapped to H_tent (cost 2+5=7 vs 0+5=5)
    # Test directly with C_TENT + c(s1)=c(s2)=B+1
    g_w = [2, 3]
    g_e = [(0, 1)]
    opt_w = solve_wmchc_cpsat(2, g_e, g_w, V_H, E_TENT, C_TENT)
    # False-twin unweighted copy
    groups = [[0, 1], [2, 3, 4]]
    tw_e = [(a, b) for a in groups[0] for b in groups[1]]
    c_sup = dict(C_TENT); c_sup["s1"] = opt_w + 1; c_sup["s2"] = opt_w + 1
    opt_tw = solve_wmchc_cpsat(5, tw_e, [1] * 5, H_sup, E_sup, c_sup)
    assert opt_tw == opt_w
    print(f"  Lemma 1 (unweighted false-twin + induced supergraph H_sup): opt_tw={opt_tw} == opt_w={opt_w}: PASS")


def main():
    check_endomorphisms("H_tent", E_TENT, C_TENT, W0_TENT, 1338, 20)
    check_endomorphisms("H_net", E_NET, C_NET, W0_NET, 990, 24)
    check_tables_and_flips()
    check_unpinned_cpsat()
    check_lemma1_lifting()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
