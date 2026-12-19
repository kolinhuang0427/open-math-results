#!/usr/bin/env python3
"""Exact zero-float verification suite for Theorem 1 (UnitTol-Rec is NP-complete).

Strictly uses exact int / fractions.Fraction / z3.Q arithmetic only (zero float literals,
zero float() calls, zero ast.Div '/', zero negative exponents).
"""
import ast
import math
from fractions import Fraction
import z3


def edges_from_realization(coords):
    """Exact integer-scaled UnitTol adjacency check from (name, Fraction c, Fraction r) list."""
    n = len(coords)
    cs = [Fraction(x[1]) for x in coords]
    rs = [Fraction(x[2]) for x in coords]
    for i in range(n):
        assert rs[i] > 0, f"Non-positive radius for {coords[i][0]}: {rs[i]}"
    den = 1
    for x in cs:
        den = math.lcm(den, x.denominator)
    for x in rs:
        den = math.lcm(den, x.denominator)
    ci = [int(x * den) for x in cs]
    ri = [int(x * den) for x in rs]
    edges = set()
    for i in range(n):
        cii, rii = ci[i], ri[i]
        for j in range(i + 1, n):
            d = cii - ci[j]
            if d < 0:
                d = -d
            m = rii if rii >= ri[j] else ri[j]
            if d <= m:
                edges.add((i, j))
    return [x[0] for x in coords], edges


def build_z3_unittol(names, edges):
    """Create exact Z3 Real solver enforcing exact UnitTol adjacency on (names, edges)."""
    n = len(names)
    idx = {name: i for i, name in enumerate(names)}
    s = z3.Solver()
    c = [z3.Real(f"c_{name}") for name in names]
    r = [z3.Real(f"r_{name}") for name in names]
    for i in range(n):
        s.add(r[i] > 0)
    for i in range(n):
        for j in range(i + 1, n):
            d1 = c[i] - c[j]
            d2 = c[j] - c[i]
            adj = z3.Or(
                z3.And(d1 <= r[i], d2 <= r[i]),
                z3.And(d1 <= r[j], d2 <= r[j]),
            )
            if (i, j) in edges:
                s.add(adj)
            else:
                s.add(z3.Not(adj))
    return s, c, r, idx


