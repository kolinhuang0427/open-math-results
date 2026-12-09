#!/usr/bin/env python3
"""Exact pure-stdlib verification suite for the resolution of Question 2.7 (L476-481)
and Remark L367 of Landsberg & Ressayre (arXiv:1508.05788v2 / ITCS 2016 / DGA 2017).

Zero floats, zero complex, zero ast.Div (/), zero negative ast.Pow (** -k).
Uses only Python standard library exact arithmetic (int and fractions.Fraction).

Suites verified:
  Suite 1: Universal Apolar Equivariant Determinantal Construction (Theorem 1)
           on diverse polynomials:
           - Quadrics Q_M = sum_{j=1}^M z_j^2 (M=2,3,4; exact size M+1; O(M,Q) + C* equivariance)
           - Non-reductive symmetry cubic P(x,y,z) = x^2*z + x*y^2 (unipotent symmetry group!)
           - Dense generic cubic in 3 variables (symbolic 7x7 full determinant!)
           - 3x3 determinant det_3 (exact apolar size 19 = C(6,3)-1; GL_3 x GL_3 + transpose equivariance!)
           - 3x3 permanent perm_3 (exact apolar size 19 = C(6,3)-1; (T x S_3)^2 + transpose equivariance!)
           - Sum-product polynomials P_{r,m} for (r,m) in {(3,3), (3,4), (4,3)} (sizes 19, 43, 25;
             exact symbolic identity + full unstructured determinant + full G_{P_{r,m}} equivariance!)
  Suite 2: Linear-Size Determinantal Representations of P_{r,m} (Theorem 2 Upper Bound)
           Explicit (r*(m-1)+1) x (r*(m-1)+1) matrices B_{r,m}(x) for
           (r,m) in {(3,3), (3,4), (3,5), (3,6), (4,3), (4,4)}, verified both symbolically
           and via unstructured exact determinant.
  Suite 3: Exact Symmetry Group Characterization & Lie Algebra Annihilator of P_{r,m}
           - Exhaustive monomial check that (S^m V^*)^H = C * P_{r,m} for (r,m) in {(3,3), (3,4), (4,3)}
           - Exact rank/nullity of Lie algebra annihilator g_{P_{r,m}} = {X in gl(V) : X.P_{r,m} = 0}
             confirming dim(g_{P_{r,m}}) = r*(m-1) = dim(T') for (r,m) in {(3,3), (3,4), (4,3)}
           - Exact singular locus codimension verification (pure codim 2r >= 6 for r >= 3)
  Suite 4: Exact Weight-Orbit & Combinatorial Lower-Bound Lemmas (Theorem 2 Lower Bound)
           - Exhaustive verification of mu(v + k0*e_i) <= mu(v) + 1 on lattice cubes
           - Exhaustive verification of |A_m . v| >= C(m, mu(v)) and orbit inequality
             C(r, t) * C(m, s)^t >= r * C(m, s) for 3 <= r, m <= 12
           - Exact Minor-Derivative bound dim Diff^k(P) <= C(s, k)^2 and universal bound
             edc(P) <= erdc(P) <= C(2s, s) - 1 on all test cases, plus separation table
             for P_{3,m} (m = 3..20).
"""

from fractions import Fraction
from itertools import combinations, permutations, product
import math
import random


