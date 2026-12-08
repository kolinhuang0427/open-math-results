"""Exact pure-stdlib verifier for PROOF.md (targets/hansen-tr13-021-ptf-degree).

Verifies all lemmas, bounds, and concrete multi-scale reduction witnesses for
Theorem 1 and Corollaries 1-3 (Hansen-Podolskii, ECCC TR13-021, Section 4)
using exclusively exact integer and rational arithmetic (zero floats, zero
complex numbers, zero ast.Div, zero negative ast.Pow).
"""

import itertools
import math
from fractions import Fraction


def sign_int(val):
    if val > 0:
        return 1
    if val < 0:
        return -1
    return 0


def ceil_log_base(val, base):
    """Exact integer ceil(log_base(val)) for integers val >= 1, base >= 2."""
    assert val >= 1 and base >= 2
    if val == 1:
        return 0
    if base == 2:
        return (val - 1).bit_length()
    k = 0
    p = 1
    while p < val:
        p *= base
        k += 1
    return k


def exact_det_bareiss(mat):
    """Exact determinant of an r x r integer matrix via Bareiss algorithm."""
    r = len(mat)
    if r == 0:
        return 1
    M = [row[:] for row in mat]
    sgn = 1
    prev_pivot = 1
    for k in range(r - 1):
        if M[k][k] == 0:
            swap_row = None
            for i in range(k + 1, r):
                if M[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            M[k], M[swap_row] = M[swap_row], M[k]
            sgn = -sgn
        pivot = M[k][k]
        for i in range(k + 1, r):
            for j in range(k + 1, r):
                num = M[i][j] * pivot - M[i][k] * M[k][j]
                assert num % prev_pivot == 0
                M[i][j] = num // prev_pivot
        prev_pivot = pivot
    return sgn * M[r - 1][r - 1]


def permutations_with_sign(r):
    res = []
    for perm in itertools.permutations(range(r)):
        inv = 0
        for i in range(r):
            for j in range(i + 1, r):
                if perm[i] > perm[j]:
                    inv += 1
        res.append((perm, 1 if inv % 2 == 0 else -1))
    return res


def exact_det_exp_sign(exps_sub, perms_with_sgn, base):
    """Exact sign of det([base^{exps_sub[k][j]}]) via Lemma 3 block evaluation."""
    r = len(exps_sub)
    c = max(1, ceil_log_base(math.factorial(r), base))
    terms = []
    for perm, sgn in perms_with_sgn:
        e = sum(exps_sub[k][perm[k]] for k in range(r))
        terms.append((e, sgn))
    terms.sort(key=lambda t: t[0], reverse=True)
    blocks = []
    cur = [terms[0]]
    for t in terms[1:]:
        if cur[-1][0] - t[0] < c:
            cur.append(t)
        else:
            blocks.append(cur)
            cur = [t]
    blocks.append(cur)
    for blk in blocks:
        beta = blk[-1][0]
        C = sum(sgn * (base ** (e - beta)) for e, sgn in blk)
        if C != 0:
            return sign_int(C)
    return 0


def eval_ptf_exact_truth_table(X, A_mat, weights_frac, base):
    """Exact evaluation of f(x) = [sum_j w_j * base^{A_j . x} >= 0] and zero detection."""
    n = len(X[0])
    s = len(A_mat[0])
    max_w_bits = max(
        max(abs(w.numerator).bit_length(), w.denominator.bit_length())
        for w in weights_frac if w != 0
    )
    # Gap large enough that any single nonzero block sum strictly dominates all later terms:
    # sum_{later} |w_j| * base^{-gap} < lcm_denom^{-1}
    gap = 2 * s * max_w_bits + s + 10
    f = []
    zero_count = 0
    for x in X:
        items = sorted(
            [(sum(x[i] * A_mat[i][j] for i in range(n)), weights_frac[j]) for j in range(s)],
            key=lambda t: t[0],
            reverse=True,
        )
        blocks = []
        cur = [items[0]]
        for it in items[1:]:
            if cur[-1][0] - it[0] < gap:
                cur.append(it)
            else:
                blocks.append(cur)
                cur = [it]
        blocks.append(cur)
        sgn_val = 0
        for blk in blocks:
            beta = blk[-1][0]
            C = sum(w * (base ** (e - beta)) for e, w in blk)
            if C != 0:
                sgn_val = 1 if C > 0 else -1
                break
        if sgn_val == 0:
            zero_count += 1
        f.append(1 if sgn_val >= 0 else 0)
    return f, zero_count


def check_deg_bound_exact(deg_val, n, r, base):
    """Verify exact inequality deg_val <= n * (c + sqrt(N)) * N^(N/2) without floats.

    Equivalently:
      deg_val <= n * c * N^(N/2) + n * N^((N+1)/2)
    Checked by exact integer squaring:
      If deg_val <= 0: trivial.
      Otherwise let A = n * c, B = n, N = (r-1)*n.
      We need deg_val <= (A + B * sqrt(N)) * sqrt(N^N), i.e.,
      deg_val^2 <= (A^2 + B^2 * N) * N^N + 2 * A * B * N^N * sqrt(N).
      A sufficient (and tight) integer bound using floor_sqrt = math.isqrt(N):
      deg_val^2 <= (A + B * isqrt(N))^2 * (N^N)  [wait: exact!]
      Even more exact: let L = (A + B * isqrt(N)) and R_sq = (A + B * sqrt(N))^2 * N^N.
      Since isqrt(N) <= sqrt(N), if deg_val^2 <= (A^2 + B^2*N + 2*A*B*isqrt(N)) * (N**N),
      then deg_val <= (A + B*sqrt(N)) * N^(N/2) holds strictly!
    """
    N = (r - 1) * n
    c = ceil_log_base(math.factorial(r), base)
    A = n * c
    B = n
    lhs = deg_val * deg_val
    rhs_lower = (A * A + B * B * N + 2 * A * B * math.isqrt(N)) * (N ** N)
    assert lhs <= rhs_lower, f"Degree bound failed: {deg_val} vs N={N}, c={c}"


def check_weight_bound_exact(max_w, r, deg_val, domain_max_abs):
    """Verify exact inequality max_w <= r^(r/2) * domain_max_abs^((r-1)*deg_val) via squaring."""
    lhs = max_w * max_w
    rhs = (r ** r) * (domain_max_abs ** (2 * (r - 1) * deg_val))
    assert lhs <= rhs, f"Weight bound failed: max_w_bits={max_w.bit_length()}"


def verify_lemma1_strictness_and_normalization():
    """Test Lemma 1 on a non-constant, non-strict length-4 PTF for PARITY_3
    with 3 exact zeros on f^{-1}(1) and no constant term.
    """
    X3 = list(itertools.product([0, 1], repeat=3))
    # Inflated non-strict PARITY_3:
    # 2^(5*x1 + 7*x2 + 9*x3) * (45*2^(3|x|) - 420*2^(2|x|) + 1008*2^(|x|) - 696)
    A_orig = [
        [5, 6, 7, 8],
        [7, 8, 9, 10],
        [9, 10, 11, 12],
    ]
    w_orig = [Fraction(-696), Fraction(1008), Fraction(-420), Fraction(45)]
    f_orig, zero_cnt = eval_ptf_exact_truth_table(X3, A_orig, w_orig, base=2)
    assert f_orig == [sum(x) % 2 for x in X3]
    assert zero_cnt == 3, f"Expected 3 exact zeros on weight-1 inputs, got {zero_cnt}"

    # Apply Lemma 1 exact perturbation: delta = mu / (2 * U) added to w_orig[0]
    vals = []
    for x in X3:
        v = sum(w_orig[j] * (1 << sum(x[i] * A_orig[i][j] for i in range(3))) for j in range(4))
        vals.append(v)
    mu = min(-vals[xi] for xi in range(8) if f_orig[xi] == 0)
    assert mu > 0
    U = max(1 << sum(x[i] * A_orig[i][0] for i in range(3)) for x in X3)
    delta = Fraction(mu.numerator, 2 * U * mu.denominator)
    assert delta > 0
    w_strict = [w_orig[0] + delta, w_orig[1], w_orig[2], w_orig[3]]
    f_strict, zero_cnt_strict = eval_ptf_exact_truth_table(X3, A_orig, w_strict, base=2)
    assert f_strict == f_orig
    assert zero_cnt_strict == 0

    # Row normalization: subtract mu_i = min_j A_orig[i][j]
    A_norm = []
    for i in range(3):
        mi = min(A_orig[i])
        A_norm.append([A_orig[i][j] - mi for j in range(4)])
    assert A_norm == [[0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3]]
    f_norm, zero_cnt_norm = eval_ptf_exact_truth_table(X3, A_norm, w_strict, base=2)
    assert f_norm == f_orig and zero_cnt_norm == 0


def verify_lemma2_chirotope_and_laplace():
    """Test Lemma 2: exact Laplace cofactor identity sum_i (-1)^i det(B_{\\i}) B_i = 0
    and minimal-circuit transfer on degenerate and generic matrices.
    """
    # Test 1: Degenerate matrix with many zero minors (PARITY_3 exponents, r=4)
    X3 = list(itertools.product([0, 1], repeat=3))
    A = [[1 << (j * sum(x)) for j in range(4)] for x in X3]
    A_prm = [[1 << (2 * j * sum(x)) for j in range(4)] for x in X3]  # Vandermonde in 4^|x|
    # Check both have identical minor signs (both depend strictly on distinct |x| values!)
    zero_minors = 0
    for S in itertools.combinations(range(8), 4):
        d1 = exact_det_bareiss([A[xi] for xi in S])
        d2 = exact_det_bareiss([A_prm[xi] for xi in S])
        assert sign_int(d1) == sign_int(d2)
        if d1 == 0:
            zero_minors += 1
    assert zero_minors == 61

    # Test Laplace identity on ALL C(8, 5) = 56 five-row submatrices B of A (with alternating eps)
    eps = [1 if sum(x) % 2 == 1 else -1 for x in X3]
    for T in itertools.combinations(range(8), 5):
        B = [[eps[xi] * A[xi][j] for j in range(4)] for xi in T]
        B_prm = [[eps[xi] * A_prm[xi][j] for j in range(4)] for xi in T]
        d = []
        d_prm = []
        for i in range(5):
            sgn_i = 1 if i % 2 == 0 else -1
            sub = [B[k] for k in range(5) if k != i]
            sub_p = [B_prm[k] for k in range(5) if k != i]
            di = sgn_i * exact_det_bareiss(sub)
            dpi = sgn_i * exact_det_bareiss(sub_p)
            assert sign_int(di) == sign_int(dpi)
            d.append(di)
            d_prm.append(dpi)
        # Verify sum_{i=0}^4 d_i B_i == 0 identically for every column c!
        for col in range(4):
            assert sum(d[i] * B[i][col] for i in range(5)) == 0
            assert sum(d_prm[i] * B_prm[i][col] for i in range(5)) == 0

    # Test 2: Explicit positive circuit transfer (infeasible sign assignment eps_bad)
    # On PARITY_3, rows 0 (|x|=0), 1 (|x|=1), 3 (|x|=2), 7 (|x|=3) form a basis;
    # row 2 (|x|=1) equals row 1! So with eps_bad[1]=+1, eps_bad[2]=-1, we have
    # v'_1 + v'_2 = 0 (minimal circuit k=1!). Extend {v'_1} to basis {v'_1, v'_0, v'_3, v'_7}.
    eps_bad = [1, 1, -1, 1, 1, 1, 1, 1]
    idx_5 = [2, 1, 0, 3, 7]  # x0=2, x1=1, y1=0, y2=3, y3=7
    B_bad = [[eps_bad[xi] * A[xi][j] for j in range(4)] for xi in idx_5]
    B_bad_p = [[eps_bad[xi] * A_prm[xi][j] for j in range(4)] for xi in idx_5]
    d_bad = [(1 if i % 2 == 0 else -1) * exact_det_bareiss([B_bad[k] for k in range(5) if k != i]) for i in range(5)]
    d_bad_p = [(1 if i % 2 == 0 else -1) * exact_det_bareiss([B_bad_p[k] for k in range(5) if k != i]) for i in range(5)]
    assert d_bad[0] != 0 and sign_int(d_bad[0]) == sign_int(d_bad[1])
    assert d_bad[2] == 0 and d_bad[3] == 0 and d_bad[4] == 0
    assert [sign_int(v) for v in d_bad] == [sign_int(v) for v in d_bad_p]
    sigma = sign_int(d_bad[0])
    assert sigma * d_bad[0] > 0 and sigma * d_bad[1] > 0
    for col in range(4):
        assert sigma * d_bad[0] * B_bad[0][col] + sigma * d_bad[1] * B_bad[1][col] == 0


def verify_end_to_end_reduction_case(name, n, base, A_orig, w_orig, J_cols, A_prm, S_vertex, domain_a=1):
    """Independently build the Lemma 3 minor-block system from A_orig[:, J_cols],
    verify every constraint on both z_orig and z_prm, verify ALL C(2^n, r) minor signs
    match, compute exact Cramer integer weights from S_vertex (Lemma 5), verify exact
    agreement on all 2^n inputs, and verify Theorem 1 / Corollary 3 degree & weight bounds.
    """
    X = list(itertools.product([0, 1], repeat=n))
    s = len(A_orig[0])
    r = len(J_cols)
    assert len(A_prm) == n and len(A_prm[0]) == r

    # 1. Exact truth table of original huge-degree PTF over {domain_a, domain_a * base}^n
    # Note: prod_i (domain_a * base^{x_i})^{a_{ij}} = domain_a^{sum_i a_{ij}} * base^{sum_i a_{ij} x_i}
    w_scaled = [w_orig[j] * (domain_a ** sum(A_orig[i][j] for i in range(n))) for j in range(s)]
    f_orig, _ = eval_ptf_exact_truth_table(X, A_orig, w_scaled, base=base)
    eps = [1 if bit == 1 else -1 for bit in f_orig]

    # 2. Restrict to J_cols and row-normalize (Lemma 1)
    A_sub = [[A_orig[i][j] for j in J_cols] for i in range(n)]
    A_norm = []
    zero_cols = []
    for i in range(n):
        mi = min(A_sub[i])
        row = [A_sub[i][j] - mi for j in range(r)]
        A_norm.append(row)
        zero_cols.append(row.index(0))
        assert A_prm[i][zero_cols[i]] == 0, f"{name}: A_prm[{i}][{zero_cols[i]}] must be 0"

    # 3. Map the N = (r - 1) * n variables
    var_map = {}
    cnt = 0
    for i in range(n):
        for j in range(r):
            if j != zero_cols[i]:
                var_map[(i, j)] = cnt
                cnt += 1
    N = (r - 1) * n
    assert cnt == N
    z_orig = [0] * N
    z_prm = [0] * N
    for (i, j), u in var_map.items():
        z_orig[u] = A_norm[i][j]
        z_prm[u] = A_prm[i][j]
        assert z_orig[u] >= 0 and z_prm[u] >= 0

    c = ceil_log_base(math.factorial(r), base)
    assert base ** c >= math.factorial(r) > math.factorial(r) - 1
    perms = permutations_with_sign(r)

    E_norm = [[sum(X[xi][i] * A_norm[i][j] for i in range(n)) for j in range(r)] for xi in range(len(X))]
    E_prm = [[sum(X[xi][i] * A_prm[i][j] for i in range(n)) for j in range(r)] for xi in range(len(X))]

    # 4. Build Lemma 3 minor-block constraints and verify BOTH z_orig and z_prm satisfy EVERY constraint,
    #    and verify ALL C(2^n, r) minor signs match EXACTLY!
    def L_vec(S, perm):
        v = [0] * N
        for k in range(r):
            xk = X[S[k]]
            j = perm[k]
            for i in range(n):
                if j != zero_cols[i]:
                    v[var_map[(i, j)]] = xk[i]
        return v

    has_nonzero_minor = False
    for S in itertools.combinations(range(len(X)), r):
        vals = [
            (sum(E_norm[S[k]][perm[k]] for k in range(r)), idx_p, perm)
            for idx_p, (perm, _) in enumerate(perms)
        ]
        vals.sort(key=lambda t: t[0], reverse=True)
        for t in range(len(vals) - 1):
            e1, _, p1 = vals[t]
            e2, _, p2 = vals[t + 1]
            diff = e1 - e2
            v1 = L_vec(S, p1)
            v2 = L_vec(S, p2)
            dv = [v1[u] - v2[u] for u in range(N)]
            # Verify matrix entries in {-1, 0, 1}
            assert all(entry in (-1, 0, 1) for entry in dv)
            val_orig = sum(dv[u] * z_orig[u] for u in range(N))
            val_prm = sum(dv[u] * z_prm[u] for u in range(N))
            assert val_orig == diff
            if diff < c:
                assert 0 <= diff <= c - 1
                assert val_prm == diff, f"{name}: intra-block equality failed"
            else:
                assert val_prm >= c, f"{name}: inter-block inequality failed"

        # Verify exact minor sign preservation!
        s_orig = exact_det_exp_sign([E_norm[xi] for xi in S], perms, base=base)
        s_prm = exact_det_exp_sign([E_prm[xi] for xi in S], perms, base=base)
        assert s_orig == s_prm, f"{name}: minor sign mismatch on S={S}"
        if n == 3:
            mat_prm = [[base ** E_prm[xi][j] for j in range(r)] for xi in S]
            assert sign_int(exact_det_bareiss(mat_prm)) == s_prm, (
                f"{name}: direct Bareiss sign mismatch on S={S}"
            )
        if s_orig != 0:
            has_nonzero_minor = True
    assert has_nonzero_minor, f"{name}: matrix not full rank r={r}"

    # 5. Lemma 5: Exact integer monomial matrix M_y[xi][j] = prod_i (domain_a * base^{x_i})^{a'_{ij}}
    #    and exact Cramer vertex weight recovery on S_vertex!
    M_y = [
        [
            (domain_a ** sum(A_prm[i][j] for i in range(n))) * (base ** E_prm[xi][j])
            for j in range(r)
        ]
        for xi in range(len(X))
    ]
    sub_S = [M_y[xi] for xi in S_vertex]
    det_S = exact_det_bareiss(sub_S)
    assert det_S != 0, f"{name}: S_vertex is singular"
    sgn_det = sign_int(det_S)
    abs_det = abs(det_S)
    w_cramer = []
    for j in range(r):
        sub_j = [row[:] for row in sub_S]
        for k in range(r):
            sub_j[k][j] = eps[S_vertex[k]]
        w_cramer.append(sgn_det * exact_det_bareiss(sub_j))

    # Verify exact strict separation on ALL 2^n inputs with margin >= |det_S| >= 1!
    for xi in range(len(X)):
        val = sum(w_cramer[j] * M_y[xi][j] for j in range(r))
        assert eps[xi] * val >= abs_det >= 1, f"{name}: separation failed at x={X[xi]}"
        if xi in S_vertex:
            assert eps[xi] * val == abs_det, f"{name}: vertex binding failed at x={X[xi]}"

    # 6. Verify Theorem 1 / Corollary 3 exact degree and weight bounds over nonzero support!
    nz_cols = [j for j in range(r) if w_cramer[j] != 0]
    assert len(nz_cols) == r, f"{name}: unexpected zero Cramer weight; requires support pruning"
    new_deg = max(sum(A_prm[i][j] for i in range(n)) for j in nz_cols)
    check_deg_bound_exact(new_deg, n, r, base)
    max_w = max(abs(w_cramer[j]) for j in nz_cols)
    check_weight_bound_exact(max_w, len(nz_cols), new_deg, abs(domain_a) * base)
    return f_orig, w_cramer, new_deg


def verify_exact_length_padding_remark(X3, A_prm, w_cramer, f_expected, target_s):
    """Verify the Exact-Length Padding Remark on rank-deficient s=4 -> r=3 case."""
    n = 3
    # Keep nonzero terms of P'
    terms = []
    used_y1_powers = set()
    for j in range(len(w_cramer)):
        if w_cramer[j] != 0:
            exps = tuple(A_prm[i][j] for i in range(n))
            terms.append((w_cramer[j], exps))
            if exps[1] == 0 and exps[2] == 0:
                used_y1_powers.add(exps[0])
    r_nz = len(terms)
    assert r_nz < target_s
    # Choose target_s - r_nz smallest unused powers of y1 in {0..target_s-1}
    T = [t for t in range(target_s) if t not in used_y1_powers][: target_s - r_nz]
    assert len(T) == target_s - r_nz
    scale = 1 << target_s
    padded_terms = [(scale * w, exps) for w, exps in terms] + [(1, (t, 0, 0)) for t in T]
    assert len(padded_terms) == target_s
    # All monomials pairwise distinct and all coefficients nonzero
    assert len({exps for _, exps in padded_terms}) == target_s
    assert all(w != 0 for w, _ in padded_terms)
    # Verify exact sign match on all 2^3 inputs
    for xi, x in enumerate(X3):
        val = sum(w * (1 << sum(x[i] * exps[i] for i in range(n))) for w, exps in padded_terms)
        assert (val > 0) == (f_expected[xi] == 1) and val != 0
    padded_deg = max(sum(exps) for _, exps in padded_terms)
    orig_deg = max(sum(exps) for _, exps in terms)
    assert padded_deg <= max(orig_deg, target_s - 1)


def verify_zero_weight_support_pruning():
    """Regression test for iterative zero-weight column pruning in Theorem 1 / Corollary 3.

    On n=2, s=r=3, P(y) = -3 + 2 y_1 + 2^{-1000} y_2^{100} over {1, 2}^2 has reduced
    minimal exponents A' = [[0, 1, 0], [0, 0, 4]] (monomials 1, y_1, y_2^4).
    Single-pass Lemma 5 on vertex S = {0, 1, 2} yields w' = (-45, 30, 0), whose effective
    nonzero support is {0, 1} of degree 1, violating |w'_j| <= 3^{3/2} 2^{2*1} (45^2 > 432).
    Pruning to J* = {0, 1} and re-applying Lemma 5 yields w* = (-3, 2), strictly computing f
    with deg(P') = 1 and |w*_j| = 3 <= 2^{2/2} 2^{1*1} = 4.
    """
    n = 2
    X2 = list(itertools.product([0, 1], repeat=n))
    A_orig = [[0, 1, 0], [0, 0, 100]]
    w_orig = [Fraction(-3), Fraction(2), Fraction(1, 1 << 1000)]
    f_orig, zero_cnt = eval_ptf_exact_truth_table(X2, A_orig, w_orig, base=2)
    assert f_orig == [x[0] for x in X2] and zero_cnt == 0
    eps = [1 if bit == 1 else -1 for bit in f_orig]

    # Reduced exponents A_prm = [[0, 1, 0], [0, 0, 4]] preserve all C(4, 3) = 4 minor signs
    A_prm = [[0, 1, 0], [0, 0, 4]]
    perms3 = permutations_with_sign(3)
    E_orig = [[sum(x[i] * A_orig[i][j] for i in range(n)) for j in range(3)] for x in X2]
    E_prm = [[sum(x[i] * A_prm[i][j] for i in range(n)) for j in range(3)] for x in X2]
    for S in itertools.combinations(range(4), 3):
        s_o = exact_det_exp_sign([E_orig[xi] for xi in S], perms3, base=2)
        s_p = exact_det_exp_sign([E_prm[xi] for xi in S], perms3, base=2)
        assert s_o == s_p
        mat_p = [[1 << E_prm[xi][j] for j in range(3)] for xi in S]
        assert sign_int(exact_det_bareiss(mat_p)) == s_p

    # Pass 1 (single-pass Lemma 5 on S_vertex = [0, 1, 2]):
    M_full = [[1 << E_prm[xi][j] for j in range(3)] for xi in range(4)]
    S1 = [0, 1, 2]
    sub1 = [M_full[xi] for xi in S1]
    det1 = exact_det_bareiss(sub1)
    assert det1 == -15
    sgn1 = sign_int(det1)
    w1 = []
    for j in range(3):
        sub_j = [row[:] for row in sub1]
        for k in range(3):
            sub_j[k][j] = eps[S1[k]]
        w1.append(sgn1 * exact_det_bareiss(sub_j))
    assert w1 == [-45, 30, 0]
    for xi in range(4):
        val = sum(w1[j] * M_full[xi][j] for j in range(3))
        assert eps[xi] * val >= abs(det1) >= 1
    # Verify single-pass weight violates deg(P') = 1 bound: 45^2 = 2025 > 432 = 3^3 * 2^(2*2*1)
    J_nz = [j for j in range(3) if w1[j] != 0]
    assert J_nz == [0, 1]
    deg_nz = max(sum(A_prm[i][j] for i in range(n)) for j in J_nz)
    assert deg_nz == 1
    assert max(abs(w) for w in w1) ** 2 > (3 ** 3) * (2 ** (2 * 2 * deg_nz))

    # Pass 2 (support-pruned Lemma 5 on J* = [0, 1], S* = [0, 2]):
    M_pruned = [[M_full[xi][j] for j in J_nz] for xi in range(4)]
    S2 = [0, 2]
    sub2 = [M_pruned[xi] for xi in S2]
    det2 = exact_det_bareiss(sub2)
    assert det2 == 1
    sgn2 = sign_int(det2)
    w2 = []
    for j in range(len(J_nz)):
        sub_j = [row[:] for row in sub2]
        for k in range(len(J_nz)):
            sub_j[k][j] = eps[S2[k]]
        w2.append(sgn2 * exact_det_bareiss(sub_j))
    assert w2 == [-3, 2]
    assert all(w != 0 for w in w2)
    for xi in range(4):
        val = sum(w2[j] * M_pruned[xi][j] for j in range(len(J_nz)))
        assert eps[xi] * val >= abs(det2) >= 1
    check_weight_bound_exact(max(abs(w) for w in w2), len(J_nz), deg_nz, 2)
    check_weight_bound_exact(max(abs(w) for w in w2), 3, deg_nz, 2)



def verify_lemma4_pointed_polyhedra():
    """Directly verify Lemma 4 (vertex bound, extreme-ray cofactor annihilator Eg=0
    and bound, and fractional-part reduction z' = z - sum floor(lambda_q) g^{(q)})
    on concrete pointed polyhedra in dimensions N = 1, 2, 3, 4, 5.
    """
    # Test N=1: z >= 3 (H = [[-1]], h = [-3], c = 3), starting point z = 10^12
    # Vertex v = 3, ray g = (1), lambda = 10^12 - 3 -> z' = 3
    N = 1
    c = 3
    v = 3
    g = 1
    assert v * v <= c * c * (N ** N)
    assert g * g <= N ** (N - 1)
    z_orig = 10 ** 12
    lam = Fraction(z_orig - v, g)
    z_red = z_orig - (lam.numerator // lam.denominator) * g
    assert z_red == 3 and z_red >= 3 and z_red * z_red <= (c + math.isqrt(N)) ** 2 * (N ** N)

    # Test N=2..5: construct pointed polyhedron {z >= 0 : z_0 - z_1 <= c, -z_0 + z_1 <= 1,
    # z_1 - z_2 <= c, ..., z_{N-1} >= 1} and an explicit rank-(N-1) ray matrix E
    for N in range(2, 6):
        c = 5
        # Build (N-1) x N submatrix E with entries in {-1, 0, 1} of rank N-1:
        # Rows: z_0 - z_1 = 0, z_1 - z_2 = 0, ..., z_{N-2} - z_{N-1} = 0 (ray along (1,1,...,1))
        # Plus test a non-trivial E with entries {-1, 0, 1}:
        # Row k (0 <= k <= N-2): z_k - z_{k+1} - z_{(k+2)%N} ... wait, keep ray nonnegative!
        # Take Fibonacci-like positive ray: z_0 - z_1 = 0, z_0 + z_1 - z_2 = 0, z_1 + z_2 - z_3 = 0, ...
        E = [[0] * N for _ in range(N - 1)]
        E[0][0] = 1
        E[0][1] = -1
        for k in range(1, N - 1):
            E[k][k - 1] = 1
            E[k][k] = 1
            E[k][k + 1] = -1
        # Compute cofactor vector g_t = (-1)^t det(E_{\t}) (0-indexed t = 0..N-1)
        g = []
        for t in range(N):
            sgn_t = 1 if t % 2 == 0 else -1
            sub = [[E[row][col] for col in range(N) if col != t] for row in range(N - 1)]
            g.append(sgn_t * exact_det_bareiss(sub))
        # Orient g so g >= 0
        if g[0] < 0:
            g = [-val for val in g]
        assert any(val != 0 for val in g)
        assert all(val >= 0 for val in g), f"Expected nonnegative ray, got {g}"
        # Verify E g == 0 identically!
        for row in E:
            assert sum(row[t] * g[t] for t in range(N)) == 0
        # Verify Hadamard bound g_t^2 <= (N-1)^(N-1) < N^(N-1)
        for val in g:
            assert val * val <= (N - 1) ** (N - 1) < N ** (N - 1)

        # Build vertex D v = h_D with D = [E; e_0^T] and h_D = [0,...,0, c], plus huge integer point z = v + lambda * g
        D = [row[:] for row in E] + [[1] + [0] * (N - 1)]
        h_D = [0] * (N - 1) + [c]
        det_D = exact_det_bareiss(D)
        assert det_D != 0
        v_frac = []
        for t in range(N):
            Dt = [row[:] for row in D]
            for row_i in range(N):
                Dt[row_i][t] = h_D[row_i]
            vt = Fraction(exact_det_bareiss(Dt), det_D)
            v_frac.append(vt)
            # Verify vertex bound vt^2 <= c^2 * N^N
            assert vt.numerator * vt.numerator <= c * c * (N ** N) * vt.denominator * vt.denominator
        # Verify D v == h_D
        for row_i in range(N):
            assert sum(D[row_i][t] * v_frac[t] for t in range(N)) == h_D[row_i]

        # Test fractional-part reduction on z = v + (10^9 + 1/3) * g (ensure integer z!)
        # Note v_frac is integer here since det_D = +-1; add integer multiple 10^9 * g
        assert all(vf.denominator == 1 for vf in v_frac)
        v_int = [vf.numerator for vf in v_frac]
        # Shift by a rational vertex-interior offset: pick z = v_int + (10**9) * g + g = v + (10**9 + 1) * g
        # Also test non-integer lambda by taking v_mid = v_int + Fraction(1, 2) * g? Wait: z = v_int + 10**9 * g
        # Better: let v_poly = v_int (so v_mid = v_int + (1/2) * g if g even, or just shift a vertex of [v, v+g]!)
        lam = Fraction(10 ** 9, 1)
        z_big = [v_int[t] + 10 ** 9 * g[t] for t in range(N)]
        z_red = [z_big[t] - (lam.numerator // lam.denominator) * g[t] for t in range(N)]
        assert z_red == v_int
        for t in range(N):
            assert z_red[t] >= 0
            assert z_red[t] * z_red[t] <= (c + math.isqrt(N)) ** 2 * (N ** N)

    # Genuine fractional-vertex & fractional-lambda test (N=2):
    # P = {z >= 0 : z0 - z1 = 0, -z0 - z1 <= -1} (c=1).
    # Unique vertex v = (1/2, 1/2), extreme ray g = (1, 1).
    # Integer point z_big = (10^12 + 1, 10^12 + 1) = v + (10^12 + 1/2) * g.
    D_frac = [[1, -1], [-1, -1]]
    h_frac = [0, -1]
    det_Df = exact_det_bareiss(D_frac)
    assert det_Df == -2
    v_f = [
        Fraction(exact_det_bareiss([[h_frac[0], D_frac[0][1]], [h_frac[1], D_frac[1][1]]]), det_Df),
        Fraction(exact_det_bareiss([[D_frac[0][0], h_frac[0]], [D_frac[1][0], h_frac[1]]]), det_Df),
    ]
    assert v_f == [Fraction(1, 2), Fraction(1, 2)]
    g_f = [1, 1]
    lam_f = Fraction(2 * (10 ** 12) + 1, 2)
    z_big_f = [v_f[t] + lam_f * g_f[t] for t in range(2)]
    assert all(q.denominator == 1 for q in z_big_f)
    z_big_int = [q.numerator for q in z_big_f]
    floor_lam = lam_f.numerator // lam_f.denominator
    frac_lam = lam_f - floor_lam
    assert frac_lam == Fraction(1, 2)
    z_red_f = [z_big_int[t] - floor_lam * g_f[t] for t in range(2)]
    assert z_red_f == [1, 1]
    assert [v_f[t] + frac_lam * g_f[t] for t in range(2)] == [Fraction(1, 1), Fraction(1, 1)]
    # Verify feasibility in P and Lemma 4 bound (c=1, N=2): z_red_f <= (1 + sqrt(2)) * 2
    assert z_red_f[0] - z_red_f[1] == 0 and z_red_f[0] + z_red_f[1] >= 1
    assert all(z * z <= (1 + math.isqrt(2)) ** 2 * (2 ** 2) for z in z_red_f)


def verify_algebraic_bounds_and_multilinear():
    """Verify Corollary 1, 2, 3 exact inequalities and multilinear interpolation."""
    # 1. Verify 2^c >= r! > r! - 1 for r = 2..25 and base m in {2, 3, 5}
    for base in (2, 3, 5):
        for r in range(2, 26):
            fact_r = math.factorial(r)
            c = ceil_log_base(fact_r, base)
            assert c >= 1
            assert base ** c >= fact_r > fact_r - 1
            assert base ** (c - 1) < fact_r

    # 2. Verify N * (N-1)^((N-1)/2) <= sqrt(N) * N^(N/2), i.e., N^2 * (N-1)^(N-1) <= N^(N+1)
    for N in range(2, 41):
        assert N * N * ((N - 1) ** (N - 1)) <= N ** (N + 1)

    # 3. Verify Corollary 1 sharpening over TR13-021 Prop. 16 at s = 3 for n = 1..30:
    #    d(n, 3) = n * (3 + sqrt(2n)) * (2n)^n < (3n + 6) * (3n + 5)^((3n+5)/2) * 2^(3n+5)
    #    Use upper integer bound 3 + isqrt(2n) + 1 > 3 + sqrt(2n) and square both sides!
    for n in range(1, 31):
        lhs_upper = n * (3 + math.isqrt(2 * n) + 1) * ((2 * n) ** n)
        lhs_sq = lhs_upper * lhs_upper
        rhs_sq = ((3 * n + 6) ** 2) * ((3 * n + 5) ** (3 * n + 5)) * (1 << (6 * n + 10))
        assert lhs_sq < rhs_sq

    # 4. Verify Corollary 2(3) universal bound d(n, 2^n - 1) < 2^(n^2 * 2^n) for n = 2..8
    for n in range(2, 9):
        r0 = (1 << n) - 1
        N0 = (r0 - 1) * n
        c0 = ceil_log_base(math.factorial(r0), 2)
        pref_upper = n * (c0 + math.isqrt(N0) + 1)
        # Check pref_upper^2 * N0^N0 < (2^(n^2 * 2^n))^2 = 2^(2 * n^2 * 2^n)
        lhs_sq = pref_upper * pref_upper * (N0 ** N0)
        rhs_sq = 1 << (2 * n * n * (1 << n))
        assert lhs_sq < rhs_sq, f"Universal bound failed at n={n}"

    # 5. Verify multilinear interpolation P_mult(y) for all functions on n=1 (4), n=2 (16),
    #    n=3 (256), and deterministic sample of 64 functions on n=4!
    for n, masks in [
        (1, range(4)),
        (2, range(16)),
        (3, range(256)),
        (4, [(k * 2654435761) & 0xFFFF for k in range(64)]),
    ]:
        X = list(itertools.product([0, 1], repeat=n))
        m_pts = 1 << n
        for mask in masks:
            f = [(mask >> idx) & 1 for idx in range(m_pts)]
            # Expand P_mult(y) into monomial coefficients keyed by subset bitmask S in 0..2^n-1
            coeffs = [0] * m_pts
            coeffs[0] = -1
            for idx, a in enumerate(X):
                if f[idx] == 0:
                    continue
                # Product over i of (y_i - 1) if a_i==1 else (2 - y_i)
                poly = {0: 2}
                for i in range(n):
                    new_poly = {}
                    c_const = -1 if a[i] == 1 else 2
                    c_yi = 1 if a[i] == 1 else -1
                    bit = 1 << i
                    for S_mask, val in poly.items():
                        new_poly[S_mask] = new_poly.get(S_mask, 0) + val * c_const
                        new_poly[S_mask | bit] = new_poly.get(S_mask | bit, 0) + val * c_yi
                    poly = new_poly
                for S_mask, val in poly.items():
                    coeffs[S_mask] += val
            # Verify P_mult(y) == 2*f(y) - 1 on ALL y in {1, 2}^n, length <= 2^n, deg <= n
            for idx, x in enumerate(X):
                val = 0
                for S_mask, c_S in enumerate(coeffs):
                    if c_S == 0:
                        continue
                    mon = 1
                    for i in range(n):
                        if (S_mask >> i) & 1:
                            mon *= (1 << x[i])
                    val += c_S * mon
                expected = 1 if f[idx] == 1 else -1
                assert val == expected
            assert max(abs(c_S) for c_S in coeffs) <= 2 * (4 ** n) + 1


def main():
    verify_lemma1_strictness_and_normalization()
    verify_lemma2_chirotope_and_laplace()
    verify_lemma4_pointed_polyhedra()
    verify_algebraic_bounds_and_multilinear()
    verify_zero_weight_support_pruning()

    X3 = list(itertools.product([0, 1], repeat=3))

    # End-to-end verification of 8 multi-scale adversarial reduction witnesses:
    # 1. n=3, s=4: relative exponent gaps 10^2..10^9 compressed to degree 1263
    verify_end_to_end_reduction_case(
        "case1_multiscale_n3_s4", 3, 2,
        [[0, 10 ** 3, 10 ** 6, 10 ** 9],
         [10 ** 5, 0, 10 ** 8, 10 ** 2],
         [10 ** 7, 10 ** 4, 0, 10 ** 9 + 1]],
        [Fraction(3, 1), Fraction(-5, 1), Fraction(7, 2), Fraction(-2, 1)],
        [0, 1, 2, 3],
        [[0, 11, 84, 628], [45, 0, 320, 6], [169, 23, 0, 629]],
        [0, 2, 3, 6],
    )

    # 2. n=3, s=4: coupled 2^-400 and 2^-300 fractional cancellation compressed to deg 146
    verify_end_to_end_reduction_case(
        "case2_adv_cancel_n3_s4", 3, 2,
        [[10 ** 6, 10 ** 6, 0, 10 ** 3],
         [0, 1, 10 ** 5, 10 ** 5],
         [10 ** 4, 10 ** 4 + 2, 0, 1]],
        [Fraction((1 << 400) + 1, 1 << 400), Fraction(-1, 1),
         Fraction((1 << 300) + 1, 1 << 300), Fraction(-1, 1)],
        [0, 1, 2, 3],
        [[127, 127, 0, 9], [0, 1, 48, 48], [16, 18, 0, 1]],
        [0, 1, 3, 4],
    )

    # 3. n=3, s=4: inflated non-strict PARITY_3 (exact zeros on f^{-1}(1), 61/70 zero minors)
    verify_end_to_end_reduction_case(
        "case3_nonstrict_parity3_n3_s4", 3, 2,
        [[500000 + j for j in range(4)],
         [700000 + j for j in range(4)],
         [900000 + j for j in range(4)]],
        [Fraction(-696), Fraction(1008), Fraction(-420), Fraction(45)],
        [0, 1, 2, 3],
        [[0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3]],
        [1, 0, 3, 7],
    )

    # 4. n=3, s=4 -> r=3 rank-deficient case + exact-length-4 padding remark
    f4, w4_cramer, _ = verify_end_to_end_reduction_case(
        "case4_rankdef_n3_s4_to_r3", 3, 2,
        [[1000000, 1000001, 1000002, 1000000],
         [2000000, 2000000, 2000000, 2000005],
         [3000000, 3000000, 3000000, 3000000]],
        [Fraction(3), Fraction(-7), Fraction(3), Fraction(1, 2)],
        [0, 1, 3],
        [[0, 1, 0], [0, 0, 4], [0, 0, 0]],
        [0, 4, 2],
    )
    verify_exact_length_padding_remark(X3, [[0, 1, 0], [0, 0, 4], [0, 0, 0]], w4_cramer, f4, target_s=4)

    # 5. n=3, s=5: multi-scale gaps up to 10^8 compressed to degree 3641
    verify_end_to_end_reduction_case(
        "case5_n3_s5", 3, 2,
        [[0, 500, 10000, 10 ** 6, 10 ** 8],
         [10 ** 7, 0, 10 ** 5, 300, 10 ** 7 + 2],
         [200, 10 ** 6, 0, 10 ** 8, 10 ** 4]],
        [Fraction(1), Fraction(-2), Fraction(3), Fraction(-4), Fraction(5)],
        [0, 1, 2, 3, 4],
        [[0, 27, 63, 333, 2642], [934, 0, 171, 18, 936], [9, 333, 0, 2642, 63]],
        [0, 1, 2, 4, 7],
    )

    # 6. n=4, s=4: multi-scale gaps up to 10^9 compressed to degree 4190 (all 1820 minors!)
    verify_end_to_end_reduction_case(
        "case6_n4_s4", 4, 2,
        [[0, 1000, 10 ** 6, 10 ** 9],
         [10 ** 4, 0, 10 ** 7, 500],
         [10 ** 8, 10 ** 5, 0, 10 ** 3],
         [10 ** 2, 10 ** 8 + 1, 10 ** 4, 0]],
        [Fraction(101, 100), Fraction(-1, 1), Fraction(201, 200), Fraction(-1, 1)],
        [0, 1, 2, 3],
        [[0, 23, 364, 4155], [70, 0, 717, 12], [1433, 196, 0, 23], [6, 1434, 70, 0]],
        [0, 2, 5, 13],
    )

    # 7. Corollary 3: integer-ratio domain {1, 3}^3 (m=3, c_3=3) AND negative same-sign domain {-1, -2}^3
    verify_end_to_end_reduction_case(
        "case7_base3_n3_s4", 3, 3,
        [[0, 10 ** 3, 10 ** 6, 10 ** 9],
         [10 ** 5, 0, 10 ** 8, 10 ** 2],
         [10 ** 7, 10 ** 4, 0, 10 ** 9 + 1]],
        [Fraction(3, 1), Fraction(-5, 1), Fraction(7, 2), Fraction(-2, 1)],
        [0, 1, 2, 3],
        [[0, 7, 54, 404], [29, 0, 206, 4], [109, 15, 0, 405]],
        [0, 2, 3, 6],
        domain_a=1,
    )
    verify_end_to_end_reduction_case(
        "case8_neg_domain_m1_m2_n3_s4", 3, 2,
        [[0, 10 ** 3, 10 ** 6, 10 ** 9],
         [10 ** 5, 0, 10 ** 8, 10 ** 2],
         [10 ** 7, 10 ** 4, 0, 10 ** 9 + 1]],
        [Fraction(3, 1), Fraction(-5, 1), Fraction(7, 2), Fraction(2, 1)],
        [0, 1, 2, 3],
        [[0, 11, 84, 628], [45, 0, 320, 6], [169, 23, 0, 629]],
        [0, 2, 3, 6],
        domain_a=-1,
    )

    print("PASS")


if __name__ == "__main__":
    main()
