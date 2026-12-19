"""Independent from-scratch exact-arithmetic verifier for ECCC TR05-063 Conj 9.1
(Rev #2 Conj 30): Disproof that the sorted sequence is worst case for smoothed BST height.

Written directly from TR05-063 §3, §9 and PROOF.md without reading verify.py.
Strictly zero floating point: pure Python int and fractions.Fraction.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


def bst_height(seq: Sequence[Fraction | int]) -> int:
    """Exact height (number of nodes on longest root-to-leaf path) of BST from insertion order."""
    if not seq:
        return 0
    # Iterative-style recursive tree build using tuples (val, left, right)
    # Build directly with integer indices to avoid recursion depth issues
    root = seq[0]
    left = [x for x in seq[1:] if x < root]
    right = [x for x in seq[1:] if x > root]
    return 1 + max(bst_height(left), bst_height(right))


def perm_coeffs(sigma: Sequence[int]) -> List[Fraction]:
    """Exact coefficients C_k(sigma) = sum_{|mu|=k} E[height(Pi(sigma, mu))] for k=0..n."""
    n = len(sigma)
    coeffs = [Fraction(0)] * (n + 1)
    for k in range(n + 1):
        fact = math.factorial(k)
        total = Fraction(0)
        for mu in itertools.combinations(range(n), k):
            s_mu = 0
            for perm in itertools.permutations(mu):
                arr = list(sigma)
                for src, dst in zip(mu, perm):
                    arr[dst] = sigma[src]
                s_mu += bst_height(arr)
            total += Fraction(s_mu, fact)
        coeffs[k] = total
    return coeffs


def alter_expected_given_mu(sigma: Sequence[int], mu: Sequence[int], lo: Fraction, hi: Fraction) -> Fraction:
    """Exact E[height(sigma') | M_p^n = mu] when marked positions get i.i.d. Uniform[lo, hi)."""
    n = len(sigma)
    mu_set = set(mu)
    k = len(mu)
    if k == 0:
        return Fraction(bst_height(sigma))
    unmarked_vals = sorted(sigma[i] for i in range(n) if i not in mu_set)
    # Build open intervals (a_g, b_g) for g = 0..len(unmarked_vals)
    pts = [lo] + [Fraction(v) for v in unmarked_vals] + [hi]
    total_len = hi - lo
    probs = [(pts[g + 1] - pts[g]) / total_len for g in range(len(pts) - 1)]
    # Pick representative distinct values strictly inside each gap for any ordering of elements in that gap
    num_gaps = len(probs)
    expect = Fraction(0)
    for assign in itertools.product(range(num_gaps), repeat=k):
        prob = Fraction(1)
        by_gap: Dict[int, List[int]] = {}
        for idx, g in enumerate(assign):
            prob *= probs[g]
            by_gap.setdefault(g, []).append(mu[idx])
        if prob == 0:
            continue
        # For each gap g with m_g marked positions, average over all m_g! relative orderings
        gap_pos_lists = list(by_gap.items())
        gap_orders = [list(itertools.permutations(range(len(pos_list)))) for _, pos_list in gap_pos_lists]
        denom = 1
        for _, pos_list in gap_pos_lists:
            denom *= math.factorial(len(pos_list))
        h_sum = 0
        for combo in itertools.product(*gap_orders):
            arr = [Fraction(v) for v in sigma]
            for (g, pos_list), ord_tup in zip(gap_pos_lists, combo):
                a_g, b_g = pts[g], pts[g + 1]
                m_g = len(pos_list)
                # Place ranks 0..m_g-1 strictly inside (a_g, b_g)
                for p_pos, rank in zip(pos_list, ord_tup):
                    arr[p_pos] = a_g + (b_g - a_g) * Fraction(rank + 1, m_g + 1)
            h_sum += bst_height(arr)
        expect += prob * Fraction(h_sum, denom)
    return expect


def alter_coeffs(sigma: Sequence[int], lo: Fraction, hi: Fraction) -> List[Fraction]:
    n = len(sigma)
    coeffs = [Fraction(0)] * (n + 1)
    for k in range(n + 1):
        tot = Fraction(0)
        for mu in itertools.combinations(range(n), k):
            tot += alter_expected_given_mu(sigma, mu, lo, hi)
        coeffs[k] = tot
    return coeffs


def eval_bernoulli_poly(coeffs: Sequence[Fraction], p: Fraction) -> Fraction:
    n = len(coeffs) - 1
    return sum(coeffs[k] * (p ** k) * ((1 - p) ** (n - k)) for k in range(n + 1))


def test_n123_minimality() -> None:
    for n in (1, 2, 3):
        id_s = tuple(range(1, n + 1))
        lo, hi = Fraction(1, 2), Fraction(n) + Fraction(1, 2)
        p_id = perm_coeffs(id_s)
        a_id = alter_coeffs(id_s, lo, hi)
        for sig in itertools.permutations(range(1, n + 1)):
            p_s = perm_coeffs(sig)
            a_s = alter_coeffs(sig, lo, hi)
            for p in (Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
                assert eval_bernoulli_poly(p_s, p) <= eval_bernoulli_poly(p_id, p)
                assert eval_bernoulli_poly(a_s, p) <= eval_bernoulli_poly(a_id, p)
    print("  [OK] Exact minimality for n=1,2,3 (all 9 permutations, perm_p & alter_p)")


def test_n4_exact_counterexample() -> None:
    id4 = (1, 2, 3, 4)
    star = (1, 4, 2, 3)

    # 1. Partial permutations
    pid = perm_coeffs(id4)
    pst = perm_coeffs(star)
    assert pid == [Fraction(4), Fraction(16), Fraction(22), Fraction(41, 3), Fraction(10, 3)]
    assert pst == [Fraction(4), Fraction(16), Fraction(45, 2), Fraction(14), Fraction(10, 3)]
    pdiff = [pst[k] - pid[k] for k in range(5)]
    assert pdiff == [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 3), Fraction(0)]

    # 2. Partial alterations [1/2, 9/2)
    lo, hi = Fraction(1, 2), Fraction(9, 2)
    aid = alter_coeffs(id4, lo, hi)
    ast = alter_coeffs(star, lo, hi)
    assert aid == [Fraction(4), Fraction(115, 8), Fraction(329, 16), Fraction(323, 24), Fraction(10, 3)]
    assert ast == [Fraction(4), Fraction(117, 8), Fraction(335, 16), Fraction(163, 12), Fraction(10, 3)]
    adiff = [ast[k] - aid[k] for k in range(5)]
    assert adiff == [Fraction(0), Fraction(1, 4), Fraction(3, 8), Fraction(1, 8), Fraction(0)]

    # 3. Parenthetical alteration variant [0, 5)
    aid0 = alter_coeffs(id4, Fraction(0), Fraction(5))
    ast0 = alter_coeffs(star, Fraction(0), Fraction(5))
    adiff0 = [ast0[k] - aid0[k] for k in range(5)]
    assert adiff0 == [Fraction(0), Fraction(0), Fraction(4, 25), Fraction(2, 25), Fraction(0)]

    # Check polynomial factorizations at 5 rational p values in (0, 1)
    for p in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 2), Fraction(9, 10), Fraction(99, 100)):
        assert eval_bernoulli_poly(pdiff, p) == p * p * (1 - p) * (3 - p) / 6 > 0
        assert eval_bernoulli_poly(adiff, p) == p * (1 - p) * (2 - p) / 8 > 0
        assert eval_bernoulli_poly(adiff0, p) == 2 * p * p * (1 - p) * (2 - p) / 25 > 0
    print("  [OK] Exact n=4 counterexample sigma*=(1,4,2,3) in all 3 models (all p in (0,1))")


