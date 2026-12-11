"""Exact stdlib verifier for Theorem 1 (Simple 2Q1CA == General 2Q1CA).

Verifies the constructive 28-phase simple 2Q1CA compiler from PROOF.md using
pure exact arithmetic over Q(i, sqrt(D)) built solely from Python stdlib
int and fractions.Fraction (no float, complex, '/', '**', pow, or random).

Test suite:
  1. Machine 1: 4-state entangled Q(i) general 2Q1CA exercising nontrivial
     K_sigma (bandwidth 2 in a + nontrivial window defect G_{sigma,win}),
     s-dependent local F_0 (bandwidth 0 in b at a = 0), and nontrivial W, over
     w in {"^$", "^a$", "^ab$", "^aba$"} (m = 2, 3, 4, 5).
  2. Machine 2: 2-state genuinely non-separable 2Q1CA over Q(i, sqrt(18241))
     built from the M-QSP non-factorable 2D paraunitary matrix W_Nemeth(z1, z2)
     (Nemeth et al. 2023; Ito et al. 2024), verifying exact compilation via
     counter parity coarse-graining (a = 2*a_tilde + r) and Lemma 3 (d = 2 -> 0)
     over w in {"^$", "^a$", "^ab$"} (m = 2, 3, 4).
  3. Machine 3: Edge-case general 2Q1CA with empty input alphabet Sigma = {}
     and q_0 in Q_acc over Q(i), verifying exact compilation and measure-many
     probabilities on w = "^$" (m = 2).
  4. Machine 4: 4-state entangled Q(i) general 2Q1CA exercising genuine
     bandwidth-2 F_0 (H0_poly nonzero at all 5 degrees {-2, -1, 0, 1, 2} and
     all 4 Stage 2 projections Rs_H0 strictly nontrivial: R != 0, R != I),
     plus nontrivial K_sigma and W, over w in {"^$", "^a$", "^ab$", "^aba$"}.
"""

from fractions import Fraction


F0 = Fraction(0, 1)
F1 = Fraction(1, 1)


def frac_inv(x):
    if x == F0:
        raise ZeroDivisionError("exact Fraction inversion of zero")
    return Fraction(x.denominator, x.numerator)


class Num:
    """Exact element (a + b*i) + (c + d*i)*sqrt(D) with a,b,c,d in Fraction."""

    __slots__ = ("a", "b", "c", "d")
    D = 1

    def __init__(self, a=F0, b=F0, c=F0, d=F0):
        self.a = a if type(a) is Fraction else Fraction(a)
        self.b = b if type(b) is Fraction else Fraction(b)
        self.c = c if type(c) is Fraction else Fraction(c)
        self.d = d if type(d) is Fraction else Fraction(d)

    def __add__(self, o):
        sa, sb, sc, sd = self.a, self.b, self.c, self.d
        if not (sa or sb or sc or sd):
            return o
        oa, ob, oc, od = o.a, o.b, o.c, o.d
        if not (oa or ob or oc or od):
            return self
        r = object.__new__(Num)
        r.a = sa + oa
        r.b = sb + ob
        r.c = sc + oc if (sc or oc) else F0
        r.d = sd + od if (sd or od) else F0
        return r

    def __sub__(self, o):
        oa, ob, oc, od = o.a, o.b, o.c, o.d
        if not (oa or ob or oc or od):
            return self
        sa, sb, sc, sd = self.a, self.b, self.c, self.d
        r = object.__new__(Num)
        r.a = sa - oa
        r.b = sb - ob
        r.c = sc - oc if (sc or oc) else F0
        r.d = sd - od if (sd or od) else F0
        return r

    def __neg__(self):
        r = object.__new__(Num)
        r.a = -self.a
        r.b = -self.b
        r.c = -self.c if self.c else F0
        r.d = -self.d if self.d else F0
        return r

    def __mul__(self, o):
        sa, sb, sc, sd = self.a, self.b, self.c, self.d
        oa, ob, oc, od = o.a, o.b, o.c, o.d
        r = object.__new__(Num)
        if not (sc or sd or oc or od):
            r.a = sa * oa - sb * ob
            r.b = sa * ob + sb * oa
            r.c = F0
            r.d = F0
            return r
        D = Num.D
        r.a = sa * oa - sb * ob + D * (sc * oc - sd * od)
        r.b = sa * ob + sb * oa + D * (sc * od + sd * oc)
        r.c = sa * oc - sb * od + sc * oa - sd * ob
        r.d = sa * od + sb * oc + sc * ob + sd * oa
        return r

    def conj(self):
        r = object.__new__(Num)
        r.a = self.a
        r.b = -self.b if self.b else F0
        r.c = self.c
        r.d = -self.d if self.d else F0
        return r

    def is_zero(self):
        return not (self.a or self.b or self.c or self.d)

    def inv(self):
        n1 = self * self.conj()
        assert n1.b == F0 and n1.d == F0
        x, y = n1.a, n1.c
        denom = x * x - Num.D * y * y
        assert denom != F0
        inv_d = frac_inv(denom)
        return self.conj() * Num(x * inv_d, F0, -y * inv_d, F0)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b and self.c == o.c and self.d == o.d


ZERO = Num(F0, F0, F0, F0)
ONE = Num(F1, F0, F0, F0)


def mat_zero(r, c):
    return [[ZERO] * c for _ in range(r)]


def mat_eye(n):
    M = mat_zero(n, n)
    for i in range(n):
        M[i][i] = ONE
    return M


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A, B):
    r, k, c = len(A), len(B), len(B[0])
    out = mat_zero(r, c)
    B_nz = [[(j, B[t][j]) for j in range(c) if not B[t][j].is_zero()] for t in range(k)]
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a.is_zero():
                continue
            for j, b in B_nz[t]:
                oi[j] = oi[j] + a * b
    return out