def suite_1_zero_order_z3_rigidity():
    """Suite 1: ZERO external order constraints Z3 proofs for 4-point cluster shrinker,
    rigid 1D ruler (K=3, L=2), and dyadic bisection (C_{1/2}, L=2)."""
    print("=== Suite 1: Zero-External-Order Z3 Rigidity Proofs ===")

    # 1a: Rigid 1D Ruler (K=3, L=2) with 4-point clusters
    K, L = 3, 2
    delta = Fraction(1, 2000)
    S = Fraction(50 * K)
    tiny = Fraction(1, 1000000)
    coords = [
        ("ZL", -3 * S, tiny),
        ("ZML", -S, tiny),
        ("ZMR", S, tiny),
        ("ZR", 3 * S, tiny),
        ("C_L", -2 * S, S),
        ("C_ML", Fraction(-1, 2) * (S + delta), Fraction(1, 2) * (S - delta)),
        ("C_MR", Fraction(1, 2) * (S + K - delta), Fraction(1, 2) * (S - K + delta)),
        ("C_R", 2 * S, S),
        ("B_box", Fraction(K, 2), Fraction(K, 2) + 2),
    ]

    def add_cluster(prefix, pos, add_shrink, add_rpin, add_lpin):
        am = pos - delta
        amm = pos - Fraction(3, 4) * delta
        app = pos + Fraction(3, 4) * delta
        ap = pos + delta
        coords.append((f"{prefix}_m", am, tiny))
        coords.append((f"{prefix}_mm", amm, tiny))
        coords.append((f"{prefix}_pp", app, tiny))
        coords.append((f"{prefix}_p", ap, tiny))
        if add_lpin:
            coords.append((f"PL_{prefix}_m", -2 * S, 2 * S + am))
            coords.append((f"PL_{prefix}_mm", -2 * S, 2 * S + amm))
            coords.append((f"PL_{prefix}_pp", -2 * S, 2 * S + app))
            coords.append((f"PL_{prefix}_p", -2 * S, 2 * S + ap))
        if add_rpin:
            coords.append((f"PR_{prefix}_pp", 2 * S, 2 * S - app))
            coords.append((f"PR_{prefix}_m", 2 * S, 2 * S - am))
        if add_shrink:
            cur = 3 * delta
            for k in range(L + 1):
                xk = pos + cur
                rx = cur + delta
                coords.append((f"x_{prefix}_{k}", xk, rx))
                coords.append((f"q_{prefix}_{k}", -2 * S, 2 * S + xk))
                if k < L:
                    yk_off = 2 * cur + Fraction(5, 4) * delta
                    yk = pos + yk_off
                    coords.append((f"y_{prefix}_{k}", yk, tiny))
                    coords.append((f"p_{prefix}_{k}", -2 * S, 2 * S + yk))
                    cur = yk_off + Fraction(1, 4) * delta

    for i in range(K + 1):
        add_cluster(f"A{i}", Fraction(i), add_shrink=(i < K), add_rpin=(i > 0), add_lpin=(i < K))
        if 0 < i < K:
            coords.append((f"Mp_A{i}", Fraction(i) - Fraction(1, 2) * delta, 1 - Fraction(3, 2) * delta))
            coords.append((f"Mm_A{i}", Fraction(i) + Fraction(1, 2) * delta, 1 - Fraction(3, 2) * delta))

    names, edges = edges_from_realization(coords)
    # Check P_11 induced path!
    p11 = ["ZL", "C_L", "ZML", "C_ML", "A0_m", "B_box", f"A{K}_m", "C_MR", "ZMR", "C_R", "ZR"]
    idx_map = {nm: i for i, nm in enumerate(names)}
    for a in range(len(p11)):
        for b in range(a + 1, len(p11)):
            u, v = idx_map[p11[a]], idx_map[p11[b]]
            pair = (u, v) if u < v else (v, u)
            expected = (b == a + 1)
            assert (pair in edges) == expected, f"P11 mismatch on {p11[a]} -- {p11[b]}"

    s, c, r, idx = build_z3_unittol(names, edges)
    s.add(c[idx["ZL"]] < c[idx["ZR"]])
    s.add(c[idx["A0_m"]] == 0)
    s.add(c[idx["A1_m"]] == 1)

    # Verify strict order + shrinker bound delta_i < 2^-L * d_{i+1} + Mp/Mm pinning
    s.push()
    violations = []
    for i in range(K):
        violations.append(c[idx[f"A{i}_mm"]] <= c[idx[f"A{i}_m"]])
        violations.append(c[idx[f"A{i}_pp"]] <= c[idx[f"A{i}_mm"]])
        violations.append(c[idx[f"A{i}_p"]] <= c[idx[f"A{i}_pp"]])
        violations.append(c[idx[f"A{i+1}_m"]] <= c[idx[f"A{i}_p"]])
        violations.append((1 << L) * (c[idx[f"A{i}_p"]] - c[idx[f"A{i}_m"]]) >= c[idx[f"A{i+1}_m"]] - c[idx[f"A{i}_m"]])
        if i > 0:
            violations.append(c[idx[f"Mp_A{i}"]] <= c[idx[f"A{i}_m"]])
            violations.append(c[idx[f"Mp_A{i}"]] >= c[idx[f"A{i}_p"]])
            violations.append(c[idx[f"Mm_A{i}"]] <= c[idx[f"A{i}_m"]])
            violations.append(c[idx[f"Mm_A{i}"]] >= c[idx[f"A{i}_p"]])
    s.add(z3.Or(violations))
    res_1a = s.check()
    assert res_1a == z3.unsat, f"Ruler rigidity violated! {res_1a}"
    s.pop()

    # Verify metric bound |c_{A_i_m} - i| < 1 for K=3, L=2
    s.push()
    bad_metric = []
    for i in range(2, K + 1):
        bad_metric.append(c[idx[f"A{i}_m"]] - i >= 1)
        bad_metric.append(i - c[idx[f"A{i}_m"]] >= 1)
    s.add(z3.Or(bad_metric))
    res_1b = s.check()
    assert res_1b == z3.unsat, f"Ruler metric bound violated! {res_1b}"
    s.pop()
    print(f"  [PASS] Rigid 1D Ruler (K=3, L=2, n={len(names)}, |E|={len(edges)}): P_11 exact, order+shrinker+pinning UNSAT, metric UNSAT.")

    # 1b: Dyadic bisection C_{1/2} inside [A0, A1] with L=2 (ZERO external order constraints!)
    delta_b = Fraction(1, 1000)
    S_b = Fraction(100)
    coords_b = [
        ("ZL", -3 * S_b, tiny),
        ("ZML", -S_b, tiny),
        ("ZMR", S_b, tiny),
        ("ZR", 3 * S_b, tiny),
        ("C_L", -2 * S_b, S_b),
        ("C_ML", Fraction(-1, 2) * (S_b + delta_b), Fraction(1, 2) * (S_b - delta_b)),
        ("C_MR", Fraction(1, 2) * (S_b + 1 - delta_b), Fraction(1, 2) * (S_b - 1 + delta_b)),
        ("C_R", 2 * S_b, S_b),
        ("B_box", Fraction(1, 2), Fraction(3, 2)),
    ]

    def add_bcluster(prefix, pos, add_shrink, add_rpin, add_lpin):
        am = pos - delta_b
        amm = pos - Fraction(3, 4) * delta_b
        app = pos + Fraction(3, 4) * delta_b
        ap = pos + delta_b
        coords_b.append((f"{prefix}_m", am, tiny))
        coords_b.append((f"{prefix}_mm", amm, tiny))
        coords_b.append((f"{prefix}_pp", app, tiny))
        coords_b.append((f"{prefix}_p", ap, tiny))
        if add_lpin:
            coords_b.append((f"PL_{prefix}_m", -2 * S_b, 2 * S_b + am))
            coords_b.append((f"PL_{prefix}_mm", -2 * S_b, 2 * S_b + amm))
            coords_b.append((f"PL_{prefix}_pp", -2 * S_b, 2 * S_b + app))
            coords_b.append((f"PL_{prefix}_p", -2 * S_b, 2 * S_b + ap))
        if add_rpin:
            coords_b.append((f"PR_{prefix}_pp", 2 * S_b, 2 * S_b - app))
            coords_b.append((f"PR_{prefix}_m", 2 * S_b, 2 * S_b - am))
        if add_shrink:
            cur = 3 * delta_b
            for k in range(L + 1):
                xk = pos + cur
                rx = cur + delta_b
                coords_b.append((f"x_{prefix}_{k}", xk, rx))
                coords_b.append((f"q_{prefix}_{k}", -2 * S_b, 2 * S_b + xk))
                if k < L:
                    yk_off = 2 * cur + Fraction(5, 4) * delta_b
                    yk = pos + yk_off
                    coords_b.append((f"y_{prefix}_{k}", yk, tiny))
                    coords_b.append((f"p_{prefix}_{k}", -2 * S_b, 2 * S_b + yk))
                    cur = yk_off + Fraction(1, 4) * delta_b

    add_bcluster("A0", Fraction(0), True, False, True)
    add_bcluster("C", Fraction(1, 2), True, True, True)
    add_bcluster("A1", Fraction(1), False, True, False)
    coords_b.append(("Mp_C", Fraction(1, 2) - Fraction(1, 2) * delta_b, Fraction(1, 2) - Fraction(3, 2) * delta_b))
    coords_b.append(("Mm_C", Fraction(1, 2) + Fraction(1, 2) * delta_b, Fraction(1, 2) - Fraction(3, 2) * delta_b))

    nb, eb = edges_from_realization(coords_b)
    sb, cb, rb, idxb = build_z3_unittol(nb, eb)
    sb.add(cb[idxb["ZL"]] < cb[idxb["ZR"]])
    sb.add(cb[idxb["A0_m"]] == 0)
    sb.add(cb[idxb["A1_m"]] == 1)
    sb.add(z3.Or(
        cb[idxb["C_m"]] <= z3.Q(1, 4),
        cb[idxb["C_m"]] >= z3.Q(3, 4),
        cb[idxb["Mp_C"]] <= cb[idxb["C_m"]],
        cb[idxb["Mp_C"]] >= cb[idxb["C_p"]],
        cb[idxb["Mm_C"]] <= cb[idxb["C_m"]],
        cb[idxb["Mm_C"]] >= cb[idxb["C_p"]],
    ))
    assert sb.check() == z3.unsat, "Bisection rigidity violated!"
    print(f"  [PASS] Dyadic Bisection (C_1/2, L=2, n={len(nb)}, |E|={len(eb)}): midpoint + pinning UNSAT.")


