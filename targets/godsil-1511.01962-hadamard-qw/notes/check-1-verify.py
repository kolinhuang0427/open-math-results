"""Independent exact integer/Fraction verifier for targets/godsil-1511.01962-hadamard-qw.

Written from scratch directly from arXiv:1511.01962v1 main.tex and PROOF.md,
WITHOUT reading verify.py. Zero floating point (int / Fraction only).
"""

from fractions import Fraction


def paley_hadamard(p):
    """Build Paley type-I Hadamard matrix of order n = p + 1 (p == 3 mod 4 prime)."""
    assert p % 4 == 3
    leg = [0] * p
    for a in range(1, p):
        leg[(a * a) % p] = 1
    def chi(x):
        x %= p
        if x == 0:
            return 0
        return 1 if leg[x] else -1
    n = p + 1
    H = [[1] * n for _ in range(n)]
    for i in range(p):
        for j in range(p):
            H[i + 1][j + 1] = -1 if i == j else chi(i - j)
    return H


def sylvester(k):
    H = [[1]]
    for _ in range(k):
        m = len(H)
        H = [r + r for r in H] + [r + [-x for x in r] for r in H]
    return H


def check_hadamard(H):
    n = len(H)
    for i in range(n):
        assert len(H[i]) == n and all(x in (-1, 1) for x in H[i])
        for j in range(n):
            dot = sum(H[i][k] * H[j][k] for k in range(n))
            assert dot == (n if i == j else 0)
            dotc = sum(H[k][i] * H[k][j] for k in range(n))
            assert dotc == (n if i == j else 0)
    return n


def mat_mul_int(A, B):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        Oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a == 0:
                continue
            Bt = B[t]
            for j in range(n):
                Oi[j] += a * Bt[j]
    return out


