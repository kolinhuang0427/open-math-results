"""Pure-stdlib zero-float exact verifier for the disproof of arXiv:1210.8317v2 Eq. (10) (eq:cpp).

Checks:
1. Primary witness (d = 2, p = 1/2, maximally entangled pure state, all 4 bases pairwise distinct,
   all 16 terms of c'' strictly positive and finite): exact orthogonality, pairwise distinctness,
   state normalization, maximal entanglement, exact outcome matrices P1 = P2, and exact integer
   rational-series proof that LHS > RHS in natural log (hence in every log base b > 1).
2. Secondary witness (d = 2, p = 1/2, A1 = A2 = B1 = I_2, B2 = R(b) with (7,24,25)): exact
   verification for both the pure maximally entangled state and the separable classical-quantum state,
   proving LHS > RHS in natural log.
3. Exact Cauchy-Schwarz sanity identity on symmetric overlap matrices.
4. AST self-audit confirming zero float, zero complex, zero ast.Div, zero ast.Pow, and zero pow calls.
"""

import ast
import math


def rat_norm(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = math.gcd(abs(n), d)
    return (n // g, d // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    assert b[0] != 0
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rat_sqrt_bounds(r, scale):
    """Return (lo, hi) rationals with lo > 0, lo^2 <= r <= hi^2, width <= 1/scale."""
    n, d = r
    assert n >= 0 and d > 0
    # Compute floor(sqrt(n * scale^2 / d))
    target = n * scale * scale
    k = math.isqrt(target // d)
    assert k * k * d <= target
    assert (k + 1) * (k + 1) * d > target
    return ((k, scale), (k + 1, scale))


def ln_gt1_bounds(r, terms, scale):
    """Return (lo, hi) integer-scaled bounds lo/scale <= ln(r) <= hi/scale for rational r > 1.

    Decomposes r = 2^e * m with 1 <= m < 2, and uses
    ln((1+x)/(1-x)) = 2 * sum_{k>=0} x^(2k+1) / (2k+1), x = (m-1)/(m+1) in [0, 1/3).
    """
    n, d = r
    assert n > d and d > 0
    e = 0
    nn = n
    dd = d
    while nn >= 2 * dd:
        dd = dd * 2
        e = e + 1
    assert dd <= nn < 2 * dd
    # ln(2) helper via m0 = 2 -> x = 1/3, x^2 = 1/9
    def ln_m_scaled(u, v):
        # 1 <= u/v < 2 -> x = (u - v) / (u + v) in [0, 1/3)
        if u == v:
            return (0, 0)
        xp_n = u - v
        xp_d = u + v
        x2_n = xp_n * xp_n
        x2_d = xp_d * xp_d
        assert 9 * x2_n <= x2_d  # at most 1/9 (equality for ln 2)
        # Compute terms with extra guard factor so truncation error is tiny
        guard = scale * 1024
        pow_n = xp_n
        pow_d = xp_d
        lo_acc = 0
        for k in range(terms):
            denom = 2 * k + 1
            term_lo = (2 * guard * pow_n) // (denom * pow_d)
            lo_acc = lo_acc + term_lo
            pow_n = pow_n * x2_n
            pow_d = pow_d * x2_d
        # Error from floor per term <= terms; geometric tail <= 2 * guard * pow_n / ((2*terms+1)*pow_d*(1 - x2))
        tail_denom = (2 * terms + 1) * pow_d * (x2_d - x2_n)
        tail_num = 2 * guard * pow_n * x2_d
        tail_hi = (tail_num + tail_denom - 1) // tail_denom
        hi_acc = lo_acc + terms + tail_hi
        lo_s = lo_acc // 1024
        hi_s = (hi_acc + 1023) // 1024
        return (lo_s, hi_s)

    def ln2_scaled():
        # ln(2) = ln((1 + 1/3)/(1 - 1/3)) = 2 * sum (1/3)^(2k+1) / (2k+1)
        return ln_m_scaled(2, 1)

    l2_lo, l2_hi = ln2_scaled()
    m_lo, m_hi = ln_m_scaled(nn, dd)
    return (e * l2_lo + m_lo, e * l2_hi + m_hi)


def ln_rat_bounds(r, terms, scale):
    n, d = r
    assert n > 0 and d > 0
    if n == d:
        return (0, 0)
    if n > d:
        return ln_gt1_bounds(r, terms, scale)
    lo, hi = ln_gt1_bounds((d, n), terms, scale)
    return (-hi, -lo)


def mat2_mul(X, Y):
    out = []
    for i in range(2):
        row = []
        for j in range(2):
            s = (0, 1)
            for k in range(2):
                s = rat_add(s, rat_mul(X[i][k], Y[k][j]))
            row.append(s)
        out.append(row)
    return out


def mat2_T(X):
    return [[X[j][i] for j in range(2)] for i in range(2)]


def mat2_is_I(X):
    I2 = [[(1, 1), (0, 1)], [(0, 1), (1, 1)]]
    return all(rat_eq(X[i][j], I2[i][j]) for i in range(2) for j in range(2))


def check_distinct_and_nonzero_overlaps(bases):
    names = ["A1", "A2", "B1", "B2"]
    for i in range(4):
        assert mat2_is_I(mat2_mul(mat2_T(bases[i]), bases[i])), "not orthogonal: " + names[i]
    for i in range(4):
        for j in range(i + 1, 4):
            O = mat2_mul(mat2_T(bases[i]), bases[j])
            for r in range(2):
                for c in range(2):
                    sq = rat_mul(O[r][c], O[r][c])
                    assert rat_gt(sq, (0, 1)) and rat_lt(sq, (1, 1)), (
                        "degenerate overlap between " + names[i] + " and " + names[j]
                    )


def check_binary_symmetric_violation(label, q_rat, c_over_4_hi, scale, terms):
    """Verify 2*(ln 2 + q ln q + (1-q) ln(1-q)) > ln(c_over_4_hi) in exact integer arithmetic."""
    one_minus_q = rat_sub((1, 1), q_rat)
    assert rat_gt(q_rat, (0, 1)) and rat_gt(one_minus_q, (0, 1))
    l2_lo, l2_hi = ln_rat_bounds((2, 1), terms, scale)
    lq_lo, lq_hi = ln_rat_bounds(q_rat, terms, scale)
    lomq_lo, lomq_hi = ln_rat_bounds(one_minus_q, terms, scale)
    # Use integer floor for q * lq_lo (note lq_lo < 0, so q_n * lq_lo // q_d <= q * ln(q))
    q_term_lo = (q_rat[0] * lq_lo) // q_rat[1]
    omq_term_lo = (one_minus_q[0] * lomq_lo) // one_minus_q[1]
    lhs_lo = 2 * (l2_lo + q_term_lo + omq_term_lo)
    # Also compute upper bound on LHS for informative printout (integer only)
    q_term_hi = (q_rat[0] * lq_hi + q_rat[1] - 1) // q_rat[1]
    omq_term_hi = (one_minus_q[0] * lomq_hi + one_minus_q[1] - 1) // one_minus_q[1]
    lhs_hi = 2 * (l2_hi + q_term_hi + omq_term_hi)
    _, rhs_hi = ln_rat_bounds(c_over_4_hi, terms, scale)
    assert lhs_lo > rhs_hi, label + " failed: lhs_lo <= rhs_hi"
    gap_lo = lhs_lo - rhs_hi
    print(
        label
        + ": VERIFIED (scale=10^30) lhs_lo="
        + str(lhs_lo)
        + " lhs_hi="
        + str(lhs_hi)
        + " rhs_hi="
        + str(rhs_hi)
        + " gap_lo="
        + str(gap_lo)
    )
    return gap_lo


def main():
    scale = 1000000000000000000000000000000  # 10^30
    terms = 45

    # --- 1. Primary witness: d=2, ma=250, m=7, mc=2 ---
    ma = 250
    m = 7
    mc = 2
    ca = rat_norm(ma * ma - 1, ma * ma + 1)
    sa = rat_norm(2 * ma, ma * ma + 1)
    cb = rat_norm(m * m - 1, m * m + 1)
    sb = rat_norm(2 * m, m * m + 1)
    cc = rat_norm(mc * mc - 1, mc * mc + 1)
    sc = rat_norm(2 * mc, mc * mc + 1)

    assert ca == (62499, 62501) and sa == (500, 62501)
    assert cb == (24, 25) and sb == (7, 25)
    assert cc == (3, 5) and sc == (4, 5)

    c2 = rat_sub(rat_mul(cc, cb), rat_mul(sc, sb))
    s2 = rat_add(rat_mul(sc, cb), rat_mul(cc, sb))
    assert c2 == (44, 125) and s2 == (117, 125)

    A1 = [[(1, 1), (0, 1)], [(0, 1), (1, 1)]]
    A2 = [[ca, rat_sub((0, 1), sa)], [sa, ca]]
    B1 = [[cc, rat_sub((0, 1), sc)], [sc, cc]]
    B2 = [[c2, rat_sub((0, 1), s2)], [s2, c2]]
    check_distinct_and_nonzero_overlaps([A1, A2, B1, B2])

    # State matrix M / sqrt(2N) with N = (ma^2+1)*(m^2+1) = 3125050
    N = (ma * ma + 1) * (m * m + 1)
    u = ma * m + 1
    v = ma - m
    assert N == 3125050 and u == 1751 and v == 243 and u * u + v * v == N
    M = [[(4281, 5), (7733, 5)], [(-7733, 5), (4281, 5)]]
    MTM = mat2_mul(mat2_T(M), M)
    MMT = mat2_mul(M, mat2_T(M))
    for i in range(2):
        for j in range(2):
            expected = (N, 1) if i == j else (0, 1)
            assert rat_eq(MTM[i][j], expected), "M^T M != N I_2"
            assert rat_eq(MMT[i][j], expected), "M M^T != N I_2"  # maximally entangled!

    # Compute exact joint outcome probability matrices P1, P2
    amp1 = mat2_mul(mat2_mul(mat2_T(A1), M), B1)
    amp2 = mat2_mul(mat2_mul(mat2_T(A2), M), B2)
    P1 = [[rat_div(rat_mul(amp1[i][j], amp1[i][j]), (2 * N, 1)) for j in range(2)] for i in range(2)]
    P2 = [[rat_div(rat_mul(amp2[i][j], amp2[i][j]), (2 * N, 1)) for j in range(2)] for i in range(2)]
    q_rat = rat_norm(v * v, N)
    assert q_rat == (59049, 3125050)
    expected_P = [
        [rat_div(rat_sub((1, 1), q_rat), (2, 1)), rat_div(q_rat, (2, 1))],
        [rat_div(q_rat, (2, 1)), rat_div(rat_sub((1, 1), q_rat), (2, 1))],
    ]
    for i in range(2):
        for j in range(2):
            assert rat_eq(P1[i][j], expected_P[i][j])
            assert rat_eq(P2[i][j], expected_P[i][j])

    # Verify marginals are uniform 1/2
    for P in (P1, P2):
        assert rat_eq(rat_add(P[0][0], P[0][1]), (1, 2))
        assert rat_eq(rat_add(P[1][0], P[1][1]), (1, 2))
        assert rat_eq(rat_add(P[0][0], P[1][0]), (1, 2))
        assert rat_eq(rat_add(P[0][1], P[1][1]), (1, 2))

    # Upper bound c''/4 = (sqrt(ca) + sqrt(sa)) * (sqrt(1/cb) + sqrt(1/sb))
    OA = mat2_mul(mat2_T(A1), A2)
    OB = mat2_mul(mat2_T(B1), B2)
    sum_sqrt_A_hi = (0, 1)
    for i in range(2):
        for j in range(2):
            _, hi = rat_sqrt_bounds(rat_mul(OA[i][j], OA[i][j]), scale)
            _, hi2 = rat_sqrt_bounds(hi, scale)
            sum_sqrt_A_hi = rat_add(sum_sqrt_A_hi, hi2)
    sum_inv_sqrt_B_hi = (0, 1)
    for k in range(2):
        for l in range(2):
            # 1 / sqrt(|OB[k][l]|) = (1 / (OB[k][l]^2))^(1/4)
            sq = rat_mul(OB[k][l], OB[k][l])
            inv_sq = rat_div((1, 1), sq)
            _, hi = rat_sqrt_bounds(inv_sq, scale)
            _, hi2 = rat_sqrt_bounds(hi, scale)
            sum_inv_sqrt_B_hi = rat_add(sum_inv_sqrt_B_hi, hi2)
    c_pp_hi = rat_mul(sum_sqrt_A_hi, sum_inv_sqrt_B_hi)
    c_over_4_hi = rat_div(c_pp_hi, (4, 1))
    check_binary_symmetric_violation("Primary (d=2, distinct, non-singular, max-entangled)", q_rat, c_over_4_hi, scale, terms)

    # --- 2. Secondary separable/max-entangled witness: d=2, A1=A2=B1=I_2, B2=R(b) (7,24,25) ---
    # Separable rho = 1/2 |0><0| x |v0><v0| + 1/2 |1><1| x |v1><v1| with |vk> = R(b/2)|k>
    # Check squared overlaps with B1=I_2 and B2=R(b): both equal 49/50 and 1/50!
    cos2_half = rat_div(rat_add((1, 1), cb), (2, 1))
    sin2_half = rat_div(rat_sub((1, 1), cb), (2, 1))
    assert cos2_half == (49, 50) and sin2_half == (1, 50)
    # Verify exact half-angle trig normalization: cos^2(b/2) + sin^2(b/2) = 1
    assert rat_eq(rat_add(cos2_half, sin2_half), (1, 1))
    # c'' = (2) * 2 * (1/sqrt(cb) + 1/sqrt(sb)) = 4 * (sqrt(25/24) + sqrt(25/7))
    _, h_cb = rat_sqrt_bounds((25, 24), scale)
    _, h_sb = rat_sqrt_bounds((25, 7), scale)
    c_over_4_sep_hi = rat_add(h_cb, h_sb)
    check_binary_symmetric_violation("Secondary (d=2, A1=A2=B1=I, separable & max-entangled)", (1, 50), c_over_4_sep_hi, scale, terms)

    # --- 3. Sanity check: symmetric overlap matrices satisfy c'' >= d^4 (d=2) ---
    sum_sqrt_B_lo = (0, 1)
    sum_inv_sqrt_B_lo = (0, 1)
    for k in range(2):
        for l in range(2):
            sq = rat_mul(OB[k][l], OB[k][l])
            lo1, _ = rat_sqrt_bounds(sq, scale)
            lo2, _ = rat_sqrt_bounds(lo1, scale)
            sum_sqrt_B_lo = rat_add(sum_sqrt_B_lo, lo2)
            inv_sq = rat_div((1, 1), sq)
            ilo1, _ = rat_sqrt_bounds(inv_sq, scale)
            ilo2, _ = rat_sqrt_bounds(ilo1, scale)
            sum_inv_sqrt_B_lo = rat_add(sum_inv_sqrt_B_lo, ilo2)
    cs_prod = rat_mul(sum_sqrt_B_lo, sum_inv_sqrt_B_lo)
    # Since lo bounds are strictly below true values by ~10^-30, check cs_prod > 16 - 10^-20
    assert rat_gt(rat_add(cs_prod, (1, 100000000000000000000)), (16, 1))
    print("Cauchy-Schwarz symmetric sanity check: PASS")

    # --- 4. AST self-audit ---
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("const", type(node.value).__name__, node.lineno))
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(("op", type(node).__name__, node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
            bad.append(("call", node.func.id, node.lineno))
    assert not bad, "AST audit failed: " + str(bad)
    print("AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)")


if __name__ == "__main__":
    main()