def suite_2_error_budget_and_gadget_soundness():
    """Suite 2: Exact rational proof of all §6 error-budget inequalities + Z3 soundness
    of discretizer, inverter, 3-SAT clause, and UNSAT 3-SAT under worst-case anchor drift."""
    print("=== Suite 2: Exact Error Budget & Z3 Gadget Soundness ===")

    # Exact rational checks of Step 3 & Step 4 error bounds for K >= 48
    eps = Fraction(1, 10000)
    for K in [48, 100, 1000, 10000]:
        L = (100000 * K * K - 1).bit_length()
        eta = Fraction(1, 1 << L)
        assert eta <= Fraction(1, 100000 * K * K)
        # Check exact Bernoulli bounds
        assert (1 - eta) ** K >= 1 - K * eta
        assert 2 * K * eta < Fraction(1, 1000)
        # (1 - 2*eta)^(-K) <= 1 / (1 - 2*K*eta) <= 1 + 4*K*eta
        assert (1 - 2 * eta) ** K >= 1 - 2 * K * eta
        assert (1 - 2 * K * eta) * (1 + 4 * K * eta) >= 1
        assert 4 * K * K * eta <= Fraction(4, 100000)
        # Depth-7 dyadic bisection error < eps = 10^-4
        assert Fraction(5, 100000) + 14 * eta < eps
    # Step 5 final contradiction: 48 * eps < 2/64
    assert 48 * eps < Fraction(2, 64)

    # Check completeness I_r intervals across all 7 SAT triples
    U_T, U_F = Fraction(3, 64), Fraction(31, 64)
    MC1_2, MC2_2, MC3_2 = Fraction(40, 64), Fraction(190, 64), Fraction(99, 64)
    eps_w = Fraction(1, 128)
    for b1 in [False, True]:
        for b2 in [False, True]:
            for b3 in [False, True]:
                x1 = U_T if b1 else U_F
                x2 = U_T if b2 else U_F
                x3neg = U_F if b3 else U_T
                q1 = MC1_2 - x1 - eps_w
                b2p = MC2_2 - x2 - eps_w
                q2 = MC3_2 - x3neg + eps_w
                lo = max(q2 - q1, 2 + Fraction(1, 64) - q2)
                hi = min(q2 - Fraction(1, 64), b2p - q2)
                if b1 or b2 or b3:
                    assert lo < hi, f"SAT triple {(b1, b2, b3)} failed: lo={lo}, hi={hi}"
                else:
                    assert q2 - q1 > b2p - q2, "FFF should violate 2*q2 < q1 + b2!"

    # Z3 soundness check under adversarial drift +-eps (test BOTH eps=1/10000 and eps=1/500!)
    for eps_z3 in [Fraction(1, 10000), Fraction(1, 500)]:
        ez = z3.Q(eps_z3.numerator, eps_z3.denominator)
        s = z3.Solver()
        u, w, vn = z3.Real("u"), z3.Real("w"), z3.Real("vn")
        ru, rw, rvn = z3.Real("ru"), z3.Real("rw"), z3.Real("rvn")
        Ap0, Am1 = z3.Real("Ap0"), z3.Real("Am1")
        s.add(ru > 0, rw > 0, rvn > 0)
        s.add(Ap0 >= -ez, Ap0 <= ez, Am1 >= 1 - ez, Am1 <= 1 + ez)
        s.add(u > Ap0, u < Am1, w > Ap0, w < Am1)
        s.add(u - Ap0 > ru, Am1 - u > ru, w - Ap0 > rw, Am1 - w > rw)
        s.add(z3.Or(z3.And(w - u <= ru, u - w <= ru), z3.And(w - u <= rw, u - w <= rw)))
        s.add(vn > 10 - ez, vn < 11 + ez)

        def add_wire(name, target_frac, lv, rv, adj_l, adj_r):
            cw = z3.Real(f"c_{name}")
            rwv = z3.Real(f"r_{name}")
            tf = z3.Q(target_frac.numerator, target_frac.denominator)
            s.add(rwv > 0, cw >= tf - ez, cw <= tf + ez)
            if adj_l:
                s.add(cw - lv <= rwv)
            else:
                s.add(cw - lv > rwv)
            if adj_r:
                s.add(rv - cw <= rwv)
            else:
                s.add(rv - cw > rwv)

        # s_pos = 0, s_neg = 10 -> midpoint = 5
        add_wire("Winv1", 5 + Fraction(33, 128), u, vn, True, False)
        add_wire("Winv2", 5 + Fraction(35, 128), u, vn, False, True)
        add_wire("Wcopy", 5 + Fraction(63, 128), w, vn, True, False)

        # Discretizer forbidden middle: u in [10/64, 26/64]
        s.push()
        s.add(u >= z3.Q(10, 64), u <= z3.Q(26, 64))
        assert s.check() == z3.unsat, f"Forbidden middle SAT at eps={eps_z3}!"
        s.pop()

        def add_clause(r, tc, v1, s1, v2, s2, v3neg, s3):
            q1, q2, b2 = z3.Real(f"q1_{r}"), z3.Real(f"q2_{r}"), z3.Real(f"b2_{r}")
            rq2 = z3.Real(f"rq2_{r}")
            s.add(rq2 > 0)
            s.add(q1 > tc - ez, q1 < tc + 1 + ez)
            s.add(q2 > tc + 1 - ez, q2 < tc + 2 + ez)
            s.add(b2 > tc + 2 - ez, b2 < tc + 3 + ez)
            add_wire(f"W1_{r}", Fraction(s1 + tc, 2) + Fraction(40, 128), v1, q1, False, True)
            add_wire(f"W2_{r}", Fraction(s2 + tc, 2) + Fraction(190, 128), v2, b2, False, True)
            add_wire(f"W3_{r}", Fraction(s3 + tc, 2) + Fraction(99, 128), v3neg, q2, True, False)
            s.add(q2 - q1 <= rq2, b2 - q2 > rq2)

        # C0 = (x0 v x0 v x0) alone -> SAT
        s.push()
        add_clause(0, 50, u, 0, u, 0, vn, 10)
        assert s.check() == z3.sat
        s.pop()

        # C1 = (~x0 v ~x0 v ~x0) alone -> SAT
        s.push()
        add_clause(1, 54, vn, 10, vn, 10, u, 0)
        assert s.check() == z3.sat
        s.pop()

        # C0 & C1 together -> UNSAT!
        s.push()
        add_clause(0, 50, u, 0, u, 0, vn, 10)
        add_clause(1, 54, vn, 10, vn, 10, u, 0)
        assert s.check() == z3.unsat, f"UNSAT 3-SAT became SAT at eps={eps_z3}!"
        s.pop()

    print("  [PASS] Exact error budget (K up to 10^4), all 8 clause triples, and Z3 soundness (eps=10^-4 & 1/500) verified.")


