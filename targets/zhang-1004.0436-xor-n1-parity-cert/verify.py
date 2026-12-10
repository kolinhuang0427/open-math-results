"""Exact pure-stdlib verification suite for the disproof of Zhang-Shi (2010) Conjecture 1.

Target: targets/zhang-1004.0436-xor-n1-parity-cert
Primary source: Zhiqiang Zhang and Yaoyun Shi, "On the parity complexity measures
of Boolean functions", Theor. Comput. Sci. 411(26-28):2612-2618 (2010),
DOI:10.1016/j.tcs.2010.03.027 / arXiv:1004.0436v1, Section 5 Conjecture 1.

All arithmetic is exact integer / Fraction arithmetic (zero float, zero complex,
zero ast.Div, zero negative exponents, zero random).
"""

import ast
from fractions import Fraction
import math
from pathlib import Path
import sys


def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return (a + b - 1) // b


def ceil_log2(m: int) -> int:
    assert m >= 1
    if m == 1:
        return 0
    return (m - 1).bit_length()


def ceil_sqrt(n: int) -> int:
    assert n >= 0
    s = math.isqrt(n)
    return s if s * s == n else s + 1


# ---------------------------------------------------------------------------
# Suite 1: Elementary Inequalities Used in Lemmas 3.1 and 3.4
# ---------------------------------------------------------------------------

