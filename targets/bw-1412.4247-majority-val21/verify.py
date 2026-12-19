#!/usr/bin/env python3
"""Exact zero-float mechanical verifier for Mark Wildon's Conjecture 8.3
(arXiv:1412.4247v1, Section 8.2, conj:val21):
    For all integers k >= 1 and 0 <= a < k,
        V_1({2^a, 1^{2k - 2a - 1}}) = B(k - 1) + 1.

Verifies every lemma in PROOF.md using pure exact integer arithmetic (no floats).
"""

from functools import lru_cache
from math import comb


def v2(n: int) -> int:
    """2-adic valuation of nonzero integer n."""
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def popcount(n: int) -> int:
    assert n >= 0
    return n.bit_count()


@lru_cache(maxsize=None)
def W_drop0(M: tuple[int, ...], s: int) -> int:
    """Exact minimax question count W(M, s) dropping 0-weight components.
    M is a sorted tuple of positive integers with sum(M) >= 2*s + 1, s >= 0.
    """
    assert s >= 0
    if not M or M[-1] > s:
        return 0
    n = len(M)
    if n >= 3 and M[-2] + M[-3] > s:
        return 1
    best = 10**9
    seen = set()
    for i in range(n - 1, -1, -1):
        for j in range(i - 1, -1, -1):
            a, b = M[j], M[i]
            if (a, b) in seen:
                continue
            seen.add((a, b))
            rest = M[:j] + M[j + 1 : i] + M[i + 1 :]
            ms = tuple(sorted(rest + (a + b,)))
            w1 = W_drop0(ms, s)
            if 1 + w1 >= best:
                continue
            md = tuple(sorted(rest + ((b - a,) if b > a else ())))
            w2 = W_drop0(md, s - a)
            val = 1 + (w1 if w1 >= w2 else w2)
            if val < best:
                best = val
            if best <= 2:
                return best
    return best


@lru_cache(maxsize=None)
def W_keep0(M: tuple[int, ...], s: int) -> int:
    """Exact minimax question count W(M, s) keeping 0-weight components explicitly.
    M is a sorted tuple of non-negative integers with sum(M) >= 2*s + 1, s >= 0.
    """
    assert s >= 0
    if not M or M[-1] > s:
        return 0
    n = len(M)
    best = 10**9
    seen = set()
    for i in range(n):
        for j in range(i + 1, n):
            a, b = M[i], M[j]
            if (a, b) in seen:
                continue
            seen.add((a, b))
            rest = M[:i] + M[i + 1 : j] + M[j + 1 :]
            ms = tuple(sorted(rest + (a + b,)))
            md = tuple(sorted(rest + (b - a,)))
            w1 = W_keep0(ms, s)
            w2 = W_keep0(md, s - a)
            val = 1 + (w1 if w1 >= w2 else w2)
            if val < best:
                best = val
    return best


def D_e(e: int, M: tuple[int, ...], s: int) -> int:
    """Exact integer D_e(M, s) = [x^s] (1 + x)^{-e} prod_{c in M} (1 + x^c)."""
    assert e in (1, 2) and s >= 0
    # Compute P(x) = prod_{c in M} (1 + x^c) truncated at degree s
    poly = [0] * (s + 1)
    poly[0] = 1
    for c in M:
        if c == 0:
            for k in range(s + 1):
                poly[k] *= 2
        elif c <= s:
            for k in range(s, c - 1, -1):
                poly[k] += poly[k - c]
    if e == 1:
        # [x^s] (1+x)^{-1} poly(x) = sum_{k=0}^s (-1)^{s-k} poly[k]
        total = 0
        for k in range(s + 1):
            total += poly[k] if (s - k) % 2 == 0 else -poly[k]
        return total
    else:
        # [x^s] (1+x)^{-2} poly(x) = sum_{k=0}^s (-1)^{s-k} (s - k + 1) poly[k]
        total = 0
        for k in range(s + 1):
            coeff = s - k + 1
            total += coeff * poly[k] if (s - k) % 2 == 0 else -coeff * poly[k]
        return total