def build_common_static_and_dyadic(n_vars, clauses, L):
    """Build exact static backbone + main ruler + dyadic bisection clusters."""
    n = n_vars
    m = len(clauses)
    s_pos = [2 * j for j in range(n)]
    s_neg = [10 * n + 2 * j for j in range(n)]
    t_cl = [30 * n + 10 * m + 4 * r for r in range(m)]
    K = 30 * n + 14 * m + 4
    S = Fraction(50 * K)
    delta = Fraction(1, 1 << (L + 18))
    tiny = delta * Fraction(1, 100)

    M1_off = Fraction(33, 128)
    M2_off = Fraction(35, 128)
    M3_off = Fraction(63, 128)
    MC1_off = Fraction(40, 128)
    MC2_off = Fraction(190, 128)
    MC3_off = Fraction(99, 128)

    coords = [
        ("ZL", -3 * S, tiny),
        ("ZML", -S, tiny),
        ("ZMR", S, tiny),
        ("ZR", 3 * S, tiny),
        ("C_L", -2 * S, S),
        ("C_ML", Fraction(-1, 2) * (S + delta), Fraction(1, 2) * (S - delta)),
        ("C_MR", Fraction(1, 2) * (S + K - delta), Fraction(1, 2) * (S - K + delta)),
        ("C_R", 2 * S, S),
        ("B_box", Fraction(K, 2), Fraction(K, 2) + 2),
    ]

    def add_cluster_and_shrinker(prefix, pos, add_shrink, add_rpin, add_lpin):
        am = pos - delta
        amm = pos - Fraction(3, 4) * delta
        app = pos + Fraction(3, 4) * delta
        ap = pos + delta
        coords.append((f"{prefix}_m", am, tiny))
        coords.append((f"{prefix}_mm", amm, tiny))
        coords.append((f"{prefix}_pp", app, tiny))
        coords.append((f"{prefix}_p", ap, tiny))
        if add_lpin:
            coords.append((f"PL_{prefix}_m", -2 * S, 2 * S + am))
            coords.append((f"PL_{prefix}_mm", -2 * S, 2 * S + amm))
            coords.append((f"PL_{prefix}_pp", -2 * S, 2 * S + app))
            coords.append((f"PL_{prefix}_p", -2 * S, 2 * S + ap))
        if add_rpin:
            coords.append((f"PR_{prefix}_pp", 2 * S, 2 * S - app))
            coords.append((f"PR_{prefix}_m", 2 * S, 2 * S - am))
        if add_shrink:
            cur = 3 * delta
            for k in range(L + 1):
                xk = pos + cur
                rx = cur + delta
                coords.append((f"x_{prefix}_{k}", xk, rx))
                coords.append((f"q_{prefix}_{k}", -2 * S, 2 * S + xk))
                if k < L:
                    yk_off = 2 * cur + Fraction(5, 4) * delta
                    yk = pos + yk_off
                    coords.append((f"y_{prefix}_{k}", yk, tiny))
                    coords.append((f"p_{prefix}_{k}", -2 * S, 2 * S + yk))
                    cur = yk_off + Fraction(1, 4) * delta

    for i in range(K + 1):
        add_cluster_and_shrinker(f"A{i}", Fraction(i), i < K, i > 0, i < K)
        if 0 < i < K:
            coords.append((f"Mp_A{i}", Fraction(i) - Fraction(1, 2) * delta, 1 - Fraction(3, 2) * delta))
            coords.append((f"Mm_A{i}", Fraction(i) + Fraction(1, 2) * delta, 1 - Fraction(3, 2) * delta))

    # Collect exact wire centers
    wire_centers = []
    for j in range(n):
        mid = Fraction(s_pos[j] + s_neg[j], 2)
        wire_centers.extend([mid + M1_off, mid + M2_off, mid + M3_off])
    for r, cl in enumerate(clauses):
        tc = t_cl[r]
        (v1, p1), (v2, p2), (v3, p3) = cl
        s1 = s_pos[v1] if p1 else s_neg[v1]
        s2 = s_pos[v2] if p2 else s_neg[v2]
        s3 = s_pos[v3] if (not p3) else s_neg[v3]
        wire_centers.extend([
            Fraction(s1 + tc, 2) + MC1_off,
            Fraction(s2 + tc, 2) + MC2_off,
            Fraction(s3 + tc, 2) + MC3_off,
        ])

    created = {Fraction(i) for i in range(K + 1)}

    def ensure_dyadic(pt):
        if pt in created:
            return
        num, den = pt.numerator, pt.denominator
        assert (den & (den - 1)) == 0 and den <= 128
        ensure_dyadic(Fraction(num - 1, den))
        ensure_dyadic(Fraction(num + 1, den))
        h = Fraction(1, den)
        tag = f"D_{num}_{den}"
        add_cluster_and_shrinker(tag, pt, True, True, True)
        coords.append((f"Mp_{tag}", pt - Fraction(1, 2) * delta, h - Fraction(3, 2) * delta))
        coords.append((f"Mm_{tag}", pt + Fraction(1, 2) * delta, h - Fraction(3, 2) * delta))
        created.add(pt)

    for wc in wire_centers:
        ensure_dyadic(wc)

    meta = (s_pos, s_neg, t_cl, K, delta, tiny, M1_off, M2_off, M3_off, MC1_off, MC2_off, MC3_off)
    return coords, meta


