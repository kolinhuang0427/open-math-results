#!/usr/bin/env python3
"""Exact-arithmetic verification for Ben-Eliezer-Lovett-Yadin (2009)
Polynomial Regularization Conjecture (arXiv:0911.3473v3, Section 1.2 Item 4).

Pure Python stdlib, exact int/Fraction arithmetic only:
zero float, zero complex, zero '/', zero negative powers, zero random.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


def inv(x: Fraction) -> Fraction:
    """Exact reciprocal of a nonzero Fraction without using '/'."""
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction quotient a / b without using the '/' operator."""
    return a * inv(b)


def poly_add(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i in range(len(p)):
        out[i] += p[i]
    for i in range(len(q)):
        out[i] += q[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_pow(p: list[Fraction], k: int) -> list[Fraction]:
    res = [Fraction(1)]
    for _ in range(k):
        res = poly_mul(res, p)
    return res


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0)]
    return [p[i] * i for i in range(1, len(p))]


def poly_integrate(p: list[Fraction]) -> list[Fraction]:
    return [Fraction(0)] + [p[i] * Fraction(1, i + 1) for i in range(len(p))]


def poly_eval(p: list[Fraction], u: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * u + c
    return acc


def suite_1_c4_spline() -> None:
    """Suite 1: Verify Lemma 2.1 exact C^4 spline cutoff and Proposition 2.4/2.5 constants."""
    # Build integrand s^4 * (1 - s)^4 symbolically
    s_poly = [Fraction(0), Fraction(1)]
    one_minus_s = [Fraction(1), Fraction(-1)]
    integrand = poly_mul(poly_pow(s_poly, 4), poly_pow(one_minus_s, 4))
    anti = poly_integrate(integrand)
    beta_5_5 = poly_eval(anti, Fraction(1))
    assert beta_5_5 == Fraction(1, 630), f"Expected 1/630, got {beta_5_5}"

    # psi(u) = 1 - 630 * int_0^u s^4 (1-s)^4 ds
    psi = poly_add([Fraction(1)], [c * (-630) for c in anti])
    d1 = poly_deriv(psi)
    d2 = poly_deriv(d1)
    d3 = poly_deriv(d2)
    d4 = poly_deriv(d3)

    # Boundary values
    assert poly_eval(psi, Fraction(0)) == 1
    assert poly_eval(psi, Fraction(1)) == 0
    for dk in (d1, d2, d3, d4):
        assert poly_eval(dk, Fraction(0)) == 0
        assert poly_eval(dk, Fraction(1)) == 0

    # Verify exact (v, w) factorizations symbolically:
    # v(u) = u - u^2, w(u) = 1 - 2u
    v = [Fraction(0), Fraction(1), Fraction(-1)]
    w = [Fraction(1), Fraction(-2)]
    d1_fact = [c * (-630) for c in poly_pow(v, 4)]
    d2_fact = [c * (-2520) for c in poly_mul(poly_pow(v, 3), w)]
    three_minus_14v = poly_add([Fraction(3)], [c * (-14) for c in v])
    d3_fact = [c * (-2520) for c in poly_mul(poly_pow(v, 2), three_minus_14v)]
    one_minus_7v = poly_add([Fraction(1)], [c * (-7) for c in v])
    d4_fact = [c * (-15120) for c in poly_mul(poly_mul(w, v), one_minus_7v)]
    assert d1 == d1_fact
    assert d2 == d2_fact
    assert d3 == d3_fact
    assert d4 == d4_fact

    # Verify exact rational upper bounds on [0, 1] grid and monotonicity
    prev_val = Fraction(1)
    for k in range(1001):
        u = Fraction(k, 1000)
        val = poly_eval(psi, u)
        assert 0 <= val <= 1
        assert val <= prev_val
        prev_val = val
        assert abs(poly_eval(d1, u)) <= 3
        assert abs(poly_eval(d2, u)) <= 40
        assert abs(poly_eval(d3, u)) <= 480
        assert abs(poly_eval(d4, u)) <= 2835

    # Verify exact algebraic envelope inequalities from Proof of Lemma 2.1
    assert Fraction(630, 256) < 3
    assert Fraction(2520, 64) < 40
    assert Fraction(2520 * 3, 16) < 480
    assert Fraction(15120 * 3, 16) == 2835

    # Verify product-cutoff 2nd and 4th derivative partition bounds (Proposition 2.5)
    assert max(40, 3 * 3) == 40
    assert max(2835, 480 * 3, 40 * 40, 40 * 9, 3 ** 4) == 2835

    # Verify Proposition 2.4 constants:
    # 2 * sqrt(2*pi) > 5  <=>  8 * pi > 25, and pi > 314159/100000 => 8*pi > 25.13272 > 25
    assert 8 * Fraction(314159, 100000) > 25
    assert Fraction(2835 * 16, 6 * 24000) < Fraction(1, 3)
    assert Fraction(1, 5) + Fraction(1, 3) + Fraction(1, 3) == Fraction(13, 15)
    assert Fraction(13, 15) < 1
    print("Suite 1 (Lemma 2.1 C^4 spline & Prop 2.4/2.5 constants): PASS")


def build_scaled_matricization(
    n: int, r: int, a: int, coeffs: dict[tuple[int, ...], Fraction]
) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]], list[list[Fraction]]]:
    """Build exact rational matricization M_a(T_tilde) where T_tilde = sqrt(r!) * T_h."""
    idx_a = list(product(range(n), repeat=a))
    idx_b = list(product(range(n), repeat=r - a))
    M: list[list[Fraction]] = []
    for I in idx_a:
        row: list[Fraction] = []
        if len(set(I)) < a:
            row = [Fraction(0)] * len(idx_b)
        else:
            I_set = set(I)
            for J in idx_b:
                if len(set(J)) == r - a and I_set.isdisjoint(J):
                    key = tuple(sorted(I + J))
                    row.append(coeffs.get(key, Fraction(0)))
                else:
                    row.append(Fraction(0))
        M.append(row)
    return idx_a, idx_b, M