def zigzag(n: int) -> List[int]:
    if n == 1:
        return [1]
    prev = zigzag(n - 1)
    return [1] + [n + 1 - x for x in prev]


def test_lemma1_zigzag_perm() -> None:
    for n in range(3, 21):
        zz = zigzag(n)
        assert bst_height(zz) == n
        # Check explicit formula
        for idx in range(n):
            pos = idx + 1
            if pos % 2 == 1:
                t = (pos - 1) // 2
                assert zz[idx] == t + 1
            else:
                t = pos // 2
                assert zz[idx] == n + 1 - t
        # Check g_id(m, d) and g_zz(m, d) for m = n - 1
        m = n - 1
        id_n = list(range(1, n + 1))
        for d in range(1, m + 1):
            a_id = list(id_n); a_id[0], a_id[d] = a_id[d], a_id[0]
            a_zz = list(zz); a_zz[0], a_zz[d] = a_zz[d], a_zz[0]
            gid = bst_height(a_id) - 1
            gzz = bst_height(a_zz) - 1
            want_id = max(1, m - 1) if d == 1 else (max(2, m - 2) if d == 2 else max(d - 1, m - d))
            if d == 1:
                want_zz = m
            elif d % 2 == 0:
                want_zz = m - (d // 2)
            else:
                t = (d + 1) // 2
                want_zz = max(2, m - t)
            assert gid == want_id, (m, d, gid, want_id)
            assert gzz == want_zz, (m, d, gzz, want_zz)
        # Check full swap sum difference == n - 3
        if n >= 4 and n <= 16:
            diff_sum = 0
            for i in range(n):
                for j in range(i + 1, n):
                    s1 = list(zz); s1[i], s1[j] = s1[j], s1[i]
                    s2 = list(id_n); s2[i], s2[j] = s2[j], s2[i]
                    diff_sum += bst_height(s1) - bst_height(s2)
            assert diff_sum == n - 3, (n, diff_sum)
    print("  [OK] Lemma 1: zigzag formula, g_id/g_zz (n=3..20), exact swap sum n-3 (n=4..16)")


def test_lemma2_zigzag_alter() -> None:
    for n in range(4, 15):
        id_n = list(range(1, n + 1))
        zz = zigzag(n)
        lo, hi = Fraction(1, 2), Fraction(n) + Fraction(1, 2)
        total = Fraction(0)
        for i in range(n):
            e_zz = alter_expected_given_mu(zz, (i,), lo, hi)
            e_id = alter_expected_given_mu(id_n, (i,), lo, hi)
            delta = e_zz - e_id
            if i < 2:
                assert delta == 0, (n, i, delta)
            else:
                assert delta == Fraction(1, 2 * n), (n, i, delta)
            total += delta
        assert total == Fraction(n - 2, 2 * n)
    print("  [OK] Lemma 2: exact Delta_n(i) = 0,0,1/(2n),...,1/(2n) & sum=(n-2)/(2n) (n=4..14)")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR05-063 Conj. 9.1...")
    test_n123_minimality()
    test_n4_exact_counterexample()
    test_lemma1_zigzag_perm()
    test_lemma2_zigzag_alter()
    print("PASS")


if __name__ == "__main__":
    main()
