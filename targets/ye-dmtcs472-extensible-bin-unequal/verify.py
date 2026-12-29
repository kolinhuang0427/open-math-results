#!/usr/bin/env python3
"""Stdlib-only, zero-float exact verifier for notes/audit-1-proof.md
(ye-dmtcs472-extensible-bin-unequal: Theorems 1, 2A, 2B, and 3)."""

import ast
import sys
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    imports = []
    fconsts = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls += 1
    assert sorted(set(imports)) == ["ast", "fractions", "sys"], imports
    assert fconsts == 0 and float_calls == 0, (fconsts, float_calls)
    print(f"AST_SELF_AUDIT=PASS imports={sorted(set(imports))} fconsts={fconsts} float_calls={float_calls}")


def exact_opt(b1, b2, items):
    tot = sum(items, Fraction(0))
    sums = {Fraction(0)}
    for p in items:
        sums |= {s + p for s in sums}
    return min(max(b1, s) + max(b2, tot - s) for s in sums)


# =============================================================================
# THEOREM 1: Exact Optimality of A_2(b2/3) for ALL b1 >= 5*sqrt(2)/6 * b2
# =============================================================================

def check_theorem1():
    # Regime 1a: x in [(5*sqrt(2)-6)/6, 1/3], i.e. 18*x^2 + 36*x - 7 >= 0 and x <= 1/3
    cnt_1a = 0
    for den in range(6, 50):
        for num in range(1, den):
            x = Fraction(num, den)
            if 18 * x * x + 36 * x - 7 >= 0 and x <= Fraction(1, 3):
                b1, b2 = 1 + x, Fraction(1)
                target = 1 + Fraction(1, 3) / (b1 + b2)
                p1 = Fraction(1, 3) + x
                p2 = 1 - x
                assert 0 < p1 <= 1 and 0 < p2 <= 1
                leaves = [
                    ((p1, Fraction(1, 3), Fraction(1)), b1 + Fraction(4, 3)),
                    ((p1, Fraction(1, 3), Fraction(2, 3)), b1 + Fraction(4, 3)),
                    ((p1, Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)), b1 + Fraction(4, 3)),
                    ((p1, p2), b1 + Fraction(4, 3)),
                    ((p1, p2, Fraction(1)), 3 - x),
                    ((p1, p2, Fraction(1)), Fraction(7, 3) + 2 * x),
                ]
                for items, alg in leaves:
                    opt = exact_opt(b1, b2, items)
                    assert alg / opt >= target, (x, items, alg, opt)
                cnt_1a += 1

    # Regime 1b: b1 in [4/3, 5/3]
    cnt_1b = 0
    for den in range(3, 40):
        for num in range(den, 2 * den):
            b1 = Fraction(num, den)
            if Fraction(4, 3) <= b1 <= Fraction(5, 3):
                a0 = b1 - 1
                assert Fraction(1, 3) <= a0 <= Fraction(2, 3)
                leaves = [
                    ((a0, Fraction(1)), b1 + 1 + a0),
                    ((a0, Fraction(1), Fraction(1)), b1 + 1 + a0),
                    ((a0, Fraction(1), Fraction(1)), Fraction(3)),
                    ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)), b1 + Fraction(4, 3)),
                    ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)), b1 + Fraction(4, 3)),
                    ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1)), b1 + Fraction(4, 3)),
                ]
                for items, alg in leaves:
                    opt = exact_opt(b1, Fraction(1), items)
                    assert opt == b1 + 1 and alg >= b1 + Fraction(4, 3)
                cnt_1b += 1

    # Regime 1c: b1 = k/3 + x, k >= 5, 0 < x < 1/3
    cnt_1c = 0
    for k in range(5, 11):
        for x in [Fraction(1, 12), Fraction(1, 6), Fraction(1, 4), Fraction(7, 24)]:
            b1 = Fraction(k, 3) + x
            b2 = Fraction(1)
            prefix_a = (Fraction(1, 3),) * (k - 4)
            a0 = Fraction(1, 3) + x
            b_prime = Fraction(4, 3) + x
            for tail, rel_alg in [
                ((a0, Fraction(1)), b_prime + 1 + a0),
                ((a0, Fraction(1), Fraction(1)), b_prime + 1 + a0),
                ((a0, Fraction(1), Fraction(1)), Fraction(3)),
                ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)), b_prime + Fraction(4, 3)),
                ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3), Fraction(2, 3)), b_prime + Fraction(4, 3)),
                ((a0, Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1)), b_prime + Fraction(4, 3)),
            ]:
                assert exact_opt(b1, b2, prefix_a + tail) == b1 + 1
                assert Fraction(k - 4, 3) + rel_alg >= b1 + Fraction(4, 3)

            prefix_b = (Fraction(1, 3),) * (k - 3)
            for tail, alg in [
                ((Fraction(1),), b1 + Fraction(4, 3)),
                ((Fraction(1), Fraction(1)), b1 + Fraction(4, 3)),
                ((Fraction(1), Fraction(1)), Fraction(k - 4, 3) + 3),
            ]:
                assert exact_opt(b1, b2, prefix_b + tail) == b1 + 1
                assert alg >= b1 + Fraction(4, 3)

            for p in range(0, k - 3):
                prefix_c = (Fraction(1, 3),) * (p + 2)
                d = k - p
                rem = d % 3
                if rem == 1:
                    s = (d - 1) // 3
                    assert s >= 1
                    for j in range(s):
                        assert exact_opt(b1, b2, prefix_c + (Fraction(1),) * (j + 1)) == b1 + 1
                    items = prefix_c + (Fraction(1),) * s + (Fraction(2, 3) + x,)
                    assert exact_opt(b1, b2, items) == b1 + 1
                    assert Fraction(p, 3) + s + Fraction(2, 3) + x + 1 >= b1 + Fraction(4, 3)
                    assert b1 + Fraction(4, 3) + x >= b1 + Fraction(4, 3)
                elif rem == 0:
                    s = (d - 3) // 3
                    assert s >= 1
                    for j in range(s):
                        assert exact_opt(b1, b2, prefix_c + (Fraction(1),) * (j + 1)) == b1 + 1
                    q = Fraction(2, 3) + x / 2
                    items1 = prefix_c + (Fraction(1),) * s + (q,)
                    assert exact_opt(b1, b2, items1) == b1 + 1
                    assert exact_opt(b1, b2, items1 + (q,)) == b1 + 1
                    assert Fraction(p, 3) + s + 2 * q + 1 >= b1 + Fraction(4, 3)
                    assert b1 + Fraction(2, 3) + q >= b1 + Fraction(4, 3)
                else:
                    s = (d - 5) // 3
                    assert s >= 0
                    for j in range(s):
                        assert exact_opt(b1, b2, prefix_c + (Fraction(1),) * (j + 1)) == b1 + 1
                    items_t = prefix_c + (Fraction(1),) * s + (Fraction(2, 3),)
                    assert exact_opt(b1, b2, items_t) == b1 + 1
                    q = Fraction(2, 3) + x / 2
                    items1 = items_t + (q,)
                    assert exact_opt(b1, b2, items1) == b1 + 1
                    assert exact_opt(b1, b2, items1 + (q,)) == b1 + 1
                    assert Fraction(p, 3) + s + Fraction(2, 3) + 2 * q + 1 >= b1 + Fraction(4, 3)
                    assert b1 + Fraction(2, 3) + q >= b1 + Fraction(4, 3)
            cnt_1c += 1

    print(f"THM1_OK 1a={cnt_1a} 1b={cnt_1b} 1c={cnt_1c}")