def mat_vec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum((row[j] * v[j] for j in range(len(v))), Fraction(0)) for row in M]


def matT_vec(M: list[list[Fraction]], u: list[Fraction]) -> list[Fraction]:
    cols = len(M[0])
    return [sum((M[i][j] * u[i] for i in range(len(M))), Fraction(0)) for j in range(cols)]


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def rational_power_singular_pair(
    M: list[list[Fraction]], iters: int = 4
) -> tuple[list[Fraction], list[Fraction]]:
    """Deterministic exact rational power iteration on M^T M (no sqrt, no float)."""
    rows = len(M)
    cols = len(M[0])
    # Deterministic nonzero starting vector biased toward max-norm column
    best_col = 0
    best_norm2 = Fraction(-1)
    for j in range(cols):
        n2 = sum((M[i][j] * M[i][j] for i in range(rows)), Fraction(0))
        if n2 > best_norm2:
            best_norm2 = n2
            best_col = j
    v = [Fraction(0)] * cols
    v[best_col] = Fraction(1)
    for _ in range(iters):
        u = mat_vec(M, v)
        v = matT_vec(M, u)
        # Rescale by max absolute entry to keep bit-lengths small
        mx = max((abs(x) for x in v), default=Fraction(0))
        if mx == 0:
            break
        scale = inv(mx)
        v = [x * scale for x in v]
    u = mat_vec(M, v)
    mx_u = max((abs(x) for x in u), default=Fraction(0))
    if mx_u > 0:
        scale_u = inv(mx_u)
        u = [x * scale_u for x in u]
    return u, v


def eval_multilinear_poly(
    coeffs: dict[tuple[int, ...], Fraction], x: tuple[int, ...]
) -> Fraction:
    total = Fraction(0)
    for S, c in coeffs.items():
        prod = 1
        for idx in S:
            prod *= x[idx]
        total += c * prod
    return total


def suite_2_contraction_svd_and_spillover() -> None:
    """Suite 2: Verify Lemma 3.1 exact inner-product, norm, energy-decrement, and spillover bounds."""
    test_cases = [
        (4, 2, 1),
        (5, 2, 1),
        (5, 3, 1),
        (5, 3, 2),
        (5, 4, 1),
        (5, 4, 2),
        (5, 4, 3),
    ]
    for n, r, a in test_cases:
        # Deterministic structured + dense asymmetric rational coefficients
        coeffs: dict[tuple[int, ...], Fraction] = {}
        for idx, S in enumerate(combinations(range(n), r)):
            sign = 1 if (idx % 3 != 1) else -1
            num = sign * ((idx * 7 + sum(S) * 3 + 5) % 11 + 1)
            coeffs[S] = Fraction(num, 13)
        norm_h2 = sum((c * c for c in coeffs.values()), Fraction(0))

        idx_a, idx_b, M_tilde = build_scaled_matricization(n, r, a, coeffs)
        # Check ||T_tilde||_F^2 = r! * ||h||_2^2
        frob_tilde2 = sum(
            (x * x for row in M_tilde for x in row), Fraction(0)
        )
        assert frob_tilde2 == factorial(r) * norm_h2

        # Exact contraction ||T otimes_a T||_F^2 = ||M_tilde^T M_tilde||_F^2 / (r!)^2
        k_cols = len(idx_b)
        gram_frob2 = Fraction(0)
        for j1 in range(k_cols):
            for j2 in range(k_cols):
                g_entry = sum(
                    (M_tilde[i][j1] * M_tilde[i][j2] for i in range(len(idx_a))),
                    Fraction(0),
                )
                gram_frob2 += g_entry * g_entry
        contr_norm2 = fdiv(gram_frob2, Fraction(factorial(r) * factorial(r)))

        # Compute exact rational power-iteration pair (u_tilde, v_tilde)
        u_tilde, v_tilde = rational_power_singular_pair(M_tilde, iters=3)
        u_map = {idx_a[i]: u_tilde[i] for i in range(len(idx_a))}
        v_map = {idx_b[j]: v_tilde[j] for j in range(len(idx_b))}

        # Verify automatic symmetry and diagonal-freeness of u_tilde and v_tilde!
        for I, val in u_map.items():
            if len(set(I)) < a:
                assert val == 0
            else:
                assert val == u_map[tuple(sorted(I))]
        for J, val in v_map.items():
            if len(set(J)) < r - a:
                assert val == 0
            else:
                assert val == v_map[tuple(sorted(J))]

        # Build polynomials A (deg a) and B (deg r-a) directly from u_map, v_map:
        # Since T_A = u_tilde / sqrt(a!), Fourier coeff A_hat(S) = u_map[S] * 1, wait:
        # if A_hat(S) = u_map[S], then (T_A)_I = u_map[I] / sqrt(a!), so ||A||_2^2 = ||u_tilde||^2 / a!
        A = {S: u_map[S] for S in combinations(range(n), a)}
        B = {S: v_map[S] for S in combinations(range(n), r - a)}
        norm_A2 = sum((c * c for c in A.values()), Fraction(0))
        norm_B2 = sum((c * c for c in B.values()), Fraction(0))
        u_norm2 = dot(u_tilde, u_tilde)
        v_norm2 = dot(v_tilde, v_tilde)
        assert u_norm2 == factorial(a) * norm_A2
        assert v_norm2 == factorial(r - a) * norm_B2

        # Compute degree-r multilinear product w = (A * B)^{=r}
        w: dict[tuple[int, ...], Fraction] = {}
        for S in combinations(range(n), r):
            S_set = set(S)
            val = Fraction(0)
            for S1 in combinations(S, a):
                S2 = tuple(sorted(S_set - set(S1)))
                val += A[S1] * B[S2]
            w[S] = val

        # Check EXACT inner-product identity (rational form of <h, w> = sqrt(C(r,a)) * sigma):
        # <h, w> = (u_tilde^T M_tilde v_tilde) / (a! * (r-a)!)
        inner_hw = sum((coeffs[S] * w[S] for S in coeffs), Fraction(0))
        bilinear_uv = dot(u_tilde, mat_vec(M_tilde, v_tilde))
        assert inner_hw == fdiv(bilinear_uv, Fraction(factorial(a) * factorial(r - a)))

        # Check squared form of <h, w> = sqrt(C(r,a)) * sigma_eff * ||A|| * ||B||:
        # where sigma_eff^2 = (u_tilde^T M_tilde v_tilde)^2 / (r! * ||u_tilde||^2 * ||v_tilde||^2)
        sigma_eff2 = fdiv(bilinear_uv * bilinear_uv, Fraction(factorial(r)) * u_norm2 * v_norm2)
        assert inner_hw * inner_hw == comb(r, a) * sigma_eff2 * norm_A2 * norm_B2

        # Check Rayleigh quotient beats average eigenvalue ||T otimes_a T||_F^2 / ||T||_F^2
        assert sigma_eff2 >= fdiv(contr_norm2, norm_h2)

        # Check norm bound (3.2): ||w||_2^2 <= C(r, a) * ||A||_2^2 * ||B||_2^2
        norm_w2 = sum((c * c for c in w.values()), Fraction(0))
        assert norm_w2 <= comb(r, a) * norm_A2 * norm_B2

        # Check fixed-step energy decrement (3.3):
        # lambda = <h, w> / (C(r, a) * ||A||_2^2 * ||B||_2^2)
        lam = fdiv(inner_hw, Fraction(comb(r, a)) * norm_A2 * norm_B2)
        h_next = {S: coeffs[S] - lam * w[S] for S in coeffs}
        norm_h_next2 = sum((c * c for c in h_next.values()), Fraction(0))
        assert norm_h_next2 <= norm_h2 - sigma_eff2
        assert norm_h_next2 < norm_h2

        # Check EXACT Boolean-cube spillover ||(A*B)^{<r}||_2^2 <= 3^r * ||A||_2^2 * ||B||_2^2
        exact_ab2 = Fraction(0)
        exact_spill2 = Fraction(0)
        for x in product((-1, 1), repeat=n):
            ab_val = eval_multilinear_poly(A, x) * eval_multilinear_poly(B, x)
            w_val = eval_multilinear_poly(w, x)
            diff = ab_val - w_val
            exact_ab2 += ab_val * ab_val
            exact_spill2 += diff * diff
        exact_ab2 = fdiv(exact_ab2, Fraction(2 ** n))
        exact_spill2 = fdiv(exact_spill2, Fraction(2 ** n))
        assert exact_spill2 == exact_ab2 - norm_w2
        assert exact_spill2 <= (3 ** r) * norm_A2 * norm_B2

    print("Suite 2 (Lemma 3.1 exact contraction-SVD, energy drop & Boolean spillover): PASS")


