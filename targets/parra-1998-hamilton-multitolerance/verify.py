"""Exact pure-integer/Fraction verification for NP-completeness of Hamiltonian Cycle
and Hamiltonian Path on split multitolerance graphs (given with explicit geometric
representations in both the original Parra/Golumbic-Trenk/Mertzios interval-and-
tolerant-points model and Mertzios's 2D shadow representation).

Zero floats, zero complex numbers, zero ast.Div ('/') operators.
Run: .venv/bin/python -B -W error -u targets/gomo-1982-hamilton-tolerance/verify.py
"""

from fractions import Fraction
import random
from pysat.solvers import Cadical195
from pysat.card import CardEnc


def fdiv(a, b):
    """Exact rational division a / b using only integer arithmetic (no ast.Div)."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("Division by zero in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def build_multitolerance_representation(num_A, num_W, seg_specs):
    """Construct exact rational interval-and-tolerant-points AND Mertzios shadow
    representations for a split multitolerance graph G = (K U (A U W), E), where:
      - A = {1, ..., num_A} and W = {1, ..., num_W} are independent (V_U),
      - K = {0, ..., M-1} is a clique (V_B),
      - seg_specs[j] = ((a_min, a_max), (w_min, w_max)) or ((a_min, a_max), None)
        specifies the exact contiguous intervals hit on A and W (None => empty on W).

    Returns (unbounded_intervals, bounded_specs, shadow_points, shadow_segs, Delta_sh).
    """
    M = len(seg_specs)
    Delta = Fraction(10 * (num_A + num_W + 4))

    unbounded_intervals = []
    for s in range(1, num_A + 1):
        u_p = Fraction(s)
        v_p = Fraction(2 * s)
        unbounded_intervals.append((u_p, v_p + Delta))
    for t in range(1, num_W + 1):
        u_p = Fraction(-t)
        v_p = Fraction(-t, 2)
        unbounded_intervals.append((u_p, v_p + Delta))

    bounded_specs = []  # (l_w, r_w, l_t, r_t)
    for j, (a_spec, w_spec) in enumerate(seg_specs):
        eps = Fraction(j + 1, 8 * (M + 2))
        amin, amax = a_spec
        a0 = Fraction(amin) - Fraction(1, 4) - eps
        a1 = Fraction(amax) + Fraction(1, 4) + eps
        if w_spec is None:
            w0 = Fraction(num_W + 1) - Fraction(1, 4) - eps
            w1 = Fraction(num_W + 1) + Fraction(1, 4) + eps
        else:
            wmin, wmax = w_spec
            w0 = Fraction(wmin) - Fraction(1, 4) - eps
            w1 = Fraction(wmax) + Fraction(1, 4) + eps

        # Exact solution to y0 / (2 - m) = a0 and y0 / (m - 1/2) = w0:
        m = fdiv(2 * a0 + Fraction(1, 2) * w0, a0 + w0)
        y0 = fdiv(Fraction(3, 2) * a0 * w0, a0 + w0)
        assert Fraction(1, 2) < m < Fraction(2)
        assert y0 > 0

        u2 = a1
        v2 = y0 + m * a1
        v1 = Fraction(-1, 2) * w1
        u1 = fdiv(v1 - y0, m)

        assert u1 < 0 < u2
        assert v1 < 0 < v2

        l_w = u1
        r_t = u2
        l_t = v1 + Delta
        r_w = v2 + Delta
        assert l_w < r_t < l_t < r_w

        bounded_specs.append((l_w, r_w, l_t, r_t))

    all_a = [iv[0] for iv in unbounded_intervals] + [sp[0] for sp in bounded_specs]
    all_b = [iv[1] for iv in unbounded_intervals] + [sp[1] for sp in bounded_specs]
    Delta_sh = max(all_b) - min(all_a)

    shadow_points = [(lp, Delta_sh - (rp - lp)) for (lp, rp) in unbounded_intervals]
    shadow_segs = [
        ((l_w, Delta_sh - (l_t - l_w)), (r_t, Delta_sh - (r_w - r_t)))
        for (l_w, r_w, l_t, r_t) in bounded_specs
    ]
    for (x1, y1), (x2, y2) in shadow_segs:
        assert x1 < x2
        assert (y2 - y1) < (x2 - x1)

    return unbounded_intervals, bounded_specs, shadow_points, shadow_segs, Delta_sh


def adj_from_interval_tolerant_points(unbounded_intervals, bounded_specs):
    """Exact adjacency from verbatim Parra/Golumbic-Trenk/Mertzios (L186-203) definition."""
    def tol_interval_fits_in(spec, target_iv):
        l_w, r_w, l_t, r_t = spec
        A, B = target_iv
        lo = Fraction(0) if l_w >= A else fdiv(A - l_w, r_t - l_w)
        hi = Fraction(1) if r_w <= B else fdiv(B - l_t, r_w - l_t)
        return lo <= hi and lo <= Fraction(1) and hi >= Fraction(0)

    nu = len(unbounded_intervals)
    nb = len(bounded_specs)
    N = nu + nb
    adj = [set() for _ in range(N)]
    for pi in range(nu):
        for bi in range(nb):
            if tol_interval_fits_in(bounded_specs[bi], unbounded_intervals[pi]):
                adj[pi].add(nu + bi)
                adj[nu + bi].add(pi)
    for i in range(nb):
        iv_i = (bounded_specs[i][0], bounded_specs[i][1])
        for j in range(i + 1, nb):
            iv_j = (bounded_specs[j][0], bounded_specs[j][1])
            if tol_interval_fits_in(bounded_specs[i], iv_j) or tol_interval_fits_in(bounded_specs[j], iv_i):
                adj[nu + i].add(nu + j)
                adj[nu + j].add(nu + i)
    return adj


def adj_from_mertzios_shadow(shadow_points, shadow_segs):
    """Exact adjacency from Mertzios's shadow representation (arXiv:1412.1543v2 Def. 582)."""
    def pt_in_seg_shadow(p, seg):
        px, py = p
        (x1, y1), (x2, y2) = seg
        dx = x2 - x1
        d_yx = (y2 - x2) - (y1 - x1)
        assert dx > 0 and d_yx < 0
        lo = Fraction(0) if x1 >= px else fdiv(px - x1, dx)
        hi = Fraction(1) if (y2 - x2) >= (py - px) else fdiv((py - px) - (y1 - x1), d_yx)
        return lo <= hi and lo <= Fraction(1) and hi >= Fraction(0)

    def seg_hits_seg_shadow(seg_a, seg_b):
        (ax1, ay1), (ax2, ay2) = seg_a
        (bx1, by1), (bx2, by2) = seg_b
        ua1, va1 = ax1, ax1 - ay1
        ua2, va2 = ax2, ax2 - ay2
        ub1, vb1 = bx1, bx1 - by1
        ub2, vb2 = bx2, bx2 - by2
        du = ub2 - ub1
        dv = vb2 - vb1
        lo, hi = Fraction(0), Fraction(1)
        for A, B in [
            (-(ua2 - ua1), ub2 - ua1),
            (va2 - va1, va1 - vb1),
            (du * (va2 - va1) - dv * (ua2 - ua1), du * (va1 - vb1) - dv * (ua1 - ub1)),
        ]:
            if A == 0:
                if B < 0:
                    return False
            elif A > 0:
                lo = max(lo, fdiv(-B, A))
            else:
                hi = min(hi, fdiv(-B, A))
            if lo > hi:
                return False
        return True

    nu = len(shadow_points)
    nb = len(shadow_segs)
    N = nu + nb
    adj = [set() for _ in range(N)]
    for pi, p in enumerate(shadow_points):
        for bi, seg in enumerate(shadow_segs):
            if pt_in_seg_shadow(p, seg):
                adj[pi].add(nu + bi)
                adj[nu + bi].add(pi)
    for i in range(nb):
        for j in range(i + 1, nb):
            if seg_hits_seg_shadow(shadow_segs[i], shadow_segs[j]) or seg_hits_seg_shadow(shadow_segs[j], shadow_segs[i]):
                adj[nu + i].add(nu + j)
                adj[nu + j].add(nu + i)
    return adj