def poly_S(r: int, a: int) -> int:
    """Direct exact polynomial coefficient [x^r] (1 + x)^{2(r - a)} (1 + x^2)^a."""
    poly = [0] * (r + 1)
    poly[0] = 1
    for _ in range(2 * (r - a)):
        for k in range(r, 0, -1):
            poly[k] += poly[k - 1]
    for _ in range(a):
        for k in range(r, 1, -1):
            poly[k] += poly[k - 2]
    return poly[r]


def sum_S(r: int, a: int) -> int:
    """Exact binomial sum sum_{j=0}^a (-2)^j C(a, j) C(2(r-j), r-j)."""
    total = 0
    for j in range(a + 1):
        term = ((-2) ** j) * comb(a, j) * comb(2 * (r - j), r - j)
        total += term
    return total


def all_partitions(total: int, max_val: int | None = None):
    """Yield all sorted tuples of positive integers summing to total."""
    if total == 0:
        yield ()
        return
    if max_val is None:
        max_val = total
    for x in range(min(total, max_val), 0, -1):
        for rest in all_partitions(total - x, x):
            yield rest + (x,)


def add_elem(R: tuple[int, ...], x: int) -> tuple[int, ...]:
    return tuple(sorted(R + (x,)))


def main() -> None:
    # ------------------------------------------------------------------
    # Check 1: Lemma 0 (0-weight invariance: W_keep0(M+{0}, s) == W_keep0(M, s) == W_drop0(M, s))
    # ------------------------------------------------------------------
    c1 = 0
    for total in range(1, 13):
        for M in all_partitions(total):
            for s in range(0, (total - 1) // 2 + 1):
                w_d = W_drop0(M, s)
                w_k = W_keep0(M, s)
                w_k0 = W_keep0((0,) + M, s)
                assert w_d == w_k == w_k0, f"Lemma 0 mismatch at {M}, s={s}: {w_d}, {w_k}, {w_k0}"
                c1 += 1
    print(f"[CHECK 1] Lemma 0 (0-weight invariance, sum<=12): {c1} states verified")

    # ------------------------------------------------------------------
    # Check 2: Lemma 1 (D_1, D_2 transition, terminal divisibility, lower bound)
    # ------------------------------------------------------------------
    c2_trans = 0
    c2_term = 0
    c2_lb = 0
    for e in (1, 2):
        for total in range(e, 15, 2):
            s = (total - e) // 2
            for M_pos in all_partitions(total):
                # Test with 0, 1, or 2 zero-weight components explicitly included
                for z in (0, 1, 2):
                    if total > 11 and z > 0:
                        continue
                    M = (0,) * z + M_pos
                    d = D_e(e, M, s)
                    w = W_drop0(M_pos, s)
                    # Lower bound check
                    if d != 0:
                        assert w >= len(M) - v2(d) - e, f"Lemma 1 LB failed: e={e} M={M} s={s} w={w} d={d}"
                    c2_lb += 1

                    if M[-1] > s:
                        # Terminal divisibility + exact derivative formula check
                        if d != 0:
                            assert v2(d) >= len(M) - e, f"Terminal div failed: e={e} M={M} s={s} d={d}"
                        # Check explicit algebraic formula at terminal position
                        R = M[:-1]  # remove largest element c* >= s + 1
                        p_neg1 = 1
                        for c in R:
                            p_neg1 *= 1 + (-1 if c % 2 else 1)
                        if e == 1:
                            expected = p_neg1 if s % 2 == 0 else -p_neg1
                        else:
                            # P'(-1) = sum_j c_j (-1)^{c_j - 1} prod_{i != j} (1 + (-1)^{c_i})
                            p_prime_neg1 = 0
                            for j, cj in enumerate(R):
                                prod_other = 1
                                for i, ci in enumerate(R):
                                    if i != j:
                                        prod_other *= 1 + (-1 if ci % 2 else 1)
                                sign_cj = -1 if cj % 2 == 0 else 1  # (-1)^{cj - 1}
                                p_prime_neg1 += cj * sign_cj * prod_other
                            inner = (s + 1) * p_neg1 + p_prime_neg1
                            expected = inner if s % 2 == 0 else -inner
                        assert d == expected, f"Terminal formula mismatch: e={e} M={M} s={s} d={d} exp={expected}"
                        c2_term += 1
                    elif total <= 12:
                        # Transition identity check on every pair (a, b) in M
                        n = len(M)
                        seen = set()
                        for i in range(n):
                            for j in range(i + 1, n):
                                a, b = M[i], M[j]
                                if (a, b) in seen:
                                    continue
                                seen.add((a, b))
                                rest = M[:i] + M[i + 1 : j] + M[j + 1 :]
                                ms = tuple(sorted(rest + (a + b,)))
                                md = tuple(sorted(rest + (b - a,)))
                                assert d == D_e(e, ms, s) + D_e(e, md, s - a), (
                                    f"Transition failed: e={e} M={M} s={s} pair={(a,b)}"
                                )
                                c2_trans += 1
    print(
        f"[CHECK 2] Lemma 1 (D_1/D_2): {c2_trans} transitions, {c2_term} terminal formulas, {c2_lb} lower bounds verified"
    )

    # ------------------------------------------------------------------
    # Check 3: Lemma 2 (Kummer / Legendre valuation of S(r, a))
    # ------------------------------------------------------------------
    c3_poly = 0
    c3_val = 0
    for r in range(0, 121):
        for a in range(0, r + 1):
            val = sum_S(r, a)
            if r <= 40:
                p_val = poly_S(r, a)
                assert val == p_val, f"S({r},{a}) poly vs sum mismatch"
                M1 = (1,) * (2 * r - 2 * a + 1) + (2,) * a
                M2 = (1,) * (2 * r - 2 * a + 2) + (2,) * a
                assert D_e(1, M1, r) == val, f"D_1 != S at r={r}, a={a}"
                assert D_e(2, M2, r) == val, f"D_2 != S at r={r}, a={a}"
                c3_poly += 1
            if (r % 2 == 0) or (a % 2 == 0):
                br = popcount(r)
                assert v2(val) == br, f"v2(S({r},{a})) = {v2(val)} != B({r}) = {br}"
                # Check term-by-term domination: v2(T_0) = B(r), v2(T_j) >= B(r) + 1 for j >= 1
                assert v2(comb(2 * r, r)) == br
                for j in range(1, a + 1):
                    tj = ((-2) ** j) * comb(a, j) * comb(2 * (r - j), r - j)
                    assert v2(tj) >= br + 1, f"Term j={j} not strictly higher at r={r}, a={a}"
                c3_val += 1
    print(f"[CHECK 3] Lemma 2 (Kummer): {c3_poly} polynomial/D_e identities (r<=40), {c3_val} exact valuations (r<=120) verified")

    # ------------------------------------------------------------------
    # Check 4: Lemma 3 (Two-Sided Unit Monotonicity I_+ and I_-, including 0-weights)
    # ------------------------------------------------------------------
    c4_plus = 0
    c4_minus = 0
    c4_zero = 0
    for total_minus in range(2, 16):
        # total_minus = ||R|| + c >= 2*s + 2
        for sr in range(0, total_minus + 1):
            c = total_minus - sr
            for R in all_partitions(sr):
                for s in range(0, (total_minus - 2) // 2 + 1):
                    # Positive-weight check (equivalent to 0-weights by Lemma 0)
                    M_base = add_elem(R, c) if c > 0 else R
                    M_plus = add_elem(R, c + 1)
                    w_base = W_drop0(M_base, s)
                    w_plus = W_drop0(M_plus, s + 1)
                    assert w_plus >= w_base, f"I_+ failed: R={R} c={c} s={s}: {w_plus} < {w_base}"
                    c4_plus += 1
                    if c >= 1:
                        M_minus = add_elem(R, c - 1) if c - 1 > 0 else R
                        w_minus = W_drop0(M_minus, s)
                        assert w_minus >= w_base, f"I_- failed: R={R} c={c} s={s}: {w_minus} < {w_base}"
                        c4_minus += 1
                    # Direct W_keep0 check with an explicit 0 in R for small sums
                    if total_minus <= 9:
                        R0 = (0,) + R
                        wb0 = W_keep0(add_elem(R0, c), s)
                        wp0 = W_keep0(add_elem(R0, c + 1), s + 1)
                        assert wp0 >= wb0, f"I_+ keep0 failed: R0={R0} c={c} s={s}"
                        if c >= 1:
                            wm0 = W_keep0(add_elem(R0, c - 1), s)
                            assert wm0 >= wb0, f"I_- keep0 failed: R0={R0} c={c} s={s}"
                        c4_zero += 1
    print(
        f"[CHECK 4] Lemma 3 (Unit Monotonicity, ||R||+c<=15): {c4_plus} I_+, {c4_minus} I_-, "
        f"and {c4_zero} explicit keep0 cases verified"
    )

    # ------------------------------------------------------------------
    # Check 5: Lemma 4 (2-Halving Upper Bound Sublemma 4a, including 0-weights)
    # ------------------------------------------------------------------
    c5 = 0
    for total in range(1, 11):
        for sr in range(0, total + 1):
            t = total - sr
            for R in all_partitions(sr):
                R2 = tuple(2 * x for x in R)
                for s in range(0, (total - 1) // 2 + 1):
                    w_small = W_drop0(add_elem(R, t) if t > 0 else R, s)
                    for sigma in (-1, 1):
                        if 2 * t + sigma < 0:
                            continue
                        s_big = 2 * s + (sigma + 1) // 2
                        M_big = add_elem(R2, 2 * t + sigma) if 2 * t + sigma > 0 else R2
                        w_big = W_drop0(M_big, s_big)
                        assert w_big <= w_small, (
                            f"Sublemma 4a failed: R={R} t={t} s={s} sigma={sigma}: {w_big} > {w_small}"
                        )
                        c5 += 1
    print(f"[CHECK 5] Lemma 4 (2-Halving Sublemma 4a, ||R||+t<=10): {c5} cases verified")

    # ------------------------------------------------------------------
    # Check 6: Main Theorem (Wildon Conjecture 8.3 exact DP for all 1 <= k <= 12, 0 <= a < k)
    # ------------------------------------------------------------------
    c6 = 0
    c6_odd_odd = 0
    for k in range(1, 13):
        r = k - 1
        br = popcount(r)
        for a in range(0, k):
            M = (1,) * (2 * r - 2 * a + 1) + (2,) * a
            w = W_drop0(M, r)
            v1 = len(M) - w
            expected_w = 2 * r - a - br
            expected_v1 = br + 1
            assert w == expected_w and v1 == expected_v1, (
                f"Conj 8.3 failed at k={k}, a={a}: W={w} (exp {expected_w}), V_1={v1} (exp {expected_v1})"
            )
            if r % 2 == 1 and a % 2 == 1:
                # Verify the exact proof chain: expected_w == |M1| - v2(D2(M1, r0)) - 2 <= W(M1, r0) <= W(M, r) == expected_w
                r0 = r - 1
                a0 = a - 1
                M1 = (1,) * (2 * r0 - 2 * a0 + 2) + (2,) * a0
                d2 = D_e(2, M1, r0)
                lb = len(M1) - v2(d2) - 2
                w1 = W_drop0(M1, r0)
                assert lb == expected_w <= w1 <= w == expected_w, (
                    f"Proof chain mismatch at r={r}, a={a}: lb={lb}, w1={w1}, w={w}"
                )
                c6_odd_odd += 1
            c6 += 1
    print(
        f"[CHECK 6] Conjecture 8.3 exact DP (1<=k<=12, 0<=a<k): {c6} pairs verified "
        f"(including {c6_odd_odd} odd-odd proof chains, up to k=12 / sum=23)"
    )
    print("PASS")


if __name__ == "__main__":
    main()