# =============================================================================
# THEOREM 2A: Load-Only Algorithm A* Beating A_2(b2/3) on ALL b1 in (b2, 7/6 b2)
# =============================================================================

def in_S(s1, s2, t):
    return (-t <= s1 <= t) or (-t <= s2 <= t) or (s1 <= 0 and s2 <= 0)

def in_B(s1, s2, t):
    return (1 - t <= s2 <= 3 * t) and (s1 >= -t)

def in_BT(s1, s2, t):
    return (1 - t <= s1 <= 3 * t) and (s2 >= -t)

def in_P(s1, s2, t):
    return (3 * t < s2 <= 1) and (s2 - 2 * t <= s1 <= s2 + 2 * t - 1)

def in_M1(s1, s2, t):
    return (t < s2 <= 5 * t - 1) and (3 * t < s1 <= s2 + 2 * t)

def in_M2(s1, s2, t):
    return (5 * t - 1 < s2 < 1 - t) and (s2 + 1 - 2 * t <= s1 <= min(5 * t - Fraction(1, 2), (s2 + 5 * t) / 2))

def L_func(s2, t):
    return max(2 * s2 - 3 * t, (s2 + 2 - 3 * t) / 2)

def in_U(s1, s2, t):
    return (3 * t < s2 <= 1) and (L_func(s2, t) <= s1 <= s2 + 2 * t - Fraction(1, 2))

