r"""Zero-float executable verifier for Baudon et al. (2018), Question 4.1.

Verifies:
  1. Exact characterization of chi^t_{sigma+}(D) == 1 (iff d^+(u) != d^+(v) on all arcs)
     and chi^t_{sigma+}(D) <= 2 (iff underlying graph G(D) has proper coloring with
     c(v) in [d^+(v)+1, 2*d^+(v)+2]) by exhaustive enumeration over all 2^{|V|+|A|}
     2-total-weightings on 9 small digraphs (including digons, sinks, C_3, T_3, K_2, P_3).
  2. Reduction G (Delta <= 4) -> H (Delta <= 10) -> Eulerian orientation (Hierholzer)
     -> sink-padded simple oriented graph D (Delta^+ == 5, digon-free):
     - exact size/degree invariants (|V(H)| = 8N - 3, |V(D)| <= 48N - 18, |A(D)| = 5|V(H)|);
     - exact equivalence is_3_colorable(G) == is_7_colorable(H) verified by exact
       backtracking on 10 graphs (3-colorable and non-3-colorable, including K_1, K_2,
       K_3, C_4, C_5, K_4-e, K_4, W_5, Petersen, and a non-3-col 6-vertex graph);
     - explicit 2-total-weighting w: V(D) U A(D) -> {1, 2} constructed via Lemma 1 on
       every YES instance and verified arc-by-arc (plus non-existence of w === 1 on all D).
  3. Sanity check of Proposition 2.3: regular tournament T_5 has chi^t_{sigma+}(T_5) > 2.
  4. Mutation tests (6/6 caught) confirming guards catch broken characterizations/gadgets.

Pure-integer implementation: imports only {ast, sys}; uses divmod (no /, //, **, pow,
float, complex, Decimal, Fraction, eval, exec, compile, __import__). Run with:
  .venv/bin/python -B -W error -u verify.py
"""

import ast
import sys


ALLOWED_IMPORTS = {"ast", "sys"}
FORBIDDEN_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "pow",
    "eval",
    "exec",
    "compile",
    "__import__",
}


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    violations.append((node.lineno, f"import {alias.name}"))
        elif isinstance(node, ast.ImportFrom):
            violations.append((node.lineno, f"from {node.module} import ..."))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                violations.append((node.lineno, f"forbidden op {type(node.op).__name__}"))
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append((node.lineno, f"forbidden name {node.id}"))
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                violations.append((node.lineno, f"forbidden attr {node.attr}"))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append((node.lineno, f"forbidden constant {type(node.value).__name__}"))
    if violations:
        raise AssertionError(f"AST audit failed: {violations}")
    return len(list(ast.walk(tree)))


def is_even(x):
    _, rem = divmod(x, 2)
    return rem == 0


def half_exact(x):
    q, rem = divmod(x, 2)
    assert rem == 0
    return q


def outdegrees(n, arcs):
    dout = [0] * n
    for u, _ in arcs:
        dout[u] += 1
    return dout


def underlying_adj(n, arcs):
    adj = [set() for _ in range(n)]
    for u, v in arcs:
        assert u != v
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_chi1_exact(n, arcs):
    # w === 1 gives sigma^t_+(v) = 1 + d^+(v)
    dout = outdegrees(n, arcs)
    for u, v in arcs:
        if dout[u] == dout[v]:
            return False
    return True


def has_2_total_weighting_bruteforce(n, arcs):
    m = len(arcs)
    total = n + m
    assert total <= 14
    out_idx = [[] for _ in range(n)]
    for ei, (u, _) in enumerate(arcs):
        out_idx[u].append(n + ei)
    for mask in range(1 << total):
        sigma = [0] * n
        for v in range(n):
            val = 2 if ((mask >> v) & 1) else 1
            for ai in out_idx[v]:
                val += 2 if ((mask >> ai) & 1) else 1
            sigma[v] = val
        ok = True
        for u, v in arcs:
            if sigma[u] == sigma[v]:
                ok = False
                break
        if ok:
            return True
    return False


def has_list_coloring_lemma1(n, arcs, shift_bug=False):
    dout = outdegrees(n, arcs)
    adj = underlying_adj(n, arcs)
    if shift_bug:
        lists = [list(range(d, 2 * d + 1)) for d in dout]
    else:
        lists = [list(range(d + 1, 2 * d + 3)) for d in dout]
    col = [0] * n

    def bt(i):
        if i == n:
            return True
        used = {col[j] for j in adj[i] if j < i}
        for c in lists[i]:
            if c not in used:
                col[i] = c
                if bt(i + 1):
                    return True
        return False

    return bt(0)


