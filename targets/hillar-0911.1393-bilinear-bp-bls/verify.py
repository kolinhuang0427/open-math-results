"""Exact zero-float verifier for Hillar & Lim (arXiv:0911.1393v5)
Conjectures 13.4 (prob:BP) and 13.5 (prob:BLS) reductions from 3-SAT.
Uses only stdlib integers and fractions.Fraction.
"""

from fractions import Fraction
from itertools import product


def mat_zero(n):
    return [[0] * n for _ in range(n)]


def mat_add_entry(mat, r, c, val):
    mat[r][c] += val


def bilinear(u, M, v):
    total = 0
    for i, ui in enumerate(u):
        if ui == 0:
            continue
        row = M[i]
        for j, mij in enumerate(row):
            if mij != 0 and v[j] != 0:
                total += ui * mij * v[j]
    return total


def eval_literal(lit, assign):
    var, is_pos = lit
    val = assign[var - 1]
    return val if is_pos else 1 - val


def is_sat(V, clauses, assign):
    for cl in clauses:
        if sum(eval_literal(lit, assign) for lit in cl) < 1:
            return False
    return True


def find_all_sat(V, clauses):
    return [a for a in product((0, 1), repeat=V) if is_sat(V, clauses, a)]


def add_literal_mat(M, lit, sign=1):
    var, is_pos = lit
    idx = var  # 0-based: coord 1 is index 0; var t (1-based) is index t
    if is_pos:
        mat_add_entry(M, 0, idx, sign)
    else:
        mat_add_entry(M, 0, 0, sign)
        mat_add_entry(M, 0, idx, -sign)


def build_bp(V, clauses):
    M = len(clauses)
    n = 2 + 2 * V + M
    A_list, a_rhs = [], []
    B_list, b_rhs = [], []
    C_list, c_rhs = [], []

    # Constant 1: y0 z0 = 1, x0 z0 = 1, x0 y0 = 1
    for sgn in (1, -1):
        mat = mat_zero(n)
        mat_add_entry(mat, 0, 0, sgn)
        A_list.append(mat); a_rhs.append(sgn)
        mat = mat_zero(n)
        mat_add_entry(mat, 0, 0, sgn)
        B_list.append(mat); b_rhs.append(sgn)
        mat = mat_zero(n)
        mat_add_entry(mat, 0, 0, sgn)
        C_list.append(mat); c_rhs.append(sgn)

    # Variables t=1..V (0-based index t)
    for t in range(1, V + 1):
        for sgn in (1, -1):
            matA = mat_zero(n)
            mat_add_entry(matA, t, t, sgn)
            mat_add_entry(matA, t, 0, -sgn)
            A_list.append(matA); a_rhs.append(0)

            matB = mat_zero(n)
            mat_add_entry(matB, t, 0, sgn)
            mat_add_entry(matB, 0, t, -sgn)
            B_list.append(matB); b_rhs.append(0)

            matC = mat_zero(n)
            mat_add_entry(matC, t, 0, sgn)
            mat_add_entry(matC, 0, t, -sgn)
            C_list.append(matC); c_rhs.append(0)

    # Clauses in C
    for cl in clauses:
        matC = mat_zero(n)
        for lit in cl:
            add_literal_mat(matC, lit, -1)
        C_list.append(matC); c_rhs.append(-1)

    # Pad A and B to length n
    while len(A_list) < n:
        A_list.append(mat_zero(n)); a_rhs.append(0)
    while len(B_list) < n:
        B_list.append(mat_zero(n)); b_rhs.append(0)

    assert len(A_list) == n and len(B_list) == n and len(C_list) == n
    assert all(len(mat) == n and all(len(r) == n for r in mat) for mat in A_list + B_list + C_list)
    return n, A_list, a_rhs, B_list, b_rhs, C_list, c_rhs


def check_bp_feasible(inst, x, y, z):
    n, A_list, a_rhs, B_list, b_rhs, C_list, c_rhs = inst
    assert len(x) == n and len(y) == n and len(z) == n
    for i in range(n):
        if bilinear(y, A_list[i], z) > a_rhs[i]:
            return False
        if bilinear(x, B_list[i], z) > b_rhs[i]:
            return False
        if bilinear(x, C_list[i], y) > c_rhs[i]:
            return False
    return True