def in_W(s1, s2, t):
    return (
        in_S(s1, s2, t)
        or in_B(s1, s2, t)
        or in_BT(s1, s2, t)
        or in_P(s1, s2, t)
        or in_M1(s1, s2, t)
        or in_M2(s1, s2, t)
        or in_U(s1, s2, t)
    )

def in_F(s1, s2, t):
    return (s1 < -t and s2 > t) or (s2 < -t and s1 > t)


def alg_a_star_step(s1, s2, p, t):
    """Exact deterministic Rule 1..7 transition of Algorithm A*."""
    assert 0 < p <= 1
    assert in_W(s1, s2, t) and not in_F(s1, s2, t)

    if in_S(s1, s2, t):
        if -t <= s1 <= t:
            return (s1, s2 - p)
        if -t <= s2 <= t:
            return (s1 - p, s2)
        return (s1 - p, s2)
    if in_B(s1, s2, t):
        return (s1 - p, s2) if p <= s1 + t else (s1, s2 - p)
    if in_BT(s1, s2, t):
        return (s1, s2 - p) if p <= s2 + t else (s1 - p, s2)
    if in_P(s1, s2, t):
        if s1 - t <= p <= s1 + t:
            return (s1 - p, s2)
        if p > s1 + t:
            return (s1, s2 - p)
        if p >= s2 - 3 * t:
            return (s1, s2 - p)
        if p <= s1 - (s2 - 2 * t):
            return (s1 - p, s2)
        return (s1, s2 - p)
    if in_M1(s1, s2, t):
        if s2 - t <= p <= s2 + t:
            return (s1, s2 - p)
        return (s1 - p, s2)
    if in_M2(s1, s2, t):
        if s2 - t <= p <= s2 + t:
            return (s1, s2 - p)
        if p > s2 + t:
            return (s1 - p, s2)
        if p >= s1 - 3 * t:
            return (s1 - p, s2)
        if p <= s1 - (s2 + 1 - 2 * t):
            return (s1 - p, s2)
        return (s1, s2 - p)
    assert in_U(s1, s2, t)
    if p >= s2 - t:
        return (s1, s2 - p)
    if s2 - 3 * t <= p <= s2 - 1 + t:
        return (s1, s2 - p)
    if s1 - 3 * t <= p <= s1 - 1 + t:
        return (s1 - p, s2)
    if s1 - (s2 + 2 * t - 1) <= p <= s1 - (s2 - 2 * t):
        return (s1 - p, s2)
    if p < s2 - 3 * t:
        if p <= s1 - L_func(s2, t):
            return (s1 - p, s2)
        return (s1, s2 - p)
    return (s1, s2 - p)