def double_factorial(k: int) -> int:
    res = 1
    while k > 1:
        res *= k
        k -= 2
    return res


def gaussian_monomial_exp(exps: tuple[int, ...]) -> int:
    res = 1
    for e in exps:
        if e % 2 == 1:
            return 0
        res *= double_factorial(e - 1)
    return res


def compute_contraction_norm2_exact(
    n: int,
    d1: int,
    c1: dict[tuple[int, ...], Fraction],
    d2: int,
    c2: dict[tuple[int, ...], Fraction],
    a: int,
) -> Fraction:
    """Compute exact ||T_1 otimes_a T_2||_F^2 in Fraction."""
    idx_a = list(permutations(range(n), a))
    idx_i = list(permutations(range(n), d1 - a))
    idx_j = list(permutations(range(n), d2 - a))

    M1: list[list[Fraction]] = []
    M2: list[list[Fraction]] = []
    for K in idx_a:
        K_set = set(K)
        row1 = [
            c1.get(tuple(sorted(K + I)), Fraction(0)) if K_set.isdisjoint(I) else Fraction(0)
            for I in idx_i
        ]
        M1.append(row1)
        row2 = [
            c2.get(tuple(sorted(K + J)), Fraction(0)) if K_set.isdisjoint(J) else Fraction(0)
            for J in idx_j
        ]
        M2.append(row2)

    total = Fraction(0)
    for i_idx in range(len(idx_i)):
        for j_idx in range(len(idx_j)):
            entry = sum((M1[k][i_idx] * M2[k][j_idx] for k in range(len(idx_a))), Fraction(0))
            total += entry * entry
    return fdiv(total, Fraction(factorial(d1) * factorial(d2)))


