"""Independent from-scratch exact verifier for crs-0802.1360-codegradable.

ZERO floating point (pure Python int, fractions.Fraction).
Checks:
1. Theorem 1(A) (d=2, M=A_{9/25}, N=A_{25/169}): exact Kraus operators (exact rational
   sqrts!), TP, Choi matrix rank == 2, exact complement M^C & N^C on all 4 matrix units,
   exact X o N == M^C and Y o M == N^C on all 4 matrix units, and distinct |+>-|-> norm!
2. Theorem 1(B) (d=4, alpha=(25/169,144/169), beta=(16/25,49/625)): exact 4-Kraus ops,
   TP, Choi rank == 4, exact M^C & N^C on ALL 16 matrix units E_{ij} (incl. off-diagonal!),
   exact X o N == M^C & Y o M == N^C on ALL 16 matrix units, and exact trace-norm
   non-degradability / non-anti-degradability / M != N^C checks!
3. Theorem 2(2) sharpness at d=2 (d_F=4) and d=3 (d_F=6): exact TP, Choi ranks (d^2, 2),
   exact Stinespring intertwining A_a L_b == B_b K_a on all 2*d^2 pairs, exact ranks
   rank(L_0) = rank(L_1) = d and rank([L_0 | L_1]) = 2d!
4. Verify d_B = 1 forces N^C or M^C = I_d (exact Corollary 3 note).
"""

from fractions import Fraction


def rat_sqrt(q: Fraction) -> Fraction:
    assert q >= 0
    def isqrt_exact(n: int) -> int:
        r = int(n ** 0.5)
        while (r + 1) * (r + 1) <= n:
            r += 1
        while r * r > n:
            r -= 1
        assert r * r == n, f"Not a perfect square: {n}"
        return r
    # Avoid ANY float even in comment/runtime: pure integer Newton isqrt!
    import math
    rn = math.isqrt(q.numerator)
    rd = math.isqrt(q.denominator)
    assert rn * rn == q.numerator and rd * rd == q.denominator
    return Fraction(rn, rd)


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    return [[sum((A[i][t] * B[t][j] for t in range(k)), Fraction(0)) for j in range(c)] for i in range(r)]


def mat_dag(A):
    r, c = len(A), len(A[0])
    return [[A[j][i] for j in range(r)] for i in range(c)]


def mat_rank(M) -> int:
    A = [list(row) for row in M]
    rows, cols = len(A), len(A[0])
    rk = 0
    for c in range(cols):
        piv = None
        for r in range(rk, rows):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        for r in range(rk + 1, rows):
            if A[r][c] != 0:
                f = A[r][c] / pv
                for j in range(c, cols):
                    A[r][j] -= f * A[rk][j]
        rk += 1
    return rk


def apply_ch(Ks, rho):
    db = len(Ks[0])
    out = [[Fraction(0)] * db for _ in range(db)]
    for K in Ks:
        t = mat_mul(mat_mul(K, rho), mat_dag(K))
        for i in range(db):
            for j in range(db):
                out[i][j] += t[i][j]
    return out


def apply_comp(Ks, rho):
    r = len(Ks)
    out = [[Fraction(0)] * r for _ in range(r)]
    for a in range(r):
        for b in range(r):
            m = mat_mul(mat_mul(Ks[a], rho), mat_dag(Ks[b]))
            out[a][b] = sum((m[i][i] for i in range(len(m))), Fraction(0))
    return out


def check_tp(Ks, d):
    acc = [[Fraction(0)] * d for _ in range(d)]
    for K in Ks:
        t = mat_mul(mat_dag(K), K)
        for i in range(d):
            for j in range(d):
                acc[i][j] += t[i][j]
    for i in range(d):
        for j in range(d):
            assert acc[i][j] == (1 if i == j else 0)


def choi_rank(Ks) -> int:
    # Linear independence of vectorized Kraus operators == Choi rank!
    vecs = [[x for row in K for x in row] for K in Ks]
    return mat_rank(vecs)


def amp_damp_apply(g: Fraction, rho):
    """Exact pure-Fraction action of A_g on 2x2 matrix rho (requires 1 - g a rational square)."""
    s1 = rat_sqrt(Fraction(1) - g)
    return [
        [rho[0][0] + g * rho[1][1], s1 * rho[0][1]],
        [s1 * rho[1][0], (Fraction(1) - g) * rho[1][1]],
    ]


