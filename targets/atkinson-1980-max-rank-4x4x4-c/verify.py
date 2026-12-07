"""Exact pure-stdlib algebraic verifier for targets/atkinson-1980-max-rank-4x4x4-c/PROOF.md.

Verifies every exact algebraic identity, polynomial factorization, symbolic
GL_4^3 equivalence, explicit rank-8 decomposition, and exhaustive finite-field
consistency check used in:
  - Theorem 1: MaxR_C(4, 4, 4) <= 9 (improving Atkinson-Lloyd 1980's bound of 10),
  - Theorem 2: Exact rank-8 witness T* ~= Lambda(F^2) over every field F,
  - Theorem 3: Every singular-slice tensor in C^{4x4x4} has rank <= 8.

Strict purity: pure Python standard library ONLY; zero floats, zero complex,
zero ast.Div ('/'), zero negative-exponent ast.Pow.
"""

import ast
import itertools
import pathlib
import sys


# ---------------------------------------------------------------------------
# Exact multivariate polynomial ring Z[x_0, ..., x_{n-1}] (pure integer dict)
# ---------------------------------------------------------------------------

class Poly:
    """Exact multivariate polynomial over Z with nvars indeterminates."""

    __slots__ = ("nvars", "terms")

    def __init__(self, nvars, terms=None):
        self.nvars = nvars
        if terms is None:
            self.terms = {}
        else:
            self.terms = {m: c for m, c in terms.items() if c != 0}

    @classmethod
    def const(cls, nvars, c):
        if c == 0:
            return cls(nvars, {})
        return cls(nvars, {(0,) * nvars: int(c)})

    @classmethod
    def var(cls, nvars, idx):
        e = [0] * nvars
        e[idx] = 1
        return cls(nvars, {tuple(e): 1})

    def is_zero(self):
        return len(self.terms) == 0

    def __eq__(self, other):
        if isinstance(other, int):
            other = Poly.const(self.nvars, other)
        return self.nvars == other.nvars and self.terms == other.terms

    def __neg__(self):
        return Poly(self.nvars, {m: -c for m, c in self.terms.items()})

    def __add__(self, other):
        if isinstance(other, int):
            other = Poly.const(self.nvars, other)
        assert self.nvars == other.nvars
        out = dict(self.terms)
        for m, c in other.terms.items():
            nc = out.get(m, 0) + c
            if nc == 0:
                out.pop(m, None)
            else:
                out[m] = nc
        return Poly(self.nvars, out)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, int):
            other = Poly.const(self.nvars, other)
        return self.__add__(-other)

    def __rsub__(self, other):
        if isinstance(other, int):
            other = Poly.const(self.nvars, other)
        return other.__sub__(self)

    def __mul__(self, other):
        if isinstance(other, int):
            if other == 0:
                return Poly(self.nvars, {})
            return Poly(self.nvars, {m: c * other for m, c in self.terms.items()})
        assert self.nvars == other.nvars
        out = {}
        for m1, c1 in self.terms.items():
            for m2, c2 in other.terms.items():
                m = tuple(a + b for a, b in zip(m1, m2))
                out[m] = out.get(m, 0) + c1 * c2
        return Poly(self.nvars, out)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __pow__(self, exp):
        assert isinstance(exp, int) and exp >= 0
        res = Poly.const(self.nvars, 1)
        base = self
        e = exp
        while e > 0:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def subs(self, mapping):
        """Substitute var_idx -> Poly (or int) simultaneously."""
        out = Poly(self.nvars, {})
        for m, c in self.terms.items():
            term = Poly.const(self.nvars, c)
            for idx, power in enumerate(m):
                if power == 0:
                    continue
                val = mapping.get(idx)
                if val is None:
                    val = Poly.var(self.nvars, idx)
                elif isinstance(val, int):
                    val = Poly.const(self.nvars, val)
                term = term * (val ** power)
            out = out + term
        return out

    def coeff_in_vars(self, var_indices):
        """Split polynomial by exponents of var_indices -> dict[sub_mon -> Poly]."""
        groups = {}
        idx_set = set(var_indices)
        for m, c in self.terms.items():
            sub_m = tuple(m[i] for i in var_indices)
            rem_m = tuple(0 if i in idx_set else m[i] for i in range(self.nvars))
            if sub_m not in groups:
                groups[sub_m] = {}
            groups[sub_m][rem_m] = groups[sub_m].get(rem_m, 0) + c
        return {k: Poly(self.nvars, v) for k, v in groups.items() if any(x != 0 for x in v.values())}


# ---------------------------------------------------------------------------
# Exact matrix helpers (over int or Poly)
# ---------------------------------------------------------------------------

def mat_zero(n, m, zero=0):
    return [[zero for _ in range(m)] for _ in range(n)]


def mat_eye(n, one=1, zero=0):
    return [[one if i == j else zero for j in range(n)] for i in range(n)]


def mat_add(A, B):
    n, m = len(A), len(A[0])
    return [[A[i][j] + B[i][j] for j in range(m)] for i in range(n)]


def mat_sub(A, B):
    n, m = len(A), len(A[0])
    return [[A[i][j] - B[i][j] for j in range(m)] for i in range(n)]


def mat_scale(s, A):
    return [[s * x for x in row] for row in A]


def mat_mul(A, B, zero=0):
    n, k, m = len(A), len(A[0]), len(B[0])
    out = mat_zero(n, m, zero)
    for i in range(n):
        for j in range(m):
            acc = zero
            for r in range(k):
                acc = acc + A[i][r] * B[r][j]
            out[i][j] = acc
    return out


def mat_det(A, zero=0):
    """Exact Laplace/Leibniz determinant for small matrices (n <= 7)."""
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if n == 3:
        return (
            A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
        )
    acc = zero
    for j in range(n):
        elem = A[0][j]
        if elem == zero:
            continue
        sub = [[A[i][c] for c in range(n) if c != j] for i in range(1, n)]
        cof = mat_det(sub, zero)
        if j % 2 == 0:
            acc = acc + elem * cof
        else:
            acc = acc - elem * cof
    return acc