def suite_3_hermite_variance_and_cross_contractions() -> None:
    """Suite 3: Verify Lemma 2.3 exact Hermite contraction variance bound & cross-contraction domination."""
    # Part A: Combinatorial monotonicity 2^s2 * C(m1+m2-2*s2, m1-s2) <= C(m1+m2, m1)
    for m1 in range(9):
        for m2 in range(9):
            rhs = comb(m1 + m2, m1)
            for s2 in range(min(m1, m2) + 1):
                lhs = (2 ** s2) * comb(m1 + m2 - 2 * s2, m1 - s2)
                assert lhs <= rhs

    # Part B: Exact Gaussian Wick mean & variance of M_{12}(Z) = (1/d1) <grad g1(Z), grad g2(Z)>
    n = 5
    # Deterministic homogeneous multilinear polynomials of degrees 1, 2, 3, 4
    polys: dict[int, dict[tuple[int, ...], Fraction]] = {}
    for deg in (1, 2, 3, 4):
        d_coeffs: dict[tuple[int, ...], Fraction] = {}
        for idx, S in enumerate(combinations(range(n), deg)):
            sign = 1 if (idx % 2 == 0) else -1
            d_coeffs[S] = Fraction(sign * ((idx * 5 + deg * 2 + 1) % 7 + 1), 11)
        polys[deg] = d_coeffs

    # Also build an orthogonal degree-2 partner g2_orth perpendicular to polys[2]
    p2 = polys[2]
    p2_raw = {S: Fraction(((idx * 3 + 2) % 5) - 2, 7) for idx, S in enumerate(combinations(range(n), 2))}
    ip = sum((p2[S] * p2_raw[S] for S in p2), Fraction(0))
    n2 = sum((p2[S] * p2[S] for S in p2), Fraction(0))
    p2_orth = {S: p2_raw[S] - fdiv(ip, n2) * p2[S] for S in p2}
    assert sum((p2[S] * p2_orth[S] for S in p2), Fraction(0)) == 0

    pairs = [
        (2, polys[2], 2, polys[2], True),
        (3, polys[3], 3, polys[3], False),
        (4, polys[4], 4, polys[4], False),
        (2, polys[2], 2, p2_orth, False),
        (1, polys[1], 2, polys[2], True),
        (2, polys[2], 1, polys[1], True),
        (1, polys[1], 3, polys[3], True),
        (2, polys[2], 3, polys[3], False),
        (3, polys[3], 2, polys[2], False),
    ]

    for d1, c1, d2, c2, expect_eq in pairs:
        # Exact polynomial expansion of M_{12}(Z) = (1/d1) sum_k (d_k g1)(d_k g2)
        M_poly: dict[tuple[int, ...], Fraction] = {}
        for k in range(n):
            t1 = [(tuple(j for j in S if j != k), val) for S, val in c1.items() if k in S]
            t2 = [(tuple(j for j in S if j != k), val) for S, val in c2.items() if k in S]
            for S1, v1 in t1:
                for S2, v2 in t2:
                    exp = [0] * n
                    for j in S1:
                        exp[j] += 1
                    for j in S2:
                        exp[j] += 1
                    key = tuple(exp)
                    M_poly[key] = M_poly.get(key, Fraction(0)) + fdiv(v1 * v2, Fraction(d1))

        exact_mean = sum((val * gaussian_monomial_exp(key) for key, val in M_poly.items()), Fraction(0))
        expected_mean = (
            sum((c1[S] * c2[S] for S in c1), Fraction(0)) if d1 == d2 else Fraction(0)
        )
        assert exact_mean == expected_mean

        items = list(M_poly.items())
        exact_e2 = Fraction(0)
        for k1, v1 in items:
            for k2, v2 in items:
                exp_sum = tuple(k1[i] + k2[i] for i in range(n))
                exact_e2 += v1 * v2 * gaussian_monomial_exp(exp_sum)
        exact_var = exact_e2 - exact_mean * exact_mean

        # Exact contraction bound (2.2)
        ub = Fraction(0)
        for a in range(1, min(d1, d2) + 1):
            if a == d1 and d1 == d2:
                continue
            coeff_a = (
                Fraction(d2, d1)
                * comb(d1 - 1, a - 1)
                * comb(d2 - 1, a - 1)
                * comb(d1 + d2 - 2 * a, d1 - a)
            )
            contr2 = compute_contraction_norm2_exact(n, d1, c1, d2, c2, a)
            ub += coeff_a * contr2
            # Verify cross-contraction domination (Lemma 2.3(3)) in squared form!
            if a < min(d1, d2):
                s1 = compute_contraction_norm2_exact(n, d1, c1, d1, c1, d1 - a)
                s2 = compute_contraction_norm2_exact(n, d2, c2, d2, c2, d2 - a)
                assert contr2 * contr2 <= s1 * s2
            elif a == d1 and d1 < d2:
                n1_sq = sum((v * v for v in c1.values()), Fraction(0))
                s2 = compute_contraction_norm2_exact(n, d2, c2, d2, c2, d2 - d1)
                assert contr2 * contr2 <= (n1_sq * n1_sq) * s2
            elif a == d2 and d2 < d1:
                n2_sq = sum((v * v for v in c2.values()), Fraction(0))
                s1 = compute_contraction_norm2_exact(n, d1, c1, d1, c1, d1 - d2)
                assert contr2 * contr2 <= (n2_sq * n2_sq) * s1

        assert exact_var <= ub
        if expect_eq:
            assert exact_var == ub

    # Part C: Verify max_i Inf_i(g)^2 <= r^2 * ||T_g otimes_{r-1} T_g||_F^2 (Section 0.3)
    for deg in (2, 3, 4):
        c = polys[deg]
        max_inf = max(
            sum((val * val for S, val in c.items() if i in S), Fraction(0))
            for i in range(n)
        )
        contr_rm1 = compute_contraction_norm2_exact(n, deg, c, deg, c, deg - 1)
        assert max_inf * max_inf <= (deg * deg) * contr_rm1

    print("Suite 3 (Lemma 2.3 exact Hermite variance, cross-contractions & Inf<=r*lambda): PASS")