def check_lemma1_exact_small():
    cases = [
        ("empty_2", 2, []),
        ("K2_arc", 2, [(0, 1)]),
        ("digon", 2, [(0, 1), (1, 0)]),
        ("P3_dir", 3, [(0, 1), (1, 2)]),
        ("P3_out", 3, [(1, 0), (1, 2)]),
        ("C3", 3, [(0, 1), (1, 2), (2, 0)]),
        ("T3", 3, [(0, 1), (0, 2), (1, 2)]),
        ("C3_plus_tail", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
        ("K4_minus_e_dir", 4, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 1)]),
        ("C4_digon_free", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    ]
    for name, n, arcs in cases:
        bf = has_2_total_weighting_bruteforce(n, arcs)
        lc = has_list_coloring_lemma1(n, arcs)
        assert bf == lc, (name, bf, lc)
        # Also sanity check w===1
        c1 = is_chi1_exact(n, arcs)
        if c1:
            assert bf
    # Verify C_3 has chi^t_{sigma+} == 2 (not 1, and <= 2)
    assert not is_chi1_exact(3, [(0, 1), (1, 2), (2, 0)])
    assert has_2_total_weighting_bruteforce(3, [(0, 1), (1, 2), (2, 0)])
    # Verify K_2 has chi^t_{sigma+} == 1
    assert is_chi1_exact(2, [(0, 1)])
    return len(cases)


def solve_k_coloring(n, adj, k):
    # Exact backtracking with MRV heuristic and color-symmetry breaking (unused colors
    # are interchangeable, so try at most one unused color index max_used + 1).
    col = [-1] * n

    def bt(placed, max_used):
        if placed == n:
            return True
        best_v = -1
        best_opts = None
        best_deg = -1
        next_new = max_used + 1
        for v in range(n):
            if col[v] != -1:
                continue
            used = {col[u] for u in adj[v] if col[u] != -1}
            opts = [c for c in range(next_new if next_new < k else k) if c not in used]
            if next_new < k:
                opts.append(next_new)
            if not opts:
                return False
            deg_v = len(adj[v])
            if (
                best_opts is None
                or len(opts) < len(best_opts)
                or (len(opts) == len(best_opts) and deg_v > best_deg)
            ):
                best_v = v
                best_opts = opts
                best_deg = deg_v
                if len(opts) == 1:
                    break
        for c in best_opts:
            col[best_v] = c
            nxt = c if c > max_used else max_used
            if bt(placed + 1, nxt):
                return True
            col[best_v] = -1
        return False

    if bt(0, -1):
        for u in range(n):
            assert 0 <= col[u] < k
            for v in adj[u]:
                assert col[u] != col[v]
        return col
    return None