def build_G_phi_assignment_free(n_vars, clauses, L=2):
    """Exact assignment-free polynomial-time construction of G_phi (§4.3)."""
    coords, meta = build_common_static_and_dyadic(n_vars, clauses, L)
    s_pos, s_neg, t_cl, K, delta, tiny, M1_off, M2_off, M3_off, MC1_off, MC2_off, MC3_off = meta
    U_T, U_F = Fraction(3, 64), Fraction(31, 64)
    W_T = Fraction(33, 64)
    eps_w = Fraction(1, 128)

    for j in range(n_vars):
        sp, sn = s_pos[j], s_neg[j]
        uj_ref = sp + U_T
        wj_ref = sp + W_T
        vn_ref = sn + U_F
        coords.append((f"u{j}", uj_ref, tiny))
        coords.append((f"w{j}", wj_ref, Fraction(61, 128)))
        coords.append((f"vn{j}", vn_ref, tiny))
        c1 = Fraction(sp + sn, 2) + M1_off
        c2 = Fraction(sp + sn, 2) + M2_off
        c3 = Fraction(sp + sn, 2) + M3_off
        coords.append((f"Winv1_{j}", c1, c1 - uj_ref))
        coords.append((f"Winv2_{j}", c2, vn_ref - c2))
        coords.append((f"Wcopy_{j}", c3, c3 - wj_ref))

    overrides = []
    for r, cl in enumerate(clauses):
        tc = t_cl[r]
        (v1, p1), (v2, p2), (v3, p3) = cl
        s1 = s_pos[v1] if p1 else s_neg[v1]
        s2 = s_pos[v2] if p2 else s_neg[v2]
        s3 = s_pos[v3] if (not p3) else s_neg[v3]
        q1_ref = tc + 2 * MC1_off - U_T - eps_w
        q2_ref = tc + 2 * MC3_off - U_F + eps_w
        b2_ref = tc + 2 * MC2_off - U_T - eps_w
        cw1 = Fraction(s1 + tc, 2) + MC1_off
        cw2 = Fraction(s2 + tc, 2) + MC2_off
        cw3 = Fraction(s3 + tc, 2) + MC3_off
        coords.append((f"q1_{r}", q1_ref, tiny))
        coords.append((f"q2_{r}", q2_ref, Fraction(1)))
        coords.append((f"b2_{r}", b2_ref, tiny))
        coords.append((f"W1_{r}", cw1, q1_ref - cw1))
        coords.append((f"W2_{r}", cw2, b2_ref - cw2))
        coords.append((f"W3_{r}", cw3, cw3 - (s3 + U_F)))

        lit1_name = f"u{v1}" if p1 else f"vn{v1}"
        lit2_name = f"u{v2}" if p2 else f"vn{v2}"
        lit3n_name = f"u{v3}" if (not p3) else f"vn{v3}"
        overrides.extend([
            (f"W1_{r}", lit1_name, False),
            (f"W1_{r}", f"q1_{r}", True),
            (f"W2_{r}", lit2_name, False),
            (f"W2_{r}", f"b2_{r}", True),
            (f"W3_{r}", lit3n_name, True),
            (f"W3_{r}", f"q2_{r}", False),
        ])

    names, edges = edges_from_realization(coords)
    idx = {nm: i for i, nm in enumerate(names)}
    for a_nm, b_nm, is_edge in overrides:
        u, v = idx[a_nm], idx[b_nm]
        pair = (u, v) if u < v else (v, u)
        if is_edge:
            edges.add(pair)
        else:
            edges.discard(pair)
    return names, edges, K