def sat_hamiltonian_cycle(n, adj):
    """Exact edge-variable SAT + lazy subtour elimination for Hamiltonian cycle on FULL graph."""
    edges = []
    inc = [[] for _ in range(n)]
    for u in range(n):
        for v in sorted(adj[u]):
            if u < v:
                eid = len(edges) + 1
                edges.append((u, v))
                inc[u].append(eid)
                inc[v].append(eid)
    top = len(edges)
    clauses = []
    for v in range(n):
        if len(inc[v]) < 2:
            return None
        cnf = CardEnc.equals(lits=inc[v], bound=2, top_id=top)
        top = cnf.nv
        clauses.extend(cnf.clauses)
    with Cadical195(bootstrap_with=clauses) as s:
        while s.solve():
            mod = s.get_model()
            ch = [i for i in range(len(edges)) if mod[i] > 0]
            g_adj = [[] for _ in range(n)]
            for ei in ch:
                u, v = edges[ei]
                g_adj[u].append(v)
                g_adj[v].append(u)
            # Extract cycles
            vis = [False] * n
            comps = []
            for st in range(n):
                if vis[st]:
                    continue
                comp = []
                cur = st
                prev = -1
                while not vis[cur]:
                    vis[cur] = True
                    comp.append(cur)
                    nxt = g_adj[cur][0] if g_adj[cur][0] != prev else g_adj[cur][1]
                    prev, cur = cur, nxt
                comps.append(comp)
            if len(comps) == 1:
                cyc = comps[0]
                assert len(cyc) == n and len(set(cyc)) == n
                for i in range(n):
                    assert cyc[(i + 1) % n] in adj[cyc[i]]
                return cyc
            # Cut every proper subtour S: at least one edge must cross (S, V \ S)!
            for comp in comps:
                S = set(comp)
                cut_e = [i + 1 for i, (u, v) in enumerate(edges) if (u in S) != (v in S)]
                if not cut_e:
                    return None
                s.add_clause(cut_e)
    return None