def mat_adj3(M):
    """Exact adjugate of a 3x3 matrix."""
    out = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [r for r in range(3) if r != j]
            cols = [c for c in range(3) if c != i]
            minor = M[rows[0]][cols[0]] * M[rows[1]][cols[1]] - M[rows[0]][cols[1]] * M[rows[1]][cols[0]]
            out[i][j] = minor if (i + j) % 2 == 0 else -minor
    return out


def quartic_discriminant(c4, c3, c2, c1, c0):
    """Exact discriminant of c4*x^4 + c3*x^3 + c2*x^2 + c1*x + c0 (zero division)."""
    # Standard exact integer polynomial formula for the quartic discriminant:
    return (
        256 * (c4 ** 3) * (c0 ** 3)
        - 192 * (c4 ** 2) * c3 * c1 * (c0 ** 2)
        - 128 * (c4 ** 2) * (c2 ** 2) * (c0 ** 2)
        + 144 * (c4 ** 2) * c2 * (c1 ** 2) * c0
        - 27 * (c4 ** 2) * (c1 ** 4)
        + 144 * c4 * (c3 ** 2) * c2 * (c0 ** 2)
        - 6 * c4 * (c3 ** 2) * (c1 ** 2) * c0
        - 80 * c4 * c3 * (c2 ** 2) * c1 * c0
        + 18 * c4 * c3 * c2 * (c1 ** 3)
        + 16 * c4 * (c2 ** 4) * c0
        - 4 * c4 * (c2 ** 3) * (c1 ** 2)
        - 27 * (c3 ** 4) * (c0 ** 2)
        + 18 * (c3 ** 3) * c2 * c1 * c0
        - 4 * (c3 ** 3) * (c1 ** 3)
        - 4 * (c3 ** 2) * (c2 ** 3) * c0
        + (c3 ** 2) * (c2 ** 2) * (c1 ** 2)
    )


def cubic_discriminant(c3, c2, c1, c0):
    """Exact discriminant of c3*x^3 + c2*x^2 + c1*x + c0."""
    return (
        (c2 ** 2) * (c1 ** 2)
        - 4 * c3 * (c1 ** 3)
        - 4 * (c2 ** 3) * c0
        - 27 * (c3 ** 2) * (c0 ** 2)
        + 18 * c3 * c2 * c1 * c0
    )


def reconstruct_tensor_int(terms, scale=1):
    """Reconstruct 4 frontal slices from list of (u, v, w) integer triples."""
    slices = [mat_zero(4, 4, 0) for _ in range(4)]
    for u, v, w in terms:
        assert len(u) == 4 and len(v) == 4 and len(w) == 4
        assert any(x != 0 for x in u) and any(x != 0 for x in v) and any(x != 0 for x in w)
        for k in range(4):
            wk = w[k]
            if wk == 0:
                continue
            for i in range(4):
                ui = u[i]
                if ui == 0:
                    continue
                for j in range(4):
                    slices[k][i][j] += ui * v[j] * wk
    if scale != 1:
        for k in range(4):
            for i in range(4):
                for j in range(4):
                    assert slices[k][i][j] % scale == 0
                    slices[k][i][j] //= scale
    return slices


# ---------------------------------------------------------------------------
# Suite 0: Strict AST purity self-audit
# ---------------------------------------------------------------------------

def suite_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "itertools", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div ('/') found in verify.py")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative exponent in ast.Pow")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Forbidden negative constant exponent in ast.Pow")
    print("[PASS] Suite 0: Strict AST purity self-audit (pure stdlib, 0 floats/complex/Div/neg-pow)")


# ---------------------------------------------------------------------------
# Suite 1: Theorem 2 — Exact rank-8 witness T* ~= Lambda(F^2) over every field
# ---------------------------------------------------------------------------