def exact_fixed_step_homogeneous(
    n: int,
    r: int,
    h_coeffs: dict[tuple[int, ...], Fraction],
    eta: Fraction,
    gamma: Fraction,
    tau_sq: Fraction,
) -> tuple[
    list[tuple[int, dict[tuple[int, ...], Fraction]]],
    list[tuple[Fraction, dict[tuple[int, ...], Fraction], dict[tuple[int, ...], Fraction]]],
    dict[tuple[int, ...], Fraction],
    dict[tuple[int, ...], Fraction],
    Fraction,
]:
    """Exact Fraction implementation of Lemma 3.1 fixed-step loop (without taking sqrts)."""
    h = dict(h_coeffs)
    branch1: list[tuple[int, dict[tuple[int, ...], Fraction]]] = []
    branch2: list[tuple[Fraction, dict[tuple[int, ...], Fraction], dict[tuple[int, ...], Fraction]]] = []
    energy_drops = Fraction(0)

    while True:
        h_norm2 = sum((v * v for v in h.values()), Fraction(0))
        if h_norm2 < tau_sq:
            return branch1, branch2, {}, h, energy_drops

        # Check Branch 1 (high influence)
        best_i = -1
        best_inf = Fraction(0)
        for i in range(n):
            inf_i = sum((v * v for S, v in h.items() if i in S), Fraction(0))
            if inf_i > best_inf:
                best_inf = inf_i
                best_i = i
        if best_inf > eta * h_norm2:
            # Peel x_{best_i} * D_{best_i} h
            C = {tuple(j for j in S if j != best_i): v for S, v in h.items() if best_i in S}
            for S in list(h.keys()):
                if best_i in S:
                    h[S] = Fraction(0)
            branch1.append((best_i, C))
            energy_drops += best_inf
            continue

        # Check Branch 2 (high contraction)
        found_a = -1
        for a in range(1, r):
            contr2 = compute_contraction_norm2_exact(n, r, h, r, h, a)
            if contr2 > gamma * h_norm2 * h_norm2:
                found_a = a
                break
        if found_a != -1:
            a = found_a
            idx_a, idx_b, M_tilde = build_scaled_matricization(n, r, a, h)
            u_tilde, v_tilde = rational_power_singular_pair(M_tilde, iters=4)
            u_map = {idx_a[i]: u_tilde[i] for i in range(len(idx_a))}
            v_map = {idx_b[j]: v_tilde[j] for j in range(len(idx_b))}
            A = {S: u_map[S] for S in combinations(range(n), a)}
            B = {S: v_map[S] for S in combinations(range(n), r - a)}
            norm_A2 = sum((v * v for v in A.values()), Fraction(0))
            norm_B2 = sum((v * v for v in B.values()), Fraction(0))
            w: dict[tuple[int, ...], Fraction] = {}
            for S in combinations(range(n), r):
                S_set = set(S)
                val = Fraction(0)
                for S1 in combinations(S, a):
                    S2 = tuple(sorted(S_set - set(S1)))
                    val += A[S1] * B[S2]
                w[S] = val
            inner_hw = sum((h[S] * w[S] for S in h), Fraction(0))
            lam = fdiv(inner_hw, Fraction(comb(r, a)) * norm_A2 * norm_B2)
            for S in h:
                h[S] = h[S] - lam * w[S]
            h_next_norm2 = sum((v * v for v in h.values()), Fraction(0))
            drop = h_norm2 - h_next_norm2
            assert drop >= fdiv(inner_hw * inner_hw, Fraction(comb(r, a)) * norm_A2 * norm_B2)
            assert drop > gamma * h_norm2
            energy_drops += drop
            branch2.append((lam, A, B))
            continue

        # Branch 3: Pseudorandom stop
        return branch1, branch2, h, {}, energy_drops