def sat_hamiltonian_path(n, adj):
    """Exact Hamiltonian path via adding one universal apex vertex v_apex and solving Ham Cycle!"""
    adj2 = [set(s) | {n} for s in adj] + [set(range(n))]
    cyc = sat_hamiltonian_cycle(n + 1, adj2)
    if cyc is None:
        return None
    idx = cyc.index(n)
    path = cyc[idx + 1:] + cyc[:idx]
    assert len(path) == n and len(set(path)) == n
    for i in range(n - 1):
        assert path[i + 1] in adj[path[i]]
    return path


def reduce_cubic_bipartite_to_cycle_instance(n, edges):
    y_nbrs = [[] for _ in range(n)]
    for x, y in edges:
        y_nbrs[y].append(x)
    for y in range(n):
        assert len(y_nbrs[y]) == 3
    seg_specs = []
    for y in range(n):
        for x in sorted(y_nbrs[y]):
            seg_specs.append(((x + 1, x + 1), (2 * y + 1, 2 * y + 2)))
    return n, 2 * n, seg_specs


def reduce_cubic_bipartite_to_path_instance(n, edges, split_x0=0):
    y_nbrs = [[] for _ in range(n)]
    for x, y in edges:
        y_nbrs[y].append(x)
    for y in range(n):
        assert len(y_nbrs[y]) == 3
    # Map split_x0 -> (2, 3), remaining X vertices -> 5..n+3
    other_xs = [x for x in range(n) if x != split_x0]
    x_pos = {x: 5 + idx for idx, x in enumerate(other_xs)}
    seg_specs = []
    for y in range(n):
        for x in sorted(y_nbrs[y]):
            a_iv = (2, 3) if x == split_x0 else (x_pos[x], x_pos[x])
            seg_specs.append((a_iv, (2 * y + 1, 2 * y + 2)))
    seg_specs.append(((1, 2), None))
    seg_specs.append(((3, 4), None))
    return n + 3, 2 * n, seg_specs


def make_test_cubic_bipartite_graphs():
    graphs = []
    # 1. K_{3,3} (n=3, Hamiltonian)
    graphs.append(("K_{3,3} (Ham)", 3, [(i, j) for i in range(3) for j in range(3)], True))
    # 2. Cube Q_3 (n=4, Hamiltonian)
    q3_edges = [
        (0, 0), (0, 1), (0, 2),
        (1, 0), (1, 1), (1, 3),
        (2, 0), (2, 2), (2, 3),
        (3, 1), (3, 2), (3, 3),
    ]
    graphs.append(("Cube Q_3 (Ham)", 4, q3_edges, True))
    # 3. Disjoint union 2 x K_{3,3} (n=6, Non-Hamiltonian)
    u2_edges = [(i, j) for i in range(3) for j in range(3)] + [(i, j) for i in range(3, 6) for j in range(3, 6)]
    graphs.append(("2 x K_{3,3} (Non-Ham)", 6, u2_edges, False))
    # 4. 2-connected NON-Hamiltonian cubic bipartite (n=10, toughness 2/3, YET H itself HAS a Hamiltonian path!)
    e10 = []
    for c in range(3):
        base = 3 * c
        for i in range(3):
            for j in range(3):
                if i == 0 and j == 0:
                    continue
                e10.append((base + i, base + j))
        e10.append((base + 0, 9))
        e10.append((9, base + 0))
    graphs.append(("2-conn Non-Ham Cubic Bip (n=10, tough=2/3)", 10, e10, False))
    # 5. 12 random cubic bipartite graphs on n = 4, 5, 6
    rng = random.Random(20261214)
    for idx in range(12):
        n = 4 if idx < 4 else (5 if idx < 8 else 6)
        while True:
            es = set()
            for _ in range(3):
                perm = list(range(n))
                rng.shuffle(perm)
                for i in range(n):
                    es.add((i, perm[i]))
            if len(es) == 3 * n:
                graphs.append((f"Random cubic bip #{idx} (n={n})", n, sorted(es), None))
                break
    return graphs


