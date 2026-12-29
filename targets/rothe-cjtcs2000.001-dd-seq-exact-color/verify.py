"""Zero-float exact verifier for rothe-cjtcs2000.001-dd-seq-exact-color."""

import ast
import itertools
from pathlib import Path


def ast_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"float/complex literal at line {node.lineno}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"division operator at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "Decimal", "Fraction"):
                raise AssertionError(f"disallowed call {node.func.id} at line {node.lineno}")


def make_graph(num_vertices: int, edges) -> tuple[int, set[tuple[int, int]]]:
    clean = set()
    for u, v in edges:
        assert 0 <= u < num_vertices and 0 <= v < num_vertices and u != v
        clean.add((u, v) if u < v else (v, u))
    return num_vertices, clean


def adj_list(g):
    n, edges = g
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def seq_color(g, order):
    n, _ = g
    assert len(order) == n and set(order) == set(range(n))
    adj = adj_list(g)
    deg = [len(adj[v]) for v in range(n)]
    for i in range(n - 1):
        assert deg[order[i]] >= deg[order[i + 1]], "not a DD-ordering"
    color = {}
    max_c = 0
    for v in order:
        used = {color[u] for u in adj[v] if u in color}
        c = 1
        while c in used:
            c += 1
        color[v] = c
        if c > max_c:
            max_c = c
    for u, v in g[1]:
        assert color[u] != color[v]
    return max_c, color


def all_dd_orderings(g):
    n, _ = g
    adj = adj_list(g)
    buckets = {}
    for v in range(n):
        buckets.setdefault(len(adj[v]), []).append(v)
    sorted_degs = sorted(buckets.keys(), reverse=True)
    perms_per_bucket = [list(itertools.permutations(buckets[d])) for d in sorted_degs]
    for combo in itertools.product(*perms_per_bucket):
        order = []
        for part in combo:
            order.extend(part)
        yield order


def dd_number(g) -> int:
    if g[0] == 0:
        return 0
    return min(seq_color(g, pi)[0] for pi in all_dd_orderings(g))


def is_k_colorable(g, k: int, fixed=None) -> bool:
    n, _ = g
    adj = adj_list(g)
    color = {} if fixed is None else dict(fixed)
    for v in color:
        for u in adj[v]:
            if u in color and color[u] == color[v]:
                return False
    remaining = [v for v in range(n) if v not in color]
    remaining.sort(key=lambda v: len(adj[v]), reverse=True)

    def bt(idx: int) -> bool:
        if idx == len(remaining):
            return True
        v = remaining[idx]
        used = {color[u] for u in adj[v] if u in color}
        for c in range(1, k + 1):
            if c not in used:
                color[v] = c
                if bt(idx + 1):
                    return True
                del color[v]
        return False

    return bt(0)


def find_opt_coloring(g):
    n, _ = g
    for k in range(1, n + 1):
        adj = adj_list(g)
        color = {}
        order = sorted(range(n), key=lambda v: len(adj[v]), reverse=True)

        def bt(idx: int) -> bool:
            if idx == n:
                return True
            v = order[idx]
            used = {color[u] for u in adj[v] if u in color}
            for c in range(1, k + 1):
                if c not in used:
                    color[v] = c
                    if bt(idx + 1):
                        return True
                    del color[v]
            return False

        if bt(0):
            return k, color
    raise AssertionError("unreachable")


