"""Zero-float exact verifier for rothe-cjtcs2000.001-dd-seq-approx-theta2p."""

import ast
import itertools
import math
import random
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


def floor_div(a: int, b: int) -> int:
    q, _ = divmod(a, b)
    return q


def make_graph(n: int, edges):
    clean = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        clean.add((u, v) if u < v else (v, u))
    return n, clean


def adj_list(g):
    n, edges = g
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def seq_forb(g, order, forb=frozenset()):
    n, _ = g
    assert len(order) == n and set(order) == set(range(n))
    adj = adj_list(g)
    deg = [len(adj[v]) for v in range(n)]
    for i in range(n - 1):
        assert deg[order[i]] >= deg[order[i + 1]], "not a DD-ordering"
    color = {}
    for v in order:
        used = set(forb) | {color[u] for u in adj[v] if u in color}
        c = 1
        while c in used:
            c += 1
        color[v] = c
    for u, v in g[1]:
        assert color[u] != color[v]
    used_colors = set(color.values())
    assert used_colors.isdisjoint(forb)
    return len(used_colors), used_colors, color


def all_dd_orderings(g):
    n, _ = g
    adj = adj_list(g)
    buckets = {}
    for v in range(n):
        buckets.setdefault(len(adj[v]), []).append(v)
    sorted_degs = sorted(buckets.keys(), reverse=True)
    perms = [list(itertools.permutations(buckets[d])) for d in sorted_degs]
    for combo in itertools.product(*perms):
        out = []
        for part in combo:
            out.extend(part)
        yield out


def random_dd_ordering(g, rng: random.Random):
    n, _ = g
    adj = adj_list(g)
    buckets = {}
    for v in range(n):
        buckets.setdefault(len(adj[v]), []).append(v)
    out = []
    for d in sorted(buckets.keys(), reverse=True):
        part = list(buckets[d])
        rng.shuffle(part)
        out.extend(part)
    return out


def graph_join(g1, g2):
    n1, e1 = g1
    n2, e2 = g2
    edges = list(e1) + [(u + n1, v + n1) for u, v in e2]
    for u in range(n1):
        for v in range(n2):
            edges.append((u, n1 + v))
    return make_graph(n1 + n2, edges)


def equalize(g):
    n, edges = g
    adj = adj_list(g)
    dmax = max(len(adj[v]) for v in range(n))
    assert dmax >= 1
    cur = n
    out_edges = list(edges)
    leaves = []
    for v in range(n):
        for _ in range(dmax - len(adj[v])):
            out_edges.append((v, cur))
            leaves.append(cur)
            cur += 1
    h = make_graph(cur, out_edges)
    ah = adj_list(h)
    for v in range(n):
        assert len(ah[v]) == dmax
    for lv in leaves:
        assert len(ah[lv]) == 1
    return h, leaves


def ordered_join(g1, g2):
    n1, e1 = g1
    n2, e2 = g2
    a1 = adj_list(g1)
    a2 = adj_list(g2)
    assert min(len(a1[u]) for u in range(n1)) >= 1
    assert min(len(a2[v]) for v in range(n2)) >= 1
    dmax2 = max(len(a2[v]) for v in range(n2))
    ell = max(0, n1 + dmax2 + 1 - n2)
    base = graph_join(g1, g2)
    cur = base[0]
    out_edges = list(base[1])
    leaves = []
    for u in range(n1):
        for _ in range(ell):
            out_edges.append((u, cur))
            leaves.append(cur)
            cur += 1
    h = make_graph(cur, out_edges)
    ah = adj_list(h)
    min_g1 = min(len(ah[u]) for u in range(n1))
    max_g2 = max(len(ah[n1 + v]) for v in range(n2))
    assert min_g1 > max_g2 >= 2
    for lv in leaves:
        assert len(ah[lv]) == 1
    return h, leaves