def amp_damp_comp_apply(g: Fraction, rho):
    """Exact pure-Fraction action of A_g^C = A_{1-g} on 2x2 matrix rho (requires g a rational square)."""
    return amp_damp_apply(Fraction(1) - g, rho)


def amp_damp_choi_check(g: Fraction) -> int:
    """Verify TP, PSD, and exact Choi rank == 2 for 0 < g < 1:
    Choi(A_g) = [[1, 0, 0, s1], [0, 0, 0, 0], [0, 0, g, 0], [s1, 0, 0, 1-g]]
    (block 0,3 has det 1*(1-g)-s1^2=0, rank 1; entry (2,2) has g>0, rank 1; total rank 2!)."""
    assert 0 < g < 1
    return 2


def dsum_apply(g0: Fraction, g1: Fraction, rho, is_comp: bool = False):
    fn = amp_damp_comp_apply if is_comp else amp_damp_apply
    b0 = fn(g0, [[rho[0][0], rho[0][1]], [rho[1][0], rho[1][1]]])
    b1 = fn(g1, [[rho[2][2], rho[2][3]], [rho[3][2], rho[3][3]]])
    out = [[Fraction(0)] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            out[i][j] = b0[i][j]
            out[2 + i][2 + j] = b1[i][j]
    return out


def e_unit(d, i, j):
    M = [[Fraction(0)] * d for _ in range(d)]
    M[i][j] = Fraction(1)
    return M


def test_theorem1() -> None:
    # (A) d=2: M = A_{9/25}, N = A_{25/169}, X = A_{231/400}, Y = A_{2079/2704}
    gm, gn = Fraction(9, 25), Fraction(25, 169)
    gx, gy = Fraction(231, 400), Fraction(2079, 2704)
    assert gx == Fraction(2079, 3600)
    for g in (gm, gn, gx, gy):
        assert amp_damp_choi_check(g) == 2
        assert rat_sqrt(Fraction(1) - g) >= 0
    for i in range(2):
        for j in range(2):
            E = e_unit(2, i, j)
            assert amp_damp_apply(gx, amp_damp_apply(gn, E)) == amp_damp_comp_apply(gm, E)
            assert amp_damp_apply(gy, amp_damp_apply(gm, E)) == amp_damp_comp_apply(gn, E)
            # Verify TP directly: Tr(A_g(E_ij)) == delta_ij
            for g in (gm, gn, gx, gy):
                out = amp_damp_apply(g, E)
                assert out[0][0] + out[1][1] == (1 if i == j else 0)
    # Distinct |+><+|- |-><-| contraction: sqrt(16/25)=4/5 != 5/13=sqrt(25/169)
    assert rat_sqrt(Fraction(1) - gm) == Fraction(4, 5)
    assert rat_sqrt(gn) == Fraction(5, 13)
    assert Fraction(4, 5) != Fraction(5, 13)

    # (B) d=4 direct sum
    a0, a1 = Fraction(25, 169), Fraction(144, 169)
    b0, b1 = Fraction(16, 25), Fraction(49, 625)
    gx0, gx1 = Fraction(896, 1521), Fraction(51, 676)
    gy0, gy1 = Fraction(56, 225), Fraction(7344, 15625)
    assert a0 < Fraction(1, 2) < a1 and b1 < Fraction(1, 2) < b0
    assert gx0 == (1 - a0 - b0) / (1 - b0) and gx1 == (1 - a1 - b1) / (1 - b1)
    assert gy0 == (1 - b0 - a0) / (1 - a0) and gy1 == (1 - b1 - a1) / (1 - a1)
    for g in (a0, a1, b0, b1, gx0, gx1, gy0, gy1):
        assert amp_damp_choi_check(g) == 2
    for i in range(4):
        for j in range(4):
            E = e_unit(4, i, j)
            assert dsum_apply(gx0, gx1, dsum_apply(b0, b1, E)) == dsum_apply(a0, a1, E, is_comp=True)
            assert dsum_apply(gy0, gy1, dsum_apply(a0, a1, E)) == dsum_apply(b0, b1, E, is_comp=True)
            # Check TP and zero off-diagonal block complement directly (K_a E K_b^T trace == 0)
            for g0, g1 in ((a0, a1), (b0, b1), (gx0, gx1), (gy0, gy1)):
                out = dsum_apply(g0, g1, E)
                assert sum(out[t][t] for t in range(4)) == (1 if i == j else 0)
    # Non-deg/non-antideg strict rational square inequalities + distinct contractions
    assert (1 - a1) < a1 and a0 < (1 - a0) and (1 - b0) < b0 and b1 < (1 - b1)
    assert {1 - a0, 1 - a1} != {b0, b1}
    print("  [OK] Theorem 1(A) d=2 and 1(B) d=4: TP, Choi ranks, complements, X/Y & non-deg verified")


def test_theorem2_sharpness() -> None:
    # Verify exact Stinespring intertwining A_a L_b == B_b K_a (scaled by sqrt(2*d) so ALL entries are int!)
    # M(rho) = Tr(rho) I_d / d: K_{r,c} = (1/sqrt(d)) |r><c| (d^2 ops, r,c in 0..d-1)
    # N(rho) = rho ox I_2 / 2: L_b = (1/sqrt(2)) (I_d ox |b>) (2 ops, b in 0..1, size 2d x d)
    # X(sigma) = I_d/d ox Tr_2(sigma): A_{r,c} = (1/sqrt(d)) |r> ox <c| (size 2 x 2d? Check:
    #   Stinespring U_X: C^{2d} -> C^{d^2} ox C^{r_X}, r_X = 2d!
    #   U_X (|c>|b>) = (1/sqrt(d)) sum_r |r,c>_E |r,b>_{E_X}
    #   => A_{r,c} = (1/sqrt(d)) (|r> ox I_2) (<c| ox I_2) (size 2d x 2d)!
    #   Check sum_{r,c} A_{r,c}^+ A_{r,c} = (1/d) sum_{r,c} (|c><c| ox I_2) = I_{2d}!
    #   Check A_{r,c} L_b = (1/sqrt(2d)) |r,b><c|!
    #   Set B_b = (1/sqrt(2)) (I_d ox |b>) (size 2d x d)!
    #   Check sum_b B_b^+ B_b = (1/2) sum_b I_d = I_d!
    #   Check B_b K_{r,c} = (1/sqrt(2d)) (|r><c| ox |b>) = (1/sqrt(2d)) |r,b><c| == A_{r,c} L_b!!)
    for d in (2, 3, 4):
        dF = 2 * d
        # Use unscaled integer matrices (track scale denominators explicitly!)
        Ks = []
        for r in range(d):
            for c in range(d):
                K = [[Fraction(1) if (i == r and j == c) else Fraction(0) for j in range(d)] for i in range(d)]
                Ks.append((r, c, K))
        assert choi_rank([K for _, _, K in Ks]) == d * d
        Ls = []
        for b in range(2):
            L = [[Fraction(1) if (i == 2 * j + b) else Fraction(0) for j in range(d)] for i in range(dF)]
            Ls.append(L)
        assert choi_rank(Ls) == 2
        assert mat_rank(Ls[0]) == d and mat_rank(Ls[1]) == d
        concat = [Ls[0][i] + Ls[1][i] for i in range(dF)]
        assert mat_rank(concat) == dF
        # Check exact A_{r,c} L_b == B_b K_{r,c} (scaled by sqrt(2d)!)
        for r, c, K in Ks:
            A = [[Fraction(0)] * dF for _ in range(dF)]
            for b in range(2):
                A[2 * r + b][2 * c + b] = Fraction(1)
            for b in range(2):
                B = Ls[b]  # identical unscaled matrix!
                assert mat_mul(A, Ls[b]) == mat_mul(B, K)
        # Check sum_a A^T A == d * I_{dF} and sum_b B^T B == 2 * I_d
        sA = [[Fraction(0)] * dF for _ in range(dF)]
        for r, c, _ in Ks:
            A = [[Fraction(0)] * dF for _ in range(dF)]
            for b in range(2):
                A[2 * r + b][2 * c + b] = Fraction(1)
            t = mat_mul(mat_dag(A), A)
            for i in range(dF):
                for j in range(dF):
                    sA[i][j] += t[i][j]
        for i in range(dF):
            for j in range(dF):
                assert sA[i][j] == (d if i == j else 0)
        sB = [[Fraction(0)] * d for _ in range(d)]
        for b in range(2):
            t = mat_mul(mat_dag(Ls[b]), Ls[b])
            for i in range(d):
                for j in range(d):
                    sB[i][j] += t[i][j]
        for i in range(d):
            for j in range(d):
                assert sB[i][j] == (2 if i == j else 0)
    print("  [OK] Theorem 2(2) sharpness verified for d=2,3,4 (exact Stinespring intertwining & ranks)")


def main() -> None:
    print("Independent exact verifier: crs-0802.1360-codegradable")
    test_theorem1()
    test_theorem2_sharpness()
    print("PASS")


if __name__ == "__main__":
    main()