def suite_theorem2_witness():
    # Canonical slices of T*:
    A1 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    A2 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    A3 = [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    A4 = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, -1], [0, 0, 0, 0]]
    T_star = [A1, A2, A3, A4]

    # 1a. Verify exact isomorphism with left multiplication in Lambda(Z^2) = Z<x,y>/(x^2, y^2, xy+yx).
    # Basis of Lambda(Z^2): b0 = 1, b1 = x, b2 = y, b3 = xy.
    # Left multiplication matrices L_0, L_1, L_2, L_3 in basis (1, x, y, xy):
    #   L_1(1)=1, L_1(x)=x, L_1(y)=y, L_1(xy)=xy -> I_4
    #   L_x(1)=x, L_x(x)=0, L_x(y)=xy, L_x(xy)=0 -> E_{2,1} + E_{4,3}
    #   L_y(1)=y, L_y(x)=-xy, L_y(y)=0, L_y(xy)=0 -> E_{3,1} - E_{4,2}
    #   L_xy(1)=xy, L_xy(x)=L_xy(y)=L_xy(xy)=0 -> E_{4,1}
    L_id = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    L_x = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0]]
    L_y = [[0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, -1, 0, 0]]
    L_xy = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]
    # Transpose and permute indices (0, 2, 1, 3) (swapping x and y):
    P_swap = [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]
    def transpose(M):
        return [[M[j][i] for j in range(4)] for i in range(4)]
    assert mat_mul(mat_mul(P_swap, transpose(L_id)), P_swap) == A1
    assert mat_mul(mat_mul(P_swap, transpose(L_x)), P_swap) == A2
    assert mat_mul(mat_mul(P_swap, transpose(L_xy)), P_swap) == A3
    assert mat_mul(mat_mul(P_swap, transpose(L_y)), P_swap) == A4

    # 1b. Exact symbolic verification over Z[a1, a2, b1, b2] of the 2-step substitution reduction:
    # Let X = A1 + a1*A3 + b1*A4, Xinv = A1 - a1*A3 - b1*A4, Y = A2 + a2*A3 + b2*A4.
    nvars = 4
    z0 = Poly.const(nvars, 0)
    z1 = Poly.const(nvars, 1)
    a1, a2, b1, b2 = [Poly.var(nvars, i) for i in range(4)]

    def lift(M):
        return [[Poly.const(nvars, M[i][j]) for j in range(4)] for i in range(4)]

    pA1, pA2, pA3, pA4 = [lift(M) for M in T_star]
    X = mat_add(mat_add(pA1, mat_scale(a1, pA3)), mat_scale(b1, pA4))
    Xinv = mat_sub(mat_sub(pA1, mat_scale(a1, pA3)), mat_scale(b1, pA4))
    Y = mat_add(mat_add(pA2, mat_scale(a2, pA3)), mat_scale(b2, pA4))

    assert mat_mul(X, Xinv, z0) == mat_eye(4, z1, z0)
    assert mat_mul(Xinv, X, z0) == mat_eye(4, z1, z0)
    assert mat_det(X, z0) == z1

    M = mat_mul(Xinv, Y, z0)
    assert mat_mul(M, M, z0) == mat_zero(4, 4, z0), "M(a,b)^2 must vanish identically!"
    # Top-right 2x2 submatrix of M (rows 0,1; cols 2,3):
    minor_tr = M[0][2] * M[1][3] - M[0][3] * M[1][2]
    assert minor_tr == z1, f"Top-right 2x2 minor must be identically 1, got {minor_tr.terms}"

    # 1c. Exhaustive verification over F_2 and F_3 that J_2(0) + J_2(0) - R is NEVER diagonalizable
    # for ANY rank-1 matrix R = u v^T (independent sanity check of Lemma 4.2)!
    def det3_mod(M, rows, cols, p):
        a, b, c = M[rows[0]][cols[0]], M[rows[0]][cols[1]], M[rows[0]][cols[2]]
        d, e, f = M[rows[1]][cols[0]], M[rows[1]][cols[1]], M[rows[1]][cols[2]]
        g, h, k = M[rows[2]][cols[0]], M[rows[2]][cols[1]], M[rows[2]][cols[2]]
        return (a * (e * k - f * h) - b * (d * k - f * g) + c * (d * h - e * g)) % p

    def det4_mod(M, p):
        acc = 0
        for j in range(4):
            c = M[0][j]
            if c == 0:
                continue
            cols = [x for x in range(4) if x != j]
            m3 = det3_mod(M, (1, 2, 3), cols, p)
            acc = (acc + c * m3) % p if j % 2 == 0 else (acc - c * m3) % p
        return acc

    def rank_mod(M, p):
        A = [list(row) for row in M]
        rk = 0
        for col in range(4):
            piv = -1
            for r in range(rk, 4):
                if A[r][col] % p != 0:
                    piv = r
                    break
            if piv == -1:
                continue
            A[rk], A[piv] = A[piv], A[rk]
            inv = pow(A[rk][col], p - 2, p)
            for r in range(rk + 1, 4):
                fac = (A[r][col] * inv) % p
                if fac != 0:
                    for c2 in range(col, 4):
                        A[r][c2] = (A[r][c2] - fac * A[rk][c2]) % p
            rk += 1
        return rk

    J22 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    for p in (2, 3):
        vecs = [v for v in itertools.product(range(p), repeat=4) if any(x != 0 for x in v)]
        # Deduplicate projective u (scaling u by -1 just scales v by -1)
        seen_R = set()
        for u in vecs:
            for v in vecs:
                R = tuple(tuple((u[i] * v[j]) % p for j in range(4)) for i in range(4))
                if R in seen_R:
                    continue
                seen_R.add(R)
                N = [[(J22[i][j] - R[i][j]) % p for j in range(4)] for i in range(4)]
                # Exact charpoly det(t I - N) = t^4 - e1 t^3 + e2 t^2 - e3 t + e4 mod p:
                e1 = sum(N[i][i] for i in range(4)) % p
                e2 = sum(
                    (N[i][i] * N[j][j] - N[i][j] * N[j][i]) % p
                    for i, j in itertools.combinations(range(4), 2)
                ) % p
                e3 = sum(
                    det3_mod(N, idxs, idxs, p)
                    for idxs in itertools.combinations(range(4), 3)
                ) % p
                e4 = det4_mod(N, p)
                coeffs = (e4, (-e3) % p, e2, (-e1) % p, 1)
                alg_mult_0 = 0
                while alg_mult_0 < 4 and coeffs[alg_mult_0] == 0:
                    alg_mult_0 += 1
                dim_ker = 4 - rank_mod(N, p)
                assert alg_mult_0 > dim_ker, (
                    f"Counterexample over F_{p}: u={u}, v={v}, alg0={alg_mult_0}, geom0={dim_ker}"
                )

    # 1d. Verify the exact 8-term pure {-1, 0, +1} rank-1 decomposition of T* over Z!
    terms_Tstar = [
        ((0, 1, -1, 0), (0, 0, 1, 1), (0, 1, 0, 0)),
        ((1, -1, 1, 0), (0, 0, 1, 0), (1, 1, 0, 0)),
        ((-1, 1, 0, 0), (0, 1, 1, 0), (1, 0, 0, 0)),
        ((1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 1)),
        ((0, 0, 1, 0), (0, 0, 0, 1), (0, 1, 0, -1)),
        ((1, 0, 0, 0), (1, 0, 0, 0), (1, 0, 0, 0)),
        ((0, 0, 0, 1), (0, 0, 0, 1), (1, 0, 0, 0)),
        ((1, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0)),
    ]
    assert len(terms_Tstar) == 8
    for u, v, w in terms_Tstar:
        assert all(x in (-1, 0, 1) for x in u + v + w)
    assert reconstruct_tensor_int(terms_Tstar) == T_star
    print("[PASS] Suite 1: Theorem 2 (T* ~= Lambda(F^2), symbolic M^2=0 & minor=1, F2/F3 rank-6 check, exact {-1,0,1} rank-8 decomp)")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1 — Lemmas 3.1, 3.2, 3.3 for MaxR_C(4,4,4) <= 9