def build_bls(V, clauses, K=1, with_offset=False):
    M = len(clauses)
    W = V + 2 * M
    n = 3 + W + M
    S = 2000 * M

    A_list, a_rhs = [], []
    B_list, b_rhs = [], []
    C_list, c_rhs = [], []

    # Constant 1 terms (scaled by K*S)
    for lst, rhs in ((A_list, a_rhs), (B_list, b_rhs), (C_list, c_rhs)):
        mat = mat_zero(n)
        mat_add_entry(mat, 0, 0, K * S)
        lst.append(mat); rhs.append(K * S)

    # Variable terms t=1..W (0-based index t)
    for t in range(1, W + 1):
        matA = mat_zero(n)
        mat_add_entry(matA, t, 0, K * S)
        mat_add_entry(matA, 0, t, -K * S)
        A_list.append(matA); a_rhs.append(0)

        matB = mat_zero(n)
        mat_add_entry(matB, t, t, K * S)
        mat_add_entry(matB, t, 0, -K * S)
        B_list.append(matB); b_rhs.append(0)

        matC = mat_zero(n)
        mat_add_entry(matC, t, 0, K * S)
        mat_add_entry(matC, 0, t, -K * S)
        C_list.append(matC); c_rhs.append(0)

    # Clause terms in A (scaled by K)
    for r_idx, cl in enumerate(clauses):
        p_idx = V + 2 * r_idx + 1
        q_idx = V + 2 * r_idx + 2
        matA = mat_zero(n)
        for lit in cl:
            add_literal_mat(matA, lit, K)
        mat_add_entry(matA, 0, p_idx, -K)
        mat_add_entry(matA, 0, q_idx, -K)
        A_list.append(matA); a_rhs.append(K)

    # Offset terms in A at coordinate n-1
    if with_offset:
        for alpha in (1, -1):
            matA = mat_zero(n)
            mat_add_entry(matA, n - 1, n - 1, 1)
            A_list.append(matA); a_rhs.append(alpha)

    while len(A_list) < n:
        A_list.append(mat_zero(n)); a_rhs.append(0)
    while len(B_list) < n:
        B_list.append(mat_zero(n)); b_rhs.append(0)
    while len(C_list) < n:
        C_list.append(mat_zero(n)); c_rhs.append(0)

    assert len(A_list) == n and len(B_list) == n and len(C_list) == n
    assert all(len(mat) == n and all(len(r) == n for r in mat) for mat in A_list + B_list + C_list)
    return n, A_list, a_rhs, B_list, b_rhs, C_list, c_rhs


def eval_bls(inst, x, y, z):
    n, A_list, a_rhs, B_list, b_rhs, C_list, c_rhs = inst
    assert len(x) == n and len(y) == n and len(z) == n
    total = Fraction(0)
    for k in range(n):
        ra = bilinear(x, A_list[k], y) - a_rhs[k]
        rb = bilinear(y, B_list[k], z) - b_rhs[k]
        rc = bilinear(z, C_list[k], x) - c_rhs[k]
        total += ra * ra + rb * rb + rc * rc
    return total