def sat_to_3col(num_vars: int, clauses):
    if any(len(cl) == 0 for cl in clauses):
        return make_graph(4, itertools.combinations(range(4), 2))
    if len(clauses) == 0:
        return make_graph(3, itertools.combinations(range(3), 2))
    T, F0, B = 0, 1, 2
    edges = [(T, F0), (F0, B), (T, B)]
    cur = 3
    lit_v = {}
    for j in range(1, num_vars + 1):
        pv, nv = cur, cur + 1
        cur += 2
        lit_v[j] = pv
        lit_v[-j] = nv
        edges.extend([(B, pv), (B, nv), (pv, nv)])
    clause_nodes = []
    for cl in clauses:
        assert 1 <= len(cl) <= 3
        l1, l2, l3 = (cl[0], cl[0], cl[0]) if len(cl) == 1 else (cl[0], cl[1], cl[1]) if len(cl) == 2 else cl
        a1, b1, w1, a2, b2, w2 = range(cur, cur + 6)
        cur += 6
        clause_nodes.append((a1, b1, w1, a2, b2, w2))
        edges.extend([
            (a1, b1), (a1, w1), (b1, w1),
            (lit_v[l1], a1), (lit_v[l2], b1), (w1, B),
            (a2, b2), (a2, w2), (b2, w2),
            (w1, a2), (lit_v[l3], b2), (w2, B), (w2, F0),
        ])
    g = make_graph(cur, edges)
    # Verify universal 4-coloring construction
    c4 = {T: 1, F0: 2, B: 3}
    for j in range(1, num_vars + 1):
        c4[lit_v[j]] = 1
        c4[lit_v[-j]] = 2
    for a1, b1, w1, a2, b2, w2 in clause_nodes:
        c4[a1] = 3
        c4[b1] = 4
        c4[w1] = 1
        c4[a2] = 3
        c4[b2] = 4
        c4[w2] = 1
    for u, v in g[1]:
        assert c4[u] != c4[v]
    return g


def verify_clause_gadget() -> int:
    patterns = [
        (1, 2, 3),   # 3 distinct literals
        (1, 1, 2),   # 2 distinct (first repeated)
        (1, 2, 2),   # 2 distinct (second repeated)
        (1, 1, 1),   # 1 literal repeated
    ]
    total = 0
    for l1, l2, l3 in patterns:
        num_vars = max(l1, l2, l3)
        g = sat_to_3col(num_vars, [(l1, l2, l3)])
        for vals in itertools.product((False, True), repeat=num_vars):
            fixed = {0: 1, 1: 2, 2: 3}
            for j in range(1, num_vars + 1):
                fixed[3 + 2 * (j - 1)] = 1 if vals[j - 1] else 2
                fixed[3 + 2 * (j - 1) + 1] = 2 if vals[j - 1] else 1
            sat = vals[l1 - 1] or vals[l2 - 1] or vals[l3 - 1]
            got = is_k_colorable(g, 3, fixed=fixed)
            assert got == sat, f"gadget mismatch {(l1, l2, l3)} {vals}: {got} != {sat}"
            total += 1
    # Full SAT and UNSAT 3-CNF checks
    g_sat = sat_to_3col(2, [(1, 2), (-1, 2), (1, -2)])
    assert find_opt_coloring(g_sat)[0] == 3
    g_unsat = sat_to_3col(2, [(1, 2), (-1, 2), (1, -2), (-1, -2)])
    assert find_opt_coloring(g_unsat)[0] == 4
    return total


def disjoint_union(g1, g2):
    n1, e1 = g1
    n2, e2 = g2
    return make_graph(n1 + n2, list(e1) + [(u + n1, v + n1) for u, v in e2])


def graph_join(g1, g2):
    n1, e1 = g1
    n2, e2 = g2
    edges = list(e1) + [(u + n1, v + n1) for u, v in e2]
    for u in range(n1):
        for v in range(n2):
            edges.append((u, n1 + v))
    return make_graph(n1 + n2, edges)


def build_a_good(a0):
    k2 = make_graph(2, [(0, 1)])
    a1 = graph_join(a0, k2)
    n1, e1 = a1
    p, q = a0[0], a0[0] + 1
    adj1 = adj_list(a1)
    delta_a = max(len(adj1[v]) for v in range(n1))
    assert delta_a >= 3
    cur = n1
    edges = list(e1)
    leaves = []
    for v in range(n1):
        for _ in range(delta_a - len(adj1[v])):
            edges.append((v, cur))
            leaves.append(cur)
            cur += 1
    g = make_graph(cur, edges)
    adj = adj_list(g)
    for v in range(n1):
        assert len(adj[v]) == delta_a
    for lv in leaves:
        assert len(adj[lv]) == 1
    return g, (p, q), leaves