def mat_adj(A):
    r, c = len(A), len(A[0])
    return [[A[j][i].conj() for j in range(r)] for i in range(c)]


def mat_is_zero(A):
    return all(x.is_zero() for row in A for x in row)


def mat_eq(A, B):
    return all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0])))


def mat_inv(A):
    n = len(A)
    aug = [A[i][:] + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if not aug[r][col].is_zero())
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = aug[col][col].inv()
        aug[col] = [x * inv_p for x in aug[col]]
        for r in range(n):
            if r != col and not aug[r][col].is_zero():
                f = aug[r][col]
                aug[r] = [aug[r][j] - f * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def proj_im_exact(M):
    """Lemma 2(1): Field-preserving orthogonal projection Q = B (B^H B)^{-1} B^H."""
    r, c = len(M), len(M[0])
    A = [row[:] for row in M]
    piv_cols = []
    row = 0
    for col in range(c):
        piv = None
        for i in range(row, r):
            if not A[i][col].is_zero():
                piv = i
                break
        if piv is None:
            continue
        piv_cols.append(col)
        A[row], A[piv] = A[piv], A[row]
        inv_p = A[row][col].inv()
        A[row] = [x * inv_p for x in A[row]]
        for i in range(r):
            if i != row and not A[i][col].is_zero():
                f = A[i][col]
                A[i] = [A[i][j] - f * A[row][j] for j in range(c)]
        row += 1
    if not piv_cols:
        return mat_zero(r, r), 0
    B = [[M[i][j] for j in piv_cols] for i in range(r)]
    Bh = mat_adj(B)
    G_inv = mat_inv(mat_mul(Bh, B))
    Q = mat_mul(mat_mul(B, G_inv), Bh)
    assert mat_eq(Q, mat_adj(Q)) and mat_eq(mat_mul(Q, Q), Q)
    assert mat_eq(mat_mul(Q, M), M)
    return Q, len(piv_cols)


def poly_mul(A, B):
    res = {}
    for da, Ma in A.items():
        for db, Mb in B.items():
            d = da + db
            P = mat_mul(Ma, Mb)
            res[d] = mat_add(res[d], P) if d in res else P
    return {d: M for d, M in res.items() if not mat_is_zero(M)}


def poly_adj(A):
    return {-d: mat_adj(M) for d, M in A.items()}


def poly_eq(A, B):
    keys = set(A.keys()) | set(B.keys())
    if not keys:
        return True
    n = len(next(iter((A or B).values())))
    Z = mat_zero(n, n)
    return all(mat_eq(A.get(k, Z), B.get(k, Z)) for k in keys)


def factor_1d_exact(L, a_min, b_max, n):
    """Lemma 2(2): Factor L(z) = z^{a_min} prod_{j=0}^{r-1} ((I-Q_j)+Q_j z) V0."""
    I = mat_eye(n)
    N = {d - a_min: M for d, M in L.items() if not mat_is_zero(M)}
    r = b_max - a_min
    Qs = []
    for step in range(r, 0, -1):
        Nr = N.get(step, mat_zero(n, n))
        Q, _ = proj_im_exact(Nr)
        Qs.append(Q)
        N = poly_mul({-1: Q, 0: mat_sub(I, Q)}, N)
        assert all(0 <= d <= step - 1 for d in N)
    V0 = N.get(0, mat_zero(n, n))
    assert mat_eq(mat_mul(mat_adj(V0), V0), I)
    # Exact symbolic Laurent polynomial reconstruction check
    rec = {0: V0}
    for Q in reversed(Qs):
        rec = poly_mul({0: mat_sub(I, Q), 1: Q}, rec)
    rec = {d + a_min: M for d, M in rec.items()}
    assert poly_eq(rec, L)
    return Qs, V0


def diag_proj_exact(P, d_max, n):
    """Lemma 3: Diagonalize Laurent projection P(z) = U(z) P0 U(z)*."""
    I = mat_eye(n)
    cur = {d: M for d, M in P.items() if not mat_is_zero(M)}
    Pis = []
    for d in range(d_max, 0, -1):
        Pd = cur.get(d, mat_zero(n, n))
        Pi, _ = proj_im_exact(Pd)
        Pis.append(Pi)
        D = {-1: Pi, 0: mat_sub(I, Pi)}
        cur = poly_mul(poly_mul(D, cur), poly_adj(D))
        assert all(-d + 1 <= k <= d - 1 for k in cur)
    P0 = cur.get(0, mat_zero(n, n))
    assert mat_eq(P0, mat_adj(P0)) and mat_eq(mat_mul(P0, P0), P0)
    # Exact symbolic Laurent polynomial reconstruction check
    U = {0: I}
    for Pi in reversed(Pis):
        U = poly_mul({0: mat_sub(I, Pi), 1: Pi}, U)
    rec = poly_mul(poly_mul(U, {0: P0}), poly_adj(U))
    assert poly_eq(rec, P)
    return Pis, P0


def check_wfc_1_to_13(delta, Q_size, Gamma):
    """Check all 13 local well-formedness conditions (1)-(13) of Definition.tex."""
    I = mat_eye(Q_size)
    Z = mat_zero(Q_size, Q_size)

    def A(sig, s, c, d):
        return delta[(sig, s, c, d)]

    def sum_m(ms):
        out = mat_zero(Q_size, Q_size)
        for m in ms:
            out = mat_add(out, m)
        return out

    # (1)
    for sig in Gamma:
        for s in (0, 1):
            S1 = sum_m(
                mat_mul(mat_adj(A(sig, s, c, d)), A(sig, s, c, d))
                for c in (-1, 0, 1)
                for d in (-1, 0, 1)
            )
            assert mat_eq(S1, I), "WFC (1) failed"
    # (2), (3)
    for s1 in Gamma:
        for s2 in Gamma:
            for s in (0, 1):
                S2 = sum_m(
                    mat_add(
                        mat_mul(mat_adj(A(s1, s, c, -1)), A(s2, s, c, 0)),
                        mat_mul(mat_adj(A(s1, s, c, 0)), A(s2, s, c, 1)),
                    )
                    for c in (-1, 0, 1)
                )
                assert mat_eq(S2, Z), "WFC (2) failed"
                S3 = sum_m(
                    mat_mul(mat_adj(A(s1, s, c, -1)), A(s2, s, c, 1))
                    for c in (-1, 0, 1)
                )
                assert mat_eq(S3, Z), "WFC (3) failed"
    # (4), (9)
    for sig in Gamma:
        for sa in (0, 1):
            for sb in (0, 1):
                S4 = sum_m(
                    mat_add(
                        mat_mul(mat_adj(A(sig, sa, -1, d)), A(sig, sb, 0, d)),
                        mat_mul(mat_adj(A(sig, sa, 0, d)), A(sig, sb, 1, d)),
                    )
                    for d in (-1, 0, 1)
                )
                assert mat_eq(S4, Z), "WFC (4) failed"
                S9 = sum_m(
                    mat_mul(mat_adj(A(sig, sa, -1, d)), A(sig, sb, 1, d))
                    for d in (-1, 0, 1)
                )
                assert mat_eq(S9, Z), "WFC (9) failed"
    # (5)-(8), (10)-(13)
    for sig1 in Gamma:
        for sig2 in Gamma:
            for sa in (0, 1):
                for sb in (0, 1):
                    S5 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, c1, d1)), A(sig2, sb, c2, d2))
                        for c1, c2 in ((-1, 0), (0, 1))
                        for d1, d2 in ((-1, 0), (0, 1))
                    )
                    assert mat_eq(S5, Z), "WFC (5) failed"
                    S6 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, c1, d1)), A(sig2, sb, c2, d2))
                        for c1, c2 in ((-1, 0), (0, 1))
                        for d1, d2 in ((1, 0), (0, -1))
                    )
                    assert mat_eq(S6, Z), "WFC (6) failed"
                    S7 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, c1, -1)), A(sig2, sb, c2, 1))
                        for c1, c2 in ((-1, 0), (0, 1))
                    )
                    assert mat_eq(S7, Z), "WFC (7) failed"
                    S8 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, c1, 1)), A(sig2, sb, c2, -1))
                        for c1, c2 in ((-1, 0), (0, 1))
                    )
                    assert mat_eq(S8, Z), "WFC (8) failed"
                    S10 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, -1, d1)), A(sig2, sb, 1, d2))
                        for d1, d2 in ((-1, 0), (0, 1))
                    )
                    assert mat_eq(S10, Z), "WFC (10) failed"
                    S11 = sum_m(
                        mat_mul(mat_adj(A(sig1, sa, -1, d1)), A(sig2, sb, 1, d2))
                        for d1, d2 in ((1, 0), (0, -1))
                    )
                    assert mat_eq(S11, Z), "WFC (11) failed"
                    assert mat_eq(
                        mat_mul(mat_adj(A(sig1, sa, -1, -1)), A(sig2, sb, 1, 1)), Z
                    ), "WFC (12) failed"
                    assert mat_eq(
                        mat_mul(mat_adj(A(sig1, sa, -1, 1)), A(sig2, sb, 1, -1)), Z
                    ), "WFC (13) failed"


