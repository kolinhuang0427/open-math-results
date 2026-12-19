#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/manthey-reischuk-tr05-063-sorted-worst-case/
(ECCC TR05-063 Conjecture 9.1 / Rev #2 Conjecture 30, Manthey & Reischuk 2005/2006).

Verifies with exact int/Fraction arithmetic:
1. n = 1, 2, 3: no counterexample exists for perm_p or alter_p.
2. n = 4: exact polynomials for sigma* = (1,4,2,3) vs sigma_sort^4 = (1,2,3,4)
   under perm_p, alter_p ([1/2, n+1/2)), and alter_p^[0,n+1) ([0, n+1)).
3. Zigzag recursion zz_n = (1, n+1 - zz_{n-1}) and closed-form entry formulas.
4. Exact g_id(m, d) and g_zz(m, d) for n = 3..18 and k=2 swap sum = n - 3 for n = 4..25.
5. Exact per-position alter_p k=1 differences Delta_n(i) for n = 4..16.
"""
from __future__ import annotations
import itertools
from fractions import Fraction


def bst_height(seq):
    if not seq:
        return 0
    r = seq[0]
    lt = [x for x in seq[1:] if x < r]
    gt = [x for x in seq[1:] if x > r]
    return 1 + max(bst_height(lt), bst_height(gt))


def zigzag(n):
    if n == 1:
        return (1,)
    prev = zigzag(n - 1)
    return (1,) + tuple(n + 1 - x for x in prev)


def exact_perm_coeffs(sigma):
    """Returns [C_0, ..., C_n] where C_k = sum_{|mu|=k} E[height(Pi(sigma, mu))]."""
    n = len(sigma)
    out = [Fraction(0)] * (n + 1)
    for k in range(n + 1):
        for mu in itertools.combinations(range(n), k):
            ms = set(mu)
            unm = [j for j in range(n) if j not in ms]
            vals = [sigma[j] for j in mu]
            tot = 0
            cnt = 0
            for perm in itertools.permutations(vals):
                seq = [None] * n
                for j in unm:
                    seq[j] = sigma[j]
                for pos, val in zip(mu, perm):
                    seq[pos] = val
                tot += bst_height(seq)
                cnt += 1
            out[k] += Fraction(tot, cnt)
    return out


def exact_alter_mu(vals, mu, lo, hi):
    """Exact E[height] for fixed marked set mu, fresh values iid Uniform[lo, hi)."""
    n = len(vals)
    unm_vals = sorted(vals[j] for j in range(n) if j not in mu)
    pts = [lo] + unm_vals + [hi]
    gaps = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)]
    span = hi - lo
    k = len(mu)
    if k == 0:
        return Fraction(bst_height(vals))
    mu_list = sorted(mu)
    tot = Fraction(0)
    for assign in itertools.product(range(len(gaps)), repeat=k):
        prob_gaps = Fraction(1)
        for g in assign:
            prob_gaps *= gaps[g] / span
        if prob_gaps == 0:
            continue
        gap_pos = {}
        for pos, g in zip(mu_list, assign):
            gap_pos.setdefault(g, []).append(pos)
        gkeys = list(gap_pos.keys())
        order_lists = [list(itertools.permutations(range(len(gap_pos[g])))) for g in gkeys]
        denom = 1
        for ol in order_lists:
            denom *= len(ol)
        s_h = 0
        vmap = {v: (idx + 1) * (k + 2) for idx, v in enumerate(unm_vals)}
        for combo in itertools.product(*order_lists):
            seq = [None] * n
            for j in range(n):
                if j not in mu:
                    seq[j] = vmap[vals[j]]
            for gk, perm in zip(gkeys, combo):
                for pos, rk in zip(gap_pos[gk], perm):
                    seq[pos] = gk * (k + 2) + rk + 1
            s_h += bst_height(seq)
        tot += prob_gaps * Fraction(s_h, denom)
    return tot


def exact_alter_coeffs(sigma, lo, hi):
    n = len(sigma)
    vals = [Fraction(x) for x in sigma]
    return [
        sum(exact_alter_mu(vals, set(mu), lo, hi) for mu in itertools.combinations(range(n), k))
        for k in range(n + 1)
    ]


def g_id_formula(m, d):
    if d == 1:
        return max(1, m - 1)
    if d == 2:
        return max(2, m - 2)
    return max(d - 1, m - d)


def g_zz_formula(m, d):
    if d == 1:
        return m
    if d % 2 == 0:
        t = d // 2
        return m - t
    t = (d + 1) // 2
    return max(2, m - t)


def eval_poly(coeffs, p):
    n = len(coeffs) - 1
    return sum(coeffs[k] * (p ** k) * ((1 - p) ** (n - k)) for k in range(n + 1))


def main():
    # 1. Check n = 1, 2, 3 exhaustively (minimality of n = 4)
    for n in (1, 2, 3):
        id_s = tuple(range(1, n + 1))
        lo, hi = Fraction(1, 2), Fraction(n) + Fraction(1, 2)
        ip = exact_perm_coeffs(id_s)
        ia = exact_alter_coeffs(id_s, lo, hi)
        for s in itertools.permutations(id_s):
            sp = exact_perm_coeffs(s)
            sa = exact_alter_coeffs(s, lo, hi)
            assert all(sp[k] <= ip[k] for k in range(n + 1)), f"perm fail n={n} s={s}"
            assert all(sa[k] <= ia[k] for k in range(n + 1)), f"alter fail n={n} s={s}"
    print("[OK] n=1,2,3 exhaustive minimality verified")

    # 2. Exact n = 4 counterexample sigma* = (1, 4, 2, 3) vs (1, 2, 3, 4)
    id4 = (1, 2, 3, 4)
    star4 = (1, 4, 2, 3)
    assert star4 == zigzag(4)
    assert bst_height(id4) == 4 and bst_height(star4) == 4

    # 2a. Partial permutations
    p_id = exact_perm_coeffs(id4)
    p_st = exact_perm_coeffs(star4)
    assert p_id == [Fraction(4), Fraction(16), Fraction(22), Fraction(41, 3), Fraction(10, 3)]
    assert p_st == [Fraction(4), Fraction(16), Fraction(45, 2), Fraction(14), Fraction(10, 3)]
    assert [a - b for a, b in zip(p_st, p_id)] == [
        Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 3), Fraction(0)
    ]
    for p in (Fraction(1, 100), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(99, 100)):
        assert eval_poly(p_st, p) - eval_poly(p_id, p) == p * p * (1 - p) * (3 - p) / 6

    # 2b. Partial alterations: [1/2, 9/2)
    lo4, hi4 = Fraction(1, 2), Fraction(9, 2)
    a_id = exact_alter_coeffs(id4, lo4, hi4)
    a_st = exact_alter_coeffs(star4, lo4, hi4)
    assert a_id == [Fraction(4), Fraction(115, 8), Fraction(329, 16), Fraction(323, 24), Fraction(10, 3)]
    assert a_st == [Fraction(4), Fraction(117, 8), Fraction(335, 16), Fraction(163, 12), Fraction(10, 3)]
    assert [a - b for a, b in zip(a_st, a_id)] == [
        Fraction(0), Fraction(1, 4), Fraction(3, 8), Fraction(1, 8), Fraction(0)
    ]
    for p in (Fraction(1, 100), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(99, 100)):
        assert eval_poly(a_st, p) - eval_poly(a_id, p) == p * (1 - p) * (2 - p) / 8

    # 2c. Parenthetical alteration variant: [0, 5)
    b_id = exact_alter_coeffs(id4, Fraction(0), Fraction(5))
    b_st = exact_alter_coeffs(star4, Fraction(0), Fraction(5))
    assert [a - b for a, b in zip(b_st, b_id)] == [
        Fraction(0), Fraction(0), Fraction(4, 25), Fraction(2, 25), Fraction(0)
    ]
    for p in (Fraction(1, 100), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(99, 100)):
        assert eval_poly(b_st, p) - eval_poly(b_id, p) == 2 * p * p * (1 - p) * (2 - p) / 25
    print("[OK] n=4 exact polynomials verified (perm, alter [1/2,n+1/2), alter [0,n+1))")

    # 3. Verify zigzag recursion & explicit position formula & height == n
    for n in range(1, 30):
        zz = zigzag(n)
        assert bst_height(zz) == n
        assert set(zz) == set(range(1, n + 1))
        for t in range((n - 1) // 2 + 1):
            assert zz[2 * t] == t + 1
        for t in range(1, n // 2 + 1):
            assert zz[2 * t - 1] == n + 1 - t
    print("[OK] zigzag recursion, explicit entries, and height=n verified for n=1..29")

    # 4. Verify g_id(m,d), g_zz(m,d) formulas (n=3..18) and exact swap sum diff = n-3 (n=4..25)
    for n in range(3, 19):
        id_s = tuple(range(1, n + 1))
        zz = zigzag(n)
        m = n - 1
        for d in range(1, m + 1):
            s1 = list(id_s); s1[0], s1[d] = s1[d], s1[0]
            s2 = list(zz); s2[0], s2[d] = s2[d], s2[0]
            assert bst_height(s1) - 1 == g_id_formula(m, d), (n, m, d)
            assert bst_height(s2) - 1 == g_zz_formula(m, d), (n, m, d)
    for n in range(4, 26):
        id_s = tuple(range(1, n + 1))
        zz = zigzag(n)
        diff = 0
        for i in range(n):
            for j in range(i + 1, n):
                s1 = list(id_s); s1[i], s1[j] = s1[j], s1[i]
                s2 = list(zz); s2[i], s2[j] = s2[j], s2[i]
                diff += bst_height(s2) - bst_height(s1)
        assert diff == n - 3, f"n={n} diff={diff}"
    print("[OK] g_id/g_zz verified (n=3..18) and exact k=2 swap diff = n-3 (n=4..25)")

    # 5. Verify exact per-position alter_p k=1 differences for n = 4..16
    for n in range(4, 17):
        id_s = [Fraction(x) for x in range(1, n + 1)]
        zz = [Fraction(x) for x in zigzag(n)]
        lo, hi = Fraction(1, 2), Fraction(n) + Fraction(1, 2)
        total_diff = Fraction(0)
        for i in range(n):
            d = exact_alter_mu(zz, {i}, lo, hi) - exact_alter_mu(id_s, {i}, lo, hi)
            if i < 2:
                assert d == 0, (n, i, d)
            else:
                assert d == Fraction(1, 2 * n), (n, i, d)
            total_diff += d
        assert total_diff == Fraction(n - 2, 2 * n), (n, total_diff)
    print("[OK] alter_p k=1 per-position diff = 1/(2n) (i=3..n) and sum = (n-2)/(2n) for n=4..16")

    print("PASS")


if __name__ == "__main__":
    main()