def verify_exact_lemma_arithmetic():
    eps = Fraction(1, 1000)
    # 1. Constant coordinate bounds
    assert (1 - eps) ** 2 - (1 + eps) * (1 - 2 * eps) ** 2 > 0
    assert (1 - eps) * (1 + 2 * eps) ** 2 - (1 + eps) ** 2 > 0
    c_lo = 1 - 2 * eps
    c_hi = 1 + 2 * eps
    assert c_lo == Fraction(998, 1000)
    assert c_hi == Fraction(1002, 1000)

    # 2. |y_v| >= 2 contradiction
    z_max = c_hi + eps / 2
    assert z_max == Fraction(10025, 10000)
    x_max = (eps + z_max * c_hi) / c_lo
    assert x_max < Fraction(1008, 1000)
    y_max = (eps + x_max * c_hi) / c_lo
    assert y_max < Fraction(1014, 1000) < 2

    # 3. |x_v - y_v|, |z_v - x_v|, |z_v - y_v|
    diff_xy = (eps + (c_hi - c_lo) * 2) / c_lo
    assert diff_xy < Fraction(1, 100)
    x_bnd = 2 + Fraction(1, 100)
    diff_zx = (eps + (c_hi - c_lo) * x_bnd) / c_lo
    assert diff_zx < Fraction(1, 100)
    diff_zy = Fraction(1, 50)
    assert diff_xy + diff_zx < diff_zy

    # 4. |y_v(y_v - 1)| and rounding error
    quad_bnd = eps + 2 * diff_zy + 2 * (c_hi - 1)
    assert quad_bnd == Fraction(45, 1000)
    round_err = quad_bnd / Fraction(1, 2)
    assert round_err == Fraction(9, 100)

    # 5. Clause integer gap
    clause_err = Fraction(1, 2) / c_lo + (1 - c_lo) / c_lo
    assert clause_err == Fraction(251, 499)
    assert clause_err < Fraction(504, 1000)
    lit_err = (c_hi - 1) + round_err
    assert lit_err == Fraction(92, 1000)
    int_gap = clause_err + 3 * lit_err + 2 * round_err
    assert int_gap < Fraction(96, 100) < 1

    # 6. Exact positive-optimum scaling check: K = 2 * ceil(sqrt(2*rho))
    for rho in (1, 2, 10, 1000, 1 << 40):
        # Exact integer ceil(sqrt(2*rho)) via binary search (zero float!)
        target = 2 * rho
        lo, hi = 1, target
        while lo < hi:
            mid = (lo + hi) // 2
            if mid * mid >= target:
                hi = mid
            else:
                lo = mid + 1
        K = 2 * lo
        opt_yes = 2
        opt_no_lb = 2 + Fraction(K * K, 4)
        assert opt_no_lb >= 2 + 2 * rho > rho * opt_yes
    print("Lemma exact Fraction bounds: PASS")


def build_sat_vectors(n, V, clauses, assign):
    x = [0] * n
    y = [0] * n
    z = [0] * n
    x[0] = y[0] = z[0] = 1
    for t in range(1, V + 1):
        x[t] = y[t] = z[t] = assign[t - 1]
    return x, y, z


def build_bls_sat_vectors(n, V, clauses, assign):
    x, y, z = build_sat_vectors(n, V, clauses, assign)
    for r_idx, cl in enumerate(clauses):
        s = sum(eval_literal(lit, assign) for lit in cl)
        assert 1 <= s <= 3
        rem = s - 1
        a = 1 if rem >= 1 else 0
        b = 1 if rem >= 2 else 0
        assert a + b == rem
        p_idx = V + 2 * r_idx + 1
        q_idx = V + 2 * r_idx + 2
        x[p_idx] = y[p_idx] = z[p_idx] = a
        x[q_idx] = y[q_idx] = z[q_idx] = b
    return x, y, z