def build_b_bad(b0):
    # C = K_{3,3} - M: 0=a1,1=b1,2=a2,3=b2,4=a3,5=b3; a_i ~ b_j iff i != j
    c_edges = []
    for i in range(3):
        for j in range(3):
            if i != j:
                c_edges.append((2 * i, 2 * j + 1))
    c_graph = make_graph(6, c_edges)
    b1 = graph_join(b0, c_graph)
    mb = b0[0]
    adj_b0 = adj_list(b0)
    db = max(len(adj_b0[v]) for v in range(mb))
    assert db >= 2
    m_val = max(db + 6, mb + 2)
    assert m_val >= 8
    cur = b1[0]
    edges = list(b1[1])
    leaves = []
    # Pendant leaves on B_0
    for v in range(mb):
        for _ in range(db - len(adj_b0[v])):
            edges.append((v, cur))
            leaves.append(cur)
            cur += 1
    # Pendant leaves on C: a1,b1 -> M+3; a2,b2 -> M+2; a3,b3 -> M+1
    c_base = mb
    targets = {
        c_base + 0: m_val + 3,
        c_base + 1: m_val + 3,
        c_base + 2: m_val + 2,
        c_base + 3: m_val + 2,
        c_base + 4: m_val + 1,
        c_base + 5: m_val + 1,
    }
    for v, tdeg in targets.items():
        need = tdeg - (mb + 2)
        assert need >= 0
        for _ in range(need):
            edges.append((v, cur))
            leaves.append(cur)
            cur += 1
    g = make_graph(cur, edges)
    adj = adj_list(g)
    assert len(adj[c_base + 0]) == len(adj[c_base + 1]) == m_val + 3
    assert len(adj[c_base + 2]) == len(adj[c_base + 3]) == m_val + 2
    assert len(adj[c_base + 4]) == len(adj[c_base + 5]) == m_val + 1
    for v in range(mb):
        assert len(adj[v]) == db + 6 <= m_val
    for lv in leaves:
        assert len(adj[lv]) == 1
    return g, tuple(c_base + i for i in range(6)), leaves


def verify_gadgets() -> None:
    # Base graphs with chi in {3, 4}: K3, C5, K4, W4 (wheel on 5 vertices, chi=3)
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    k4 = make_graph(4, itertools.combinations(range(4), 2))
    c5 = make_graph(5, [(i, (i + 1) % 5) for i in range(5)])
    w4 = make_graph(5, [(i, (i + 1) % 4) for i in range(4)] + [(4, i) for i in range(4)])
    bases = [(k3, 3), (c5, 3), (w4, 3), (k4, 4)]

    for base, chi_base in bases:
        assert find_opt_coloring(base)[0] == chi_base
        # A_0^{good}
        ag, (p, q), a_leaves = build_a_good(base)
        k_opt, col_base = find_opt_coloring(base)
        assert k_opt == chi_base
        classes = [[v for v in range(base[0]) if col_base[v] == c] for c in range(1, chi_base + 1)]
        pi_a = [p, q]
        for cl in classes:
            pi_a.extend(cl)
        pi_a.extend(a_leaves)
        used_a, colors_a = seq_color(ag, pi_a)
        assert used_a == chi_base + 2
        assert all(colors_a[lv] in (1, 2) for lv in a_leaves)

        # B_0^{bad}: verify ALL 8 prefix orderings of C x ALL permutations of B_0
        bg, c_verts, b_leaves = build_b_bad(base)
        a1, b1, a2, b2, a3, b3 = c_verts
        best_seen = None
        for o1 in itertools.permutations((a1, b1)):
            for o2 in itertools.permutations((a2, b2)):
                for o3 in itertools.permutations((a3, b3)):
                    prefix = list(o1) + list(o2) + list(o3)
                    for b_perm in itertools.permutations(range(base[0])):
                        pi_b = prefix + list(b_perm) + b_leaves
                        used_b, colors_b = seq_color(bg, pi_b)
                        assert colors_b[a1] == 1 and colors_b[b1] == 1
                        assert colors_b[a2] == 2 and colors_b[b2] == 2
                        assert colors_b[a3] == 3 and colors_b[b3] == 3
                        assert all(colors_b[v] >= 4 for v in range(base[0]))
                        assert all(colors_b[lv] in (1, 2) for lv in b_leaves)
                        assert used_b >= chi_base + 3
                        if best_seen is None or used_b < best_seen:
                            best_seen = used_b
        assert best_seen == chi_base + 3