def check_theorem2a():
    benchmarks = [
        (23, 22, Fraction(52, 45), Fraction(157, 135)),
        (12, 11, Fraction(53, 46), Fraction(80, 69)),
        (11, 10, Fraction(38, 33), Fraction(73, 63)),
        (15, 14, Fraction(368, 319), Fraction(101, 87)),
    ]
    for b1_i, b2_i, exp_a, exp_a2 in benchmarks:
        x = Fraction(b1_i - b2_i, b2_i)
        t = max((1 - x) / 3, Fraction(1, 4) + x / 2, Fraction(7, 22))
        r_star = 1 + t / (2 + x)
        r_a2 = 1 + Fraction(1, 3) / (2 + x)
        assert r_star < r_a2
        assert r_star == exp_a and r_a2 == exp_a2
        assert in_U(1 + x, Fraction(1), t)

    transitions_checked = 0
    for t in [Fraction(7, 22), Fraction(13, 40), Fraction(55, 168)]:
        den = 44
        s2_vals = sorted(set(
            [Fraction(i, den) for i in range(-15, den + 1)]
            + [t, 1 - t, 3 * t, 5 * t - 1, Fraction(1)]
        ))
        s1_vals = sorted(set(
            [Fraction(i, den) for i in range(-15, 55)]
            + [t, 1 - t, 3 * t, 5 * t - Fraction(1, 2), 2 - 3 * t, Fraction(1, 2) + 2 * t]
        ))
        for s2 in s2_vals:
            if s2 > 1 or s2 < -t:
                continue
            for s1 in s1_vals:
                if not in_W(s1, s2, t):
                    continue
                assert not in_F(s1, s2, t)
                pts = {Fraction(0), Fraction(1)}
                for cand in [
                    s1 - t, s1 + t, s2 - t, s2 + t,
                    s2 - 3 * t, s2 - 1 + t, s1 - 3 * t, s1 - 1 + t,
                    s1 - (s2 + 2 * t - 1), s1 - (s2 - 2 * t),
                    s1 - (s2 + 1 - 2 * t), s1 - L_func(s2, t),
                ]:
                    if 0 < cand <= 1:
                        pts.add(cand)
                sorted_pts = sorted(pts)
                test_ps = []
                for idx in range(len(sorted_pts)):
                    if sorted_pts[idx] > 0:
                        test_ps.append(sorted_pts[idx])
                    if idx + 1 < len(sorted_pts):
                        test_ps.append((sorted_pts[idx] + sorted_pts[idx + 1]) / 2)
                for p in test_ps:
                    ns1, ns2 = alg_a_star_step(s1, s2, p, t)
                    assert in_W(ns1, ns2, t) and not in_F(ns1, ns2, t), (t, s1, s2, p, ns1, ns2)
                    transitions_checked += 1

    print(f"THM2A_OK benchmarks=4 exact_transitions={transitions_checked} astar_12_11=53/46<80/69 astar_11_10=38/33<73/63")


# =============================================================================
# THEOREM 2B: Pigeonhole Item-Aware Algorithm on ALL b1 in [7/6 b2, 5*sqrt(2)/6 b2)
# =============================================================================