def compile_to_simple_2q1ca(delta, Q_size, Gamma, sig0):
    """Compile any well-formed general 2Q1CA into the 28-phase simple 2Q1CA M'."""
    Q2 = 2 * Q_size
    QW = 8 * Q_size
    I_Q = mat_eye(Q_size)
    I_2Q = mat_eye(Q2)
    I_QW = mat_eye(QW)
    W_NEG, W_ZERO, W_POS, W_INF = 0, 1, 2, 3

    def idx(q, r, wi):
        return wi * Q2 + r * Q_size + q

    def sum_m(ms, n):
        out = mat_zero(n, n)
        for m in ms:
            out = mat_add(out, m)
        return out

    # Lemma 1 & Stage 1: T_sigma and G_{sigma, win} for every sigma in Gamma
    T_fac = {}
    G_win_mat = {}
    for sig in Gamma:
        T_poly = {}
        for k in range(-2, 3):
            M = sum_m(
                (
                    mat_mul(mat_adj(delta[(sig0, 1, c1, d)]), delta[(sig, 1, c1 + k, d)])
                    for c1 in (-1, 0, 1)
                    for d in (-1, 0, 1)
                    if -1 <= c1 + k <= 1
                ),
                Q_size,
            )
            if not mat_is_zero(M):
                T_poly[k] = M
        # Coarse-grain T_sigma to T_tilde_sigma(zt1) with powers in {-1, 0, +1}
        Tt_poly = {}
        for d_zt in (-1, 0, 1):
            M = mat_zero(Q2, Q2)
            for r in (0, 1):
                for k in range(-2, 3):
                    if k not in T_poly:
                        continue
                    if (r + k) // 2 == d_zt:
                        r1 = (r + k) % 2
                        Tk = T_poly[k]
                        for q1 in range(Q_size):
                            for q2 in range(Q_size):
                                M[r1 * Q_size + q1][r * Q_size + q2] = (
                                    M[r1 * Q_size + q1][r * Q_size + q2] + Tk[q1][q2]
                                )
            if not mat_is_zero(M):
                Tt_poly[d_zt] = M
        Qs_T, V0_T = factor_1d_exact(Tt_poly, -1, 1, Q2)
        T_fac[sig] = (Qs_T, V0_T)

        # G_sigma = T_sigma^H K_sigma on window a in {-2, -1, 0, 1, 2, 3}
        Gmat = mat_eye(QW)

        def K_block(a1, a2):
            k = a1 - a2
            if k < -2 or k > 2:
                return mat_zero(Q_size, Q_size)
            s1 = 0 if a1 == 0 else 1
            s2 = 0 if a2 == 0 else 1
            return sum_m(
                (
                    mat_mul(mat_adj(delta[(sig0, s1, c1, d)]), delta[(sig, s2, c1 + k, d)])
                    for c1 in (-1, 0, 1)
                    for d in (-1, 0, 1)
                    if -1 <= c1 + k <= 1
                ),
                Q_size,
            )

        for a2 in range(-2, 4):
            w2, r2 = a2 // 2, a2 % 2
            wi2 = w2 + 1
            for a1 in range(-5, 6):
                B = sum_m(
                    (
                        mat_mul(
                            mat_adj(T_poly.get(a3 - a1, mat_zero(Q_size, Q_size))),
                            K_block(a3, a2),
                        )
                        for a3 in range(-4, 6)
                    ),
                    Q_size,
                )
                if -2 <= a1 <= 3:
                    w1, r1 = a1 // 2, a1 % 2
                    wi1 = w1 + 1
                    for q1 in range(Q_size):
                        for q2 in range(Q_size):
                            Gmat[idx(q1, r1, wi1)][idx(q2, r2, wi2)] = B[q1][q2]
                else:
                    assert mat_is_zero(B), "G_sigma leaked outside window"
        assert mat_eq(mat_mul(mat_adj(Gmat), Gmat), I_QW)
        G_win_mat[sig] = Gmat

    # Lemma 1 & Stage 2: H_0(z2) on a = 0
    H0_poly = {}
    for k in range(-2, 3):
        M = sum_m(
            (
                mat_mul(mat_adj(delta[(sig0, 1, c, d1)]), delta[(sig0, 0, c, d1 + k)])
                for c in (-1, 0, 1)
                for d1 in (-1, 0, 1)
                if -1 <= d1 + k <= 1
            ),
            Q_size,
        )
        if not mat_is_zero(M):
            H0_poly[k] = M
    Rs_H0, V0_H0 = factor_1d_exact(H0_poly, -2, 2, Q_size)

    # Lemma 4 & Stage 3: Coarse-grained 2D paraunitary factorization of W
    A_z2 = {-1: {}, 0: {}, 1: {}}
    for c in (-1, 0, 1):
        for d in (-1, 0, 1):
            M = delta[(sig0, 1, c, d)]
            if not mat_is_zero(M):
                A_z2[c][d] = M

    def block2(M00, M01, M10, M11):
        res = {}
        for d in set(M00) | set(M01) | set(M10) | set(M11):
            Z = mat_zero(Q_size, Q_size)
            B00, B01 = M00.get(d, Z), M01.get(d, Z)
            B10, B11 = M10.get(d, Z), M11.get(d, Z)
            M = [B00[i] + B01[i] for i in range(Q_size)] + [
                B10[i] + B11[i] for i in range(Q_size)
            ]
            if not mat_is_zero(M):
                res[d] = M
        return res

    C0 = block2(A_z2[0], A_z2[-1], A_z2[-1], {})
    C1 = block2({}, A_z2[1], A_z2[1], A_z2[0])
    # Verify C0* C1 == 0 and C0* C0 + C1* C1 == I identically
    assert poly_eq(poly_mul(poly_adj(C0), C1), {})
    assert poly_eq(
        {
            d: mat_add(
                poly_mul(poly_adj(C0), C0).get(d, mat_zero(Q2, Q2)),
                poly_mul(poly_adj(C1), C1).get(d, mat_zero(Q2, Q2)),
            )
            for d in set(poly_mul(poly_adj(C0), C0)) | set(poly_mul(poly_adj(C1), C1))
        },
        {0: I_2Q},
    )
    M1 = {}
    for d in set(C0) | set(C1):
        M = mat_add(C0.get(d, mat_zero(Q2, Q2)), C1.get(d, mat_zero(Q2, Q2)))
        if not mat_is_zero(M):
            M1[d] = M
    P_z2 = poly_mul(poly_adj(C1), C1)
    assert poly_eq(poly_mul(P_z2, P_z2), P_z2)
    Pis, P0 = diag_proj_exact(P_z2, 2, Q2)
    Gammas, V0_M1 = factor_1d_exact(M1, -1, 1, Q2)

    # Lemma 5: Build the 28-phase simple 2Q1CA unitary blocks and shifts
    def swap_w(w1, w2, only_r0=False):
        M = mat_eye(QW)
        for r in (0, 1):
            if only_r0 and r != 0:
                continue
            for q in range(Q_size):
                i1, i2 = idx(q, r, w1), idx(q, r, w2)
                M[i1][i1] = ZERO
                M[i2][i2] = ZERO
                M[i1][i2] = ONE
                M[i2][i1] = ONE
        return M

    def inv_inf0(Proj2Q):
        M = mat_eye(QW)
        ImP = mat_sub(I_2Q, Proj2Q)
        for u in range(Q2):
            for v in range(Q2):
                r1, q1 = u // Q_size, u % Q_size
                r2, q2 = v // Q_size, v % Q_size
                i_inf, j_inf = idx(q1, r1, W_INF), idx(q2, r2, W_INF)
                i_z, j_z = idx(q1, r1, W_ZERO), idx(q2, r2, W_ZERO)
                M[i_inf][j_inf] = ImP[u][v]
                M[i_inf][j_z] = Proj2Q[u][v]
                M[i_z][j_inf] = Proj2Q[u][v]
                M[i_z][j_z] = ImP[u][v]
        return M

    def lift_inf(U2Q):
        M = mat_eye(QW)
        for u in range(Q2):
            for v in range(Q2):
                r1, q1 = u // Q_size, u % Q_size
                r2, q2 = v // Q_size, v % Q_size
                M[idx(q1, r1, W_INF)][idx(q2, r2, W_INF)] = U2Q[u][v]
        return M

    def inv_r0_0pos(ProjQ):
        M = mat_eye(QW)
        ImP = mat_sub(I_Q, ProjQ)
        for q1 in range(Q_size):
            for q2 in range(Q_size):
                i0, j0 = idx(q1, 0, W_ZERO), idx(q2, 0, W_ZERO)
                ip, jp = idx(q1, 0, W_POS), idx(q2, 0, W_POS)
                M[i0][j0] = ImP[q1][q2]
                M[i0][jp] = ProjQ[q1][q2]
                M[ip][j0] = ProjQ[q1][q2]
                M[ip][jp] = ImP[q1][q2]
        return M

    def lift_r0_0(UQ):
        M = mat_eye(QW)
        for q1 in range(Q_size):
            for q2 in range(Q_size):
                M[idx(q1, 0, W_ZERO)][idx(q2, 0, W_ZERO)] = UQ[q1][q2]
        return M

    K = 28
    sw_inf_0 = swap_w(W_INF, W_ZERO)
    sw_inf_p = swap_w(W_INF, W_POS)
    sw_inf_m = swap_w(W_INF, W_NEG)
    sw_r0_inf_0 = swap_w(W_INF, W_ZERO, only_r0=True)

    IR = [inv_r0_0pos(R) for R in Rs_H0]
    LVH0 = lift_r0_0(V0_H0)
    IPi1, IPi2 = inv_inf0(Pis[0]), inv_inf0(Pis[1])
    IP0 = inv_inf0(P0)
    IGam1, IGam2 = inv_inf0(Gammas[0]), inv_inf0(Gammas[1])
    LVM1 = lift_inf(V0_M1)

    V13_0 = mat_mul(IR[3], mat_mul(LVH0, sw_r0_inf_0))
    V13_1 = mat_mul(IR[3], LVH0)
    V14 = mat_mul(IR[2], IR[3])
    V15 = mat_mul(IR[1], IR[2])
    V16 = mat_mul(IR[0], IR[1])
    V17 = IR[0]
    V20 = IPi1
    V21 = mat_mul(IPi2, IPi1)
    V22 = mat_mul(IP0, IPi2)
    V23 = mat_mul(IPi2, IP0)
    V24 = mat_mul(IPi1, IPi2)
    V25 = mat_mul(IGam2, mat_mul(LVM1, IPi1))
    V26 = mat_mul(IGam1, IGam2)
    V27 = IGam1

    V_phase = {}
    for sig in Gamma:
        IT1, IT2 = inv_inf0(T_fac[sig][0][0]), inv_inf0(T_fac[sig][0][1])
        LVT0 = lift_inf(T_fac[sig][1])
        V10_s = mat_mul(IT2, LVT0)
        V11_s = mat_mul(IT1, IT2)
        V12_s = IT1
        for s in (0, 1):
            V_phase[(0, sig, s)] = sw_inf_0 if s == 0 else I_QW
            V_phase[(1, sig, s)] = sw_inf_p if s == 0 else I_QW
            V_phase[(2, sig, s)] = I_QW
            V_phase[(3, sig, s)] = sw_inf_m if s == 0 else I_QW
            V_phase[(4, sig, s)] = I_QW
            V_phase[(5, sig, s)] = G_win_mat[sig]
            V_phase[(6, sig, s)] = sw_inf_0 if s == 0 else I_QW
            V_phase[(7, sig, s)] = sw_inf_p if s == 0 else I_QW
            V_phase[(8, sig, s)] = I_QW
            V_phase[(9, sig, s)] = sw_inf_m if s == 0 else I_QW
            V_phase[(10, sig, s)] = V10_s
            V_phase[(11, sig, s)] = V11_s
            V_phase[(12, sig, s)] = V12_s
            V_phase[(13, sig, s)] = V13_0 if s == 0 else V13_1
            V_phase[(14, sig, s)] = V14
            V_phase[(15, sig, s)] = V15
            V_phase[(16, sig, s)] = V16
            V_phase[(17, sig, s)] = V17
            V_phase[(18, sig, s)] = I_QW
            V_phase[(19, sig, s)] = sw_r0_inf_0 if s == 0 else I_QW
            V_phase[(20, sig, s)] = V20
            V_phase[(21, sig, s)] = V21
            V_phase[(22, sig, s)] = V22
            V_phase[(23, sig, s)] = V23
            V_phase[(24, sig, s)] = V24
            V_phase[(25, sig, s)] = V25
            V_phase[(26, sig, s)] = V26
            V_phase[(27, sig, s)] = V27

    # Verify exact unitarity V^H V = I of every distinct phase block
    seen = set()
    for V in V_phase.values():
        if id(V) not in seen:
            seen.add(id(V))
            assert mat_eq(mat_mul(mat_adj(V), V), I_QW), "Phase block not unitary"

    V_cols = {}
    col_cache = {}
    for key, V in V_phase.items():
        if id(V) not in col_cache:
            col_cache[id(V)] = [
                [(u2, V[u2][u]) for u2 in range(QW) if not V[u2][u].is_zero()]
                for u in range(QW)
            ]
        V_cols[key] = col_cache[id(V)]

    w_val = {W_NEG: -1, W_ZERO: 0, W_POS: 1, W_INF: 0}
    shift_specs = {
        1: (lambda q, r, w: -1, lambda q, r, w: 0),
        2: (lambda q, r, w: 1, lambda q, r, w: 0),
        3: (lambda q, r, w: 1, lambda q, r, w: 0),
        4: (lambda q, r, w: -1, lambda q, r, w: 0),
        5: (lambda q, r, w: -w_val[w], lambda q, r, w: 0),
        6: (lambda q, r, w: w_val[w], lambda q, r, w: 0),
        7: (lambda q, r, w: -1, lambda q, r, w: 0),
        8: (lambda q, r, w: 1, lambda q, r, w: 0),
        9: (lambda q, r, w: 1, lambda q, r, w: 0),
        10: (lambda q, r, w: -1, lambda q, r, w: 0),
        11: (lambda q, r, w: 1 if w == W_ZERO else 0, lambda q, r, w: 0),
        12: (lambda q, r, w: 1 if w == W_ZERO else 0, lambda q, r, w: 0),
        13: (lambda q, r, w: -1, lambda q, r, w: 0),
        14: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_POS else 0),
        15: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_POS else 0),
        16: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_POS else 0),
        17: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_POS else 0),
        18: (lambda q, r, w: 0, lambda q, r, w: -1 if w == W_ZERO else 0),
        19: (lambda q, r, w: 0, lambda q, r, w: -1 if w == W_ZERO else 0),
        20: (lambda q, r, w: 0, lambda q, r, w: 0),
        21: (lambda q, r, w: 0, lambda q, r, w: -1 if w == W_ZERO else 0),
        22: (lambda q, r, w: 0, lambda q, r, w: -1 if w == W_ZERO else 0),
        23: (lambda q, r, w: 1 if w == W_ZERO else 0, lambda q, r, w: 0),
        24: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_ZERO else 0),
        25: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_ZERO else 0),
        26: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_ZERO else 0),
        27: (lambda q, r, w: 0, lambda q, r, w: 1 if w == W_ZERO else 0),
        0: (lambda q, r, w: -1 if r == 1 else 0, lambda q, r, w: -1),
    }
    C_phase = {}
    D_phase = {}
    for tn, (cf, df) in shift_specs.items():
        Ca = [0] * QW
        Da = [0] * QW
        for wi in range(4):
            for r in (0, 1):
                for q in range(Q_size):
                    i = idx(q, r, wi)
                    Ca[i] = cf(q, r, wi)
                    Da[i] = df(q, r, wi)
                    assert Ca[i] in (-1, 0, 1) and Da[i] in (-1, 0, 1)
        C_phase[tn] = Ca
        D_phase[tn] = Da

    h0_degrees = sorted(H0_poly.keys())
    rs_h0_nontrivial = [
        (not mat_is_zero(R)) and (not mat_eq(R, I_Q)) for R in Rs_H0
    ]
    return K, QW, V_cols, C_phase, D_phase, len(seen), h0_degrees, rs_h0_nontrivial