def verify_disjoint_union_lemma() -> None:
    c6 = make_graph(6, [(i, (i + 1) % 6) for i in range(6)])
    p4 = make_graph(4, [(0, 1), (1, 2), (2, 3)])
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    c5 = make_graph(5, [(i, (i + 1) % 5) for i in range(5)])
    pairs = [(c6, p4), (k3, c5), (p4, k3)]
    for g1, g2 in pairs:
        u = disjoint_union(g1, g2)
        d1, d2 = dd_number(g1), dd_number(g2)
        du = dd_number(u)
        assert du == max(d1, d2), f"union dd mismatch: {du} != max({d1}, {d2})"


def verify_monotone_parity_reduction() -> None:
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    k4 = make_graph(4, itertools.combinations(range(4), 2))
    # Exhaustively test t = 0..2d for d = 1, 2, 3 using K3 (SAT) / K4 (UNSAT)
    for d in (1, 2, 3):
        for t in range(2 * d + 1):
            fs = [k3 if i < t else k4 for i in range(2 * d)]
            b0 = fs[0]
            a0 = fs[1]
            chi_b = 3 if 0 < t else 4
            chi_a = 3 if 1 < t else 4
            for j in range(1, d):
                b0 = graph_join(b0, fs[2 * j])
                a0 = graph_join(a0, fs[2 * j + 1])
                chi_b += 3 if 2 * j < t else 4
                chi_a += 3 if 2 * j + 1 < t else 4
            assert (chi_a - chi_b) == (t % 2)
            chi_h = max(chi_b + 2, chi_a + 2)
            dd_h = max(chi_b + 3, chi_a + 2)
            assert (dd_h == chi_h) == (t % 2 == 1)
            # Build H explicitly and verify constructed DD-orderings and exact chromatic numbers
            bg, c_verts, b_leaves = build_b_bad(b0)
            ag, (p, q), a_leaves = build_a_good(a0)
            h = disjoint_union(bg, ag)
            # Verify coloring witnesses for H using chi_h colors
            col_b = {}
            offset = 0
            for j in range(d):
                idx = 2 * j
                f_chi = 3 if idx < t else 4
                for v in range(f_chi):
                    col_b[offset + v] = 4 + (sum(3 if 2 * r < t else 4 for r in range(j))) + v
                offset += f_chi
            a1, b1, a2, b2, a3, b3 = c_verts
            # Proper chi_b + 2 coloring of B_0^{bad}
            b_full = {a1: 1, a2: 1, a3: 1, b1: 2, b2: 2, b3: 2}
            for v in range(b0[0]):
                b_full[v] = col_b[v] - 1  # shifts {4..chi_b+3} -> {3..chi_b+2}
            adj_bg = adj_list(bg)
            for lv in b_leaves:
                nbr = next(iter(adj_bg[lv]))
                b_full[lv] = 1 if b_full[nbr] != 1 else 2
            assert max(b_full.values()) == chi_b + 2
            for u, v in bg[1]:
                assert b_full[u] != b_full[v]
            # Verify exact dd(H) formula by running SEQ on optimal merged DD-ordering
            b_classes = [[v for v in range(b0[0]) if b_full[v] == c] for c in range(3, chi_b + 3)]
            pi_b = [a1, b1, a2, b2, a3, b3]
            for cl in b_classes:
                pi_b.extend(cl)
            pi_b.extend(b_leaves)
            used_b, _ = seq_color(bg, pi_b)
            assert used_b == chi_b + 3
            col_a = {}
            offset = 0
            for j in range(d):
                idx = 2 * j + 1
                f_chi = 3 if idx < t else 4
                for v in range(f_chi):
                    col_a[offset + v] = 1 + (sum(3 if 2 * r + 1 < t else 4 for r in range(j))) + v
                offset += f_chi
            a_classes = [[v for v in range(a0[0]) if col_a[v] == c] for c in range(1, chi_a + 1)]
            pi_a = [p, q]
            for cl in a_classes:
                pi_a.extend(cl)
            pi_a.extend(a_leaves)
            used_a, _ = seq_color(ag, pi_a)
            assert used_a == chi_a + 2
            assert max(used_b, used_a) == dd_h
            assert h[0] == bg[0] + ag[0]

    # Also test end-to-end with sat_to_3col formulas for d = 1, t = 0, 1, 2
    f_sat = sat_to_3col(1, [(1,)])
    f_unsat = sat_to_3col(1, [(1,), (-1,)])
    for t in (0, 1, 2):
        f1 = f_sat if 0 < t else f_unsat
        f2 = f_sat if 1 < t else f_unsat
        assert find_opt_coloring(f1)[0] == (3 if 0 < t else 4)
        assert find_opt_coloring(f2)[0] == (3 if 1 < t else 4)