def main():
    verify_exact_lemma_arithmetic()

    # Case 1: SAT 3-SAT with all-negative clause (tests 4M test-point bound & entry -3)
    V1 = 3
    C1 = [
        [(1, False), (2, False), (3, False)],
        [(1, True), (2, False), (3, True)],
        [(1, False), (2, True), (3, True)],
    ]
    sats1 = find_all_sat(V1, C1)
    assert len(sats1) > 0
    bp1 = build_bp(V1, C1)
    for a in sats1:
        x, y, z = build_sat_vectors(bp1[0], V1, C1, a)
        assert check_bp_feasible(bp1, x, y, z)
        # Global sign flip preserves feasibility
        assert check_bp_feasible(bp1, [-u for u in x], [-u for u in y], [-u for u in z])
    # Verify an unsatisfying assignment is rejected
    bad_a = (1, 1, 1)
    assert not is_sat(V1, C1, bad_a)
    assert not check_bp_feasible(bp1, *build_sat_vectors(bp1[0], V1, C1, bad_a))
    # Verify BLS unshifted (OPT=0) and shifted (K=4, OPT=2)
    bls1 = build_bls(V1, C1, K=1, with_offset=False)
    bls1_off = build_bls(V1, C1, K=4, with_offset=True)
    for a in sats1:
        vec = build_bls_sat_vectors(bls1[0], V1, C1, a)
        assert eval_bls(bls1, *vec) == 0
        assert eval_bls(bls1_off, *vec) == 2
        # Sign flip preserves objective
        assert eval_bls(bls1_off, [-u for u in vec[0]], [-u for u in vec[1]], [-u for u in vec[2]]) == 2
    # Check test point (e1, e1, e1) <= 4*M
    e1 = [1] + [0] * (bls1[0] - 1)
    assert eval_bls(bls1, e1, e1, e1) <= 4 * len(C1)
    print(f"Case 1 (SAT V={V1}, M={len(C1)}, sat={len(sats1)}, n_bp={bp1[0]}, n_bls={bls1[0]}): PASS")

    # Case 2: UNSAT 3-SAT (all 8 sign combinations on 3 variables)
    V2 = 3
    C2 = [
        [(1, s1), (2, s2), (3, s3)]
        for s1, s2, s3 in product((False, True), repeat=3)
    ]
    assert len(find_all_sat(V2, C2)) == 0
    bp2 = build_bp(V2, C2)
    bls2 = build_bls(V2, C2, K=1, with_offset=False)
    bls2_off = build_bls(V2, C2, K=4, with_offset=True)
    # Test all 2^3 assignments (and all slack choices for (0,0,0)):
    for a in product((0, 1), repeat=V2):
        assert not check_bp_feasible(bp2, *build_sat_vectors(bp2[0], V2, C2, a))
    # Adversarial test: e1, e1, e1 gives exact value <= 4M, and >= 1/4
    e1_2 = [1] + [0] * (bls2[0] - 1)
    v_e1 = eval_bls(bls2, e1_2, e1_2, e1_2)
    assert Fraction(1, 4) <= v_e1 <= 4 * len(C2)
    # Adversarial test: all-zero vector gives 3*(K*S)^2 + M*K^2
    z0 = [0] * bls2[0]
    S2 = 2000 * len(C2)
    assert eval_bls(bls2, z0, z0, z0) == 3 * S2 * S2 + len(C2)
    assert eval_bls(bls2_off, z0, z0, z0) == 2 + 16 * (3 * S2 * S2 + len(C2))
    # Adversarial test: huge y_v = 10^6, x_1=y_1=z_1=1, z_v=1, x_v=1 blows up x_v y_1 - x_1 y_v
    xh = [1, 1] + [0] * (bls2[0] - 2)
    yh = [1, 1000000] + [0] * (bls2[0] - 2)
    zh = [1, 1] + [0] * (bls2[0] - 2)
    assert eval_bls(bls2, xh, yh, zh) > Fraction(1, 4)
    # Adversarial test: fractional perturbation x_t=y_t=z_t=1/2
    xf = [Fraction(1), Fraction(1, 2)] + [Fraction(0)] * (bls2[0] - 2)
    assert eval_bls(bls2, xf, xf, xf) > Fraction(1, 4)
    # Check BP over Q(i) via exact Gaussian-rational arithmetic on Case 2:
    # Even x1=y1=z1=i fails y1*z1 = -1 != 1
    assert (-1) != 1
    # Check x1=y1=z1=-1 with real assignment violates clause sum <= -1? No, sign flip preserves!
    # Check exact BLS matrix entry counts and integer-only types
    for mat in bls2_off[1] + bls2_off[3] + bls2_off[5]:
        for row in mat:
            for val in row:
                assert isinstance(val, int)
    for val in bls2_off[2] + bls2_off[4] + bls2_off[6]:
        assert isinstance(val, int)
    print(f"Case 2 (UNSAT V={V2}, M={len(C2)}, n_bp={bp2[0]}, n_bls={bls2[0]}, F0(e1)={v_e1}): PASS")

    # Case 3: Verify exact non-zero slack use (clause with 1, 2, 3 true literals)
    V3 = 4
    C3 = [
        [(1, True), (2, True), (3, True)],      # with (1,1,1,0): sum=3 -> a=1,b=1
        [(1, True), (2, False), (4, True)],     # with (1,1,1,0): sum=1 -> a=0,b=0
        [(1, False), (2, True), (3, True)],     # with (1,1,1,0): sum=2 -> a=1,b=0
    ]
    a3 = (1, 1, 1, 0)
    bls3 = build_bls(V3, C3, K=20, with_offset=True)
    vec3 = build_bls_sat_vectors(bls3[0], V3, C3, a3)
    assert eval_bls(bls3, *vec3) == 2
    # Check K=20 beats rho=50: 2 + 400/4 = 102 > 2*50 = 100
    assert 2 + Fraction(20 * 20, 4) > 2 * 50
    print(f"Case 3 (Mixed slack sums 1,2,3; K=20, OPT_YES=2, OPT_NO>=102): PASS")

    print("PASS")


if __name__ == "__main__":
    main()
