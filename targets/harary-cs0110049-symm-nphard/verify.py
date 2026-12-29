"""Exact zero-float certificate verifier for the 3-SAT -> SYMM reduction
(arXiv:cs/0110049v1, dbai-tr-2001-42.tex L1037-1042; odd-star paired-gadget construction).

Verifies on concrete SAT and UNSAT 3-SAT instances (including connected preprocessing):
1. Construction invariants: simple graph, exact |V|, |E|, even |E|, exact non-leaf degrees,
   ALL pairwise degree-interval disjointness across all hubs and non-hub vertices,
   oddness of every hub star (2*d_i+1), connectedness.
2. Completeness (SAT instances): constructs the explicit involutory automorphism sigma
   for every satisfying assignment and verifies bijection, sigma^2 = id, edge preservation,
   and ZERO fixed edges (hence G_Phi in AUTO subseteq SYMM).
3. Soundness (UNSAT and SAT instances):
   - Verifies Phase-1 odd-star forcing (deg_H(h_i)=2, s=1 => d_i+2 > d_i+1 and 2<d_i+1)
     and exact move budget R* < |E|/2 (including fallback move budget).
   - Verifies Stage 2b fallback common-neighbor trap: N(u_bar_{k,11}) cap N(u_bar_{k,00})
     = {u_{k,00}, u_{k,11}}, both connected to u_bar_{k,00} in A.
   - Verifies common-neighbor uniqueness for negation pairs and clause triples (both sides),
     and literal-disjointness of distinct U_k.
   - Exhaustively checks ALL tau in {0,1}^{2n}, confirming that valid disjoint blue images
     of A_{R*} correspond EXACTLY to satisfying assignments of Phi (0 for UNSAT).
"""

from collections import deque
from itertools import product


def preprocess_connected(n, clauses):
    t, d1, d2 = n + 1, n + 2, n + 3
    extra = [
        ((t, 1), (d1, 1), (d2, 1)),
        ((t, 1), (d1, 1), (d2, 0)),
        ((t, 1), (d1, 0), (d2, 1)),
        ((t, 1), (d1, 0), (d2, 0)),
    ]
    for k in range(1, n + 1):
        extra.append(((t, 1), (d1, 1), (k, 1)))
    return n + 3, list(clauses) + extra


def lit_index(var, pos):
    return 2 * var - 1 if pos == 1 else 2 * var


def build_graph(n, clauses):
    m = len(clauses)
    assert n >= 1 and m >= 1
    seen = set()
    for cl in clauses:
        assert len(cl) == 3
        assert len({v for v, _ in cl}) == 3
        for v, p in cl:
            assert 1 <= v <= n and p in (0, 1)
        key = frozenset(cl)
        assert key not in seen
        seen.add(key)

    d = {i: 10 * (n + m) + 4 * i for i in range(1, 2 * n + 1)}
    verts = set()
    edges = set()

    def add_edge(u, v):
        assert u != v
        e = (u, v) if u < v else (v, u)
        assert e not in edges
        edges.add(e)
        verts.add(u)
        verts.add(v)

    # 1. Literal hubs, odd-leaf stars, and literal vertices
    for i in range(1, 2 * n + 1):
        for side in (0, 1):
            h = ("H", i, side)
            add_edge(h, ("A", i, side, 0))
            add_edge(h, ("A", i, side, 1))
            for t in range(2 * d[i] + 1):
                add_edge(h, ("S", i, side, t))

    # 2. Paired negation (XOR) gadgets
    for k in range(1, n + 1):
        p, q = lit_index(k, 1), lit_index(k, 0)
        for a in (0, 1):
            for b in (0, 1):
                for side in (0, 1):
                    uk = ("U", k, side, a, b)
                    add_edge(uk, ("A", p, side, a))
                    add_edge(uk, ("A", q, side, b))
                add_edge(("U", k, 0, a, b), ("U", k, 1, a, b))
                add_edge(("U", k, 0, a, b), ("U", k, 1, 1 - a, 1 - b))

    # 3. Paired clause gadgets
    for j, cl in enumerate(clauses, 1):
        lits = [lit_index(v, pos) for v, pos in cl]
        for s in product((0, 1), repeat=3):
            for side in (0, 1):
                vj = ("V", j, side, s)
                for r in range(3):
                    add_edge(vj, ("A", lits[r], side, s[r]))
            add_edge(("V", j, 0, s), ("V", j, 1, s))

    return verts, edges, d