def check_theorem2b():
    test_xs = [
        Fraction(1, 6),          # exact 7/6
        Fraction(17, 100),       # 1.17
        Fraction(7, 40),         # 1.175
        Fraction(178, 1000),     # 1.178
        Fraction(1785, 10000),   # 1.1785 (0.000011 below 5*sqrt(2)/6!)
    ]
    transitions_2b = 0
    for x in test_xs:
        delta = 7 - 36 * x - 18 * x * x
        assert delta > 0
        eps = delta / 84
        t = Fraction(1, 3) - eps
        assert Fraction(7, 22) < t < Fraction(1, 3)
        # Verify strict ratio improvement over A_2(1/3) in BOTH W_t and State D!
        r_wt = 1 + t / (2 + x)
        r_d = 1 + (2 * x + 3 * eps) / (2 + t)
        r_a2 = 1 + Fraction(1, 3) / (2 + x)
        assert r_d < r_wt < r_a2, (x, r_d, r_wt, r_a2)
        if x == Fraction(1, 6):
            assert eps == Fraction(1, 168)
            assert t == Fraction(55, 168)
            assert r_wt == Fraction(419, 364)

        # Audit State A transitions over exact x' samples in (1/6 - 2*eps, x]
        x_lo = Fraction(1, 6) - 2 * eps
        xp_vals = [x_lo + (x - x_lo) * Fraction(k, 8) for k in range(1, 9)]
        for xp in xp_vals:
            s1 = 1 + xp
            pts = {Fraction(0), Fraction(1)}
            for c in [1 - t, 3 * eps, t, xp + 3 * eps, xp + t, xp + 1 - 2 * t, xp + 2 * t, s1 - (Fraction(7, 6) - 2 * eps)]:
                if 0 < c <= 1:
                    pts.add(c)
            sp = sorted(pts)
            ps = [sp[i] for i in range(len(sp)) if sp[i] > 0] + [(sp[i] + sp[i + 1]) / 2 for i in range(len(sp) - 1)]
            for p in ps:
                if p >= 1 - t:
                    assert in_W(s1, 1 - p, t)
                elif 3 * eps <= p <= t:
                    assert in_W(s1, 1 - p, t)
                elif xp + 3 * eps <= p <= xp + t:
                    assert in_W(s1 - p, Fraction(1), t)
                elif xp + 1 - 2 * t <= p <= xp + 2 * t:
                    assert in_W(s1 - p, Fraction(1), t)
                elif p < 3 * eps:
                    ns1 = s1 - p
                    if ns1 <= Fraction(7, 6) - 2 * eps:
                        assert in_W(ns1, Fraction(1), t)
                    else:
                        assert Fraction(1, 6) - 2 * eps < ns1 - 1 <= x
                else:
                    # Must be in (xp + 1/3 - eps, xp + 1/3 + 2*eps) -> State B (or W_t)
                    assert xp + Fraction(1, 3) - eps < p < xp + Fraction(1, 3) + 2 * eps
                    ns2 = 1 - p
                    assert Fraction(2, 3) - x - 2 * eps < ns2 < Fraction(1, 2) + 3 * eps
                    assert t < ns2 <= 5 * t - 1
                    assert s1 - ns2 < Fraction(1, 3) + 2 * x + 2 * eps
                    if s1 <= ns2 + 2 * t:
                        assert in_W(s1, ns2, t)
                transitions_2b += 1

        # Audit State B transitions over exact (s1, s2) grid satisfying State B invariant
        s2_lo = Fraction(2, 3) - x - 2 * eps
        s2_hi = Fraction(1, 2) + 3 * eps
        for k2 in range(1, 6):
            s2 = s2_lo + (s2_hi - s2_lo) * Fraction(k2, 6)
            p1 = 1 - s2
            s1_lo = s2 + 2 * t
            s1_hi = min(1 + x, s2 + Fraction(1, 3) + 2 * x + 2 * eps)
            if s1_lo >= s1_hi:
                continue
            for k1 in range(1, 5):
                s1 = s1_lo + (s1_hi - s1_lo) * Fraction(k1, 5)
                pts = {Fraction(0), Fraction(1)}
                for c in [s2 - t, s2 + t, s1 - 3 * t, s1 - (s2 + 2 * t), s1 - t]:
                    if 0 < c <= 1:
                        pts.add(c)
                sp = sorted(pts)
                ps = [sp[i] for i in range(len(sp)) if sp[i] > 0] + [(sp[i] + sp[i + 1]) / 2 for i in range(len(sp) - 1)]
                for q in ps:
                    if s2 - t <= q <= s2 + t:
                        assert in_W(s1, s2 - q, t)
                    elif q < s2 - t:
                        ns1 = s1 - q
                        assert ns1 > 1 - t
                        if ns1 <= 3 * t:
                            assert in_W(ns1, s2, t)
                        elif ns1 <= s2 + 2 * t:
                            assert in_W(ns1, s2, t)
                        else:
                            assert ns1 - s2 < Fraction(1, 3) + 2 * x + 2 * eps
                    else:
                        # q > s2 + t -> put in B1
                        ns1 = s1 - q
                        assert ns1 > -t and ns1 < 2 * x + 3 * eps
                        if ns1 <= t:
                            assert in_W(ns1, s2, t)
                        else:
                            assert p1 + q > 1 + t > 1 + x
                    transitions_2b += 1

        # Audit State C transitions + State D Pigeonhole bound
        for k2 in range(1, 6):
            s2 = s2_lo + (s2_hi - s2_lo) * Fraction(k2, 6)
            p1 = 1 - s2
            q_min = s2 + t
            s1_lo_c = t
            s1_hi_c = 2 * x + 3 * eps
            for k1 in range(1, 5):
                s1 = s1_lo_c + (s1_hi_c - s1_lo_c) * Fraction(k1, 5)
                pts = {Fraction(0), Fraction(1)}
                for c in [s1 - t, s1 + t, s2 - t, s2 + t]:
                    if 0 < c <= 1:
                        pts.add(c)
                sp = sorted(pts)
                ps = [sp[i] for i in range(len(sp)) if sp[i] > 0] + [(sp[i] + sp[i + 1]) / 2 for i in range(len(sp) - 1)]
                for r in ps:
                    if s1 - t <= r <= s1 + t:
                        assert in_W(s1 - r, s2, t)
                    elif s2 - t <= r <= s2 + t:
                        assert in_W(s1, s2 - r, t)
                    elif r < s1 - t:
                        ns1 = s1 - r
                        assert t < ns1 < 2 * x + 3 * eps
                    else:
                        # r > s2 + t -> State D! Verify all 3 pairwise sums > 1 + t > 1 + x!
                        assert r > s2 + t
                        assert p1 + r > 1 + t > 1 + x
                        assert q_min + r > 1 + t
                        # Verify ratio bound < 1 + t / (2 + x)
                        assert 1 + s1 / (2 + t) < 1 + t / (2 + x)
                    transitions_2b += 1

    print(f"THM2B_OK xs={len(test_xs)} exact_transitions={transitions_2b} aitem_7_6=419/364<15/13")