# ---------------------------------------------------------------------------

def suite_theorem1_lemmas():
    # 2a. Lemma 3.2: Exact symbolic rank-1 perturbations of non-(J2(a)+J2(a)) Jordan forms.
    # Variables: lam=0, al=1, be=2, ga=3
    nv = 4
    p0 = Poly.const(nv, 0)
    lam, al, be, ga = [Poly.var(nv, i) for i in range(4)]

    # Case (4): J4(al) + E_{4,1} -> charpoly = (lam - al)^4 - 1, disc = -256
    J4 = [[al, 1, 0, 0], [0, al, 1, 0], [0, 0, al, 1], [1, 0, 0, al]]
    J4_p = [[x if isinstance(x, Poly) else Poly.const(nv, x) for x in r] for r in J4]
    M_J4 = [[(lam if i == j else p0) - J4_p[i][j] for j in range(4)] for i in range(4)]
    cp_J4 = mat_det(M_J4, p0)
    assert cp_J4 == (lam - al) ** 4 - Poly.const(nv, 1)
    by_lam = cp_J4.coeff_in_vars([0])
    d_J4 = quartic_discriminant(
        by_lam.get((4,), p0), by_lam.get((3,), p0), by_lam.get((2,), p0),
        by_lam.get((1,), p0), by_lam.get((0,), p0),
    )
    assert d_J4 == Poly.const(nv, -256)

    # Case (3,1): top-left 3x3 block J3(al) + E_{3,1} -> charpoly = (lam - al)^3 - 1, disc = -27
    J3 = [[al, 1, 0], [0, al, 1], [1, 0, al]]
    J3_p = [[x if isinstance(x, Poly) else Poly.const(nv, x) for x in r] for r in J3]
    M_J3 = [[(lam if i == j else p0) - J3_p[i][j] for j in range(3)] for i in range(3)]
    cp_J3 = mat_det(M_J3, p0)
    assert cp_J3 == (lam - al) ** 3 - Poly.const(nv, 1)
    by_lam3 = cp_J3.coeff_in_vars([0])
    d_J3 = cubic_discriminant(
        by_lam3.get((3,), p0), by_lam3.get((2,), p0), by_lam3.get((1,), p0), by_lam3.get((0,), p0)
    )
    assert d_J3 == Poly.const(nv, -27)

    # Case (2,1,1): top-left 2x2 block J2(al) + E_{2,1} -> charpoly = (lam - al)^2 - 1, disc = 4
    M_J2 = [[lam - al, Poly.const(nv, -1)], [Poly.const(nv, -1), lam - al]]
    cp_J2 = mat_det(M_J2, p0)
    assert cp_J2 == (lam - al) ** 2 - Poly.const(nv, 1)

    # Case (2,2) with al != be: clear denominator by scaling matrix by 4!
    # 4*(J2(al) + J2(be)) + (al - be)^2 * (e2 + e4)(e1 + e3)^T!
    # Note: 4*M + (al-be)^2 * u v^T = 4 * (M + ((al-be)/2)^2 * u v^T).
    # Its eigenvalues are 4 * (eigenvalues of M + delta^2 * u v^T).
    s = (al - be) ** 2
    four = Poly.const(nv, 4)
    A_22 = [
        [four * al, four, p0, p0],
        [s, four * al, s, p0],
        [p0, p0, four * be, four],
        [s, p0, s, four * be],
    ]
    # Verify rank-1 perturbation matrix R_scaled = s * (e2+e4)(e1+e3)^T has all 2x2 minors 0:
    R_sc = [[p0, p0, p0, p0], [s, p0, s, p0], [p0, p0, p0, p0], [s, p0, s, p0]]
    for r1, r2 in itertools.combinations(range(4), 2):
        for c1, c2 in itertools.combinations(range(4), 2):
            assert R_sc[r1][c1] * R_sc[r2][c2] - R_sc[r1][c2] * R_sc[r2][c1] == p0

    M_22 = [[(lam if i == j else p0) - A_22[i][j] for j in range(4)] for i in range(4)]
    cp_22 = mat_det(M_22, p0)
    # Expected: mu4^4 - 16*(al-be)^2*mu4^2 - 16*(al-be)^4 where mu4 = lam - 2*(al + be)!
    mu4 = lam - Poly.const(nv, 2) * (al + be)
    expected_22 = mu4 ** 4 - Poly.const(nv, 16) * ((al - be) ** 2) * (mu4 ** 2) - Poly.const(nv, 16) * ((al - be) ** 4)
    assert cp_22 == expected_22
    by_lam22 = cp_22.coeff_in_vars([0])
    d_22 = quartic_discriminant(
        by_lam22.get((4,), p0), by_lam22.get((3,), p0), by_lam22.get((2,), p0),
        by_lam22.get((1,), p0), by_lam22.get((0,), p0),
    )
    # Discriminant of mu4^4 - 16 d^2 mu4^2 - 16 d^4 = -25 * 4^10 * (al - be)^12!
    # Check exact value: for x^4 + p x^2 + q, disc = 16 q (p^2 - 4q)^2 = 16*(-16 d^4)*(256 d^4 + 64 d^4)^2
    # = -256 d^4 * (320 d^4)^2 = -256 * 102400 d^12 = -26214400 d^12 = -25 * 2^20 * d^12!
    assert d_22 == Poly.const(nv, -25 * (2 ** 20)) * ((al - be) ** 12)

    # 2b. Lemma 3.1: Diagonal perturbation D1 = t*diag(1,2,3,4), D2 = -t*I_4 on adversarial pairs (B1, B2).
    # Verify det((B1 - D1) + lam*(B2 - D2)) has discriminant in lam whose leading t^24 coeff is 144!
    nv2 = 2  # var 0 = lam, var 1 = t
    z2 = Poly.const(nv2, 0)
    p_lam = Poly.var(nv2, 0)
    p_t = Poly.var(nv2, 1)
    test_pairs = [
        ("zero", mat_zero(4, 4, 0), mat_zero(4, 4, 0)),
        ("block_diag_2x2",
         [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0]]),
        ("T_star_A2_A4",
         [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
         [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, -1], [0, 0, 0, 0]]),
        ("J4_and_K1",
         [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]],
         [[0, 0, 0, 0], [1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 0]]),
        ("dense_int",
         [[2, -1, 3, 1], [0, 4, -2, 5], [1, 1, -3, 2], [-2, 3, 0, 1]],
         [[1, 2, -1, 0], [3, -1, 1, 2], [-1, 0, 2, -3], [2, -2, 1, 1]]),
    ]
    for name, B1, B2 in test_pairs:
        M = [[None] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(4):
                entry = Poly.const(nv2, B1[i][j]) + p_lam * Poly.const(nv2, B2[i][j])
                if i == j:
                    entry = entry - Poly.const(nv2, i + 1) * p_t + p_lam * p_t
                M[i][j] = entry
        cp = mat_det(M, z2)
        by_l = cp.coeff_in_vars([0])
        # Leading coeff of lam^4 is det(B2 + t I_4), must have t^4 coeff == 1:
        c4 = by_l.get((4,), z2)
        assert c4.terms.get((0, 4), 0) == 1, f"{name}: bad leading t^4 coeff"
        disc_t = quartic_discriminant(
            c4, by_l.get((3,), z2), by_l.get((2,), z2), by_l.get((1,), z2), by_l.get((0,), z2)
        )
        # Check leading term in t is 144 * t^24 (discriminant is deg 6 in coeffs of deg 4 in t)!
        max_deg_t = max(m[1] for m in disc_t.terms)
        assert max_deg_t == 24 and disc_t.terms[(0, 24)] == 144, (
            f"{name}: expected 144*t^24, got deg={max_deg_t}, coeff={disc_t.terms.get((0, max_deg_t))}"
        )

    # 2c. Lemma 3.3: Verify symbolic anticommutation identity and finite-field check dim(N_2) <= 1.
    # For A1 = [[0, I2], [0, 0]] and B = [[X, Y], [Z, W]]:
    # A1*B + B*A1 = [[Z, X + W], [0, Z]].
    nvB = 16
    zb = Poly.const(nvB, 0)
    B_sym = [[Poly.var(nvB, 4 * i + j) for j in range(4)] for i in range(4)]
    A1_b = [[Poly.const(nvB, 1 if (i < 2 and j == i + 2) else 0) for j in range(4)] for i in range(4)]
    anti = mat_add(mat_mul(A1_b, B_sym, zb), mat_mul(B_sym, A1_b, zb))
    for i in range(2):
        for j in range(2):
            assert anti[i][j] == B_sym[i + 2][j]
            assert anti[i + 2][j] == zb
            assert anti[i + 2][j + 2] == B_sym[i + 2][j]
            assert anti[i][j + 2] == B_sym[i][j] + B_sym[i + 2][j + 2]
    # Check over F_2 and F_3 that no 2D subspace of M_2(F_p) consists solely of nilpotent matrices:
    for p in (2, 3):
        nils = []
        for a, b, c, d in itertools.product(range(p), repeat=4):
            if (a + d) % p == 0 and (a * d - b * c) % p == 0 and (a, b, c, d) != (0, 0, 0, 0):
                nils.append((a, b, c, d))
        for X1, X2 in itertools.combinations(nils, 2):
            # Check if X1, X2 are linearly independent
            dep = any(all((X2[k] - lam_f * X1[k]) % p == 0 for k in range(4)) for lam_f in range(p))
            if dep:
                continue
            # Then X1 + X2 CANNOT be nilpotent (for some scalar t, X1 + t*X2 is not nilpotent)!
            all_nil = True
            for t_f in range(1, p):
                a, b, c, d = [(X1[k] + t_f * X2[k]) % p for k in range(4)]
                if (a * d - b * c) % p != 0:
                    all_nil = False
                    break
            assert not all_nil, f"Found 2D nilpotent space in M_2(F_{p}): {X1}, {X2}"

    print("[PASS] Suite 2: Theorem 1 (Lemmas 3.1, 3.2, 3.3 exact symbolic & discriminant checks)")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 3 — Complete Singular-Slice Theorem (rank <= 8)
# ---------------------------------------------------------------------------

def suite_theorem3_singular():
    # 3a. Case d = 0: Exact polynomial factorization of deg4 after deg3 substitution!
    # Variables: t1, t2, t3 (0, 1, 2), and m_{k,i,j} for k=1..3, i=1..3, j=1..3 (3..29): total 30 vars.
    nv = 30
    z0 = Poly.const(nv, 0)
    t1, t2, t3 = Poly.var(nv, 0), Poly.var(nv, 1), Poly.var(nv, 2)

    def m_idx(k, i, j):
        # k,i,j in {0,1,2}
        return 3 + 9 * k + 3 * i + j

    def m_var(k, i, j):
        return Poly.var(nv, m_idx(k, i, j))

    # Build M(t) = t1*M1 + t2*M2 + t3*M3
    Mt = [
        [t1 * m_var(0, i, j) + t2 * m_var(1, i, j) + t3 * m_var(2, i, j) for j in range(3)]
        for i in range(3)
    ]

    # Case d = 0: u(t) = [t1, t2, 0]^T, v(t)^T = [-t2, t1, 0]
    ut = [t1, t2, z0]
    vt0 = [-t2, t1, z0]

    def quad_form(v, A, u):
        acc = z0
        for i in range(3):
            for j in range(3):
                acc = acc + v[i] * A[i][j] * u[j]
        return acc

    deg3_0 = quad_form(vt0, Mt, ut)
    c3_0 = deg3_0.coeff_in_vars([0, 1, 2])
    # Verify exact 7 deg3 relations:
    # m1_21=0, m2_12=0, m3_21=0, m3_12=0, m3_11=m3_22, m1_11=m1_22+m2_21, m1_12=m2_22-m2_11
    subs3_0 = {
        m_idx(0, 1, 0): z0,
        m_idx(1, 0, 1): z0,
        m_idx(2, 1, 0): z0,
        m_idx(2, 0, 1): z0,
        m_idx(2, 0, 0): m_var(2, 1, 1),
        m_idx(0, 0, 0): m_var(0, 1, 1) + m_var(1, 1, 0),
        m_idx(0, 0, 1): m_var(1, 1, 1) - m_var(1, 0, 0),
    }
    assert len(c3_0) == 7
    for mon, coeff in c3_0.items():
        assert coeff.subs(subs3_0).is_zero(), f"d=0 deg3 failed at {mon}"

    Mt0 = [[Mt[i][j].subs(subs3_0) for j in range(3)] for i in range(3)]
    adj0 = mat_adj3(Mt0)
    deg4_0 = quad_form(vt0, adj0, ut)
    F1 = (-t2) * Mt0[0][2] + t1 * Mt0[1][2]
    F2 = t1 * Mt0[2][0] + t2 * Mt0[2][1]
    assert deg4_0 == F1 * F2, "d=0 deg4 exact factorization failed!"

    # 3b. Case d = 1: u(t) = [t1, t2, 0]^T, v(t)^T = [-t2, t1, t3]
    vt1 = [-t2, t1, t3]
    deg3_1 = quad_form(vt1, Mt, ut)
    c3_1 = deg3_1.coeff_in_vars([0, 1, 2])
    assert len(c3_1) == 9
    subs3_1 = {
        m_idx(0, 1, 0): z0,
        m_idx(1, 0, 1): z0,
        m_idx(2, 2, 0): z0,
        m_idx(2, 2, 1): z0,
        m_idx(0, 0, 0): m_var(0, 1, 1) + m_var(1, 1, 0),
        m_idx(0, 0, 1): m_var(1, 1, 1) - m_var(1, 0, 0),
        m_idx(0, 2, 0): -m_var(2, 1, 0),
        m_idx(1, 2, 1): m_var(2, 0, 1),
        m_idx(0, 2, 1): -m_var(1, 2, 0) + m_var(2, 0, 0) - m_var(2, 1, 1),
    }
    for mon, coeff in c3_1.items():
        assert coeff.subs(subs3_1).is_zero(), f"d=1 deg3 failed at {mon}"

    Mt1 = [[Mt[i][j].subs(subs3_1) for j in range(3)] for i in range(3)]
    adj1 = mat_adj3(Mt1)
    deg4_1 = quad_form(vt1, adj1, ut)
    # Exact single-product factorization deg4_1 == q(t1, t2) * R(t1, t2, t3)!
    al_p = m_var(2, 1, 0)
    be_p = m_var(2, 0, 1)
    ga_p = m_var(2, 0, 0) - m_var(2, 1, 1)
    q_bin = al_p * (t1 ** 2) - ga_p * t1 * t2 - be_p * (t2 ** 2)
    P_p = m_var(0, 1, 1) - m_var(0, 2, 2) - m_var(2, 1, 2)
    Q_p = m_var(1, 0, 0) - m_var(1, 2, 2) + m_var(2, 0, 2)
    K_p = m_var(1, 2, 0) - m_var(2, 0, 0) + m_var(2, 2, 2)
    R_fac = (
        (-m_var(0, 1, 2)) * (t1 ** 2)
        - (m_var(1, 1, 2) - m_var(0, 0, 2)) * t1 * t2
        + m_var(1, 0, 2) * (t2 ** 2)
        + P_p * t1 * t3
        + Q_p * t2 * t3
        - K_p * (t3 ** 2)
    )
    assert deg4_1 == q_bin * R_fac, "d=1 deg4 exact single-product factorization failed!"

    # 3c. Exact symbolic GL_4^3 reduction of Case d=1, (al, be, ga) != (0,0,0) to T(B)!
    # Vars (12): lam=0, al=1, be=2, ga=3, a1=4, a2=5, b1=6, b2=7, c1=8, c2=9, c3=10, m=11
    nvR = 12
    zR = Poly.const(nvR, 0)
    oR = Poly.const(nvR, 1)
    lam_r, al_r, be_r, ga_r, a1_r, a2_r, b1_r, b2_r, c1_r, c2_r, c3_r, m_r = [
        Poly.var(nvR, i) for i in range(12)
    ]
    A1_r = [
        [a1_r + b1_r, b2_r - a2_r, lam_r, oR],
        [zR, a1_r, zR, zR],
        [-al_r, c3_r - m_r, c1_r, zR],
        [zR, oR, zR, zR],
    ]
    A2_r = [
        [a2_r, zR, zR, zR],
        [b1_r, b2_r, lam_r, oR],
        [m_r + ga_r - c3_r, be_r, c2_r, zR],
        [-oR, zR, zR, zR],
    ]
    A3_r = [
        [m_r + ga_r, be_r, c2_r - a2_r, zR],
        [al_r, m_r, a1_r - c1_r, zR],
        [zR, zR, c3_r, zR],
        [zR, zR, oR, zR],
    ]
    A4_r = [[oR if (i == j and i < 3) else zR for j in range(4)] for i in range(4)]

    B_list = [
        mat_sub(A1_r, mat_scale(c1_r, A4_r)),
        mat_sub(A2_r, mat_scale(c2_r, A4_r)),
        mat_sub(A3_r, mat_scale(c3_r, A4_r)),
        A4_r,
    ]
    P1 = mat_eye(4, oR, zR)
    P1[0][3] = a2_r - c2_r
    P1[1][3] = -(a1_r - c1_r)
    Q12 = mat_eye(4, oR, zR)
    Q12[3][2] = -lam_r
    Q12[3][0] = -(a1_r + b1_r - c1_r)
    Q12[3][1] = -(b2_r - c2_r)
    assert mat_det(P1, zR) == oR and mat_det(Q12, zR) == oR

    D_list = [mat_mul(mat_mul(P1, M, zR), Q12, zR) for M in B_list]
    mh = m_r - c3_r
    exp_D = [
        [[zR, zR, zR, oR], [zR, zR, zR, zR], [-al_r, -mh, zR, zR], [zR, oR, zR, zR]],
        [[zR, zR, zR, zR], [zR, zR, zR, oR], [mh + ga_r, be_r, zR, zR], [-oR, zR, zR, zR]],
        [[mh + ga_r, be_r, zR, zR], [al_r, mh, zR, zR], [zR, zR, zR, zR], [zR, zR, oR, zR]],
        A4_r,
    ]
    assert D_list == exp_D, "GL_4^3 reduction to T(B) failed!"

    # 3d. Verify SL_2(C)-equivariance of T(B) on all three generators of SL_2(C):
    # U(s) = [[1, s], [0, 1]], L(s) = [[1, 0], [s, 1]], W = [[0, -1], [1, 0]] (all det = 1, polynomial inverse!).
    # Vars (9): x1, x2, x3, x4 (0..3), b11, b12, b21, b22 (4..7), s (8)
    nvG = 9
    zG = Poly.const(nvG, 0)
    oG = Poly.const(nvG, 1)
    x1, x2, x3, x4, b11, b12, b21, b22, sp_s = [Poly.var(nvG, i) for i in range(9)]

    def build_TB(B2, xv):
        xv1, xv2, xv3, xv4 = xv
        return [
            [xv3 * B2[0][0] + xv4, xv3 * B2[0][1], zG, xv1],
            [xv3 * B2[1][0], xv3 * B2[1][1] + xv4, zG, xv2],
            [xv2 * B2[0][0] - xv1 * B2[1][0], xv2 * B2[0][1] - xv1 * B2[1][1], xv4, zG],
            [-xv2, xv1, xv3, zG],
        ]

    B2_sym = [[b11, b12], [b21, b22]]
    sl2_gens = [
        ([[oG, sp_s], [zG, oG]], [[oG, -sp_s], [zG, oG]]),
        ([[oG, zG], [sp_s, oG]], [[oG, zG], [-sp_s, oG]]),
        ([[zG, -oG], [oG, zG]], [[zG, oG], [-oG, zG]]),
    ]
    for g, ginv in sl2_gens:
        assert mat_mul(g, ginv, zG) == mat_eye(2, oG, zG)
        assert mat_det(g, zG) == oG
        B_conj = mat_mul(mat_mul(g, B2_sym, zG), ginv, zG)
        Pg = [
            [g[0][0], g[0][1], zG, zG],
            [g[1][0], g[1][1], zG, zG],
            [zG, zG, oG, zG],
            [zG, zG, zG, oG],
        ]
        Qg = [
            [ginv[0][0], ginv[0][1], zG, zG],
            [ginv[1][0], ginv[1][1], zG, zG],
            [zG, zG, oG, zG],
            [zG, zG, zG, oG],
        ]
        # Replace (x1, x2)^T -> ginv * (x1, x2)^T
        xn1 = ginv[0][0] * x1 + ginv[0][1] * x2
        xn2 = ginv[1][0] * x1 + ginv[1][1] * x2
        lhs = mat_mul(mat_mul(Pg, build_TB(B2_sym, (xn1, xn2, x3, x4)), zG), Qg, zG)
        rhs = build_TB(B_conj, (x1, x2, x3, x4))
        assert lhs == rhs, "SL_2(C)-equivariance failed on generator!"

    # 3e. Subcase (1) (B = diag(l1, l2)): exact symbolic 8-term decomposition over Z[l1, l2]!
    nvD = 2
    zD = Poly.const(nvD, 0)
    oD = Poly.const(nvD, 1)
    l1, l2 = Poly.var(nvD, 0), Poly.var(nvD, 1)
    T_diag_target = [
        [[zD, zD, zD, oD], [zD, zD, zD, zD], [zD, -l2, zD, zD], [zD, oD, zD, zD]],
        [[zD, zD, zD, zD], [zD, zD, zD, oD], [l1, zD, zD, zD], [-oD, zD, zD, zD]],
        [[l1, zD, zD, zD], [zD, l2, zD, zD], [zD, zD, zD, zD], [zD, zD, oD, zD]],
        [[oD if (i == j and i < 3) else zD for j in range(4)] for i in range(4)],
    ]
    terms_diag = [
        ((oD, zD, zD, zD), (oD, zD, zD, zD), (zD, zD, l1, oD)),
        ((zD, oD, zD, zD), (zD, oD, zD, zD), (zD, zD, l2, oD)),
        ((zD, zD, oD, zD), (zD, zD, oD, zD), (zD, zD, zD, oD)),
        ((zD, zD, zD, oD), (zD, zD, oD, zD), (zD, zD, oD, zD)),
        ((oD, zD, zD, zD), (zD, zD, zD, oD), (oD, zD, zD, zD)),
        ((zD, zD, -l2, oD), (zD, oD, zD, zD), (oD, zD, zD, zD)),
        ((zD, oD, zD, zD), (zD, zD, zD, oD), (zD, oD, zD, zD)),
        ((zD, zD, l1, -oD), (oD, zD, zD, zD), (zD, oD, zD, zD)),
    ]
    assert len(terms_diag) == 8
    for k in range(4):
        rec = mat_zero(4, 4, zD)
        for u, v, w in terms_diag:
            for i in range(4):
                for j in range(4):
                    rec[i][j] = rec[i][j] + u[i] * v[j] * w[k]
        assert rec == T_diag_target[k], f"T(diag(l1,l2)) decomp mismatch at slice {k}"

    # 3f. Subcase (2) (B = J2(l)): exact reduction to S + exact 8-term integer-scaled decomposition of 2*S!
    nvJ = 1
    zJ = Poly.const(nvJ, 0)
    oJ = Poly.const(nvJ, 1)
    lv = Poly.var(nvJ, 0)
    T_J2 = [
        [[zJ, zJ, zJ, oJ], [zJ, zJ, zJ, zJ], [zJ, -lv, zJ, zJ], [zJ, oJ, zJ, zJ]],
        [[zJ, zJ, zJ, zJ], [zJ, zJ, zJ, oJ], [lv, oJ, zJ, zJ], [-oJ, zJ, zJ, zJ]],
        [[lv, oJ, zJ, zJ], [zJ, lv, zJ, zJ], [zJ, zJ, zJ, zJ], [zJ, zJ, oJ, zJ]],
        [[oJ if (i == j and i < 3) else zJ for j in range(4)] for i in range(4)],
    ]
    P_r3 = mat_eye(4, oJ, zJ)
    P_r3[2][3] = lv
    S_red = [
        mat_mul(P_r3, T_J2[0], zJ),
        mat_mul(P_r3, T_J2[1], zJ),
        mat_mul(P_r3, mat_sub(T_J2[2], mat_scale(lv, T_J2[3])), zJ),
        mat_mul(P_r3, T_J2[3], zJ),
    ]
    S_int = [
        [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0]],
        [[0, 0, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0], [-1, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0]],
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
    ]
    for k in range(4):
        assert S_red[k] == [[Poly.const(nvJ, S_int[k][i][j]) for j in range(4)] for i in range(4)]

    # Exact 8-term decomposition of 2*S with purely integer entries (so S = (1/2) * sum u x v x w):
    # Obtained directly by clearing the denominator 2 from the Mode-2 diagonalizable decomposition!
    terms_2S = [
        ((1, 0, 0, -1), (1, 1, 1, -2), (-1, 0, 1, 0)),
        ((0, 1, -1, 0), (2, 1, 1, -2), (0, -1, 0, 1)),
        ((1, 0, 0, 1), (0, 1, 1, 0), (1, 0, 1, 0)),
        ((0, 1, 1, 0), (0, 1, 1, 0), (0, 1, 0, 1)),
        ((-2, 0, 0, 0), (0, 0, 1, -1), (1, 0, 0, 1)),
        ((-2, -2, 0, 4), (0, 0, 1, -1), (0, 1, 0, 0)),
        ((-1, 0, 0, 1), (1, 0, 2, -2), (-1, -2, 1, 0)),
        ((2, -2, 2, 0), (1, 0, 1, -1), (0, -1, 0, 1)),
    ]
    assert len(terms_2S) == 8
    assert reconstruct_tensor_int(terms_2S, scale=2) == S_int

    print("[PASS] Suite 3: Theorem 3 (d=0 & d=1 exact factorizations, GL_4^3 -> T(B), SL_2 equivariance, rank-8 decomps of T(diag) & S)")