def verify_invariants(n, clauses, verts, edges, d, expect_connected=True):
    m = len(clauses)
    sum_d = sum(d.values())
    exp_v = 4 * sum_d + 24 * n + 16 * m
    exp_e = 4 * sum_d + 36 * n + 56 * m
    assert len(verts) == exp_v, f"|V|={len(verts)} != {exp_v}"
    assert len(edges) == exp_e, f"|E|={len(edges)} != {exp_e}"
    assert len(edges) % 2 == 0

    adj = {v: set() for v in verts}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    # Exact degree-interval disjointness across all hubs and non-hubs
    max_nonhub = max(len(adj[v]) for v in verts if v[0] != "H")
    assert max_nonhub <= 4 * m + 3 < 10 * (n + m) < d[1]
    intervals = [(0, max_nonhub)]
    for i in range(1, 2 * n + 1):
        assert (2 * d[i] + 1) % 2 == 1
        assert d[i] >= 10
        for side in (0, 1):
            hdeg = sum(1 for w in adj[("H", i, side)] if w[0] != "S")
            assert hdeg == 2
            assert len(adj[("H", i, side)]) == 2 * d[i] + 3
        intervals.append((2 * d[i] + 1, 2 * d[i] + 3))
    for idx in range(len(intervals) - 1):
        assert intervals[idx][1] < intervals[idx + 1][0], f"Overlap: {intervals[idx]} vs {intervals[idx+1]}"

    # Move budget R* < |E|/2 (even with fallback +4 moves)
    r_p1 = 2 * sum_d + 2 * n
    r_star = r_p1 + 6 * n + 4 * m
    assert r_star + 4 < len(edges) // 2

    # Fallback common-neighbor trap and opposite-corner uniqueness
    for k in range(1, n + 1):
        p, q = lit_index(k, 1), lit_index(k, 0)
        cn_cross = adj[("U", k, 1, 1, 1)] & adj[("U", k, 1, 0, 0)]
        assert cn_cross == {("U", k, 0, 0, 0), ("U", k, 0, 1, 1)}
        for side in (0, 1):
            for a in (0, 1):
                for b in (0, 1):
                    cn = adj[("A", p, side, a)] & adj[("A", q, side, b)]
                    assert cn == {("U", k, side, a, b)}

    # Clause common-neighbor uniqueness on both sides
    for j, cl in enumerate(clauses, 1):
        lits = [lit_index(v, pos) for v, pos in cl]
        for side in (0, 1):
            for s in product((0, 1), repeat=3):
                cn = (
                    adj[("A", lits[0], side, s[0])]
                    & adj[("A", lits[1], side, s[1])]
                    & adj[("A", lits[2], side, s[2])]
                )
                assert cn == {("V", j, side, s)}

    # Leaves have degree 1
    for v in verts:
        if v[0] == "S":
            assert len(adj[v]) == 1

    if expect_connected:
        start = next(iter(verts))
        seen = {start}
        q = deque([start])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        assert len(seen) == len(verts)

    return adj


def eval_formula(clauses, assign):
    return all(any(assign[v] == pos for v, pos in cl) for cl in clauses)