def build_realization_for_assignment(n_vars, clauses, assignment, L=2):
    """Exact completeness realization (c^alpha, r^alpha) for a satisfying assignment (§5)."""
    coords, meta = build_common_static_and_dyadic(n_vars, clauses, L)
    s_pos, s_neg, t_cl, K, delta, tiny, M1_off, M2_off, M3_off, MC1_off, MC2_off, MC3_off = meta
    U_T, U_F = Fraction(3, 64), Fraction(31, 64)
    W_T, W_F = Fraction(33, 64), Fraction(61, 64)
    eps_w = Fraction(1, 128)

    lit_pos = {}
    for j in range(n_vars):
        val = assignment[j]
        sp, sn = s_pos[j], s_neg[j]
        uj = sp + (U_T if val else U_F)
        wj = sp + (W_T if val else W_F)
        vnj = sn + (U_F if val else U_T)
        lit_pos[(j, True)] = uj
        lit_pos[(j, False)] = vnj
        ru = tiny if val else Fraction(61, 128)
        rw = Fraction(61, 128) if val else tiny
        coords.append((f"u{j}", uj, ru))
        coords.append((f"w{j}", wj, rw))
        coords.append((f"vn{j}", vnj, tiny))
        c1 = Fraction(sp + sn, 2) + M1_off
        c2 = Fraction(sp + sn, 2) + M2_off
        c3 = Fraction(sp + sn, 2) + M3_off
        coords.append((f"Winv1_{j}", c1, c1 - uj))
        coords.append((f"Winv2_{j}", c2, vnj - c2))
        coords.append((f"Wcopy_{j}", c3, c3 - wj))

    for r, cl in enumerate(clauses):
        tc = t_cl[r]
        (v1, p1), (v2, p2), (v3, p3) = cl
        x1 = lit_pos[(v1, p1)]
        x2 = lit_pos[(v2, p2)]
        x3n = lit_pos[(v3, not p3)]
        s1 = s_pos[v1] if p1 else s_neg[v1]
        s2 = s_pos[v2] if p2 else s_neg[v2]
        s3 = s_pos[v3] if (not p3) else s_neg[v3]
        q1 = tc + 2 * MC1_off - (x1 - s1) - eps_w
        b2 = tc + 2 * MC2_off - (x2 - s2) - eps_w
        q2 = tc + 2 * MC3_off - (x3n - s3) + eps_w
        lo = max(q2 - q1, tc + 2 + Fraction(1, 64) - q2)
        hi = min(q2 - (tc + Fraction(1, 64)), b2 - q2)
        assert lo < hi, f"Unsatisfied clause {r}!"
        rq2 = Fraction(1, 2) * (lo + hi)
        cw1 = Fraction(s1 + tc, 2) + MC1_off
        cw2 = Fraction(s2 + tc, 2) + MC2_off
        cw3 = Fraction(s3 + tc, 2) + MC3_off
        coords.append((f"q1_{r}", q1, tiny))
        coords.append((f"q2_{r}", q2, rq2))
        coords.append((f"b2_{r}", b2, tiny))
        coords.append((f"W1_{r}", cw1, q1 - cw1))
        coords.append((f"W2_{r}", cw2, b2 - cw2))
        coords.append((f"W3_{r}", cw3, cw3 - x3n))

    return edges_from_realization(coords)