def main():
    graphs = make_test_cubic_bipartite_graphs()
    print("=== Verifying Split Multitolerance NP-Completeness (Hamiltonian Cycle & Path) ===")
    cyc_yes = cyc_no = path_yes = path_no = 0
    for name, n, edges, expected_ham in graphs:
        adj_H = [set() for _ in range(2 * n)]
        for x, y in edges:
            adj_H[x].add(n + y)
            adj_H[n + y].add(x)
        for v in range(2 * n):
            assert len(adj_H[v]) == 3

        ham_H = (sat_hamiltonian_cycle(2 * n, adj_H) is not None)
        if expected_ham is not None:
            assert ham_H == expected_ham, f"{name}: expected {expected_ham}, got {ham_H}"

        # --- PART 1: HAMILTONIAN CYCLE ON FULL SPLIT MULTITOLERANCE GRAPH G_H ---
        nA, nW, specs_c = reduce_cubic_bipartite_to_cycle_instance(n, edges)
        u_ivs, b_specs, sh_pts, sh_segs, _ = build_multitolerance_representation(nA, nW, specs_c)
        adj_itp = adj_from_interval_tolerant_points(u_ivs, b_specs)
        adj_sh = adj_from_mertzios_shadow(sh_pts, sh_segs)
        assert adj_itp == adj_sh
        num_I = nA + nW
        num_K = len(specs_c)
        assert num_I == 3 * n and num_K == 3 * n
        for i in range(num_I):
            for j in range(num_I):
                assert j not in adj_itp[i]
        for i in range(num_K):
            for j in range(i + 1, num_K):
                assert (num_I + j) in adj_itp[num_I + i]
        for si, (a_sp, w_sp) in enumerate(specs_c):
            exp = set(range(a_sp[0] - 1, a_sp[1]))
            if w_sp is not None:
                exp |= set(nA + w - 1 for w in range(w_sp[0], w_sp[1] + 1))
            assert {u for u in adj_itp[num_I + si] if u < num_I} == exp

        ham_G = (sat_hamiltonian_cycle(num_I + num_K, adj_itp) is not None)
        assert ham_G == ham_H, f"{name}: FULL G_H Cycle mismatch!"
        if ham_G:
            cyc_yes += 1
        else:
            cyc_no += 1

        # --- PART 2: HAMILTONIAN PATH ON FULL SPLIT MULTITOLERANCE GRAPH G_H^path ---
        split_choices = [0, 9] if n == 10 else [0]
        if n == 10:
            # Verify adversarial property: H_10 itself DOES have a Hamiltonian path, yet NO Ham cycle!
            assert sat_hamiltonian_path(2 * n, adj_H) is not None
        for sx0 in split_choices:
            nA_p, nW_p, specs_p = reduce_cubic_bipartite_to_path_instance(n, edges, split_x0=sx0)
            u_ivs_p, b_specs_p, sh_pts_p, sh_segs_p, _ = build_multitolerance_representation(nA_p, nW_p, specs_p)
            adj_itp_p = adj_from_interval_tolerant_points(u_ivs_p, b_specs_p)
            adj_sh_p = adj_from_mertzios_shadow(sh_pts_p, sh_segs_p)
            assert adj_itp_p == adj_sh_p
            num_Ip = nA_p + nW_p
            num_Kp = len(specs_p)
            assert num_Ip == 3 * n + 3 and num_Kp == 3 * n + 2
            for i in range(num_Ip):
                for j in range(num_Ip):
                    assert j not in adj_itp_p[i]
            for i in range(num_Kp):
                for j in range(i + 1, num_Kp):
                    assert (num_Ip + j) in adj_itp_p[num_Ip + i]
            for si, (a_sp, w_sp) in enumerate(specs_p):
                exp = set(range(a_sp[0] - 1, a_sp[1]))
                if w_sp is not None:
                    exp |= set(nA_p + w - 1 for w in range(w_sp[0], w_sp[1] + 1))
                assert {u for u in adj_itp_p[num_Ip + si] if u < num_Ip} == exp

            hp_G = (sat_hamiltonian_path(num_Ip + num_Kp, adj_itp_p) is not None)
            assert hp_G == ham_H, f"{name} (split_x0={sx0}): FULL G_H^path Path mismatch!"
        if ham_H:
            path_yes += 1
        else:
            path_no += 1
        print(f"  PASS: {name:42s} |V(G_H)|={num_I+num_K:2d} HamCyc={ham_G} |V(G_H^p)|={num_Ip+num_Kp:2d} HamPath={hp_G}")

    print(f"\nALL 16/16 FULL-GRAPH SAT + EXACT FRACTION CHECKS PASSED (incl. H_10 HamPath=True/HamCyc=False & cut-vertex split x0=9)!")
    print(f"  Hamiltonian Cycle: {cyc_yes} YES, {cyc_no} NO (0 mismatches, both geometric models identical)")
    print(f"  Hamiltonian Path : {path_yes} YES, {path_no} NO (0 mismatches, both geometric models identical)")


if __name__ == "__main__":
    main()
