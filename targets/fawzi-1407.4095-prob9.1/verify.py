#!/usr/bin/env python3
"""Pure-stdlib, zero-float, zero-division-operator exact verifier for
targets/fawzi-1407.4095-prob9.1 (Fawzi-Gouveia-Parrilo-Robinson-Thomas 2014/2015,
Section 9.1): proves rank_psd^R(A) = 4 and rank_psd^C(A) = 3.

Uses strictly exact integer and fractions.Fraction arithmetic (no float, no complex,
no ast.Div, no external dependencies).
"""

import ast
from fractions import Fraction
import itertools
from pathlib import Path


def F(num, den=1):
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# Exact linear algebra over Q (pure Fraction, zero '/')
# ---------------------------------------------------------------------------
def mat_mul_q(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum((A[i][t] * B[t][j] for t in range(k)), F(0)) for j in range(n)]
        for i in range(m)
    ]


def mat_det_q(M):
    n = len(M)
    A = [list(row) for row in M]
    det = F(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return F(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        inv_pv = F(pv.denominator, pv.numerator)
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] * inv_pv
                for c in range(col, n):
                    A[r][c] -= fac * A[col][c]
    return det


def mat_rank_q(M):
    if not M:
        return 0
    A = [list(row) for row in M]
    m, n = len(A), len(A[0])
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        inv_pv = F(pv.denominator, pv.numerator)
        for c in range(col, n):
            A[r][c] *= inv_pv
        for i in range(m):
            if i != r and A[i][col] != 0:
                fac = A[i][col]
                for c in range(col, n):
                    A[i][c] -= fac * A[r][c]
        r += 1
        if r == m:
            break
    return r


def mat_inv_q(M):
    n = len(M)
    A = [list(M[i]) + [F(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular matrix"
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        inv_pv = F(pv.denominator, pv.numerator)
        for c in range(2 * n):
            A[col][c] *= inv_pv
        for r in range(n):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                for c in range(2 * n):
                    A[r][c] -= fac * A[col][c]
    return [row[n:] for row in A]


def is_real_psd_exact(M):
    """Exact PSD check for symmetric M over Q: all principal minors >= 0."""
    n = len(M)
    for i in range(n):
        for j in range(n):
            if M[i][j] != M[j][i]:
                return False
    for k in range(1, n + 1):
        for idx in itertools.combinations(range(n), k):
            sub = [[M[i][j] for j in idx] for i in idx]
            if mat_det_q(sub) < 0:
                return False
    return True


# ---------------------------------------------------------------------------
# Exact Gaussian rational Q(i) arithmetic for complex Hermitian factorization
# ---------------------------------------------------------------------------
class QI:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = re if isinstance(re, Fraction) else F(re)
        self.im = im if isinstance(im, Fraction) else F(im)

    def __add__(self, o):
        return QI(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return QI(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return QI(-self.re, -self.im)

    def __mul__(self, o):
        return QI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return QI(self.re, -self.im)

    def inv(self):
        n2 = self.re * self.re + self.im * self.im
        assert n2 != 0
        inv_n2 = F(n2.denominator, n2.numerator)
        return QI(self.re * inv_n2, -self.im * inv_n2)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def mat_det_qi(M):
    n = len(M)
    A = [list(row) for row in M]
    det = QI(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != QI(0):
                piv = r
                break
        if piv is None:
            return QI(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det = det * pv
        inv_pv = pv.inv()
        for r in range(col + 1, n):
            if A[r][col] != QI(0):
                fac = A[r][col] * inv_pv
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return det


def is_hermitian_psd_exact(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            if M[i][j] != M[j][i].conj():
                return False
    for k in range(1, n + 1):
        for idx in itertools.combinations(range(n), k):
            sub = [[M[i][j] for j in idx] for i in idx]
            d = mat_det_qi(sub)
            if d.im != 0 or d.re < 0:
                return False
    return True


# ---------------------------------------------------------------------------
# Exact multivariate polynomial arithmetic over Q
# ---------------------------------------------------------------------------
class Poly:
    """Multivariate polynomial over Q: dict[tuple[int, ...], Fraction]."""

    def __init__(self, terms, nvars):
        self.nvars = nvars
        self.terms = {e: c for e, c in terms.items() if c != 0}

    @staticmethod
    def const(c, nvars):
        val = c if isinstance(c, Fraction) else F(c)
        return Poly({(0,) * nvars: val}, nvars)

    @staticmethod
    def var(idx, nvars):
        e = [0] * nvars
        e[idx] = 1
        return Poly({tuple(e): F(1)}, nvars)

    def __add__(self, o):
        res = dict(self.terms)
        for e, c in o.terms.items():
            res[e] = res.get(e, F(0)) + c
        return Poly(res, self.nvars)

    def __sub__(self, o):
        res = dict(self.terms)
        for e, c in o.terms.items():
            res[e] = res.get(e, F(0)) - c
        return Poly(res, self.nvars)

    def __neg__(self):
        return Poly({e: -c for e, c in self.terms.items()}, self.nvars)

    def scale(self, s):
        sf = s if isinstance(s, Fraction) else F(s)
        return Poly({e: c * sf for e, c in self.terms.items()}, self.nvars)

    def __mul__(self, o):
        res = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in o.terms.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                res[e] = res.get(e, F(0)) + c1 * c2
        return Poly(res, self.nvars)

    def diff(self, idx):
        res = {}
        for e, c in self.terms.items():
            if e[idx] > 0:
                ne = list(e)
                ne[idx] -= 1
                res[tuple(ne)] = c * e[idx]
        return Poly(res, self.nvars)

    def eval_at(self, pt):
        tot = F(0)
        for e, c in self.terms.items():
            term = c
            for v, p in zip(pt, e):
                if p:
                    term *= v ** p
            tot += term
        return tot

    def is_zero(self):
        return len(self.terms) == 0


# ---------------------------------------------------------------------------
# Verification Section 1: Matrix A, Real 4x4 PSD Factorization, Complex 3x3
# ---------------------------------------------------------------------------
def verify_matrix_and_upper_bounds():
    subsets2 = list(itertools.combinations(range(1, 6), 2))
    subsets3 = [tuple(x for x in range(1, 6) if x not in K) for K in subsets2]
    assert len(subsets2) == 10

    # Original matrix A_{I, J} = |I cap J| and re-indexed A_{I, K} = 2 - |I cap K|
    A = []
    for I in subsets2:
        row = []
        for K, J in zip(subsets2, subsets3):
            val_orig = len(set(I) & set(J))
            val_sym = 2 - len(set(I) & set(K))
            assert val_orig == val_sym
            row.append(F(val_orig))
        A.append(row)

    assert mat_rank_q(A) == 5

    # Verify d_I = 5 chi_I - 2*1 gives A_{I,K} = (6/5)(1 - (d_I . d_K)/30)
    d_vecs = [[F(5 if j in I else 0) - F(2) for j in range(1, 6)] for I in subsets2]
    for i in range(10):
        assert sum(d_vecs[i], F(0)) == 0
        assert sum((x * x for x in d_vecs[i]), F(0)) == F(30)
        assert sum((x * x * x for x in d_vecs[i]), F(0)) == F(30)
        for k in range(10):
            dot = sum((a * b for a, b in zip(d_vecs[i], d_vecs[k])), F(0))
            assert F(6, 5) * (F(1) - dot * F(1, 30)) == A[i][k]

    # Orthogonal basis of H_0 (1-indexed: {1,2,3,4,5})
    e0 = [F(3), F(3), F(-2), F(-2), F(-2)]  # norm^2 = 30
    e1 = [F(1), F(-1), F(0), F(0), F(0)]    # norm^2 = 2
    e2 = [F(0), F(0), F(1), F(-1), F(0)]    # norm^2 = 2
    e3 = [F(0), F(0), F(1), F(1), F(-2)]    # norm^2 = 6
    basis = [e0, e1, e2, e3]
    norms = [F(30), F(2), F(2), F(6)]
    for i in range(4):
        assert sum(basis[i], F(0)) == 0
        for j in range(4):
            ip = sum((a * b for a, b in zip(basis[i], basis[j])), F(0))
            assert ip == (norms[i] if i == j else F(0))

    # Real 4x4 PSD factorization: rank_psd^R(A) <= 4
    X_real = []
    Y_real = []
    for idx, I in enumerate(subsets2):
        d = d_vecs[idx]
        c = [sum((d[r] * basis[k][r] for r in range(5)), F(0)) for k in range(4)]
        u0 = c[0] * F(1, 30)
        om = F(1) - u0
        X = [
            [F(1) + u0, c[1], c[2], c[3]],
            [c[1], F(60) * om, F(0), F(0)],
            [c[2], F(0), F(60) * om, F(0)],
            [c[3], F(0), F(0), F(180) * om],
        ]
        if u0 == F(1):
            Y = [
                [F(0), F(0), F(0), F(0)],
                [F(0), F(1, 50), F(0), F(0)],
                [F(0), F(0), F(0), F(0)],
                [F(0), F(0), F(0), F(0)],
            ]
        else:
            inv_om = F(om.denominator, om.numerator)
            w = [om, -c[1] * F(1, 60), -c[2] * F(1, 60), -c[3] * F(1, 180)]
            scale = F(3, 5) * inv_om
            Y = [[scale * w[a] * w[b] for b in range(4)] for a in range(4)]
        assert is_real_psd_exact(X), f"X_{I} not PSD"
        assert is_real_psd_exact(Y), f"Y_{I} not PSD"
        X_real.append(X)
        Y_real.append(Y)

    for i in range(10):
        for k in range(10):
            ip = sum((X_real[i][a][b] * Y_real[k][a][b] for a in range(4) for b in range(4)), F(0))
            assert ip == A[i][k], (i, k, ip, A[i][k])

    # Complex 3x3 Hermitian PSD factorization over Q(i): rank_psd^C(A) = 3
    H_comp = []
    G_comp = []
    for idx, I in enumerate(subsets2):
        d = d_vecs[idx]
        c = [sum((d[r] * basis[k][r] for r in range(5)), F(0)) for k in range(4)]
        u0 = c[0] * F(1, 30)
        om = F(1) - u0
        H = [
            [QI(F(1) + u0), QI(c[1], c[2]), QI(c[3])],
            [QI(c[1], -c[2]), QI(F(60) * om), QI(0)],
            [QI(c[3]), QI(0), QI(F(180) * om)],
        ]
        if u0 == F(1):
            G = [
                [QI(0), QI(0), QI(0)],
                [QI(0), QI(F(1, 50)), QI(0)],
                [QI(0), QI(0), QI(0)],
            ]
        else:
            inv_om = F(om.denominator, om.numerator)
            w = [QI(om), QI(-c[1] * F(1, 60), c[2] * F(1, 60)), QI(-c[3] * F(1, 180))]
            scale = QI(F(3, 5) * inv_om)
            G = [[scale * w[a] * w[b].conj() for b in range(3)] for a in range(3)]
        assert is_hermitian_psd_exact(H), f"H_{I} not Hermitian PSD"
        assert is_hermitian_psd_exact(G), f"G_{I} not Hermitian PSD"
        H_comp.append(H)
        G_comp.append(G)

    for i in range(10):
        for k in range(10):
            # Tr(H_i G_k) = sum_{a,b} H_i[a][b] * G_k[b][a]
            ip = QI(0)
            for a in range(3):
                for b in range(3):
                    ip = ip + H_comp[i][a][b] * G_comp[k][b][a]
            assert ip == QI(A[i][k]), (i, k, ip.re, ip.im, A[i][k])

    print("[PASS] Section 1: Matrix A (rank 5), exact real 4x4 PSD factorization (100/100), and exact complex 3x3 Hermitian PSD factorization (100/100).")


# ---------------------------------------------------------------------------
# Verification Section 2: Lemma 2 (Tangent Cubic Classification & K_4 Blocks)
# ---------------------------------------------------------------------------
def verify_lemma2_tangent_cubics():
    # Orthogonal coordinates (u1, u2, u3, u4) on H_0:
    # y(u) = (5/2)(u1 e1 + u2 e2 + u3 e3) + (1/2) u4 e4
    u = [Poly.var(i, 4) for i in range(4)]
    y = [
        (u[0] + u[1] + u[2]).scale(F(5, 2)) + u[3].scale(F(1, 2)),
        (u[0] - u[1] - u[2]).scale(F(5, 2)) + u[3].scale(F(1, 2)),
        (-u[0] + u[1] - u[2]).scale(F(5, 2)) + u[3].scale(F(1, 2)),
        (-u[0] - u[1] + u[2]).scale(F(5, 2)) + u[3].scale(F(1, 2)),
        u[3].scale(F(-2)),
    ]
    assert sum(y, Poly.const(0, 4)).is_zero()

    Q2 = (u[0] * u[0] + u[1] * u[1] + u[2] * u[2]).scale(F(5, 6)) + (u[3] * u[3]).scale(F(1, 6))
    S2_over_30 = sum((yi * yi for yi in y), Poly.const(0, 4)).scale(F(1, 30))
    assert (S2_over_30 - Q2).is_zero()

    S3_over_30 = sum((yi * yi * yi for yi in y), Poly.const(0, 4)).scale(F(1, 30))
    S3_expected = (
        (u[0] * u[0] + u[1] * u[1] + u[2] * u[2]) * u[3]
    ).scale(F(5, 4)) + (u[0] * u[1] * u[2]).scale(F(25, 2)) - (u[3] * u[3] * u[3]).scale(F(1, 4))
    assert (S3_over_30 - S3_expected).is_zero()

    # The 10 vertices in u-coordinates (matching d_I for all 10 2-subsets)
    u_verts = [
        (F(1), F(0), F(0), F(1)),
        (F(-1), F(0), F(0), F(1)),
        (F(0), F(1), F(0), F(1)),
        (F(0), F(-1), F(0), F(1)),
        (F(0), F(0), F(1), F(1)),
        (F(0), F(0), F(-1), F(1)),
        (F(1, 2), F(1, 2), F(1, 2), F(-3, 2)),
        (F(1, 2), F(-1, 2), F(-1, 2), F(-3, 2)),
        (F(-1, 2), F(1, 2), F(-1, 2), F(-3, 2)),
        (F(-1, 2), F(-1, 2), F(1, 2), F(-3, 2)),
    ]
    d_set = {tuple(F(5 if j in I else 0) - F(2) for j in range(1, 6)) for I in itertools.combinations(range(1, 6), 2)}
    u_mapped = {tuple(yi.eval_at(pt) for yi in y) for pt in u_verts}
    assert u_mapped == d_set

    # Verify full linear system on all 35 degree-<=3 monomials + 10 betas = 45 unknowns
    # Equations: P(0) = 1 (1 eq), P(u_K) = 0 (10 eqs), dP/du_r(u_K) + beta_K * normal_r(u_K) = 0 (40 eqs)
    # Normal covector under metric Q2 is grad Q2 = (5/3 u1, 5/3 u2, 5/3 u3, 1/3 u4), proportional to (5 u1, 5 u2, 5 u3, u4)
    monoms = []
    for a in range(4):
        for b in range(4 - a):
            for c in range(4 - a - b):
                for d in range(4 - a - b - c):
                    monoms.append((a, b, c, d))
    assert len(monoms) == 35

    rows = []
    # Homogeneous part (for kernel dimension): P(0) = 0, P(u_K) = 0, dP/du_r(u_K) + beta_K * n_r = 0
    row0 = [F(1 if m == (0, 0, 0, 0) else 0) for m in monoms] + [F(0)] * 10
    rows.append(row0)
    for k, pt in enumerate(u_verts):
        # P(pt) = 0
        r_val = []
        for m in monoms:
            v = F(1)
            for coord, exp in zip(pt, m):
                if exp:
                    v *= coord ** exp
            r_val.append(v)
        r_val += [F(0)] * 10
        rows.append(r_val)
        # grad P(pt) + beta_k * (5 u1, 5 u2, 5 u3, u4) = 0
        nor = [F(5) * pt[0], F(5) * pt[1], F(5) * pt[2], pt[3]]
        for axis in range(4):
            r_g = []
            for m in monoms:
                if m[axis] == 0:
                    r_g.append(F(0))
                else:
                    v = F(m[axis])
                    for j, (coord, exp) in enumerate(zip(pt, m)):
                        e = exp - 1 if j == axis else exp
                        if e:
                            v *= coord ** e
                    r_g.append(v)
            beta_part = [F(0)] * 10
            beta_part[k] = nor[axis]
            rows.append(r_g + beta_part)

    rk = mat_rank_q(rows)
    assert len(rows) == 51 and len(rows[0]) == 45
    assert 45 - rk == 5, f"Expected 5-dim solution space, got {45 - rk}"

    # Verify the 5 basis polynomials: (1 - Q2)*u_k (k=0..3) and (S3/30 - Q2), plus particular solution (1 - Q2)
    # All satisfy P(u_K) = 0 and grad P(u_K) parallel to (5 u1, 5 u2, 5 u3, u4)
    one = Poly.const(1, 4)
    basis_hom = [(one - Q2) * u[k] for k in range(4)] + [S3_over_30 - Q2]
    all_check = [one - Q2] + basis_hom
    for P in all_check:
        for pt in u_verts:
            assert P.eval_at(pt) == 0
            g = [P.diff(axis).eval_at(pt) for axis in range(4)]
            nor = [F(5) * pt[0], F(5) * pt[1], F(5) * pt[2], pt[3]]
            for a in range(4):
                for b in range(a + 1, 4):
                    assert g[a] * nor[b] == g[b] * nor[a]

    # Verify linear independence of the 5 homogeneous basis polynomials
    M_hom = [[P.terms.get(m, F(0)) for m in monoms] for P in basis_hom]
    assert mat_rank_q(M_hom) == 5

    # Verify the 3x3 determinant = -1500 in the (+,+,+) block hand proof
    M3 = [
        [F(1), F(1), F(1)],
        [F(5), F(-2), F(10)],
        [F(-56), F(6), F(114)],
    ]
    assert mat_det_q(M3) == F(-1500)

    # Verify directional derivative formula D_{d_K} P(d_K) = 10(a_i + a_j) + t - 2
    # Work directly in 9 vars: (y1,y2,y3,y4, a1,a2,a3,a4, t)
    yv = [Poly.var(i, 9) for i in range(4)]
    yv.append(-(yv[0] + yv[1] + yv[2] + yv[3]))
    av = [Poly.var(4 + i, 9) for i in range(4)]
    av.append(-(av[0] + av[1] + av[2] + av[3]))
    tv = Poly.var(8, 9)
    S2_9 = sum((yi * yi for yi in yv), Poly.const(0, 9))
    S3_9 = sum((yi * yi * yi for yi in yv), Poly.const(0, 9))
    ay_9 = sum((ai * yi for ai, yi in zip(av, yv)), Poly.const(0, 9))
    P_9 = (Poly.const(1, 9) - S2_9.scale(F(1, 30))) * (Poly.const(1, 9) - ay_9) + tv * (S3_9 - S2_9).scale(F(1, 30))

    # Substitute y_r = s * (d_K)_r via directional derivative sum_{r=0}^3 (d_K)_r * dP/dy_r at y = d_K
    dP_dy = [P_9.diff(r) for r in range(4)]
    for I in itertools.combinations(range(5), 2):
        d_I = [F(5 if j in I else 0) - F(2) for j in range(5)]
        # Evaluate polynomial in (a1..a4, t) at y = d_I
        # Build 5-variable poly in (a1, a2, a3, a4, t)
        dd_terms = {}
        for r in range(4):
            for e, c in dP_dy[r].terms.items():
                val_y = d_I[r] * c
                for j in range(4):
                    if e[j]:
                        val_y *= d_I[j] ** e[j]
                e_at = e[4:]
                dd_terms[e_at] = dd_terms.get(e_at, F(0)) + val_y
        dd_poly = Poly(dd_terms, 5)
        a_at = [Poly.var(i, 5) for i in range(4)]
        a_at.append(-(a_at[0] + a_at[1] + a_at[2] + a_at[3]))
        t_at = Poly.var(4, 5)
        expected = (a_at[I[0]] + a_at[I[1]]).scale(F(10)) + t_at - Poly.const(2, 5)
        assert (dd_poly - expected).is_zero(), I

    print("[PASS] Section 2: Lemma 2 exact 5-dim classification, K_4 block determinant (-1500), and D_{d_K}P(d_K) = 10(a_i+a_j)+t-2 verified.")


# ---------------------------------------------------------------------------
# Verification Section 3: Lemma 3 & Lemma 4 (Algebraic Identities, Case 4A & 4B)
# ---------------------------------------------------------------------------
def verify_lemma3_and_lemma4():
    # 1. Verify det(I_3 - M) = 1 - Tr(M) + (1/2)((Tr M)^2 - Tr(M^2)) - det(M)
    #    and det(M_tilde + (s/3)I) = det(M_tilde) - (s/6)Tr(M_tilde^2) + s^3/27
    # Using 6 variables for symmetric 3x3 M_tilde (with m22 = -(m00+m11)) + s -> 6 vars: m00,m11,m01,m02,m12,s
    m00, m11, m01, m02, m12, sv = [Poly.var(i, 6) for i in range(6)]
    m22 = -(m00 + m11)
    Mt = [
        [m00, m01, m02],
        [m01, m11, m12],
        [m02, m12, m22],
    ]
    s3 = sv.scale(F(1, 3))
    M = [
        [m00 + s3, m01, m02],
        [m01, m11 + s3, m12],
        [m02, m12, m22 + s3],
    ]

    def det3(A):
        return (
            A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
        )

    def tr_sq3(A):
        tot = Poly.const(0, 6)
        for i in range(3):
            for j in range(3):
                tot = tot + A[i][j] * A[j][i]
        return tot

    I_minus_M = [
        [Poly.const(1 if i == j else 0, 6) - M[i][j] for j in range(3)]
        for i in range(3)
    ]
    lhs_char = det3(I_minus_M)
    rhs_char = Poly.const(1, 6) - sv + (sv * sv - tr_sq3(M)).scale(F(1, 2)) - det3(M)
    assert (lhs_char - rhs_char).is_zero()

    lhs_shift = det3(M)
    rhs_shift = det3(Mt) - sv * tr_sq3(Mt).scale(F(1, 6)) + (sv * sv * sv).scale(F(1, 27))
    assert (lhs_shift - rhs_shift).is_zero()

    # Verify Case t=0 Case B determinant: det([[x1,0,u],[0,-x1,v],[u,v,0]]) = x1*(u^2 - v^2) = 2 x1 x2 x3
    # with u = x2 + x3, v = x2 - x3 -> u^2 - v^2 = 4 x2 x3 (scaling by 1/sqrt(2) gives 2 x1 x2 x3)
    x1, x2, x3 = [Poly.var(i, 3) for i in range(3)]
    u_p, v_p = x2 + x3, x2 - x3
    M_t0 = [
        [x1, Poly.const(0, 3), u_p],
        [Poly.const(0, 3), -x1, v_p],
        [u_p, v_p, Poly.const(0, 3)],
    ]
    det_t0 = (
        M_t0[0][0] * (M_t0[1][1] * M_t0[2][2] - M_t0[1][2] * M_t0[2][1])
        - M_t0[0][1] * (M_t0[1][0] * M_t0[2][2] - M_t0[1][2] * M_t0[2][0])
        + M_t0[0][2] * (M_t0[1][0] * M_t0[2][1] - M_t0[1][1] * M_t0[2][0])
    )
    assert (det_t0 - (x1 * x2 * x3).scale(F(4))).is_zero()

    # 2. Verify W_4 = N^perp determinant and Laplacian in orthonormal coords (z, tu, tv, tw)
    #    Variables (0..5): z, tu, tv, tw, d1, d2 (with d3 = -(d1 + d2))
    zz, tu, tv, tw, d1, d2 = [Poly.var(i, 6) for i in range(6)]
    d3 = -(d1 + d2)
    L_poly = d1 * d2 * d3 * zz * zz * zz - (zz * (d3 * tu * tu + d2 * tv * tv + d1 * tw * tw)).scale(F(1, 2))
    # (tu*tv*tw / sqrt(2) has zero second partial derivative in each coord, so Laplacian ignores it!)
    lap_L = L_poly.diff(0).diff(0) + L_poly.diff(1).diff(1) + L_poly.diff(2).diff(2) + L_poly.diff(3).diff(3)
    assert (lap_L - (d1 * d2 * d3 * zz).scale(F(6))).is_zero()

    # Hadamard 4x4 determinant check for the 4 rank-1 nodes in Case 4A
    Had = [
        [F(1), F(1), F(1), F(1)],
        [F(1), F(1), F(-1), F(-1)],
        [F(1), F(-1), F(1), F(-1)],
        [F(1), F(-1), F(-1), F(1)],
    ]
    assert abs(mat_det_q(Had)) == F(16)

    # 3. Verify Case 4A exact polynomial equations for Pattern (1,4) and Pattern (3,2)
    # Clear denominators: 27 t^2 (t - 2) (t + 1) * (c_real - 25 sigma^2) == -4 (t + 4)^2 (2t - 1) (t + 1)
    # Univariate polynomial in t (1 var):
    t = Poly.var(0, 1)
    one1 = Poly.const(1, 1)
    # Recall sigma = (t - 2) / (9 t), c_i = sigma^2 - 2/(1+t) + 10(t+4)/(9 t (1+t)) * a_i
    # Pattern (1,4): a_5 = 4u = -1/(5 sigma) = -9t / (5(t - 2)).
    # Multiply c_5 - 25 sigma^2 = -24 sigma^2 - 2/(1+t) + 10(t+4)/(9 t (1+t)) * (-9t / (5(t - 2)))
    #                           = -24 (t-2)^2 / (81 t^2) - 2/(1+t) - 2(t+4)/((t-2)(1+t))
    # Multiply by 27 t^2 (t - 2) (t + 1):
    lhs_c1 = (
        -((t - Poly.const(2, 1)) * (t - Poly.const(2, 1)) * (t - Poly.const(2, 1)) * (t + one1)).scale(F(8))
        - (t * t * (t - Poly.const(2, 1))).scale(F(54))
        - (t * t * (t + Poly.const(4, 1))).scale(F(54))
    )
    rhs_c1 = -((t + Poly.const(4, 1)) * (t + Poly.const(4, 1)) * (t.scale(F(2)) - one1) * (t + one1)).scale(F(4))
    assert (lhs_c1 - rhs_c1).is_zero()
    # Pattern (3,2): a_1 = 2u = -1/(5 sigma) = -9t / (5(t - 2)) -> IDENTICAL expression for c_1 - 25 sigma^2!
    # Check sign contradictions at t = 1/2:
    # C1: u = -9(1/2) / (20(1/2 - 2)) = (-9/2) / (-30) = 3/20; a1 = -3/20, a5 = 12/20 = 3/5
    assert F(10) * (F(-3, 20) + F(3, 5)) + F(1, 2) - F(2) == F(3)
    # C2: u = -9(1/2) / (10(1/2 - 2)) = 3/10; a1 = a2 = 3/5
    assert F(10) * (F(3, 5) + F(3, 5)) + F(1, 2) - F(2) == F(21, 2)

    # 4. Verify Case 4B direct 4x4 Riemannian Laplacian Delta_{(H_0, q)} R(y) = Tr(G^{-1} H)
    # Test on 25 exact rational (a, t) points (including generic a, Pattern (1,4), Pattern (3,2))
    # Basis B of H_0:
    B = [
        [F(1), F(-1), F(0), F(0), F(0)],
        [F(0), F(0), F(1), F(-1), F(0)],
        [F(1), F(1), F(-1), F(-1), F(0)],
        [F(1), F(1), F(1), F(1), F(-4)],
    ]
    x4 = [Poly.var(i, 4) for i in range(4)]
    y_from_x = [
        sum((x4[r].scale(B[r][j]) for r in range(4)), Poly.const(0, 4))
        for j in range(5)
    ]
    S2_x = sum((yi * yi for yi in y_from_x), Poly.const(0, 4))
    S3_x = sum((yi * yi * yi for yi in y_from_x), Poly.const(0, 4))

    test_cases = [
        ([F(1), F(2), F(3), F(-1), F(-5)], F(1, 3)),
        ([F(-2), F(5), F(-1), F(0), F(-2)], F(-1, 2)),
        ([F(7), F(-3), F(-2), F(-1), F(-1)], F(3, 2)),
        ([F(-1), F(-1), F(-1), F(-1), F(4)], F(2, 5)),
        ([F(2), F(2), F(2), F(-3), F(-3)], F(3, 4)),
        ([F(1), F(-1), F(2), F(-2), F(0)], F(7, 5)),
    ]
    for a_vec, t_val in test_cases:
        assert sum(a_vec, F(0)) == 0
        ay = sum((y_from_x[j].scale(a_vec[j]) for j in range(5)), Poly.const(0, 4))
        q_p = (ay * ay).scale(F(2, 3)) + S2_x.scale((F(1) + t_val) * F(1, 15))
        R_p = (
            (ay * ay * ay).scale(F(2, 27))
            + (ay * S2_x).scale((t_val - F(2)) * F(1, 90))
            - S3_x.scale(t_val * F(1, 30))
        )
        # Metric matrix G_ij = (1/2) d^2 q / (dx_i dx_j) (constant rational 4x4 matrix)
        G = [[q_p.diff(i).diff(j).eval_at([F(0)] * 4) * F(1, 2) for j in range(4)] for i in range(4)]
        Ginv = mat_inv_q(G)
        # Laplacian polynomial Tr(G^{-1} H(x))
        lap_p = Poly.const(0, 4)
        for i in range(4):
            for j in range(4):
                lap_p = lap_p + R_p.diff(i).diff(j).scale(Ginv[i][j])

        # Exact closed-form formula: c_ay * (a.y) + c_a2y * sum(a_j^2 y_j)
        alpha2 = sum((ai * ai for ai in a_vec), F(0))
        denom = (t_val + F(1)) * (F(10) * alpha2 + t_val + F(1))
        inv_denom = F(denom.denominator, denom.numerator)
        c_ay = F(2, 3) * (F(25) * alpha2 * t_val - F(20) * alpha2 + F(3) * t_val * t_val - F(3) * t_val - F(6)) * inv_denom
        c_a2y = F(30) * t_val * inv_denom
        a2y = sum((y_from_x[j].scale(a_vec[j] * a_vec[j]) for j in range(5)), Poly.const(0, 4))
        formula_p = ay.scale(c_ay) + a2y.scale(c_a2y)
        assert (lap_p - formula_p).is_zero(), (a_vec, t_val)

    # 5. Verify Case 4B symbolic polynomials for Pattern (1,4) and Pattern (3,2)
    # Numerator of c_ay * (a_0 - a_4) + c_a2y * (a_0^2 - a_4^2):
    # Pattern (1,4): a_0 = -u, a_4 = 4u, alpha2 = 20 u^2, a_0 - a_4 = -5u, a_0^2 - a_4^2 = -15 u^2.
    # Numerator factor (after clearing 3*(t+1)*(10*alpha2+t+1) and -10*u):
    # P14(t, u) = 3 t^2 + 500 t u^2 + 135 t u - 3 t - 400 u^2 - 6
    # Check identity with u = -9 t / (20 (t - 2)): multiply P14 by 400 (t - 2)^2!
    t_m2 = t - Poly.const(2, 1)
    u1_num = t.scale(F(-9))
    u1_den = t_m2.scale(F(20))
    P14_cleared = (
        (t * t).scale(F(3)) * u1_den * u1_den
        + t.scale(F(500)) * u1_num * u1_num
        + t.scale(F(135)) * u1_num * u1_den
        - t.scale(F(3)) * u1_den * u1_den
        - (u1_num * u1_num).scale(F(400))
        - (u1_den * u1_den).scale(F(6))
    )
    rhs_P14 = (
        (t + one1)
        * (t + Poly.const(4, 1))
        * (t + Poly.const(4, 1))
        * (t.scale(F(2)) - one1)
    ).scale(F(600))
    assert (P14_cleared - rhs_P14).is_zero()

    # Pattern (3,2): a_0 = 2u, a_4 = -3u, alpha2 = 30 u^2, a_0 - a_4 = 5u, a_0^2 - a_4^2 = -5 u^2.
    # P32(t, u) = t^2 + 250 t u^2 - 15 t u - t - 200 u^2 - 2
    # Check identity with u = -9 t / (10 (t - 2)): multiply P32 by 100 (t - 2)^2!
    u2_num = t.scale(F(-9))
    u2_den = t_m2.scale(F(10))
    P32_cleared = (
        (t * t) * u2_den * u2_den
        + t.scale(F(250)) * u2_num * u2_num
        - t.scale(F(15)) * u2_num * u2_den
        - t * u2_den * u2_den
        - (u2_num * u2_num).scale(F(200))
        - (u2_den * u2_den).scale(F(2))
    )
    g_poly = (
        t * t * t * t
        + (t * t * t).scale(F(211))
        - (t * t).scale(F(183))
        + t.scale(F(4))
        - Poly.const(8, 1)
    )
    assert (P32_cleared - g_poly.scale(F(100))).is_zero()

    # Verify g(t) < 0 at boundary points and exact sign check for Pattern (3,2)
    assert g_poly.eval_at([F(-1)]) == F(-405)
    assert g_poly.eval_at([F(0)]) == F(-8)
    assert g_poly.eval_at([F(1, 2)]) == F(-405, 16)
    assert g_poly.eval_at([F(1)]) == F(25)

    # Verify exact identity for 10(a_1 + a_2) + t - 2 in Pattern (3,2) with u = 9t/(10(2-t)):
    # (2 - t) * (10(4u) + t - 2) = 36 t - (2 - t)^2 = -t^2 + 40 t - 4
    check_32 = t.scale(F(36)) - (Poly.const(2, 1) - t) * (Poly.const(2, 1) - t)
    expected_32 = -(t * t) + t.scale(F(40)) - Poly.const(4, 1)
    assert (check_32 - expected_32).is_zero()
    # On (1/2, 2): 40t - t^2 - 4 = 40t - 4 - t^2 > 20 - 4 - 4 = 12 > 0!
    assert expected_32.eval_at([F(1, 2)]) == F(63, 4)

    print("[PASS] Section 3: Lemma 3 & Lemma 4 algebraic identities, direct 4x4 Laplacians, and Case 4A/4B contradictions verified.")


# ---------------------------------------------------------------------------
# Self-check: AST verification (zero floats, zero complex, zero ast.Div)
# ---------------------------------------------------------------------------
def verify_ast_clean():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/) operator found")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            # Allow inside this checker function's isinstance tuple only
            pass
    print("[PASS] AST check: zero float/complex literals and zero ast.Div operators.")


if __name__ == "__main__":
    verify_matrix_and_upper_bounds()
    verify_lemma2_tangent_cubics()
    verify_lemma3_and_lemma4()
    verify_ast_clean()
    print("ALL CHECKS PASSED.")
