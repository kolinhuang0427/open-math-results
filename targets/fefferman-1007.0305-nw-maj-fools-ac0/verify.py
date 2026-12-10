"""Pure-stdlib exact-arithmetic verification suite for PROOF.md
(Fefferman-Umans 2010 Conjecture 1 / FSUV 2013 Conjecture 2.6).

Uses ONLY exact `int` and `fractions.Fraction` arithmetic (zero `float`,
zero `complex`, zero `/` (`ast.Div`), zero negative `ast.Pow`, zero `random`,
zero `math`). Verified via a built-in self-AST purity audit (Suite 7).
"""

import ast
from fractions import Fraction
import itertools
from pathlib import Path


def frac_div(a, b):
    """Exact rational division without using the `/` (ast.Div) operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    assert fb != 0, "division by zero"
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def frac_pow_nonneg(x, k):
    """Exact nonnegative integer power of a Fraction."""
    assert isinstance(k, int) and k >= 0
    return (x if isinstance(x, Fraction) else Fraction(x)) ** k


def exp_rational_bounds(x, terms=18):
    """Certified rational [lo, hi] interval containing exp(x) for |x| <= 2.

    For x >= 0: partial sum S_N < exp(x) < S_N + 2 * x^N / N! (when x <= N/2).
    For x < 0: compute bounds for exp(-x) and invert.
    """
    fx = x if isinstance(x, Fraction) else Fraction(x)
    if fx < 0:
        lo_pos, hi_pos = exp_rational_bounds(-fx, terms=terms)
        return frac_div(1, hi_pos), frac_div(1, lo_pos)
    assert fx <= 2
    s = Fraction(0)
    fact = 1
    p = Fraction(1)
    for k in range(terms):
        if k > 0:
            fact *= k
            p *= fx
        s += frac_div(p, fact)
    fact *= terms
    p *= fx
    rem_hi = 2 * frac_div(p, fact)
    return s, s + rem_hi


# ---------------------------------------------------------------------------
# Suite 1: Lemma 4.2 — Exact Jacobi two-copy seed trit identities & ratios
# ---------------------------------------------------------------------------
def suite1_jacobi_two_copy():
    max_r_star = Fraction(0)
    max_r_plus = Fraction(0)
    max_r_minus = Fraction(0)
    x_grid = [Fraction(k, 25) for k in range(-24, 25)] + [
        Fraction(-999, 1000),
        Fraction(999, 1000),
        Fraction(-1, 1000),
        Fraction(1, 1000),
    ]
    b_grid = [Fraction(k, 25) for k in range(1, 26)] + [
        Fraction(1, 1000),
        Fraction(999, 1000),
    ]
    for x in x_grid:
        one_m_x2 = 1 - x * x
        for b in b_grid:
            p_star = Fraction(1, 2) * one_m_x2 * b
            p_plus = frac_div(1 + x, 2) - Fraction(1, 4) * one_m_x2 * b
            p_minus = frac_div(1 - x, 2) - Fraction(1, 4) * one_m_x2 * b

            # Simplex membership and exact expectation
            assert p_star > 0 and p_plus > 0 and p_minus > 0
            assert p_star + p_plus + p_minus == 1
            assert p_plus - p_minus == x

            # Terminal values at b = 1
            if b == 1:
                assert p_plus == frac_pow_nonneg(frac_div(1 + x, 2), 2)
                assert p_minus == frac_pow_nonneg(frac_div(1 - x, 2), 2)
                assert p_star == frac_div(one_m_x2, 2)

            # Exact Kolmogorov zero-drift PDE: d/ds + (1/2)(1 - x^2) d^2/dx^2 = 0
            # (with d(beta)/ds = +beta)
            assert p_star + Fraction(1, 2) * one_m_x2 * (-b) == 0
            assert (-Fraction(1, 4) * one_m_x2 * b) + Fraction(1, 2) * one_m_x2 * (
                Fraction(1, 2) * b
            ) == 0

            # Exact x-derivatives & global ratio bounds
            dp_star = -x * b
            dp_plus = frac_div(1 + x * b, 2)
            dp_minus = frac_div(-1 + x * b, 2)
            assert dp_star + dp_plus + dp_minus == 0

            r_star = frac_div(one_m_x2 * abs(dp_star), p_star)
            r_plus = frac_div(one_m_x2 * abs(dp_plus), p_plus)
            r_minus = frac_div(one_m_x2 * abs(dp_minus), p_minus)
            assert r_star <= 2
            assert r_plus <= 4
            assert r_minus <= 4
            if r_star > max_r_star:
                max_r_star = r_star
            if r_plus > max_r_plus:
                max_r_plus = r_plus
            if r_minus > max_r_minus:
                max_r_minus = r_minus

    # Also check exact boundary points x in {-1, +1}
    for x in (Fraction(-1), Fraction(1)):
        for b in (Fraction(1, 10), Fraction(1)):
            p_star = Fraction(1, 2) * (1 - x * x) * b
            p_plus = frac_div(1 + x, 2) - Fraction(1, 4) * (1 - x * x) * b
            p_minus = frac_div(1 - x, 2) - Fraction(1, 4) * (1 - x * x) * b
            assert p_star == 0
            assert p_plus + p_minus == 1
            assert p_plus == (1 if x == 1 else 0)
            assert p_minus == (1 if x == -1 else 0)

    assert max_r_star < 2 and max_r_plus < 4 and max_r_minus < 4
    print(
        f"[Suite 1 PASS] Lemma 4.2 Jacobi two-copy identities & ratios "
        f"(max star={max_r_star}, max +={max_r_plus}, max -={max_r_minus})"
    )


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2.2 — Three-point simplex decomposition & Hessian identity
# ---------------------------------------------------------------------------
def simplex_decompose(p_dict):
    items = sorted(p_dict.items(), key=lambda kv: (-kv[1], kv[0]))
    (a, pa), (b, pb), (c, pc) = items
    if pa >= Fraction(1, 2):
        w_ab = 2 * pb
        w_ac = 2 * pc
        w_a = 1 - 2 * pb - 2 * pc
        decomp = [((a, b), w_ab), ((a, c), w_ac), ((a,), w_a)]
    else:
        w_ab = pa + pb - pc
        w_ac = pa + pc - pb
        w_bc = pb + pc - pa
        decomp = [((a, b), w_ab), ((a, c), w_ac), ((b, c), w_bc)]
    assert sum(w for _, w in decomp) == 1
    assert all(w >= 0 for _, w in decomp)
    marg = {"+": Fraction(0), "-": Fraction(0), "*": Fraction(0)}
    for supp, w in decomp:
        for sym in supp:
            marg[sym] += frac_div(w, len(supp))
    assert marg == p_dict
    w_map = dict(decomp)
    assert w_map[(a, b)] >= Fraction(2, 3) * pb
    assert w_map[(a, c)] >= pc
    return a, b, c, decomp, w_map


def suite2_simplex_hessian():
    # Dense grid over interior of Delta_2 with denominator 20
    checked = 0
    for i in range(1, 20):
        for j in range(1, 20 - i):
            k = 20 - i - j
            p = {"+": Fraction(i, 20), "-": Fraction(j, 20), "*": Fraction(k, 20)}
            simplex_decompose(p)
            checked += 1
    assert checked == 171

    # Verify exact pivot-elimination identity for any 3x3 zero-row/col-sum covariance C
    # and arbitrary 3x3 Hessian g
    syms = ("+", "-", "*")
    g = {
        ("+", "+"): Fraction(3),
        ("+", "-"): Fraction(-2),
        ("+", "*"): Fraction(5),
        ("-", "+"): Fraction(7),
        ("-", "-"): Fraction(1),
        ("-", "*"): Fraction(-4),
        ("*", "+"): Fraction(2),
        ("*", "-"): Fraction(6),
        ("*", "*"): Fraction(-3),
    }
    # Build general 3x3 matrix C with row sums 0 and col sums 0 from free 2x2 block
    C_free = {("-", "-"): Fraction(2, 7), ("-", "*"): Fraction(-3, 5), ("*", "-"): Fraction(4, 11), ("*", "*"): Fraction(1, 3)}
    C = {}
    for al in ("-", "*"):
        for be in ("-", "*"):
            C[(al, be)] = C_free[(al, be)]
    for al in ("-", "*"):
        C[(al, "+")] = -(C[(al, "-")] + C[(al, "*")])
    for be in ("-", "*"):
        C[("+", be)] = -(C[("-", be)] + C[("*", be)])
    C[("+", "+")] = -(C[("+", "-")] + C[("+", "*")])
    lhs = sum(g[(al, be)] * C[(al, be)] for al in syms for be in syms)
    for au in syms:
        for av in syms:
            rem_u = [s for s in syms if s != au]
            rem_v = [s for s in syms if s != av]
            rhs = sum(
                (g[(al, be)] - g[(al, av)] - g[(au, be)] + g[(au, av)]) * C[(al, be)]
                for al in rem_u
                for be in rem_v
            )
            assert lhs == rhs

    # Verify exact 3-coordinate Boolean-restriction Hessian reconstruction on G: {+,-,*}^3 -> {0,1}
    G = {}
    for idx, rho in enumerate(itertools.product(syms, repeat=3)):
        G[rho] = 1 if ((idx * 17 + 5) % 3 == 0) else 0
    ps = [
        {"+": Fraction(9, 20), "-": Fraction(7, 20), "*": Fraction(4, 20)},   # Case 2 (<1/2)
        {"+": Fraction(13, 20), "-": Fraction(5, 20), "*": Fraction(2, 20)},  # Case 1 (>=1/2)
        {"+": Fraction(2, 20), "-": Fraction(11, 20), "*": Fraction(7, 20)},  # Case 1 (>=1/2)
    ]
    decomps = [simplex_decompose(p) for p in ps]

    def eval_G_tilde(p_list):
        tot = Fraction(0)
        for rho, val in G.items():
            if val:
                prod = Fraction(1)
                for u in range(3):
                    prod *= p_list[u][rho[u]]
                tot += prod
        return tot

    # Check all pairs (u < v) and all (alpha, beta) in {b_u, c_u} x {b_v, c_v}
    for u, v in ((0, 1), (0, 2), (1, 2)):
        au, bu, cu, dec_u, wu = decomps[u]
        av, bv, cv, dec_v, wv = decomps[v]
        for al in (bu, cu):
            for be in (bv, cv):
                # Direct Delta_{u,v} G_tilde
                def set_uv(su, sv):
                    p2 = list(ps)
                    p2[u] = {s: (Fraction(1) if s == su else Fraction(0)) for s in syms}
                    p2[v] = {s: (Fraction(1) if s == sv else Fraction(0)) for s in syms}
                    return eval_G_tilde(p2)

                delta_exact = set_uv(al, be) - set_uv(al, av) - set_uv(au, be) + set_uv(au, av)
                assert abs(delta_exact) <= 2

                # Reconstruct via E_omega[ 1[w_u=(au,al), w_v=(av,be)] * G_hat_omega({u,v}) ]
                exp_val = Fraction(0)
                for (su_supp, w0), (sv_supp, w1), (sw_supp, w2) in itertools.product(
                    decomps[0][3], decomps[1][3], decomps[2][3]
                ):
                    supps = [su_supp, sv_supp, sw_supp]
                    prob_w = w0 * w1 * w2
                    if supps[u] != (au, al) or supps[v] != (av, be):
                        continue
                    # Compute G_hat_omega({u, v}) over z in {-1, +1}^3
                    ghat = Fraction(0)
                    for z in itertools.product((-1, 1), repeat=3):
                        rho = []
                        for idx_c in range(3):
                            sp = supps[idx_c]
                            if len(sp) == 1:
                                rho.append(sp[0])
                            else:
                                rho.append(sp[0] if z[idx_c] == -1 else sp[1])
                        ghat += G[tuple(rho)] * z[u] * z[v]
                    ghat = frac_div(ghat, 8)
                    exp_val += prob_w * ghat
                assert exp_val == wu[(au, al)] * wv[(av, be)] * Fraction(1, 4) * delta_exact

    print(f"[Suite 2 PASS] Lemma 2.2 simplex decomposition ({checked} pts) & exact 3-var Hessian identity")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2.1 — Exact L_{1,1}, L_{1,2}, granularity, and rational constants
# ---------------------------------------------------------------------------
def suite3_fourier_l12():
    n = 4
    pts = list(itertools.product((-1, 1), repeat=n))

    # Diverse concrete Boolean functions on {-1, +1}^4
    funcs = [
        ("AND_4", {x: (1 if all(b == 1 for b in x) else 0) for x in pts}),
        ("OR_4", {x: (1 if any(b == 1 for b in x) else 0) for x in pts}),
        ("PARITY_4", {x: (1 if (x[0] * x[1] * x[2] * x[3] == 1) else 0) for x in pts}),
        ("MAJ_4_ge", {x: (1 if sum(x) >= 0 else 0) for x in pts}),
        ("TRIBES_2x2", {x: (1 if ((x[0] == 1 and x[1] == 1) or (x[2] == 1 and x[3] == 1)) else 0) for x in pts}),
    ]
    for seed in range(20):
        funcs.append(
            (
                f"PSEUDO_{seed}",
                {
                    x: ((sum((i + 1) * (1 if x[i] == 1 else 0) for i in range(n)) * 13 + seed * 7) % 5) % 2
                    for x in pts
                },
            )
        )

    for _, f in funcs:
        # Exact Walsh-Hadamard transform
        fhat = {}
        for r in range(n + 1):
            for S in itertools.combinations(range(n), r):
                acc = 0
                for x in pts:
                    chi = 1
                    for idx in S:
                        chi *= x[idx]
                    acc += f[x] * chi
                fhat[S] = Fraction(acc, 2 ** n)

        # Verify pointwise discrete derivative granularity
        for u in range(n):
            for x in pts:
                xp = list(x)
                xm = list(x)
                xp[u] = 1
                xm[u] = -1
                du = Fraction(f[tuple(xp)] - f[tuple(xm)], 2)
                assert abs(du) <= 2 * du * du
        for u, v in itertools.combinations(range(n), 2):
            for x in pts:
                def ev(bu, bv):
                    y = list(x)
                    y[u] = bu
                    y[v] = bv
                    return f[tuple(y)]
                duv = Fraction(ev(1, 1) - ev(1, -1) - ev(-1, 1) + ev(-1, -1), 4)
                assert abs(duv) <= 4 * duv * duv

        # Exact tail weights and summation-by-parts
        W_ge = {
            k: sum(fhat[T] * fhat[T] for T in fhat if len(T) >= k)
            for k in range(1, n + 1)
        }
        assert sum(W_ge[k] for k in range(1, n + 1)) == sum(
            len(T) * fhat[T] * fhat[T] for T in fhat
        )
        assert sum((k - 1) * W_ge[k] for k in range(2, n + 1)) == sum(
            Fraction(len(T) * (len(T) - 1), 2) * fhat[T] * fhat[T] for T in fhat
        )
        l11 = sum(abs(fhat[S]) for S in fhat if len(S) == 1)
        l12 = sum(abs(fhat[S]) for S in fhat if len(S) == 2)
        assert l11 <= 2 * sum(W_ge[k] for k in range(1, n + 1))
        assert l12 <= 4 * sum((k - 1) * W_ge[k] for k in range(2, n + 1))

    # Certify exact rational bounds 4 / ln(2) < 6 and 8 / (ln 2)^2 < 20
    # Using ln(2) = sum_{k>=1} 1 / (k * 2^k) > partial sum S_20
    ln2_lo = sum(Fraction(1, k * (2 ** k)) for k in range(1, 21))
    assert frac_div(4, ln2_lo) < 6
    assert frac_div(8, ln2_lo * ln2_lo) < 20
    print(f"[Suite 3 PASS] Lemma 2.1 L1,1 & L1,2 granularity, summation-by-parts, and ln(2) constants")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 3.1 & Section 4.2 — Poisson-Binomial exact identities & tilting
# ---------------------------------------------------------------------------
def pb_pmf(qs):
    """Exact PMF of sum of independent Bern(q_k) as list of Fractions of length len(qs)+1."""
    pmf = [Fraction(1)]
    for q in qs:
        nxt = [Fraction(0)] * (len(pmf) + 1)
        one_m_q = 1 - q
        for i, v in enumerate(pmf):
            nxt[i] += v * one_m_q
            nxt[i + 1] += v * q
        pmf = nxt
    return pmf


def suite4_poisson_binomial():
    # 1. Verify exact symmetry t_+ + t_- = l and y^+(0) = y^-(0) for odd & even l
    for ell in (5, 6, 7, 8, 9, 10, 15, 16):
        pmf_unif = pb_pmf([Fraction(1, 2)] * ell)
        for theta in (2, 4, 6):
            if theta >= ell:
                continue
            t_plus = (ell + theta) // 2 + 1
            t_minus = -((-(ell - theta)) // 2) - 1  # ceil((ell - theta)/2) - 1
            assert t_plus + t_minus == ell
            assert t_plus - t_minus >= theta
            y_plus_0 = sum(pmf_unif[k] for k in range(t_plus, ell + 1))
            y_minus_0 = sum(pmf_unif[k] for k in range(0, t_minus + 1))
            assert y_plus_0 == y_minus_0

    # 2. Verify exact partial derivatives of y^+, y^-, and binary y (odd & even l, arbitrary tau_i)
    for ell, taus in ((7, [Fraction(0)]), (8, [Fraction(-1), Fraction(0), Fraction(1, 3), Fraction(1)])):
        x_vec = [Fraction(2 * k - ell, 2 * ell + 3) for k in range(ell)]
        signs = [1 if (k % 3 != 0) else -1 for k in range(ell)]
        theta = 2
        t_plus = (ell + theta) // 2 + 1
        t_minus = -((-(ell - theta)) // 2) - 1

        def eval_y_trits(xv):
            qs = [frac_div(1 + signs[k] * xv[k], 2) for k in range(ell)]
            pmf = pb_pmf(qs)
            yp = sum(pmf[k] for k in range(t_plus, ell + 1))
            ym = sum(pmf[k] for k in range(0, t_minus + 1))
            ys = 1 - yp - ym
            return yp, ym, ys, pmf

        def eval_y_bin(xv, tau):
            qs = [frac_div(1 + signs[k] * xv[k], 2) for k in range(ell)]
            pmf = pb_pmf(qs)
            if ell % 2 == 1:
                p_ge = sum(pmf[k] for k in range((ell + 1) // 2, ell + 1))
                return 2 * p_ge - 1, pmf
            else:
                p_gt = sum(pmf[k] for k in range(ell // 2 + 1, ell + 1))
                p_eq = pmf[ell // 2]
                return 2 * p_gt + (1 + tau) * p_eq - 1, pmf

        for j in range(ell):
            qs_minus_j = [frac_div(1 + signs[k] * x_vec[k], 2) for k in range(ell) if k != j]
            pmf_mj = pb_pmf(qs_minus_j)
            xp = list(x_vec)
            xm = list(x_vec)
            xp[j] = Fraction(1)
            xm[j] = Fraction(-1)

            yp1, ym1, ys1, _ = eval_y_trits(xp)
            yp0, ym0, ys0, _ = eval_y_trits(xm)
            # Since multilinear in x_j, exact partial derivative = (f(1) - f(-1)) / 2
            assert frac_div(yp1 - yp0, 2) == frac_div(signs[j], 2) * pmf_mj[t_plus - 1]
            assert frac_div(ym1 - ym0, 2) == -frac_div(signs[j], 2) * pmf_mj[t_minus]
            assert frac_div(ys1 - ys0, 2) == -frac_div(yp1 - yp0, 2) - frac_div(ym1 - ym0, 2)

            for tau in taus:
                yb1, _ = eval_y_bin(xp, tau)
                yb0, _ = eval_y_bin(xm, tau)
                yb_cur, pmf_cur = eval_y_bin(x_vec, tau)
                if ell % 2 == 1:
                    expected_d = signs[j] * pmf_mj[(ell - 1) // 2]
                    assert frac_div(yb1 - yb0, 2) == expected_d
                else:
                    expected_d = signs[j] * (
                        frac_div(1 + tau, 2) * pmf_mj[ell // 2 - 1]
                        + frac_div(1 - tau, 2) * pmf_mj[ell // 2]
                    )
                    assert frac_div(yb1 - yb0, 2) == expected_d
                    # Verify even-l lower bound on 1 - |y_i|
                    p_gt = sum(pmf_cur[k] for k in range(ell // 2 + 1, ell + 1))
                    p_lt = sum(pmf_cur[k] for k in range(0, ell // 2))
                    assert 1 - abs(yb_cur) >= 2 * min(p_gt, p_lt)

    # 3. Verify certified rational constants used in Lemma 3.1:
    #    1/5 < e^{-3/2}, e^{3/2} < 5, 10*e < 28, (2*pi*e)^{-1/2} > 1/5 (i.e. 2*pi*e < 25)
    e1_lo, e1_hi = exp_rational_bounds(Fraction(1))
    e32_lo, e32_hi = exp_rational_bounds(Fraction(3, 2))
    em32_lo, em32_hi = exp_rational_bounds(Fraction(-3, 2))
    assert em32_lo > Fraction(1, 5)
    assert e32_hi < Fraction(5)
    assert 10 * e1_hi < 28
    pi_hi = Fraction(355, 113)  # well-known upper bound pi < 355/113
    assert 2 * pi_hi * e1_hi < 25  # => 1 / sqrt(2*pi*e) > 1/5

    # 4. Verify variance distortion 1/5 * sigma0^2 <= g'(eta) <= 5 * sigma0^2 for |eta| <= 1/2
    qs_test = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(7, 10), Fraction(9, 10), Fraction(0), Fraction(1)]
    sigma0_sq = sum(q * (1 - q) for q in qs_test)
    for eta in (Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4), Fraction(1, 2)):
        e_lo, e_hi = exp_rational_bounds(eta)
        # Bound each term q(1-q) e^eta / (1 - q + q e^eta)^2 using interval arithmetic
        gp_lo = Fraction(0)
        gp_hi = Fraction(0)
        for q in qs_test:
            denom_lo = 1 - q + q * e_lo
            denom_hi = 1 - q + q * e_hi
            gp_lo += frac_div(q * (1 - q) * e_lo, denom_hi * denom_hi)
            gp_hi += frac_div(q * (1 - q) * e_hi, denom_lo * denom_lo)
        assert gp_lo >= Fraction(1, 5) * sigma0_sq
        assert gp_hi <= 5 * sigma0_sq

    print("[Suite 4 PASS] Lemma 3.1 & Section 4.2 Poisson-Binomial identities, even/odd ties, & tilting constants")


# ---------------------------------------------------------------------------
# Suite 5: Lemmas 6.1 & 6.2 — Stage-splitting & exhaustive Razborov injection
# ---------------------------------------------------------------------------
def term_status(term, rho):
    alive = []
    for v, val in term:
        if rho[v] == 0:
            alive.append(v)
        elif rho[v] != val:
            return ("falsified", None)
    if not alive:
        return ("satisfied", None)
    return ("alive", alive)


def suite5_splitting_and_razborov():
    # Part A: Exact stage-splitting distribution identity for d+1 in {2, 3, 4} with uneven q_X != q_Y
    for stages, qs_stage in (
        (2, [Fraction(1, 4), Fraction(1, 3)]),
        (3, [Fraction(1, 3), Fraction(1, 2)]),
        (4, [Fraction(1, 2), Fraction(1, 3)]),
    ):
        for q_s in qs_stage:
            q_tot = frac_pow_nonneg(q_s, stages)
            pk = [
                frac_div(frac_pow_nonneg(q_s, k - 1) - frac_pow_nonneg(q_s, k), 1 - q_tot)
                for k in range(1, stages + 1)
            ]
            assert sum(pk) == 1 and all(p > 0 for p in pk)
            # Compare joint distributions of cumulative (rho_1, ..., rho_stages)
            dist_indep = {("*",) * stages: frac_pow_nonneg(q_s, stages)}
            dist_split = {("*",) * stages: q_tot}
            for k in range(1, stages + 1):
                for b in ("+", "-"):
                    seq = ("*",) * (k - 1) + (b,) * (stages - k + 1)
                    dist_indep[seq] = frac_pow_nonneg(q_s, k - 1) * frac_div(1 - q_s, 2)
                    dist_split[seq] = frac_div(1 - q_tot, 2) * pk[k - 1]
            assert dist_indep == dist_split
            assert sum(dist_indep.values()) == 1

    # Part B: Exhaustive verification of uneven-q Razborov encoding/decoding injection
    # Concrete 2-DNF on n=6 variables, D=2, w=2
    n = 6
    w = 2
    D = 2
    terms = [
        ((0, 1), (1, 1)),
        ((1, -1), (2, 1)),
        ((2, -1), (3, 1)),
        ((0, -1), (4, 1)),
        ((3, -1), (5, 1)),
        ((4, -1), (5, -1)),
        ((0, 1), (3, -1)),
        ((2, 1), (4, 1)),
    ]
    q_vec = [
        Fraction(1, 80),
        Fraction(1, 60),
        Fraction(1, 50),
        Fraction(1, 40),
        Fraction(1, 100),
        Fraction(1, 45),
    ]
    q_max = max(q_vec)
    assert q_max == Fraction(1, 40)

    def prob_rho(rho):
        p = Fraction(1)
        for u in range(n):
            p *= q_vec[u] if rho[u] == 0 else frac_div(1 - q_vec[u], 2)
        return p

    def first_bad_branch(rho):
        # Find lexicographically first CDT branch reaching length >= D + 1
        # Returns None if depth <= D, else list of (term_idx, U_a, sigma_a) truncated to total size D+1
        def dfs(cur_rho, depth, start_idx, trace):
            found = None
            for idx in range(start_idx, len(terms)):
                st, alive = term_status(terms[idx], cur_rho)
                if st == "satisfied":
                    return None
                if st == "alive":
                    found = (idx, alive)
                    break
            if found is None:
                return None
            idx, alive = found
            td = dict(terms[idx])
            if depth + len(alive) >= D + 1:
                need = D + 1 - depth
                u_trunc = alive[:need]
                # Lexicographically first assignment on u_trunc: all -1
                sig_trunc = tuple(-1 for _ in u_trunc)
                return trace + [(idx, tuple(u_trunc), sig_trunc)]
            for bits in itertools.product((-1, 1), repeat=len(alive)):
                if all(td[v] == b for v, b in zip(alive, bits)):
                    continue  # satisfied -> 1-leaf
                nxt_rho = list(cur_rho)
                for v, b in zip(alive, bits):
                    nxt_rho[v] = b
                res = dfs(nxt_rho, depth + len(alive), idx + 1, trace + [(idx, tuple(alive), bits)])
                if res is not None:
                    return res
            return None

        return dfs(list(rho), 0, 0, [])

    def encode_razborov(rho, trace):
        rho_p = list(rho)
        advice = []
        for idx, u_blk, sig_blk in trace:
            td = dict(terms[idx])
            t_vars = [v for v, _ in terms[idx]]
            for pos_in_blk, (v, sb) in enumerate(zip(u_blk, sig_blk)):
                rho_p[v] = td[v]  # satisfying value beta(v)
                pos_in_term = t_vars.index(v)
                is_last = 1 if pos_in_blk == len(u_blk) - 1 else 0
                advice.append((pos_in_term, is_last, sb))
        assert len(advice) == D + 1
        return tuple(rho_p), tuple(advice)

    def decode_razborov(rho_p, advice):
        cur_rho = list(rho_p)
        u_all = []
        start_idx = 0
        pos = 0
        while pos < len(advice):
            # Find first term >= start_idx not falsified by cur_rho
            idx = None
            for j in range(start_idx, len(terms)):
                st, _ = term_status(terms[j], cur_rho)
                if st != "falsified":
                    idx = j
                    break
            assert idx is not None
            t_vars = [v for v, _ in terms[idx]]
            u_blk = []
            sig_blk = []
            while True:
                pos_in_term, is_last, sb = advice[pos]
                pos += 1
                v = t_vars[pos_in_term]
                u_blk.append(v)
                sig_blk.append(sb)
                if is_last == 1:
                    break
            for v, sb in zip(u_blk, sig_blk):
                cur_rho[v] = sb
                u_all.append(v)
            start_idx = idx + 1
        rho_rec = list(rho_p)
        for v in u_all:
            rho_rec[v] = 0
        return tuple(rho_rec)

    seen_encodings = set()
    bad_prob = Fraction(0)
    bad_count = 0
    for rho in itertools.product((-1, 0, 1), repeat=n):
        tr = first_bad_branch(rho)
        if tr is not None:
            bad_count += 1
            bad_prob += prob_rho(rho)
            enc = encode_razborov(rho, tr)
            assert enc not in seen_encodings, "Razborov encoding not injective!"
            seen_encodings.add(enc)
            rec = decode_razborov(enc[0], enc[1])
            assert rec == rho, f"Decoding failed: {rec} != {rho}"
            # Check exact per-instance probability ratio
            ratio = frac_div(prob_rho(rho), prob_rho(enc[0]))
            assert ratio <= frac_pow_nonneg(frac_div(2 * q_max, 1 - q_max), D + 1)

    assert bad_count > 0
    bound = frac_pow_nonneg(10 * q_max * w, D + 1)
    assert bad_prob <= bound
    print(
        f"[Suite 5 PASS] Lemmas 6.1-6.2 stage-splitting & exhaustive Razborov injection "
        f"(bad={bad_count}/729, all decoded uniquely, Pr[Bad]={bad_prob} <= {bound})"
    )


# ---------------------------------------------------------------------------
# Suite 6: Lemma 6.3 — Exhaustive soundness & CDT equivalence of G_kappa
# ---------------------------------------------------------------------------
def eval_circuit(gate, assign):
    kind = gate[0]
    if kind == "lit":
        _, v, s = gate
        return 1 if assign[v] == s else 0
    if kind == "OR":
        return 1 if any(eval_circuit(ch, assign) == 1 for ch in gate[1]) else 0
    if kind == "AND":
        return 1 if all(eval_circuit(ch, assign) == 1 for ch in gate[1]) else 0
    raise ValueError(kind)


def is_constant_under(gate, rho):
    stars = [i for i, v in enumerate(rho) if v == 0]
    vals = set()
    for bits in itertools.product((-1, 1), repeat=len(stars)):
        a = list(rho)
        for idx, b in zip(stars, bits):
            a[idx] = b
        vals.add(eval_circuit(gate, a))
        if len(vals) == 2:
            return False
    return True


def build_cdt_ref(terms, rho, active_val, D):
    leaves = {}
    bad = [False]

    def rec(cur_rho, cur_pi, start_idx):
        found = None
        for idx in range(start_idx, len(terms)):
            st, alive = term_status(terms[idx], cur_rho)
            if st == "satisfied":
                leaves[frozenset(cur_pi.items())] = active_val
                return
            if st == "alive":
                found = (idx, alive)
                break
        if found is None:
            leaves[frozenset(cur_pi.items())] = 1 - active_val
            return
        idx, alive = found
        if len(cur_pi) + len(alive) > D:
            bad[0] = True
            return
        td = dict(terms[idx])
        for bits in itertools.product((-1, 1), repeat=len(alive)):
            nxt_rho = list(cur_rho)
            nxt_pi = dict(cur_pi)
            sat = True
            for v, b in zip(alive, bits):
                nxt_rho[v] = b
                nxt_pi[v] = b
                if td[v] != b:
                    sat = False
            if sat:
                leaves[frozenset(nxt_pi.items())] = active_val
            else:
                rec(nxt_rho, nxt_pi, idx + 1)

    rec(list(rho), {}, 0)
    return bad[0], leaves


def parallel_witness_layer(all_cands, present_bits, rho_k, active_val, D):
    """Evaluates the exact parallel-witness predicates IsLeaf_{v,pi,b} and Bad_v
    from Section 6.3 (no short-circuiting across candidate terms)."""
    m_c = len(all_cands)

    def falsified_or_absent(j, rho_ext):
        if present_bits[j] == 0:
            return True
        st, _ = term_status(all_cands[j], rho_ext)
        return st == "falsified"

    def range_ok(lo, hi, rho_ext):
        return all(falsified_or_absent(j, rho_ext) for j in range(lo, hi))

    bad_out = False
    leaves_active = set()
    leaves_inactive = set()

    def enum_tuples(prev_i, rho_ext, cur_pi):
        nonlocal bad_out
        if range_ok(prev_i + 1, m_c, rho_ext):
            leaves_inactive.add(frozenset(cur_pi.items()))
        for i in range(prev_i + 1, m_c):
            if present_bits[i] == 0:
                continue
            if not range_ok(prev_i + 1, i, rho_ext):
                continue
            st, alive = term_status(all_cands[i], rho_ext)
            if st == "falsified":
                continue
            if st == "satisfied":
                leaves_active.add(frozenset(cur_pi.items()))
                continue
            if len(cur_pi) + len(alive) > D:
                bad_out = True
                continue
            td = dict(all_cands[i])
            for bits in itertools.product((-1, 1), repeat=len(alive)):
                nxt_rho = list(rho_ext)
                nxt_pi = dict(cur_pi)
                sat = True
                for v, b in zip(alive, bits):
                    nxt_rho[v] = b
                    nxt_pi[v] = b
                    if td[v] != b:
                        sat = False
                if sat:
                    leaves_active.add(frozenset(nxt_pi.items()))
                else:
                    enum_tuples(i, nxt_rho, nxt_pi)

    enum_tuples(-1, list(rho_k), {})
    # Cross-check exact equivalence with reference CDT on the active terms
    active_terms = [all_cands[j] for j in range(m_c) if present_bits[j] == 1]
    bad_ref, leaves_ref = build_cdt_ref(active_terms, rho_k, active_val, D)
    assert bad_out == bad_ref
    if not bad_ref:
        act_ref = {k for k, v in leaves_ref.items() if v == active_val}
        inact_ref = {k for k, v in leaves_ref.items() if v == 1 - active_val}
        assert leaves_active == act_ref
        assert leaves_inactive == inact_ref
    return bad_out, leaves_active, leaves_inactive


def suite6_certificate_soundness():
    # Test 1: Depth-2 balanced circuit (OR of 4 ANDs) on n=6 variables, D=2
    n2 = 6
    D2 = 2
    t1 = ("AND", [("lit", 0, 1), ("lit", 1, 1)])
    t2 = ("AND", [("lit", 2, 1), ("lit", 3, -1)])
    t3 = ("AND", [("lit", 4, 1), ("lit", 5, 1)])
    t4 = ("AND", [("lit", 0, -1), ("lit", 2, -1), ("lit", 4, -1)])
    C2 = ("OR", [t1, t2, t3, t4])
    ones2 = sum(eval_circuit(C2, a) for a in itertools.product((-1, 1), repeat=n2))
    assert 0 < ones2 < 2 ** n2

    all_pis2 = []
    for sz in range(D2 + 1):
        for vc in itertools.combinations(range(n2), sz):
            for vals in itertools.product((-1, 1), repeat=sz):
                all_pis2.append(tuple(zip(vc, vals)))

    for kappa in ([1, 2, 1, 3, 2, 3], [1, 1, 2, 2, 3, 3]):
        def proj2(rho, k):
            return tuple(rho[u] if (rho[u] != 0 and kappa[u] <= k) else 0 for u in range(n2))

        g0_cnt = 0
        for rho in itertools.product((-1, 0, 1), repeat=n2):
            rho1, rho2, rho3 = proj2(rho, 1), proj2(rho, 2), rho
            # Layer 1: AND gates (active_val=0)
            l1_bads = []
            l1_ones = {}
            for idx, g in enumerate([t1, t2, t3, t4]):
                cands = [((v, -s),) for (_, v, s) in g[1]]  # falsifying literals for AND
                b, _, inact = parallel_witness_layer(cands, [1] * len(cands), rho1, 0, D2)
                l1_bads.append(b)
                l1_ones[idx] = inact
            # Layer 2: OR gate (active_val=1)
            cands = []
            pres = []
            for idx in range(4):
                for pi in all_pis2:
                    cands.append(pi)
                    pres.append(1 if frozenset(pi) in l1_ones[idx] else 0)
            l2_bad, l2_ones, l2_zeros = parallel_witness_layer(cands, pres, rho2, 1, D2)
            # Stage 3: NonConst
            nonconst = False
            for pi_fs in (l2_ones | l2_zeros):
                if all(rho3[v] != -val for v, val in pi_fs) and any(rho3[v] == 0 for v, _ in pi_fs):
                    nonconst = True
                    break
            g_val = 1 if (any(l1_bads) or l2_bad or nonconst) else 0
            if g_val == 0:
                g0_cnt += 1
                assert is_constant_under(C2, rho), f"Depth-2 soundness failure on {rho}"
        assert g0_cnt > 0

    # Test 2: Depth-3 balanced circuits (both OR-AND-OR and AND-OR-AND) on n=5 variables, D=2
    n3 = 5
    D3 = 2
    g1 = ("OR", [("lit", 0, 1), ("lit", 1, 1)])
    g2 = ("OR", [("lit", 2, 1), ("lit", 3, -1)])
    g3 = ("OR", [("lit", 3, 1), ("lit", 4, 1)])
    g4 = ("OR", [("lit", 0, -1), ("lit", 2, -1)])
    g5 = ("OR", [("lit", 1, -1), ("lit", 4, -1)])
    h1 = ("AND", [g1, g2, g3])
    h2 = ("AND", [g4, g5])
    C3_or = ("OR", [h1, h2])
    ones3 = sum(eval_circuit(C3_or, a) for a in itertools.product((-1, 1), repeat=n3))
    assert 0 < ones3 < 2 ** n3

    all_pis3 = []
    for sz in range(D3 + 1):
        for vc in itertools.combinations(range(n3), sz):
            for vals in itertools.product((-1, 1), repeat=sz):
                all_pis3.append(tuple(zip(vc, vals)))

    for kappa in ([1, 2, 1, 3, 4], [1, 1, 2, 3, 4], [2, 1, 3, 1, 4]):
        def proj3(rho, k):
            return tuple(rho[u] if (rho[u] != 0 and kappa[u] <= k) else 0 for u in range(n3))

        g0_cnt = 0
        for rho in itertools.product((-1, 0, 1), repeat=n3):
            rho1, rho2, rho3, rho4 = proj3(rho, 1), proj3(rho, 2), proj3(rho, 3), rho
            # Layer 1: OR gates (active_val=1)
            l1_bads = []
            l1_zeros = {}
            for idx, g in enumerate([g1, g2, g3, g4, g5]):
                cands = [((v, s),) for (_, v, s) in g[1]]
                b, _, inact = parallel_witness_layer(cands, [1] * len(cands), rho1, 1, D3)
                l1_bads.append(b)
                l1_zeros[idx] = inact
            # Layer 2: AND gates (active_val=0)
            l2_specs = [[0, 1, 2], [3, 4]]
            l2_bads = []
            l2_ones = {}
            for idx, chs in enumerate(l2_specs):
                cands = []
                pres = []
                for ci in chs:
                    for pi in all_pis3:
                        cands.append(pi)
                        pres.append(1 if frozenset(pi) in l1_zeros[ci] else 0)
                b, _, inact = parallel_witness_layer(cands, pres, rho2, 0, D3)
                l2_bads.append(b)
                l2_ones[idx] = inact
            # Layer 3: OR gate (active_val=1)
            cands = []
            pres = []
            for ci in (0, 1):
                for pi in all_pis3:
                    cands.append(pi)
                    pres.append(1 if frozenset(pi) in l2_ones[ci] else 0)
            l3_bad, l3_ones, l3_zeros = parallel_witness_layer(cands, pres, rho3, 1, D3)
            # Stage 4: NonConst
            nonconst = False
            for pi_fs in (l3_ones | l3_zeros):
                if all(rho4[v] != -val for v, val in pi_fs) and any(rho4[v] == 0 for v, _ in pi_fs):
                    nonconst = True
                    break
            g_val = 1 if (any(l1_bads) or any(l2_bads) or l3_bad or nonconst) else 0
            if g_val == 0:
                g0_cnt += 1
                assert is_constant_under(C3_or, rho), f"Depth-3 OR-top soundness failure on {rho}"
        assert g0_cnt > 0

    # Test 3: Depth-2 AND-top-gate (CNF: AND of 4 ORs) on n=6 variables, D=2
    c1 = ("OR", [("lit", 0, 1), ("lit", 1, -1)])
    c2 = ("OR", [("lit", 2, 1), ("lit", 3, 1)])
    c3 = ("OR", [("lit", 4, -1), ("lit", 5, 1)])
    c4 = ("OR", [("lit", 0, -1), ("lit", 2, -1), ("lit", 5, -1)])
    C2_and = ("AND", [c1, c2, c3, c4])
    ones2a = sum(eval_circuit(C2_and, a) for a in itertools.product((-1, 1), repeat=n2))
    assert 0 < ones2a < 2 ** n2

    for kappa in ([1, 2, 3, 1, 2, 3],):
        def proj2a(rho, k):
            return tuple(rho[u] if (rho[u] != 0 and kappa[u] <= k) else 0 for u in range(n2))

        g0_cnt = 0
        for rho in itertools.product((-1, 0, 1), repeat=n2):
            rho1, rho2, rho3 = proj2a(rho, 1), proj2a(rho, 2), rho
            l1_bads = []
            l1_zeros = {}
            for idx, g in enumerate([c1, c2, c3, c4]):
                cands = [((v, s),) for (_, v, s) in g[1]]
                b, _, inact = parallel_witness_layer(cands, [1] * len(cands), rho1, 1, D2)
                l1_bads.append(b)
                l1_zeros[idx] = inact
            cands = []
            pres = []
            for idx in range(4):
                for pi in all_pis2:
                    cands.append(pi)
                    pres.append(1 if frozenset(pi) in l1_zeros[idx] else 0)
            l2_bad, l2_zeros, l2_ones = parallel_witness_layer(cands, pres, rho2, 0, D2)
            nonconst = False
            for pi_fs in (l2_ones | l2_zeros):
                if all(rho3[v] != -val for v, val in pi_fs) and any(rho3[v] == 0 for v, _ in pi_fs):
                    nonconst = True
                    break
            g_val = 1 if (any(l1_bads) or l2_bad or nonconst) else 0
            if g_val == 0:
                g0_cnt += 1
                assert is_constant_under(C2_and, rho), f"Depth-2 AND-top soundness failure on {rho}"
        assert g0_cnt > 0

    # Test 4: Depth-3 AND-top-gate (AND of ORs of ANDs) on n=5 variables, D=2
    a1 = ("AND", [("lit", 0, 1), ("lit", 1, 1)])
    a2 = ("AND", [("lit", 2, 1), ("lit", 3, -1)])
    a3 = ("AND", [("lit", 3, 1), ("lit", 4, 1)])
    a4 = ("AND", [("lit", 0, -1), ("lit", 2, -1)])
    a5 = ("AND", [("lit", 1, -1), ("lit", 4, -1)])
    o1 = ("OR", [a1, a2, a3])
    o2 = ("OR", [a4, a5])
    C3_and = ("AND", [o1, o2])
    ones3a = sum(eval_circuit(C3_and, a) for a in itertools.product((-1, 1), repeat=n3))
    assert 0 < ones3a < 2 ** n3

    for kappa in ([1, 2, 1, 3, 4], [2, 1, 3, 1, 4]):
        def proj3a(rho, k):
            return tuple(rho[u] if (rho[u] != 0 and kappa[u] <= k) else 0 for u in range(n3))

        g0_cnt = 0
        for rho in itertools.product((-1, 0, 1), repeat=n3):
            rho1, rho2, rho3, rho4 = proj3a(rho, 1), proj3a(rho, 2), proj3a(rho, 3), rho
            # Layer 1: AND gates (active_val=0)
            l1_bads = []
            l1_ones = {}
            for idx, g in enumerate([a1, a2, a3, a4, a5]):
                cands = [((v, -s),) for (_, v, s) in g[1]]
                b, _, inact = parallel_witness_layer(cands, [1] * len(cands), rho1, 0, D3)
                l1_bads.append(b)
                l1_ones[idx] = inact
            # Layer 2: OR gates (active_val=1)
            l2_specs = [[0, 1, 2], [3, 4]]
            l2_bads = []
            l2_zeros = {}
            for idx, chs in enumerate(l2_specs):
                cands = []
                pres = []
                for ci in chs:
                    for pi in all_pis3:
                        cands.append(pi)
                        pres.append(1 if frozenset(pi) in l1_ones[ci] else 0)
                b, _, inact = parallel_witness_layer(cands, pres, rho2, 1, D3)
                l2_bads.append(b)
                l2_zeros[idx] = inact
            # Layer 3: AND gate (active_val=0)
            cands = []
            pres = []
            for ci in (0, 1):
                for pi in all_pis3:
                    cands.append(pi)
                    pres.append(1 if frozenset(pi) in l2_zeros[ci] else 0)
            l3_bad, l3_zeros, l3_ones = parallel_witness_layer(cands, pres, rho3, 0, D3)
            nonconst = False
            for pi_fs in (l3_ones | l3_zeros):
                if all(rho4[v] != -val for v, val in pi_fs) and any(rho4[v] == 0 for v, _ in pi_fs):
                    nonconst = True
                    break
            g_val = 1 if (any(l1_bads) or any(l2_bads) or l3_bad or nonconst) else 0
            if g_val == 0:
                g0_cnt += 1
                assert is_constant_under(C3_and, rho), f"Depth-3 AND-top soundness failure on {rho}"
        assert g0_cnt > 0

    print("[Suite 6 PASS] Lemma 6.3 exhaustive depth-2 & depth-3 (OR-top & AND-top) G_kappa soundness & CDT match")


# ---------------------------------------------------------------------------
# Suite 7: Self-AST Purity Audit
# ---------------------------------------------------------------------------
def suite7_ast_purity():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(Path(__file__).name))
    banned_imports = {"math", "cmath", "decimal", "random", "numpy", "scipy", "statistics"}
    banned_calls = {"float", "complex", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root not in banned_imports, f"Banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                assert root not in banned_imports, f"Banned import-from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, ast.Div), "Disallowed ast.Div (/) operator"
            if isinstance(node.op, ast.Pow):
                # Reject negative integer exponents (UnaryOp(USub, ...))
                if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                    raise AssertionError("Disallowed negative ast.Pow exponent")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, f"Banned call: {node.func.id}"
    print("[Suite 7 PASS] Self-AST purity audit clean (exact int/Fraction only)")


if __name__ == "__main__":
    suite1_jacobi_two_copy()
    suite2_simplex_hessian()
    suite3_fourier_l12()
    suite4_poisson_binomial()
    suite5_splitting_and_razborov()
    suite6_certificate_soundness()
    suite7_ast_purity()
    print("ALL 7 VERIFICATION SUITES PASSED: PASS")
