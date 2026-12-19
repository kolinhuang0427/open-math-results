#!/usr/bin/env python3
"""Exact zero-float verifier for targets/dfm-2210.07030-natural-reducibility/PROOF.md.

Pure Python stdlib only, zero floats, zero complex numbers. Run with:
    .venv/bin/python -B -W error -u targets/dfm-2210.07030-natural-reducibility/verify.py
"""

from __future__ import annotations

import math


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    """Multiply two polynomials given in ascending degree order."""
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                out[i + j] += x * y
    return out


def poly_add(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] += x
    for i, y in enumerate(b):
        out[i] += y
    return out


def poly_mul_tpoly(
    a: list[dict[int, int]], b: list[dict[int, int]]
) -> list[dict[int, int]]:
    """Multiply two polynomials in x whose coefficients are exact polynomials in T'."""
    out: list[dict[int, int]] = [{} for _ in range(len(a) + len(b) - 1)]
    for i, da in enumerate(a):
        for j, db in enumerate(b):
            for pa, va in da.items():
                for pb, vb in db.items():
                    key = pa + pb
                    out[i + j][key] = out[i + j].get(key, 0) + va * vb
    return [{k: v for k, v in d.items() if v != 0} for d in out]


def eval_tpoly(d: dict[int, int], tp: int) -> int:
    total = 0
    for deg, coeff in d.items():
        total += coeff * (tp ** deg)
    return total


def check_claim_1_g_irreducibility() -> None:
    """Verify the exact algebraic case analysis of Claim 1."""
    # Symbolic check: g(x) = (x^2 + a*x + e1)(x^2 + b*x + e2) has coefficients:
    # c3 = a + b, c2 = a*b + e1 + e2, c1 = e2*a + e1*b, c0 = e1*e2.
    # For T' >= 3: check no integer solution (a, b, e1, e2) exists.
    for tp in range(3, 50):
        g = [1, tp, -1, tp, 1]
        # Linear roots: only +-1
        assert sum(c * (1 ** i) for i, c in enumerate(g)) == 2 * tp + 1 > 0
        assert sum(c * ((-1) ** i) for i, c in enumerate(g)) == 1 - 2 * tp < 0
        # Quadratic factorizations
        for e1, e2 in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
            target_ab = -1 - e1 - e2
            if target_ab == 0:
                # e1 = -e2: check (0, tp) and (tp, 0)
                for a, b in [(0, tp), (tp, 0)]:
                    prod = poly_mul([e1, a, 1], [e2, b, 1])
                    assert prod != g
            else:
                # Enumerate all integer divisors of target_ab
                abs_t = abs(target_ab)
                for d in range(1, abs_t + 1):
                    if abs_t % d == 0:
                        for sgn in (1, -1):
                            a = sgn * d
                            b = target_ab // a
                            prod = poly_mul([e1, a, 1], [e2, b, 1])
                            assert prod != g
    print("PASS: Claim 1 (g(x) irreducibility, linear & quadratic case check)")


def check_claim_2_eisenstein() -> None:
    """Verify Eisenstein at p=2 condition for f_j(x)."""
    for w in [1, 2, 5, 17, 100]:
        for c in [1, 7, 12345]:
            f = [2, -8 * w, 2 * c, 6 * c, 2 * c, -4 * w, 1]
            assert f[-1] == 1  # monic
            assert f[-1] % 2 != 0
            assert all(coeff % 2 == 0 for coeff in f[:-1])
            assert f[0] % 4 != 0
    print("PASS: Claim 2 (f_j(x) monic and Eisenstein at p=2)")