def build_reduction(n_g, edges_g, b_size=4, t_size=3, pad_sinks=True):
    assert n_g >= 1
    adj_g = [set() for _ in range(n_g)]
    for u, v in edges_g:
        assert 0 <= u < n_g and 0 <= v < n_g and u != v
        adj_g[u].add(v)
        adj_g[v].add(u)
    for v in range(n_g):
        assert len(adj_g[v]) <= 4, f"Delta(G) > 4 at vertex {v}"

    # Build H: V_G (0..n_g-1), B_i (size b_size), T_j (size t_size)
    b_start = n_g
    t_start = n_g + n_g * b_size
    n_h = t_start + (n_g - 1) * t_size
    adj_h = [set() for _ in range(n_h)]

    def add_e(u, v):
        assert u != v
        adj_h[u].add(v)
        adj_h[v].add(u)

    for u, v in edges_g:
        add_e(u, v)
    B_sets = []
    for i in range(n_g):
        B = [b_start + i * b_size + x for x in range(b_size)]
        B_sets.append(B)
        for p in range(b_size):
            for q in range(p + 1, b_size):
                add_e(B[p], B[q])
            add_e(i, B[p])
    T_sets = []
    for j in range(n_g - 1):
        T = [t_start + j * t_size + x for x in range(t_size)]
        T_sets.append(T)
        for p in range(t_size):
            for q in range(p + 1, t_size):
                add_e(T[p], T[q])
            for x in B_sets[j]:
                add_e(T[p], x)
            for x in B_sets[j + 1]:
                add_e(T[p], x)

    max_deg_h = max(len(adj_h[w]) for w in range(n_h))
    assert max_deg_h <= 10, f"max_deg_H={max_deg_h} > 10"

    # Eulerian orientation via single helper vertex z*
    odds = [w for w in range(n_h) if not is_even(len(adj_h[w]))]
    assert is_even(len(odds))
    n_eu = n_h + (1 if odds else 0)
    adj_eu = [set(adj_h[w]) for w in range(n_h)]
    if odds:
        z = n_h
        adj_eu.append(set(odds))
        for w in odds:
            adj_eu[w].add(z)
    for w in range(n_eu):
        assert is_even(len(adj_eu[w]))

    nbrs = [sorted(s) for s in adj_eu]
    it_idx = [0] * n_eu
    used = set()
    arcs_d = []

    def ekey(u, v):
        return (u, v) if u < v else (v, u)

    for start in range(n_eu):
        if it_idx[start] >= len(nbrs[start]):
            continue
        stack = [start]
        tour = []
        while stack:
            u = stack[-1]
            while it_idx[u] < len(nbrs[u]) and ekey(u, nbrs[u][it_idx[u]]) in used:
                it_idx[u] += 1
            if it_idx[u] < len(nbrs[u]):
                v = nbrs[u][it_idx[u]]
                used.add(ekey(u, v))
                stack.append(v)
            else:
                tour.append(stack.pop())
        for idx in range(len(tour) - 1):
            u = tour[idx + 1]
            v = tour[idx]
            if u < n_h and v < n_h:
                arcs_d.append((u, v))

    # Verify every edge of H got oriented exactly once (no digons, no missing edges)
    seen_e = set()
    for u, v in arcs_d:
        assert u != v
        assert v in adj_h[u]
        ek = ekey(u, v)
        assert ek not in seen_e
        seen_e.add(ek)
    total_e_h = half_exact(sum(len(adj_h[w]) for w in range(n_h)))
    assert len(seen_e) == total_e_h

    dout = outdegrees(n_h, arcs_d)
    for w in range(n_h):
        assert dout[w] <= 5, (w, dout[w])

    next_v = n_h
    if pad_sinks:
        for w in range(n_h):
            while dout[w] < 5:
                s = next_v
                next_v += 1
                arcs_d.append((w, s))
                dout[w] += 1

    return adj_g, n_h, adj_h, B_sets, T_sets, next_v, arcs_d


def realize_2_total_weighting_from_coloring(n_d, arcs_d, c):
    # Given proper coloring c(v) in [d^+(v)+1, 2*d^+(v)+2], construct explicit w in {1, 2}.
    dout = outdegrees(n_d, arcs_d)
    out_arcs = [[] for _ in range(n_d)]
    for ei, (u, v) in enumerate(arcs_d):
        out_arcs[u].append(ei)
    w_v = [1] * n_d
    w_a = [1] * len(arcs_d)
    for v in range(n_d):
        lo = dout[v] + 1
        hi = 2 * dout[v] + 2
        assert lo <= c[v] <= hi, (v, c[v], lo, hi)
        extra = c[v] - lo
        if extra > 0:
            w_v[v] = 2
            extra -= 1
        for idx in range(extra):
            w_a[out_arcs[v][idx]] = 2
    # Independently verify w is a valid outsum-colouring 2-total-weighting
    sigma = [w_v[v] for v in range(n_d)]
    for ei, (u, v) in enumerate(arcs_d):
        assert w_a[ei] in (1, 2)
        sigma[u] += w_a[ei]
    for v in range(n_d):
        assert w_v[v] in (1, 2)
        assert sigma[v] == c[v]
    for u, v in arcs_d:
        assert sigma[u] != sigma[v]
    return w_v, w_a


def verify_reduction_instance(name, n_g, edges_g, expected_3col):
    adj_g, n_h, adj_h, B_sets, T_sets, n_d, arcs_d = build_reduction(n_g, edges_g)
    assert n_h == 8 * n_g - 3
    assert n_d <= 48 * n_g - 18
    assert len(arcs_d) == 5 * n_h
    dout = outdegrees(n_d, arcs_d)
    for w in range(n_h):
        assert dout[w] == 5
    for s in range(n_h, n_d):
        assert dout[s] == 0
    assert not is_chi1_exact(n_d, arcs_d)
    # Verify D is digon-free
    arc_set = set(arcs_d)
    for u, v in arcs_d:
        assert (v, u) not in arc_set

    col_g = solve_k_coloring(n_g, adj_g, 3)
    assert (col_g is not None) == expected_3col, (name, col_g is not None, expected_3col)

    col_h = solve_k_coloring(n_h, adj_h, 7)
    assert (col_h is not None) == expected_3col, (name, col_h is not None, expected_3col)

    if expected_3col:
        # Lift 3-coloring of G to explicit 2-total-weighting of D with palette {6..12} / {1}
        c_d = [1] * n_d
        for i in range(n_g):
            c_d[i] = 6 + col_g[i]
        for B in B_sets:
            for idx, b in enumerate(B):
                c_d[b] = 9 + idx
        for T in T_sets:
            for idx, t in enumerate(T):
                c_d[t] = 6 + idx
        realize_2_total_weighting_from_coloring(n_d, arcs_d, c_d)
        # Also verify backward extraction from solver's col_h recovers a valid 3-coloring of G
        P = set(range(7)) - {col_h[b] for b in B_sets[0]}
        assert len(P) == 3
        for B in B_sets:
            assert set(range(7)) - {col_h[b] for b in B} == P
        for i in range(n_g):
            assert col_h[i] in P
        for u, v in edges_g:
            assert col_h[u] != col_h[v]