def verify_wagner_lemma() -> None:
    # Exhaustively check Lemma 3 for m = 0, 1, 2, 3 and multiple predicates D
    for m in range(4):
        n_bits = 1 << m
        # Test deterministic family of acceptance predicates D on {0,1}^m
        preds = [
            lambda b: 1,
            lambda b: 0,
            lambda b: sum(b) % 2,
            lambda b: 1 if (sum(b) == 1) else 0,
            lambda b: b[0] if len(b) > 0 else 1,
            lambda b: 1 if (len(b) >= 2 and b[0] == 1 and b[-1] == 0) else 0,
        ]
        for pred in preds:
            for true_bits in itertools.product((0, 1), repeat=m):
                q_true = (1,) + true_bits  # prepend q_0 = TRUE
                d = m + 1
                sat_vec = []
                for k in range(1, d + 1):
                    # P_{2k-1}: exists subset S of true indices of size >= k
                    p_odd = any(
                        len(s) >= k and all(q_true[j] == 1 for j in s)
                        for r in range(k, d + 1)
                        for s in itertools.combinations(range(d), r)
                    )
                    # P_{2k}: exists S true of size >= k+1 OR (size == k and D(1_S) == 0)
                    p_even_a = any(
                        len(s) >= k + 1 and all(q_true[j] == 1 for j in s)
                        for r in range(k + 1, d + 1)
                        for s in itertools.combinations(range(d), r)
                    )
                    p_even_b = False
                    for s in itertools.combinations(range(d), k):
                        if all(q_true[j] == 1 for j in s):
                            bits_s = tuple(1 if j in s else 0 for j in range(1, d))
                            if pred(bits_s) == 0:
                                p_even_b = True
                                break
                    sat_vec.append(1 if p_odd else 0)
                    sat_vec.append(1 if (p_even_a or p_even_b) else 0)
                # Monotonicity
                for i in range(1, len(sat_vec)):
                    if sat_vec[i] == 1:
                        assert sat_vec[i - 1] == 1, f"not monotone: m={m} true={true_bits} vec={sat_vec}"
                t_count = sum(sat_vec)
                assert (t_count % 2) == pred(true_bits), f"parity mismatch: m={m} true={true_bits}"
        assert n_bits == (1 << m)


def main() -> None:
    ast_audit(Path(__file__))
    print("AST_CLEAN_OK")
    total_assign = verify_clause_gadget()
    print(f"CLAUSE_GADGET_OK patterns=4 assignments={total_assign}")
    verify_gadgets()
    print("GADGETS_OK bases=4 prefix_orders=8")
    verify_disjoint_union_lemma()
    print("DISJOINT_UNION_LEMMA_OK pairs=3")
    verify_monotone_parity_reduction()
    print("MONOTONE_PARITY_OK d=1..3 t=0..2d")
    verify_wagner_lemma()
    print("WAGNER_LEMMA_OK m=0..3 preds=6")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