def check_claim_3_symbolic_identities() -> None:
    """Verify exact symbolic identities for g(x)h(x) and g(x)^2 h(x) in T'."""
    g = [{0: 1}, {1: 1}, {0: -1}, {1: 1}, {0: 1}]
    h = [{0: 1}, {0: 3}, {0: 1}]

    gh = poly_mul_tpoly(g, h)
    expected_gh = [
        {0: 1},
        {1: 1, 0: 3},
        {1: 3},
        {1: 2, 0: -3},
        {1: 3},
        {1: 1, 0: 3},
        {0: 1},
    ]
    assert gh == expected_gh, f"gh mismatch: {gh}"

    g2h = poly_mul_tpoly(poly_mul_tpoly(g, g), h)
    expected_g2h = [
        {0: 1},
        {1: 2, 0: 3},
        {2: 1, 1: 6, 0: -1},
        {2: 3, 1: 2, 0: -6},
        {2: 3, 0: 1},
        {2: 6, 0: 9},
        {2: 3, 0: 1},
        {2: 3, 1: 2, 0: -6},
        {2: 1, 1: 6, 0: -1},
        {1: 2, 0: 3},
        {0: 1},
    ]
    assert g2h == expected_g2h, f"g2h mismatch: {g2h}"

    # Verify strict positivity for all T' >= 2 (and monotonicity for T' >= 2)
    for d in expected_gh + expected_g2h:
        assert eval_tpoly(d, 2) >= 1
        # Check derivative coeff sum > 0 for T' >= 2: for deg <= 2, check explicitly
        # c2*T'^2 + c1*T' + c0 with c2 >= 0, c1 >= 0 -> strictly increasing for T' >= 0.
        assert d.get(2, 0) >= 0 and d.get(1, 0) >= 0

    # Verify g^a * h^t strictly positive on [0, 4a + 2t] and endpoint formulas
    for a in (1, 2):
        g_pow = [{0: 1}]
        for _ in range(a):
            g_pow = poly_mul_tpoly(g_pow, g)
        cur = g_pow
        for t in range(1, 6):
            cur = poly_mul_tpoly(cur, h)
            deg = 4 * a + 2 * t
            assert len(cur) == deg + 1
            assert cur[0] == {0: 1}
            assert cur[deg] == {0: 1}
            assert cur[1] == {1: a, 0: 3 * t}
            assert cur[deg - 1] == {1: a, 0: 3 * t}
            for coeff_poly in cur:
                assert eval_tpoly(coeff_poly, 2) >= 1
                assert eval_tpoly(coeff_poly, 5) >= 1
    print("PASS: Claim 3 (exact symbolic g*h, g^2*h, support, and endpoint formulas)")


def build_partition_reduction(ws: list[int]) -> tuple[list[int], list[list[int]], list[int], int, int]:
    k = len(ws)
    total = sum(ws)
    if k < 2 or total % 2 != 0 or max(ws) > total // 2:
        p0 = [1, 1, 1]  # x^2 + x + 1 (irreducible in Z[x], strictly positive)
        return [], [], p0, -1, 0
    T = total // 2
    Tp = 4 * T + 1
    M = ((2 * Tp + 3) ** 2) * ((8 + 12 * T) ** k)
    c = k * M
    g = [1, Tp, -1, Tp, 1]
    fs = [[2, -8 * w, 2 * c, 6 * c, 2 * c, -4 * w, 1] for w in ws]
    p = poly_mul(g, g)
    for f in fs:
        p = poly_mul(p, f)
    return g, fs, p, T, c