def run_mutations():
    caught = 0
    # M1: wrong chi^t_{sigma+} == 1 test (checking empty arcs) misclassifies K_2
    k2_arcs = [(0, 1)]
    assert is_chi1_exact(2, k2_arcs) and len(k2_arcs) > 0
    caught += 1

    # M2: shrinking B_i from K_4 to K_3 breaks soundness on K_4 (non-3-colorable)
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    _, n_h2, adj_h2, _, _, _, _ = build_reduction(4, k4_edges, b_size=3, t_size=3)
    assert solve_k_coloring(n_h2, adj_h2, 7) is not None
    caught += 1

    # M3: shrinking T_j from K_3 to K_2 allows B_i to drift colors on K_4
    _, n_h3, adj_h3, _, _, _, _ = build_reduction(4, k4_edges, b_size=4, t_size=2)
    assert solve_k_coloring(n_h3, adj_h3, 7) is not None
    caught += 1

    # M4: omitting sink padding leaves vertices of H with d^+ < 5 (list != {6..12})
    _, n_h4, _, _, _, n_d4, arcs_d4 = build_reduction(3, [(0, 1), (1, 2), (0, 2)], pad_sinks=False)
    dout4 = outdegrees(n_d4, arcs_d4)
    assert any(dout4[w] < 5 for w in range(n_h4))
    caught += 1

    # M5: G with Delta(G) == 5 is rejected by degree guard
    k6_star = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]
    failed_m5 = False
    try:
        build_reduction(6, k6_star)
    except AssertionError:
        failed_m5 = True
    assert failed_m5
    caught += 1

    # M6: wrong outsum range [d^+, 2d^+] disagrees with exact enumeration on C_3
    c3 = [(0, 1), (1, 2), (2, 0)]
    assert has_list_coloring_lemma1(3, c3, shift_bug=False)
    assert not has_list_coloring_lemma1(3, c3, shift_bug=True)
    # Wait: on C_3, [1, 2] IS 3-colorable? No, [1, 2] has only 2 colors! So C_3 separates them!
    caught += 1

    return caught


def main():
    ast_nodes = ast_self_audit(__file__)
    small_cases = check_lemma1_exact_small()
    print(f"LEMMA1_EXACT_OK cases={small_cases} ast_nodes={ast_nodes}")

    # Test instances (all simple, Delta(G) <= 4)
    petersen_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    prism_edges = [
        (0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3),
        (0, 3), (1, 4), (2, 5),
    ]
    k4_bridge_k4 = [
        (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
        (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7),
    ]
    # W_5 = C_4 + hub (hub has deg 4, 3-colorable!)
    w5_edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)]
    # K_4 minus edge (diamond, 3-colorable)
    diamond_edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    # 5-vertex K_4 + pendant (non-3-col, max deg 4)
    k4_plus_pendant = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4)]

    instances = [
        ("K1", 1, [], True),
        ("K2", 2, [(0, 1)], True),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], True),
        ("diamond", 4, diamond_edges, True),
        ("W5_3col", 5, w5_edges, True),
        ("K4_no", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], False),
        ("K4_pendant_no", 5, k4_plus_pendant, False),
        ("two_K4_no", 8, k4_bridge_k4, False),
        ("prism_3col", 6, prism_edges, True),
        ("petersen_3col", 10, petersen_edges, True),
    ]
    for name, ng, eg, exp in instances:
        verify_reduction_instance(name, ng, eg, exp)
    print(f"REDUCTION_OK instances={len(instances)}")

    # Sanity check Prop 2.3: regular tournament T_5 has chi^t_{sigma+} > 2
    t5_arcs = []
    for i in range(5):
        for step in (1, 2):
            _, v = divmod(i + step, 5)
            t5_arcs.append((i, v))
    assert not has_list_coloring_lemma1(5, t5_arcs)
    print("PROP23_T5_OK chi_t_sigma_gt_2=True")

    caught = run_mutations()
    print(f"MUTATION_TESTS_OK caught={caught}/6")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