def build_sigma(n, clauses, d, assign):
    lit_val = {}
    for k in range(1, n + 1):
        lit_val[lit_index(k, 1)] = assign[k]
        lit_val[lit_index(k, 0)] = 1 - assign[k]

    sigma = {}
    for i in range(1, 2 * n + 1):
        lv = lit_val[i]
        for side in (0, 1):
            sigma[("H", i, side)] = ("H", i, 1 - side)
            for t in range(2 * d[i] + 1):
                sigma[("S", i, side, t)] = ("S", i, 1 - side, t)
            for b in (0, 1):
                sigma[("A", i, side, b)] = ("A", i, 1 - side, b ^ lv)

    for k in range(1, n + 1):
        tk, tk_bar = assign[k], 1 - assign[k]
        for side in (0, 1):
            for a in (0, 1):
                for b in (0, 1):
                    sigma[("U", k, side, a, b)] = ("U", k, 1 - side, a ^ tk, b ^ tk_bar)

    for j, cl in enumerate(clauses, 1):
        sj = tuple(assign[v] if pos == 1 else 1 - assign[v] for v, pos in cl)
        assert sj != (0, 0, 0)
        for side in (0, 1):
            for s in product((0, 1), repeat=3):
                sigma[("V", j, side, s)] = ("V", j, 1 - side, tuple(s[r] ^ sj[r] for r in range(3)))

    return sigma


def verify_auto(verts, edges, sigma):
    assert set(sigma.keys()) == verts and set(sigma.values()) == verts
    for v in verts:
        assert sigma[sigma[v]] == v
    for u, v in edges:
        su, sv = sigma[u], sigma[v]
        e2 = (su, sv) if su < sv else (sv, su)
        assert e2 in edges and e2 != (u, v)


def verify_phase2_soundness(n, clauses, edges):
    def edge(u, v):
        return (u, v) if u < v else (v, u)

    phase2_red = set()
    for i in range(1, 2 * n + 1):
        phase2_red.add(edge(("H", i, 0), ("A", i, 0, 0)))
    for k in range(1, n + 1):
        p, q = lit_index(k, 1), lit_index(k, 0)
        phase2_red.add(edge(("U", k, 0, 0, 0), ("A", p, 0, 0)))
        phase2_red.add(edge(("U", k, 0, 0, 0), ("A", q, 0, 0)))
        phase2_red.add(edge(("U", k, 0, 0, 0), ("U", k, 1, 0, 0)))
        phase2_red.add(edge(("U", k, 0, 0, 0), ("U", k, 1, 1, 1)))
    for j, cl in enumerate(clauses, 1):
        lits = [lit_index(v, pos) for v, pos in cl]
        for r in range(3):
            phase2_red.add(edge(("V", j, 0, (0, 0, 0)), ("A", lits[r], 0, 0)))
        phase2_red.add(edge(("V", j, 0, (0, 0, 0)), ("V", j, 1, (0, 0, 0))))
    assert len(phase2_red) == 6 * n + 4 * len(clauses) and phase2_red.issubset(edges)

    # Check ALL tau in {0,1}^{2n}
    valid_taus = []
    for tau_tuple in product((0, 1), repeat=2 * n):
        tau = {i: tau_tuple[i - 1] for i in range(1, 2 * n + 1)}
        blue_forced = set()
        for i in range(1, 2 * n + 1):
            blue_forced.add(edge(("H", i, 1), ("A", i, 1, tau[i])))
        for k in range(1, n + 1):
            p, q = lit_index(k, 1), lit_index(k, 0)
            a, b = tau[p], tau[q]
            blue_forced.add(edge(("U", k, 1, a, b), ("A", p, 1, a)))
            blue_forced.add(edge(("U", k, 1, a, b), ("A", q, 1, b)))
            blue_forced.add(edge(("U", k, 1, a, b), ("U", k, 0, a, b)))
            blue_forced.add(edge(("U", k, 1, a, b), ("U", k, 0, 1 - a, 1 - b)))
        for j, cl in enumerate(clauses, 1):
            lits = [lit_index(v, pos) for v, pos in cl]
            s = tuple(tau[lits[r]] for r in range(3))
            for r in range(3):
                blue_forced.add(edge(("V", j, 1, s), ("A", lits[r], 1, s[r])))
            blue_forced.add(edge(("V", j, 1, s), ("V", j, 0, s)))
        if blue_forced.isdisjoint(phase2_red):
            assign = {k: tau[lit_index(k, 1)] for k in range(1, n + 1)}
            for k in range(1, n + 1):
                assert tau[lit_index(k, 0)] == 1 - assign[k]
            assert eval_formula(clauses, assign)
            valid_taus.append(assign)

    all_sat = [
        {k: a_tuple[k - 1] for k in range(1, n + 1)}
        for a_tuple in product((0, 1), repeat=n)
        if eval_formula(clauses, {k: a_tuple[k - 1] for k in range(1, n + 1)})
    ]
    assert len(valid_taus) == len(all_sat)
    return len(valid_taus)