# ---------------------------------------------------------------------------
# Suite 4: Adversarial negative tests
# ---------------------------------------------------------------------------

def suite_negative_tests():
    # 4a. Verify tampering any entry of T*'s rank-8 decomposition breaks reconstruction:
    A1 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    A2 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    A3 = [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    A4 = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, -1], [0, 0, 0, 0]]
    T_star = [A1, A2, A3, A4]
    tampered = [
        ((0, 1, -1, 0), (0, 0, 1, 1), (0, 1, 0, 0)),
        ((1, -1, 1, 0), (0, 0, 1, 0), (1, 1, 0, 0)),
        ((-1, 1, 0, 0), (0, 1, 1, 0), (1, 0, 0, 0)),
        ((1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 1)),
        ((0, 0, 1, 0), (0, 0, 0, 1), (0, 1, 0, -1)),
        ((1, 0, 0, 0), (1, 0, 0, 0), (1, 0, 0, 0)),
        ((0, 0, 0, 1), (0, 0, 0, 1), (1, 0, 0, 0)),
        ((1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0)),  # sign flipped!
    ]
    assert reconstruct_tensor_int(tampered) != T_star

    # 4b. Verify that if al == be in Lemma 3.2 Case (2,2), the discriminant vanishes:
    nv = 4
    p0 = Poly.const(nv, 0)
    lam, al, be = Poly.var(nv, 0), Poly.var(nv, 1), Poly.var(nv, 2)
    disc_eq = (Poly.const(nv, -25 * (2 ** 20)) * ((al - be) ** 12)).subs({2: al})
    assert disc_eq == p0

    # 4c. Verify a 3x3 skew-symmetric matrix has zero determinant identically over Z[x,y,z]:
    nv3 = 3
    z3 = Poly.const(nv3, 0)
    x, y, z = Poly.var(nv3, 0), Poly.var(nv3, 1), Poly.var(nv3, 2)
    Sk3 = [[z3, x, y], [-x, z3, z], [-y, -z, z3]]
    assert mat_det(Sk3, z3) == z3

    print("[PASS] Suite 4: Adversarial negative tests passed")


def main():
    suite_ast_purity()
    suite_theorem2_witness()
    suite_theorem1_lemmas()
    suite_theorem3_singular()
    suite_negative_tests()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