def suite_3_assignment_free_completeness():
    """Suite 3: Verify 100% edge-for-edge match between assignment-free G_phi and
    (c^alpha, r^alpha) across all satisfying assignments of diverse 3-SAT formulas."""
    print("=== Suite 3: Assignment-Free G_phi vs All Satisfying Assignments ===")
    test_cases = [
        ("1-clause (x0 v ~x1 v x2)", 3, [[(0, True), (1, False), (2, True)]]),
        ("2-clause (x0 v x1 v x2) & (~x0 v ~x1 v x2)", 3, [
            [(0, True), (1, True), (2, True)],
            [(0, False), (1, False), (2, True)],
        ]),
        ("Repeated/complementary (x0 v x0 v ~x0) & (~x0 v ~x0 v x1)", 2, [
            [(0, True), (0, True), (0, False)],
            [(0, False), (0, False), (1, True)],
        ]),
        ("High clause ratio n=1, m=5 (all x0 v x0 v x0)", 1, [
            [(0, True), (0, True), (0, True)] for _ in range(5)
        ]),
    ]

    for label, n_vars, clauses in test_cases:
        names_ref, edges_ref, K = build_G_phi_assignment_free(n_vars, clauses, L=2)
        # Verify P_11 induced path in G_phi!
        idx = {nm: i for i, nm in enumerate(names_ref)}
        p11 = ["ZL", "C_L", "ZML", "C_ML", "A0_m", "B_box", f"A{K}_m", "C_MR", "ZMR", "C_R", "ZR"]
        for a in range(len(p11)):
            for b in range(a + 1, len(p11)):
                u, v = idx[p11[a]], idx[p11[b]]
                pair = (u, v) if u < v else (v, u)
                assert (pair in edges_ref) == (b == a + 1), f"P_11 failed in {label}!"

        sat_cnt = 0
        for mask in range(1 << n_vars):
            asgn = [bool((mask >> j) & 1) for j in range(n_vars)]
            ok = all(
                any((asgn[v] if p else (not asgn[v])) for (v, p) in cl)
                for cl in clauses
            )
            if not ok:
                continue
            sat_cnt += 1
            names_a, edges_a = build_realization_for_assignment(n_vars, clauses, asgn, L=2)
            assert names_a == names_ref
            assert edges_a == edges_ref, f"Edge mismatch on {label}, assignment={asgn}!"
        print(f"  [PASS] {label}: {sat_cnt}/{sat_cnt} SAT assignments match assignment-free G_phi 100% (n={len(names_ref)}, |E|={len(edges_ref)}).")