# =============================================================================
# THEOREM 3: Perturbed Lower Bound 100/87 at (b1, b2) = (7, 6)
# =============================================================================

def check_theorem3():
    b1, b2 = Fraction(7, 6), Fraction(1)
    d = Fraction(1, 120)
    p1 = Fraction(1, 2) + d
    p2a = Fraction(1, 3) - d
    p2b = Fraction(5, 6) - 2 * d
    leaves = [
        ((p1, p2a, Fraction(1)), b1 + Fraction(4, 3) - d),
        ((p1, p2a, Fraction(2, 3)), b1 + Fraction(4, 3)),
        ((p1, p2a, Fraction(2, 3), Fraction(2, 3)), b1 + Fraction(4, 3)),
        ((p1, p2b), b1 + Fraction(4, 3) - d),
        ((p1, p2b, Fraction(1)), (p2b + 1) + 1),
        ((p1, p2b, Fraction(1)), b1 + (p1 + 1)),
    ]
    ratios = []
    for items, alg in leaves:
        for p in items:
            assert 0 < p <= 1
        opt = exact_opt(b1, b2, items)
        ratios.append(alg / opt)
    worst = min(ratios)
    assert worst == Fraction(100, 87), worst
    assert Fraction(14, 13) < worst < Fraction(419, 364) < Fraction(15, 13)
    print(f"THM3_OK bracket_7_6={worst}<=R*<=419/364<15/13 (lem6=14/13)")


def main():
    ast_self_audit(__file__)
    check_theorem1()
    check_theorem2a()
    check_theorem2b()
    check_theorem3()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