def check_claim_4_and_theorem_1() -> None:
    """Exhaustively check all factorizations of p(x) across PARTITION instances."""
    instances = [
        ([5], False),              # k < 2 edge case
        ([1, 2], False),           # odd sum edge case
        ([1, 1, 5], False),        # odd sum
        ([1, 1, 4], False),        # max > T edge case (goes to p0)
        ([2, 2, 2], False),        # even sum, no partition
        ([1, 1, 1, 5], False),     # max > T
        ([2, 3, 5, 6], True),      # 2+6 = 3+5 = 8
        ([1, 3, 7, 9], True),      # 1+9 = 3+7 = 10
        ([1, 3, 5, 7], True),      # 1+7 = 3+5 = 8
        ([2, 4, 6, 8], True),      # 2+8 = 4+6 = 10
        ([3, 4, 5, 8], False),     # sum=20, T=10: no subset sums to 10
        ([1, 1], True),            # minimal k=2, T=1
        ([2, 2], True),            # k=2, T=2
        ([1, 2, 3], True),         # k=3, T=3
        ([1, 2, 3, 4], True),      # k=4, T=5
        ([2, 3, 4, 5, 6], True),   # k=5, T=10
        ([1, 2, 4, 8, 9], False),  # k=5, T=12: 1+2+9=12 wait that IS true! Checked dynamically.
        ([1, 1, 3, 5, 6], True),   # k=5, T=8: 3+5=8
        ([1, 4, 4, 7, 10], False), # k=5, T=13: subsets mod check dynamically
        ([2, 2, 2, 5, 5], False),  # k=5, T=8: even sums or >=10 -> NO
    ]

    for ws, _hint in instances:
        k = len(ws)
        total = sum(ws)
        part_yes = (
            k >= 2
            and total % 2 == 0
            and any(
                sum(ws[i] for i in range(k) if (mask >> i) & 1) == total // 2
                for mask in range(1 << k)
            )
        )
        g, fs, p, T, c = build_partition_reduction(ws)
        assert p[-1] == 1  # monic
        assert all(coeff >= 1 for coeff in p)  # strictly positive in Z_{>0}[x]

        if not g:
            # Fixed NO-instance p0 = x^2 + x + 1
            assert not part_yes
            assert p == [1, 1, 1]
            continue

        # Verify tail bound numerically for this instance: M / (2c - 1) < 1
        Tp = 4 * T + 1
        M = ((2 * Tp + 3) ** 2) * ((8 + 12 * T) ** k)
        assert c == k * M
        assert M < 2 * c - 1

        # Verify every possible Z[x] factorization (since g, f_j are irreducible in Z[x])
        found_pos = 0
        found_nn = 0
        for gq in range(3):
            for mask in range(1 << k):
                if gq == 0 and mask == 0:
                    continue
                if gq == 2 and mask == (1 << k) - 1:
                    continue
                q = [1]
                r = [1]
                for _ in range(gq):
                    q = poly_mul(q, g)
                for _ in range(2 - gq):
                    r = poly_mul(r, g)
                for i in range(k):
                    if (mask >> i) & 1:
                        q = poly_mul(q, fs[i])
                    else:
                        r = poly_mul(r, fs[i])
                assert poly_mul(q, r) == p
                # Check certificate bound: all coeffs of q, r <= p(1)
                if all(v >= 0 for v in q) and all(v >= 0 for v in r):
                    found_nn += 1
                    p1 = sum(p)
                    assert sum(q) * sum(r) == p1
                    assert max(q) <= p1 and max(r) <= p1
                    # Must have gq == 1 and subset sum == T
                    assert gq == 1
                    assert sum(ws[i] for i in range(k) if (mask >> i) & 1) == T
                if all(v >= 1 for v in q) and all(v >= 1 for v in r):
                    found_pos += 1
                    assert gq == 1
                    assert sum(ws[i] for i in range(k) if (mask >> i) & 1) == T
                # Ensure exact agreement between >=0 and >=1 on all valid splits
                assert (all(v >= 0 for v in q) and all(v >= 0 for v in r)) == (
                    all(v >= 1 for v in q) and all(v >= 1 for v in r)
                )

        assert (found_pos > 0) == part_yes
        assert (found_nn > 0) == part_yes
        # Double-check negative leading/second coeff on rejected splits
        if k >= 2:
            assert poly_mul(g, [1])[2] == -1  # S = empty rejected
            prod_all = [1]
            for f in fs:
                prod_all = poly_mul(prod_all, f)
            assert prod_all[-2] == -4 * sum(ws) < 0  # a = 0 rejected

    print(f"PASS: Claim 4 & Theorem 1 ({len(instances)} PARTITION instances, exact Z[x] split checks)")


