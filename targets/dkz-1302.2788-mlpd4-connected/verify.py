"""Zero-float, zero-ast.Div exact verifier for Strong NP-Completeness of Connected MLPD_4 (dkz-1302.2788-mlpd4-connected).

Verifies:
  1. AST purity: zero float literals and zero true-division (ast.Div) operators.
  2. Exact zero-assumption pure-Boolean SAT (Cadical195) verification directly on the raw
     connected graph G*(S, b) across YES and NO instances (including sharp L vs L-1 / L+1 thresholds).
  3. Explicit Lemma 1 completeness witness construction & raw path-decomposition axiom verification
     across 8 genuine 3-Partition YES-instances (including strict b/4 < w_i < b/2 instances up to m=5).
"""
import ast
import inspect
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType


def build_G_star(weights, m, b):
    """Build connected graph G*(weights, m, b) exactly as defined in PROOF.md Section 3."""
    adj = {}
    cliques = []

    def new_v():
        v = len(adj)
        adj[v] = set()
        return v

    def add_e(u, v):
        if u != v:
            adj[u].add(v)
            adj[v].add(u)

    def add_clique(vs):
        cliques.append(list(vs))
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                add_e(vs[i], vs[j])

    s = new_v()

    # Backbone K_4^1 .. K_4^{m+1}, each joined to hub s -> K_5^1 .. K_5^{m+1}
    K4s = []
    K5_backbone = []
    for _ in range(m + 1):
        vs = [new_v() for _ in range(4)]  # [a_j, b_j, c_j, d_j]
        add_clique(vs + [s])
        K4s.append(vs)
        K5_backbone.append(vs + [s])

    # s-free bookend cliques K_5^0 (shares a_1) and K_5^{m+2} (shares b_{m+1})
    K5_0 = [K4s[0][0]] + [new_v() for _ in range(4)]
    add_clique(K5_0)
    K5_end = [K4s[m][1]] + [new_v() for _ in range(4)]
    add_clique(K5_end)

    # Paths P_b^1 .. P_b^m (each length b, endpoints b_j and a_{j+1})
    paths = []
    for j in range(m):
        p_vs = [K4s[j][1]]
        for _ in range(b - 1):
            cur = new_v()
            add_e(p_vs[-1], cur)
            p_vs.append(cur)
        add_e(p_vs[-1], K4s[j + 1][0])
        p_vs.append(K4s[j + 1][0])
        paths.append(p_vs)

    # Item chains H_i: w_i copies of K_2 alternating with w_i - 1 copies of K_3, all joined to s
    item_cliques = []  # for each i: (list of C_3^{i,q}, list of C_4^{i,q})
    for w in weights:
        assert w >= 1
        c3s = []
        c4s = []
        u = new_v()
        v = new_v()
        c3 = [s, u, v]
        add_clique(c3)
        c3s.append(c3)
        for _ in range(w - 1):
            z = new_v()
            u_next = new_v()
            v_next = new_v()
            c4 = [s, v, z, u_next]
            add_clique(c4)
            c4s.append(c4)
            c3_next = [s, u_next, v_next]
            add_clique(c3_next)
            c3s.append(c3_next)
            u, v = u_next, v_next
        item_cliques.append((c3s, c4s))

    # Verify connectedness via DFS
    vis = set()
    stk = [0]
    while stk:
        u = stk.pop()
        if u in vis:
            continue
        vis.add(u)
        stk.extend(adj[u] - vis)
    assert len(vis) == len(adj), "G*(S, b) is not connected!"

    target_l = (m + 3) + sum(2 * w - 1 for w in weights)
    assert len(cliques) == target_l, f"Clique count {len(cliques)} != target_l {target_l}"
    meta = {
        "s": s,
        "K5_0": K5_0,
        "K5_backbone": K5_backbone,
        "K5_end": K5_end,
        "paths": paths,
        "item_cliques": item_cliques,
        "cliques": cliques,
        "k5_0_idx": m + 1,
        "k5_end_idx": m + 2,
    }
    return adj, target_l, meta