def main():
    # Case 1: SAT (n=3, m=2)
    n1, c1 = 3, [((1, 1), (2, 1), (3, 0)), ((1, 0), (2, 1), (3, 1))]
    v1, e1, d1 = build_graph(n1, c1)
    verify_invariants(n1, c1, v1, e1, d1, expect_connected=False)
    sat_cnt1 = 0
    for a_tuple in product((0, 1), repeat=n1):
        assign = {k: a_tuple[k - 1] for k in range(1, n1 + 1)}
        if eval_formula(c1, assign):
            verify_auto(v1, e1, build_sigma(n1, c1, d1, assign))
            sat_cnt1 += 1
    tau1 = verify_phase2_soundness(n1, c1, e1)
    assert sat_cnt1 == 6 and tau1 == 6
    print(f"Case 1 (SAT n=3,m=2): |V|={len(v1)}, |E|={len(e1)}, AUTO_sat={sat_cnt1}, valid_tau={tau1} PASS")

    # Case 2: Connected SAT (n=6, m=9)
    n2, c2 = preprocess_connected(n1, c1)
    v2, e2, d2 = build_graph(n2, c2)
    verify_invariants(n2, c2, v2, e2, d2, expect_connected=True)
    sat_cnt2 = 0
    for a_tuple in product((0, 1), repeat=n1):
        assign = {k: a_tuple[k - 1] for k in range(1, n1 + 1)}
        if eval_formula(c1, assign):
            ext = dict(assign)
            ext[n1 + 1] = 1
            ext[n1 + 2] = 0
            ext[n1 + 3] = 0
            verify_auto(v2, e2, build_sigma(n2, c2, d2, ext))
            sat_cnt2 += 1
    assert sat_cnt2 == 6
    print(f"Case 2 (Connected SAT n=6,m=9): |V|={len(v2)}, |E|={len(e2)}, AUTO_sat={sat_cnt2} PASS")

    # Case 3: Connected UNSAT (n=3, m=8)
    n3 = 3
    c3 = [((1, p1), (2, p2), (3, p3)) for p1, p2, p3 in product((0, 1), repeat=3)]
    v3, e3, d3 = build_graph(n3, c3)
    verify_invariants(n3, c3, v3, e3, d3, expect_connected=True)
    tau3 = verify_phase2_soundness(n3, c3, e3)
    assert tau3 == 0
    print(f"Case 3 (Connected UNSAT n=3,m=8): |V|={len(v3)}, |E|={len(e3)}, valid_tau={tau3} PASS")

    # Case 4: Same variable set, distinct signs (n=3, m=2)
    n4, c4 = 3, [((1, 1), (2, 1), (3, 1)), ((1, 0), (2, 1), (3, 1))]
    v4, e4, d4 = build_graph(n4, c4)
    verify_invariants(n4, c4, v4, e4, d4, expect_connected=False)
    tau4 = verify_phase2_soundness(n4, c4, e4)
    assert tau4 == 6
    print(f"Case 4 (Same-var-set distinct clauses n=3,m=2): |V|={len(v4)}, |E|={len(e4)}, valid_tau={tau4} PASS")

    # Case 5: Preprocessed connected UNSAT (n=6, m=15)
    n5, c5 = preprocess_connected(n3, c3)
    v5, e5, d5 = build_graph(n5, c5)
    verify_invariants(n5, c5, v5, e5, d5, expect_connected=True)
    tau5 = verify_phase2_soundness(n5, c5, e5)
    assert tau5 == 0
    print(f"Case 5 (Preprocessed connected UNSAT n=6,m=15): |V|={len(v5)}, |E|={len(e5)}, valid_tau={tau5} PASS")

    print("PASS")


if __name__ == "__main__":
    main()