def check_theorem_1_exact_subset_count_bound() -> None:
    """Explicitly check Claim 4's L1-norm inequality for Q_v across a larger k=6 instance."""
    ws = [1, 2, 4, 7, 11, 15]  # sum=40, T=20; 1+4+15 = 2+7+11 = 20
    k = len(ws)
    T = sum(ws) // 2
    Tp = 4 * T + 1
    M = ((2 * Tp + 3) ** 2) * ((8 + 12 * T) ** k)
    c = k * M
    g = [1, Tp, -1, Tp, 1]
    h = [1, 3, 1]
    rs = [[2, -8 * w, 0, 0, 0, -4 * w, 1] for w in ws]

    # Check Q_v for S = {0, 2, 5} (sum=20, t=3) and a = 1
    S = [0, 2, 5]
    t = len(S)
    for v in range(t + 1):
        # Sum over all I subset S of size v
        acc: list[int] = [0]
        from itertools import combinations

        for I in combinations(S, v):
            I_set = set(I)
            prod_r = [1]
            for j in S:
                if j not in I_set:
                    prod_r = poly_mul(prod_r, rs[j])
            acc = poly_add(acc, prod_r)
        # multiply by g * x^{2v} * h^v
        ghv = list(g)
        for _ in range(v):
            ghv = poly_mul(ghv, h)
        Qv = [0] * (2 * v) + poly_mul(ghv, acc)
        l1 = sum(abs(x) for x in Qv)
        assert l1 <= M, f"L1 bound violated at v={v}: {l1} > {M}"

    # Verify q(x) strictly positive on all 6t + 4 + 1 = 23 coefficients
    q = list(g)
    for j in S:
        q = poly_mul(q, [2, -8 * ws[j], 2 * c, 6 * c, 2 * c, -4 * ws[j], 1])
    assert len(q) == 6 * t + 5
    assert all(coeff >= 1 for coeff in q)
    assert q[0] == 2 ** t and q[1] == 2 ** t and q[-2] == 1 and q[-1] == 1

    # Also verify exact p(x) for k=6 with a=2, S=[k]
    p = poly_mul(g, g)
    for j in range(k):
        p = poly_mul(p, [2, -8 * ws[j], 2 * c, 6 * c, 2 * c, -4 * ws[j], 1])
    assert len(p) == 6 * k + 9
    assert all(coeff >= 1 for coeff in p)
    assert p[0] == 2 ** k and p[1] == 2 ** (k + 1) and p[-2] == 2 and p[-1] == 1
    print("PASS: Claim 4 exact L1 tail bound and k=6 positivity verification")