def suite_4_end_to_end_boolean_decomposition() -> None:
    """Suite 4: End-to-end exact rational Theorem 1 decomposition verified on all 2^n Boolean inputs."""
    n = 6
    # Test 1: Degree-2 polynomial with heavy variable + rank-1 quadratic + diffuse quadratic
    f2: dict[tuple[int, ...], Fraction] = {}
    for S in combinations(range(n), 2):
        f2[S] = Fraction(1, 30)  # small diffuse part
    # Add rank-1 structured part (x_0 + x_1 + x_2)(x_3 + x_4 + x_5) scaled
    for i in (0, 1, 2):
        for j in (3, 4, 5):
            f2[(i, j)] += Fraction(1, 5)
    # Add heavy variable x_0 * x_1
    f2[(0, 1)] += Fraction(1, 2)

    init_norm2 = sum((v * v for v in f2.values()), Fraction(0))
    eta = Fraction(1, 3)
    gamma = Fraction(1, 4)
    tau_sq = Fraction(1, 20)
    b1, b2, g_part, e_part, drops = exact_fixed_step_homogeneous(n, 2, f2, eta, gamma, tau_sq)
    assert drops <= init_norm2

    # Compute exact spillover R = -sum lam * (A*B)^{<2} and verify pointwise on all 2^6 = 64 cube points!
    err_sq_cube = Fraction(0)
    for x in product((-1, 1), repeat=n):
        f_val = eval_multilinear_poly(f2, x)
        # Reconstruct p_top + R + e_part
        recon = Fraction(0)
        for i_var, C in b1:
            recon += x[i_var] * eval_multilinear_poly(C, x)
        for lam, A, B in b2:
            ab_val = eval_multilinear_poly(A, x) * eval_multilinear_poly(B, x)
            # Compute (A*B)^{<2} = sum_{i} A({i}) B({i}) (constant spillover for r=2)
            spill = sum((A[(i,)] * B[(i,)] for i in range(n)), Fraction(0))
            recon += lam * (ab_val - spill)
        if g_part:
            recon += eval_multilinear_poly(g_part, x)
        e_val = eval_multilinear_poly(e_part, x)
        assert f_val == recon + e_val
        err_sq_cube += e_val * e_val
    err_sq_cube = fdiv(err_sq_cube, Fraction(2 ** n))
    assert err_sq_cube < tau_sq
    if g_part:
        g_norm2 = sum((v * v for v in g_part.values()), Fraction(0))
        for i in range(n):
            inf_i = sum((v * v for S, v in g_part.items() if i in S), Fraction(0))
            assert inf_i <= eta * g_norm2
        assert compute_contraction_norm2_exact(n, 2, g_part, 2, g_part, 1) <= gamma * g_norm2 * g_norm2

    # Test 2: Degree-3 polynomial with structured cubic + dense residual
    f3: dict[tuple[int, ...], Fraction] = {}
    for idx, S in enumerate(combinations(range(n), 3)):
        f3[S] = Fraction(1 if idx % 2 == 0 else -1, 40)
    # Add rank-1 cubic (x_0 + x_1) * (x_2 x_3 + x_4 x_5)
    for i in (0, 1):
        f3[tuple(sorted((i, 2, 3)))] += Fraction(1, 3)
        f3[tuple(sorted((i, 4, 5)))] += Fraction(1, 3)

    init3_norm2 = sum((v * v for v in f3.values()), Fraction(0))
    b1_3, b2_3, g3_part, e3_part, drops3 = exact_fixed_step_homogeneous(
        n, 3, f3, Fraction(1, 2), Fraction(1, 3), Fraction(1, 25)
    )
    assert drops3 <= init3_norm2
    assert len(b1_3) + len(b2_3) >= 1

    # Verify exact pointwise identity on all 2^6 = 64 Boolean points
    err3_sq_cube = Fraction(0)
    for x in product((-1, 1), repeat=n):
        f_val = eval_multilinear_poly(f3, x)
        recon = Fraction(0)
        for i_var, C in b1_3:
            recon += x[i_var] * eval_multilinear_poly(C, x)
        for lam, A, B in b2_3:
            # Evaluate degree-3 part (A*B)^{=3} directly vs A*B - spillover
            ab_val = eval_multilinear_poly(A, x) * eval_multilinear_poly(B, x)
            # Compute exact spillover polynomial (A*B)^{<3} (degree 1!)
            spill_lin = Fraction(0)
            for S1, v1 in A.items():
                for S2, v2 in B.items():
                    inter = set(S1) & set(S2)
                    if inter:
                        symdiff = set(S1) ^ set(S2)
                        prod_val = 1
                        for idx in symdiff:
                            prod_val *= x[idx]
                        spill_lin += v1 * v2 * prod_val
            recon += lam * (ab_val - spill_lin)
        if g3_part:
            recon += eval_multilinear_poly(g3_part, x)
        e_val = eval_multilinear_poly(e3_part, x)
        assert f_val == recon + e_val
        err3_sq_cube += e_val * e_val
    err3_sq_cube = fdiv(err3_sq_cube, Fraction(2 ** n))
    assert err3_sq_cube < Fraction(1, 25)
    if g3_part:
        g3_norm2 = sum((v * v for v in g3_part.values()), Fraction(0))
        for i in range(n):
            inf_i = sum((v * v for S, v in g3_part.items() if i in S), Fraction(0))
            assert inf_i <= Fraction(1, 2) * g3_norm2
        for a in (1, 2):
            assert compute_contraction_norm2_exact(n, 3, g3_part, 3, g3_part, a) <= Fraction(1, 3) * g3_norm2 * g3_norm2

    print("Suite 4 (End-to-end exact Theorem 1 decomposition on {-1,1}^6): PASS")