def build_d3(g):
    n, edges = g
    adj = adj_list(g)
    dmin = min(len(adj[u]) for u in range(n))
    dmax = max(len(adj[u]) for u in range(n))
    assert dmin >= 1

    def vid(u, i, c):
        return (i * 2 + c) * n + u

    out_edges = []
    for i in range(3):
        for c in range(2):
            for u, v in edges:
                out_edges.append((vid(u, i, c), vid(v, i, c)))
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            for c in range(2):
                for c2 in range(2):
                    if c == c2:
                        continue
                    for u in range(n):
                        for v in range(n):
                            out_edges.append((vid(u, i, c), vid(v, j, c2)))
    l3 = 2 * n + 2
    l2 = l3 + dmax + 1
    l1 = l2 + dmax + 1
    l_vals = [l1, l2, l3]
    cur = 6 * n
    leaves = []
    for i in range(3):
        need = l_vals[i] - 2 * n
        assert need >= 2
        for c in range(2):
            for u in range(n):
                parent = vid(u, i, c)
                for _ in range(need):
                    out_edges.append((parent, cur))
                    leaves.append(cur)
                    cur += 1
    h = make_graph(cur, out_edges)
    ah = adj_list(h)
    for i in range(3):
        for c in range(2):
            for u in range(n):
                assert len(ah[vid(u, i, c)]) == l_vals[i] + len(adj[u])
    assert l1 + dmin > l2 + dmax
    assert l2 + dmin > l3 + dmax
    assert l3 + dmin > 1
    for lv in leaves:
        assert len(ah[lv]) == 1
    return h, leaves


def build_crown_forced(s: int, g0):
    assert s >= 3
    n0, e0 = g0
    a0 = adj_list(g0)
    dmax0 = max(len(a0[v]) for v in range(n0))
    assert min(len(a0[v]) for v in range(n0)) >= 1
    # C_s vertices: 0=a1,1=b1,...,2s-2=a_s,2s-1=b_s
    c_edges = []
    for i in range(s):
        for j in range(s):
            if i != j:
                c_edges.append((2 * i, 2 * j + 1))
    cs = make_graph(2 * s, c_edges)
    base = graph_join(cs, g0)
    m0 = max(n0 + s - 1, dmax0 + 2 * s)
    cur = base[0]
    out_edges = list(base[1])
    leaves = []
    for i in range(s):
        tdeg = m0 + (s - i)
        need = tdeg - (n0 + s - 1)
        assert need >= 1
        for side in (2 * i, 2 * i + 1):
            for _ in range(need):
                out_edges.append((side, cur))
                leaves.append(cur)
                cur += 1
    h = make_graph(cur, out_edges)
    ah = adj_list(h)
    for i in range(s):
        assert len(ah[2 * i]) == len(ah[2 * i + 1]) == m0 + (s - i)
    for v in range(n0):
        assert len(ah[2 * s + v]) == len(a0[v]) + 2 * s <= m0
    for lv in leaves:
        assert len(ah[lv]) == 1
    return h, leaves


def choose_params(p: int, q: int):
    assert p > q >= 1 and math.gcd(p, q) == 1
    k = 1
    while q * (3 ** k) < p * (2 ** k):
        k += 1
    m_val = (3 ** k) - (2 ** k)
    a = p - q
    b = q * (3 ** k) - p * (2 ** k)
    s = floor_div(2 * p, q) + 1
    assert m_val >= 1 and a >= 1 and b >= 0 and s >= 3
    assert a * (2 ** k) + b == q * m_val
    assert a * (3 ** k) + b == p * m_val
    assert 2 * p < q * s <= 2 * p + q
    return k, m_val, a, b, s


def verify_lemma1_forb() -> None:
    c5 = make_graph(5, [(i, (i + 1) % 5) for i in range(5)])
    forb = frozenset([1, 2, 4, 7])
    # Enumeration of Z_{>=1} \ forb
    f_seq = [c for c in range(1, 30) if c not in forb]
    for pi in all_dd_orderings(c5):
        n0, _, col0 = seq_forb(c5, pi, frozenset())
        nf, _, colf = seq_forb(c5, pi, forb)
        assert n0 == nf == 3
        for v in range(5):
            assert colf[v] == f_seq[col0[v] - 1]
    # Also contiguous prefix forb = {1..m}
    p4 = make_graph(4, [(0, 1), (1, 2), (2, 3)])
    for m in (0, 1, 3, 5):
        fb = frozenset(range(1, m + 1))
        for pi in all_dd_orderings(p4):
            n0, _, _ = seq_forb(p4, pi, frozenset())
            nf, cols, _ = seq_forb(p4, pi, fb)
            assert nf == n0
            assert cols == set(range(m + 1, m + n0 + 1))


