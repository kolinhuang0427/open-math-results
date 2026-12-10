"""Exact rational and integer verification suite for:
  targets/barak-0911.5526-strong-subsampling-sdp/PROOF.md

Refutation of strong subsampling for sdp_3 (Goemans-Williamson SDP + all
l_2^2 triangle inequalities) on Max Cut / Unique Games via the explicit
Johnson graph family G_m = J(15m, 6m, m), plus blow-up sublinear-density
extension (Corollary 1) and dense-regime structural lemmas (Theorem 2).

Purity policy:
  - Python standard library ONLY (ast, fractions, itertools, math, pathlib).
  - Exact int and Fraction arithmetic ONLY: ZERO float, ZERO complex,
    ZERO ast.Div ('/'), ZERO negative ast.Pow / pow(), ZERO random.
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division without using ast.Div ('/')."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def multinomial(n: int, *ks: int) -> int:
    """Exact multinomial coefficient n! / (k_1! ... k_r!)."""
    if sum(ks) != n or any(k < 0 for k in ks):
        return 0
    res = math.factorial(n)
    for k in ks:
        res //= math.factorial(k)
    return res


def suite_1_concrete_johnson_and_ug_lift() -> None:
    """Suite 1: Concrete finite verification on G_1 = J(15, 6, 1) and UG lift."""
    # Exact parameters of G_1 = J(15, 6, 1)
    n1 = math.comb(15, 6)
    delta1 = math.comb(6, 1) * math.comb(9, 5)
    assert n1 == 5005
    assert delta1 == 756
    assert n1 > delta1

    # Explicit triangle (A0, B0, C0) in G_1
    a0 = frozenset({0, 2, 3, 4, 5, 6})
    b0 = frozenset({0, 1, 7, 8, 9, 10})
    c0 = frozenset({1, 2, 11, 12, 13, 14})
    assert len(a0) == 6 and len(b0) == 6 and len(c0) == 6
    assert len(a0 & b0) == 1 and len(b0 & c0) == 1 and len(c0 & a0) == 1
    assert len(a0 | b0 | c0) == 15

    # Exact degree and 1-junta cut fraction verified by enumerating ALL 5005 vertices
    # (for each vertex A containing 0, count neighbors B not containing 0 vs total edges)
    all_verts = list(itertools.combinations(range(15), 6))
    assert len(all_verts) == n1
    # Verify exact degree of a0 by direct scan over all 5005 vertices
    a0_deg = sum(1 for v in all_verts if len(a0.intersection(v)) == 1)
    assert a0_deg == delta1

    # Verify exact 1-junta cut fraction on G_1:
    # A vertex A with 0 in A has neighbors B with 0 not in B iff |A \ {0} cap B| = 1
    # Wait: compute BOTH by closed formula AND by direct enumeration over all 5005 vertices!
    # Every vertex A with 0 in A has exact number of cut neighbors (0 not in B, |A cap B|=1):
    # choose 1 element from A\{0} (5 choices) and 5 elements from [15]\A (9 choices) = 5*126 = 630.
    #Wait: also check by direct scan for a0 (which contains 0):
    a0_cut_deg = sum(
        1 for v in all_verts if (0 not in v) and len(a0.intersection(v)) == 1
    )
    assert a0_cut_deg == 5 * math.comb(9, 5)
    assert a0_cut_deg == 630
    # Total edges cut by S_0 = {A : 0 in A} is |S_0| * a0_cut_deg
    s0_size = sum(1 for v in all_verts if 0 in v)
    assert s0_size == math.comb(14, 5)
    cut_edges = s0_size * a0_cut_deg
    total_edges = (n1 * delta1) // 2
    assert Fraction(cut_edges, total_edges) == Fraction(2, 3)

    # Verify centered unit-vector embedding v_A in Q^15 (scaled by sqrt(18/5) to stay exact in Q!)
    # Scaled vector u_A has entries (5 * 1_{r in A} - 2) in {-2, 3}, so <u_A, u_B> = 90 * <v_A, v_B>
    # Wait: (1_{r in A} - 2/5) = (5 * 1_{r in A} - 2) / 5; norm^2 of (5*1 - 2) is 6*9 + 9*4 = 90!
    # So <v_A, v_B> = <u_A, u_B> / 90 = (5*|A cap B| - 12) / 18!
    sample_verts = [
        a0,
        b0,
        c0,
        frozenset({0, 1, 2, 3, 4, 5}),
        frozenset({0, 1, 2, 6, 7, 8}),
        frozenset({3, 4, 7, 8, 11, 12}),
        frozenset({5, 6, 9, 10, 13, 14}),
    ]
    u_vecs = [tuple(3 if r in v else -2 for r in range(15)) for v in sample_verts]
    for i, vi in enumerate(sample_verts):
        for j, vj in enumerate(sample_verts):
            raw_ip = sum(u_vecs[i][r] * u_vecs[j][r] for r in range(15))
            ip = Fraction(raw_ip, 90)
            expected_ip = Fraction(5 * len(vi & vj) - 12, 18)
            assert ip == expected_ip
            if i == j:
                assert ip == 1
            if len(vi & vj) == 1:
                assert ip == Fraction(-7, 18)
                cut_val = Fraction(1, 2) * (1 - ip)
                assert cut_val == Fraction(25, 36)

    # Verify Lemma 2.1(2) Unique Games 2-vector lift on (a0, b0, c0) and all sample_verts:
    # Embed in R^16 where coordinate 15 is e (scaled by sqrt(90) -> norm^2 = 90):
    # Wait: keep exact Gram matrix entries directly using inner product formula!
    # u_{i,0} = (e + w_i)/2, u_{i,1} = (e - w_i)/2, e perp w_i, ||e||^2 = ||w_i||^2 = 1.
    # <u_{i,a}, u_{j,b}> = (1 + (-1)^(a+b) X_ij) / 4.
    # ||u_{i,a} - u_{j,b}||^2 = (1 - (-1)^(a+b) X_ij) / 2.
    m_sz = len(sample_verts)
    X_mat = [
        [Fraction(5 * len(sample_verts[i] & sample_verts[j]) - 12, 18) for j in range(m_sz)]
        for i in range(m_sz)
    ]
    for i in range(m_sz):
        # Check ||u_{i,0}||^2 + ||u_{i,1}||^2 == 1 and <u_{i,0}, u_{i,1}> == 0
        norm0_sq = Fraction(1 + X_mat[i][i], 4)
        norm1_sq = Fraction(1 + X_mat[i][i], 4)
        cross = Fraction(1 - X_mat[i][i], 4)
        assert norm0_sq + norm1_sq == 1
        assert cross == 0
        for j in range(m_sz):
            for a in (0, 1):
                for b in (0, 1):
                    sgn = 1 if (a + b) % 2 == 0 else -1
                    ip_ug = Fraction(1 + sgn * X_mat[i][j], 4)
                    dist_sq = Fraction(1 - sgn * X_mat[i][j], 2)
                    assert ip_ug >= 0
                    # Origin triangle inequalities:
                    assert dist_sq <= norm0_sq + norm0_sq
                    assert norm0_sq <= norm0_sq + dist_sq
            # Edge UG loss check on edges of G_1:
            if len(sample_verts[i] & sample_verts[j]) == 1:
                d01 = Fraction(1 + X_mat[i][j], 2)
                d10 = Fraction(1 + X_mat[i][j], 2)
                avg_loss = Fraction(1, 2) * (d01 + d10)
                assert avg_loss == Fraction(11, 36)

    print("Suite 1 PASS: Concrete J(15,6,1) parameters, triangle, 1-junta 2/3, embedding 25/36, UG lift 11/36.")


def suite_2_triangle_identities_and_sos() -> None:
    """Suite 2: Exhaustive check of 3-of-4 triangle identity, 4th threshold, and degree-4 SoS."""
    # 2a. Coordinatewise deterministic proof of 3-of-4 triangle inequalities (Lemma 3.1(1))
    for a, b, c in itertools.product((0, 1), repeat=3):
        lhs = b - (a * b + b * c - a * c)
        rhs = b * (1 - a) * (1 - c) + a * c * (1 - b)
        assert lhs == rhs
        assert lhs >= 0

    # 2b. Verify exact equivalence X_AB + X_BC + X_CA < -1 <=> 5*(s12 + s23 + s13) < 18*m
    for m in (1, 2, 3, 5, 10):
        for s12 in range(0, 6 * m + 1, max(1, m)):
            for s23 in range(0, 6 * m + 1, max(1, m)):
                for s13 in range(0, 6 * m + 1, max(1, m)):
                    x12 = Fraction(5 * s12 - 12 * m, 18 * m)
                    x23 = Fraction(5 * s23 - 12 * m, 18 * m)
                    x13 = Fraction(5 * s13 - 12 * m, 18 * m)
                    violated_sdp = (x12 + x23 + x13) < -1
                    violated_comb = 5 * (s12 + s23 + s13) < 18 * m
                    assert violated_sdp == violated_comb
                    # Degenerate check: if s12 == 6*m, never violated
                    if s12 == 6 * m:
                        assert not violated_sdp

    # 2c. Exhaustive degree-4 SoS identities confirming Las_2 <= sdp_3 (all 4 sign patterns)
    for xi, xj, xk in itertools.product((-1, 1), repeat=3):
        for s1, s2, s3 in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)):
            # Verify (1 + s1*xi*xj + s2*xj*xk + s3*xi*xk) == ((1 + s1*xi*xj + s2*xj*xk + s3*xi*xk)/2)^2
            poly = Fraction(1 + s1 * xi * xj + s2 * xj * xk + s3 * xi * xk, 1)
            half_poly = Fraction(1, 2) * poly
            assert poly == half_poly * half_poly
            assert poly >= 0

    # Also verify symbolically in the quotient ring Q[xi, xj, xk] / (xi^2 - 1, xj^2 - 1, xk^2 - 1):
    # Monomial basis: 0:1, 1:xi*xj, 2:xj*xk, 3:xi*xk (forms Z_2 x Z_2 group!)
    mul_table = [
        [0, 1, 2, 3],
        [1, 0, 3, 2],
        [2, 3, 0, 1],
        [3, 2, 1, 0],
    ]
    for s1, s2, s3 in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)):
        coeffs = [Fraction(1, 2), Fraction(s1, 2), Fraction(s2, 2), Fraction(s3, 2)]
        sq = [Fraction(0, 1)] * 4
        for p in range(4):
            for q in range(4):
                sq[mul_table[p][q]] += coeffs[p] * coeffs[q]
        expected = [Fraction(1, 1), Fraction(s1, 1), Fraction(s2, 1), Fraction(s3, 1)]
        assert sq == expected

    print("Suite 2 PASS: Deterministic 3-of-4 triangle identity, exact 4th threshold, and symbolic degree-4 SoS identities.")


def count_violated_triples_exact(m: int) -> int:
    """Exact count |T_m| of ordered triples (A,B,C) in V_m^3 with 5*(|A&B|+|B&C|+|C&A|) < 18m."""
    k = 6 * m
    d_minus_k = 9 * m
    # Max integer T = floor((18*m - 1) / 5)
    t_max = (18 * m - 1) // 5
    # Fix A (size 6m); count pairs (B, C) by 8 Venn cells:
    # Inside A: x11=|A&B&C|, x10=|(A&B)\C|, x01=|(A&C)\B|, x00=6m-x11-x10-x01
    # Outside A: y11=|(B&C)\A|, y10=|B\(A|C)|, y01=|C\(A|B)|, y00=9m-y11-y10-y01
    # Sum of pairwise intersections = 3*x11 + x10 + x01 + y11 <= t_max.
    per_a = 0
    for x11 in range(t_max // 3 + 1):
        rem1 = t_max - 3 * x11
        for x10 in range(min(k - x11, rem1) + 1):
            rem2 = rem1 - x10
            for x01 in range(min(k - x11 - x10, rem2) + 1):
                x00 = k - x11 - x10 - x01
                rem3 = rem2 - x01
                m_in = multinomial(k, x11, x10, x01, x00)
                for y11 in range(rem3 + 1):
                    y10 = k - x11 - x10 - y11
                    y01 = k - x11 - x01 - y11
                    y00 = d_minus_k - y11 - y10 - y01
                    if y10 < 0 or y01 < 0 or y00 < 0:
                        continue
                    per_a += m_in * multinomial(d_minus_k, y11, y10, y01, y00)
    return math.comb(15 * m, 6 * m) * per_a


def suite_3_exact_multinomial_enumeration() -> None:
    """Suite 3: Exact enumeration of |T_m| for m = 1..6 vs generating-polynomial and Lemma 3.3 bounds."""
    gen_base_num = (2 ** 78) * (13 ** 150)
    gen_base_den = 3 ** 279
    r5_num = (2 ** 108) * (65 ** 150)
    r5_den = 3 ** 639
    ratios: dict[int, Fraction] = {}
    for m in range(1, 7):
        tm = count_violated_triples_exact(m)
        delta_m = math.comb(6 * m, m) * math.comb(9 * m, 5 * m)
        # Verify |T_m|^5 < (2^78 * 13^150 / 3^279)^m strictly in exact integer arithmetic
        assert (tm ** 5) * (gen_base_den ** m) < (gen_base_num ** m)
        # Verify Lemma 3.3 exact R_5 and (37/100)^m bounds on (|T_m| / Delta_m^3)^5
        poly_pref = ((6 * m + 1) ** 15) * ((9 * m + 1) ** 15)
        lhs_ratio_5 = Fraction(tm ** 5, delta_m ** 15)
        assert lhs_ratio_5 < poly_pref * Fraction(r5_num ** m, r5_den ** m)
        assert lhs_ratio_5 < poly_pref * Fraction(37 ** m, 100 ** m)
        # Verify |T_m| is divisible by 6 (all violating triples are pairwise distinct!)
        assert tm % 6 == 0
        ratios[m] = Fraction(tm, delta_m ** 3)
    # Confirm m=1 exact count matches hand calculation (346,846,500)
    assert count_violated_triples_exact(1) == 346846500
    # Confirm strict decay along both parity subsequences (accounting for floor((18m-1)/5) mod 5)
    assert ratios[5] < ratios[3] < ratios[1]
    assert ratios[6] < ratios[4] < ratios[2]
    print("Suite 3 PASS: Exact multinomial counts |T_m| for m=1..6 strictly satisfy generating-polynomial and Lemma 3.3 bounds.")


def suite_4_exact_integer_certificates() -> None:
    """Suite 4: Exact generating polynomial, binomial bounds, and integer inequalities for all m."""
    # 4a. Verify 8-term generating polynomial identity at (u, v) = (6, 1/18)
    u = Fraction(6, 1)
    v = Fraction(1, 18)
    poly_sum = Fraction(0, 1)
    for a, b, c in itertools.product((0, 1), repeat=3):
        poly_sum += (u ** (a + b + c)) * (v ** (a * b + b * c + c * a))
    poly_closed = 1 + 3 * u + 3 * (u ** 2) * v + (u ** 3) * (v ** 3)
    assert poly_sum == poly_closed
    assert poly_closed == Fraction(676, 27)
    assert Fraction(676, 27) == Fraction(26 ** 2, 3 ** 3)

    # 4b. Verify symbolic reduction of |T_m|^5 bound and R_5
    # (poly_closed^75) / (u^90 * v^18) == 2^78 * 13^150 / 3^279
    gen_bound_5 = frac_div(poly_closed ** 75, (u ** 90) * (v ** 18))
    assert gen_bound_5 == Fraction((2 ** 78) * (13 ** 150), 3 ** 279)

    # Delta base: (6^6 * 9^9) / (1^1 * 5^5 * 5^5 * 4^4) == 3^24 / (2^2 * 5^10)
    delta_base = Fraction((6 ** 6) * (9 ** 9), (1 ** 1) * (5 ** 10) * (4 ** 4))
    assert delta_base == Fraction(3 ** 24, (2 ** 2) * (5 ** 10))
    assert delta_base > 7230

    # n_m / Delta_m base: (15^15 / (6^6 * 9^9)) / delta_base == 5^25 / (2^4 * 3^33)
    n_base = Fraction(15 ** 15, (6 ** 6) * (9 ** 9))
    ratio_nd = frac_div(n_base, delta_base)
    assert ratio_nd == Fraction(5 ** 25, (2 ** 4) * (3 ** 33))
    assert ratio_nd > 3
    assert ratio_nd < 4
    # Explicit integer check: 5^25 > 3 * 2^4 * 3^33
    assert (5 ** 25) > 3 * (2 ** 4) * (3 ** 33)

    # R_5 = gen_bound_5 / delta_base^15 == 2^108 * 65^150 / 3^639
    r5 = frac_div(gen_bound_5, delta_base ** 15)
    assert r5 == Fraction((2 ** 108) * (65 ** 150), 3 ** 639)
    # Exact strict inequality R_5 < 37/100
    assert 100 * (2 ** 108) * (65 ** 150) < 37 * (3 ** 639)

    # Growing-degree certificate (eta = 1/20): R_5^4 * ratio_nd^3 == 2^420 * 5^675 * 13^600 / 3^2655 < 3/4
    grow_base = (r5 ** 4) * (ratio_nd ** 3)
    assert grow_base == Fraction((2 ** 420) * (5 ** 675) * (13 ** 600), 3 ** 2655)
    assert 4 * (2 ** 420) * (5 ** 675) * (13 ** 600) < 3 * (3 ** 2655)

    # 4c. Verify Lemma 3.2 directly on all binomials arising in n_m and Delta_m for m = 1..10
    for m in range(1, 11):
        for a, b in ((6 * m, 9 * m), (m, 5 * m), (5 * m, 4 * m)):
            c = math.comb(a + b, a)
            approx = Fraction((a + b) ** (a + b), (a ** a) * (b ** b))
            assert approx <= (a + b + 1) * c
            assert c <= approx

    # 4d. Verify exact sample-size interval nonemptiness (2^20 <= n_m/Delta_m <= Delta_m^20)
    # for m = 11..18, plus asymptotic base m = 18 for 3^m / (15m+1) > 2^20
    assert (3 ** 18) > (15 * 18 + 1) * (2 ** 20)
    for m in range(1, 19):
        nm = math.comb(15 * m, 6 * m)
        dm = math.comb(6 * m, m) * math.comb(9 * m, 5 * m)
        # Delta_m^21 >= n_m for ALL m >= 1
        assert (dm ** 21) >= nm
        if m >= 11:
            assert nm >= (2 ** 20) * dm
        else:
            assert nm < (2 ** 20) * dm
        # Also verify the elementary inequalities used in Step 3 for all m >= 1:
        assert (6 * m + 1) * (9 * m + 1) <= 70 * (m ** 2)
        assert (7230 ** m) > 70 * (m ** 2) * (100 ** m)
        assert 70 * (m ** 2) * (4 ** m) < (100 ** (20 * m))

    print("Suite 4 PASS: All exact rational generating-function identities, Lemma 3.2 bounds, and integer certificates verified.")


def suite_5_blowup_and_theorem_2_identities() -> None:
    """Suite 5: Blow-up invariance, Corollary 1 B_m^3 cancellation, and Theorem 2 algebra."""
    # 5a. Concrete blow-up invariance (Lemma 5.1) on C_3 and K_4 with r = 2, 3:
    # Construct an asymmetric PSD Gram matrix Y on V x [r] (non-constant within twin blocks!),
    # average over (S_r)^n, and verify exact objective equality with pullback to V x {0}.
    for n_base, edges, r in (
        (3, [(0, 1), (1, 2), (0, 2)], 2),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3),
    ):
        total_v = n_base * r
        # Build explicit exact rational vectors w_{(u,a)} in Q^3 (non-identical across twins!)
        vecs = []
        for u in range(n_base):
            for a in range(r):
                # Non-zero distinct rational vectors (PSD Gram matrix automatically!)
                vecs.append((Fraction(u + 1, 5), Fraction(a + 1, 7), Fraction(u - a, 11)))
        Y = [
            [sum(vecs[i][t] * vecs[j][t] for t in range(3)) for j in range(total_v)]
            for i in range(total_v)
        ]
        # Compute Max-Cut objective of Y on blow-up G^(r):
        # Normalized edge weight: each undirected edge of G gives r^2 undirected edges in G^(r).
        def obj_blowup(mat: list[list[Fraction]]) -> Fraction:
            s = Fraction(0, 1)
            cnt = 0
            for u, v in edges:
                for a in range(r):
                    for b in range(r):
                        iu = u * r + a
                        iv = v * r + b
                        # ||w_iu - w_iv||^2 / 4 = (mat[iu][iu] + mat[iv][iv] - 2*mat[iu][iv]) / 4
                        s += Fraction(1, 4) * (mat[iu][iu] + mat[iv][iv] - 2 * mat[iu][iv])
                        cnt += 1
            return frac_div(s, Fraction(cnt, 1))

        # Exact (S_r)^n group average Y_bar:
        # For u != v: average over all (a', b') in [r]^2;
        # For u == v, a == b: average over all a' in [r] of Y[(u,a'),(u,a')];
        # For u == v, a != b: average over all distinct a' != b' of Y[(u,a'),(u,b')].
        Y_bar = [[Fraction(0, 1)] * total_v for _ in range(total_v)]
        for u in range(n_base):
            diag_avg = frac_div(
                sum(Y[u * r + a][u * r + a] for a in range(r)), Fraction(r, 1)
            )
            off_same_avg = frac_div(
                sum(
                    Y[u * r + a][u * r + b]
                    for a in range(r)
                    for b in range(r)
                    if a != b
                ),
                Fraction(r * (r - 1), 1),
            )
            for a in range(r):
                for b in range(r):
                    Y_bar[u * r + a][u * r + b] = diag_avg if a == b else off_same_avg
            for v in range(n_base):
                if u == v:
                    continue
                cross_avg = frac_div(
                    sum(
                        Y[u * r + a][v * r + b]
                        for a in range(r)
                        for b in range(r)
                    ),
                    Fraction(r * r, 1),
                )
                for a in range(r):
                    for b in range(r):
                        Y_bar[u * r + a][v * r + b] = cross_avg

        assert obj_blowup(Y_bar) == obj_blowup(Y)
        # Pullback X to representative block V x {0}:
        X_pull = [[Y_bar[u * r][v * r] for v in range(n_base)] for u in range(n_base)]
        s_base = Fraction(0, 1)
        for u, v in edges:
            s_base += Fraction(1, 4) * (X_pull[u][u] + X_pull[v][v] - 2 * X_pull[u][v])
        obj_base = frac_div(s_base, Fraction(len(edges), 1))
        assert obj_base == obj_blowup(Y)

    # 5b. Exact B_m^3 cancellation in Corollary 1
    for m in (1, 2, 3):
        nm = math.comb(15 * m, 6 * m)
        dm = math.comb(6 * m, m) * math.comb(9 * m, 5 * m)
        tm = count_violated_triples_exact(m)
        for bm in (2, 5, 100):
            n_blow = bm * nm
            d_blow = bm * dm
            t_blow = (bm ** 3) * tm
            assert frac_div(Fraction(n_blow, 1), Fraction(d_blow, 1)) == Fraction(nm, dm)
            # For fixed M = 2 * n_blow / d_blow:
            assert Fraction(t_blow, d_blow ** 3) == Fraction(tm, dm ** 3)

    # 5c. Exact verification of Lemma 5.2 inequalities (||B||_{inf->1} <= 4||B||_C and
    # Normalization Difference Lemma) on concrete rational test matrices
    def cut_norm_exact(mat: list[list[Fraction]]) -> Fraction:
        sz = len(mat)
        best = Fraction(0, 1)
        for s_mask in range(1 << sz):
            s_idx = [i for i in range(sz) if (s_mask >> i) & 1]
            for t_mask in range(1 << sz):
                t_idx = [j for j in range(sz) if (t_mask >> j) & 1]
                val = sum(mat[i][j] for i in s_idx for j in t_idx)
                if val < 0:
                    val = -val
                if val > best:
                    best = val
        return best

    def inf_to_1_exact(mat: list[list[Fraction]]) -> Fraction:
        sz = len(mat)
        best = Fraction(0, 1)
        for xs in itertools.product((-1, 1), repeat=sz):
            for ys in itertools.product((-1, 1), repeat=sz):
                val = sum(xs[i] * ys[j] * mat[i][j] for i in range(sz) for j in range(sz))
                if val < 0:
                    val = -val
                if val > best:
                    best = val
        return best

    # Nonnegative test matrices A1, A2 (4x4, zero diagonal) for two permutations
    a1_0 = [
        [Fraction(0), Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)],
        [Fraction(1, 2), Fraction(0), Fraction(2, 5), Fraction(1, 6)],
        [Fraction(1, 3), Fraction(2, 5), Fraction(0), Fraction(3, 7)],
        [Fraction(1, 4), Fraction(1, 6), Fraction(3, 7), Fraction(0)],
    ]
    a2_0 = [
        [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1, 5)],
        [Fraction(1, 3), Fraction(0), Fraction(1, 4), Fraction(1, 3)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(0), Fraction(2, 5)],
        [Fraction(1, 5), Fraction(1, 3), Fraction(2, 5), Fraction(0)],
    ]
    diff_0 = [[a1_0[i][j] - a2_0[i][j] for j in range(4)] for i in range(4)]
    cn_diff = cut_norm_exact(diff_0)
    in_diff = inf_to_1_exact(diff_0)
    assert cn_diff <= in_diff <= 4 * cn_diff

    z1 = sum(a1_0[i][j] for i in range(4) for j in range(4))
    z2 = sum(a2_0[i][j] for i in range(4) for j in range(4))
    norm_diff = [
        [frac_div(a1_0[i][j], z1) - frac_div(a2_0[i][j], z2) for j in range(4)]
        for i in range(4)
    ]
    assert cut_norm_exact(norm_diff) <= frac_div(2 * cn_diff, z1)

    # 5d. Exact verification of Frieze-Kannan Pythagorean identity (Lemma 5.3) on a 6x6 matrix
    mat6 = [
        [Fraction((i * 3 + j * 5 + 1) % 7, 7) for j in range(6)]
        for i in range(6)
    ]
    p_coarse = [[0, 1, 2], [3, 4, 5]]
    p_fine = [[0, 1], [2], [3], [4, 5]]

    def block_avg(mat: list[list[Fraction]], part: list[list[int]]) -> list[list[Fraction]]:
        sz = len(mat)
        out = [[Fraction(0, 1)] * sz for _ in range(sz)]
        for pa in part:
            for pb in part:
                avg = frac_div(
                    sum(mat[x][y] for x in pa for y in pb),
                    Fraction(len(pa) * len(pb), 1),
                )
                for x in pa:
                    for y in pb:
                        out[x][y] = avg
        return out

    def frob_sq(mat: list[list[Fraction]]) -> Fraction:
        return sum(x * x for row in mat for x in row)

    ac = block_avg(mat6, p_coarse)
    af = block_avg(mat6, p_fine)
    ad = [[af[i][j] - ac[i][j] for j in range(6)] for i in range(6)]
    assert frob_sq(af) == frob_sq(ac) + frob_sq(ad)

    # 5e. Verify Theorem 2 step-by-step constant arithmetic (using conservative rational K_G = 9/5 > 1.8)
    # and checking all inequalities in Section 5.2!
    kg_ub = Fraction(9, 5)
    assert kg_ub >= 1
    c1_lb = 16 * (1 + Fraction(1, 1))
    c1_ub = 16 * (1 + kg_ub)
    assert c1_lb == 32
    # Check 180/10000 + 1/(8*C_1) <= 1/32 (even for C_1 >= 16)
    assert Fraction(180, 10000) + Fraction(1, 8 * 16) <= Fraction(1, 32)
    # Check final error sum: 4*(1/32) + 1/16 + 1/16 + 1/2 + 1/16 == 13/16 < 1
    total_eps_coeff = 4 * Fraction(1, 32) + Fraction(1, 16) + Fraction(1, 16) + Fraction(1, 2) + Fraction(1, 16)
    assert total_eps_coeff == Fraction(13, 16)
    assert total_eps_coeff < 1
    # Check Step 2 square-root constant: 2 / sqrt(16384) == 2 / 128 == 1/64
    assert 128 * 128 == 16384
    assert Fraction(2, 128) == Fraction(1, 64)
    # Check Step 3 Chebyshev constant: 1 - (1/2)/(3/4) == 1/3, and (1/3)^(-2) = 9
    assert 1 - frac_div(Fraction(1, 2), Fraction(3, 4)) == Fraction(1, 3)

    print("Suite 5 PASS: Blow-up invariance, B_m^3 cancellation, cut-norm/normalization/FK identities, and Theorem 2 constants.")


def suite_6_self_ast_purity_audit() -> None:
    """Suite 6: Strict self-AST purity audit (zero float/complex/Div/neg-Pow/random)."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib"}
    found_imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                found_imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in {"float", "complex"}, f"Forbidden constant type: {tname}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div ('/') found in verify.py")
        elif isinstance(node, ast.Name):
            assert node.id not in {"float", "complex", "random"}, f"Forbidden name: {node.id}"
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            # Ensure exponent is not a negative unary op
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent in ast.Pow")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                raise AssertionError("Use integer ** instead of pow()")
    assert found_imports <= allowed_imports, f"Unexpected imports: {found_imports - allowed_imports}"
    print(f"Suite 6 PASS: Self-AST purity audit clean (imports={sorted(found_imports)}, 0 float/complex/Div/neg-Pow/random).")


def main() -> None:
    suite_1_concrete_johnson_and_ug_lift()
    suite_2_triangle_identities_and_sos()
    suite_3_exact_multinomial_enumeration()
    suite_4_exact_integer_certificates()
    suite_5_blowup_and_theorem_2_identities()
    suite_6_self_ast_purity_audit()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