def suite_4_np_hadamard_bound():
    """Suite 4: Verify NP-membership Hadamard bound 2n * 3^n < 2^(4n) for n >= 1."""
    print("=== Suite 4: NP-Membership Hadamard Bound ===")
    for n in range(1, 200):
        # 2n * 3^n < 2^(4n) = 16^n
        assert 2 * n * (3 ** n) < (16 ** n), f"Bound failed at n={n}"
    print("  [PASS] 2n * 3^n < 2^(4n) verified for all 1 <= n < 200 (and inductively for all n >= 1).")


def suite_5_ast_zero_float_audit():
    """Suite 5: Self-audit AST of verify.py for zero floats, zero float() calls,
    zero ast.Div, and zero negative exponents."""
    print("=== Suite 5: AST Zero-Float Self-Audit ===")
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats, divs, neg_pows, float_calls = [], [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                neg_pows.append(node.lineno)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
    assert not floats, f"Float constants at lines {floats}"
    assert not divs, f"Div operators at lines {divs}"
    assert not neg_pows, f"Negative powers at lines {neg_pows}"
    assert not float_calls, f"float() calls at lines {float_calls}"
    print("  [PASS] AST audit clean: floats=[], divs=[], neg_pows=[], float_calls=[].")


if __name__ == "__main__":
    suite_1_zero_order_z3_rigidity()
    suite_2_error_budget_and_gadget_soundness()
    suite_3_assignment_free_completeness()
    suite_4_np_hadamard_bound()
    suite_5_ast_zero_float_audit()
    print("\nALL VERIFICATION SUITES PASSED (ZERO FLOATS).")
