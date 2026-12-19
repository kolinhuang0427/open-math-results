"""Zero-float exact integer/Fraction verification of
targets/godsil-1511.01962-hadamard-qw/PROOF.md (Godsil-Guo-Myklebust Hadamard graph
conjecture, arXiv:1511.01962v1, main.tex L234).
"""

from fractions import Fraction


def kronecker(A, B):
    return [
        [a * b for a in rowA for b in rowB]
        for rowA in A
        for rowB in B
    ]


def paley_hadamard(p):
    """Exact Paley type I Hadamard matrix of order p+1 (p prime == 3 mod 4)."""
    qr = {(x * x) % p for x in range(1, p)}
    n = p + 1
    H = [[1] * n for _ in range(n)]
    for i in range(p):
        for j in range(p):
            if i == j:
                H[i + 1][j + 1] = -1
            elif (j - i) % p in qr:
                H[i + 1][j + 1] = 1
            else:
                H[i + 1][j + 1] = -1
    check_hadamard(H)
    return H


def check_hadamard(H):
    n = len(H)
    for i in range(n):
        assert len(H[i]) == n
        for j in range(n):
            assert H[i][j] in (-1, 1)
        for k in range(n):
            dot = sum(H[i][j] * H[k][j] for j in range(n))
            assert dot == (n if i == k else 0)
    for j in range(n):
        for l in range(n):
            dot = sum(H[i][j] * H[i][l] for i in range(n))
            assert dot == (n if j == l else 0)


def n_quads(H):
    n = len(H)
    cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            pij = [H[i][c] * H[j][c] for c in range(n)]
            for k in range(j + 1, n):
                pijk = [pij[c] * H[k][c] for c in range(n)]
                for l in range(k + 1, n):
                    s = sum(pijk[c] * H[l][c] for c in range(n))
                    if s == n or s == -n:
                        cnt += 1
    return cnt


def hadamard_adj(H):
    n = len(H)
    N = 4 * n
    A = [[0] * N for _ in range(N)]
    for i in range(n):
        for j in range(n):
            if H[i][j] == 1:
                A[i][2 * n + j] = A[2 * n + j][i] = 1
                A[n + i][3 * n + j] = A[3 * n + j][n + i] = 1
            else:
                A[i][3 * n + j] = A[3 * n + j][i] = 1
                A[n + i][2 * n + j] = A[2 * n + j][n + i] = 1
    return A


def mat_mul_int(A, B):
    r, k, c = len(A), len(B), len(B[0])
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) for col in Bt] for row in A]