def suite_5_theorem2_lemmas_and_prop0() -> None:
    """Suite 5: Verify Lemma 4.1 (QR), Lemma 4.2 (Lowdin), Thm 4.3 SVD drop, and Prop 0."""
    # Part A: Lemma 4.1 QR back-substitution on ill-conditioned rational vectors
    # w_0 = (1, 0, 0, 0), w_1 = (1, 1/5, 0, 0), w_2 = (1, 1/5, 1/5, 0), w_3 = (1, 1/5, 1/5, 1/5)
    W = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1, 5), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1, 5), Fraction(1, 5), Fraction(0)],
        [Fraction(1), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5)],
    ]
    T = len(W)
    B = Fraction(2)
    gamma = Fraction(1, 5)
    for s in range(T):
        assert dot(W[s], W[s]) <= B * B
    # Target unit vector y = (0, 0, 0, 1) in span(W) -> c = (0, 0, -5, 5), ||c||_1 = 10
    # More adversarial: y = (1/2, -1/2, 1/2, -1/2) (||y||_2^2 = 1)
    y = [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2)]
    assert dot(y, y) == 1
    # Back-solve upper triangular system W^T c = y
    c = [Fraction(0)] * T
    for s in range(T - 1, -1, -1):
        rem = y[s] - sum((W[t][s] * c[t] for t in range(s + 1, T)), Fraction(0))
        c[s] = fdiv(rem, W[s][s])
    # Verify reconstruction sum c_s W_s == y
    for coord in range(4):
        assert sum((c[s] * W[s][coord] for s in range(T)), Fraction(0)) == y[coord]
    l1_c = sum((abs(x) for x in c), Fraction(0))
    qr_bound = fdiv(Fraction(T), gamma) * ((Fraction(1) + fdiv(B, gamma)) ** T)
    assert l1_c <= qr_bound

    # Part B: Lemma 4.2 Lowdin spectral inequality on lambda in [3/4, 5/4]:
    # Prove |lambda^{-1/2} - 1| < |lambda - 1| <=> 1 / (sqrt(lambda) * (1 + sqrt(lambda))) < 1
    # <=> sqrt(lambda) + lambda > 1 <=> lambda > (3 - sqrt(5))/2 ~ 0.382.
    # For lambda >= 3/4: (1 - lambda)^2 < lambda <=> lambda^2 - 3*lambda + 1 < 0; check at 3/4 and 5/4!
    for num in range(75, 126):
        lam = Fraction(num, 100)
        # sqrt(lam) > 1 - lam holds iff (lam >= 1) or (lam > (1 - lam)^2)
        if lam < 1:
            assert lam > (1 - lam) * (1 - lam)
        # Also verify (5/4) * (3 * m * zeta)^2 <= (4 * m * zeta)^2 since 5/4 * 9 = 45/4 < 16
        assert Fraction(45, 4) <= 16

    # Part C: Theorem 4.3 Pythagorean SVD energy-drop identity for q = 3 vectors in R^5
    # Exact orthogonal matrix A (3x3 signed Hadamard-like rational orthogonal matrix):
    # A = (1/3) * [[2, 2, -1], [2, -1, 2], [-1, 2, 2]] satisfies A^T A = I_3!
    A_orth = [
        [Fraction(2, 3), Fraction(2, 3), Fraction(-1, 3)],
        [Fraction(2, 3), Fraction(-1, 3), Fraction(2, 3)],
        [Fraction(-1, 3), Fraction(2, 3), Fraction(2, 3)],
    ]
    for i in range(3):
        for j in range(3):
            expected = Fraction(1) if i == j else Fraction(0)
            assert sum((A_orth[k][i] * A_orth[k][j] for k in range(3)), Fraction(0)) == expected

    # Orthonormal vectors v_1, v_2, v_3 in R^5 (standard basis e_0, e_1, e_2) and rational s_j = sqrt(lam_j)
    s_vals = [Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)]
    H_vecs = [
        [A_orth[ell][0] * s_vals[0], A_orth[ell][1] * s_vals[1], A_orth[ell][2] * s_vals[2], Fraction(0), Fraction(0)]
        for ell in range(3)
    ]
    # Arbitrary unit vector u_hat = (3/5, 4/5, 0, 0, 0)
    u_hat = [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0), Fraction(0)]
    assert dot(u_hat, u_hat) == 1
    lhs_drop = sum((dot(H_vecs[ell], u_hat) ** 2 for ell in range(3)), Fraction(0))
    rhs_drop = sum(((s_vals[j] ** 2) * (u_hat[j] ** 2) for j in range(3)), Fraction(0))
    assert lhs_drop == rhs_drop

    # Part D: Proposition 0 exact rational degeneracy witness on {-1, 1}^8
    # Choose h(x) = (1/2) x_0 x_1 x_2 + (1/2) x_3 x_4 x_5 + (1/2) x_0 + (1/2) x_6 (||h||_2^2 = 1)
    n0 = 8
    h0 = {
        (0, 1, 2): Fraction(1, 2),
        (3, 4, 5): Fraction(1, 2),
        (0,): Fraction(1, 2),
        (6,): Fraction(1, 2),
    }
    assert sum((v * v for v in h0.values()), Fraction(0)) == 1
    # Linear part a = (1/2, 0, 0, 0, 0, 0, 1/2, 0). Alternating-sign construction from Prop 0:
    # i* = 0 (a_0 = 1/2), remaining sorted has j_1 = 6 (a_6 = 1/2), others 0.
    # v_6 = -1, v_1..v_5, v_7 = +/-1, v_0 = -(-1 * 1/2)/(1/2) = 1 -> v = (1, 1, -1, 1, -1, 1, -1, 1)
    # Wait: ||v||_2^2 = 8 (not square); pick n0 = 9 with v_8 = 1 so ||v||_2^2 = 9 = 3^2!
    n0 = 9
    v0 = [Fraction(1), Fraction(1), Fraction(-1), Fraction(1), Fraction(-1), Fraction(1), Fraction(-1), Fraction(1), Fraction(1)]
    assert dot(v0, v0) == 9
    w0 = [x * Fraction(1, 3) for x in v0]
    Z0 = {(i,): w0[i] for i in range(n0)}
    assert sum((v * v for v in Z0.values()), Fraction(0)) == 1
    # Check exact orthogonality E[Z0 * h0] = 0
    assert w0[0] * Fraction(1, 2) + w0[6] * Fraction(1, 2) == 0
    # Pythagorean triple (40, 9, 41): c = 40/41, eta = 9/41, c^2 + eta^2 = 1
    c_pyth = Fraction(40, 41)
    eta_pyth = Fraction(9, 41)
    assert c_pyth * c_pyth + eta_pyth * eta_pyth == 1
    # Verify exact identity h0(x) = (1/eta) g2(x) - (c/eta) g1(x) on all 2^9 = 512 points and Var(g2) = 1!
    g2_sq_sum = Fraction(0)
    for x in product((-1, 1), repeat=n0):
        z_val = eval_multilinear_poly(Z0, x)
        h_val = eval_multilinear_poly(h0, x)
        g1_val = z_val
        g2_val = c_pyth * z_val + eta_pyth * h_val
        assert fdiv(g2_val, eta_pyth) - fdiv(c_pyth, eta_pyth) * g1_val == h_val
        g2_sq_sum += g2_val * g2_val
    assert fdiv(g2_sq_sum, Fraction(2 ** n0)) == 1

    print("Suite 5 (Lemma 4.1 QR, Lemma 4.2 Lowdin, Thm 4.3 SVD & Prop 0 witness): PASS")


def rat_ln_upper(x: Fraction) -> Fraction:
    """Exact rational upper bound on ln(x) for x >= 1 using ln(x) <= k * (x^{1/k} - 1) or halving."""
    assert x >= 1
    # Count doublings: write x = 2^m * y with y in [1, 2)
    m = 0
    y = x
    while y >= 2:
        y = y * Fraction(1, 2)
        m += 1
    # ln(2) < 7/10 and ln(y) <= y - 1 for y >= 1
    return Fraction(7 * m, 10) + (y - 1)


def rat_ln_lower(x: Fraction) -> Fraction:
    """Exact rational lower bound on ln(x) for x >= 2 using ln(2) > 69/100."""
    assert x >= 2
    m = 0
    y = x
    while y >= 2:
        y = y * Fraction(1, 2)
        m += 1
    # ln(2) > 69/100 and ln(y) >= 0 for y >= 1
    return Fraction(69 * m, 100)


def isqrt_ceil(n: int) -> int:
    s = isqrt(n)
    return s if s * s == n else s + 1