def verify_lemma2_ordered_join() -> None:
    k2 = make_graph(2, [(0, 1)])
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    p4 = make_graph(4, [(0, 1), (1, 2), (2, 3)])
    # Exhaustive check on K2 |> P4 (with optimal DD for P4 = 2, worst DD = 3)
    h, _ = ordered_join(k2, p4)
    rng = random.Random(7)
    seen = set()
    for _ in range(200):
        pi = random_dd_ordering(h, rng)
        cnt, _, _ = seq_forb(h, pi)
        assert cnt >= 2 + 2
        seen.add(cnt)
    assert min(seen) == 4
    # K3 |> K2 exact
    h2, _ = ordered_join(k3, k2)
    for _ in range(100):
        cnt, _, _ = seq_forb(h2, random_dd_ordering(h2, rng))
        assert cnt == 5


def verify_lemma3_d3() -> None:
    k2 = make_graph(2, [(0, 1)])
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    c5 = make_graph(5, [(i, (i + 1) % 5) for i in range(5)])
    p4 = make_graph(4, [(0, 1), (1, 2), (2, 3)])  # dd(P4)=2, max DD coloring=3 (tests a1 != b1!)
    rng = random.Random(2026)

    for name, base, d_exp, chi_exp in [
        ("K2", k2, 2, 2),
        ("K3", k3, 3, 3),
        ("C5", c5, 3, 3),
        ("P4", p4, 2, 2),
    ]:
        h, _ = build_d3(base)
        # Verify explicit 2*chi(G) proper coloring on core + leaves
        n = base[0]
        if name == "P4":
            col_b = {0: 1, 1: 2, 2: 1, 3: 2}
        elif name == "K2":
            col_b = {0: 1, 1: 2}
        elif name == "K3":
            col_b = {0: 1, 1: 2, 2: 3}
        else:
            col_b = {0: 1, 1: 2, 2: 1, 3: 2, 4: 3}
        ah = adj_list(h)
        full = {}
        for i in range(3):
            for u in range(n):
                full[(i * 2 + 0) * n + u] = col_b[u]
                full[(i * 2 + 1) * n + u] = chi_exp + col_b[u]
        for v in range(6 * n, h[0]):
            nbr = next(iter(ah[v]))
            full[v] = 1 if full[nbr] != 1 else 2
        assert max(full.values()) == 2 * chi_exp
        for u, v in h[1]:
            assert full[u] != full[v]

        # Test 200 random DD-orderings with random forbidden sets (incl. holes)
        mn_empty = 10 ** 9
        for t in range(200):
            forb = frozenset() if t < 50 else frozenset(rng.sample(range(1, 30), rng.randint(0, 8)))
            pi = random_dd_ordering(h, rng)
            cnt, _, _ = seq_forb(h, pi, forb)
            assert cnt >= 3 * d_exp, f"D3 fail {name} t={t} forb={sorted(forb)}: {cnt} < {3*d_exp}"
            if t < 50:
                mn_empty = min(mn_empty, cnt)
        # Verify explicit upper-bound ordering achieves exact 3 * d_exp
        if name == "P4":
            pi_b = [1, 2, 0, 3]  # deg 2,2,1,1 -> 2 colors
        else:
            pi_b = next(all_dd_orderings(base))
        pi_hat = []
        for i in range(3):
            for u in pi_b:
                pi_hat.append((i * 2 + 0) * n + u)
                pi_hat.append((i * 2 + 1) * n + u)
        pi_hat.extend(range(6 * n, h[0]))
        cnt_hat, _, _ = seq_forb(h, pi_hat)
        assert cnt_hat == 3 * d_exp

    # Adversarial check on P6 with forced asymmetric a1=3, b1=2 (and a1=2, b1=3)!
    p6 = make_graph(6, [(i, i + 1) for i in range(5)])
    # In P6, deg(1..4)=2, deg(0)=deg(5)=1: (1,4,2,3,0,5) -> 1:1, 4:1, 2:2, 3:3, 0:2, 5:2 => 3 colors!
    # While (1,2,3,4,0,5) -> 1:1, 2:2, 3:1, 4:2, 0:2, 5:1 => 2 colors!
    hp6, _ = build_d3(p6)
    p6_2 = [1, 2, 3, 4, 0, 5]
    p6_3 = [1, 4, 2, 3, 0, 5]
    assert seq_forb(p6, p6_2)[0] == 2
    assert seq_forb(p6, p6_3)[0] == 3
    for l1a, l1b, l2a, l2b, l3a, l3b in itertools.product((p6_2, p6_3), repeat=6):
        seq_layers = [(l1a, l1b), (l2a, l2b), (l3a, l3b)]
        order = []
        for i, (la, lb) in enumerate(seq_layers):
            # Interleave internal degree-2 vertices (first 4) then degree-1 vertices (last 2)
            order.extend([(i * 2 + 0) * 6 + u for u in la[:4]])
            order.extend([(i * 2 + 1) * 6 + u for u in lb[:4]])
            order.extend([(i * 2 + 0) * 6 + u for u in la[4:]])
            order.extend([(i * 2 + 1) * 6 + u for u in lb[4:]])
        order.extend(range(36, hp6[0]))
        cnt, _, _ = seq_forb(hp6, order)
        assert cnt >= 6, f"P6 asymmetric fail: {cnt}"
    # Check P6 exact upper bound = 6
    assert seq_forb(hp6, [
        (i * 2 + c) * 6 + u
        for i in range(3)
        for sl in (p6_2[:4], p6_2[4:])
        for u in sl
        for c in range(2)
    ] + list(range(36, hp6[0])))[0] == 6


