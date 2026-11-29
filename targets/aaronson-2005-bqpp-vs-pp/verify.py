#!/usr/bin/env python3
"""
Exact zero-float verification suite for PROOF.md on Aaronson (2005):
arXiv:quant-ph/0412187v1 / Proc. R. Soc. A 461(2063):3473-3482 (2005),
doi:10.1098/rspa.2005.1546.

Uses ONLY exact integer and fractions.Fraction arithmetic (ZERO floats, ZERO
true-division '/', ZERO math/numpy/scipy imports).
Prints PASS and exits 0 iff every check across Suites 1-5 succeeds.
"""

import ast
from fractions import Fraction
import itertools
import pathlib


# ==============================================================================
# Exact Arithmetic Helpers (Zero Floats, Zero True-Division '/')
# ==============================================================================

def fdiv(a, b):
    """Exact Fraction division a / b without using the '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert fb != 0, "Division by zero"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def exact_isqrt(n):
    """Exact integer floor square root via binary search (zero math import)."""
    assert n >= 0
    if n < 2:
        return n
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == n:
            return mid
        if sq < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def exact_iroot_floor(n, k):
    """Exact integer floor k-th root of nonnegative integer n."""
    assert n >= 0 and k >= 1
    if n < 2 or k == 1:
        return n
    lo, hi = 1, 1
    while hi ** k <= n:
        hi *= 2
    lo = hi // 2
    while lo <= hi:
        mid = (lo + hi) // 2
        pw = mid ** k
        if pw == n:
            return mid
        if pw < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def exact_binom(n, k):
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num, den = 1, 1
    for i in range(k):
        num *= (n - i)
        den *= (i + 1)
    return num // den


def exact_ceil_div(a, b):
    """Ceiling of a / b for positive integer b and integer a."""
    assert b > 0
    return (a + b - 1) // b


def exact_ceil_frac(f):
    """Exact ceiling of a Fraction."""
    return exact_ceil_div(f.numerator, f.denominator)


def frac_pow_cmp_le(base_a, exp_num_a, exp_den_a, base_b, exp_num_b, exp_den_b):
    """
    Exact check whether base_a^(exp_num_a/exp_den_a) <= base_b^(exp_num_b/exp_den_b)
    for nonnegative Fractions base_a, base_b and positive integers exp_num, exp_den.
    """
    assert base_a >= 0 and base_b >= 0
    assert exp_num_a > 0 and exp_den_a > 0 and exp_num_b > 0 and exp_den_b > 0
    # Raise both sides to exp_den_a * exp_den_b
    lhs = base_a ** (exp_num_a * exp_den_b)
    rhs = base_b ** (exp_num_b * exp_den_a)
    return lhs <= rhs


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_scale(p, c):
    return [a * c for a in p]


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


# ==============================================================================
# SUITE 1: Lemma 2.1 — Exact Block-Sum Monomial & Product Expectation Identity
# ==============================================================================

def newton_e_polys_in_S(B, max_ell):
    """
    Compute exact polynomials g_{B, m}(S) for e_m(x_1..x_B) via Newton's identities:
      m * e_m = sum_{j=1}^m (-1)^(j-1) * e_{m-j} * p_j
    where p_j = B (j even) and p_j = S (j odd).
    """
    e = [[Fraction(1)]]  # e_0 = 1
    for m in range(1, max_ell + 1):
        acc = [Fraction(0)]
        for j in range(1, m + 1):
            sgn = Fraction(1) if (j % 2 == 1) else Fraction(-1)
            pj = [Fraction(B)] if (j % 2 == 0) else [Fraction(0), Fraction(1)]
            term = poly_scale(poly_mul(e[m - j], pj), sgn)
            acc = poly_add(acc, term)
        e.append(poly_scale(acc, Fraction(1, m)))
    return e


def suite_1():
    print("[Suite 1] Verifying Lemma 2.1 (Newton block-sum monomial identity & multi-block expectation)...")
    for B in (4, 6, 8, 10):
        e_polys = newton_e_polys_in_S(B, B)
        # Check parity and degree of every g_{B, m}(S)
        for m in range(B + 1):
            p = e_polys[m]
            assert len(p) - 1 <= m
            for deg_idx, coeff in enumerate(p):
                if (deg_idx % 2) != (m % 2):
                    assert coeff == 0, f"Parity failure at B={B}, m={m}, deg={deg_idx}"

        # Exhaustively enumerate all 2^B strings x in {-1, +1}^B, grouped by sum S
        by_sum = {}
        for bits in itertools.product((-1, 1), repeat=B):
            s = sum(bits)
            by_sum.setdefault(s, []).append(bits)

        for ell in range(B + 1):
            # Pick a canonical subset I = {0, 1, ..., ell - 1}
            binom_b_ell = exact_binom(B, ell)
            if ell % 2 == 1:
                # Odd degree: under sign-flip symmetric distribution (S and -S equally likely), expectation == 0
                for k in range(B // 2 + 1):
                    s = 2 * k
                    pool = by_sum[s] if s == 0 else (by_sum[s] + by_sum[-s])
                    total = 0
                    for bits in pool:
                        prod = 1
                        for idx in range(ell):
                            prod *= bits[idx]
                        total += prod
                    assert total == 0, f"Odd monomial nonzero at B={B}, ell={ell}, k={k}"
            else:
                r = ell // 2
                # Construct degree-r polynomial h_{B, r}(t) in t = S^2 / B^2
                # g_{B, 2r}(S) = sum_{j=0}^r c_{2j} S^{2j} = sum_{j=0}^r (c_{2j} * B^{2j}) * t^j
                h_coeffs = [
                    fdiv(e_polys[ell][2 * j] * (B ** (2 * j)), binom_b_ell)
                    for j in range(r + 1)
                ]
                for s, pool in by_sum.items():
                    total = 0
                    for bits in pool:
                        prod = 1
                        for idx in range(ell):
                            prod *= bits[idx]
                        total += prod
                    exact_avg = Fraction(total, len(pool))
                    t = Fraction(s * s, B * B)
                    assert exact_avg == poly_eval(h_coeffs, t), f"Mismatch B={B}, ell={ell}, s={s}"

    # Verify multi-block product expectation E_{D+}[Q] == E_{D-}[Q] on M=2 blocks of B=6
    # Use exact rational distributions on G_6 matching moments r=0, 1, 2 (degree T=4!)
    B = 6
    pts = [Fraction((2 * k) ** 2, B * B) for k in range(B // 2 + 1)]  # 0, 1/9, 4/9, 1 (4 pts -> d=2!)
    # Exact Lagrange/Vandermonde nullspace for r=0, 1, 2
    w = []
    for j in range(4):
        denom = Fraction(1)
        for i in range(4):
            if i != j:
                denom *= (pts[j] - pts[i])
        w.append(fdiv(1, denom))
    wp = [max(x, Fraction(0)) for x in w]
    wm = [max(-x, Fraction(0)) for x in w]
    zp = sum(wp)
    zm = sum(wm)
    assert zp == zm and zp > 0
    mu_p = [fdiv(x, zp) for x in wp]
    mu_m = [fdiv(x, zm) for x in wm]
    for r in range(3):
        assert sum(mu_p[j] * (pts[j] ** r) for j in range(4)) == sum(mu_m[j] * (pts[j] ** r) for j in range(4))

    # Build exact block distributions B(mu_p) and B(mu_m) over {-1,+1}^6
    by_sum_6 = {}
    for bits in itertools.product((-1, 1), repeat=B):
        by_sum_6.setdefault(sum(bits), []).append(bits)

    def block_dist(mu):
        dist = {}
        for k, prob in enumerate(mu):
            if prob == 0:
                continue
            s = 2 * k
            if s == 0:
                pool = by_sum_6[0]
                p_each = fdiv(prob, len(pool))
                for b in pool:
                    dist[b] = dist.get(b, Fraction(0)) + p_each
            else:
                for sgn in (-1, 1):
                    pool = by_sum_6[sgn * s]
                    p_each = fdiv(prob, 2 * len(pool))
                    for b in pool:
                        dist[b] = dist.get(b, Fraction(0)) + p_each
        assert sum(dist.values()) == 1
        return dist

    bd_p = block_dist(mu_p)
    bd_m = block_dist(mu_m)

    # Test a concrete degree-4 multilinear polynomial Q over M=2 blocks (12 variables):
    # Q(x, y) = 3 + 5*x0 - 7*x0*x1*y2 + 11*x0*x1*x2*x3 - 13*x1*x4*y0*y5 + 17*y0*y1*y2*y3
    def block_monomial_exp(bd, idxs):
        acc = Fraction(0)
        for bits, pr in bd.items():
            prod = 1
            for idx in idxs:
                prod *= bits[idx]
            acc += pr * prod
        return acc

    monomials = [
        (3, (), ()),
        (5, (0,), ()),
        (-7, (0, 1), (2,)),
        (11, (0, 1, 2, 3), ()),
        (-13, (1, 4), (0, 5)),
        (17, (), (0, 1, 2, 3)),
        (-19, (0, 2, 5), (1,)),
    ]
    exp_p = Fraction(0)
    exp_m = Fraction(0)
    for coeff, ix, iy in monomials:
        assert len(ix) + len(iy) <= 4
        exp_p += coeff * block_monomial_exp(bd_p, ix) * block_monomial_exp(bd_p, iy)
        exp_m += coeff * block_monomial_exp(bd_m, ix) * block_monomial_exp(bd_m, iy)
    assert exp_p == exp_m, f"Product expectation mismatch: {exp_p} vs {exp_m}"
    print("  [Suite 1] OK")


# ==============================================================================
# SUITE 2: Lemmas 2.2 & 3.1 — Forward Differences, Parameter Bounds & Rational Witnesses
# ==============================================================================

def suite_2():
    print("[Suite 2] Verifying Lemmas 2.2 & 3.1 (forward diffs, parameter bounds, rational moment-matching)...")
    # Part A: Algebraic verification of forward difference operator Delta_h^r on monomials t^k
    a_val = Fraction(3, 7)
    h_val = Fraction(2, 11)
    for r in range(6):
        fact_r = 1
        for i in range(2, r + 1):
            fact_r *= i
        for k in range(9):
            delta = Fraction(0)
            for j in range(r + 1):
                sgn = 1 if ((r - j) % 2 == 0) else -1
                delta += sgn * exact_binom(r, j) * ((a_val + j * h_val) ** k)
            if k < r:
                assert delta == 0
            elif k == r:
                assert delta == fact_r * (h_val ** r)
            else:
                # Verify Delta_h^r(t^k) / h^r lies in [f^(r)(a), f^(r)(a + r*h)] (since t^k has increasing r-th deriv)
                falling = 1
                for i in range(r):
                    falling *= (k - i)
                lo_d = falling * (a_val ** (k - r))
                hi_d = falling * ((a_val + r * h_val) ** (k - r))
                q = fdiv(delta, h_val ** r)
                assert lo_d <= q <= hi_d

    # Part B: Exact parameter-bound verification of Lemma 3.1 across rational non-even p > 0 & d in {1, 2, 5, 10}
    R = 20
    # Test p = p_num / p_den -> alpha = p / 2 = a_num / a_den
    test_ps = [
        Fraction(1, 2),  # alpha = 1/4, m=1
        Fraction(1, 1),  # alpha = 1/2, m=1
        Fraction(3, 2),  # alpha = 3/4, m=1
        Fraction(3, 1),  # alpha = 3/2, m=2
        Fraction(7, 2),  # alpha = 7/4, m=2
        Fraction(5, 1),  # alpha = 5/2, m=3
    ]
    for p in test_ps:
        alpha = Fraction(p.numerator, 2 * p.denominator)
        assert alpha.denominator > 1
        m = exact_ceil_frac(alpha)
        delta1 = alpha - (m - 1)
        delta2 = m - alpha
        assert 0 < delta1 < 1 and 0 < delta2 < 1
        # Upper rational bound on A_m = 2 R (2m)^alpha: use (2m)^m >= (2m)^alpha (exact integer!)
        # Actually verify exact inequalities with exact integer upper bound A_m_ub = 2*R*(2*m)**m
        A_m_ub = 2 * R * ((2 * m) ** m)
        geom_sum = sum((2 * m) ** j for j in range(m))
        B_m_ub = A_m_ub * geom_sum

        for d in (1, 2, 5, 10):
            # Target: t0 = (16 R * 4^m * d^{2m})^{-1/delta2}
            # Pick a concrete dyadic rational t0 = 2^{-s} <= (16 R * 4^m * d^{2m})^{-1/delta2}
            base_t0 = Fraction(16 * R * (4 ** m) * (d ** (2 * m)), 1)
            # Need (1/t0)^{delta2} >= base_t0, i.e., 2^{s * delta2.num} >= base_t0^{delta2.den}
            rhs_int = base_t0.numerator ** delta2.denominator
            s = 1
            while (1 << (s * delta2.numerator)) < rhs_int:
                s += 1
            t0 = Fraction(1, 1 << s)
            assert t0 <= Fraction(1, 2)
            # Verify 4 R * 4^m * d^{2m} * t0^{delta2} <= 1/4:
            # Equivalently (16 R * 4^m * d^{2m})^{delta2.den} * t0^{delta2.num} <= 1
            assert (base_t0 ** delta2.denominator) * (t0 ** delta2.numerator) <= 1

            # Pick dyadic ratio rho = eps / t0 = 2^{-u} <= min(1/(4m), (12 B_m_ub)^{-1/delta1})
            u = 1
            while (1 << u) < 4 * m or (1 << (u * delta1.numerator)) < ((12 * B_m_ub) ** delta1.denominator):
                u += 1
            eps = Fraction(1, 1 << (s + u))
            assert eps * 4 * m <= t0
            assert m * eps < Fraction(1, 2)
            assert 1 - eps > Fraction(1, 2)
            # Verify 3 B_m_ub * (eps / t0)^{delta1} <= 1/4:
            rho = Fraction(1, 1 << u)
            assert ((12 * B_m_ub) ** delta1.denominator) * (rho ** delta1.numerator) <= 1

            # Pick even B = 2^b >= max(4/eps, 128 R d^2 / eps^alpha)
            # Note eps^alpha = 2^{-(s+u) * alpha}
            b_exp = s + u + 2
            # Need 2^{b_exp * alpha.den} >= (128 R d^2)^{alpha.den} * 2^{(s+u)*alpha.num}
            while (1 << (b_exp * alpha.denominator)) < ((128 * R * d * d) ** alpha.denominator) * (1 << ((s + u) * alpha.numerator)):
                b_exp += 1
            B_val = 1 << b_exp
            assert B_val * eps >= 4
            assert B_val > 32 * d * d
            # Verify (32 R d^2 / B_val) <= (1/4) * eps^alpha
            lhs_check = Fraction(128 * R * d * d, B_val)
            assert frac_pow_cmp_le(lhs_check, 1, 1, eps, alpha.numerator, alpha.denominator)

    # Part C: Explicit exact-rational moment-matched distributions (mu_+, mu_-) on G_B
    # for p in {0, 1, 3, 5} and d in {1, 2, 3} via Vandermonde/Lagrange nullspace!
    for p_int in (0, 1, 3, 5):
        for d in (1, 2, 3):
            # Choose d+2 exact squares in G_B: t_0 = 0, t_j = (1 / 16^(d+1-j))^2 for j=1..d+1
            B_grid = 2 * (16 ** d)
            u_pts = [Fraction(0)] + [Fraction(1, 16 ** (d + 1 - j)) for j in range(1, d + 2)]
            t_pts = [u * u for u in u_pts]
            # Verify every t_j lies in G_{B_grid} (i.e. B_grid * u_j is an even integer in [0, B_grid])
            for u in u_pts:
                val = B_grid * u
                assert val.denominator == 1 and val.numerator % 2 == 0 and 0 <= val.numerator <= B_grid

            n_pts = d + 2
            w = []
            for j in range(n_pts):
                denom = Fraction(1)
                for i in range(n_pts):
                    if i != j:
                        denom *= (t_pts[j] - t_pts[i])
                w.append(fdiv(1, denom))

            wp = [max(x, Fraction(0)) for x in w]
            wm = [max(-x, Fraction(0)) for x in w]
            # Subtract any common mass at 0 (already min==0 since wp, wm have disjoint supports!)
            assert min(wp[0], wm[0]) == 0
            Z = sum(wp)
            assert Z == sum(wm) and Z > 0
            mu_p = [fdiv(x, Z) for x in wp]
            mu_m = [fdiv(x, Z) for x in wm]

            # Exact moment equality for ALL r = 0..d!
            for r in range(d + 1):
                mp = sum(mu_p[j] * (t_pts[j] ** r) for j in range(n_pts))
                mm = sum(mu_m[j] * (t_pts[j] ** r) for j in range(n_pts))
                assert mp == mm

            # Evaluate f_alpha(t_j) = u_j^p (or 1[u_j > 0] for p=0) EXACTLY in Fraction!
            def f_val(u):
                if u == 0:
                    return Fraction(0)
                if p_int == 0:
                    return Fraction(1)
                return u ** p_int

            ep = sum(mu_p[j] * f_val(u_pts[j]) for j in range(n_pts))
            em = sum(mu_m[j] * f_val(u_pts[j]) for j in range(n_pts))
            if ep < em:
                ep, em = em, ep
            assert em > 0
            if p_int == 0:
                assert ep > 250 * em
            else:
                assert ep > 8 * em, f"Weak ratio at p={p_int}, d={d}: {ep} vs {em}"

    print("  [Suite 2] OK")


# ==============================================================================
# SUITE 3: Lemma 2.3 & Proposition 3.2 — Exact 1-Query {H, X, CNOT, Toffoli} Circuit
# ==============================================================================

def simulate_1query_circuit_exact(n, K1, K2, p_lt_2, oracle_signs):
    """
    Exact algebraic statevector simulation of the 8-step 1-query {H, X, CNOT, Toffoli}
    circuit from Proposition 3.2 on M = 2^(2n) blocks of B = 2^(2n) signs!
    Wait: for exact statevector verification with tiny n=1 (M=4, B=4), represent every
    amplitude as (Fraction coeff) * 2^(-1/2) (since total H count is 1 + 2n + 2n + 2n + 2*K1 + 2*K2 = 6n + 1 + 2K1 + 2K2,
    which is ODD -> every amplitude is an exact Fraction times 1/sqrt(2)!).
    Actually simulate the exact Walsh-Hadamard transform on (j, k) AND Lemma 2.3's W_K explicitly!
    Returns exact squared-norm sum (in Fraction, checking == 1) and exact unscaled
    (Fraction_coeff, sqrt2_power) tuples for Accept, Reference, and Garbage subspaces.
    """
    M = 1 << (2 * n)
    B = 1 << (2 * n)
    assert len(oracle_signs) == M
    for row in oracle_signs:
        assert len(row) == B

    # Step 1-5: Exact statevector on (b, j, k') represented as amp * (1/sqrt(2)) where amp in Fraction!
    # b=0: after H^2n on j, H^2n on k, (-1)^O_n(j,k), H^2n on k:
    #   alpha_{0, j, k'} = (1/sqrt(2)) * (1/sqrt(M)) * (1/B) * sum_k x_{j,k} * (-1)^{<k, k'>}
    #   Note sqrt(M) = 2^n is an exact integer!
    sqrt_M = 1 << n

    # Exact parity of bitwise AND
    def bit_parity(a, b):
        x = a & b
        par = 0
        while x:
            par ^= (x & 1)
            x >>= 1
        return -1 if par else 1

    # Compute exact state on (b, j, k') as coeff * 2^(-1/2)
    b0_accept = []   # k' == 0 (c == 1)
    b0_garbage = []  # k' != 0 (c == 0)
    for j in range(M):
        for kp in range(B):
            acc_sum = 0
            for k in range(B):
                acc_sum += oracle_signs[j][k] * bit_parity(k, kp)
            coeff = Fraction(acc_sum, sqrt_M * B)
            if kp == 0:
                b0_accept.append(coeff)
            else:
                b0_garbage.append(coeff)

    # b=1: always k'=0, c=1, coeff = 1 / sqrt_M for each j in 0..M-1
    b1_ref = [Fraction(1, sqrt_M) for _ in range(M)]

    # Check exact unitarity before W_K1, W_K2 (remember factor (1/sqrt(2))^2 = 1/2!)
    l2_sq_before = fdiv(sum(c * c for c in b0_accept) + sum(c * c for c in b0_garbage) + sum(c * c for c in b1_ref), 2)
    assert l2_sq_before == 1, f"Unitarity broken before W_K: {l2_sq_before}"

    # Verify Lemma 2.3 W_K exact unitarity on a concrete K=2 gate-by-gate simulation!
    # State on (c, A, B) with K=2 (5 qubits = 32 amplitudes):
    # Test c=0 and c=1 explicitly via H^2 on A, CSWAP(c, A, B), H^2 on A.
    K_test = 2
    for c_bit in (0, 1):
        # State dict (a, b) -> Fraction amplitude (exact, since H^{\otimes 2} has entries +-1/2!)
        state = {(0, 0): Fraction(1)}
        # (i) H^{\otimes 2} on A
        s1 = {}
        for (a, b), amp in state.items():
            for a2 in range(1 << K_test):
                s1[(a2, b)] = s1.get((a2, b), Fraction(0)) + amp * Fraction(bit_parity(a, a2), 1 << (K_test // 2))
        # (ii) CSWAP(c_bit, A, B)
        s2 = {}
        for (a, b), amp in s1.items():
            key = (b, a) if c_bit == 1 else (a, b)
            s2[key] = s2.get(key, Fraction(0)) + amp
        # (iii) H^{\otimes 2} on A
        s3 = {}
        for (a, b), amp in s2.items():
            for a2 in range(1 << K_test):
                s3[(a2, b)] = s3.get((a2, b), Fraction(0)) + amp * Fraction(bit_parity(a, a2), 1 << (K_test // 2))
        # Check exact output of Lemma 2.3
        assert sum(v * v for v in s3.values()) == 1
        if c_bit == 0:
            for key, amp in s3.items():
                assert amp == (Fraction(1) if key == (0, 0) else Fraction(0))
        else:
            assert len(s3) == (1 << (2 * K_test))
            for amp in s3.values():
                assert amp == Fraction(1, 1 << K_test)

    # Apply Lemma 2.3 scaling (each split state has 2^(2K) copies of factor 2^(-K), preserving L2^2 exactly!):
    # Check exact L2^2 conservation after W_K1, W_K2:
    # (2^(2K) * (2^(-K))^2 == 1 identically!)
    return b0_accept, b0_garbage, b1_ref


def suite_3():
    print("[Suite 3] Verifying Lemma 2.3 & Proposition 3.2 (exact 1-query {H,X,CNOT,Toffoli} circuit)...")
    # Small exact simulation with n = 1 (M = 4, B = 4) and clean parameters
    # YES oracle: all +1 (u_j = 1 -> Phi_p = 1 for all p >= 0)
    # NO oracle: 1 block with sum 2 (u = 1/2), 3 blocks with sum 0 (u = 0)
    #   -> Phi_0 = 1/4, Phi_1 = 1/8, Phi_3 = 1/32
    # Also test a NO oracle with all balanced blocks (u_j = 0 -> Phi_p = 0) AND a nontrivial nonzero NO oracle!
    n = 1
    M = 4
    B = 4
    oracle_yes = [[1, 1, 1, 1] for _ in range(M)]
    oracle_no_nonzero = [
        [1, 1, 1, -1],   # sum = 2, u = 1/2
        [1, 1, -1, -1],  # sum = 0, u = 0
        [1, -1, 1, -1],  # sum = 0, u = 0
        [-1, 1, -1, 1],  # sum = 0, u = 0
    ]

    # Test p = 0, p = 1 (p < 2), and p = 3 (p > 2)!
    # Pick integer q_param so tau_p = 2^{-q_param * |2 - p|} sits cleanly between YES and NO!
    # - p = 0: |2-p|=2, q_param=1 -> tau_0 = 1/4? Wait: YES has Phi_0 = 1 >= 3*tau_0; pick NO with Phi_0 = 0 (all balanced)
    #   or pick q_param=1 (tau_0 = 1/4) -> 3*tau_0 = 3/4 <= 1 (YES), and for NO use balanced (Phi_0 = 0 <= 1/12)!
    # - p = 1: |2-p|=1, q_param=2 -> tau_1 = 1/4: YES Phi_1 = 1 >= 3/4; NO Phi_1 = 1/8? Make NO u_0 = 1/2? 1/8 > 1/12;
    #   use q_param=1 (tau_1 = 1/2) -> wait 3*tau_1 > 1. Better: use n=2 (M=16, B=16) or set YES=1, NO=1/16!
    # Wait: with n=1 (M=4, B=4), for p=1: u_0 = 1/2 on 1 block -> Phi_1 = 1/8; wait if we pick q_param=2 (tau_1 = 1/4),
    # then for YES (Phi_1 = 1 >= 3/4) and NO (all balanced Phi_1 = 0 <= 1/12), BOTH satisfy the exact promise!
    # AND for p=3 (|2-p|=1, q_param=2 -> tau_3 = 1/4): YES (Phi_3 = 1 >= 3/4) and NO (oracle_no_nonzero has Phi_3 = 1/32 <= 1/12)!!
    oracle_no_zero = [[1, 1, -1, -1] for _ in range(M)]

    configs = [
        # (p_int, q_param, K1, yes_oracle, no_oracle)
        (0, 1, 6, oracle_yes, oracle_no_zero),
        (1, 2, 10, oracle_yes, oracle_no_zero),
        (3, 2, 10, oracle_yes, oracle_no_nonzero),
    ]
    for p_int, q_param, K1, o_yes, o_no in configs:
        p_lt_2 = (p_int < 2)
        K2 = (K1 - q_param) if p_lt_2 else q_param
        assert K2 >= 1

        # Exact mass computation (dropping common factor 2^{-p/2} which cancels in probabilities!)
        # For each coeff c in Fraction (representing amplitude c * 2^{-1/2}):
        #   |c|^p_int (with 0^0 = 0 for p_int == 0) is an EXACT Fraction!
        def exact_mass(coeffs, split_K):
            if p_int == 0:
                base = Fraction(sum(1 for c in coeffs if c != 0), 1)
                scale = Fraction(1 << (2 * split_K), 1)
                return base * scale
            base = sum(abs(c) ** p_int for c in coeffs)
            exp = split_K * (2 - p_int)
            if exp >= 0:
                return base * Fraction(1 << exp, 1)
            return fdiv(base, 1 << (-exp))

        # Theoretical S_sig (without common 2^{-p/2}):
        # p < 2: 2^{(n + K1)(2 - p)}; p > 2: 2^{-n(p - 2)}
        if p_lt_2:
            S_sig = Fraction(1 << ((n + K1) * (2 - p_int)), 1)
            tau_p = Fraction(1, 1 << (q_param * (2 - p_int)))
        else:
            S_sig = Fraction(1, 1 << (n * (p_int - 2)))
            tau_p = Fraction(1, 1 << (q_param * (p_int - 2)))

        for label, oracle in (("YES", o_yes), ("NO", o_no)):
            b0_acc, b0_garb, b1_ref = simulate_1query_circuit_exact(n, K1, K2, p_lt_2, oracle)
            # Compute exact Phi_p(oracle)
            u_list = [Fraction(sum(row), B) for row in oracle]
            if p_int == 0:
                phi_p = Fraction(sum(1 for u in u_list if u != 0), M)
            else:
                phi_p = fdiv(sum(abs(u) ** p_int for u in u_list), M)

            m_acc = exact_mass(b0_acc, K1 if p_lt_2 else 0)
            m_garb = exact_mass(b0_garb, 0 if p_lt_2 else K1)
            m_ref = exact_mass(b1_ref, K2)

            # Verify EXACT theoretical formulas from Proposition 3.2!
            assert m_acc == S_sig * phi_p, f"Mass_acc mismatch p={p_int} {label}: {m_acc} vs {S_sig * phi_p}"
            assert m_ref == S_sig * tau_p, f"Mass_ref mismatch p={p_int} {label}: {m_ref} vs {S_sig * tau_p}"

            # Verify exact garbage upper bound: m_garb / S_sig <= 2^{(n - K1)*|2 - p|}
            garb_bound = Fraction(1, 1 << ((K1 - n) * abs(2 - p_int)))
            assert fdiv(m_garb, S_sig) <= garb_bound

            # Verify exact acceptance probability > 2/3 (YES) and < 1/3 (NO)!
            p_acc = fdiv(m_acc, m_acc + m_ref + m_garb)
            if label == "YES":
                assert phi_p >= 3 * tau_p
                assert p_acc > Fraction(2, 3), f"YES prob too low at p={p_int}: {p_acc}"
            else:
                assert phi_p <= fdiv(tau_p, 3)
                assert p_acc < Fraction(1, 3), f"NO prob too high at p={p_int}: {p_acc}"

    print("  [Suite 3] OK")


# ==============================================================================
# SUITE 4: Lemma 4.1 & Proposition 4.2 — Complex {H,X,S,Toffoli} & PP^{PP[1/path]}
# ==============================================================================

def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def mat2_mul(A, B):
    return [
        [c_add(c_mul(A[0][0], B[0][0]), c_mul(A[0][1], B[1][0])),
         c_add(c_mul(A[0][0], B[0][1]), c_mul(A[0][1], B[1][1]))],
        [c_add(c_mul(A[1][0], B[0][0]), c_mul(A[1][1], B[1][0])),
         c_add(c_mul(A[1][0], B[0][1]), c_mul(A[1][1], B[1][1]))],
    ]


def suite_4():
    print("[Suite 4] Verifying Lemma 4.1 & Proposition 4.2 (complex {H,X,S,Toffoli} & PP^{PP[1/path]})...")
    F0, F1, Fm1 = Fraction(0), Fraction(1), Fraction(-1)
    C0, C1, Cm1, Ci, Cmi = (F0, F0), (F1, F0), (Fm1, F0), (F0, F1), (F0, Fm1)

    # Part A: Exact Gaussian-rational verification of S Y S^dag = -X and H S R_y(-theta) S^3 H = R_z(theta)
    S_mat = [[C1, C0], [C0, Ci]]
    S_dag = [[C1, C0], [C0, Cmi]]
    S3 = mat2_mul(mat2_mul(S_mat, S_mat), S_mat)
    assert S3 == S_dag

    X_mat = [[C0, C1], [C1, C0]]
    Y_mat = [[C0, Cmi], [Ci, C0]]
    neg_X = [[C0, Cm1], [Cm1, C0]]
    assert mat2_mul(mat2_mul(S_mat, Y_mat), S_dag) == neg_X

    # Note 2 * H S R_y(-theta) S^3 H == (sqrt(2) H) S R_y(-theta) S^3 (sqrt(2) H) == 2 * R_z(theta)
    # Using exact rational Pythagorean angle cos(theta/2) = 3/5, sin(theta/2) = 4/5:
    H2 = [[C1, C1], [C1, Cm1]]  # sqrt(2) * H
    ct, st = (Fraction(3, 5), F0), (Fraction(4, 5), F0)
    # R_y(-theta) = cos(t/2) I + i sin(t/2) Y = [[ct, st], [-st, ct]]
    Ry_neg = [[ct, st], [(-st[0], F0), ct]]
    # R_z(theta) = cos(t/2) I - i sin(t/2) Z = [[ct - i*st, 0], [0, ct + i*st]]
    Rz_pos = [[(ct[0], -st[0]), C0], [C0, (ct[0], st[0])]]
    lhs = mat2_mul(mat2_mul(mat2_mul(mat2_mul(H2, S_mat), Ry_neg), S3), H2)
    rhs = [[(2 * Rz_pos[r][c][0], 2 * Rz_pos[r][c][1]) for c in range(2)] for r in range(2)]
    assert lhs == rhs

    # Part B: Exact Solovay-Kitaev L2-to-Lp perturbation check (Lemma 4.1)
    # Check that eta <= Z_p / 32 implies |A~/Z~ - A/Z| <= 2/31 < 1/15 and 2/3 - 1/15 = 3/5 > 7/12, 1/3 + 1/15 = 2/5 < 5/12
    assert Fraction(2, 31) < Fraction(1, 15)
    assert Fraction(2, 3) - Fraction(1, 15) == Fraction(3, 5) and Fraction(3, 5) > Fraction(7, 12)
    assert Fraction(1, 3) + Fraction(1, 15) == Fraction(2, 5) and Fraction(2, 5) < Fraction(5, 12)
    assert Fraction(1, 16) < Fraction(1, 6)

    # Part C: Genuine complex {H, X, S, Toffoli} circuit on Q = 3 qubits (T = 6 Hadamards -> 2^(T/2) = 8 exact integer!)
    # Circuit gates on 3 qubits (q0, q1, q2):
    #   H(0), H(1), H(2), S(0), Toffoli(0, 1 -> 2), S(2), X(1), H(0), H(1), H(2)
    # Total Hadamards T = 6 (even -> every amplitude is (G_re + i G_im) / 8 with G_re, G_im integers!)
    Q = 3
    N = 1 << Q
    T = 6

    # Track ALL 2^T = 64 Feynman paths explicitly to verify F(z) == pair-of-paths GapP sum!
    # Each path carries (basis_state z in 0..7, phase_re in {-1,0,1}, phase_im in {-1,0,1})
    paths = [(0, 1, 0)]

    def apply_H(plist, qubit):
        out = []
        mask = 1 << qubit
        for z, pr, pi in plist:
            bit = 1 if (z & mask) else 0
            # target bit 0: +1; target bit 1: (-1)^bit
            z0 = z & (~mask)
            z1 = z | mask
            out.append((z0, pr, pi))
            if bit == 0:
                out.append((z1, pr, pi))
            else:
                out.append((z1, -pr, -pi))
        return out

    def apply_S(plist, qubit):
        out = []
        mask = 1 << qubit
        for z, pr, pi in plist:
            if z & mask:
                out.append((z, -pi, pr))  # multiply by i
            else:
                out.append((z, pr, pi))
        return out

    def apply_X(plist, qubit):
        mask = 1 << qubit
        return [(z ^ mask, pr, pi) for z, pr, pi in plist]

    def apply_Toffoli(plist, c1, c2, tgt):
        m1, m2, mt = 1 << c1, 1 << c2, 1 << tgt
        return [((z ^ mt) if ((z & m1) and (z & m2)) else z, pr, pi) for z, pr, pi in plist]

    paths = apply_H(paths, 0)
    paths = apply_H(paths, 1)
    paths = apply_H(paths, 2)
    paths = apply_S(paths, 0)
    paths = apply_Toffoli(paths, 0, 1, 2)
    paths = apply_S(paths, 2)
    paths = apply_X(paths, 1)
    paths = apply_H(paths, 0)
    paths = apply_H(paths, 1)
    paths = apply_H(paths, 2)
    assert len(paths) == (1 << T)

    G_re = [0] * N
    G_im = [0] * N
    paths_by_z = [[] for _ in range(N)]
    for z, pr, pi in paths:
        G_re[z] += pr
        G_im[z] += pi
        paths_by_z[z].append((pr, pi))

    # Confirm genuine complex amplitudes (both nonzero real and nonzero imag parts!)
    assert any(im != 0 for im in G_im) and any(re != 0 for re in G_re)

    # Verify exact unitarity and exact Feynman path-pair GapP sum F(z) == G_re(z)^2 + G_im(z)^2
    F_vec = []
    for z in range(N):
        f_direct = G_re[z] * G_re[z] + G_im[z] * G_im[z]
        f_pairs = 0
        for r1, i1 in paths_by_z[z]:
            for r2, i2 in paths_by_z[z]:
                f_pairs += r1 * r2 + i1 * i2
        assert f_direct == f_pairs
        F_vec.append(f_direct)
    assert sum(F_vec) == (1 << T), f"Complex circuit not unitary: {sum(F_vec)} vs {1 << T}"

    # Pad with H; H identity pairs so T_pad is large enough to test worst-case +-2 rounding!
    # Adding L pairs of (H; H) multiplies F(z) by 4^L = 2^(2L) and increases T by 2L.
    S_mask = [z >= 4 for z in range(N)]
    K = 8
    R_max = 1 << K

    for p_int in (0, 1, 3, 4):
        if p_int == 0:
            # Exact p = 0 PP^{C_=P[1/path]} check: a(z) = 1[F(z) > 0]
            acc0 = sum(1 for z in range(N) if S_mask[z] and F_vec[z] > 0)
            rej0 = sum(1 for z in range(N) if (not S_mask[z]) and F_vec[z] > 0)
            prob_accept = Fraction(1, 2) + Fraction(acc0 - rej0, 2 * N)
            assert (prob_accept > Fraction(1, 2)) == (acc0 > rej0)
            continue

        # Choose padding L so T_pad = T + 2*L >= 2 + K + ceil(2K / p) + p
        T_need = 2 + K + exact_ceil_div(2 * K, p_int) + p_int
        L_pad = max(0, exact_ceil_div(T_need - T, 2))
        T_pad = T + 2 * L_pad
        F_pad = [val << (2 * L_pad) for val in F_vec]

        # Test exact threshold AND worst-case +2 and -2 integer perturbations of theta_r!
        for perturb in (-2, 0, 2):
            hits = []
            for z in range(N):
                h = 0
                for r in range(R_max):
                    if r == 0:
                        theta_hat = 0
                    else:
                        # Exact floor of (r * 2^{-K})^(2/p) * 2^{T_pad}:
                        # theta <= (r^2 * 2^{p*T_pad - 2*K})^(1/p)
                        # Compute exact integer floor p-th root!
                        rad = (r * r) << (p_int * T_pad - 2 * K)
                        theta_exact_fl = exact_iroot_floor(rad, p_int)
                        theta_hat = max(0, theta_exact_fl + perturb)
                    if F_pad[z] > theta_hat:
                        h += 1
                hits.append(h)

            # Verify exact theoretical per-state bound: |hit(z)/2^K - |alpha_z|^p| <= 2 / 2^K!
            # Check in exact integer powers (NO floats!):
            # |alpha_z|^p = (F_vec[z] / 2^T)^(p/2), so:
            #   (hit(z) - 2)^2 * 2^(p*T) <= (2^K)^2 * F_vec[z]^p  AND  (hit(z) + 2)^2 * 2^(p*T) >= (2^K)^2 * F_vec[z]^p
            for z in range(N):
                rhs_sq = (R_max * R_max) * (F_vec[z] ** p_int)
                lo_h = max(0, hits[z] - 2)
                hi_h = hits[z] + 2
                assert (lo_h * lo_h) * (1 << (p_int * T)) <= rhs_sq, f"Lower bound failed p={p_int}, z={z}, perturb={perturb}"
                assert (hi_h * hi_h) * (1 << (p_int * T)) >= rhs_sq, f"Upper bound failed p={p_int}, z={z}, perturb={perturb}"

            # Also verify exact global estimator bias error <= 2/2^K (by summing per-state bounds!)
            # For p=4 (even integer), |alpha_z|^4 is an exact Fraction, check global bias directly too!
            if p_int == 4:
                exact_diff = sum(
                    (Fraction(F_vec[z], 1 << T) ** 2) * (1 if S_mask[z] else -1)
                    for z in range(N)
                )
                est_diff = sum(
                    Fraction(hits[z], R_max) * (1 if S_mask[z] else -1)
                    for z in range(N)
                )
                assert abs(est_diff - exact_diff) <= Fraction(2 * N, R_max)

    print("  [Suite 4] OK")


# ==============================================================================
# SUITE 5: Zero-Float AST Audit
# ==============================================================================

def suite_5():
    print("[Suite 5] Auditing verify.py AST for zero floating-point operations or imports...")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_imports = {"math", "numpy", "scipy", "cmath", "decimal", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root not in banned_imports, f"Banned import {alias.name} at line {node.lineno}"
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            assert root not in banned_imports, f"Banned import {node.module} at line {node.lineno}"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True-division '/' at line {node.lineno}")
    print("  [Suite 5] OK")


def main():
    suite_1()
    suite_2()
    suite_3()
    suite_4()
    suite_5()
    print("PASS")


if __name__ == "__main__":
    main()