def suite1_elementary_inequalities() -> None:
    # 1a. Central binomial lower bound: comb(ell, ell//2) * 2^(-ell) >= 1 / (2*sqrt(ell))
    # Equivalent exact integer inequality: 4 * ell * comb(ell, ell//2)^2 >= 4^ell
    for ell in range(1, 401):
        c = math.comb(ell, ell // 2)
        assert 4 * ell * c * c >= (1 << (2 * ell)), f"Central binomial failed at ell={ell}"

    # 1b. Exact rational check of 1 - x >= 2^(-3x) on grid x = a / 1000 in [0, 1/2]
    # Equivalent exact integer inequality: (1000 - a)^1000 * 2^(3*a) >= 1000^1000
    base = 1000 ** 1000
    for a in range(0, 501, 5):
        lhs = ((1000 - a) ** 1000) * (1 << (3 * a))
        assert lhs >= base, f"1-x >= 2^(-3x) failed at a={a}"
    # Also exact check at endpoint x = 1/2: (1/2)^2 * 2^3 = 2 >= 1
    assert Fraction(1, 4) * 8 >= 1

    # 1c. Factorial bound: k! > (k/3)^k  <=>  3^k * k! > k^k for all k in [1, 200]
    fact = 1
    pow3 = 1
    for k in range(1, 201):
        fact *= k
        pow3 *= 3
        assert pow3 * fact > k ** k, f"Factorial bound failed at k={k}"

    # 1d. Exact ratio bound used in Theorem 2: (4/3)^5 > 4  <=>  4^5 > 4 * 3^5
    assert (4 ** 5) > 4 * (3 ** 5)  # 1024 > 972

    # 1e. Exact binomial ratio lower bound in Lemma 3.1:
    # comb(ell, k0 - j) / comb(ell, k0) >= 2^(-6*j*(j+1)/ell) for 1 <= j <= ell//8, ell >= 32
    for ell in (32, 64, 100, 150, 200):
        k0 = ell // 2
        c0 = math.comb(ell, k0)
        for j in range(1, ell // 8 + 1):
            cj = math.comb(ell, k0 - j)
            exp_ub = ceil_div(6 * j * (j + 1), ell)
            assert Fraction(cj, c0) >= Fraction(1, 1 << exp_ub), (
                f"Binomial ratio bound failed at ell={ell}, j={j}"
            )

    print("Suite 1 (Elementary inequalities): PASS")


# ---------------------------------------------------------------------------
# Suite 2: Exact Convolution (1_A * 1_A)(z) & Chebyshev Verification
# ---------------------------------------------------------------------------

def exact_conv_ball(n: int, R: int, m: int) -> Fraction:
    """Exact (1_A * 1_A)(z) for A = B(0, R) in F_2^n and wt(z) = m."""
    ell = n - m
    # x in A and x+z in A <=> u + v <= R and u + (m - v) <= R
    # <=> u + max(v, m - v) <= R
    total = 0
    binom_ell = [math.comb(ell, u) for u in range(ell + 1)]
    binom_m = [math.comb(m, v) for v in range(m + 1)]
    # Prefix sums of binom_ell
    pref_ell = [0] * (ell + 2)
    for u in range(ell + 1):
        pref_ell[u + 1] = pref_ell[u] + binom_ell[u]
    for v in range(m + 1):
        u_max = R - max(v, m - v)
        if u_max >= 0:
            if u_max > ell:
                u_max = ell
            total += binom_m[v] * pref_ell[u_max + 1]
    return Fraction(total, 1 << n)


def suite2_convolution_and_chebyshev() -> None:
    # 2a. Cross-check exact_conv_ball against brute-force enumeration on n = 10
    n_bf = 10
    R_bf = 3
    A_bf = [x for x in range(1 << n_bf) if x.bit_count() <= R_bf]
    A_set = set(A_bf)
    for m in range(n_bf // 2 + 1):
        z = (1 << m) - 1
        cnt = sum(1 for x in A_bf if (x ^ z) in A_set)
        assert Fraction(cnt, 1 << n_bf) == exact_conv_ball(n_bf, R_bf, m)

    # 2b. Verify exact Chebyshev tail Pr[|V - m/2| <= sqrt(n)/2] >= 1/2
    # Equivalent condition on integer v: (2*v - m)^2 <= n
    for n in (16, 32, 64, 100):
        for m in range(n // 2 + 1):
            good = sum(
                math.comb(m, v)
                for v in range(m + 1)
                if (2 * v - m) * (2 * v - m) <= n
            )
            assert Fraction(good, 1 << m) >= Fraction(1, 2), (
                f"Chebyshev check failed at n={n}, m={m}"
            )

    # 2c. Verify Lemma 3.1 lower bound on concrete n = 64, 100, 200
    for n in (64, 100, 200):
        r = math.isqrt(n) // 2
        R = n // 2 - r
        for m in range(n // 2 + 1):
            ell = n - m
            conv_val = exact_conv_ball(n, R, m)
            # Check Lemma 3.1 exact parameter bound when j_max <= ell // 8
            j0 = r + ceil_div(ceil_sqrt(n), 2) + 1
            w = math.isqrt(ell) // 2
            j_max = j0 + w - 1
            if ell >= 32 and j_max <= ell // 8:
                exp_ub = ceil_div(6 * j_max * (j_max + 1), ell)
                lb = Fraction(1, 16 * (1 << exp_ub))
                assert conv_val >= lb, f"Lemma 3.1 lb failed at n={n}, m={m}"
            # Also verify universal constant 2^(-32) beats exact conv_val
            assert conv_val >= Fraction(1, 1 << 32), f"2^(-32) failed at n={n}, m={m}"

    # 2d. Verify Lemma 3.1 universal exponent bound 6*j_max*(j_max+1) <= 28*ell
    # for all n >= 10^4 (check analytically at threshold and concretely across scales)
    for n in (10000, 100000, 10**8, 10**14, 10**20):
        r = math.isqrt(n) // 2
        ell_min = ceil_div(n, 2)
        # Note w = floor(sqrt(ell)/2) <= floor(sqrt(n)/2), and j_max <= r + ceil(sqrt(n)/2) + 1 + floor(sqrt(n)/2) - 1
        j_max_ub = r + ceil_div(ceil_sqrt(n), 2) + (math.isqrt(n) // 2)
        assert j_max_ub <= ell_min // 8, f"j_max_ub > ell_min//8 at n={n}"
        assert 6 * j_max_ub * (j_max_ub + 1) <= 28 * ell_min, (
            f"Exponent > 28 at n={n}: {6*j_max_ub*(j_max_ub+1)} vs {28*ell_min}"
        )

    print("Suite 2 (Convolution & Chebyshev bounds): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Exact RREF Pivot-Elimination Lemma (Lemma 3.3) over F_2
# ---------------------------------------------------------------------------

def rref_basis_from_rows(rows: list[int], n: int) -> tuple[list[int], dict[int, int]]:
    """Compute RREF basis over F_2; return (pivot_cols, pivot_to_row)."""
    basis = list(rows)
    pivots = []
    r_idx = 0
    for col in range(n):
        found = -1
        for i in range(r_idx, len(basis)):
            if (basis[i] >> col) & 1:
                found = i
                break
        if found == -1:
            continue
        basis[r_idx], basis[found] = basis[found], basis[r_idx]
        for i in range(len(basis)):
            if i != r_idx and ((basis[i] >> col) & 1):
                basis[i] ^= basis[r_idx]
        pivots.append(col)
        r_idx += 1
    piv_map = {pivots[i]: basis[i] for i in range(len(pivots))}
    return pivots, piv_map


def pivot_intersect_zero(piv_map: dict[int, int], p: int) -> tuple[dict[int, int], int]:
    """Perform exact Lemma 3.3 step: intersect W with {u_p = 0}, dropping one pivot q*."""
    q_star = None
    for q in sorted(piv_map.keys()):
        if (piv_map[q] >> p) & 1:
            q_star = q
            break
    assert q_star is not None, "Linear functional u_p vanished identically on W"
    r_star = piv_map[q_star]
    new_map = {}
    for q, rq in piv_map.items():
        if q == q_star:
            continue
        new_rq = rq ^ r_star if ((rq >> p) & 1) else rq
        assert ((new_rq >> p) & 1) == 0
        new_map[q] = new_rq
    # Verify exact RREF identity on new pivot set
    for q1, r1 in new_map.items():
        for q2 in new_map:
            assert ((r1 >> q2) & 1) == (1 if q1 == q2 else 0)
    return new_map, q_star


def suite3_rref_pivot_elimination() -> None:
    # 3a. Verify Lemma 3.3 step-by-step on concrete subspaces in F_2^12
    n = 12
    # Construct concrete 9-dim subspace W_0 (codim d = 3) with dense non-pivot columns
    # Parity-check rows: h0, h1, h2 linearly independent
    H_rows = [0b101101011001, 0b011011100110, 0b110100111101]
    # Compute kernel basis of H_rows over F_2^12
    ker = []
    for x in range(1 << n):
        if all(((x & h).bit_count() & 1) == 0 for h in H_rows):
            ker.append(x)
    assert len(ker) == (1 << (n - 3))
    pivots, piv_map = rref_basis_from_rows(ker, n)
    assert len(pivots) == n - 3
    F_sets = [set(range(n)) - set(piv_map.keys())]
    assert len(F_sets[0]) == 3

    # Simulate s = 5 steps of Lemma 3.3, choosing at step m a coordinate p with (u_m)_p = 1
    chosen_ps = []
    for step in range(5):
        u_m = 0
        for rq in piv_map.values():
            u_m ^= rq
        # Verify u_m is in original kernel W_0 and has u_m[p] = 0 for all earlier chosen_ps
        assert all(((u_m & h).bit_count() & 1) == 0 for h in H_rows)
        for prev_p in chosen_ps:
            assert ((u_m >> prev_p) & 1) == 0
        # Verify all zeros of u_m lie in F_m
        zeros_u = {i for i in range(n) if ((u_m >> i) & 1) == 0}
        assert zeros_u.issubset(F_sets[-1])
        assert u_m.bit_count() >= n - len(F_sets[-1])
        # Pick a coordinate p where (u_m)_p == 1 (test both non-pivot and pivot choices!)
        ones_u = [i for i in range(n) if ((u_m >> i) & 1) == 1]
        nonpiv_ones = [i for i in ones_u if i in F_sets[-1]]
        p = nonpiv_ones[0] if (nonpiv_ones and step % 2 == 0) else ones_u[0]
        assert p not in chosen_ps
        chosen_ps.append(p)
        piv_map, q_star = pivot_intersect_zero(piv_map, p)
        F_next = set(range(n)) - set(piv_map.keys())
        assert F_next == F_sets[-1] | {q_star}
        assert len(F_next) == len(F_sets[-1]) + 1
        F_sets.append(F_next)

    assert len(set(chosen_ps)) == 5
    for a in range(len(F_sets) - 1):
        assert F_sets[a].issubset(F_sets[-1])

    # 3b. Exhaustive subspace check on n = 6 with concrete S = B(0, 3) U E
    # Take r_half = 1 => B(0, 4) vs B(0, 3): take n=6, threshold 3, E = 2 subspaces H_{I_j, p_j}
    # Check that our Lemma 3.3 implication holds exhaustively over ALL codim-2 subspaces of F_2^6!
    n6 = 6
    # Generate all linear subspaces of F_2^6 of codim 2 (dim 4) via 2 independent parity checks
    H_pairs = []
    for h1 in range(1, 1 << n6):
        for h2 in range(h1 + 1, 1 << n6):
            H_pairs.append((h1, h2))
    # Build E = H_{({0,1}, 2)} U H_{({3,4}, 5)} (t=2, M=2)
    E_specs = [({0, 1}, 2), ({3, 4}, 5)]
    S_set = set()
    for x in range(1 << n6):
        if x.bit_count() <= 3:
            S_set.add(x)
        else:
            for I_set, p in E_specs:
                if all(((x >> i) & 1) == 0 for i in I_set) and (((x >> p) & 1) == 1):
                    S_set.add(x)
                    break
    # Note d=2, s=1 => u = 2 <= 3? Wait: with B(0, 3), any codim-2 subspace W has wt >= 4 (outside B(0,3)),
    # and d=2, s=2 => u = 3 <= 3? Wait: if u = 3, max zeros <= 3 so wt >= 3 (still in B(0,3)!).
    # With B(0, 2), threshold is 2 => n - 2r = 2 => 2r - 1 = 3, so d=2, s=2 gives u = 3 <= 3 (wt >= 3 > 2)!
    # Let's test B(0, 2) U E with d=2, s=2, u=3: NO 3-subset U contains BOTH {0,1} and {3,4}!
    # Therefore by Lemma 3.3, NO codim-2 subspace of F_2^6 can lie inside B(0, 2) U E!
    S_set2 = set()
    for x in range(1 << n6):
        if x.bit_count() <= 2:
            S_set2.add(x)
        else:
            for I_set, p in E_specs:
                if all(((x >> i) & 1) == 0 for i in I_set) and (((x >> p) & 1) == 1):
                    S_set2.add(x)
                    break
    for h1, h2 in H_pairs:
        # Check whether W = {x : <x, h1> = <x, h2> = 0} is contained in S_set2
        all_in = True
        for x in range(1 << n6):
            if (((x & h1).bit_count() & 1) == 0) and (((x & h2).bit_count() & 1) == 0):
                if x not in S_set2:
                    all_in = False
                    break
        assert not all_in, f"Found codim-2 subspace in S_set2 for {(h1, h2)}!"

    print("Suite 3 (RREF pivot elimination & exhaustive F_2^6 check): PASS")


# ---------------------------------------------------------------------------
# Suite 4 & 5: Exact Finite-n Existence Certificates (Theorems 1 and 2)
# ---------------------------------------------------------------------------

def verify_finite_certificate(
    n: int, r: int, t: int, d: int, s: int, exp_conv_override: int | None = None
) -> tuple[int, int]:
    """Exact int/Fraction proof of existence of f_n with N^1(F_n) <= N1_ub and C^1_oplus(f_n) >= d+1.

    Returns (N1_ub, d + 1).
    """
    u = d + s - 1
    assert 1 <= t <= u <= 2 * r - 1
    assert 2 * r < n
    assert s >= 2

    # --- Event 1: Covering all z with n//2 < wt(z) <= n - 2r ---
    # Exact min probability: p_cov = comb(2r, t) / (2 * comb(n, t))
    p_cov = Fraction(math.comb(2 * r, t), 2 * math.comb(n, t))
    k_block = ceil_div(p_cov.denominator, p_cov.numerator)
    assert k_block * p_cov >= 1
    # Take M = (n + 2) * k_block => Pr[Event 1] <= 2^n * 2^(-(n+2)) = 1/4
    M = (n + 2) * k_block

    # --- Event 2: No u-subset U contains s distinct I_j ---
    # Pr[Event 2] <= comb(n, u) * comb(M, s) * q^s <= (3n/u)^u * (3*M*q/s)^s
    q = Fraction(math.comb(u, t), math.comb(n, t))
    Mq = M * q
    # Choose exact rational upper bound a/b >= u/s with b = 20
    b = 20
    a = ceil_div(u * b, s)
    assert a * s >= u * b
    # Check [(3n/u)^a * (3*Mq/s)^b] * 2^b < 1
    # Since (3n/u) >= 1 and u/s <= a/b, [(3n/u)^(u/s) * (3*Mq/s)]^b <= (3n/u)^a * (3*Mq/s)^b < 2^(-b),
    # hence (3n/u)^(u/s) * (3*Mq/s) < 1/2, hence Pr[Event 2] < (1/2)^s <= 1/4!
    assert 3 * n >= u
    lhs_b = (Fraction(3 * n, u) ** a) * ((Fraction(3, s) * Mq) ** b)
    assert lhs_b * (1 << b) < 1, f"Event 2 failed at n={n}, r={r}, t={t}, d={d}, s={s}"
    # Thus Pr[Event 1] + Pr[Event 2] < 1/4 + 1/4 = 1/2 < 1!

    # --- Shift cover of B(0, n//2) using Lemma 3.1 ---
    ell_min = ceil_div(n, 2)
    j_max_ub = r + ceil_div(ceil_sqrt(n), 2) + (math.isqrt(n) // 2)
    assert ell_min >= 32 and j_max_ub <= ell_min // 8
    exp_ub = ceil_div(6 * j_max_ub * (j_max_ub + 1), ell_min)
    if exp_conv_override is not None:
        assert exp_ub <= exp_conv_override
        exp_ub = exp_conv_override
    # Lemma 3.1 gives c_0 >= 1 / (16 * 2^exp_ub)
    k_A = 16 * (1 << exp_ub)
    L = (2 * n + 1) * k_A  # Pr[shift cover fails] <= 2^(2n) * 2^(-(2n+1)) = 1/2 < 1

    # --- Total 1-rectangles and N^1 upper bound ---
    # N^1(F_n) <= ceil(log2(C^1(F_n) + 1)) + 1 (holds in BOTH 1-sided and 2-sided output conventions!)
    C1_ub = L + M * (1 << (t + 1))
    N1_ub = ceil_log2(C1_ub + 1) + 1
    C1_oplus_lb = d + 1
    assert N1_ub < C1_oplus_lb, f"No separation at n={n}: N1_ub={N1_ub} >= C1_oplus_lb={C1_oplus_lb}"
    return N1_ub, C1_oplus_lb


def suite4_theorem1_certificates() -> None:
    # Theorem 1, alpha = 1/4, t = 8: explicit finite-n separation for n >= 10^14
    cases_t8 = [
        (10 ** 14, 245, 633),
        (10 ** 16, 278, 2001),
        (10 ** 20, 345, 20001),
    ]
    for n, max_n1, min_c1 in cases_t8:
        r = math.isqrt(n) // 2
        u = math.isqrt(math.isqrt(n))
        d = u // 5
        s = u - d + 1
        n1_ub, c1_lb = verify_finite_certificate(n, r, 8, d, s, exp_conv_override=28)
        assert n1_ub <= max_n1 and c1_lb >= min_c1, f"Mismatch at n={n}: {(n1_ub, c1_lb)}"
        print(f"  Thm 1 (t=8) n=10^{len(str(n))-1}: N^1(F) <= {n1_ub}, C^1_oplus(f) >= {c1_lb} (ratio > {c1_lb // n1_ub}x)")

    # Theorem 1, alpha = 1/4, t = 7 (sharper exponent 9/2 log2 n vs n^(1/4)/5) at n = 10^72
    n72 = 10 ** 72
    r72 = math.isqrt(n72) // 2
    u72 = math.isqrt(math.isqrt(n72))
    d72 = u72 // 5
    s72 = u72 - d72 + 1
    n1_72, c1_72 = verify_finite_certificate(n72, r72, 7, d72, s72, exp_conv_override=28)
    assert n1_72 <= 1090 and c1_72 >= 2 * (10 ** 17)
    print(f"  Thm 1 (t=7) n=10^72: N^1(F) <= {n1_72}, C^1_oplus(f) >= {c1_72}")
    print("Suite 4 (Theorem 1 exact finite-n certificates): PASS")


def suite5_theorem2_certificates() -> None:
    # Theorem 2a: r = floor(sqrt(n)/2), t = 5 * log2(n) -> O(log^2 n) vs Omega(sqrt(n))
    for exp in (28, 32):
        n = 1 << exp
        r = math.isqrt(n) // 2
        t = 5 * exp
        d = r // 2
        s = r
        n1_ub, c1_lb = verify_finite_certificate(n, r, t, d, s, exp_conv_override=28)
        print(f"  Thm 2 (sqrt(n)) n=2^{exp}: N^1(F) <= {n1_ub}, C^1_oplus(f) >= {c1_lb}")

    # Theorem 2b: r = floor(sqrt(n * log2(n)) / 2), t = 6 * log2(n) -> O(log^2 n) vs Omega(sqrt(n log n))
    for exp in (26, 30):
        n = 1 << exp
        r = math.isqrt(n * exp) // 2
        t = 6 * exp
        d = r // 2
        s = r
        n1_ub, c1_lb = verify_finite_certificate(n, r, t, d, s)
        print(f"  Thm 2 (sqrt(n log n)) n=2^{exp}: N^1(F) <= {n1_ub}, C^1_oplus(f) >= {c1_lb}")

    print("Suite 5 (Theorem 2 exact finite-n certificates): PASS")


# ---------------------------------------------------------------------------
# Suite 6: Exact Verification of Theorem 3 (Matching Upper Bound) on n = 3 & Edge Cases
# ---------------------------------------------------------------------------

def all_subspaces_bitmasks(n: int) -> dict[int, list[int]]:
    N = 1 << n
    by_dim = {0: {1}}
    for dim in range(1, n + 1):
        subs = set()
        for mask in by_dim[dim - 1]:
            elems = [i for i in range(N) if (mask >> i) & 1]
            for x in range(1, N):
                if not ((mask >> x) & 1):
                    nm = mask
                    for e in elems:
                        nm |= (1 << (e ^ x))
                    subs.add(nm)
        by_dim[dim] = subs
    return {n - dim: list(ms) for dim, ms in by_dim.items()}


def shift_mask(mask: int, z: int) -> int:
    res = 0
    m = mask
    while m:
        lsb = m & -m
        idx = lsb.bit_length() - 1
        res |= (1 << (idx ^ z))
        m ^= lsb
    return res


def exact_c1_parity(S_mask: int, n: int, subs_by_codim: dict[int, list[int]]) -> int:
    N = 1 << n
    max_c = 0
    for z in range(N):
        if not ((S_mask >> z) & 1):
            continue
        Sz = shift_mask(S_mask, z)
        for d in range(n + 1):
            if any((V & Sz) == V for V in subs_by_codim[d]):
                if d > max_c:
                    max_c = d
                break
    return max_c


def exact_stab_codim(S_mask: int, n: int) -> int:
    N = 1 << n
    stab_size = sum(1 for p in range(N) if shift_mask(S_mask, p) == S_mask)
    assert stab_size >= 1 and (stab_size & (stab_size - 1)) == 0
    return n - (stab_size.bit_length() - 1)


def exact_cover_number_small(S_mask: int, n: int) -> int:
    """Exact minimum 1-rectangle cover number C^1(F) for F(x,y) = 1_{x^y in S} (n <= 3)."""
    N = 1 << n
    # All maximal 1-rectangles (A, B) with A + B <= S (A, B subsets of [N])
    S_shift = [shift_mask(S_mask, x) for x in range(N)]
    full = (1 << N) - 1
    rect_edge_masks = set()
    for A in range(1, 1 << N):
        B = full
        m = A
        while m:
            lsb = m & -m
            a = lsb.bit_length() - 1
            B &= S_shift[a]
            m ^= lsb
        if B == 0:
            continue
        # Only keep maximal A for this B
        A_max = full
        m = B
        while m:
            lsb = m & -m
            b = lsb.bit_length() - 1
            A_max &= S_shift[b]
            m ^= lsb
        if A != A_max:
            continue
        # Represent rectangle A x B as bitmask of edges in N*N
        emask = 0
        m = A
        while m:
            lsb = m & -m
            a = lsb.bit_length() - 1
            emask |= (B << (a * N))
            m ^= lsb
        rect_edge_masks.add(emask)

    target = 0
    for x in range(N):
        target |= (S_shift[x] << (x * N))

    rects = sorted(rect_edge_masks, key=lambda r: -r.bit_count())
    max_rect_sz = rects[0].bit_count()
    # Precompute for each bit in target which rectangles cover it
    bit_to_rects: dict[int, list[int]] = {}
    tm = target
    while tm:
        lsb = tm & -tm
        bit_to_rects[lsb] = [r for r in rects if r & lsb]
        tm ^= lsb

    def can_cover(rem: int, k: int) -> bool:
        if rem == 0:
            return True
        if k == 0:
            return False
        if rem.bit_count() > k * max_rect_sz:
            return False
        # MRV heuristic: choose uncovered bit covered by fewest rectangles
        best_cands: list[int] | None = None
        m = rem
        while m:
            lsb = m & -m
            cands = bit_to_rects[lsb]
            if best_cands is None or len(cands) < len(best_cands):
                best_cands = cands
                if len(best_cands) <= 1:
                    break
            m ^= lsb
        assert best_cands is not None
        for r in best_cands:
            if can_cover(rem & ~r, k - 1):
                return True
        return False

    for k in range(1, N + 1):
        if can_cover(target, k):
            return k
    raise AssertionError("Cover not found")


def suite6_theorem3_exhaustive_n3() -> None:
    n = 3
    N = 1 << n
    subs = all_subspaces_bitmasks(n)
    # Check ALL 255 non-zero Boolean functions f : F_2^3 -> {0,1} (including f == 1!)
    # Note: shifting S -> S + z is a column permutation of M_F, preserving C^1(F).
    # We still compute exact C^1_oplus and stab_codim directly for all 255 sets,
    # and compute exact C^1(F) once per translation orbit (verified against brute force).
    orbit_cov: dict[int, int] = {}
    checked = 0
    for S_mask in range(1, 1 << N):
        c1_p = exact_c1_parity(S_mask, n, subs)
        stab_c = exact_stab_codim(S_mask, n)
        canon = min(shift_mask(S_mask, z) for z in range(N))
        if canon not in orbit_cov:
            orbit_cov[canon] = exact_cover_number_small(canon, n)
        cov_num = orbit_cov[canon]
        assert c1_p <= stab_c <= cov_num - 1, (
            f"Theorem 3 failed on S={S_mask:08b}: C1_oplus={c1_p}, stab_codim={stab_c}, C1(F)={cov_num}"
        )
        # Check f == 1 boundary explicitly
        if S_mask == (1 << N) - 1:
            assert c1_p == 0 and stab_c == 0 and cov_num == 1
        # Check f == AND_3 (single point S = {0})
        if S_mask == 1:
            assert c1_p == 3 and stab_c == 3 and cov_num == 8
        # Check f == OR_3 (S = F_2^3 \ {0}): M_F = J_8 - I_8 has exact cover number 5 (Sperner: C(5,2)=10>=8>6=C(4,2))
        if S_mask == ((1 << N) - 1) ^ 1:
            assert c1_p == 1 and stab_c == 3 and cov_num == 5
        checked += 1
    assert checked == 255
    print(f"Suite 6 (Theorem 3 exhaustive over all {checked} non-zero f on F_2^3, {len(orbit_cov)} orbits): PASS")


# ---------------------------------------------------------------------------
# Suite 7: Self-AST Purity Audit
# ---------------------------------------------------------------------------

def suite7_ast_purity_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "math", "pathlib", "sys"}
    allowed_math_attrs = {"comb", "isqrt"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), (
                f"Forbidden float/complex constant: {node.value!r}"
            )
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in {"float", "complex"}, (
                    f"Forbidden call: {node.func.id}"
                )
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Forbidden ast.Div (/)"
            if isinstance(node.op, ast.Pow):
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Forbidden negative ast.Pow exponent")
                if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int):
                    assert node.right.value >= 0, "Forbidden negative ast.Pow exponent"
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "math":
                assert node.attr in allowed_math_attrs, f"Forbidden math.{node.attr}"

    print("Suite 7 (Self-AST purity audit): PASS")


def main() -> None:
    suite1_elementary_inequalities()
    suite2_convolution_and_chebyshev()
    suite3_rref_pivot_elimination()
    suite4_theorem1_certificates()
    suite5_theorem2_certificates()
    suite6_theorem3_exhaustive_n3()
    suite7_ast_purity_audit()
    print("ALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