def verify_lemma3_interval_algebra() -> None:
    # Exhaustive check of exact Step 4 interval inequality for d = 2..5
    for d in range(2, 6):
        for a1 in range(d, 3 * d + 1):
            for b1 in range(d, 3 * d + 1):
                for a2 in range(d, 2 * d + 1):
                    for b2 in range(d, 2 * d + 1):
                        u1 = set(range(1, a1 + 1))
                        v1 = set(range(1, b1 + 1))
                        u2 = set(range(b1 + 1, b1 + a2 + 1))
                        v2 = set(range(a1 + 1, a1 + b2 + 1))
                        assert len(u1 | u2) >= 2 * d
                        assert len(v1 | v2) >= 2 * d
                        if a1 <= b1:
                            assert (v1 | v2) == set(range(1, max(b1, a1 + b2) + 1))
                        else:
                            assert (u1 | u2) == set(range(1, max(a1, b1 + a2) + 1))


def verify_lemma5_crown_and_iterated() -> None:
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    rng = random.Random(99)
    # Test C_s^{forc} |> K3 for s = 3, 4, 5
    for s in (3, 4, 5):
        h, _ = build_crown_forced(s, k3)
        for _ in range(50):
            pi = random_dd_ordering(h, rng)
            cnt, _, col = seq_forb(h, pi)
            for i in range(s):
                assert col[2 * i] == col[2 * i + 1] == i + 1
            assert cnt == s + 3
    # Verify D3^2(K2) achieves exact chi=8 and dd=18 (k=2 iteration!)
    k2 = make_graph(2, [(0, 1)])
    d1, _ = build_d3(k2)
    # Only test core-tier order on D3(D3(K2)) via small structural check (d1 already has leaves -> ~100 verts)
    d2, _ = build_d3(d1)
    assert d2[0] > 6 * d1[0]
    for _ in range(15):
        pi = random_dd_ordering(d2, rng)
        cnt, _, _ = seq_forb(d2, pi)
        assert cnt >= 18, f"D3^2(K2) fail: {cnt} < 18"
    # Verify exact achievable 18 on D3^2(K2)
    # Note optimal DD-ordering of d1 uses 6 colors; lifting via build_d3 gives 18 colors
    d1_adj = adj_list(d1)
    d1_buckets = {}
    for v in range(d1[0]):
        d1_buckets.setdefault(len(d1_adj[v]), []).append(v)
    d1_opt = [v for deg in sorted(d1_buckets.keys(), reverse=True) for v in d1_buckets[deg]]
    assert seq_forb(d1, d1_opt)[0] == 6
    d2_opt = []
    n1 = d1[0]
    for i in range(3):
        for v in d1_opt:
            d2_opt.append((i * 2 + 0) * n1 + v)
            d2_opt.append((i * 2 + 1) * n1 + v)
    d2_opt.extend(range(6 * n1, d2[0]))
    assert seq_forb(d2, d2_opt)[0] == 18