def verify_pd_axioms(adj, bags, max_width=4):
    """Independently check all 3 path-decomposition axioms and width <= max_width on raw graph adj."""
    n = len(adj)
    L = len(bags)
    assert L >= 1
    bag_sets = [set(bg) for bg in bags]
    for t, bs in enumerate(bag_sets):
        assert len(bs) <= max_width + 1, f"Bag {t} has size {len(bs)} > {max_width + 1}"

    # 1. Vertex coverage & 3. Running intersection
    for v in range(n):
        occ = [t for t in range(L) if v in bag_sets[t]]
        assert len(occ) >= 1, f"Vertex {v} not covered"
        assert occ == list(range(occ[0], occ[-1] + 1)), f"Vertex {v} non-contiguous: {occ}"

    # 2. Edge coverage
    for u in range(n):
        for v in adj[u]:
            if u < v:
                assert any((u in bs and v in bs) for bs in bag_sets), f"Edge ({u}, {v}) not covered"


def build_completeness_witness(weights, m, b, partition):
    """Construct the explicit Lemma 1 path decomposition for a YES partition S_1, ..., S_m."""
    adj, target_l, meta = build_G_star(weights, m, b)
    assert len(partition) == m
    flat = [i for part in partition for i in part]
    assert sorted(flat) == list(range(len(weights)))
    for j, part in enumerate(partition):
        assert sum(weights[i] for i in part) == b

    bags = [list(meta["K5_0"])]
    for j in range(m):
        bags.append(list(meta["K5_backbone"][j]))
        p_vs = meta["paths"][j]
        r = 0
        for i in partition[j]:
            c3s, c4s = meta["item_cliques"][i]
            w = weights[i]
            for q in range(w):
                bags.append(list(c3s[q]) + [p_vs[r + q], p_vs[r + q + 1]])
                if q < w - 1:
                    bags.append(list(c4s[q]) + [p_vs[r + q + 1]])
            r += w
    bags.append(list(meta["K5_backbone"][m]))
    bags.append(list(meta["K5_end"]))

    assert len(bags) == target_l
    verify_pd_axioms(adj, bags, max_width=4)
    return adj, target_l, bags


def solve_mlpd4_raw_sat(adj, cliques, L, width=4, rev_break_pair=None):
    """Zero-assumption pure-Boolean SAT (Cadical195) check for width <= width, length <= L PD.
    Uses exact O(n*L) monotone interval variables, exact sequential-counter bag cardinality <= width+1,
    exact edge coverage, and exact Helly clique-containment implied clauses (100% equivalent).
    Optional rev_break_pair=(cA, cB) enforces pos(cA) <= pos(cB), 100% equivalent by PD reversal."""
    n = len(adj)
    edges = [(u, v) for u in range(n) for v in adj[u] if u < v]
    vid = 1

    def new_var():
        nonlocal vid
        v = vid
        vid += 1
        return v

    x = [[new_var() for _ in range(L)] for _ in range(n)]
    A = [[new_var() for _ in range(L)] for _ in range(n)]
    B = [[new_var() for _ in range(L)] for _ in range(n)]
    clauses = []

    for v in range(n):
        for t in range(L - 1):
            clauses.append([-A[v][t], A[v][t + 1]])
            clauses.append([-B[v][t + 1], B[v][t]])
        for t in range(L):
            clauses.append([-x[v][t], A[v][t]])
            clauses.append([-x[v][t], B[v][t]])
            clauses.append([-A[v][t], -B[v][t], x[v][t]])
        clauses.append([x[v][t] for t in range(L)])

    for t in range(L):
        enc = CardEnc.atmost(lits=[x[v][t] for v in range(n)], bound=width + 1, top_id=vid - 1, encoding=EncType.seqcounter)
        clauses.extend(enc.clauses)
        vid = max(vid, enc.nv + 1)

    for u, v in edges:
        ev = [new_var() for _ in range(L)]
        for t in range(L):
            clauses.append([-ev[t], x[u][t]])
            clauses.append([-ev[t], x[v][t]])
        clauses.append(ev)

    c_vars = []
    for clq in cliques:
        cv = [new_var() for _ in range(L)]
        for t in range(L):
            for v in clq:
                clauses.append([-cv[t], x[v][t]])
        clauses.append(cv)
        c_vars.append(cv)

    if rev_break_pair is not None:
        ca, cb = rev_break_pair
        # Pure PD-reversal symmetry break: K_5^0 appears before K_5^{m+2}
        # For every t1 > t2, forbid c_vars[ca][t1] AND c_vars[cb][t2]
        for t1 in range(L):
            for t2 in range(t1):
                clauses.append([-c_vars[ca][t1], -c_vars[cb][t2]])

    with Cadical195(bootstrap_with=clauses) as s:
        ok = s.solve()
        if not ok:
            return False, None
        model = {lit for lit in s.get_model() if lit > 0}
        bags = [[v for v in range(n) if x[v][t] in model] for t in range(L)]
        verify_pd_axioms(adj, bags, max_width=width)
        return True, bags