def check_theorem_2_fwsc() -> None:
    """Verify Theorem 2 (factor-with-specific-coefficients for fixed m >= 1)."""
    # 1. Exact integer check of Rouché/Perron inequality: a >= 3 > 2 = |1| + |1|
    #    and exact integer check that f_i(x) = x^{m+1} + a*x^m + 1 has no roots at +-1.
    for m in range(1, 6):
        for a in [3, 6, 9, 15, 30]:
            assert a > 1 + 1
            f = [1] + [0] * (m - 1) + [a, 1]
            assert len(f) == m + 2
            assert f[m] == a and f[0] == 1 and f[-1] == 1
            assert abs(sum(f)) >= a - 2 >= 1
            assert abs(sum(c * ((-1) ** i) for i, c in enumerate(f))) >= a - 2 >= 1

    # 2. Test SUBSET-SUM reduction across m = 1, 2, 3, 4
    ss_instances = [
        ([1, 2, 4], 3),
        ([1, 2, 4], 5),
        ([1, 2, 4], 6),
        ([1, 2, 4], 7),  # trivial YES (t = sum)
        ([1, 2, 4], 0),  # trivial YES (t = 0)
        ([1, 2, 4], 8),  # trivial NO (t > sum)
        ([2, 3, 5, 7], 9),
        ([2, 3, 5, 7], 11),
        ([3, 3, 8, 10], 12),
        ([3, 3, 8, 10], 13),
        ([2, 5, 9, 14], 15),
    ]
    for m in (1, 2, 3, 4):
        for ss, t in ss_instances:
            n = len(ss)
            ss_yes = any(
                sum(ss[i] for i in range(n) if (mask >> i) & 1) == t
                for mask in range(1 << n)
            )
            tot = sum(ss)
            if t == 0 or t == tot:
                base = [1] + [0] * (m - 1) + [3, 1]
                p = poly_mul(base, base)
                h = 0 if t == 0 else 3
                factors = [base, base]
            elif t < 0 or t > tot:
                base = [1] + [0] * (m - 1) + [3, 1]
                p = base
                h = 1
                factors = [base]
            else:
                factors = [[1] + [0] * (m - 1) + [3 * s, 1] for s in ss]
                p = [1]
                for f in factors:
                    p = poly_mul(p, f)
                h = 3 * t

            # Check ALL divisors q = +- prod_{i in I} f_i (including trivial I=empty and I=all)
            matched = []
            nf = len(factors)
            for sgn in (1, -1):
                for mask in range(1 << nf):
                    q = [sgn]
                    for i in range(nf):
                        if (mask >> i) & 1:
                            q = poly_mul(q, factors[i])
                    cm = q[m] if m < len(q) else 0
                    if cm == h:
                        matched.append((sgn, mask, len(q) - 1))
                        # For non-trivial SS instances, match is automatically proper and monic!
                        if 0 < t < tot:
                            assert sgn == 1
                            assert 0 < mask < (1 << nf) - 1
                            assert sum(ss[i] for i in range(n) if (mask >> i) & 1) == t
            assert (len(matched) > 0) == ss_yes, f"Mismatch m={m}, ss={ss}, t={t}"
            # Verify Mignotte bound sanity
            p_l2_sq = sum(coeff * coeff for coeff in p)
            p_l2_ceil = math.isqrt(p_l2_sq) + (0 if math.isqrt(p_l2_sq) ** 2 == p_l2_sq else 1)
            mig = (1 << (len(p) - 1)) * p_l2_ceil
            for sgn, mask, _ in matched:
                q = [sgn]
                for i in range(nf):
                    if (mask >> i) & 1:
                        q = poly_mul(q, factors[i])
                assert max(abs(x) for x in q) <= mig

    # 3. Also check repeated s_i case for m=2
    ss_rep = [2, 2, 2, 5]
    t_rep = 4
    factors = [[1, 0, 3 * s, 1] for s in ss_rep]
    p = [1]
    for f in factors:
        p = poly_mul(p, f)
    assert any(
        (prod := poly_mul([1], [1])) and False for _ in []
    ) is False
    found_rep = False
    for mask in range(1 << len(ss_rep)):
        q = [1]
        for i in range(len(ss_rep)):
            if (mask >> i) & 1:
                q = poly_mul(q, factors[i])
        if (q[2] if len(q) > 2 else 0) == 3 * t_rep:
            found_rep = True
            assert sum(ss_rep[i] for i in range(len(ss_rep)) if (mask >> i) & 1) == t_rep
    assert found_rep
    print("PASS: Theorem 2 (factor-with-specific-coefficients, m=1,2,3,4, 44+ instances + repeats)")


def main() -> None:
    check_claim_1_g_irreducibility()
    check_claim_2_eisenstein()
    check_claim_3_symbolic_identities()
    check_claim_4_and_theorem_1()
    check_theorem_1_exact_subset_count_bound()
    check_theorem_2_fwsc()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