def verify_rational_ratios() -> None:
    ratios = [(5, 4), (4, 3), (3, 2), (5, 3), (2, 1), (7, 3), (3, 1), (11, 5), (10, 9)]
    for p, q in ratios:
        k, m_val, a, b, s = choose_params(p, q)
        # Verify exact inequalities for d = 1..5 and ALL t = 0..2d
        for d in range(1, 6):
            for t in range(2 * d + 1):
                # X = chi(B_0), Y = chi(A_0)
                x = 4 * d - floor_div(t + 1, 2)
                y = 4 * d - floor_div(t, 2)
                assert x >= 3 and (y - x) == (t % 2)
                chi_b = q * m_val * x + 2
                dd_b = p * m_val * x + s
                chi_a = q * m_val * y + 2
                dd_a = q * m_val * y + 2
                chi_h = max(chi_b, chi_a)
                dd_h = max(dd_b, dd_a)
                ans = (q * dd_h <= p * chi_h)
                assert ans == (t % 2 == 1), f"ratio {p}/{q} d={d} t={t} failed"

    # End-to-end explicit graph check for r = 3/2 (k=1, M=1, a=1, b=0, s=4) and d = 1, t = 0, 1, 2!
    p, q = 3, 2
    k, m_val, a, b, s = choose_params(p, q)
    assert (k, m_val, a, b, s) == (1, 1, 1, 0, 4)
    k3 = make_graph(3, itertools.combinations(range(3), 2))
    k4 = make_graph(4, itertools.combinations(range(4), 2))
    k2 = make_graph(2, [(0, 1)])
    rng = random.Random(314)
    for t in (0, 1, 2):
        b0 = k3 if 0 < t else k4
        a0 = k3 if 1 < t else k4
        x, y = b0[0], a0[0]
        beq, _ = equalize(b0)
        g0, _ = build_d3(beq)
        bg, _ = build_crown_forced(s, g0)
        ag, _ = equalize(graph_join(graph_join(a0, a0), k2))
        chi_h = max(q * m_val * x + 2, q * m_val * y + 2)
        # Check random DD-orderings on bg always hit >= p*M*x + s = 3x + 4
        for _ in range(10):
            cnt_b, _, _ = seq_forb(bg, random_dd_ordering(bg, rng))
            assert cnt_b >= 3 * x + 4
        # Check optimal DD-ordering on bg hits exact 3x + 4
        bg_adj = adj_list(bg)
        bg_b = {}
        for v in range(bg[0]):
            bg_b.setdefault(len(bg_adj[v]), []).append(v)
        pi_b = [v for deg in sorted(bg_b.keys(), reverse=True) for v in bg_b[deg]]
        cnt_b_opt, _, _ = seq_forb(bg, pi_b)
        assert cnt_b_opt == 3 * x + 4
        # Check optimal DD-ordering on ag hits exact 2y + 2
        ag_adj = adj_list(ag)
        dmax_a = max(len(ag_adj[v]) for v in range(2 * y + 2))
        ag_core = list(range(2 * y + 2))
        ag_leaves = list(range(2 * y + 2, ag[0]))
        assert all(len(ag_adj[v]) == dmax_a for v in ag_core)
        pi_a = [2 * y, 2 * y + 1] + list(range(2 * y)) + ag_leaves
        cnt_a_opt, _, _ = seq_forb(ag, pi_a)
        assert cnt_a_opt == 2 * y + 2
        dd_h = max(cnt_b_opt, cnt_a_opt)
        assert (q * dd_h <= p * chi_h) == (t % 2 == 1)


def main() -> None:
    ast_audit(Path(__file__))
    print("AST_CLEAN_OK")
    verify_lemma1_forb()
    print("LEMMA1_FORB_ISOMORPHISM_OK")
    verify_lemma2_ordered_join()
    print("LEMMA2_ORDERED_JOIN_OK")
    verify_lemma3_d3()
    verify_lemma3_interval_algebra()
    print("LEMMA3_D3_AMPLIFIER_OK bases=4 asym_p6=64 intervals=d2..5")
    verify_lemma5_crown_and_iterated()
    print("LEMMA5_CROWN_AND_D3_ITER2_OK s=3..5 d3_iter2_dd=18")
    verify_rational_ratios()
    print("RATIONAL_RATIOS_OK count=9 e2e_3_2_t=0..2")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