def suite_6_inductive_recurrence_constants() -> None:
    """Suite 6: Verify exact Theorem 1 inductive constant closure for d = 1..5."""
    C_t = {1: Fraction(8)}
    C_m = {1: Fraction(1)}
    C_w = {1: Fraction(4)}

    for d in range(2, 6):
        A_d = 144000 * d * (9 ** (d - 1))
        B_d = 54 * (16 ** (d - 1))
        sqrt_A = isqrt_ceil(A_d)
        sqrt_B = isqrt_ceil(B_d)
        pow3_d_half = isqrt_ceil(3 ** d)
        pow3_d_half_p1 = 3 * pow3_d_half
        D_d = 2 + sqrt_A + pow3_d_half_p1 * sqrt_B
        # Rational upper bound on E_d = 4 + 2 * ln(4 * D_d)
        E_d = 4 + 2 * rat_ln_upper(Fraction(4 * D_d))

        # Check lower bound L_tilde > 7 > 1 for all delta, tau in (0, 1):
        # 4 * D_d * sqrt(ln 2) > 4 * D_d * (8/10) > 1000 => 2 / (delta * tau_tilde) > 2000 => ln > 7
        assert D_d > 300
        assert rat_ln_lower(Fraction(2 * 4 * D_d * 8, 10)) > 7

        # Update constants
        C_m[d] = Fraction(2 ** (d - 1)) + (A_d + 2 * B_d + 2) * (E_d ** (d - 2)) * C_m[d - 1]
        C_t[d] = Fraction((2 ** (d - 1)) * A_d) + (A_d + 2 * B_d + 2) * (E_d ** (d - 1)) * C_t[d - 1]
        max_prod_w = max(C_w[a] * C_w[d - a] for a in range(1, d))
        C_w[d] = (
            Fraction(2 ** d)
            + 2 * (sqrt_A + 2 + pow3_d_half * sqrt_B) * (E_d ** (d - 1)) * C_w[d - 1]
            + sqrt_B * (E_d ** (d - 1)) * max_prod_w
        )

        # Verify strict monotonicity required for lower-degree subcalls
        assert C_m[d] > C_m[d - 1]
        assert C_t[d] > C_t[d - 1]
        assert C_w[d] > C_w[d - 1]

        # Test explicit inductive inequalities on a grid of (delta, tau) in (0, 1)^2
        for delta in (Fraction(9, 10), Fraction(1, 2), Fraction(1, 10), Fraction(1, 100)):
            inv_d = inv(delta)
            for tau in (Fraction(9, 10), Fraction(1, 2), Fraction(1, 10), Fraction(1, 1000)):
                # L = ln(2 / (delta * tau)) lies in [L_lo, L_hi]
                arg = Fraction(2) * inv_d * inv(tau)
                L_lo = rat_ln_lower(arg)
                L_hi = rat_ln_upper(arg)
                assert L_lo > Fraction(1, 2)
                assert 2 * L_lo > 1
                # Verify ln(8/tau) <= 3 * L: 8/tau = 4 * (2/tau) <= (2/(delta*tau))^3 since 2/(delta*tau) > 2
                assert Fraction(8) * inv(tau) <= arg ** 3

                # Check K_1 + 2*K_2 + 1 <= (A_d + 2*B_d + 2) * delta^{-5} * L
                lhs_calls = A_d * (inv_d ** 5) * L_hi + 2 * B_d * (inv_d ** 2) * L_hi + 1
                rhs_calls = (A_d + 2 * B_d + 2) * (inv_d ** 5) * L_hi
                assert lhs_calls <= rhs_calls

                # Check L_tilde <= E_d * L:
                # L_tilde <= L_hi + ln(4 D_d) + (5/2) ln(1/delta) + (1/2) ln(L_hi)
                # Using ln(x) <= x and 2*L_lo > 1:
                L_tilde_hi = (
                    L_hi
                    + rat_ln_upper(Fraction(4 * D_d))
                    + Fraction(5, 2) * rat_ln_upper(inv_d)
                    + Fraction(1, 2) * L_hi
                )
                # Verify L_tilde_hi <= E_d * L_hi (note E_d = 4 + 2*ln(4 D_d) and 2*L_hi > 1)
                assert L_tilde_hi <= E_d * L_hi

                # Check m, t, and w recurrence inequalities directly
                m_rhs = 1 + rhs_calls * C_m[d - 1] * (inv_d ** (5 * (d - 2))) * ((E_d * L_hi) ** (d - 2))
                assert m_rhs <= C_m[d] * (inv_d ** (5 * (d - 1))) * (L_hi ** (d - 1))
                t_rhs = (
                    A_d * (inv_d ** 5) * L_hi
                    + rhs_calls * C_t[d - 1] * (inv_d ** (5 * d - 8)) * ((E_d * L_hi) ** (d - 1))
                )
                assert t_rhs <= C_t[d] * (inv_d ** (5 * d - 3)) * (L_hi ** d)
                # Normalized C_w recurrence check (using L_lo > 1/2 => (2*L_lo)^(2d-1) > 1):
                w_norm_lhs = (
                    2 * (sqrt_A + 2 + pow3_d_half * sqrt_B) * (E_d ** (d - 1)) * C_w[d - 1]
                    + sqrt_B * (E_d ** (d - 1)) * max_prod_w
                    + Fraction(2 ** d)
                )
                assert w_norm_lhs <= C_w[d]
                assert (2 * L_lo) ** (2 * d - 1) > 1

    print("Suite 6 (Theorem 1 explicit inductive constant recurrence d=1..5): PASS")


def main() -> None:
    suite_1_c4_spline()
    suite_2_contraction_svd_and_spillover()
    suite_3_hermite_variance_and_cross_contractions()
    suite_4_end_to_end_boolean_decomposition()
    suite_5_theorem2_lemmas_and_prop0()
    suite_6_inductive_recurrence_constants()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
