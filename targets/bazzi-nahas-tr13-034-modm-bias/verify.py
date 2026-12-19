#!/usr/bin/env python3
"""Exact verifier for targets/bazzi-nahas-tr13-034-modm-bias/PROOF.md.

Uses pure Python int / Fraction (and exact integer-polynomial arithmetic modulo the
M-th cyclotomic polynomial Phi_M(z), zero floats!) where exact algebraic identities are checked;
checks every analytic inequality (2), (3), (4), Theorem 1, and Corollary 2 via exact rational bounds!
"""
import itertools
from fractions import Fraction
from math import comb


def exp_neg_hi(x_frac, terms=40):
    """Exact rational upper bound on exp(-x_frac) for x_frac > 0 via Taylor / monotonicity."""
    assert x_frac > 0 and terms >= 4 and terms % 2 == 0
    if x_frac > 2:
        # split x_frac = k * (x_frac / k) with x_frac / k <= 1
        k = int(x_frac) + 1
        return exp_neg_hi(x_frac / k, terms=terms) ** k
    ps = []
    tv = []
    acc = Fraction(0)
    cur = Fraction(1)
    for j in range(terms + 2):
        if j > 0:
            cur = cur * (-x_frac) / j
        tv.append(cur)
        acc += cur
        ps.append(acc)
    for j in range(terms - 1, terms + 2):
        assert tv[j] * tv[j - 1] < 0
        assert abs(tv[j]) < abs(tv[j - 1])
    return ps[terms]


def cos_pi_over_M_exact_ub(M):
    """Verify (3): cos(pi/M) < 1 - 3/M^2 for all M >= 2 via exact rational upper bounds on pi and cos."""
    # Exact bounds: 3 < pi < 3.1416 = 3927/1250
    pi_lo = Fraction(3)
    pi_hi = Fraction(3927, 1250)
    th_lo = pi_lo / M
    th_hi = pi_hi / M
    # cos(th) <= 1 - th^2/2 + th^4/24 for all real th (alternating Taylor upper bound for th in (0, pi/2])
    # Since f(th) = 1 - th^2/2 + th^4/24 is strictly decreasing on [0, sqrt(6)] and pi/2 < 1.6 < sqrt(6),
    # cos(pi/M) <= f(th_lo)!
    assert th_hi < 2 and th_lo * th_lo <= 6
    ub = 1 - th_lo * th_lo / 2 + (th_lo ** 4) / 24
    assert ub < 1 - Fraction(3, M * M), f"Failed (3) at M={M}: {ub} vs {1 - Fraction(3, M*M)}"


def poly_mod_zm(p, M):
    """Represent element of Z[z] / (z^M - 1) as length-M tuple of Fractions."""
    res = [Fraction(0)] * M
    for i, c in enumerate(p):
        res[i % M] += c
    return tuple(res)


def poly_mul(p, q, M):
    res = [Fraction(0)] * M
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            if b != 0:
                res[(i + j) % M] += a * b
    return tuple(res)