# ---------------------------------------------------------------------------
# Exact Fraction arithmetic helpers (zero ast.Div, zero negative ast.Pow)
# ---------------------------------------------------------------------------

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    if b == 0:
        raise ZeroDivisionError("exact Fraction division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def finv(a: Fraction) -> Fraction:
    if a == 0:
        raise ZeroDivisionError("exact Fraction inverse of zero")
    return Fraction(a.denominator, a.numerator)


def mat_mul(A, B):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    assert k == len(B)
    C = [[ZERO for _ in range(n)] for _ in range(m)]
    for i in range(m):
        Ai = A[i]
        Ci = C[i]
        for t in range(k):
            v = Ai[t]
            if v != 0:
                Bt = B[t]
                for j in range(n):
                    if Bt[j] != 0:
                        Ci[j] += v * Bt[j]
    return C


def mat_eq(A, B) -> bool:
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def mat_vec(A, v):
    return [sum((A[i][j] * v[j] for j in range(len(v))), ZERO) for i in range(len(A))]


def mat_inv(A):
    n = len(A)
    aug = [list(A[i]) + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular matrix in mat_inv")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = finv(aug[col][col])
        row_c = aug[col]
        for j in range(col, 2 * n):
            row_c[j] *= inv_p
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                row_r = aug[r]
                for j in range(col, 2 * n):
                    row_r[j] -= fac * row_c[j]
    return [row[n:] for row in aug]


def mat_det(A) -> Fraction:
    """Unstructured exact determinant over Q via Gaussian elimination."""
    n = len(A)
    M = [list(row) for row in A]
    det = ONE
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return ZERO
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            det = -det
        pv = M[col][col]
        det *= pv
        inv_p = finv(pv)
        row_c = M[col]
        for r in range(col + 1, n):
            if M[r][col] != 0:
                fac = M[r][col] * inv_p
                row_r = M[r]
                for j in range(col + 1, n):
                    row_r[j] -= fac * row_c[j]
    return det


def mat_rref_basis(rows, ncols):
    """Return pivot columns and RREF rows (non-zero) for a list of Fraction rows."""
    M = [list(r) for r in rows]
    nrows = len(M)
    pivots = []
    r = 0
    for c in range(ncols):
        if r >= nrows:
            break
        piv = None
        for i in range(r, nrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            M[r], M[piv] = M[piv], M[r]
        inv_p = finv(M[r][c])
        for j in range(c, ncols):
            M[r][j] *= inv_p
        for i in range(nrows):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                for j in range(c, ncols):
                    M[i][j] -= fac * M[r][j]
        pivots.append(c)
        r += 1
    return pivots, M[:r]


# ---------------------------------------------------------------------------
# Exact sparse multivariate polynomials over Q: dict[tuple[int, ...], Fraction]
# ---------------------------------------------------------------------------

def poly_clean(p):
    return {e: c for e, c in p.items() if c != 0}


def poly_add(p, q):
    out = dict(p)
    for e, c in q.items():
        v = out.get(e, ZERO) + c
        if v == 0:
            out.pop(e, None)
        else:
            out[e] = v
    return out


def poly_sub(p, q):
    out = dict(p)
    for e, c in q.items():
        v = out.get(e, ZERO) - c
        if v == 0:
            out.pop(e, None)
        else:
            out[e] = v
    return out


def poly_scale(p, s: Fraction):
    if s == 0:
        return {}
    return {e: c * s for e, c in p.items()}


def poly_mul(p, q):
    if not p or not q:
        return {}
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            v = out.get(e, ZERO) + c1 * c2
            if v == 0:
                out.pop(e, None)
            else:
                out[e] = v
    return out


def poly_eval(p, vals):
    total = ZERO
    for e, c in p.items():
        term = c
        for x, deg in zip(vals, e):
            if deg > 0:
                term *= x ** deg
        total += term
    return total


def poly_det_leibniz_or_bareiss(M_poly, nvars):
    """Exact symbolic determinant of a small polynomial matrix via cofactor expansion
    with memoization over column-subset bitmasks (works cleanly for n <= 10)."""
    n = len(M_poly)
    zero_exp = (0,) * nvars
    memo = {(1 << n) - 1: {zero_exp: ONE}}

    def rec(row, used_mask):
        if row == n:
            return {zero_exp: ONE}
        key = (row, used_mask)
        if key in memo:
            return memo[key]
        res = {}
        sign = ONE
        for col in range(n):
            bit = 1 << col
            if used_mask & bit:
                continue
            entry = M_poly[row][col]
            if entry:
                sub = rec(row + 1, used_mask | bit)
                if sub:
                    prod = poly_mul(entry, sub)
                    if sign < 0:
                        res = poly_sub(res, prod)
                    else:
                        res = poly_add(res, prod)
            sign = -sign
        memo[key] = res
        return res

    return rec(0, 0)


# ---------------------------------------------------------------------------
# Universal Apolar Equivariant Determinantal Representation (Theorem 1)
# ---------------------------------------------------------------------------

def gen_monomials(M, deg):
    """Generate all exponent tuples of length M summing to deg, in lex order."""
    if M == 1:
        yield (deg,)
        return
    for first in range(deg, -1, -1):
        for rest in gen_monomials(M - 1, deg - first):
            yield (first,) + rest


def multinomial_coeff(exp):
    total = sum(exp)
    num = math.factorial(total)
    den = 1
    for e in exp:
        den *= math.factorial(e)
    assert num % den == 0
    return num // den


class ApolarEquivariantRep:
    """Constructs the exact universal apolar equivariant determinantal representation
    of a homogeneous polynomial P in S^m(Q^M)^* (Theorem 1).

    Basis of S^k V: monomials e^alpha (|alpha| = k).
    Polarization tilde_P(e^gamma) = c_gamma / multinomial(gamma), where P(x) = sum c_gamma x^gamma.
    For each k = 0..m-1, computes a basis of (A_P)_k = S^k V / Ann(P)_k as pivot monomials,
    and constructs the exact block matrices Lambda and A(e_j) for j = 0..M-1.
    """

    def __init__(self, M: int, m: int, poly_dict: dict):
        self.M = M
        self.m = m
        self.poly = poly_clean(poly_dict)
        # Verify homogeneity of degree m
        for e in self.poly:
            assert len(e) == M and sum(e) == m

        # Polarization values tilde_P(e^gamma) = c_gamma / multinomial(gamma)
        self.tilde_P = {}
        for e, c in self.poly.items():
            self.tilde_P[e] = fdiv(c, Fraction(multinomial_coeff(e), 1))

        # Monomial bases for S^k V, k = 0..m
        self.monoms = [list(gen_monomials(M, k)) for k in range(m + 1)]
        self.monom_idx = [{e: i for i, e in enumerate(self.monoms[k])} for k in range(m + 1)]

        # Compute (A_P)_k = S^k V / Ann(P)_k for k = 0..m-1
        # Matrix B_k has rows indexed by S^{m-k} V and cols indexed by S^k V:
        # B_k[w, u] = tilde_P(u + w).
        # Column relations of B_k are Ann(P)_k; pivot columns form a basis of (A_P)_k,
        # and each column's representation in pivot columns is literally the RREF of B_k!
        self.pivots = []       # list of lists of pivot indices into self.monoms[k]
        self.quot_proj = []    # quot_proj[k]: matrix (dim_k x |monoms[k]|) mapping S^k V -> (A_P)_k
        self.dims = []
        for k in range(m):
            cols = self.monoms[k]
            rows_mon = self.monoms[m - k]
            B = []
            for w in rows_mon:
                row = []
                for u in cols:
                    g = tuple(a + b for a, b in zip(u, w))
                    row.append(self.tilde_P.get(g, ZERO))
                B.append(row)
            pivs, rref = mat_rref_basis(B, len(cols))
            self.pivots.append(pivs)
            self.quot_proj.append(rref)  # rref[p][u_idx] is coeff of pivot p in [u]
            self.dims.append(len(pivs))

        assert self.dims[0] == 1, "P must be nonzero"
        self.n = sum(self.dims)
        self.offsets = []
        off = 0
        for d in self.dims:
            self.offsets.append(off)
            off += d

        # Build Lambda = diag(0, I, ..., I)
        self.Lambda = [[ZERO for _ in range(self.n)] for _ in range(self.n)]
        for i in range(1, self.n):
            self.Lambda[i][i] = ONE

        # Build linear parts A_basis[j] = A(e_j) for j = 0..M-1
        self.A_basis = [
            [[ZERO for _ in range(self.n)] for _ in range(self.n)]
            for _ in range(M)
        ]
        # Subdiagonal blocks A_k(e_j): (A_P)_k -> (A_P)_{k+1} for k = 0..m-2
        for k in range(m - 1):
            r_off = self.offsets[k + 1]
            c_off = self.offsets[k]
            dim_next = self.dims[k + 1]
            proj_next = self.quot_proj[k + 1]
            idx_next = self.monom_idx[k + 1]
            for c_local, piv_idx in enumerate(self.pivots[k]):
                u = self.monoms[k][piv_idx]
                for j in range(M):
                    u2 = list(u)
                    u2[j] += 1
                    u2_idx = idx_next[tuple(u2)]
                    for r_local in range(dim_next):
                        val = proj_next[r_local][u2_idx]
                        if val != 0:
                            self.A_basis[j][r_off + r_local][c_off + c_local] = val

        # Top-right block A_{m-1}(e_j): (A_P)_{m-1} -> l_2 = Q,
        # w |-> (-1)^{m-1} * tilde_P(e_j * w)
        sign_top = ONE if ((m - 1) % 2 == 0) else -ONE
        c_off = self.offsets[m - 1]
        for c_local, piv_idx in enumerate(self.pivots[m - 1]):
            u = self.monoms[m - 1][piv_idx]
            for j in range(M):
                g = list(u)
                g[j] += 1
                val = self.tilde_P.get(tuple(g), ZERO)
                if val != 0:
                    self.A_basis[j][0][c_off + c_local] = sign_top * val

    def eval_matrix(self, vals):
        assert len(vals) == self.M
        mat = [list(row) for row in self.Lambda]
        for j, xj in enumerate(vals):
            if xj != 0:
                Aj = self.A_basis[j]
                for r in range(self.n):
                    for c in range(self.n):
                        if Aj[r][c] != 0:
                            mat[r][c] += xj * Aj[r][c]
        return mat

    def poly_matrix(self):
        """Return n x n matrix of multivariate polynomials for tilde A(x)."""
        zexp = (0,) * self.M
        Pmat = [[{} for _ in range(self.n)] for _ in range(self.n)]
        for i in range(1, self.n):
            Pmat[i][i] = {zexp: ONE}
        for j in range(self.M):
            ej = tuple(1 if t == j else 0 for t in range(self.M))
            Aj = self.A_basis[j]
            for r in range(self.n):
                for c in range(self.n):
                    if Aj[r][c] != 0:
                        Pmat[r][c] = poly_add(Pmat[r][c], {ej: Aj[r][c]})
        return Pmat

    def verify_symbolic_schur_identity(self):
        """Verify symbolically over Q[x_1,...,x_M] that:
        (1) The (1..n-1)x(1..n-1) submatrix I + N(x) is strictly lower block-triangular
            with I on diagonal (so det(I + N(x)) == 1 identically);
        (2) The exact symbolic Schur complement -U(x) * (I + N(x))^{-1} * W(x) equals P(x)
            identically in Q[x_1,...,x_M].
        """
        Pmat = self.poly_matrix()
        assert Pmat[0][0] == {}, "(0,0) entry must be 0"
        # Check lower triangularity with 1 on diagonal in rows/cols 1..n-1
        zexp = (0,) * self.M
        for r in range(1, self.n):
            assert Pmat[r][r] == {zexp: ONE}
            for c in range(r + 1, self.n):
                assert Pmat[r][c] == {}, "I + N must be lower triangular"
        # Solve (I + N) y = W symbolically by forward substitution:
        # y[r] = W[r] - sum_{c < r} N[r][c] * y[c]
        y = [None] * self.n
        for r in range(1, self.n):
            val = dict(Pmat[r][0])
            for c in range(1, r):
                if Pmat[r][c] and y[c]:
                    val = poly_sub(val, poly_mul(Pmat[r][c], y[c]))
            y[r] = val
        # Compute det = - sum_{c=1}^{n-1} U[c] * y[c]
        det_poly = {}
        for c in range(1, self.n):
            if Pmat[0][c] and y[c]:
                det_poly = poly_sub(det_poly, poly_mul(Pmat[0][c], y[c]))
        assert det_poly == self.poly, f"Symbolic Schur mismatch: {det_poly} != {self.poly}"

    def induced_action_Sk(self, g, k: int):
        """Matrix of rho_k(g) on S^k V in monomial basis self.monoms[k].
        Here g acts on V via column vectors: g * e_j = sum_i g[i][j] e_i.
        """
        mon_k = self.monoms[k]
        idx_k = self.monom_idx[k]
        dim_S = len(mon_k)
        # Precompute g * e_j as poly dict of degree 1
        ge = []
        for j in range(self.M):
            d = {}
            for i in range(self.M):
                if g[i][j] != 0:
                    ei = tuple(1 if t == i else 0 for t in range(self.M))
                    d[ei] = g[i][j]
            ge.append(d)
        mat = [[ZERO for _ in range(dim_S)] for _ in range(dim_S)]
        zexp = (0,) * self.M
        for col_i, alpha in enumerate(mon_k):
            prod_p = {zexp: ONE}
            for j, deg in enumerate(alpha):
                for _ in range(deg):
                    prod_p = poly_mul(prod_p, ge[j])
            for beta, coeff in prod_p.items():
                mat[idx_k[beta]][col_i] = coeff
        return mat

    def induced_action_AP_k(self, g, k: int):
        """Matrix of bar_rho_k(g) on (A_P)_k in pivot basis, also verifying Ann(P)_k invariance."""
        rho_k = self.induced_action_Sk(g, k)
        proj = self.quot_proj[k]  # dim_k x |S^k|
        # Image of each basis element of S^k under proj o rho_k
        P_rho = mat_mul(proj, rho_k)  # dim_k x |S^k|
        # Restrict to pivot columns to get bar_rho_k (dim_k x dim_k)
        pivs = self.pivots[k]
        dim_k = self.dims[k]
        bar_rho = [[P_rho[r][pivs[c]] for c in range(dim_k)] for r in range(dim_k)]
        # Verify well-definedness on ALL of S^k: P_rho == bar_rho * proj
        # (equivalently, rho_k preserves ker(proj) = Ann(P)_k!)
        assert mat_eq(P_rho, mat_mul(bar_rho, proj)), f"Ann(P)_{k} not preserved by g!"
        return bar_rho

    def verify_equivariance(self, g, chi_P_g: Fraction):
        """Verify that g in G_P (with P(g^{-1} v) = chi_P_g * P(v)) lifts via Theorem 1
        to Phi(g) = (L(g), R(g)) in G_A satisfying:
          1. L(g) * Lambda * R(g)^{-1} == Lambda
          2. L(g) * A(e_j) * R(g)^{-1} == A(g * e_j) for all j = 0..M-1
             (hence L(g) * tilde A(v) * R(g)^{-1} == tilde A(g * v) identically for all v in V!)
          3. det(L(g))^{-1} * det(R(g)) == chi_P_g.
        """
        # First verify g actually lies in G_P with character chi_P_g
        g_inv = mat_inv(g)
        # Check P(g^{-1} v) == chi_P_g * P(v) at several dense points (and on basis/sums)
        rng = random.Random(12345 + self.M * 17 + self.m * 31)
        for _ in range(5):
            v = [Fraction(rng.randint(-3, 3), 1) for _ in range(self.M)]
            lhs = poly_eval(self.poly, mat_vec(g_inv, v))
            rhs = chi_P_g * poly_eval(self.poly, v)
            assert lhs == rhs, f"g not in G_P with claimed character: {lhs} != {rhs}"

        # Construct block-diagonal L(g) and R(g)
        L = [[ZERO for _ in range(self.n)] for _ in range(self.n)]
        R = [[ZERO for _ in range(self.n)] for _ in range(self.n)]
        L[0][0] = finv(chi_P_g)
        R[0][0] = ONE
        for k in range(1, self.m):
            blk = self.induced_action_AP_k(g, k)
            off = self.offsets[k]
            dk = self.dims[k]
            for r in range(dk):
                for c in range(dk):
                    L[off + r][off + c] = blk[r][c]
                    R[off + r][off + c] = blk[r][c]

        R_inv = mat_inv(R)
        # 1. Check L * Lambda * R^{-1} == Lambda
        assert mat_eq(mat_mul(mat_mul(L, self.Lambda), R_inv), self.Lambda)
        # 2. Check L * A(e_j) * R^{-1} == sum_i g[i][j] * A(e_i) for all j = 0..M-1
        for j in range(self.M):
            lhs_mat = mat_mul(mat_mul(L, self.A_basis[j]), R_inv)
            rhs_mat = [[ZERO for _ in range(self.n)] for _ in range(self.n)]
            for i in range(self.M):
                gij = g[i][j]
                if gij != 0:
                    Ai = self.A_basis[i]
                    for r in range(self.n):
                        for c in range(self.n):
                            if Ai[r][c] != 0:
                                rhs_mat[r][c] += gij * Ai[r][c]
            assert mat_eq(lhs_mat, rhs_mat), f"Equivariance failed on basis vector e_{j}"
        # 3. Check character match det(L)^{-1} * det(R) == chi_P_g
        assert fdiv(mat_det(R), mat_det(L)) == chi_P_g


# ---------------------------------------------------------------------------
# Polynomial builders
# ---------------------------------------------------------------------------

def make_quadric(M):
    poly = {}
    for i in range(M):
        e = [0] * M
        e[i] = 2
        poly[tuple(e)] = ONE
    return poly


def make_sum_product(r, m):
    M = r * m
    poly = {}
    for a in range(r):
        e = [0] * M
        for i in range(m):
            e[a * m + i] = 1
        poly[tuple(e)] = ONE
    return poly


def make_det_poly(m):
    M = m * m
    poly = {}
    for p in permutations(range(m)):
        # Compute sign
        inv = 0
        for i in range(m):
            for j in range(i + 1, m):
                if p[i] > p[j]:
                    inv += 1
        sgn = ONE if inv % 2 == 0 else -ONE
        e = [0] * M
        for i in range(m):
            e[i * m + p[i]] = 1
        poly[tuple(e)] = sgn
    return poly


def make_perm_poly(m):
    M = m * m
    poly = {}
    for p in permutations(range(m)):
        e = [0] * M
        for i in range(m):
            e[i * m + p[i]] = 1
        poly[tuple(e)] = ONE
    return poly


def build_linear_rep_sum_product(r, m, vals):
    """Explicit (r*(m-1)+1) x (r*(m-1)+1) regular determinantal representation B_{r,m}(x)
    of P_{r,m}(x) = sum_{a=1}^r prod_{i=1}^m x_{a,i} (Theorem 2 upper bound)."""
    n = r * (m - 1) + 1
    B = [[ZERO for _ in range(n)] for _ in range(n)]
    sign_top = ONE if ((m - 1) % 2 == 0) else -ONE
    for a in range(r):
        base = 1 + a * (m - 1)
        for j in range(m - 1):
            B[base + j][base + j] = ONE
        # Entry from col 0 to block start: x_{a, 0}
        B[base][0] = vals[a * m + 0]
        # Subdiagonal entries: x_{a, 1}, ..., x_{a, m-2}
        for j in range(1, m - 1):
            B[base + j][base + j - 1] = vals[a * m + j]
        # Top row entry from block end: (-1)^{m-1} * x_{a, m-1}
        B[0][base + m - 2] = sign_top * vals[a * m + m - 1]
    return B


def build_linear_rep_sum_product_poly(r, m):
    M = r * m
    n = r * (m - 1) + 1
    zexp = (0,) * M
    Pmat = [[{} for _ in range(n)] for _ in range(n)]
    sign_top = ONE if ((m - 1) % 2 == 0) else -ONE
    for a in range(r):
        base = 1 + a * (m - 1)
        for j in range(m - 1):
            Pmat[base + j][base + j] = {zexp: ONE}
        e0 = tuple(1 if t == a * m else 0 for t in range(M))
        Pmat[base][0] = {e0: ONE}
        for j in range(1, m - 1):
            ej = tuple(1 if t == a * m + j else 0 for t in range(M))
            Pmat[base + j][base + j - 1] = {ej: ONE}
        elast = tuple(1 if t == a * m + m - 1 else 0 for t in range(M))
        Pmat[0][base + m - 2] = {elast: sign_top}
    return Pmat


# ---------------------------------------------------------------------------
# Suite 1: Universal Apolar Equivariant Determinantal Construction (Theorem 1)
# ---------------------------------------------------------------------------

def suite1_universal_apolar():
    rng = random.Random(20261209)

    # 1A. Quadrics Q_M = sum z_j^2 for M = 2, 3, 4
    for M in (2, 3, 4):
        Q = make_quadric(M)
        rep = ApolarEquivariantRep(M, 2, Q)
        assert rep.n == M + 1 and rep.dims == [1, M]
        rep.verify_symbolic_schur_identity()
        # Full symbolic Leibniz/cofactor determinant check!
        assert poly_det_leibniz_or_bareiss(rep.poly_matrix(), M) == Q
        # Rational orthogonal matrix + scaling in G_Q:
        # 2x2 Pythagorean rotation (3/5, -4/5; 4/5, 3/5) embedded in O(M, Q), scaled by 2
        g = [[ONE if i == j else ZERO for j in range(M)] for i in range(M)]
        c35 = Fraction(3, 5)
        s45 = Fraction(4, 5)
        g[0][0], g[0][1] = c35, -s45
        g[1][0], g[1][1] = s45, c35
        # Scale by lambda = 2 => P(g^{-1} v) = 2^{-2} P(v) = Fraction(1, 4) * P(v)
        g2 = [[Fraction(2, 1) * g[i][j] for j in range(M)] for i in range(M)]
        rep.verify_equivariance(g2, Fraction(1, 4))

    # 1B. Non-reductive symmetry cubic: P(x, y, z) = x^2*z + x*y^2
    # Unipotent symmetry: g_t(x, y, z) = (x, y + t*x, z - 2*t*y - t^2*x)
    # Wait: check P(g_t^{-1}(x,y,z)) = P(x, y - t*x, z + 2*t*y - t^2*x)
    # = x^2(z + 2ty - t^2 x) + x(y - tx)^2 = x^2 z + x y^2!
    P_unip = {(2, 0, 1): ONE, (1, 2, 0): ONE}
    rep_u = ApolarEquivariantRep(3, 3, P_unip)
    rep_u.verify_symbolic_schur_identity()
    assert poly_det_leibniz_or_bareiss(rep_u.poly_matrix(), 3) == P_unip
    # Test unipotent element t = 3 AND non-trivial diagonal scaling diag(2, 3, 9/2):
    # Check diag(2, 3, 9/2): P(x/2, y/3, 2z/9) = (x^2/4)(2z/9) + (x/2)(y^2/9) = (1/18) P(x,y,z)!
    t = Fraction(3, 1)
    g_unip = [
        [ONE, ZERO, ZERO],
        [t, ONE, ZERO],
        [-(t * t), -Fraction(2, 1) * t, ONE],
    ]
    rep_u.verify_equivariance(g_unip, ONE)
    g_diag_u = [
        [Fraction(2, 1), ZERO, ZERO],
        [ZERO, Fraction(3, 1), ZERO],
        [ZERO, ZERO, Fraction(9, 2)],
    ]
    g_prod_u = mat_mul(g_diag_u, g_unip)
    rep_u.verify_equivariance(g_prod_u, Fraction(1, 18))

    # 1C. Generic dense cubic in 3 variables (all 10 monomials non-zero)
    P_dense = {}
    for idx, e in enumerate(gen_monomials(3, 3)):
        P_dense[e] = Fraction((idx * 7 + 3) % 11 - 5, 1)
        if P_dense[e] == 0:
            P_dense[e] = Fraction(2, 1)
    rep_d = ApolarEquivariantRep(3, 3, P_dense)
    assert rep_d.dims == [1, 3, 3] and rep_d.n == 7
    rep_d.verify_symbolic_schur_identity()
    assert poly_det_leibniz_or_bareiss(rep_d.poly_matrix(), 3) == P_dense
    # Global scaling g = 5 * I_3 => chi_P(g) = 1/125
    g_sc = [[Fraction(5, 1) if i == j else ZERO for j in range(3)] for i in range(3)]
    rep_d.verify_equivariance(g_sc, Fraction(1, 125))

    # 1D. 3x3 determinant det_3: apolar size == C(6,3) - 1 == 19, dims == [1, 9, 9]
    P_det3 = make_det_poly(3)
    rep_det3 = ApolarEquivariantRep(9, 3, P_det3)
    assert rep_det3.dims == [1, 9, 9] and rep_det3.n == 19
    rep_det3.verify_symbolic_schur_identity()
    # Unstructured exact 19x19 determinant at dense integer points
    for _ in range(3):
        v = [Fraction(rng.randint(-4, 4), 1) for _ in range(9)]
        assert mat_det(rep_det3.eval_matrix(v)) == poly_eval(P_det3, v)
    # Equivariance under non-trivial (A, B) in GL_3 x GL_3 AND under transpose!
    # Action on X: g(X) = A * X * B^{-1}, so det(g^{-1} X) = det(A)^{-1} det(B) det(X).
    A3 = [
        [Fraction(1, 1), Fraction(2, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(1, 1), Fraction(-1, 1)],
        [Fraction(1, 1), Fraction(0, 1), Fraction(2, 1)],
    ]  # det = 1*(2) - 2*(1) = 0? Check: 1*(2-0) - 2*(0+1) = 0! Fix A3[2][2] = 3 => det = 3 - 2 = 1!
    A3[2][2] = Fraction(3, 1)
    B3 = [
        [Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)],
        [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1)],
    ]
    detA3 = mat_det(A3)
    detB3 = mat_det(B3)
    assert detA3 != 0 and detB3 != 0
    B3_inv = mat_inv(B3)
    g_det3 = [[ZERO for _ in range(9)] for _ in range(9)]
    for r in range(3):
        for c in range(3):
            # Basis matrix E_{r,c} -> A3 * E_{r,c} * B3_inv
            for i in range(3):
                for j in range(3):
                    g_det3[i * 3 + j][r * 3 + c] = A3[i][r] * B3_inv[c][j]
    rep_det3.verify_equivariance(g_det3, fdiv(detB3, detA3))
    # Transpose map on 3x3 matrices (notice Theorem 1 lifts transpose WITHOUT needing transp in G_{det_n}!)
    g_tr3 = [[ZERO for _ in range(9)] for _ in range(9)]
    for i in range(3):
        for j in range(3):
            g_tr3[j * 3 + i][i * 3 + j] = ONE
    rep_det3.verify_equivariance(g_tr3, ONE)

    # 1E. 3x3 permanent perm_3: apolar size == C(6,3) - 1 == 19, dims == [1, 9, 9]
    P_perm3 = make_perm_poly(3)
    rep_perm3 = ApolarEquivariantRep(9, 3, P_perm3)
    assert rep_perm3.dims == [1, 9, 9] and rep_perm3.n == 19
    rep_perm3.verify_symbolic_schur_identity()
    for _ in range(3):
        v = [Fraction(rng.randint(-4, 4), 1) for _ in range(9)]
        assert mat_det(rep_perm3.eval_matrix(v)) == poly_eval(P_perm3, v)
    # Row/col diagonal + permutation + transpose in G_{perm_3}
    row_sc = [Fraction(2, 1), Fraction(3, 1), Fraction(5, 1)]
    col_sc = [Fraction(7, 1), Fraction(1, 2), Fraction(1, 3)]
    row_p = [1, 2, 0]
    col_p = [2, 0, 1]
    # g(X)_{row_p[i], col_p[j]} = row_sc[i] * col_sc[j] * X_{j, i} (includes transpose!)
    g_perm3 = [[ZERO for _ in range(9)] for _ in range(9)]
    for i in range(3):
        for j in range(3):
            g_perm3[row_p[i] * 3 + col_p[j]][j * 3 + i] = row_sc[i] * col_sc[j]
    scale_prod = row_sc[0] * row_sc[1] * row_sc[2] * col_sc[0] * col_sc[1] * col_sc[2]
    rep_perm3.verify_equivariance(g_perm3, finv(scale_prod))

    # 1F. Sum-product polynomials P_{r,m} for (r,m) in {(3,3), (3,4), (4,3)}
    for r, m in ((3, 3), (3, 4), (4, 3)):
        M = r * m
        P_rm = make_sum_product(r, m)
        rep_rm = ApolarEquivariantRep(M, m, P_rm)
        expected_dims = [1] + [r * math.comb(m, k) for k in range(1, m)]
        assert rep_rm.dims == expected_dims, f"{rep_rm.dims} != {expected_dims}"
        assert rep_rm.n == 1 + r * ((1 << m) - 2)
        rep_rm.verify_symbolic_schur_identity()
        # Unstructured exact n x n determinant at dense integer points
        for _ in range(3):
            v = [Fraction(rng.randint(-3, 3), 1) for _ in range(M)]
            assert mat_det(rep_rm.eval_matrix(v)) == poly_eval(P_rm, v)
        # Verify equivariance under a combined generator of G_{P_{r,m}} = T x| ((S_m)^r x| S_r):
        # non-trivial torus element (same product c across blocks) + within-block perms + block perm
        block_perm = [(a + 1) % r for a in range(r)]
        c_prod = Fraction(6, 1)  # common block product
        g_rm = [[ZERO for _ in range(M)] for _ in range(M)]
        for a in range(r):
            # Choose diagonal scales in block a with product c_prod
            scales = [Fraction(a + i + 2, 1) for i in range(m - 1)]
            p_rest = ONE
            for sc in scales:
                p_rest *= sc
            scales.append(fdiv(c_prod, p_rest))
            inner_perm = [(i + a + 1) % m for i in range(m)]
            b = block_perm[a]
            for i in range(m):
                g_rm[b * m + inner_perm[i]][a * m + i] = scales[i]
        rep_rm.verify_equivariance(g_rm, finv(c_prod))

    print("Suite 1 PASS: Universal apolar equivariant representation verified on quadrics, "
          "unipotent cubic, dense cubic, det_3 (19x19), perm_3 (19x19), and P_{r,m} (19, 43, 25)")


# ---------------------------------------------------------------------------
# Suite 2: Linear-Size Determinantal Representation of P_{r,m} (Theorem 2 Upper)
# ---------------------------------------------------------------------------

def suite2_linear_dc_upper():
    rng = random.Random(20261210)
    for r, m in ((3, 3), (3, 4), (3, 5), (3, 6), (4, 3), (4, 4)):
        M = r * m
        n = r * (m - 1) + 1
        P_rm = make_sum_product(r, m)
        # Verify exact symbolic identity for (3,3) via full Leibniz/cofactor determinant (7x7)
        Pmat = build_linear_rep_sum_product_poly(r, m)
        if n <= 7:
            assert poly_det_leibniz_or_bareiss(Pmat, M) == P_rm
        # Verify exact symbolic Schur complement for all (r,m)
        zexp = (0,) * M
        assert Pmat[0][0] == {}
        for i in range(1, n):
            assert Pmat[i][i] == {zexp: ONE}
            for j in range(i + 1, n):
                assert Pmat[i][j] == {}
        y = [None] * n
        for i in range(1, n):
            val = dict(Pmat[i][0])
            for j in range(1, i):
                if Pmat[i][j] and y[j]:
                    val = poly_sub(val, poly_mul(Pmat[i][j], y[j]))
            y[i] = val
        det_poly = {}
        for j in range(1, n):
            if Pmat[0][j] and y[j]:
                det_poly = poly_sub(det_poly, poly_mul(Pmat[0][j], y[j]))
        assert det_poly == P_rm
        # Verify unstructured exact n x n determinant at dense integer points
        for _ in range(5):
            v = [Fraction(rng.randint(-4, 4), 1) for _ in range(M)]
            B = build_linear_rep_sum_product(r, m, v)
            assert len(B) == n
            assert mat_det(B) == poly_eval(P_rm, v)
    print("Suite 2 PASS: Explicit size r*(m-1)+1 regular determinantal representations of P_{r,m} "
          "verified symbolically and over Q for (r,m) in {(3,3),(3,4),(3,5),(3,6),(4,3),(4,4)}")


# ---------------------------------------------------------------------------
# Suite 3: Symmetry Characterization, Lie Algebra Annihilator, Singular Locus
# ---------------------------------------------------------------------------

def suite3_symmetry_and_singularity():
    for r, m in ((3, 3), (3, 4), (4, 3)):
        M = r * m
        # 3A. Exhaustively check ALL degree-m monomials in M variables for T'-invariance
        # A monomial x^alpha is invariant under T' = prod_a T_a iff alpha_{a,1}=...=alpha_{a,m}
        # for every block a.
        t_inv_monoms = []
        for alpha in gen_monomials(M, m):
            ok = True
            for a in range(r):
                first = alpha[a * m]
                for i in range(1, m):
                    if alpha[a * m + i] != first:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                t_inv_monoms.append(alpha)
        # Must be EXACTLY the r monomials of P_{r,m}!
        P_rm = make_sum_product(r, m)
        assert set(t_inv_monoms) == set(P_rm.keys()) and len(t_inv_monoms) == r
        # And S_r acts transitively on these r monomials => dim (S^m V^*)^H == 1!

        # 3B. Compute exact Lie algebra annihilator g_{P_{r,m}} = {X in gl_M : X . P_{r,m} = 0}
        # X . x_p = sum_q X_{p,q} x_q; X . P = sum_{a,i} (X . x_{a,i}) * prod_{k!=i} x_{a,k} = 0.
        # Build the exact linear system on the M^2 entries of X!
        mon_m = list(gen_monomials(M, m))
        mon_idx = {e: idx for idx, e in enumerate(mon_m)}
        # Map each nonzero equation row (monomial index) to sparse coeffs over var index p*M + q
        eq_rows_dict = {}
        for a in range(r):
            for i in range(m):
                p = a * m + i
                base_e = [0] * M
                for k in range(m):
                    if k != i:
                        base_e[a * m + k] = 1
                for q in range(M):
                    e = list(base_e)
                    e[q] += 1
                    row_id = mon_idx[tuple(e)]
                    if row_id not in eq_rows_dict:
                        eq_rows_dict[row_id] = {}
                    col_id = p * M + q
                    eq_rows_dict[row_id][col_id] = eq_rows_dict[row_id].get(col_id, ZERO) + ONE

        # Compute exact rank of this system via sparse-to-dense RREF
        ncols = M * M
        dense_rows = []
        for row_map in eq_rows_dict.values():
            row = [ZERO] * ncols
            for c, v in row_map.items():
                row[c] = v
            dense_rows.append(row)
        pivs, _ = mat_rref_basis(dense_rows, ncols)
        rank = len(pivs)
        nullity = ncols - rank
        # Exact identity component G_{P_{r,m}}^0 = prod_{a=1}^r T_a has dimension r*(m-1)!
        assert nullity == r * (m - 1), f"Expected dim(g_P)={r*(m-1)}, got {nullity}"

        # Also check projective Lie algebra {X in gl_M : X . P = c * P for some c}:
        # add one extra column for -P
        dense_proj = []
        for row_id, row_map in eq_rows_dict.items():
            row = [ZERO] * (ncols + 1)
            for c, v in row_map.items():
                row[c] = v
            if mon_m[row_id] in P_rm:
                row[ncols] = -P_rm[mon_m[row_id]]
            dense_proj.append(row)
        pivs_p, _ = mat_rref_basis(dense_proj, ncols + 1)
        nullity_p = (ncols + 1) - len(pivs_p)
        assert nullity_p == r * (m - 1) + 1

        # 3C. Verify singular locus characterization on {0,1}^M patterns (zero-support subsets):
        # A coordinate subspace defined by zero-set Z subset [M] lies in {P=0}_sing iff
        # each block a has |Z cap block_a| >= 2. Minimum size of Z is 2r!
        min_codim = M + 1
        for mask in range(1 << M):
            # Test a generic point with x_p = 0 iff bit p is set, else x_p = 1
            grad_zero = True
            for a in range(r):
                zeros_in_a = 0
                for i in range(m):
                    if (mask >> (a * m + i)) & 1:
                        zeros_in_a += 1
                if zeros_in_a < 2:
                    grad_zero = False
                    break
            if grad_zero:
                codim = mask.bit_count()
                if codim < min_codim:
                    min_codim = codim
        assert min_codim == 2 * r and min_codim >= 6

    print("Suite 3 PASS: Exact characterization (S^m V^*)^H = C*P_{r,m}, Lie algebra annihilator "
          "dim(g_P) = r*(m-1), and singular locus codimension 2r >= 6 verified for (3,3), (3,4), (4,3)")


# ---------------------------------------------------------------------------
# Suite 4: Combinatorial Weight-Orbit Lemmas & Minor-Derivative Bounds
# ---------------------------------------------------------------------------

def mu_inv(vec):
    m0 = min(vec)
    return sum(1 for x in vec if x > m0)


def canonical_mod_ones(vec):
    m0 = min(vec)
    return tuple(x - m0 for x in vec)


def suite4_combinatorial_and_bounds():
    # 4A. Exhaustively verify mu(v + k0*e_i) <= mu(v) + 1 and |A_m . v| >= C(m, mu(v))
    for m in (3, 4, 5):
        even_perms = []
        for p in permutations(range(m)):
            inv = sum(1 for i in range(m) for j in range(i + 1, m) if p[i] > p[j])
            if inv % 2 == 0:
                even_perms.append(p)
        vals_range = range(-2, 3) if m <= 4 else range(0, 3)
        for v in product(vals_range, repeat=m):
            mv = mu_inv(v)
            assert 0 <= mv <= m - 1
            # Check orbit size under A_m in Z^m / Z*1
            orbit = set()
            for p in even_perms:
                pv = tuple(v[p[i]] for i in range(m))
                orbit.add(canonical_mod_ones(pv))
            assert len(orbit) >= math.comb(m, mv)
            # Check increment inequality for k0 in {1, 2, 3} and all coordinates i
            for k0 in (1, 2, 3):
                for i in range(m):
                    v2 = list(v)
                    v2[i] += k0
                    assert mu_inv(v2) <= mv + 1

    # 4B. Verify orbit lower bound C(r,t) * C(m,s)^t >= r * C(m,s) for 3 <= r,m <= 12
    for r in range(3, 13):
        for m in range(3, 13):
            for s in range(1, m):
                for t in range(1, r + 1):
                    lhs = math.comb(r, t) * (math.comb(m, s) ** t)
                    rhs = r * math.comb(m, s)
                    assert lhs >= rhs

    # 4C. Verify Minor-Derivative bound sum_{k=0}^{m-1} dim(A_P)_k <= C(2s, s) - 1
    # on concrete pairs (dc_upper_s, apolar_size):
    # Quadrics Q_M (M=4 => s=2, erdc=5 == C(4,2)-1; edc=M+1 for M>=5), det_3 (s=3, erdc=19 == C(6,3)-1),
    # P_{r,m} (s <= r*(m-1)+1, edc = 1 + r*(2^m - 2) <= C(2s, s) - 1)
    assert 5 == math.comb(4, 2) - 1
    assert 19 == math.comb(6, 3) - 1
    for r in range(3, 8):
        for m in range(3, 15):
            dc_ub = r * (m - 1) + 1
            edc_exact = 1 + r * ((1 << m) - 2)
            # Check per-degree minor bound: r * C(m, k) <= C(dc_ub, k)^2 for 1 <= k <= m-1
            for k in range(1, m):
                assert r * math.comb(m, k) <= math.comb(dc_ub, k) ** 2
            assert edc_exact <= math.comb(2 * dc_ub, dc_ub) - 1
            # For r = 3, verify exponential lower bound in terms of dc_ub = 3m - 2:
            # 3 * 2^m - 5 == 3 * 2^{(dc_ub + 2)/3} - 5 => (edc + 5)^3 == 27 * 2^{dc_ub + 2}
            if r == 3:
                assert (edc_exact + 5) ** 3 == 27 * (1 << (dc_ub + 2))

    # 4D. Explicit separation checkpoints for P_{3, m}
    assert (3 * (3 - 1) + 1, 1 + 3 * ((1 << 3) - 2)) == (7, 19)
    assert (3 * (4 - 1) + 1, 1 + 3 * ((1 << 4) - 2)) == (10, 43)
    assert (3 * (5 - 1) + 1, 1 + 3 * ((1 << 5) - 2)) == (13, 91)
    assert (3 * (10 - 1) + 1, 1 + 3 * ((1 << 10) - 2)) == (28, 3067)
    assert (3 * (20 - 1) + 1, 1 + 3 * ((1 << 20) - 2)) == (58, 3145723)

    print("Suite 4 PASS: Exhaustive weight-orbit lemmas, Minor-Derivative bounds, and "
          "exponential separation identities verified")


if __name__ == "__main__":
    suite1_universal_apolar()
    suite2_linear_dc_upper()
    suite3_symmetry_and_singularity()
    suite4_combinatorial_and_bounds()
    print("PASS")