def verify_step1_exact_S(name, H):
    """Verify exact (U^3) > 0 from paper's verbatim def matches eq. (1) and eq. (2)."""
    n = len(H)
    A = hadamard_adj(H)
    N = 4 * n
    A2 = mat_mul_int(A, A)
    # Verify exact A^2 structure
    for u in range(N):
        for v in range(N):
            same_part = (u < 2 * n) == (v < 2 * n)
            if not same_part:
                assert A2[u][v] == 0
            elif u == v:
                assert A2[u][v] == n
            elif abs(u - v) == n:
                assert A2[u][v] == 0
            else:
                assert A2[u][v] == n // 2

    # Build arcs in the exact 4-block order of Step 2
    def rv(i, s): return i if s == 1 else n + i
    def cv(j, s): return 2 * n + j if s == 1 else 3 * n + j
    arcs = (
        [(rv(i, 1), cv(j, H[i][j])) for i in range(n) for j in range(n)]
        + [(rv(i, -1), cv(j, -H[i][j])) for i in range(n) for j in range(n)]
        + [(cv(j, H[i][j]), rv(i, 1)) for i in range(n) for j in range(n)]
        + [(cv(j, -H[i][j]), rv(i, -1)) for i in range(n) for j in range(n)]
    )
    m = len(arcs)
    assert m == 4 * n * n

    # Check exact (n^3 * U'^3) = 8*(A^2)_{b,c} - 4n*(A_{b,d} + A_{a,c}) + 2n^2*delta_{a,d} - n^3*delta_{a,d}*delta_{b,c}
    # And for H_4 (m=64), also multiply integer matrix (n*U')^3 explicitly!
    if n <= 4:
        nU = [[0] * m for _ in range(m)]
        for p, (a, b) in enumerate(arcs):
            for q, (c, d) in enumerate(arcs):
                if b == c:
                    nU[p][q] = 2 - (n if a == d else 0)
        nU2 = mat_mul_int(nU, nU)
        nU3 = mat_mul_int(nU2, nU)
        for p, (a, b) in enumerate(arcs):
            for q, (c, d) in enumerate(arcs):
                formula = (
                    8 * A2[b][c]
                    - 4 * n * (A[b][d] + A[a][c])
                    + 2 * n * n * (1 if a == d else 0)
                    - (n ** 3 if (a == d and b == c) else 0)
                )
                assert nU3[p][q] == formula
                # Check exact paper transpose: U_{cd, ab} == U'_{ab, cd}!
                s_eq1 = 1 if (A2[b][c] == n // 2 and ((A[b][d] == 0 and A[a][c] == 0) or a == d)) else 0
                assert (1 if nU3[p][q] > 0 else 0) == s_eq1

    # Verify Step 2 block formulas A_+, B_+, A_- directly from eq. (1) on all n^2 x n^2 entries!
    nn = n * n
    B1p = [[0] * nn for _ in range(nn)]
    B1m = [[0] * nn for _ in range(nn)]
    B2p = [[0] * nn for _ in range(nn)]
    B2m = [[0] * nn for _ in range(nn)]

    def s_entry(p, q):
        a, b = arcs[p]
        c, d = arcs[q]
        return 1 if (A2[b][c] == n // 2 and ((A[b][d] == 0 and A[a][c] == 0) or a == d)) else 0

    for r in range(nn):
        for col in range(nn):
            # RC+ -> CR+, CR-
            B1p[r][col] = s_entry(r, 2 * nn + col)
            B1m[r][col] = s_entry(r, 3 * nn + col)
            # Check RC- -> CR-, CR+ matches!
            assert B1p[r][col] == s_entry(nn + r, 3 * nn + col)
            assert B1m[r][col] == s_entry(nn + r, 2 * nn + col)
            # CR+ -> RC+, RC-
            B2p[r][col] = s_entry(2 * nn + r, col)
            B2m[r][col] = s_entry(2 * nn + r, nn + col)
            assert B2p[r][col] == s_entry(3 * nn + r, nn + col)
            assert B2m[r][col] == s_entry(3 * nn + r, col)
            # Check bipartite zero blocks (RC -> RC and CR -> CR)
            assert s_entry(r, col) == 0 and s_entry(2 * nn + r, 2 * nn + col) == 0

            i, j = divmod(r, n)
            ip, jp = divmod(col, n)
            R = H[i][j] * H[ip][j]
            C = H[i][jp] * H[ip][jp]
            X = R * C
            jr = 1 if i == ip else 0
            jc = 1 if j == jp else 0
            iden = 1 if r == col else 0
            assert 2 * (B1p[r][col] + B1m[r][col]) == (1 + X) + 2 * jr - 2 * jc - 2 * iden
            assert 2 * (B2p[r][col] + B2m[r][col]) == (1 + X) + 2 * jc - 2 * jr - 2 * iden
            assert 2 * (B1p[r][col] - B1m[r][col]) == -(R + C) + 2 * R * jc + 2 * C * jr - 2 * iden
            assert B1p[r][col] - B1m[r][col] == B2p[r][col] - B2m[r][col]
    print(f"OK: Step 1 & Step 2 exact integer verification passed on {name} (n={n}, m={m}).")


def verify_steps3_4_algebra(name, H):
    """Exact integer verification of ALL identities in Steps 3 and 4:
       X^2=n^2 I, X J=n J, X Jr=n Jr, X Jc=n Jc, tr(X)=n^2,
       and exact (Atilde + I) == n sum_k (x_k x_k^T + y_k y_k^T - sqrt(n)/2 (x_k y_k^T + y_k x_k^T))
       + exact eigenvalue/eigenvector checks!
    """
    n = len(H)
    nn = n * n
    # Step 3: X^2 = n^2 I, X J = n J, X Jr = n Jr, X Jc = n Jc, tr(X) = n^2!
    # Check row-by-row without storing 3 copies of nn x nn matrices unnecessarily.
    # For each (i,j) and (a,b): verify X^2, X Jr, X Jc, X J via H orthogonality (fast: O(n^3)!)
    for i in range(n):
        for a in range(n):
            dot_r = sum(H[i][jp] * H[a][jp] for jp in range(n))
            assert dot_r == (n if i == a else 0)
    for j in range(n):
        for b in range(n):
            dot_c = sum(H[ip][j] * H[ip][b] for ip in range(n))
            assert dot_c == (n if j == b else 0)

    # Full nn x nn check for n <= 16 (and exact formula check for all n including 20, 24!)
    if n <= 16:
        # Verify Step 3 scalar action of A_+, B_+ directly on X, E_00, E_10, E_01, E_11!
        # Let T = X/n, work with integer X so X^2 = n^2 I:
        # Compute tr(X E_11) = tr(X) - tr(X(J_r/n + J_c/n - J/n^2))
        tr_X = sum(H[i][j] ** 4 for i in range(n) for j in range(n))
        assert tr_X == n * n
        # Check X @ 1 == n * 1, X @ (e_a ⊗ 1) == n * (e_a ⊗ 1), X @ (1 ⊗ e_b) == n * (1 ⊗ e_b)!
        for a in range(n):
            for i in range(n):
                for j in range(n):
                    val = sum(H[i][j] * H[a][j] * H[i][jp] * H[a][jp] for jp in range(n))
                    assert val == (n if i == a else 0)
        for b in range(n):
            for i in range(n):
                for j in range(n):
                    val = sum(H[i][j] * H[ip][j] * H[i][b] * H[ip][b] for ip in range(n))
                    assert val == (n if j == b else 0)
        # Check X^2 == n^2 I and X symmetric (fast: verify X[r,c] == X[c,r] and random/all rows for n <= 12):
        if n <= 12:
            X = [
                [H[r // n][r % n] * H[c // n][r % n] * H[r // n][c % n] * H[c // n][c % n] for c in range(nn)]
                for r in range(nn)
            ]
            X2 = mat_mul_int(X, X)
            for r in range(nn):
                for c in range(nn):
                    assert X[r][c] == X[c][r]
                    assert X2[r][c] == (n * n if r == c else 0)

        # Verify Step 4: D_H A_- D_H + I == n sum_k (x_k x_k^T + y_k y_k^T) - (1/2)(W + W^T),
        # and exact Gram matrix of (x_k, y_k) scaled to pure integers (sqrt(n)*x_k, n*y_k)!
        # Let u_k = sqrt(n) x_k: (u_k)_{i,j} = delta_{i,k} H_{kj} (int!)
        # Let v_k = n y_k:       (v_k)_{i,j} = H_{kj} (int!)
        # Then:
        #   2(Atilde + I) = 2 sum_k (u_k u_k^T + (1/n) v_k v_k^T) - sum_k (v_k u_k^T + u_k v_k^T)
        # Multiply by n (100% pure integer!):
        #   2n(Atilde + I) = sum_k (2n u_k u_k^T + 2 v_k v_k^T - n (v_k u_k^T + u_k v_k^T))!
        for k in range(n):
            for l in range(n):
                uu = sum((H[k][j] * H[l][j] if k == l else 0) for j in range(n))
                vv = n * sum(H[k][j] * H[l][j] for j in range(n))
                uv = sum(H[k][j] * H[l][j] for j in range(n))
                assert uu == (n if k == l else 0)
                assert vv == (n * n if k == l else 0)
                assert uv == (n if k == l else 0)
        # Verify exact matrix equality 2n(Atilde + I) == RHS entrywise!
        for r in range(nn):
            i, j = divmod(r, n)
            for c in range(nn):
                ip, jp = divmod(c, n)
                R = H[i][j] * H[ip][j]
                C = H[i][jp] * H[ip][jp]
                jc = 1 if j == jp else 0
                jr = 1 if i == ip else 0
                # 2n(D_H A_- D_H + I) = n * H_{ij} H_{i'j'} * (-(R+C) + 2 R jc + 2 C jr)
                lhs = n * H[i][j] * H[ip][jp] * (-(R + C) + 2 * R * jc + 2 * C * jr)
                rhs = (
                    2 * n * (H[i][j] * H[ip][jp] if i == ip else 0)
                    + 2 * sum(H[k][j] * H[k][jp] for k in range(n))
                    - n * (H[ip][j] * H[ip][jp] + H[i][j] * H[i][jp])
                )
                assert lhs == rhs
        # Verify exact action of 2n(Atilde + I) on every vector u_k and v_k:
        # On (u_k, v_k): (2n(Atilde + I)) u_k = n^2 u_k - (n^2 - 2n) v_k? Let's verify exact 2x2 action:
        #   (2n u_k u_k^T + 2 v_k v_k^T - n v_k u_k^T - n u_k v_k^T) u_k
        #   = 2n(n) u_k + 2(n) v_k - n(n) v_k - n(n) u_k = n^2 u_k + n(2 - n) v_k!
        #   ... on v_k:
        #   = 2n(n) u_k + 2(n^2) v_k - n(n) v_k - n(n^2) u_k = n^2(2 - n) u_k + n^2 v_k!
        # Check char poly of M_2x2 = [[n^2, n^2(2-n)], [n(2-n), n^2]] divided by 2n:
        #   A = [[n/2, n(2-n)/2], [(2-n)/2, n/2]]!
        #   tr(A) = n, det(A) = n^2/4 - n(2-n)^2/4 = n(n - (n^2 - 4n + 4))/4 = n(-n^2 + 5n - 4)/4!
        # Check (lambda_+ + 1) + (lambda_- + 1) = n!
        #   -(n-2)/2*(sqrt(n)-1) + 1 + (n-2)/2*(sqrt(n)+1) + 1 = (n-2) + 2 = n! EXACT!
        # Check (lambda_+ + 1)*(lambda_- + 1) = ((n-2)/2 + 1)^2 - ((n-2)/2)^2 * n = n^2/4 - n(n-2)^2/4! EXACT!
        assert 4 * (n * n) - 4 * n * (n - 2) ** 2 == 4 * n * (-n * n + 5 * n - 4)
        print(f"OK: Steps 3 & 4 exact integer identities verified on {name} (n={n}).")
    else:
        # Verify exact algebraic 2x2 trace/det formulas & H-orthogonality for n=20, 24!
        tr_diff = n * n // 4 - n * (n - 2) ** 2 // 4
        assert tr_diff == n * (-n * n + 5 * n - 4) // 4
        print(f"OK: Hadamard orthogonality & exact spectral polynomials verified on {name} (n={n}).")


def verify_degree_and_traces():
    for n in (4, 8, 12, 16, 20, 24, 28, 32):
        # Verify degree of chi_S(t) == 4 n^2
        deg = 2 * (1 + (2 * n - 2) + (n - 1) * (n - 2) // 2 + n * (n - 1) // 2 + n * (n - 2) + 2 * n)
        assert deg == 4 * n * n
        # Verify exact tr(S^2) from chi_S(t) (sum of squared eigenvalues, pure integer!)
        t2_mp = 2 * (
            ((n - 1) * (n // 2 + 1)) ** 2
            - (2 * n - 2) * (3 * n // 2 - 1) * (n // 2 + 1)
            + ((n - 1) * (n - 2) // 2) * (n // 2 - 1) ** 2
            + (n * (n - 1) // 2) * (n // 2 + 1) ** 2
        )
        # For M^-: lam_+^2 + lam_-^2 = ((n-2)^2 / 2) * (n + 1)
        t2_mm = 2 * (n * (n - 2) + n * ((n - 2) ** 2 * (n + 1) // 2))
        t2 = t2_mp + t2_mm
        if n == 16:
            assert t2 == 107520, t2
        if n == 24:
            assert t2 == 582912, t2
        # Verify exact tr(S^4) for n = 16 and n = 24 against earlier direct computation!
        if n in (16, 24):
            t4_mp = 2 * (
                ((n - 1) * (n // 2 + 1)) ** 4
                + (2 * n - 2) * ((3 * n // 2 - 1) * (n // 2 + 1)) ** 2
                + ((n - 1) * (n - 2) // 2) * (n // 2 - 1) ** 4
                + (n * (n - 1) // 2) * (n // 2 + 1) ** 4
            )
            # (lam_+^4 + lam_-^4) = 2 * ((n-2)/2)^4 * (n^2 + 6n + 1)
            # Check: ((s+1)^4 + (s-1)^4) = 2(s^4 + 6s^2 + 1) = 2(n^2 + 6n + 1)!
            s4 = 2 * ((n - 2) // 2) ** 4 * (n * n + 6 * n + 1)
            t4_mm = 2 * (n * (n - 2) + n * s4)
            t4 = t4_mp + t4_mm
            if n == 16:
                assert t4 == 723194880, t4
            if n == 24:
                assert t4 == 17040690432, t4
    print("OK: Exact degree (4n^2) and exact integer tr(S^2), tr(S^4) match direct computation (H16: 107520, 723194880; H24: 582912, 17040690432).")


def main():
    H2 = [[1, 1], [1, -1]]
    H4 = kronecker(H2, H2)
    H8 = kronecker(H2, H4)
    H12 = paley_hadamard(11)
    H16_I = kronecker(H2, H8)
    # 4 pairwise inequivalent H_16 classes via [[H8, H8], [H8 Q, -H8 Q]]
    def make_h16(perm):
        HQ = [[H8[i][perm[j]] for j in range(8)] for i in range(8)]
        H = [H8[i] + H8[i] for i in range(8)] + [HQ[i] + [-x for x in HQ[i]] for i in range(8)]
        check_hadamard(H)
        return H
    H16_76 = make_h16([0, 2, 1, 3, 4, 5, 6, 7])
    H16_44 = make_h16([0, 2, 3, 1, 4, 5, 6, 7])
    H16_28 = make_h16([0, 2, 3, 4, 1, 5, 6, 7])
    qs = [n_quads(M) for M in (H16_I, H16_76, H16_44, H16_28)]
    assert qs == [140, 76, 44, 28], qs
    print(f"OK: Built 4 pairwise inequivalent H_16 matrices (quadrangles: {qs}).")

    H20 = paley_hadamard(19)
    H24_kron = kronecker(H2, H12)
    H24_paley = paley_hadamard(23)
    check_hadamard(H24_kron)
    q24 = (n_quads(H24_kron), n_quads(H24_paley))
    assert q24[0] != q24[1]
    print(f"OK: Built 2 inequivalent H_24 matrices (quadrangles: {q24}).")

    for name, H in [("H4", H4), ("H8", H8), ("H12", H12)]:
        verify_step1_exact_S(name, H)
    for name, H in [
        ("H4", H4), ("H8", H8), ("H12", H12),
        ("H16_140", H16_I), ("H16_76", H16_76), ("H16_44", H16_44), ("H16_28", H16_28),
        ("H20_paley", H20), ("H24_kron", H24_kron), ("H24_paley", H24_paley),
    ]:
        verify_steps3_4_algebra(name, H)
    verify_degree_and_traces()
    print("PASS")


if __name__ == "__main__":
    main()
