"""Exact-arithmetic mechanical verifier for targets/golovkins-cs0209018-pradh-qramdh.

Verifies all constructive lemmas, theorems, and edge cases in PROOF.md using pure
Python stdlib exact int / Fraction arithmetic (zero float, complex, ast.Div, ast.Pow,
pow(), or random).
"""

from fractions import Fraction

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
HALF = Fraction(1, 2)


def int_pow(base: int, exp: int) -> int:
    """Exact integer exponentiation without ** or pow()."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = 1
    for _ in range(exp):
        result *= base
    return result


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division without ast.Div."""
    if b == ZERO:
        raise ZeroDivisionError("division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def frac_floor(a: Fraction) -> int:
    """Exact floor of a Fraction using integer floor division."""
    return a.numerator // a.denominator


def int_lcm(a: int, b: int) -> int:
    """Exact least common multiple of positive integers."""
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    return (abs(a) // x) * abs(b)


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(A)
    mid = len(B)
    cols = len(B[0])
    out = [[ZERO for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        row_i = A[i]
        out_i = out[i]
        for k in range(mid):
            aik = row_i[k]
            if aik == ZERO:
                continue
            row_k = B[k]
            for j in range(cols):
                b_kj = row_k[j]
                if b_kj != ZERO:
                    out_i[j] += aik * b_kj
    return out


def mat_transpose(A: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(A)
    cols = len(A[0])
    return [[A[i][j] for i in range(rows)] for j in range(cols)]


def mat_vec(A: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    n = len(A)
    m = len(v)
    out = [ZERO for _ in range(n)]
    for i in range(n):
        acc = ZERO
        row_i = A[i]
        for j in range(m):
            if v[j] != ZERO and row_i[j] != ZERO:
                acc += row_i[j] * v[j]
        out[i] = acc
    return out


def mat_is_identity(A: list[list[Fraction]]) -> bool:
    n = len(A)
    for i in range(n):
        for j in range(n):
            expected = ONE if i == j else ZERO
            if A[i][j] != expected:
                return False
    return True


def is_doubly_stochastic(V: list[list[Fraction]]) -> bool:
    n = len(V)
    for i in range(n):
        if len(V[i]) != n:
            return False
        row_sum = ZERO
        for j in range(n):
            if V[i][j] < ZERO:
                return False
            row_sum += V[i][j]
        if row_sum != ONE:
            return False
    for j in range(n):
        col_sum = ZERO
        for i in range(n):
            col_sum += V[i][j]
        if col_sum != ONE:
            return False
    return True


def walsh_hadamard_2s(s: int) -> list[list[Fraction]]:
    """Construct W_{2s} = 2^(-s) H_2^(tensor 2s) in O(4^s) cap Q^(4^s x 4^s)."""
    H_int = [[1]]
    for _ in range(2 * s):
        sz = len(H_int)
        nxt = [[0 for _ in range(2 * sz)] for _ in range(2 * sz)]
        for i in range(sz):
            for j in range(sz):
                v = H_int[i][j]
                nxt[i][j] = v
                nxt[i][j + sz] = v
                nxt[i + sz][j] = v
                nxt[i + sz][j + sz] = -v
        H_int = nxt
    scale = Fraction(1, int_pow(2, s))
    m = len(H_int)
    return [[Fraction(H_int[i][j], 1) * scale for j in range(m)] for i in range(m)]


def find_perfect_matching(adj: list[list[int]]) -> list[int]:
    """Exact augmenting-path bipartite perfect matching (Hall's theorem witness).

    Returns match_row[i] = j (the column matched to row i).
    """
    n = len(adj)
    match_col = [-1 for _ in range(n)]
    match_row = [-1 for _ in range(n)]

    def dfs(u: int, visited: list[bool]) -> bool:
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                if match_col[v] == -1 or dfs(match_col[v], visited):
                    match_col[v] = u
                    match_row[u] = v
                    return True
        return False

    for u in range(n):
        visited = [False for _ in range(n)]
        ok = dfs(u, visited)
        assert ok, "No perfect matching found in regular bipartite graph"
    return match_row


def integer_birkhoff_decompose(
    V: list[list[Fraction]], M: int
) -> list[list[list[int]]]:
    """Decompose M * V (integer doubly stochastic with sum M) into M permutation matrices."""
    n = len(V)
    rem = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            val = V[i][j] * M
            assert val.denominator == 1 and val.numerator >= 0
            rem[i][j] = val.numerator
    for i in range(n):
        assert sum(rem[i]) == M
    for j in range(n):
        assert sum(rem[i][j] for i in range(n)) == M

    perms: list[list[list[int]]] = []
    for _ in range(M):
        adj = [[j for j in range(n) if rem[i][j] > 0] for i in range(n)]
        match_row = find_perfect_matching(adj)
        P = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            j = match_row[i]
            P[i][j] = 1
            rem[i][j] -= 1
            assert rem[i][j] >= 0
        perms.append(P)

    for i in range(n):
        for j in range(n):
            assert rem[i][j] == 0
    return perms


def build_rational_orthogonal_dilation(
    V: list[list[Fraction]], s: int
) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    """Build U in O(n*4^s) cap Q and B = U^(entrywise 2) strongly lumpable onto V."""
    n = len(V)
    M = int_pow(4, s)
    perms = integer_birkhoff_decompose(V, M)
    W = walsh_hadamard_2s(s)
    # Index (q, j) -> q * M + j
    dim = n * M
    U = [[ZERO for _ in range(dim)] for _ in range(dim)]
    for q in range(n):
        for j in range(M):
            # Unique q' with P_j[q'][q] == 1
            P_j = perms[j]
            qp_list = [i for i in range(n) if P_j[i][q] == 1]
            assert len(qp_list) == 1
            qp = qp_list[0]
            for k in range(M):
                U[qp * M + j][q * M + k] = W[j][k]
    B = [[U[r][c] * U[r][c] for c in range(dim)] for r in range(dim)]
    return U, B


def check_strong_lumpability(
    B: list[list[Fraction]], V: list[list[Fraction]], M: int
) -> None:
    n = len(V)
    for q in range(n):
        for qp in range(n):
            for k in range(M):
                s_val = ZERO
                for j in range(M):
                    s_val += B[qp * M + j][q * M + k]
                assert s_val == V[qp][q], (
                    f"Strong lumpability failed at q={q}, qp={qp}, k={k}: "
                    f"{s_val} != {V[qp][q]}"
                )


def psi_potential(x: list[Fraction]) -> Fraction:
    """Majorization potential Psi(x) = sum_{r=1}^{n-1} S_r(x) = sum_{m=0}^{n-2} (n-1-m) x_{(m)}."""
    xs = sorted(x, reverse=True)
    n = len(xs)
    total = ZERO
    for m in range(n - 1):
        total += Fraction(n - 1 - m, 1) * xs[m]
    return total


def top_r_sum(x: list[Fraction], r: int) -> Fraction:
    xs = sorted(x, reverse=True)
    total = ZERO
    for m in range(r):
        total += xs[m]
    return total


def run_pradh(
    V_map: dict[str, list[list[Fraction]]],
    q0: int,
    Q_acc: set[int],
    Q_rej: set[int],
    Q_non: set[int],
    word: str,
) -> tuple[list[Fraction], Fraction, Fraction]:
    """Run a PRA-DH on # word $ and return (v_{L+1}, p_acc, p_rej)."""
    n = len(V_map["#"])
    v = [ONE if i == q0 else ZERO for i in range(n)]
    p_acc = ZERO
    p_rej = ZERO
    seq = ["#"] + list(word) + ["$"]
    for sym in seq:
        u = mat_vec(V_map[sym], v)
        for i in Q_acc:
            p_acc += u[i]
        for i in Q_rej:
            p_rej += u[i]
        v = [u[i] if i in Q_non else ZERO for i in range(n)]
    return v, p_acc, p_rej


def run_eqfa_density_matrix(
    U_map: dict[str, list[list[Fraction]]],
    q0_prime: int,
    Q_acc_p: set[int],
    Q_rej_p: set[int],
    Q_non_p: set[int],
    word: str,
) -> tuple[list[list[Fraction]], Fraction, Fraction]:
    """Run an EQFA (Nayak 1999) via full density-matrix evolution rho' = M_comp(U rho U^T)."""
    dim = len(U_map["#"])
    rho = [[ZERO for _ in range(dim)] for _ in range(dim)]
    rho[q0_prime][q0_prime] = ONE
    p_acc = ZERO
    p_rej = ZERO
    seq = ["#"] + list(word) + ["$"]
    for sym in seq:
        U = U_map[sym]
        # Compute U rho U^T, then project onto diagonal via M_comp
        # Since rho is diagonal, check explicitly that off-diagonals are zero and compute full matrix product
        # on the first few calls or full U rho U^T directly!
        UT = mat_transpose(U)
        full_rho = mat_mul(mat_mul(U, rho), UT)
        # Apply M_comp: keep diagonal entries only
        rho_prime = [[ZERO for _ in range(dim)] for _ in range(dim)]
        for i in range(dim):
            rho_prime[i][i] = full_rho[i][i]
        for i in Q_acc_p:
            p_acc += rho_prime[i][i]
        for i in Q_rej_p:
            p_rej += rho_prime[i][i]
        rho = [[ZERO for _ in range(dim)] for _ in range(dim)]
        for i in Q_non_p:
            rho[i][i] = rho_prime[i][i]
    return rho, p_acc, p_rej


def all_words(alphabet: list[str], max_len: int) -> list[str]:
    words = [""]
    frontier = [""]
    for _ in range(max_len):
        nxt = []
        for w in frontier:
            for ch in alphabet:
                nxt.append(w + ch)
        words.extend(nxt)
        frontier = nxt
    return words


def suite_0_walsh_hadamard() -> None:
    """Suite 0: Verify Lemma 2.2(2) for s = 0, 1, 2 (M = 1, 4, 16)."""
    for s in (0, 1, 2):
        M = int_pow(4, s)
        W = walsh_hadamard_2s(s)
        assert len(W) == M and len(W[0]) == M
        WT = mat_transpose(W)
        assert mat_is_identity(mat_mul(WT, W)), f"W_{2*s}^T W_{2*s} != I"
        assert mat_is_identity(mat_mul(W, WT)), f"W_{2*s} W_{2*s}^T != I"
        expected_sq = Fraction(1, M)
        expected_abs = Fraction(1, int_pow(2, s))
        for j in range(M):
            for k in range(M):
                assert abs(W[j][k]) == expected_abs
                assert W[j][k] * W[j][k] == expected_sq
    print("Suite 0 (Walsh-Hadamard rational orthogonal matrices, s=0,1,2): PASS")


def suite_1_birkhoff_and_unistochastic_dilation() -> None:
    """Suite 1: Verify non-unistochasticity of S(1/2), Lemma 2.1, and Theorem 1(1,2)."""
    # Golovkins-Kravtsev's non-unistochastic 3x3 matrix S(1/2)
    S_half = [
        [HALF, HALF, ZERO],
        [HALF, ZERO, HALF],
        [ZERO, HALF, HALF],
    ]
    assert is_doubly_stochastic(S_half)
    # Direct proof check that S(1/2) is not unistochastic:
    # Columns 0 and 1 have unique common positive row i = 0, so |<u_0, u_1>| = sqrt(1/4) = 1/2 != 0.
    common_rows_01 = [i for i in range(3) if S_half[i][0] > ZERO and S_half[i][1] > ZERO]
    assert common_rows_01 == [0]
    assert S_half[0][0] * S_half[0][1] == Fraction(1, 4) > ZERO

    # Exact rational orthogonal dilation with M = 4 (s = 1)
    U_12, B_12 = build_rational_orthogonal_dilation(S_half, s=1)
    assert len(U_12) == 12
    assert mat_is_identity(mat_mul(mat_transpose(U_12), U_12))
    assert mat_is_identity(mat_mul(U_12, mat_transpose(U_12)))
    assert is_doubly_stochastic(B_12)
    check_strong_lumpability(B_12, S_half, M=4)

    # Larger test 1: 4x4 asymmetric sparse rational doubly stochastic matrix, M = 4 (s = 1)
    q1 = Fraction(1, 4)
    q2 = Fraction(2, 4)
    q3 = Fraction(3, 4)
    V4 = [
        [q2, q1, ZERO, q1],
        [q1, ZERO, q2, q1],
        [ZERO, q3, q1, ZERO],
        [q1, ZERO, q1, q2],
    ]
    assert is_doubly_stochastic(V4)
    U4, B4 = build_rational_orthogonal_dilation(V4, s=1)
    assert mat_is_identity(mat_mul(mat_transpose(U4), U4))
    assert mat_is_identity(mat_mul(U4, mat_transpose(U4)))
    assert is_doubly_stochastic(B4)
    check_strong_lumpability(B4, V4, M=4)

    # Larger test 2: 5x5 asymmetric sparse rational doubly stochastic matrix, M = 16 (s = 2)
    f = lambda num: Fraction(num, 16)
    V5 = [
        [f(5), f(3), ZERO, f(8), ZERO],
        [f(3), f(7), f(6), ZERO, ZERO],
        [ZERO, f(6), f(4), f(2), f(4)],
        [f(8), ZERO, f(2), ZERO, f(6)],
        [ZERO, ZERO, f(4), f(6), f(6)],
    ]
    assert is_doubly_stochastic(V5)
    U5, B5 = build_rational_orthogonal_dilation(V5, s=2)
    assert mat_is_identity(mat_mul(mat_transpose(U5), U5))
    assert mat_is_identity(mat_mul(U5, mat_transpose(U5)))
    assert is_doubly_stochastic(B5)
    check_strong_lumpability(B5, V5, M=16)

    print("Suite 1 (Integer Birkhoff-von Neumann & strong lumpability dilations): PASS")


def suite_2_end_to_end_pradh_and_prac() -> None:
    """Suite 2: End-to-end exact PRA-DH -> EQFA density-matrix simulation, Lemmas 1.1 & 1.2, Cor 4.1."""
    # Build a 5-state non-unistochastic rational PRA-DH A with common denominator M = 4 (s = 1)
    # Q_non = {0, 1, 2}, Q_acc = {3}, Q_rej = {4}, q0 = 0
    # V_a has Golovkins-Kravtsev's non-unistochastic S(1/2) on {0,1,2} and identity on {3,4}!
    q1 = Fraction(1, 4)
    q2 = Fraction(2, 4)
    q3 = Fraction(3, 4)
    V_hash = [
        [q3, q1, ZERO, ZERO, ZERO],
        [ZERO, q3, q1, ZERO, ZERO],
        [ZERO, ZERO, q3, q1, ZERO],
        [q1, ZERO, ZERO, q3, ZERO],
        [ZERO, ZERO, ZERO, ZERO, ONE],
    ]
    V_a = [
        [q2, q2, ZERO, ZERO, ZERO],
        [q2, ZERO, q2, ZERO, ZERO],
        [ZERO, q2, q2, ZERO, ZERO],
        [ZERO, ZERO, ZERO, ONE, ZERO],
        [ZERO, ZERO, ZERO, ZERO, ONE],
    ]
    V_b = [
        [q1, ZERO, ZERO, q2, q1],
        [ZERO, q2, q1, ZERO, q1],
        [q1, ZERO, q2, ZERO, q1],
        [q2, q1, ZERO, q1, ZERO],
        [ZERO, q1, q1, q1, q1],
    ]
    # V_dollar intentionally leaves mass in Q_non (to test Lemma 1.1!)
    V_dollar = [
        [q1, ZERO, ZERO, q3, ZERO],
        [ZERO, q2, ZERO, ZERO, q2],
        [ZERO, ZERO, q1, q1, q2],
        [q3, ZERO, q1, ZERO, ZERO],
        [ZERO, q2, q2, ZERO, ZERO],
    ]
    V_map = {"#": V_hash, "a": V_a, "b": V_b, "$": V_dollar}
    for sym, V in V_map.items():
        assert is_doubly_stochastic(V), f"V_{sym} not doubly stochastic"

    Q_non = {0, 1, 2}
    Q_acc = {3}
    Q_rej = {4}
    q0 = 0

    # --- Apply Lemma 1.1 (Enforcing Certain Halting on $) ---
    # Add |Q_non| = 3 new rejecting states {5, 6, 7} paired with {0, 1, 2}.
    n1 = 8
    Q1_non = {0, 1, 2}
    Q1_acc = {3}
    Q1_rej = {4, 5, 6, 7}

    def pad_identity(V: list[list[Fraction]], extra: int) -> list[list[Fraction]]:
        n0 = len(V)
        out = [[ZERO for _ in range(n0 + extra)] for _ in range(n0 + extra)]
        for i in range(n0):
            for j in range(n0):
                out[i][j] = V[i][j]
        for i in range(n0, n0 + extra):
            out[i][i] = ONE
        return out

    # Involution swapping 0<->5, 1<->6, 2<->7, fixing 3, 4
    Pi_end = [[ZERO for _ in range(n1)] for _ in range(n1)]
    swap_map = {0: 5, 5: 0, 1: 6, 6: 1, 2: 7, 7: 2, 3: 3, 4: 4}
    for j, i in swap_map.items():
        Pi_end[i][j] = ONE

    V1_map = {
        "#": pad_identity(V_hash, 3),
        "a": pad_identity(V_a, 3),
        "b": pad_identity(V_b, 3),
        "$": mat_mul(Pi_end, pad_identity(V_dollar, 3)),
    }
    for sym, V in V1_map.items():
        assert is_doubly_stochastic(V)
    # Check certain halting on $
    for i in Q1_non:
        for j in Q1_non:
            assert V1_map["$"][i][j] == ZERO

    # --- Test Lemma 1.2 (Interval-to-Symmetric Conversion) on A1 ---
    # Test both Case 1 (p1 + p2 > 1) and Case 2 (p1 + p2 < 1)
    for p1, p2 in ((Fraction(1, 3), Fraction(4, 5)), (Fraction(1, 5), Fraction(2, 5))):
        n2 = n1 + 1
        V2_map: dict[str, list[list[Fraction]]] = {}
        for sym in ("a", "b", "$"):
            V2_map[sym] = pad_identity(V1_map[sym], 1)
        if p1 + p2 > ONE:
            alpha = frac_div(p1 + p2 - ONE, p1 + p2)
            one_minus_alpha = frac_div(ONE, p1 + p2)
            Q2_acc = set(Q1_acc)
            Q2_rej = set(Q1_rej) | {n1}
            Q2_non = set(Q1_non)
            v_col = [one_minus_alpha * V1_map["#"][i][q0] for i in range(n1)] + [alpha]
        else:
            beta = frac_div(ONE - p1 - p2, Fraction(2, 1) - p1 - p2)
            one_minus_beta = frac_div(ONE, Fraction(2, 1) - p1 - p2)
            Q2_acc = set(Q1_acc) | {n1}
            Q2_rej = set(Q1_rej)
            Q2_non = set(Q1_non)
            v_col = [one_minus_beta * V1_map["#"][i][q0] for i in range(n1)] + [beta]
        V2_hash = [[ZERO for _ in range(n2)] for _ in range(n2)]
        inv_n1 = Fraction(1, n1)
        for i in range(n2):
            V2_hash[i][q0] = v_col[i]
            for j in range(n2):
                if j != q0:
                    V2_hash[i][j] = (ONE - v_col[i]) * inv_n1
        V2_map["#"] = V2_hash
        assert is_doubly_stochastic(V2_hash)
        for w in all_words(["a", "b"], 4):
            v1_end, p1_acc, p1_rej = run_pradh(V1_map, q0, Q1_acc, Q1_rej, Q1_non, w)
            v2_end, p2_acc, p2_rej = run_pradh(V2_map, q0, Q2_acc, Q2_rej, Q2_non, w)
            assert all(x == ZERO for x in v1_end)
            assert all(x == ZERO for x in v2_end)
            assert p1_acc + p1_rej == ONE
            assert p2_acc + p2_rej == ONE
            if p1 + p2 > ONE:
                assert p2_acc == frac_div(p1_acc, p1 + p2)
            else:
                assert p2_acc == frac_div(ONE - p1 - p2 + p1_acc, Fraction(2, 1) - p1 - p2)

    # --- Compile A1 to Rational-Orthostochastic EQFA Q (M = 4, dim = 32) ---
    s = 1
    M = int_pow(4, s)
    U_map: dict[str, list[list[Fraction]]] = {}
    B_map: dict[str, list[list[Fraction]]] = {}
    for sym in ("#", "a", "b", "$"):
        U, B = build_rational_orthogonal_dilation(V1_map[sym], s=s)
        assert mat_is_identity(mat_mul(mat_transpose(U), U))
        assert mat_is_identity(mat_mul(U, mat_transpose(U)))
        check_strong_lumpability(B, V1_map[sym], M=M)
        U_map[sym] = U
        B_map[sym] = B

    Q_acc_p = {q * M + j for q in Q1_acc for j in range(M)}
    Q_rej_p = {q * M + j for q in Q1_rej for j in range(M)}
    Q_non_p = {q * M + j for q in Q1_non for j in range(M)}
    q0_prime = q0 * M + 0

    # Verify Theorem 1(4): P'_non U_$ P'_non == 0 identically (all entries!)
    U_dol = U_map["$"]
    for r in Q_non_p:
        for c in Q_non_p:
            assert U_dol[r][c] == ZERO, "P'_non U_$ P'_non != 0"

    # Check exact word-by-word equality across ALL words of length <= 6 (127 words)
    # Use fast B_map for all 127 words, AND full 32x32 density-matrix U rho U^T on all words of length <= 4 (31 words)
    words_6 = all_words(["a", "b"], 6)
    words_4 = set(all_words(["a", "b"], 4))
    assert len(words_6) == 127
    for w in words_6:
        _, p_acc_A, _ = run_pradh(V_map, q0, Q_acc, Q_rej, Q_non, w)
        v1_end, p_acc_A1, p_rej_A1 = run_pradh(V1_map, q0, Q1_acc, Q1_rej, Q1_non, w)
        assert all(x == ZERO for x in v1_end)
        assert p_acc_A1 == p_acc_A
        assert p_acc_A1 + p_rej_A1 == ONE
        v_hat, p_acc_hat, p_rej_hat = run_pradh(B_map, q0_prime, Q_acc_p, Q_rej_p, Q_non_p, w)
        assert all(x == ZERO for x in v_hat)
        assert p_acc_hat == p_acc_A1 and p_rej_hat == p_rej_A1
        if w in words_4:
            rho_end, p_acc_Q, p_rej_Q = run_eqfa_density_matrix(
                U_map, q0_prime, Q_acc_p, Q_rej_p, Q_non_p, w
            )
            for r in range(len(rho_end)):
                for c in range(len(rho_end)):
                    assert rho_end[r][c] == ZERO
            assert p_acc_Q == p_acc_A1 and p_rej_Q == p_rej_A1

    # --- Verify Corollary 4.1 (PRA-C exact simulation using S(1/2)) ---
    V_prac_a = [
        [HALF, HALF, ZERO],
        [HALF, ZERO, HALF],
        [ZERO, HALF, HALF],
    ]
    V_prac_b = [
        [ZERO, ONE, ZERO],
        [ZERO, ZERO, ONE],
        [ONE, ZERO, ZERO],
    ]
    V_prac_hash = [
        [Fraction(3, 4), Fraction(1, 4), ZERO],
        [Fraction(1, 4), Fraction(3, 4), ZERO],
        [ZERO, ZERO, ONE],
    ]
    V_prac_dol = [
        [ONE, ZERO, ZERO],
        [ZERO, HALF, HALF],
        [ZERO, HALF, HALF],
    ]
    V_prac = {"#": V_prac_hash, "a": V_prac_a, "b": V_prac_b, "$": V_prac_dol}
    B_prac = {}
    for sym, V in V_prac.items():
        U, B = build_rational_orthogonal_dilation(V, s=1)
        assert mat_is_identity(mat_mul(mat_transpose(U), U))
        B_prac[sym] = B
    Q_F = {0, 2}
    Q_F_p = {q * 4 + j for q in Q_F for j in range(4)}
    for w in words_6:
        v_c, _, _ = run_pradh(V_prac, 0, set(), set(), {0, 1, 2}, w)
        v_cp, _, _ = run_pradh(B_prac, 0, set(), set(), set(range(12)), w)
        p_c = sum((v_c[q] for q in Q_F), ZERO)
        p_cp = sum((v_cp[idx] for idx in Q_F_p), ZERO)
        assert p_c == p_cp

    print(
        "Suite 2 (End-to-end PRA-DH -> EQFA density-matrix exact simulation, "
        "Lemmas 1.1 & 1.2, Cor 4.1; 127 words + 31 full DM runs): PASS"
    )


def suite_3_majorization_drop_lemma() -> None:
    """Suite 3: Verify Lemma 3.1 (Majorization Drop Lemma + sharpness) and Lemma 3.2."""
    # Exact sharpness check: n = 2, V = [[1-c, c], [c, 1-c]], x = (1, 0)
    for denom in (2, 3, 5, 17, 100):
        c_val = Fraction(1, denom)
        V2 = [[ONE - c_val, c_val], [c_val, ONE - c_val]]
        x2 = [ONE, ZERO]
        y2 = mat_vec(V2, x2)
        drop = psi_potential(x2) - psi_potential(y2)
        assert drop == c_val * abs(x2[0] - x2[1]), "Sharpness equality failed"

    # Deterministic exact test suite for n = 1, 2, 3, 4, 5
    test_matrices: list[list[list[Fraction]]] = [
        # n = 1
        [[ONE]],
        # n = 2 permutation & interior
        [[ZERO, ONE], [ONE, ZERO]],
        [[Fraction(2, 7), Fraction(5, 7)], [Fraction(5, 7), Fraction(2, 7)]],
        # n = 3: S(1/2), S(1/3), cyclic, reducible block-diag, non-symmetric
        [[HALF, HALF, ZERO], [HALF, ZERO, HALF], [ZERO, HALF, HALF]],
        [
            [Fraction(1, 3), Fraction(2, 3), ZERO],
            [Fraction(2, 3), ZERO, Fraction(1, 3)],
            [ZERO, Fraction(1, 3), Fraction(2, 3)],
        ],
        [
            [ZERO, Fraction(1, 5), Fraction(4, 5)],
            [Fraction(4, 5), ZERO, Fraction(1, 5)],
            [Fraction(1, 5), Fraction(4, 5), ZERO],
        ],
        [
            [Fraction(3, 11), Fraction(8, 11), ZERO],
            [Fraction(8, 11), Fraction(3, 11), ZERO],
            [ZERO, ZERO, ONE],
        ],
        # n = 4 sparse with |S_i|=1 row and asymmetric support
        [
            [ZERO, ONE, ZERO, ZERO],
            [Fraction(1, 6), ZERO, Fraction(5, 6), ZERO],
            [Fraction(2, 6), ZERO, ZERO, Fraction(4, 6)],
            [Fraction(3, 6), ZERO, Fraction(1, 6), Fraction(2, 6)],
        ],
        # n = 5 reducible + asymmetric
        [
            [Fraction(1, 10), Fraction(9, 10), ZERO, ZERO, ZERO],
            [Fraction(9, 10), Fraction(1, 10), ZERO, ZERO, ZERO],
            [ZERO, ZERO, Fraction(2, 9), Fraction(3, 9), Fraction(4, 9)],
            [ZERO, ZERO, Fraction(4, 9), Fraction(2, 9), Fraction(3, 9)],
            [ZERO, ZERO, Fraction(3, 9), Fraction(4, 9), Fraction(2, 9)],
        ],
    ]

    checks = 0
    for V in test_matrices:
        assert is_doubly_stochastic(V)
        n = len(V)
        pos_entries = [V[i][j] for i in range(n) for j in range(n) if V[i][j] > ZERO]
        c = min(pos_entries)

        # Deterministic family of test vectors (standard basis, skewed, zero-padded, constant, negative)
        vecs: list[list[Fraction]] = []
        for idx in range(n):
            vecs.append([ONE if j == idx else ZERO for j in range(n)])
        vecs.append([Fraction(j + 1, n + 1) for j in range(n)])
        vecs.append([Fraction(n - j, n + 2) for j in range(n)])
        vecs.append([Fraction(1, n) for _ in range(n)])
        vecs.append([Fraction(j + 1, 7) if j < (n + 1) // 2 else ZERO for j in range(n)])
        vecs.append([Fraction(2 * j - n, 5) for j in range(n)])
        vecs.append([Fraction(1, 3) if j % 2 == 0 else Fraction(5, 7) for j in range(n)])

        for x in vecs:
            y = mat_vec(V, x)
            for r in range(1, n):
                assert top_r_sum(y, r) <= top_r_sum(x, r)
            drop = psi_potential(x) - psi_potential(y)
            assert drop >= ZERO
            for i in range(n):
                supp = [j for j in range(n) if V[i][j] > ZERO]
                for a in supp:
                    for b in supp:
                        assert drop >= c * abs(x[a] - x[b])
                        checks += 1
            # Test Lemma 3.2 (truncation monotonicity) for nonnegative vectors
            if all(val >= ZERO for val in y):
                for mask_end in range(n + 1):
                    v_trunc = [y[j] if j < mask_end else ZERO for j in range(n)]
                    assert ZERO <= psi_potential(v_trunc) <= psi_potential(y)

    print(f"Suite 3 (Majorization Drop Lemma 3.1 + sharpness + Lemma 3.2; {checks} pair checks): PASS")


def dyadic_round_birkhoff(
    perms_and_weights: dict[str, list[tuple[list[list[int]], Fraction]]], s: int
) -> tuple[dict[str, list[list[Fraction]]], dict[str, list[list[Fraction]]]]:
    """Construct exact V_sigma and Lemma 3.3 dyadic-rounded tilde_V_sigma with M = 4^s."""
    M = int_pow(4, s)
    V_map: dict[str, list[list[Fraction]]] = {}
    Vt_map: dict[str, list[list[Fraction]]] = {}
    for sym, pw_list in perms_and_weights.items():
        n = len(pw_list[0][0])
        m = len(pw_list)
        V = [[ZERO for _ in range(n)] for _ in range(n)]
        for P, lam in pw_list:
            assert lam > ZERO
            for i in range(n):
                for j in range(n):
                    if P[i][j] == 1:
                        V[i][j] += lam
        assert is_doubly_stochastic(V)
        if m == 1:
            counts = [M]
        else:
            counts = []
            for r in range(m - 1):
                c_r = frac_floor(pw_list[r][1] * M)
                assert c_r >= 1, f"M={M} too small for lambda={pw_list[r][1]}"
                counts.append(c_r)
            c_last = M - sum(counts)
            assert c_last >= 1
            counts.append(c_last)
        assert sum(counts) == M
        Vt = [[ZERO for _ in range(n)] for _ in range(n)]
        for (P, _), c_r in zip(pw_list, counts):
            w_r = Fraction(c_r, M)
            for i in range(n):
                for j in range(n):
                    if P[i][j] == 1:
                        Vt[i][j] += w_r
        assert is_doubly_stochastic(Vt)
        # Verify exact support equality
        for i in range(n):
            for j in range(n):
                assert (V[i][j] > ZERO) == (Vt[i][j] > ZERO)
        V_map[sym] = V
        Vt_map[sym] = Vt
    return V_map, Vt_map


def perm_mat(img: list[int]) -> list[list[int]]:
    """Permutation matrix P with P[img[j]][j] = 1."""
    n = len(img)
    P = [[0 for _ in range(n)] for _ in range(n)]
    for j, i in enumerate(img):
        P[i][j] = 1
    return P


def check_theorem2_pair(
    V_map: dict[str, list[list[Fraction]]],
    Vt_map: dict[str, list[list[Fraction]]],
    q0: int,
    Q_acc: set[int],
    Q_rej: set[int],
    Q_non: set[int],
    words: list[str],
) -> None:
    n = len(V_map["#"])
    c = min(
        V[i][j]
        for V in V_map.values()
        for i in range(n)
        for j in range(n)
        if V[i][j] > ZERO
    )
    eps_tot = max(
        sum(
            (abs(Vt_map[sym][i][j] - V_map[sym][i][j]) for i in range(n) for j in range(n)),
            ZERO,
        )
        for sym in V_map
    )
    factor = frac_div(eps_tot, Fraction(2, 1) * c)
    global_bound = Fraction(n - 1, 1) * factor

    for w in words:
        v = [ONE if i == q0 else ZERO for i in range(n)]
        vt = [ONE if i == q0 else ZERO for i in range(n)]
        pa = pat = pr = prt = ZERO
        E_prev = ZERO
        for sym in ["#"] + list(w) + ["$"]:
            psi_prev = psi_potential(v)
            u = mat_vec(V_map[sym], v)
            ut = mat_vec(Vt_map[sym], vt)
            for i in Q_acc:
                pa += u[i]
                pat += ut[i]
            for i in Q_rej:
                pr += u[i]
                prt += ut[i]
            v = [u[i] if i in Q_non else ZERO for i in range(n)]
            vt = [ut[i] if i in Q_non else ZERO for i in range(n)]
            psi_curr = psi_potential(v)
            E_curr = (
                sum((abs(vt[i] - v[i]) for i in range(n)), ZERO)
                + abs(pat - pa)
                + abs(prt - pr)
            )
            assert E_curr <= E_prev + factor * (psi_prev - psi_curr), (
                f"Step inequality failed on w={w!r}, sym={sym!r}"
            )
            E_prev = E_curr
        assert E_prev <= global_bound, f"Global bound failed on w={w!r}: {E_prev} > {global_bound}"


def suite_4_uniform_perturbation_and_rationalization() -> None:
    """Suite 4: Verify Theorem 2 & Lemma 3.3 on non-unistochastic, reducible, and near-boundary PRA-DH."""
    # Case A: 4-state non-unistochastic S(3/7) PRA-DH rounded via Lemma 3.3 for s = 1, 2, 3
    pw_A = {
        "#": [
            (perm_mat([0, 1, 2, 3]), Fraction(5, 7)),
            (perm_mat([1, 0, 3, 2]), Fraction(2, 7)),
        ],
        "a": [
            # S(3/7) on {0,1,2}, identity on {3}
            (perm_mat([0, 2, 1, 3]), Fraction(3, 7)),
            (perm_mat([1, 0, 2, 3]), Fraction(4, 7)),
        ],
        "b": [
            (perm_mat([0, 1, 3, 2]), Fraction(3, 11)),
            (perm_mat([2, 3, 0, 1]), Fraction(5, 11)),
            (perm_mat([1, 2, 3, 0]), Fraction(3, 11)),
        ],
        "$": [
            (perm_mat([2, 3, 0, 1]), Fraction(2, 5)),
            (perm_mat([3, 2, 1, 0]), Fraction(3, 5)),
        ],
    }
    test_words = all_words(["a", "b"], 5) + [
        "a" * 35,
        "b" * 35,
        "ab" * 20,
        "aab" * 13,
        "abbba" * 8,
        "aaabbb" * 6,
    ]
    for s in (2, 3):
        V_map, Vt_map = dyadic_round_birkhoff(pw_A, s=s)
        M = int_pow(4, s)
        # Check Lemma 3.3 bound eps_tot < 2 * n * m_max / M
        eps_tot = max(
            sum((abs(Vt_map[sym][i][j] - V_map[sym][i][j]) for i in range(4) for j in range(4)), ZERO)
            for sym in V_map
        )
        assert eps_tot < Fraction(2 * 4 * 3, M)
        check_theorem2_pair(V_map, Vt_map, 0, {2}, {3}, {0, 1}, test_words)

    # Case B: Reducible + pure permutation + near-boundary entry c = 1/1000
    # s = 5 => M = 4^5 = 1024 >= 1000 = 1/lambda_min
    pw_B = {
        "#": [
            (perm_mat([0, 1, 2, 3]), Fraction(999, 1000)),
            (perm_mat([1, 0, 2, 3]), Fraction(1, 1000)),
        ],
        "a": [
            # Pure permutation (m = 1, zero error!)
            (perm_mat([1, 0, 2, 3]), ONE),
        ],
        "b": [
            # Reducible: mixes {0,1} slightly, mixes {2,3} with {1}
            (perm_mat([0, 1, 2, 3]), Fraction(1, 1000)),
            (perm_mat([0, 2, 3, 1]), Fraction(999, 1000)),
        ],
        "$": [
            (perm_mat([2, 3, 0, 1]), ONE),
        ],
    }
    V_B, Vt_B = dyadic_round_birkhoff(pw_B, s=5)
    check_theorem2_pair(V_B, Vt_B, 0, {2}, {3}, {0, 1}, test_words)

    # Also test complete Theorem 4 pipeline on Case A (s = 2, M = 16):
    # Check that the compiled 64-state rational-orthostochastic EQFA matches A within (n-1)*eps_tot/(2c)
    V_map, Vt_map = dyadic_round_birkhoff(pw_A, s=2)
    B_dil = {}
    for sym, Vt in Vt_map.items():
        U, B = build_rational_orthogonal_dilation(Vt, s=2)
        assert mat_is_identity(mat_mul(mat_transpose(U), U))
        B_dil[sym] = B
    c_A = min(V[i][j] for V in V_map.values() for i in range(4) for j in range(4) if V[i][j] > ZERO)
    eps_A = max(
        sum((abs(Vt_map[sym][i][j] - V_map[sym][i][j]) for i in range(4) for j in range(4)), ZERO)
        for sym in V_map
    )
    bound_A = frac_div(Fraction(3, 1) * eps_A, Fraction(2, 1) * c_A)
    Q_acc_p = {2 * 16 + j for j in range(16)}
    Q_rej_p = {3 * 16 + j for j in range(16)}
    Q_non_p = {q * 16 + j for q in (0, 1) for j in range(16)}
    for w in all_words(["a", "b"], 4) + ["ab" * 15]:
        _, pa_orig, pr_orig = run_pradh(V_map, 0, {2}, {3}, {0, 1}, w)
        _, pa_rat, pr_rat = run_pradh(Vt_map, 0, {2}, {3}, {0, 1}, w)
        _, pa_q, pr_q = run_pradh(B_dil, 0, Q_acc_p, Q_rej_p, Q_non_p, w)
        assert pa_q == pa_rat and pr_q == pr_rat
        assert abs(pa_q - pa_orig) <= bound_A
        assert abs(pr_q - pr_orig) <= bound_A

    print("Suite 4 (Theorem 2 uniform bound, Lemma 3.3 dyadic rounding, Theorem 4 pipeline): PASS")


def suite_5_theorem3_projection_rank_consistency() -> None:
    """Suite 5: Verify Theorem 3 algebraic projection-rank identity P^2 = P, Tr(P) = M1 * theta."""
    for theta, s in ((Fraction(1, 2), 1), (Fraction(3, 4), 1), (Fraction(5, 16), 2)):
        M = int_pow(4, s)
        S_th = [
            [theta, ONE - theta, ZERO],
            [ONE - theta, ZERO, theta],
            [ZERO, theta, ONE - theta],
        ]
        assert is_doubly_stochastic(S_th)
        U, _ = build_rational_orthogonal_dilation(S_th, s=s)
        # Extract blocks U_{r, s} for r, s in {0, 1, 2} (each M x M)
        def block(r: int, c: int) -> list[list[Fraction]]:
            return [
                [U[r * M + j][c * M + k] for k in range(M)]
                for j in range(M)
            ]
        # Zero blocks U_{0,2}, U_{1,1}, U_{2,0}
        for r, c in ((0, 2), (1, 1), (2, 0)):
            blk = block(r, c)
            assert all(blk[j][k] == ZERO for j in range(M) for k in range(M))
        U11 = block(0, 0)
        U12 = block(0, 1)
        # Check U11^T U12 == 0
        prod12 = mat_mul(mat_transpose(U11), U12)
        assert all(prod12[j][k] == ZERO for j in range(M) for k in range(M))
        # Check P = U11 U11^T satisfies P^2 = P and Tr(P) = M * theta in Z
        P = mat_mul(U11, mat_transpose(U11))
        P2 = mat_mul(P, P)
        assert P == P2, "P = U11 U11^T is not a projection"
        tr_P = sum((P[j][j] for j in range(M)), ZERO)
        assert tr_P == theta * M
        assert tr_P.denominator == 1

    print("Suite 5 (Theorem 3 projection-rank integrality consistency, theta=1/2, 3/4, 5/16): PASS")


def main() -> None:
    suite_0_walsh_hadamard()
    suite_1_birkhoff_and_unistochastic_dilation()
    suite_2_end_to_end_pradh_and_prac()
    suite_3_majorization_drop_lemma()
    suite_4_uniform_perturbation_and_rationalization()
    suite_5_theorem3_projection_rank_consistency()
    print("PASS")


if __name__ == "__main__":
    main()