def verify_ast_zero_float():
    src = inspect.getsource(inspect.getmodule(verify_ast_zero_float))
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (/) found; only exact // allowed")


def main():
    verify_ast_zero_float()

    # 1. Exact zero-assumption raw-graph SAT/UNSAT verification (YES, NO, and sharp L-1 / L+1 boundaries!)
    sat_cases = [
        ("YES_m1_b2_11",      [1, 1],       1, 2,  0, True,  False),
        ("YES_m1_b2_11_Lm1",  [1, 1],       1, 2, -1, False, False),
        ("YES_m2_b2_1111",    [1, 1, 1, 1], 2, 2,  0, True,  False),
        ("YES_m2_b2_1111_Lm1",[1, 1, 1, 1], 2, 2, -1, False, False),
        ("YES_m2_b2_22",      [2, 2],       2, 2,  0, True,  False),
        ("YES_m2_b2_22_Lm1",  [2, 2],       2, 2, -1, False, False),
        ("NO__m2_b2_31",      [3, 1],       2, 2,  0, False, False),
        ("NO__m2_b2_31_Lp1",  [3, 1],       2, 2, +1, True,  False),
        ("YES_m2_b3_1212",    [1, 2, 1, 2], 2, 3,  0, True,  True),
        ("NO__m2_b3_222",     [2, 2, 2],    2, 3,  0, False, True),
        ("NO__m2_b3_222_Lp1", [2, 2, 2],    2, 3, +1, True,  True),
    ]
    for name, wts, m, b, dl, exp, use_rev in sat_cases:
        adj, L0, meta = build_G_star(wts, m, b)
        L = L0 + dl
        rev = (meta["k5_0_idx"], meta["k5_end_idx"]) if use_rev else None
        got, _ = solve_mlpd4_raw_sat(adj, meta["cliques"], L, width=4, rev_break_pair=rev)
        assert got == exp, f"Mismatch on {name}: expected {exp}, got {got}"
        print(f"  SAT OK {name:20s}: |V|={len(adj):2d}, L={L:2d} (l*={L0:2d}), result={'SAT' if got else 'UNSAT'}")

    # 2. Explicit Lemma 1 completeness witnesses on 8 genuine 3-Partition YES-instances (incl. strict b/4 < w_i < b/2!)
    witness_cases = [
        ("3P_m1_b10", [3, 3, 4], 1, 10, [[0, 1, 2]]),
        ("3P_m2_b5_DKZ", [1, 1, 1, 2, 2, 3], 2, 5, [[0, 1, 5], [2, 3, 4]]),
        ("3P_m2_b10", [3, 3, 4, 3, 3, 4], 2, 10, [[0, 1, 2], [3, 4, 5]]),
        ("3P_m2_b13", [4, 4, 5, 4, 4, 5], 2, 13, [[0, 1, 2], [3, 4, 5]]),
        ("3P_m3_b15", [4, 5, 6, 4, 5, 6, 5, 5, 5], 3, 15, [[0, 1, 2], [3, 4, 5], [6, 7, 8]]),
        ("3P_m3_b20", [6, 7, 7, 6, 6, 8, 6, 7, 7], 3, 20, [[0, 1, 2], [3, 4, 5], [6, 7, 8]]),
        ("3P_m4_b20", [6, 7, 7, 6, 6, 8, 6, 6, 8, 6, 7, 7], 4, 20, [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]),
        ("3P_m5_b25", [7, 9, 9, 8, 8, 9, 7, 8, 10, 7, 9, 9, 8, 8, 9], 5, 25, [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11], [12, 13, 14]]),
    ]
    for name, wts, m, b, part in witness_cases:
        adj, L, bags = build_completeness_witness(wts, m, b, part)
        # Verify Observation 1 exact formulas for |S| = 3m!
        assert len(adj) == 4 * m * b + 13
        assert L == 3 - 2 * m + 2 * m * b
        if name != "3P_m2_b5_DKZ":
            for w in wts:
                assert b < 4 * w and 2 * w < b
        print(f"  WITNESS OK {name:14s}: |V|={len(adj):3d} == 4mb+13, len={L:3d} == 3-2m+2mb, width=4, connected=True")

    print("ALL CHECKS PASSED (AST zero-float/zero-div, 11/11 exact raw-graph Cadical195 SAT/UNSAT incl. sharp L-1/L+1, 8/8 Lemma 1 completeness witnesses)")


if __name__ == "__main__":
    main()