def apply_general_step(state, delta, word):
    m = len(word)
    Q_size = len(next(iter(delta.values())))
    out = {}
    for (q, a, b), amp in state.items():
        sig = word[b]
        s = 0 if a == 0 else 1
        for c in (-1, 0, 1):
            for d in (-1, 0, 1):
                M = delta[(sig, s, c, d)]
                for q2 in range(Q_size):
                    v = M[q2][q]
                    if not v.is_zero():
                        k = (q2, a + c, (b + d) % m)
                        out[k] = out[k] + amp * v if k in out else amp * v
    return {k: v for k, v in out.items() if not v.is_zero()}


def apply_simple_step(state, K, V_cols, C_phase, D_phase, word):
    m = len(word)
    out = {}
    for (t, u, at, b), amp in state.items():
        sig = word[b]
        s = 0 if at == 0 else 1
        tn = (t + 1) % K
        Cn = C_phase[tn]
        Dn = D_phase[tn]
        for u2, v in V_cols[(t, sig, s)][u]:
            k = (tn, u2, at + Cn[u2], (b + Dn[u2]) % m)
            out[k] = out[k] + amp * v if k in out else amp * v
    return {k: v for k, v in out.items() if not v.is_zero()}


def verify_machine(
    name,
    delta,
    Q_size,
    Gamma,
    sig0,
    test_words,
    a_range,
    Q_acc,
    Q_rej,
    q0=0,
    require_full_h0_bw2=False,
):
    print(f"=== {name} ===")
    check_wfc_1_to_13(delta, Q_size, Gamma)
    print("  [PASS] All 13 WFC (1)-(13) verified exactly on general 2Q1CA M")
    K, QW, V_cols, C_phase, D_phase, n_blocks, h0_degrees, rs_h0_nontrivial = (
        compile_to_simple_2q1ca(delta, Q_size, Gamma, sig0)
    )
    if require_full_h0_bw2:
        assert h0_degrees == [-2, -1, 0, 1, 2], f"Expected full bw-2 H0_poly, got {h0_degrees}"
        assert all(rs_h0_nontrivial), f"Expected all 4 Stage-2 Rs_H0 nontrivial, got {rs_h0_nontrivial}"
    print(
        f"  [PASS] Compiled simple 2Q1CA M' (K={K}, |Q'|={K * QW}, "
        f"{n_blocks} distinct unitary blocks, H0_degrees={h0_degrees}, "
        f"Rs_H0_nontrivial={rs_h0_nontrivial}, sigma-independent C', D')"
    )
    W_INF = 3
    Q2 = 2 * Q_size

    def encode(state):
        return {
            (0, W_INF * Q2 + (a % 2) * Q_size + q, a // 2, b): amp
            for (q, a, b), amp in state.items()
        }

    for w in test_words:
        m = len(w)
        # 1. Exact 1-step operator identity (U'_x)^28 iota = iota U_x^delta on all basis states
        for a in a_range:
            for b in range(m):
                for q in range(Q_size):
                    st0 = {(q, a, b): ONE}
                    st1_true = apply_general_step(st0, delta, w)
                    st_sim = encode(st0)
                    for sub in range(1, K + 1):
                        st_sim = apply_simple_step(st_sim, K, V_cols, C_phase, D_phase, w)
                        if sub < K:
                            assert all(t == sub for (t, u, at, b2) in st_sim)
                    assert st_sim == encode(st1_true), (
                        f"1-step mismatch on word={w}, basis=({q},{a},{b})"
                    )
        # 2. Exact 3-step measure-many execution (accept/reject/non-halting probs + collapsed state)
        st_g = {(q0, 0, 0): ONE}
        st_s = encode(st_g)
        for _ in range(3):
            st_g = apply_general_step(st_g, delta, w)
            for sub in range(1, K + 1):
                st_s = apply_simple_step(st_s, K, V_cols, C_phase, D_phase, w)
                if sub < K:
                    # Zero halting amplitude at all intermediate phases t = 1..27
                    assert all(t == sub for (t, u, at, b2) in st_s)
            p_acc_g = sum(
                (v * v.conj() for (q, a, b), v in st_g.items() if q in Q_acc), ZERO
            )
            p_rej_g = sum(
                (v * v.conj() for (q, a, b), v in st_g.items() if q in Q_rej), ZERO
            )
            p_non_g = sum(
                (
                    v * v.conj()
                    for (q, a, b), v in st_g.items()
                    if q not in Q_acc and q not in Q_rej
                ),
                ZERO,
            )
            p_acc_s = sum(
                (
                    v * v.conj()
                    for (t, u, at, b), v in st_s.items()
                    if t == 0 and u // Q2 == W_INF and (u % Q_size) in Q_acc
                ),
                ZERO,
            )
            p_rej_s = sum(
                (
                    v * v.conj()
                    for (t, u, at, b), v in st_s.items()
                    if t == 0 and u // Q2 == W_INF and (u % Q_size) in Q_rej
                ),
                ZERO,
            )
            p_non_s = sum(
                (
                    v * v.conj()
                    for (t, u, at, b), v in st_s.items()
                    if not (
                        t == 0
                        and u // Q2 == W_INF
                        and ((u % Q_size) in Q_acc or (u % Q_size) in Q_rej)
                    )
                ),
                ZERO,
            )
            assert p_acc_g == p_acc_s and p_rej_g == p_rej_s and p_non_g == p_non_s
            st_g = {
                k: v for k, v in st_g.items() if k[0] not in Q_acc and k[0] not in Q_rej
            }
            st_s = {
                k: v
                for k, v in st_s.items()
                if not (
                    k[0] == 0
                    and k[1] // Q2 == W_INF
                    and ((k[1] % Q_size) in Q_acc or (k[1] % Q_size) in Q_rej)
                )
            }
            assert st_s == encode(st_g)
        print(
            f"  [PASS] Exact 1-step (all a in [{min(a_range)}..{max(a_range)}]) "
            f"& 3-step measure-many equality on word='{w}' (m={m})"
        )


def ozawa_walk(theta_sign=1, flip=False):
    h = Num(Fraction(1, 2))
    A = {
        -1: [[ZERO, ZERO], [h, h]],
        0: [[h, h], [h, -h]],
        1: [[-h, h], [ZERO, ZERO]],
    }
    if theta_sign == -1:
        D = [[ONE, ZERO], [ZERO, Num(F0, F1)]]
        A = {-d: mat_mul(mat_mul(D, M), mat_adj(D)) for d, M in A.items()}
    if flip:
        X = [[ZERO, ONE], [ONE, ZERO]]
        P = [[Num(F0, F1), ZERO], [ZERO, ONE]]
        A = {d: mat_mul(P, mat_mul(X, mat_mul(M, X))) for d, M in A.items()}
    return A


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            for k in range(rb):
                for l in range(cb):
                    out[i * rb + k][j * cb + l] = A[i][j] * B[k][l]
    return out


def main():
    # Machine 1: 4-state entangled Q(i) general 2Q1CA (nontrivial K_sigma, F_0, W)
    Num.D = 1
    Gamma1 = ["^", "$", "a", "b"]
    UH = {0: ozawa_walk(1, flip=True), 1: ozawa_walk(-1, flip=False)}
    UC = {
        "^": ozawa_walk(1, False),
        "$": ozawa_walk(-1, True),
        "a": ozawa_walk(1, True),
        "b": ozawa_walk(-1, False),
    }
    H4 = [
        [
            Num(Fraction(1, 2) if ((i & j).bit_count() % 2 == 0) else Fraction(-1, 2))
            for j in range(4)
        ]
        for i in range(4)
    ]
    P4 = [
        [Num(F0, F1) if (i == j and i % 2 == 1) else (ONE if i == j else ZERO) for j in range(4)]
        for i in range(4)
    ]
    V_ent = {
        ("^", 0): mat_eye(4),
        ("^", 1): H4,
        ("$", 0): mat_mul(P4, H4),
        ("$", 1): mat_mul(H4, P4),
        ("a", 0): H4,
        ("a", 1): P4,
        ("b", 0): mat_mul(H4, mat_mul(P4, H4)),
        ("b", 1): mat_eye(4),
    }
    delta1 = {
        (sig, s, c, d): mat_mul(kron(UH[s][d], UC[sig][c]), V_ent[(sig, s)])
        for sig in Gamma1
        for s in (0, 1)
        for c in (-1, 0, 1)
        for d in (-1, 0, 1)
    }
    verify_machine(
        "Machine 1: 4-state entangled Q(i) general 2Q1CA (nontrivial K_sigma, local s-dep F_0, W)",
        delta1,
        4,
        Gamma1,
        "a",
        ["^$", "^a$", "^ab$", "^aba$"],
        range(-4, 5),
        Q_acc={0},
        Q_rej={1},
        q0=2,
    )

    # Machine 2: 2-state genuinely non-separable Nemeth 2Q1CA over Q(i, sqrt(18241))
    Num.D = 37 * 493
    scale = Num(F0, F0, Fraction(6, 25 * 493), F0)
    P_c = {
        (1, 1): ONE,
        (-1, -1): ONE,
        (0, 1): Num(Fraction(-122, 37), Fraction(-8, 37)),
        (0, -1): Num(Fraction(-122, 37), Fraction(-8, 37)),
        (-1, 1): Num(Fraction(114, 37), Fraction(56, 37)),
        (1, -1): Num(Fraction(114, 37), Fraction(56, 37)),
        (1, 0): Num(Fraction(362, 111), Fraction(-248, 111)),
        (-1, 0): Num(Fraction(362, 111), Fraction(-248, 111)),
        (0, 0): Num(Fraction(692, 111), Fraction(-719, 222)),
    }
    Q_c = {
        (1, 1): ONE,
        (-1, -1): -ONE,
        (0, 1): Num(Fraction(-122, 37), Fraction(-66, 37)),
        (0, -1): Num(Fraction(122, 37), Fraction(66, 37)),
        (-1, 1): Num(Fraction(56, 37), Fraction(114, 37)),
        (1, -1): Num(Fraction(-56, 37), Fraction(-114, 37)),
        (1, 0): Num(Fraction(362, 111), Fraction(-418, 111)),
        (-1, 0): Num(Fraction(-362, 111), Fraction(418, 111)),
        (0, 0): ZERO,
    }
    W_nem = {
        (c, d): [
            [scale * P_c[(c, d)], scale * Q_c[(c, d)]],
            [-scale * Q_c[(-c, -d)].conj(), scale * P_c[(-c, -d)].conj()],
        ]
        for c in (-1, 0, 1)
        for d in (-1, 0, 1)
    }
    U2_list = [
        mat_eye(2),
        [
            [Num(Fraction(3, 5)), Num(Fraction(4, 5))],
            [Num(Fraction(-4, 5)), Num(Fraction(3, 5))],
        ],
        [
            [Num(F0, Fraction(3, 5)), Num(Fraction(4, 5))],
            [Num(Fraction(4, 5)), Num(F0, Fraction(3, 5))],
        ],
        [[ZERO, ONE], [Num(F0, F1), ZERO]],
    ]
    Gamma2 = ["^", "$", "a", "b"]
    delta2 = {
        (sig, s, c, d): mat_mul(W_nem[(c, d)], U2_list[(idx_s + s) % 4])
        for idx_s, sig in enumerate(Gamma2)
        for s in (0, 1)
        for c in (-1, 0, 1)
        for d in (-1, 0, 1)
    }
    verify_machine(
        "Machine 2: 2-state NON-SEPARABLE Nemeth 2Q1CA over Q(i, sqrt(18241))",
        delta2,
        2,
        Gamma2,
        "a",
        ["^$", "^a$", "^ab$"],
        range(-3, 4),
        Q_acc={0},
        Q_rej=set(),
        q0=1,
    )

    # Machine 3: Edge case Sigma = {} (empty alphabet) and q0 in Q_acc
    Num.D = 1
    Gamma3 = ["^", "$"]
    walk_h = ozawa_walk(1, False)
    delta3 = {}
    for sig in Gamma3:
        for s in (0, 1):
            Vloc = U2_list[
                0
                if (sig == "^" and s == 0)
                else (1 if sig == "^" else (2 if s == 0 else 3))
            ]
            # 2-state non-simple walk: head follows walk_h, counter shifts by 0 on '^' and +1 on '$'
            for c in (-1, 0, 1):
                for d in (-1, 0, 1):
                    target_c = 0 if sig == "^" else 1
                    delta3[(sig, s, c, d)] = (
                        mat_mul(walk_h[d], Vloc) if c == target_c else mat_zero(2, 2)
                    )
    verify_machine(
        "Machine 3: Edge case Sigma = {} and q0 in Q_acc over Q(i)",
        delta3,
        2,
        Gamma3,
        "^",
        ["^$"],
        range(-4, 5),
        Q_acc={0},
        Q_rej={1},
        q0=0,
    )

    # Machine 4: 4-state entangled Q(i) general 2Q1CA with GENUINE bandwidth-2 F_0
    # Block 0 (states 0,1): c == 0, s=0 head walk ozawa_walk(1, False), s=1 head walk ozawa_walk(-1, False)
    # Block 1 (states 2,3): d == 0, s-independent counter walk UC[sig][c]
    # Left-entangled by H4 and right-mixed by V_ent[(sig, s)], forcing all 5 degrees
    # {-2,-1,0,1,2} of H0_poly nonzero and all 4 Stage-2 projections Rs_H0 strictly nontrivial.
    Num.D = 1
    UH4_0 = ozawa_walk(1, flip=False)
    UH4_1 = ozawa_walk(-1, flip=False)
    Z2 = mat_zero(2, 2)

    def block_diag_2x2(A, B):
        return [A[0] + Z2[0], A[1] + Z2[1], Z2[0] + B[0], Z2[1] + B[1]]

    delta4 = {}
    for sig in Gamma1:
        for s in (0, 1):
            for c in (-1, 0, 1):
                for d in (-1, 0, 1):
                    B0 = (UH4_0[d] if s == 0 else UH4_1[d]) if c == 0 else Z2
                    B1 = UC[sig][c] if d == 0 else Z2
                    delta4[(sig, s, c, d)] = mat_mul(
                        H4, mat_mul(block_diag_2x2(B0, B1), V_ent[(sig, s)])
                    )
    verify_machine(
        "Machine 4: 4-state entangled Q(i) general 2Q1CA (GENUINE bw-2 F_0 + nontrivial K_sigma, W)",
        delta4,
        4,
        Gamma1,
        "a",
        ["^$", "^a$", "^ab$", "^aba$"],
        range(-4, 5),
        Q_acc={0},
        Q_rej={1},
        q0=2,
        require_full_h0_bw2=True,
    )

    print("ALL VERIFICATION CHECKS PASSED 100% EXACTLY!")


if __name__ == "__main__":
    main()