def mat_mul_mod(A, B, mod):
    m = len(A)
    k = len(B)
    n = len(B[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        Oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a == 0:
                continue
            Bt = B[t]
            for j in range(n):
                Oi[j] = (Oi[j] + a * Bt[j]) % mod
    return out


def rank_mod(M, p):
    # Exact rank over F_p
    rows = [list(r) for r in M]
    m = len(rows)
    n = len(rows[0])
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if rows[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c] % p, p - 2, p)
        for j in range(c, n):
            rows[r][j] = (rows[r][j] * inv) % p
        for i in range(m):
            if i != r and rows[i][c] % p != 0:
                f = rows[i][c] % p
                for j in range(c, n):
                    rows[i][j] = (rows[i][j] - f * rows[r][j]) % p
        r += 1
    return r


def check_from_raw_U3(H):
    """Build X_H, U directly from main.tex L199-203, compute n^3 * U^3 over Z, take S^+,
    compare to eq (1), eq (2), and eq (3) identically."""
    n = check_hadamard(H)
    # Vertices: 0..n-1 r_i^+, n..2n-1 r_i^-, 2n..3n-1 c_j^+, 3n..4n-1 c_j^-
    adj = [set() for _ in range(4 * n)]
    arcs = []
    for i in range(n):
        for j in range(n):
            h = H[i][j]
            cp = 2 * n + j if h == 1 else 3 * n + j
            cm = 3 * n + j if h == 1 else 2 * n + j
            for u, v in [(i, cp), (cp, i), (n + i, cm), (cm, n + i)]:
                adj[u].add(v)
                arcs.append((u, v))
    m = len(arcs)
    assert m == 4 * n * n
    # Build integer matrix n * U directly from main.tex L199-203:
    # (nU)_{wx, uv} = 2 if v=w and u!=x, 2 - n if v=w and u=x, 0 otherwise
    # Build sparse rows of nU for speed
    by_tail = {}
    for idx, (w, x) in enumerate(arcs):
        by_tail.setdefault(w, []).append((idx, x))
    # Multiply (nU) twice to get (nU)^3, just check sign!
    # Sparse multiplication:
    rows_nU = [[] for _ in range(m)]
    for col_idx, (u, v) in enumerate(arcs):
        for row_idx, x in by_tail[v]:
            val = (2 - n) if u == x else 2
            rows_nU[row_idx].append((col_idx, val))
    # Transpose? Do dense int matrix for n <= 8 (m <= 256); for n=12 (m=576) sparse/block is fast
    nU = [[0] * m for _ in range(m)]
    for r_i, entries in enumerate(rows_nU):
        for c_i, val in entries:
            nU[r_i][c_i] = val
    nU2 = mat_mul_int(nU, nU)
    nU3 = mat_mul_int(nU2, nU)
    S = [[1 if nU3[i][j] > 0 else 0 for j in range(m)] for i in range(m)]

    # Verify eq (1) on S^T (= S')!
    A2 = [[sum(1 for w in adj[u] if w in adj[v]) for v in range(4 * n)] for u in range(4 * n)]
    for i, (a, b) in enumerate(arcs):
        for j, (c, d) in enumerate(arcs):
            cond = (A2[b][c] == n // 2) and (((d not in adj[b]) and (c not in adj[a])) or (a == d))
            assert S[j][i] == (1 if cond else 0), (n, i, j)

    # Also build exact blocks B1+, B1-, B2+, B2- and verify eq (2) and eq (3)
    idx_map = {arc: k for k, arc in enumerate(arcs)}
    def rc_p(i, j): return (i, (2 * n + j) if H[i][j] == 1 else (3 * n + j))
    def rc_m(i, j): return (n + i, (3 * n + j) if H[i][j] == 1 else (2 * n + j))
    def cr_p(i, j): u, v = rc_p(i, j); return (v, u)
    def cr_m(i, j): u, v = rc_m(i, j); return (v, u)
    n2 = n * n
    Ap = [[0] * n2 for _ in range(n2)]
    Bp = [[0] * n2 for _ in range(n2)]
    Am = [[0] * n2 for _ in range(n2)]
    for i in range(n):
        for j in range(n):
            p = i * n + j
            r1p, r1m = idx_map[rc_p(i, j)], idx_map[rc_m(i, j)]
            r2p, r2m = idx_map[cr_p(i, j)], idx_map[cr_m(i, j)]
            for ip in range(n):
                for jp in range(n):
                    q = ip * n + jp
                    c2p, c2m = idx_map[cr_p(ip, jp)], idx_map[cr_m(ip, jp)]
                    c1p, c1m = idx_map[rc_p(ip, jp)], idx_map[rc_m(ip, jp)]
                    b1p = S[c2p][r1p]
                    b1m = S[c2m][r1p]
                    assert b1p == S[c2m][r1m] and b1m == S[c2p][r1m]
                    b2p = S[c1p][r2p]
                    b2m = S[c1m][r2p]
                    assert b2p == S[c1m][r2m] and b2m == S[c1p][r2m]
                    Ap[p][q] = b1p + b1m
                    Bp[p][q] = b2p + b2m
                    Am[p][q] = b1p - b1m
                    assert Am[p][q] == b2p - b2m
    verify_block_formulas_and_spectrum(H, Ap, Bp, Am)
    print(f"Raw U^3 exact match OK for order n={n} (m={m} arcs)")


def verify_block_formulas_and_spectrum(H, Ap=None, Bp=None, Am=None):
    n = check_hadamard(H)
    n2 = n * n
    # Build R, C, X, J, Jr, Jc directly
    R = [[H[p // n][p % n] * H[q // n][p % n] for q in range(n2)] for p in range(n2)]
    C = [[H[p // n][q % n] * H[q // n][q % n] for q in range(n2)] for p in range(n2)]
    X = [[R[p][q] * C[p][q] for q in range(n2)] for p in range(n2)]

    # Verify eq (2)
    def make_eq2():
        Ap2 = [[0] * n2 for _ in range(n2)]
        Bp2 = [[0] * n2 for _ in range(n2)]
        Am2 = [[0] * n2 for _ in range(n2)]
        for p in range(n2):
            i, j = divmod(p, n)
            for q in range(n2):
                ip, jp = divmod(q, n)
                jr = 1 if i == ip else 0
                jc = 1 if j == jp else 0
                idv = 1 if p == q else 0
                Ap2[p][q] = (1 + X[p][q]) // 2 + jr - jc - idv
                Bp2[p][q] = (1 + X[p][q]) // 2 + jc - jr - idv
                Am2[p][q] = -(R[p][q] + C[p][q]) // 2 + R[p][q] * jc + C[p][q] * jr - idv
        return Ap2, Bp2, Am2

    Ap2, Bp2, Am2 = make_eq2()
    if Ap is not None:
        assert Ap == Ap2 and Bp == Bp2 and Am == Am2
    Ap, Bp, Am = Ap2, Bp2, Am2

    # Check Step 3 identities: X^2 = n^2 I, XJ = nJ, XJr = nJr, XJc = nJc, tr(X E_11) = n(1-n)
    # Verify via matrix products over Z (fast!)
    X2 = mat_mul_int(X, X)
    for p in range(n2):
        for q in range(n2):
            assert X2[p][q] == (n2 if p == q else 0)
    trX = sum(X[p][p] for p in range(n2))
    assert trX == n2
    for p in range(n2):
        i, j = divmod(p, n)
        assert sum(X[p][q] for q in range(n2)) == n  # XJ = nJ
        assert sum(X[p][i * n + jp] for jp in range(n)) == n  # XJr = nJr
        assert sum(X[p][ip * n + j] for ip in range(n)) == n  # XJc = nJc

    # Verify M^+ exact scalar action on E00, E10, E01, E11^+, E11^- via exact product Ap * Bp!
    P = mat_mul_int(Ap, Bp)
    # Check exact eigenvalues of P = Ap * Bp and their multiplicities!
    # E00 (mult 1): l0 = ((n-1)*(n//2 + 1))**2
    # E10 U E01 (mult 2n-2): l1 = -((3*n)//2 - 1) * (n//2 + 1)
    # E11+ (mult (n-1)(n-2)//2): l2 = (n//2 - 1)**2
    # E11- (mult n(n-1)//2): l3 = (n//2 + 1)**2
    l0 = ((n - 1) * (n // 2 + 1)) ** 2
    l1 = -((3 * n) // 2 - 1) * (n // 2 + 1)
    l2 = (n // 2 - 1) ** 2
    l3 = (n // 2 + 1) ** 2
    # Verify exact trace tr(P) and tr(P^2) match the multiplicity formula!
    trP = sum(P[p][p] for p in range(n2))
    exp_trP = l0 + (2 * n - 2) * l1 + ((n - 1) * (n - 2) // 2) * l2 + (n * (n - 1) // 2) * l3
    assert trP == exp_trP, (n, trP, exp_trP)

    # Check exact minimal-polynomial annihilation of P: (P-l0)(P-l1)(P-l2)(P-l3) == 0 mod a large prime
    MOD = 1000000007
    def shift(M, lam):
        out = [[M[i][j] % MOD for j in range(n2)] for i in range(n2)]
        lm = lam % MOD
        for i in range(n2):
            out[i][i] = (out[i][i] - lm) % MOD
        return out
    lams = sorted({l0, l1, l2, l3})
    acc = shift(P, lams[0])
    for lv in lams[1:]:
        acc = mat_mul_mod(acc, shift(P, lv), MOD)
    assert all(acc[i][j] == 0 for i in range(n2) for j in range(n2))

    # Check exact nullity = multiplicity for every distinct eigenvalue of P!
    exp_mult = {}
    for lv, ml in [(l0, 1), (l1, 2 * n - 2), (l2, (n - 1) * (n - 2) // 2), (l3, n * (n - 1) // 2)]:
        exp_mult[lv] = exp_mult.get(lv, 0) + ml
    for lv, ml in exp_mult.items():
        assert n2 - rank_mod(shift(P, lv), MOD) == ml, (n, lv, ml)

    # Verify Step 4: D_H A_- D_H + I = eq (4) == eq (5), and exact spectrum of A_-^2!
    At = [[(H[p // n][p % n] * Am[p][q] * H[q // n][q % n]) for q in range(n2)] for p in range(n2)]
    for p in range(n2):
        i, j = divmod(p, n)
        for q in range(n2):
            ip, jp = divmod(q, n)
            Wpq = H[ip][j] * H[ip][jp]
            Wtpq = H[i][j] * H[i][jp]
            jc = 1 if j == jp else 0
            cj = (H[i][j] * H[i][jp]) if i == ip else 0
            eq4 = jc + cj - (Wpq + Wtpq) // 2
            assert At[p][q] + (1 if p == q else 0) == eq4

    # Verify exact quadratic annihilation of A_- (over Z, eliminating sqrt(n)!):
    # A_- has eigenvalues -1 (mult n(n-2)), and roots of:
    # (lam + 1 - (n/2)) = +- (n-2)/2 * sqrt(n)  <=>  (2*lam + 2 - n)^2 = n*(n - 2)^2
    # <=> 4*lam^2 + 4*(2 - n)*lam + (2 - n)^2 - n*(n - 2)^2 = 0
    # <=> 4*lam^2 - 4*(n - 2)*lam - (n - 1)*(n - 2)^2 = 0!
    # Check: sum of roots = n - 2 = (-(n-2)(sqrt(n)-1) + (n-2)(sqrt(n)+1))/2!
    #        prod of roots = -((n-2)^2 (n-1))/4!
    Qmat = [[0] * n2 for _ in range(n2)]
    At2 = mat_mul_int(At, At)
    for p in range(n2):
        for q in range(n2):
            Qmat[p][q] = 4 * At2[p][q] - 4 * (n - 2) * At[p][q] - ((n - 1) * (n - 2) ** 2 if p == q else 0)
    # Check (At + I) * Qmat == 0 over Z!
    AtI = [[At[p][q] + (1 if p == q else 0) for q in range(n2)] for p in range(n2)]
    ann = mat_mul_int(AtI, Qmat)
    assert all(ann[p][q] == 0 for p in range(n2) for q in range(n2))
    # Exact rank/nullity checks (for n=4, lambda=-1 overlaps with -((4-2)(2-1))/2 = -1 -> mult 8+4=12!)
    assert sum(At[p][p] for p in range(n2)) == -n * (n - 2) + n * (n - 2)
    assert sum(At[p][p] for p in range(n2)) == 0
    tr_At2 = sum(At2[p][p] for p in range(n2))
    # Expected tr(At^2) = n(n-2) * 1 + n * ((n-2)^2/4) * ((sqrt(n)-1)^2 + (sqrt(n)+1)^2)
    #                   = n(n-2) + n * ((n-2)^2/2) * (n + 1)
    exp_tr_At2 = n * (n - 2) + n * ((n - 2) ** 2) * (n + 1) // 2
    assert tr_At2 == exp_tr_At2, (n, tr_At2, exp_tr_At2)
    # Exact nullity of At + I and Qmat over F_p
    null_AtI = n2 - rank_mod(AtI, MOD)
    null_Q = n2 - rank_mod(Qmat, MOD)
    if n == 4:
        assert null_AtI == 12 and null_Q == 16
    else:
        assert null_AtI == n * (n - 2) and null_Q == 2 * n

    # Check exact tr(At^3) (distinguishes sign of eigenvalues in Q(sqrt(n))!)
    At3 = mat_mul_int(At2, At)
    tr_At3 = sum(At3[p][p] for p in range(n2))
    # Let r1 = -(n-2)(s-1)/2, r2 = (n-2)(s+1)/2 (s=sqrt(n))
    # r1 + r2 = n-2, r1*r2 = -(n-2)^2*(n-1)/4
    # r1^3 + r2^3 = (r1+r2)^3 - 3 r1 r2 (r1+r2) = (n-2)^3 + 3/4 (n-2)^3 (n-1) = (n-2)^3 * (3n+1)/4
    exp_tr_At3 = -n * (n - 2) + n * ((n - 2) ** 3) * (3 * n + 1) // 4
    assert tr_At3 == exp_tr_At3, (n, tr_At3, exp_tr_At3)

    # Check total degree of chi_S(t) = 4 n^2
    assert 2 * (1 + (2 * n - 2) + (n - 1) * (n - 2) // 2 + n * (n - 1) // 2 + n * (n - 2) + 2 * n) == 4 * n2


def make_inequiv_h16():
    """Return 2 pairwise inequivalent H_16 matrices (Sylvester + row/col-switched non-Sylvester)."""
    H_syl = sylvester(4)
    # Swap 2x2 block signs on bottom-right 4x4 of normalized H_16 (gives inequivalent Hall class!)
    # Actually construct via switching one 4-row submatrix: take Sylvester H_16 and negate columns where rows 12..15 are constant?
    # Better: use the classic H_16 Class II obtained by negating entries in a 2x8 submatrix?
    # Simplest guaranteed non-Sylvester H_16: take H_2 x H_8 where H_8 is Sylvester, and switch rows 4..7 on cols 4..7!
    # Wait: verify quadrangle invariant q (# of quadruples of rows with identical inner-product profile / all agree on 0 or 8 cols, i.e., |{j : r_a r_b r_c r_d = 1}| in {0, 16})!
    def q_inv(H):
        n = len(H)
        cnt = 0
        for a in range(n):
            for b in range(a + 1, n):
                ab = [H[a][j] * H[b][j] for j in range(n)]
                for c in range(b + 1, n):
                    abc = [ab[j] * H[c][j] for j in range(n)]
                    for d in range(c + 1, n):
                        s = sum(abc[j] * H[d][j] for j in range(n))
                        if s == n or s == -n:
                            cnt += 1
        return cnt
    # Classic Hall H_16 Class II: replace rows 12..15? Actually in Sylvester H_16 = [[A, A], [A, -A]] with A=H_8,
    # replace bottom half with [[P A, -P A]] where P swaps two rows of A (Wait: row-perm doesn't change q).
    # Instead negate a subset of 4 columns in the bottom 8 rows? Better: use a cyclic permutation P on A's columns:
    # [[A, A], [A P, -A P]] is ALWAYS Hadamard! Because (AP)(AP)^T = AA^T = nI and A(AP)^T - A(AP)^T = 0!
    A = sylvester(3)
    # Shift columns of A by 1 cyclically (except col 0? any permutation P works!)
    perm = [1, 2, 3, 4, 5, 6, 7, 0]
    def perm_cols(M, pm):
        return [[row[pm[j]] for j in range(len(row))] for row in M]
    H_ii = [r + r for r in A] + [r + [-x for x in r] for r in perm_cols(A, perm)]
    H_iii = [r + r for r in A] + [r + [-x for x in r] for r in perm_cols(A, [0, 2, 3, 4, 5, 6, 7, 1])]
    # Actually check q_inv:
    qs = [(q_inv(H), H) for H in (H_syl, H_ii, H_iii)]
    distinct = {}
    for q, H in qs:
        distinct[q] = H
    return list(distinct.items())


def main():
    # 1. Raw U^3 from main.tex L199-203 on H_4 and H_8
    check_from_raw_U3(sylvester(2))
    check_from_raw_U3(sylvester(3))
    # 2. Closed-form block identities & exact spectrum/nullity/annihilation on Paley-12, H_16s, Paley-20
    H12 = paley_hadamard(11)
    verify_block_formulas_and_spectrum(H12)
    print("Paley-12 exact identities & spectrum OK")

    h16s = make_inequiv_h16()
    print(f"H_16 classes tested (by q invariant): {[q for q, _ in h16s]}")
    assert len(h16s) >= 2
    for q, H in h16s:
        verify_block_formulas_and_spectrum(H)
        print(f"  H_16 (q={q}) exact identities & spectrum OK")

    H20 = paley_hadamard(19)
    verify_block_formulas_and_spectrum(H20)
    print("Paley-20 exact identities & spectrum OK")
    print("PASS")


if __name__ == "__main__":
    main()
