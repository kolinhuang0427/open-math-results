"""Exact-arithmetic (zero-float, zero-division-operator) verification for
targets/ambainis-1507.01988-laqfa-emptiness/ (arXiv:1507.01988v2, L880):
Effective dyadic-rational LaQFA simulation of any rational 1PFA preserving
f_M(w) - 1/2 = beta * alpha^(|w|+1) * (f_P(w) - lambda) for all w in Sigma^*.
"""

from fractions import Fraction
from math import gcd

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)


def pow_exact(base, exp):
    res = ONE if isinstance(base, Fraction) else 1
    for _ in range(exp):
        res = res * base
    return res


def lcm(a, b):
    g = gcd(a, b)
    # exact integer quotient without // or /
    return a * int(Fraction(b, g))


def inv_int(m):
    assert m > 0
    return Fraction(1, m)


def mat_mul(A, B):
    n = len(A)
    return [
        [sum((A[i][r] * B[r][j] for r in range(n)), ZERO) for j in range(n)]
        for i in range(n)
    ]


def mat_vec(A, v):
    return [sum((a * x for a, x in zip(row, v)), ZERO) for row in A]


def mat_transpose(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def identity(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def iota(B):
    """Block embedding R^{s x s} -> R^{(s+2) x (s+2)} with zero row/col sums."""
    s = len(B)
    n = s + 2
    M = [[ZERO for _ in range(n)] for _ in range(n)]
    col_sums = [ZERO for _ in range(s)]
    total = ZERO
    for i in range(s):
        row_sum = ZERO
        for j in range(s):
            val = B[i][j]
            M[i][j] = val
            row_sum += val
            col_sums[j] += val
            total += val
        M[i][s + 1] = -row_sum
    for j in range(s):
        M[s][j] = -col_sums[j]
    M[s][s + 1] = total
    return M


def find_perfect_matching(mat):
    """Exact augmenting-path bipartite matching on nonzero entries of n x n matrix."""
    n = len(mat)
    match_col_to_row = [-1] * n

    def dfs(r, seen):
        for c in range(n):
            if mat[r][c] > 0 and not seen[c]:
                seen[c] = True
                if match_col_to_row[c] == -1 or dfs(match_col_to_row[c], seen):
                    match_col_to_row[c] = r
                    return True
        return False

    for r in range(n):
        seen = [False] * n
        ok = dfs(r, seen)
        assert ok, "Hall condition failed on doubly stochastic matrix"
    # Invert to row -> col permutation
    perm = [-1] * n
    for c, r in enumerate(match_col_to_row):
        perm[r] = c
    assert sorted(perm) == list(range(n))
    return perm


def birkhoff_von_neumann_int(int_mat):
    """Decompose n x n nonnegative integer matrix with all row/col sums = M
    into list of (weight, perm) where perm[col] = row (so P_{perm[c], c} = 1)
    and sum weights == M.
    """
    n = len(int_mat)
    row_sums = [sum(row) for row in int_mat]
    col_sums = [sum(int_mat[r][c] for r in range(n)) for c in range(n)]
    M = row_sums[0]
    assert all(s == M for s in row_sums)
    assert all(s == M for s in col_sums)
    rem = [row[:] for row in int_mat]
    terms = []
    total_w = 0
    while total_w < M:
        # find_perfect_matching returns row -> col; invert to col -> row
        r_to_c = find_perfect_matching(rem)
        w = min(rem[r][r_to_c[r]] for r in range(n))
        assert w > 0
        c_to_r = [-1] * n
        for r in range(n):
            c = r_to_c[r]
            rem[r][c] -= w
            c_to_r[c] = r
        terms.append((w, c_to_r))
        total_w += w
    assert total_w == M
    assert all(rem[r][c] == 0 for r in range(n) for c in range(n))
    return terms


def hadamard_4():
    return [
        [HALF, HALF, HALF, HALF],
        [HALF, -HALF, HALF, -HALF],
        [HALF, HALF, -HALF, -HALF],
        [HALF, -HALF, -HALF, HALF],
    ]


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[ZERO for _ in range(ca * cb)] for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            a = A[i][j]
            if a == ZERO:
                continue
            for p in range(rb):
                for q in range(cb):
                    out[i * rb + p][j * cb + q] = a * B[p][q]
    return out


def hadamard_pow4(R):
    H = [[ONE]]
    H4 = hadamard_4()
    for _ in range(R):
        H = kron(H, H4)
    return H


def compile_1pfa_to_laqfa(A_dict, q_accept, lam):
    """Exact rational LaQFA compiler (with endmarkers c, $).
    Returns dict with q, n, R, M, alpha, beta, D_mats, perm_terms, Q_a_half, Q_a_invn.
    """
    syms = list(A_dict.keys())
    k = len(A_dict[syms[0]])
    for sym in syms:
        mat = A_dict[sym]
        assert len(mat) == k
        for c in range(k):
            assert all(mat[r][c] >= ZERO for r in range(k))
            assert sum((mat[r][c] for r in range(k)), ZERO) == ONE

    q = 1
    while pow_exact(4, q) < k + 2:
        q += 1
    n = pow_exact(4, q)
    s = n - 2
    assert s >= k and n >= 4

    L = 1
    for sym in syms:
        for r in range(k):
            for c in range(k):
                L = lcm(L, A_dict[sym][r][c].denominator)

    def pad(mat):
        P = [[ZERO for _ in range(s)] for _ in range(s)]
        for r in range(k):
            for c in range(k):
                P[r][c] = mat[r][c]
        return P

    iota_mats = {sym: iota(pad(A_dict[sym])) for sym in syms}

    t = q
    while pow_exact(4, t) < n * k * L:
        t += 1
    alpha = Fraction(L, pow_exact(4, t))

    chi = [ONE if i in q_accept else ZERO for i in range(k)]
    v = [chi[i] - lam for i in range(k)]
    c_val = sum(v, ZERO)
    v_hat = [v[i] if i < k else ZERO for i in range(n)]
    v_hat = [x - c_val * inv_int(n) for x in v_hat]
    assert sum(v_hat, ZERO) == ZERO

    b_lam = lam.denominator
    e0_minus_e1 = [ONE if i == 0 else (-ONE if i == 1 else ZERO) for i in range(n)]
    row_vec = [sum((v_hat[r] * iota_mats["$"][r][c] for r in range(n)), ZERO) for c in range(n)]
    Z_end = [[e0_minus_e1[r] * row_vec[c] for c in range(n)] for r in range(n)]
    # Check Z_end has zero row/col sums
    for r in range(n):
        assert sum(Z_end[r], ZERO) == ZERO
    for c in range(n):
        assert sum((Z_end[r][c] for r in range(n)), ZERO) == ZERO

    scale_end = n * b_lam * L
    int_Z_end = []
    max_abs = 0
    for r in range(n):
        row = []
        for c in range(n):
            val = Z_end[r][c] * scale_end
            assert val.denominator == 1
            iv = val.numerator
            row.append(iv)
            if abs(iv) > max_abs:
                max_abs = abs(iv)
        int_Z_end.append(row)

    t_end = q
    while pow_exact(4, t_end) < n * max_abs:
        t_end += 1
    beta = Fraction(scale_end, pow_exact(4, t_end))

    R = max(t, t_end)
    M = pow_exact(4, R)

    D_mats = {}
    perm_terms = {}
    for sym in syms:
        if sym == "$":
            D = [[inv_int(n) + beta * Z_end[r][c] for c in range(n)] for r in range(n)]
        else:
            D = [[inv_int(n) + alpha * iota_mats[sym][r][c] for c in range(n)] for r in range(n)]
        int_D = []
        for r in range(n):
            row = []
            for c in range(n):
                val = D[r][c] * M
                assert val.denominator == 1 and val.numerator >= 0
                row.append(val.numerator)
            int_D.append(row)
        D_mats[sym] = D
        perm_terms[sym] = birkhoff_von_neumann_int(int_D)

    n_half = 2 * pow_exact(4, q - 1)
    assert 2 * n_half == n and n_half >= 2
    Q_a_half = {0} | set(range(2, n_half + 1))
    assert len(Q_a_half) == n_half and 0 in Q_a_half and 1 not in Q_a_half
    Q_a_invn = {0}

    return {
        "q": q,
        "n": n,
        "R": R,
        "M": M,
        "alpha": alpha,
        "beta": beta,
        "D_mats": D_mats,
        "perm_terms": perm_terms,
        "Q_a_half": Q_a_half,
        "Q_a_invn": Q_a_invn,
    }


def simulate_laqfa_exact_diagonal(compiled, word):
    """Exact simulation of the (n * M)-state rational LaQFA on diagonal density matrix
    represented by grouped weights over (i, j) where j in {0..M-1} is grouped into
    the Birkhoff-von Neumann multiplicities (exact identity with full M-state H_M!).
    """
    n = compiled["n"]
    M = compiled["M"]
    invM = inv_int(M)
    # State is a dict mapping (i, j) -> probability, or equivalently exact array over i
    # after applying U_1 = I_n x H_M (since sum_u |H_M[j, u]|^2 = M * (1/M) = 1 and each |H_M[j,u]|^2 = 1/M).
    # Initial state |0, 0><0, 0|
    marg = [ONE if i == 0 else ZERO for i in range(n)]
    for sym in ["c"] + list(word) + ["$"]:
        # Step 1: (U_1, M_std): each (i, j) gets marg[i] / M
        # Step 2: (U_{sym, 2}, M_std): each block of w_r copies of perm c_to_r maps (i, j) -> (c_to_r[i], j)
        new_marg = [ZERO for _ in range(n)]
        for w_r, c_to_r in compiled["perm_terms"][sym]:
            prob_block = Fraction(w_r, M)
            for i in range(n):
                new_marg[c_to_r[i]] += prob_block * marg[i]
        marg = new_marg
        assert sum(marg, ZERO) == ONE
    f_half = sum((marg[i] for i in compiled["Q_a_half"]), ZERO)
    f_invn = sum((marg[i] for i in compiled["Q_a_invn"]), ZERO)
    return f_half, f_invn


def simulate_1pfa(A_dict, q_accept, word):
    k = len(A_dict["c"])
    vec = [ONE if i == 0 else ZERO for i in range(k)]
    for sym in ["c"] + list(word) + ["$"]:
        vec = mat_vec(A_dict[sym], vec)
    return sum((vec[i] for i in q_accept), ZERO)


def test_1_iota_and_hadamard():
    # Verify H_4 in O_4(Z[1/2]) and |H_4[j, u]|^2 = 1/4 for all j, u
    H4 = hadamard_4()
    assert mat_mul(mat_transpose(H4), H4) == identity(4)
    for r in range(4):
        for c in range(4):
            assert H4[r][c] * H4[r][c] == Fraction(1, 4)
            assert H4[r][c].denominator == 2
    # Also verify full H_16 = H_4 kron H_4
    H16 = hadamard_pow4(2)
    assert mat_mul(mat_transpose(H16), H16) == identity(16)
    for r in range(16):
        for c in range(16):
            assert H16[r][c] * H16[r][c] == Fraction(1, 16)
    # Verify iota identities on arbitrary 3x3 rational matrices
    B1 = [
        [Fraction(1, 3), Fraction(2, 5), Fraction(-1, 7)],
        [Fraction(4, 3), ZERO, Fraction(2, 3)],
        [Fraction(-1, 2), Fraction(3, 4), Fraction(1, 1)],
    ]
    B2 = [
        [Fraction(2, 3), Fraction(-1, 5), Fraction(3, 7)],
        [Fraction(1, 2), Fraction(1, 2), ZERO],
        [ZERO, Fraction(1, 3), Fraction(4, 5)],
    ]
    IB1, IB2 = iota(B1), iota(B2)
    assert mat_mul(IB1, IB2) == iota(mat_mul(B1, B2))
    J5 = [[ONE for _ in range(5)] for _ in range(5)]
    Z5 = [[ZERO for _ in range(5)] for _ in range(5)]
    assert mat_mul(IB1, J5) == Z5
    assert mat_mul(J5, IB1) == Z5
    print("TEST 1 PASS: H_4, H_4^(x2) orthogonal with flat squares; iota multiplicative & kills J")


def test_2_full_explicit_unitaries_and_simulation():
    # Concrete k=2 1PFA with odd denominator 3 and non-dyadic cutpoint lambda = 1/3
    A_dict = {
        "c": [[Fraction(2, 3), Fraction(1, 3)], [Fraction(1, 3), Fraction(2, 3)]],
        "a": [[Fraction(2, 3), ZERO], [Fraction(1, 3), ONE]],
        "b": [[ONE, Fraction(1, 3)], [ZERO, Fraction(2, 3)]],
        "$": [[Fraction(2, 3), ZERO], [Fraction(1, 3), ONE]],
    }
    q_accept = {0}
    lam = Fraction(1, 3)
    comp = compile_1pfa_to_laqfa(A_dict, q_accept, lam)
    n, M, R = comp["n"], comp["M"], comp["R"]
    alpha, beta = comp["alpha"], comp["beta"]

    # Check exact Birkhoff-von Neumann matrix reconstruction for every symbol
    for sym, terms in comp["perm_terms"].items():
        recon = [[ZERO for _ in range(n)] for _ in range(n)]
        for w_r, c_to_r in terms:
            prob = Fraction(w_r, M)
            for c in range(n):
                recon[c_to_r[c]][c] += prob
        assert recon == comp["D_mats"][sym]
        # Verify U_{sym,2} is a bijection on {0..n-1} x {0..M-1}
        assert sum(w_r for w_r, _ in terms) == M
        for _, c_to_r in terms:
            assert sorted(c_to_r) == list(range(n))

    # Full density-matrix simulation on all words of length <= 3
    saw_gt = saw_lt = False
    for length in range(4):
        for mask in range(pow_exact(2, length)):
            w = "".join("a" if (mask >> i) & 1 == 0 else "b" for i in range(length))
            fp = simulate_1pfa(A_dict, q_accept, w)
            f_half, f_invn = simulate_laqfa_exact_diagonal(comp, w)
            factor = beta * pow_exact(alpha, length + 1)
            assert f_half == HALF + factor * (fp - lam), f"mismatch on {w!r}"
            assert f_invn == inv_int(n) + factor * (fp - lam), f"mismatch invn on {w!r}"
            assert (f_half > HALF) == (fp > lam)
            assert (f_half < HALF) == (fp < lam)
            assert (f_half == HALF) == (fp == lam)
            if fp > lam:
                saw_gt = True
            if fp < lam:
                saw_lt = True
    assert saw_gt and saw_lt
    print(f"TEST 2 PASS: k=2, L=3, lam=1/3 -> n={n}, R={R}, M={M}, 15 words exact match (both 1/2 and 1/{n})")


def test_3_exact_equality_and_coprime_odd_denoms():
    # Test exact equality case f_P(w) == lambda AND >, <, plus odd denom 5 & 3!
    A_dict = {
        "c": [[ONE, ZERO], [ZERO, ONE]],
        "a": [[Fraction(2, 3), Fraction(2, 3)], [Fraction(1, 3), Fraction(1, 3)]],
        "b": [[ZERO, ZERO], [ONE, ONE]],
        "$": [[ONE, ZERO], [ZERO, ONE]],
    }
    q_accept = {0}
    lam = Fraction(2, 3)
    comp = compile_1pfa_to_laqfa(A_dict, q_accept, lam)
    for w, expected_rel in [("", 1), ("a", 0), ("b", -1), ("ba", 0), ("ab", -1)]:
        fp = simulate_1pfa(A_dict, q_accept, w)
        f_half, _ = simulate_laqfa_exact_diagonal(comp, w)
        factor = comp["beta"] * pow_exact(comp["alpha"], len(w) + 1)
        assert f_half == HALF + factor * (fp - lam)
        if expected_rel == 1:
            assert fp > lam and f_half > HALF
        elif expected_rel == 0:
            assert fp == lam and f_half == HALF
        else:
            assert fp < lam and f_half < HALF

    # Also test k=3 with denominators 3 and 5 (L=15, lam=2/5) -> matrix identity only (fast even if M huge)
    A3 = {
        "c": [[Fraction(1, 3), Fraction(2, 5), ZERO], [Fraction(2, 3), Fraction(1, 5), HALF], [ZERO, Fraction(2, 5), HALF]],
        "a": [[Fraction(1, 5), ZERO, Fraction(1, 3)], [Fraction(2, 5), ONE, Fraction(1, 3)], [Fraction(2, 5), ZERO, Fraction(1, 3)]],
        "$": [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]],
    }
    comp3 = compile_1pfa_to_laqfa(A3, {0, 2}, Fraction(2, 5))
    n3 = comp3["n"]
    for w in ["", "a", "aa", "aaa"]:
        vec = [ONE if i == 0 else ZERO for i in range(n3)]
        for sym in ["c"] + list(w) + ["$"]:
            vec = mat_vec(comp3["D_mats"][sym], vec)
        fp = simulate_1pfa(A3, {0, 2}, w)
        f_half = sum((vec[i] for i in comp3["Q_a_half"]), ZERO)
        assert f_half == HALF + comp3["beta"] * pow_exact(comp3["alpha"], len(w) + 1) * (fp - Fraction(2, 5))
    print(f"TEST 3 PASS: exact >, =, < sign preservation and k=3, L=15, lam=2/5 (n={n3}, M={comp3['M']}) exact match")


def test_4_no_left_endmarker_remark():
    # k=2, no left endmarker c: need n = 4^q >= k + 3 = 5 -> n = 16, s = 14
    k = 2
    n = 16
    s = 14
    A_a = [[Fraction(1, 3), Fraction(2, 3)], [Fraction(2, 3), Fraction(1, 3)]]
    A_end = [[Fraction(4, 5), Fraction(1, 5)], [Fraction(1, 5), Fraction(4, 5)]]
    lam = Fraction(1, 2)
    v = [ONE - lam, ZERO - lam]
    # Put -sum(v) in slot k = 2 (< s = 14), zeros in slots 3..15 (incl. s=14, s+1=15)
    v_hat = [v[0], v[1], -(v[0] + v[1])] + [ZERO] * (n - 3)
    assert sum(v_hat, ZERO) == ZERO

    def pad(mat):
        P = [[ZERO for _ in range(s)] for _ in range(s)]
        for r in range(k):
            for c in range(k):
                P[r][c] = mat[r][c]
        return P

    IA = iota(pad(A_a))
    IE = iota(pad(A_end))
    # Verify v_hat^T * iota(A'_end) * e_0 == v^T * A_end * e_0 even for empty word w = ""
    e0 = [ONE if i == 0 else ZERO for i in range(n)]
    lhs = sum((v_hat[i] * mat_vec(IE, e0)[i] for i in range(n)), ZERO)
    rhs = sum((v[i] * mat_vec(A_end, [ONE, ZERO])[i] for i in range(k)), ZERO)
    assert lhs == rhs
    # And for w = "aa"
    M_prod = mat_mul(IE, mat_mul(IA, IA))
    lhs2 = sum((v_hat[i] * mat_vec(M_prod, e0)[i] for i in range(n)), ZERO)
    rhs2 = sum((v[i] * mat_vec(mat_mul(A_end, mat_mul(A_a, A_a)), [ONE, ZERO])[i] for i in range(k)), ZERO)
    assert lhs2 == rhs2
    print("TEST 4 PASS: no-left-endmarker slot-k embedding exact for w='' and w='aa'")


def test_5_tiny_explicit_full_tensor_check():
    # Direct 16x16 density-matrix verification for n=4, R=1, M=4 (U_1 = I_4 kron H_4)
    # proving the marginal lemma on an arbitrary NON-product diagonal density matrix rho!
    n, M = 4, 4
    dim = n * M
    U1 = kron(identity(n), hadamard_4())
    assert mat_mul(mat_transpose(U1), U1) == identity(dim)
    # Build arbitrary 4 permutations on {0,1,2,3}
    perms = [
        [0, 1, 2, 3],
        [1, 2, 3, 0],
        [3, 0, 1, 2],
        [2, 1, 0, 3],
    ]
    U2 = [[ZERO for _ in range(dim)] for _ in range(dim)]
    for j in range(M):
        for i in range(n):
            U2[perms[j][i] * M + j][i * M + j] = ONE
    assert mat_mul(mat_transpose(U2), U2) == identity(dim)
    # Arbitrary NON-product diagonal density matrix rho (16 positive fractions summing to 1)
    weights = [Fraction(r + 1, 136) for r in range(dim)]
    assert sum(weights, ZERO) == ONE
    marg_in = [sum((weights[i * M + j] for j in range(M)), ZERO) for i in range(n)]
    # Full Kraus evolution under (U_1, M_std, U_2, M_std): rho'[a] = sum_b U[a,b]^2 * rho[b]
    after1 = [sum((U1[a][b] * U1[a][b] * weights[b] for b in range(dim)), ZERO) for a in range(dim)]
    after2 = [sum((U2[a][b] * U2[a][b] * after1[b] for b in range(dim)), ZERO) for a in range(dim)]
    marg_out = [sum((after2[i * M + j] for j in range(M)), ZERO) for i in range(n)]
    # Compare with D * marg_in where D = (1/4) sum_j P_j
    D = [[ZERO for _ in range(n)] for _ in range(n)]
    for j in range(M):
        for i in range(n):
            D[perms[j][i]][i] += Fraction(1, M)
    assert marg_out == mat_vec(D, marg_in)
    print("TEST 5 PASS: explicit 16x16 U_1, U_2 orthogonality & non-product diagonal rho marginal identity")


def main():
    test_1_iota_and_hadamard()
    test_2_full_explicit_unitaries_and_simulation()
    test_3_exact_equality_and_coprime_odd_denoms()
    test_4_no_left_endmarker_remark()
    test_5_tiny_explicit_full_tensor_check()
    print("PASS")


if __name__ == "__main__":
    main()