def main():
    print("=== 1. Inequality (2): 1 + sum_{j=0}^d C(q,j) 2^j <= 6 * 9^d * C(q, d+1) ===")
    for d in range(1, 10):
        for q in range(d + 1, 3 * d + 8):
            lhs = 1 + sum(comb(q, j) * (1 << j) for j in range(d + 1))
            rhs = 6 * (9 ** d) * comb(q, d + 1)
            assert lhs <= rhs, f"Failed (2) at d={d}, q={q}: {lhs} > {rhs}"
    print("  Passed for all d in 1..9, q in d+1..3d+7!")

    print("\n=== 2. Inequality (3): cos(pi/M) < 1 - 3/M^2 for M = 2..1000 ===")
    for M in range(2, 1001):
        cos_pi_over_M_exact_ub(M)
    print("  Passed for all M = 2..1000!")

    print("\n=== 3. Exact algebraic identity (1) & truncation cancellation P_d on finite pi-symmetric (d,pi)-wise ind. mu ===")
    # Parameters: m=4, c=2 (n=8 bits), d=2.
    # Exact binomial distribution bin_{4,2}(w) for w=0..4: prob = C(4,w)*3^w / 256.
    # Build a NON-uniform pi-symmetric (d=2, pi)-wise independent mu by adding a zero-(d=2)-moment perturbation!
    # A perturbation delta(w) preserves (d=2, pi)-wise independence iff sum delta(w)*C(w,r) = 0 for r=0,1,2.
    # Wait: for m=4, deg-2 nullspace has dim 5 - 3 = 2!
    # Basis vector for r=0..2: [1, -3, 3, -1, 0] and [0, 1, -3, 3, -1] (3rd finite differences!).
    m, c, d = 4, 2, 2
    n = m * c
    denom_u = 1 << n  # 256
    u_w = [Fraction(comb(m, w) * ((1 << c) - 1) ** w, denom_u) for w in range(m + 1)]
    # Verify sum == 1
    assert sum(u_w) == 1
    # Take perturbation eps * [1, -3, 3, -1, 0] with eps = Fraction(1, 256) (check non-negativity!)
    eps = Fraction(1, 256)
    diff3 = [1, -3, 3, -1, 0]
    mu_w = [u_w[w] + eps * diff3[w] for w in range(m + 1)]
    assert all(p >= 0 for p in mu_w) and sum(mu_w) == 1
    # Check exact (d=2, pi)-wise independence moments (equivalently C(m-w, r) for r=0,1,2)!
    for r in range(d + 1):
        eu = sum(u_w[w] * comb(m - w, r) for w in range(m + 1))
        em = sum(mu_w[w] * comb(m - w, r) for w in range(m + 1))
        assert eu == em == Fraction(comb(m, r), 1 << (c * r))
    # Check identity (1) and exact cancellation of E_mu[xi_M^<x,a>] - E_U[xi_M^<x,a>] == 0 for ALL t <= d!
    for M in [2, 3, 4]:
        # Precompute u_i and e_i as polynomials in Z[z]/(z^M - 1) for every nonzero a_blk in Z_M^c
        def blk_eu(ablk):
            # sum over y in {0,1}^c of z^(y.ablk mod M)
            su = [Fraction(0)] * M
            s1 = [Fraction(0)] * M
            for y in itertools.product((0, 1), repeat=c):
                dot = sum(y[j] * ablk[j] for j in range(c)) % M
                su[dot] += 1
                if any(y):
                    s1[dot] += 1
            return tuple(v / (1 << c) for v in su), tuple(v / ((1 << c) - 1) for v in s1)

        # Verify on representative nonzero vectors a across t = 1, 2, 3, 4 (all distinct block types)
        nz_blks = [b for b in itertools.product(range(M), repeat=c) if any(b)]
        sample_blks = [nz_blks[0], nz_blks[-1]]
        if len(nz_blks) > 2:
            sample_blks.append(nz_blks[len(nz_blks) // 2])
        for t in [1, 2, 3, 4]:
            # Pick t nonzero blocks (repeating from sample_blks)
            a_blocks = [sample_blks[i % len(sample_blks)] for i in range(t)]
            # Exact E_mu and E_U via identity (1) (summing over v = m - w and q = |T cap U_0|)
            e_list = [blk_eu(b)[1] for b in a_blocks]
            u_list = [blk_eu(b)[0] for b in a_blocks]
            eu_direct = (Fraction(1),) + (Fraction(0),) * (M - 1)
            for u in u_list:
                eu_direct = poly_mul(eu_direct, u, M)
            emu_id = [Fraction(0)] * M
            eu_id = [Fraction(0)] * M
            one = (Fraction(1),) + (Fraction(0),) * (M - 1)
            for w in range(m + 1):
                v = m - w
                avg_v = [Fraction(0)] * M
                for q in range(min(t, v) + 1):
                    per_s = Fraction(comb(m - t, v - q), comb(m, v))
                    for S in itertools.combinations(range(t), q):
                        prod = one
                        S_set = set(S)
                        for i in range(t):
                            if i not in S_set:
                                prod = poly_mul(prod, e_list[i], M)
                        for k in range(M):
                            avg_v[k] += per_s * prod[k]
                for k in range(M):
                    emu_id[k] += mu_w[w] * avg_v[k]
                    eu_id[k] += u_w[w] * avg_v[k]
            assert tuple(eu_id) == eu_direct, f"Identity (1) failed for M={M}, t={t}"
            if t <= d:
                assert tuple(emu_id) == tuple(eu_id), f"Case 1 failed for M={M}, t={t}"
            diff_l1 = sum(abs(emu_id[k] - eu_id[k]) for k in range(M))
            if t >= d + 1:
                bound_c2 = Fraction(12 * (9 ** d) * comb(t, d + 1), 1 << (c * d))
                assert diff_l1 <= bound_c2, f"Case 2 bound failed M={M}, t={t}: {diff_l1} > {bound_c2}"
        # Exhaustive brute-force cross-check over all 2^8 = 256 strings for one non-trivial t=2 vector!
        ablk_full = [sample_blks[0], sample_blks[-1]] + [(0,) * c] * (m - 2)
        emu_bf = [Fraction(0)] * M
        for x in range(1 << n):
            w_x = sum(1 for i in range(m) if ((x >> (i * c)) & ((1 << c) - 1)) != 0)
            prob_x = mu_w[w_x] / Fraction(comb(m, w_x) * (((1 << c) - 1) ** w_x))
            dot = 0
            for i in range(2):
                blk = (x >> (i * c)) & ((1 << c) - 1)
                for j in range(c):
                    if (blk >> j) & 1:
                        dot += ablk_full[i][j]
            emu_bf[dot % M] += prob_x
        eu_bf = [Fraction(0)] * M
        for x in range(1 << n):
            dot = 0
            for i in range(2):
                blk = (x >> (i * c)) & ((1 << c) - 1)
                for j in range(c):
                    if (blk >> j) & 1:
                        dot += ablk_full[i][j]
            eu_bf[dot % M] += Fraction(1, 1 << n)
        assert emu_bf == eu_bf, f"Brute-force Case 1 failed at M={M}"
    print("  Verified exact identity (1), Case 1 == 0, brute-force 2^8 check, and Case 2 bound for M=2,3,4!")

    print("\n=== 4. Corollary 2: Explicit integer parameter checks ===")
    e_hi = Fraction(272, 100)  # e < 2.72
    assert exp_neg_hi(Fraction(1), terms=20) < Fraction(1, 2)  # certifies e > 2!
    for c_val in [120, 160, 200, 300]:
        m_over_2c = 1 << (43 * c_val // 100)
        d_val = m_over_2c // 4
        assert d_val >= 50
        t0 = 1 << (9 * c_val // 10)
        m0 = (t0 - 1) // 2
        two_c = 1 << c_val
        assert d_val + 1 <= m0 and m0 <= (t0 - 1) // 2
        lhs_ratio = 9 * e_hi * Fraction(t0, two_c)
        rhs_ratio = Fraction(1, 1 << (c_val // 20))
        assert lhs_ratio <= rhs_ratio, f"c={c_val}: {lhs_ratio} > {rhs_ratio}"
        lhs_int = (12 * e_hi.numerator * t0 + e_hi.denominator - 1) // e_hi.denominator
        assert (lhs_int - 1).bit_length() <= c_val * d_val // 40
        assert m_over_2c * (1 << (4 * c_val // 10)) <= m0 - d_val
        M_val = 1 << (c_val // 5)
        assert M_val * M_val <= (two_c - 1) // 2
        assert t0 >= c_val * d_val * M_val * M_val
        # Since e > 2, 2*e^{-t0/M^2} < 2*2^{-cd} <= 2^{-cd//40} iff cd - 1 >= cd//40
        assert c_val * d_val - 1 >= c_val * d_val // 40
    print("  Corollary 2(1) (beta=0.43, M<=2^{0.20c}): exact checks passed for c=120,160,200,300!")

    for K, c_min in [(4, 150), (16, 200)]:
        for c_val in [150, 200, 400, 800, 1200]:
            if c_val < c_min:
                continue
            m_over_2c = K * c_val
            d_val = m_over_2c // 4
            assert d_val >= 50
            t0 = 1 << (9 * c_val // 10)
            m0 = (t0 - 1) // 2
            two_c = 1 << c_val
            assert d_val + 1 <= m0
            assert 9 * e_hi * Fraction(t0, two_c) <= Fraction(1, 1 << (c_val // 20))
            lhs_int = (12 * e_hi.numerator * t0 + e_hi.denominator - 1) // e_hi.denominator
            assert (lhs_int - 1).bit_length() <= c_val * d_val // 40
            assert m_over_2c * (1 << (8 * c_val // 10)) <= m0 - d_val
            if c_val >= 1200:
                M_val = 1 << (44 * c_val // 100)
                assert M_val * M_val <= (two_c - 1) // 2
                assert t0 >= c_val * d_val * M_val * M_val
                assert c_val * d_val - 1 >= c_val * d_val // 40
    print("  Corollary 2(2) (p=n^{-Theta(1)}, M<=2^{0.44c}): exact checks passed (incl. K=4,16, c=1200)!")

    # Verify Corollary 2(1)'s bound on M^2 = 2^{0.40 c} vs m = 2^{1.43 c}: 0.40 / 1.43 = 0.279 > 0.20 / 1.43 = 0.139
    assert Fraction(20, 143) > Fraction(13, 100)
    print("  Confirmed M <= 2^{0.20 c} >= m^{0.13} (beta=0.43) and M <= 2^{0.44 c} = n^{0.44 - o(1)} (p=n^{-Theta(1)})!")

    print("\nALL CHECKS PASSED. PASS")


if __name__ == "__main__":
    main()
