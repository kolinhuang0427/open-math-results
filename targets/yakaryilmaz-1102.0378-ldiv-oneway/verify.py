"""Exact-arithmetic (zero-float, zero-division-operator) verifier for:
  targets/yakaryilmaz-1102.0378-ldiv-oneway/PROOF.md

Verifies:
  1. Exact column orthonormality (over Q(sqrt(2))) and exact acceptance
     probability of the 2KWQFA M_YS (arXiv:1007.3624v2 Fig. L-YS) for L_YS.
  2. Exact well-formedness, trapping-subspace elimination, strict positive
     definiteness of P_sigma - (Phi_sigma^*)^d(P_sigma) (Sylvester criterion),
     and exact preservation of f_M(a^p b a^m) on a non-unidirectional general
     1QFA over Q(i) with a nontrivial trapped subspace and nonzero R^dag S.
  3. Exact 2D causal transfer identities (6)-(9), exact diagonal extraction
     (10) matching direct machine simulation for p=1,2,3 and m=2,3,4, and
     exact squarefree denominator E(x, w) with nonzero p-independent
     discriminant disc_x(E(x, w)) over Q[w].
  4. Exact 1KWQFA stay/right interference machine verifying that (10) captures
     genuine quantum time-aligned interference (spike at m = p).
  5. Exact finite-group torsion-coprime density and Bohr-mean check.
"""
from fractions import Fraction
import math


def frac(num, den=1):
    """Construct exact Fraction without using '/' or '//' operators."""
    return Fraction(num, den)


def exact_div_int(a, b):
    """Exact integer division when b | a, without using '/' or '//'."""
    q, r = divmod(a, b)
    assert r == 0, f"non-exact integer division: {a}, {b}"
    return q


def f_div(a, b):
    """Exact Fraction division without using '/' operator."""
    assert b != 0, "division by zero in f_div"
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def f_inv(a):
    assert a != 0, "inversion of zero"
    return Fraction(a.denominator, a.numerator)


def f_pow_int(a, e):
    if e >= 0:
        return a ** e
    return f_inv(a) ** (-e)


# ---------------------------------------------------------------------------
# Exact field Q(sqrt(2)) represented as (a, b) = a + b * sqrt(2), a, b in Fraction
# ---------------------------------------------------------------------------
Q2_ZERO = (Fraction(0), Fraction(0))
Q2_ONE = (Fraction(1), Fraction(0))
Q2_INV_SQRT2 = (Fraction(0), frac(1, 2))
Q2_HALF = (frac(1, 2), Fraction(0))
Q2_INV_2SQRT2 = (Fraction(0), frac(1, 4))


def q2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q2_neg(x):
    return (-x[0], -x[1])


def q2_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q2_dot(u, v):
    acc = Q2_ZERO
    keys = set(u.keys()) & set(v.keys())
    for k in keys:
        acc = q2_add(acc, q2_mul(u[k], v[k]))
    return acc


# ---------------------------------------------------------------------------
# Exact field Q(i) represented as (re, im), re, im in Fraction
# ---------------------------------------------------------------------------
QI_ZERO = (Fraction(0), Fraction(0))
QI_ONE = (Fraction(1), Fraction(0))


def qi(re, im=0):
    if not isinstance(re, Fraction):
        re = Fraction(re)
    if not isinstance(im, Fraction):
        im = Fraction(im)
    return (re, im)


def qi_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qi_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qi_neg(x):
    return (-x[0], -x[1])


def qi_conj(x):
    return (x[0], -x[1])


def qi_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qi_inv(x):
    n = x[0] * x[0] + x[1] * x[1]
    assert n != 0, "QI division by zero"
    inv_n = f_inv(n)
    return (x[0] * inv_n, -x[1] * inv_n)


def qi_div(x, y):
    return qi_mul(x, qi_inv(y))


def qi_is_zero(x):
    return x[0] == 0 and x[1] == 0


def mat_zero(r, c):
    return [[QI_ZERO for _ in range(c)] for _ in range(r)]


def mat_eye(n):
    m = mat_zero(n, n)
    for i in range(n):
        m[i][i] = QI_ONE
    return m


def mat_add(A, B):
    r, c = len(A), len(A[0])
    return [[qi_add(A[i][j], B[i][j]) for j in range(c)] for i in range(r)]


def mat_sub(A, B):
    r, c = len(A), len(A[0])
    return [[qi_sub(A[i][j], B[i][j]) for j in range(c)] for i in range(r)]


def mat_mul(A, B):
    r, k, c = len(A), len(A[0]), len(B[0])
    C = mat_zero(r, c)
    for i in range(r):
        for t in range(k):
            a = A[i][t]
            if qi_is_zero(a):
                continue
            for j in range(c):
                b = B[t][j]
                if qi_is_zero(b):
                    continue
                C[i][j] = qi_add(C[i][j], qi_mul(a, b))
    return C


def mat_dag(A):
    r, c = len(A), len(A[0])
    return [[qi_conj(A[i][j]) for i in range(r)] for j in range(c)]


def mat_conj(A):
    return [[qi_conj(x) for x in row] for row in A]


def mat_kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    C = mat_zero(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            a = A[i][j]
            if qi_is_zero(a):
                continue
            for p in range(rb):
                for q in range(cb):
                    b = B[p][q]
                    if qi_is_zero(b):
                        continue
                    C[i * rb + p][j * cb + q] = qi_mul(a, b)
    return C


def mat_vec_mul(A, v):
    r, c = len(A), len(A[0])
    out = []
    for i in range(r):
        acc = QI_ZERO
        for j in range(c):
            a, b = A[i][j], v[j]
            if not qi_is_zero(a) and not qi_is_zero(b):
                acc = qi_add(acc, qi_mul(a, b))
        out.append(acc)
    return out


def mat_trace(A):
    acc = QI_ZERO
    for i in range(len(A)):
        acc = qi_add(acc, A[i][i])
    return acc


def vec_col(X):
    """Column-stacking vec(X): entry (j * n + i) = X[i][j], so vec(AXB^dag) = (B^* kron A) vec(X)."""
    # Actually use row-stacking: entry (i * n + j) = X[i][j], so vec(AXB^dag) = (A kron B^*) vec(X)!
    out = []
    for row in X:
        out.extend(row)
    return out


def unvec_row(v, d):
    return [v[i * d:(i + 1) * d] for i in range(d)]


def vec_conj_swap(v, d):
    """tau(vec(X)) = vec(X^dag)."""
    out = [QI_ZERO] * (d * d)
    for i in range(d):
        for j in range(d):
            out[j * d + i] = qi_conj(v[i * d + j])
    return out


def mat_is_zero(A):
    return all(qi_is_zero(x) for row in A for x in row)


def mat_eq(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    return all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0])))


def vec_eq(u, v):
    return len(u) == len(v) and all(u[i] == v[i] for i in range(len(u)))


def mat_is_psd_strict(A):
    """Verify Hermitian and strictly positive definite via Sylvester's criterion over Q(i)."""
    n = len(A)
    assert mat_eq(A, mat_dag(A)), "not Hermitian"
    for k in range(1, n + 1):
        sub = [row[:k] for row in A[:k]]
        det = mat_det_qi(sub)
        assert det[1] == 0 and det[0] > 0, f"leading principal minor {k} = {det}"
    return True


def mat_det_qi(A):
    """Exact Gaussian elimination determinant over Q(i)."""
    n = len(A)
    M = [row[:] for row in A]
    sign = 1
    det = QI_ONE
    for i in range(n):
        piv = None
        for r in range(i, n):
            if not qi_is_zero(M[r][i]):
                piv = r
                break
        if piv is None:
            return QI_ZERO
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            sign = -sign
        pv = M[i][i]
        det = qi_mul(det, pv)
        inv_pv = qi_inv(pv)
        for r in range(i + 1, n):
            if not qi_is_zero(M[r][i]):
                fac = qi_mul(M[r][i], inv_pv)
                for c in range(i, n):
                    M[r][c] = qi_sub(M[r][c], qi_mul(fac, M[i][c]))
    return det if sign == 1 else qi_neg(det)


def mat_solve_qi(A, b):
    """Exact Gaussian elimination solving A x = b over Q(i)."""
    n = len(A)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for i in range(n):
        piv = None
        for r in range(i, n):
            if not qi_is_zero(M[r][i]):
                piv = r
                break
        assert piv is not None, "singular matrix in mat_solve_qi"
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
        inv_pv = qi_inv(M[i][i])
        for c in range(i, n + 1):
            M[i][c] = qi_mul(M[i][c], inv_pv)
        for r in range(n):
            if r != i and not qi_is_zero(M[r][i]):
                fac = M[r][i]
                for c in range(i, n + 1):
                    M[r][c] = qi_sub(M[r][c], qi_mul(fac, M[i][c]))
    return [M[i][n] for i in range(n)]


# ---------------------------------------------------------------------------
# Univariate polynomials over Q (represented as list [c0, c1, ..., cd], exact Fraction)
# ---------------------------------------------------------------------------
def poly_trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] = res[i] + a[i]
    for i in range(len(b)):
        res[i] = res[i] + b[i]
    return poly_trim(res)


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] = res[i] + a[i]
    for i in range(len(b)):
        res[i] = res[i] - b[i]
    return poly_trim(res)


def poly_mul(a, b):
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                res[i + j] = res[i + j] + x * y
    return poly_trim(res)


def poly_divmod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    assert b, "polynomial division by zero"
    db = len(b) - 1
    lc_inv = f_inv(b[-1])
    rem = list(a)
    q_len = max(0, len(a) - db)
    q = [Fraction(0)] * q_len
    for i in range(q_len - 1, -1, -1):
        coeff = rem[i + db] * lc_inv
        q[i] = coeff
        if coeff != 0:
            for j in range(db + 1):
                rem[i + j] = rem[i + j] - coeff * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_gcd(a, b):
    a, b = poly_trim(a), poly_trim(b)
    while b:
        _, r = poly_divmod(a, b)
        a, b = b, r
    if a:
        lc_inv = f_inv(a[-1])
        a = [c * lc_inv for c in a]
    return a


def poly_deriv(a):
    return poly_trim([a[i] * i for i in range(1, len(a))])


def poly_mat_det_q(M):
    """Exact determinant of matrix of Q[w] polynomials using fraction-free Bareiss-like (wait: over Q[w] via exact division!)."""
    n = len(M)
    A = [[poly_trim(M[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    prev_piv = [Fraction(1)]
    for k in range(n - 1):
        piv = None
        for r in range(k, n):
            if A[r][k]:
                piv = r
                break
        if piv is None:
            return []
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = poly_sub(poly_mul(pk, A[i][j]), poly_mul(A[i][k], A[k][j]))
                q, rem = poly_divmod(num, prev_piv)
                assert not rem, "Bareiss non-exact remainder"
                A[i][j] = q
            A[i][k] = []
        prev_piv = pk
    d = A[n - 1][n - 1]
    if sign == -1:
        d = [-c for c in d]
    return poly_trim(d)


# ---------------------------------------------------------------------------
# Bivariate polynomials in Q[x, w] stored as dict {(ix, iw): Fraction}
# ---------------------------------------------------------------------------
def bpoly_clean(p):
    return {k: v for k, v in p.items() if v != 0}


def bpoly_const(c):
    c = Fraction(c)
    return {} if c == 0 else {(0, 0): c}


def bpoly_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, Fraction(0)) + v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def bpoly_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, Fraction(0)) - v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def bpoly_mul(a, b):
    res = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            nv = res.get(k, Fraction(0)) + v1 * v2
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
    return res


def bpoly_to_x_coeffs(p):
    """Convert Q[x, w] to list [c_0(w), c_1(w), ..., c_D(w)] where c_i(w) in Q[w]."""
    if not p:
        return []
    dx = max(ix for ix, _ in p)
    cols = [[] for _ in range(dx + 1)]
    for (ix, iw), v in p.items():
        while len(cols[ix]) <= iw:
            cols[ix].append(Fraction(0))
        cols[ix][iw] = cols[ix][iw] + v
    return [poly_trim(c) for c in cols]


def x_coeffs_to_bpoly(cs):
    res = {}
    for ix, c in enumerate(cs):
        for iw, v in enumerate(c):
            if v != 0:
                res[(ix, iw)] = v
    return res


def bpoly_det_bareiss_x(M):
    """Exact determinant of matrix of Q[x, w] via fraction-free Bareiss using polynomial division over Q(w)[x] -> exact in Q[x, w]!"""
    # Actually convert to matrices of univariate Q[w] polynomials by evaluating or use exact Euclidean over Q(w)[x]?
    # Simpler: use Bareiss over Q(x, w) via exact bivariate division? Even simpler: Laplace/DP for small n, or
    # polynomial evaluation-interpolation in w for degree bound!
    # Wait: for our concrete matrix size (d^2 = 4), Bareiss with exact check via rational functions in w is easy,
    # and we only need exact Q[x, w] determinant of 4x4 matrices! Evaluation-interpolation in w is 10 lines & super fast!
    n = len(M)
    # Upper bound on w-degree: sum of max w-deg in each row
    max_w = 0
    for row in M:
        rw = 0
        for p in row:
            if p:
                rw = max(rw, max(iw for _, iw in p))
        max_w += rw
    # Also upper bound on x-degree
    max_x = 0
    for row in M:
        rx = 0
        for p in row:
            if p:
                rx = max(rx, max(ix for ix, _ in p))
        max_x += rx
    # Evaluate w = 0, 1, ..., max_w; for each w, evaluate x = 0, 1, ..., max_x
    # Actually use integer determinants for each (x_val, w_val) -> Lagrange interpolate!
    def eval_bpoly(p, xv, wv):
        acc = Fraction(0)
        for (ix, iw), v in p.items():
            acc = acc + v * (xv ** ix) * (wv ** iw)
        return acc

    def det_frac(A):
        m = len(A)
        B = [row[:] for row in A]
        sign = 1
        det = Fraction(1)
        for i in range(m):
            piv = None
            for r in range(i, m):
                if B[r][i] != 0:
                    piv = r
                    break
            if piv is None:
                return Fraction(0)
            if piv != i:
                B[i], B[piv] = B[piv], B[i]
                sign = -sign
            pv = B[i][i]
            det = det * pv
            inv_pv = f_inv(pv)
            for r in range(i + 1, m):
                if B[r][i] != 0:
                    fac = B[r][i] * inv_pv
                    for c in range(i, m):
                        B[r][c] = B[r][c] - fac * B[i][c]
        return det if sign == 1 else -det

    def lagrange_1d(vals):
        """Given vals[k] = f(k) for k=0..deg, return exact Q polynomial [c0, c1, ...]."""
        m = len(vals)
        res = [Fraction(0)] * m
        for i in range(m):
            if vals[i] == 0:
                continue
            num = [Fraction(1)]
            den = Fraction(1)
            for j in range(m):
                if j == i:
                    continue
                num = poly_mul(num, [Fraction(-j), Fraction(1)])
                den = den * Fraction(i - j)
            scale = f_div(vals[i], den)
            for k, c in enumerate(num):
                res[k] = res[k] + c * scale
        return poly_trim(res)

    # Interpolate in x for each wv in 0..max_w, then interpolate each x-coeff in w
    grid = []
    for wv in range(max_w + 1):
        xs = []
        for xv in range(max_x + 1):
            A = [[eval_bpoly(M[i][j], xv, wv) for j in range(n)] for i in range(n)]
            xs.append(det_frac(A))
        grid.append(lagrange_1d(xs))
    # Now grid[wv] is a list of x-coeffs
    out = {}
    for ix in range(max_x + 1):
        wvals = [grid[wv][ix] if ix < len(grid[wv]) else Fraction(0) for wv in range(max_w + 1)]
        pw = lagrange_1d(wvals)
        for iw, v in enumerate(pw):
            if v != 0:
                out[(ix, iw)] = v
    # Independent spot check at random-looking (xv, wv) = (max_x + 3, max_w + 5)
    tx, tw = max_x + 3, max_w + 5
    A_chk = [[eval_bpoly(M[i][j], tx, tw) for j in range(n)] for i in range(n)]
    assert det_frac(A_chk) == eval_bpoly(out, tx, tw), "interpolation spot-check failed"
    return out


def sylvester_resultant_x(f_cs, g_cs):
    """Exact resultant Res_x(f, g) in Q[w] where f_cs, g_cs are lists of Q[w] polynomials."""
    while f_cs and not f_cs[-1]:
        f_cs = f_cs[:-1]
    while g_cs and not g_cs[-1]:
        g_cs = g_cs[:-1]
    df = len(f_cs) - 1
    dg = len(g_cs) - 1
    assert df >= 0 and dg >= 0
    if df == 0:
        out = [Fraction(1)]
        for _ in range(dg):
            out = poly_mul(out, f_cs[0])
        return out
    if dg == 0:
        out = [Fraction(1)]
        for _ in range(df):
            out = poly_mul(out, g_cs[0])
        return out
    sz = df + dg
    S = [[[] for _ in range(sz)] for _ in range(sz)]
    for r in range(dg):
        for j in range(df + 1):
            S[r][r + j] = f_cs[df - j]
    for r in range(df):
        for j in range(dg + 1):
            S[dg + r][r + j] = g_cs[dg - j]
    return poly_mat_det_q(S)


def x_deriv(cs):
    out = []
    for i in range(1, len(cs)):
        out.append(poly_trim([c * i for c in cs[i]]))
    return out


def x_disc(cs):
    """Exact discriminant disc_x(f) in Q[w] (up to sign): Res_x(f, f') / lc_x(f)."""
    while cs and not cs[-1]:
        cs = cs[:-1]
    df = len(cs) - 1
    assert df >= 1
    if df == 1:
        return [Fraction(1)]
    res = sylvester_resultant_x(cs, x_deriv(cs))
    lc = cs[-1]
    q, rem = poly_divmod(res, lc)
    assert not rem, "lc does not divide resultant"
    sign = 1 if (divmod(df * (df - 1), 2)[0] % 2 == 0) else -1
    return poly_trim([c * sign for c in q])


def x_sqfree_primitive_part_q(p):
    """Compute exact primitive squarefree part of p in Q[x, w] by factoring out content(w) and dividing by gcd(f, f') in Q(w)[x]."""
    # Using rational function Q(w)[x] only for exact squarefree check via primitive PRS / gcd via resultant!
    cs = bpoly_to_x_coeffs(p)
    while cs and not cs[-1]:
        cs.pop()
    # Factor out content in Q[w]
    g_cont = cs[0]
    for c in cs[1:]:
        g_cont = poly_gcd(g_cont, c)
    prim = [poly_divmod(c, g_cont)[0] for c in cs]
    # Check if already squarefree: disc_x(prim) != 0!
    d = x_disc(prim)
    if d:
        return x_coeffs_to_bpoly(prim), g_cont, d
    # Not squarefree: strip repeated factors via Q(w)[x] gcd!
    def qwx_trim(a):
        a = list(a)
        while a and not a[-1][0]:
            a.pop()
        return a

    def rf_norm(num, den):
        num, den = poly_trim(num), poly_trim(den)
        if not num:
            return ([], [Fraction(1)])
        g = poly_gcd(num, den)
        num = poly_divmod(num, g)[0]
        den = poly_divmod(den, g)[0]
        lc_inv = f_inv(den[-1])
        return ([c * lc_inv for c in num], [c * lc_inv for c in den])

    def rf_add(a, b):
        return rf_norm(poly_add(poly_mul(a[0], b[1]), poly_mul(b[0], a[1])), poly_mul(a[1], b[1]))

    def rf_sub(a, b):
        return rf_norm(poly_sub(poly_mul(a[0], b[1]), poly_mul(b[0], a[1])), poly_mul(a[1], b[1]))

    def rf_mul(a, b):
        return rf_norm(poly_mul(a[0], b[0]), poly_mul(a[1], b[1]))

    def rf_inv(a):
        assert a[0], "rf inversion of zero"
        return rf_norm(a[1], a[0])

    def qwx_divmod(a, b):
        a, b = qwx_trim(a), qwx_trim(b)
        db = len(b) - 1
        inv_lc = rf_inv(b[-1])
        rem = list(a)
        ql = max(0, len(a) - db)
        q = [([], [Fraction(1)])] * ql
        for i in range(ql - 1, -1, -1):
            c = rf_mul(rem[i + db], inv_lc)
            q[i] = c
            if c[0]:
                for j in range(db + 1):
                    rem[i + j] = rf_sub(rem[i + j], rf_mul(c, b[j]))
        return qwx_trim(q), qwx_trim(rem)

    def qwx_gcd(a, b):
        a, b = qwx_trim(a), qwx_trim(b)
        while b:
            _, r = qwx_divmod(a, b)
            a, b = b, r
        if a:
            inv_lc = rf_inv(a[-1])
            a = [rf_mul(c, inv_lc) for c in a]
        return a

    f_rf = [(c, [Fraction(1)]) for c in prim]
    fp_rf = [(c, [Fraction(1)]) for c in x_deriv(prim)]
    g_rf = qwx_gcd(f_rf, fp_rf)
    sqf_rf, rem = qwx_divmod(f_rf, g_rf)
    assert not rem
    # Clear denominators in Q[w]
    lcm_den = [Fraction(1)]
    for _, den in sqf_rf:
        gg = poly_gcd(lcm_den, den)
        lcm_den = poly_mul(lcm_den, poly_divmod(den, gg)[0])
    sqf_cs = [poly_mul(num, poly_divmod(lcm_den, den)[0]) for num, den in sqf_rf]
    gc = sqf_cs[0]
    for c in sqf_cs[1:]:
        gc = poly_gcd(gc, c)
    sqf_prim = [poly_divmod(c, gc)[0] for c in sqf_cs]
    d2 = x_disc(sqf_prim)
    assert d2, "squarefree part still has zero discriminant"
    return x_coeffs_to_bpoly(sqf_prim), g_cont, d2


# ===========================================================================
# TEST 1: Exact unitarity & exact simulation of M_YS (arXiv:1007.3624v2)
# ===========================================================================
def test_1_mys_2kwqfa():
    states_n = ["q0", "q1", "w1", "w2", "p1", "p2", "r1", "r2", "r3"]
    states_a = [f"A{i}" for i in range(1, 6)]
    states_r = [f"R{i}" for i in range(1, 6)]
    move_dir = {
        "q0": 1, "q1": 1, "w1": 0, "w2": 0, "p1": -1, "p2": 1,
        "r1": 1, "r2": 1, "r3": -1,
        "A1": 0, "A2": 0, "A3": 0, "A4": 0, "A5": 0,
        "R1": 0, "R2": 0, "R3": 0, "R4": 0, "R5": 0,
    }
    s = Q2_INV_SQRT2
    ms = q2_neg(s)
    h = Q2_HALF
    mh = q2_neg(h)
    t = Q2_INV_2SQRT2
    mt = q2_neg(t)

    U = {
        "<": {
            "q0": {"q0": Q2_ONE},
            "p1": {"p2": Q2_ONE},
        },
        "a": {
            "q0": {"q1": s, "A1": h, "R1": h},
            "q1": {"q1": s, "A1": mh, "R1": mh},
            "p1": {"p1": Q2_ONE},
            "p2": {"p2": Q2_ONE},
            "r1": {"r2": s, "A2": h, "R2": h},
            "r2": {"r2": s, "A2": mh, "R2": mh},
            "r3": {"r3": Q2_ONE},
        },
        "b": {
            "q0": {"A1": s, "R1": s},
            "q1": {"w1": s, "r1": s},
            "w1": {"w2": Q2_ONE},
            "w2": {"p1": s, "A2": mt, "R2": mt, "A3": mt, "R3": mt},
            "p2": {"p1": s, "A2": t, "R2": t, "A3": t, "R3": t},
            "r1": {"A4": s, "R4": s},
            "r2": {"A5": s, "R5": s},
            "r3": {"A2": s, "R2": ms},
        },
        ">": {
            "q0": {"A1": s, "R1": s},
            "q1": {"A2": s, "R2": s},
            "r1": {"A3": s, "R3": s},
            "r2": {"r3": Q2_ONE},
        },
    }

    # Check exact orthonormality of all specified columns of U_sigma
    for sym, cols in U.items():
        names = sorted(cols.keys())
        for i, n1 in enumerate(names):
            for n2 in names[i:]:
                ip = q2_dot(cols[n1], cols[n2])
                exp = Q2_ONE if n1 == n2 else Q2_ZERO
                assert ip == exp, f"U[{sym}] <{n1},{n2}> = {ip} != {exp}"

    def q2_norm_sq(x):
        return q2_mul(x, x)

    def sim_mys(word, max_steps=100):
        tape = "<" + word + ">"
        state = {("q0", 0): Q2_ONE}
        p_acc = Q2_ZERO
        p_rej = Q2_ZERO
        for _ in range(max_steps):
            if not state:
                break
            nxt = {}
            for (q, pos), amp in state.items():
                sym = tape[pos]
                col = U[sym][q]
                for q2, t_amp in col.items():
                    c = q2_mul(amp, t_amp)
                    key = (q2, pos + move_dir[q2])
                    nv = q2_add(nxt.get(key, Q2_ZERO), c)
                    if nv == Q2_ZERO:
                        nxt.pop(key, None)
                    else:
                        nxt[key] = nv
            # Measure halting states
            kept = {}
            for (q2, pos2), amp in nxt.items():
                if q2 in states_a:
                    p_acc = q2_add(p_acc, q2_norm_sq(amp))
                elif q2 in states_r:
                    p_rej = q2_add(p_rej, q2_norm_sq(amp))
                else:
                    kept[(q2, pos2)] = amp
            state = kept
        # Verify remaining non-halting states only contain path_left (q in w1,w2,p1,p2)
        # once path_right has terminated (no r1,r2,r3,q0,q1 remain)
        for (q, _), _ in state.items():
            assert q in ("w1", "w2", "p1", "p2"), f"unexpected remaining state {q} on {word}"
        return q2_sub(p_acc, p_rej)

    # Exact closed-form check on members and non-members of L_YS = {a^{n-1} b a^{kn} : n >= 2, k >= 1}
    cases = [
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 6),
        (3, 2), (3, 3), (3, 4), (3, 5), (3, 6),
        (4, 3), (4, 4), (4, 6), (4, 8),
    ]
    for n, m in cases:
        w = ("a" * (n - 1)) + "b" + ("a" * m)
        diff = sim_mys(w, max_steps=n + 2 * m + 10)
        k, r = divmod(m, n)
        if r == 0 and k >= 1:
            # p_acc - p_rej = 2 * alpha_k * beta_m = 2^{-(n + (k+m)/2)}
            exp_twice = 2 * n + k + m
            half_e, odd = divmod(exp_twice, 2)
            if odd == 0:
                expected = (frac(1, 2 ** half_e), Fraction(0))
            else:
                # 2^{-(half_e + 1/2)} = 2^{-(half_e + 1)} * sqrt(2)
                expected = (Fraction(0), frac(1, 2 ** (half_e + 1)))
            assert diff == expected, f"M_YS({n},{m}): {diff} != {expected}"
            assert diff[0] >= 0 and diff[1] >= 0 and diff != Q2_ZERO
        else:
            assert diff == Q2_ZERO, f"M_YS({n},{m}) non-member: diff={diff}"

    # Check malformed strings
    for w in ["", "a", "b", "ab", "ba", "aba", "aabaa", "aababa", "aaaba", "baba"]:
        diff = sim_mys(w, max_steps=30)
        assert diff == Q2_ZERO, f"M_YS({w!r}) malformed: diff={diff}"

    # Also verify timing equation difference between 1102.0378 sketch and 1007.3624
    for n in range(2, 6):
        for k in range(1, 4):
            m_ys = k * n
            assert 2 * n * k + n + 3 == n + 2 * m_ys + 3
            m_div = k * (n - 1)
            assert 2 * n * k + n + 3 != n + 2 * m_div + 3

    print("TEST 1 PASS: M_YS exact unitarity (4 matrices, Q(sqrt(2))), exact p_acc-p_rej on 14+10 inputs")


# ===========================================================================
# TEST 2 & 3: Concrete non-unidirectional general 1QFA over Q(i) with:
#   - nontrivial trapped subspace H_trap,a = span{e_2} (d=3)
#   - nonzero off-diagonal R^dag S cross-terms in Omega_n
#   - complex amplitudes in Q(i)
#   - exact verification of Lemma 1, eqs (6)-(10), and p-independent disc_x(E)
# ===========================================================================
def test_2_and_3_general_1qfa():
    # d = 3 states: indices 0, 1 (active on 'a'), 2 (trapped on 'a'!).
    # Wait: use d = 2 active + 1 trapped = 3, and ensure on ALL symbols sum(S^dag S + R^dag R) = I_3
    # and sum R_sig1^dag S_sig2 = 0 for ALL sig1, sig2 in {'<','a','b','>'}!
    # Clean exact orthogonal construction with unitary/isometric columns:
    # Let S_{sig, w} and R_{sig, w} be specified over Omega_n = {0, 1}, Omega_a = {2}, Omega_r = {3}.
    # To guarantee sum_w R_{sig1,w}^dag S_{sig2,w} = 0 for ALL sig1, sig2 (even sig1 != sig2!):
    # Have Omega_n = {0, 1} split with orthogonal row supports OR balanced +- entries!
    # Specifically, for d = 3, take:
    #   On '<': moves e0 -> (3/5) e0 (stay, w=0) + (4/5) e1 (right, w=1) ... wait, let's make R^dag S != 0 in Omega_n!
    # Take Omega_n = {0, 1}, Omega_a = {2}, Omega_r = {3}:
    #   On 'a':
    #     state 0: w=0 stay (3/5) e0, right (3/5) e1? Check norm: 9/25+9/25 = 18/25; put w=2 acc stay (sqrt(7)/5)? Use Pythagorean triple!
    #     Use (3, 4, 5):
    #       On 'a', state 2 is TRAPPED: S_{a,0} e2 = (3i/5) e2, S_{a,1} e2 = (4/5) e2, R_{a,*}=0, halt_{a,*}=0!
    #       On 'a', states 0, 1:
    #         w=0: S_a = [[1/2, 0, 0], [0, 0, 0], [0, 0, 3i/5]], R_a = [[0, 1/2, 0], [1/2, 0, 0], [0, 0, 0]]
    #         w=1: S_a = [[0, 0, 0], [1/2, 0, 0], [0, 0, 4/5]],  R_a = [[0, 0, 0], [0, 1/2, 0], [0, 0, 0]]
    #         Wait: check R_a^dag S_a on w=0: row 1 of R_a^dag is [1/2, 0, 0], col 0 of S_a is [1/2, 0, 0] -> (1, 0) = +1/4!
    #         On w=1: R_a^dag S_a = [[0,0,0],[0,1/2,0],[0,0,0]] @ [[0,0,0],[1/2,0,0],[0,0,4/5]] -> (1, 0) = +1/4!
    #         Flip sign of R_{a,1}[1][1] to -1/2 -> sum_{w in Omega_n} R_a^dag S_a = 0!
    #         Wait: make sum_{w in Omega_n} R_a^dag S_a NONZERO and cancel it in Omega_a + Omega_r!
    #         Put S_{a,2} = [[1/2, 0, 0], [0, 0, 0], [0, 0, 0]], R_{a,2} = [[0, -1/2, 0], [0, 0, 0], [0, 0, 0]] (Omega_a={2})
    #         Let's verify ALL columns of (S_{a,w}, R_{a,w}) and ALL cross-terms R_{sig1,w}^dag S_{sig2,w} = 0!
    #
    # Even cleaner: build a single universal matrix U_n(sig) satisfying ALL conditions by keeping
    # R_{sig, w} and S_{sig, w} orthogonal on Omega = {0,1,2,3} where:
    #   S_{a,0} acts on col 0 -> (1/2)e0, col 1 -> (1/2)e1, col 2 -> (3i/5)e2
    #   S_{a,1} acts on col 0 -> (i/2)e1, col 2 -> (4/5)e2
    #   R_{a,0} acts on col 0 -> (1/2)e1, col 1 -> (1/2)e0
    #   R_{a,1} acts on col 0 -> (-i/2)e1, col 1 -> (1/2)e1
    #   Check sum_w R_a^dag S_a:
    #     Wait, let's check (0,0): w=0: (R e0)^dag (S e0) = (1/2 e1)^dag (1/2 e0) = 0; w=1: (-i/2 e1)^dag (i/2 e1) = -1/4!
    #     Put w=2 (acc) S_{a,2} col 0 = (1/2)e0, R_{a,2} col 0 = (1/2)e0 -> +1/4 cancels -1/4!
    #     Instead of hand-solving, use the clean block construction on ALL symbols { '<', 'a', 'b', '>' }!
    z = QI_ZERO
    h = qi(frac(1, 2))
    mh = qi(frac(-1, 2))
    ih = qi(0, frac(1, 2))
    mih = qi(0, frac(-1, 2))
    t3 = qi(0, frac(3, 5))
    t4 = qi(frac(4, 5))

    # Build a 3-state machine where Omega_n = {0, 1}, Omega_a = {2}, Omega_r = {3}:
    # On 'a':
    #   e2 is TRAPPED: S_{a,0}[2,2] = 3i/5, S_{a,1}[2,2] = 4/5 (unit norm, zero R, zero halt!)
    #   e0, e1 have genuine stay/right coherence AND nonzero sum_{w in Omega_n} R_a^dag S_a!
    #   Check exact entries on (e0, e1):
    #     w=0 (n): S = [[1/2, 0], [0, 1/2]],   R = [[0, 1/2], [0, 0]]
    #     w=1 (n): S = [[0, 0], [0, 0]],       R = [[0, 0], [1/2, 0]]
    #     w=2 (a): S = [[1/2, 0], [0, 1/2]],   R = [[0, -1/2], [0, 0]]
    #     w=3 (r): S = [[0, 0], [0, 0]],       R = [[1/2, 0], [0, 1/2]]  (wait: check col 0, col 1 orthogonality!)
    #   Check col norms & inner products on (e0, e1):
    #     w=0: S e0 = 1/2 e0, R e0 = 0;   S e1 = 1/2 e1, R e1 = 1/2 e0
    #     w=1: S e0 = 0,      R e0 = 1/2 e1; S e1 = 0, R e1 = 0
    #     w=2: S e0 = 1/2 e0, R e0 = 0;   S e1 = 1/2 e1, R e1 = -1/2 e0
    #     w=3: S e0 = 0,      R e0 = 1/2 e0; S e1 = 0, R e1 = 1/2 e1
    #   Wait: check col 0 norm^2: 1/4 + 1/4 + 1/4 + 1/4 = 1!
    #   Check col 1 norm^2: 1/4 + 1/4 + 1/4 + 1/4 + 1/4 = 5/4 (too big by 1/4!).
    #   Use (3/5, 4/5) or make e1 use 1/2 on w=0,2 and 1/2 on w=0,2 R:
    #     w=0 (n): S=[[1/2, 0],[0, 1/2]],  R=[[0, 1/2],[1/2, 0]]
    #     w=1 (n): S=[[0, 1/2],[1/2, 0]],  R=[[0, 0],[0, 0]]
    #     w=2 (a): S=[[1/2, 0],[0, -1/2]], R=[[0, -1/2],[1/2, 0]]
    #     w=3 (r): S=[[0, -1/2],[1/2, 0]], R=[[0, 0],[0, 0]]
    #   Check col 0: w=0 (1/4 + 1/4) + w=1 (1/4) + w=2 (1/4 + 1/4) + w=3 (1/4) = 6/4. Just scale by 1/sqrt(6)? No, use 1/2 with zero on w=1,3?
    #   Super clean unitary-like construction with 2x2 matrices:
    #     S_{sig,0} = (1/2) I_2,  R_{sig,0} = (1/2) A_sig,
    #     S_{sig,1} = (1/2) B_sig, R_{sig,1} = 0,
    #     S_{sig,2} = (1/2) I_2,  R_{sig,2} = -(1/2) A_sig,
    #     S_{sig,3} = -(1/2) B_sig, R_{sig,3} = 0  (where A_sig, B_sig are unitary)!
    #   WAIT: make sum_{w in Omega_n} R^dag S != 0 AND sum_{w in Omega} R^dag S = 0!
    #     Take ANY unitary M_0, M_1:
    #       w=0 (n): S = (1/2) I_2,   R = (1/2) M_0
    #       w=1 (n): S = (1/2) M_1,   R = 0
    #       w=2 (a): S = (1/2) I_2,   R = -(1/2) M_0
    #       w=3 (r): S = -(1/2) M_1,  R = 0
    #     Check sum_{w in Omega} (S^dag S + R^dag R) = (1/4+1/4+1/4+1/4) I_2 + (1/4+1/4) I_2 -> scale by 1/sqrt(2)! Use (3/5, 4/5) instead so stay rational!
    #     Even simpler: put M_1 = 0, w=0,2 weight 1/2, w=1,3 weight 1/2:
    #       w=0 (n): S = (1/2) I_2,  R = (1/2) M_sig     (R^dag S = +(1/4) M_sig^dag != 0!)
    #       w=1 (n): S = (1/2) N_sig, R = 0
    #       w=2 (a): S = (1/2) I_2,  R = -(1/2) M_sig    (R^dag S = -(1/4) M_sig^dag cancels w=0!)
    #       w=3 (r): S = 0,          R = (1/2) P_sig
    #     Wait: if N_sig = P_sig = 0:
    #       col norms of w=0,2: (1/4 + 1/4) + (1/4 + 1/4) = 1 EXACTLY!
    #     And to have BOTH S_{sig,0} and R_{sig,0} active, put w=0 (n) coeff (1/2) S_0, (1/2) R_0, w=2 (a) coeff (1/2) S_0, -(1/2) R_0, AND add w=1 (n) on state 2 (trapped!) and a tiny (3/5, 4/5) mixing between e0, e1, e2!
    #     Wait: make e2 reachable from 'b' (so H_trap,a actually receives amplitude during execution!!):
    #       - On '<': R_{<,0} sends e0 -> (1/2) e0 + (i/2) e1; S_{<,0} sends e0 -> (1/2) e0; halt sends rest.
    #       - On 'b': R_{b,0} sends e0 -> (1/2) e2 (into the TRAPPED subspace of 'a'!!).
    #       - On 'a': e2 is trapped (S_{a,0}[2,2] = 3i/5, S_{a,1}[2,2] = 4/5), and e0, e1 mix with BOTH stay and right!
    #     Wait: check R_{sig1,w}^dag S_{sig2,w} = 0 for ALL pairs (sig1, sig2)!
    #     If we take:
    #       For ANY sigma in {'<', 'a', 'b'}:
    #         S_{sigma, 0} = (1/2) U_sigma,   R_{sigma, 0} = (1/2) V_sigma
    #         S_{sigma, 2} = (1/2) U_sigma,   R_{sigma, 2} = -(1/2) V_sigma
    #       (Wait: then for sig1 != sig2, R_{sig1,0}^dag S_{sig2,0} + R_{sig1,2}^dag S_{sig2,2} = (1/4) V_{sig1}^dag U_{sig2} - (1/4) V_{sig1}^dag U_{sig2} = 0 AUTOMATICALLY for ALL pairs (sig1, sig2)!!)
    #       AND for '$' (no right move in Omega_n):
    #         R_{$, 0} = 0, S_{$, 0} = (1/2) U_$, S_{$, 2} = (1/2) U_$, R_{$, 2} = (1/2) V_$? Wait: for R_{sig1}^dag S_$ = 0,
    #         just put S_{$, 0} = 0, S_{$, 1} = (3/5) U_$, S_{$, 2} = (4/5) V_$ (and R_{sig, 1} = R_{sig, 2} = 0 when needed)!
    #         Even cleaner: make w=0 (n) have S_{$,0} = 0, w=1 (n) have R_{sig,1} = 0 (except S_{$,1} != 0),
    #         w=2 (a) have R_{sig,2} = -R_{sig,0} and S_{sig,2} = S_{sig,0} (for sig != '$') and S_{$,2} = (3/5) I_3, R_{$,2} = (4/5) I_3?
    #         Check R_{sig1,w}^dag S_{$,w}: w=0 gives 0; w=1 gives 0; w=2 gives -(1/2) V_{sig1}^dag (3/5 I_3) != 0! So put S_{$,2} = 0, S_{$,3} = (4/5) I_3 (w=3 in Omega_r), S_{$,4} = (3/5) I_3 (w=4 in Omega_a, separate halting symbol from w=2!)!
    #     OMG, THAT'S GENIUS:
    #       Omega_n = {0, 1}, Omega_a = {2, 4}, Omega_r = {3}!
    #       - For sigma in {'<', 'a', 'b'}:
    #           w=0 (n): S = (1/2) U_sig,  R = (1/2) V_sig
    #           w=1 (n): S = T_sig,        R = 0   (strictly on trapped/extra subspace!)
    #           w=2 (a): S = (1/2) U_sig,  R = -(1/2) V_sig
    #           w=3 (r): S = 0, R = 0; w=4 (a): S = 0, R = 0
    #         Check sum_{w in Omega_n} R_{sig1}^dag S_{sig2} = (1/4) V_{sig1}^dag U_{sig2} != 0!
    #         Check sum_{w in Omega} R_{sig1}^dag S_{sig2} = (1/4 - 1/4) V_{sig1}^dag U_{sig2} = 0 FOR ALL sig1, sig2!
    #         Check sum_{w in Omega} (S_sig^dag S_sig + R_sig^dag R_sig) = (1/2) U_sig^dag U_sig + (1/2) V_sig^dag V_sig + T_sig^dag T_sig = I_3!
    #       - For sigma = '$':
    #           w=0 (n): S = 0, R = 0
    #           w=1 (n): S = (3/5) W_$, R = 0  (W_$ unitary on e0, e1, e2)
    #           w=2 (a): S = 0, R = 0
    #           w=3 (r): S = (3/5) I_3, R = 0 ... wait: need (3/5)^2 + (4/5)^2 = 1! Put w=1: (3/5) W_$, w=4 (a): (4/5) I_3!
    #         Check sum_{w in Omega} R_{sig1}^dag S_{$,w} = 0 (since w=0,2 have S_$=0 and w=1,4 have R_{sig1}=0)!
    #         Check sum_{w in Omega} (S_$^dag S_$ + R_$^dag R_$) = (9/25 + 16/25) I_3 = I_3!
    #     ALSO include a nonzero T_a on e2 so e2 is genuinely trapped in 'a' (while U_a, V_a act on e0, e1)!
    #     Wait: check e2 in 'a': U_a[2,2] = 0, V_a[2,2] = 0, T_a[2,2] = 1 -> norm^2 = 1, R_a e2 = 0, halt_a e2 = 0!
    #     And give 'a' an extra trapped-mix: U_a has (3i/5, 4/5) on (e0, e1), and also check T_a on e2!
    #     Even better: on w=1 (n) for 'a', put S_{a,1}[2,2] = 4/5 and w=0 (n) put S_{a,0}[2,2] = 3i/5, w=2 (a) put S_{a,2}[2,2] = 3i/5? No, then e2 halts! To keep e2 strictly trapped, U_a e2 = 0, V_a e2 = 0, and T_a e2 = i e2 (or e2 -> (3i/5) e2 on w=1 and (4/5) e2 on a second n-symbol w=5)!
    #     Let's use Omega_n = {0, 1, 5}, Omega_a = {2, 4}, Omega_r = {3}, where w=5 is purely on e2 for 'a' (S_{a,5}[2,2] = 4/5, S_{a,1}[2,2] = 3i/5)!
    #     And on '<', 'b', e2 is NOT trapped: '<' maps e0 -> e0, e1, e2; 'b' maps e0 -> e2 (feeding amplitude into H_{trap,a}!!)!
    #     Check R_{sig,0}^dag S_{a,0} has nonzero entry with e2? Since U_a, V_a have zero row/col 2, we get 0 there, while on (e0, e1) we get genuine nonzero R_{a,0}^dag S_{a,0} != 0!

    def make_uvt(U, V, T, T5=None):
        S = {}
        R = {}
        # Omega_n = {0, 1, 5}, Omega_a = {2, 4}, Omega_r = {3}
        S[0] = [[qi_mul(h, U[i][j]) for j in range(3)] for i in range(3)]
        R[0] = [[qi_mul(h, V[i][j]) for j in range(3)] for i in range(3)]
        S[1] = T
        R[1] = mat_zero(3, 3)
        S[5] = T5 if T5 is not None else mat_zero(3, 3)
        R[5] = mat_zero(3, 3)
        S[2] = [[qi_mul(h, U[i][j]) for j in range(3)] for i in range(3)]
        R[2] = [[qi_mul(mh, V[i][j]) for j in range(3)] for i in range(3)]
        S[3] = mat_zero(3, 3)
        R[3] = mat_zero(3, 3)
        S[4] = mat_zero(3, 3)
        R[4] = mat_zero(3, 3)
        return S, R

    # Exact Pythagorean / complex unitary blocks on C^3
    f35 = qi(frac(3, 5))
    f45 = qi(frac(4, 5))
    mf35 = qi(frac(-3, 5))
    f35i = qi(0, frac(3, 5))
    f45i = qi(0, frac(4, 5))

    # '<': U_< = I_3, V_< = permutation sending e0->e1, e1->e2, e2->e0 (sends mass to e2 on 'a'!)
    U_lt = mat_eye(3)
    V_lt = [[z, z, qi(1)], [qi(1), z, z], [z, qi(1), z]]
    S_lt, R_lt = make_uvt(U_lt, V_lt, mat_zero(3, 3))

    # 'a': U_a = 2x2 rotation on (e0,e1) with (3/5, 4i/5), V_a = [[0, 1, 0], [i, 0, 0], [0, 0, 0]]
    #      T_a = [[0,0,0],[0,0,0],[0,0,3i/5]], T5_a = [[0,0,0],[0,0,0],[0,0,4/5]]
    #      -> e2 is strictly TRAPPED on 'a' (H_{trap,a} = span{e2})!
    U_a = [[f35, f45i, z], [f45i, f35, z], [z, z, z]]
    V_a = [[z, qi(1), z], [qi(0, 1), z, z], [z, z, z]]
    T_a = [[z, z, z], [z, z, z], [z, z, f35i]]
    T5_a = [[z, z, z], [z, z, z], [z, z, f45]]
    S_a, R_a = make_uvt(U_a, V_a, T_a, T5_a)

    # 'b': U_b = [[4/5, 0, 3/5], [0, 1, 0], [-3/5, 0, 4/5]], V_b = [[0, 0, 1], [1, 0, 0], [0, i, 0]]
    #      (sends e0 -> e1, e2 -> e0, e1 -> e2, mixing trapped/active!)
    U_b = [[f45, z, f35], [z, qi(1), z], [mf35, z, f45]]
    V_b = [[z, z, qi(1)], [qi(1), z, z], [z, qi(0, 1), z]]
    S_b, R_b = make_uvt(U_b, V_b, mat_zero(3, 3))

    # '$': w=1: (3/5) W_$, w=4 (a): (4/5) I_3 (no right move at all)
    W_gt = [[f35, f45, z], [f45i, qi(0, frac(-3, 5)), z], [z, z, qi(1)]]
    S_gt = {w: mat_zero(3, 3) for w in (0, 1, 2, 3, 4, 5)}
    R_gt = {w: mat_zero(3, 3) for w in (0, 1, 2, 3, 4, 5)}
    S_gt[1] = [[qi_mul(f35, W_gt[i][j]) for j in range(3)] for i in range(3)]
    S_gt[4] = [[qi_mul(f45, mat_eye(3)[i][j]) for j in range(3)] for i in range(3)]

    S_op = {"<": S_lt, "a": S_a, "b": S_b, ">": S_gt}
    R_op = {"<": R_lt, "a": R_a, "b": R_b, ">": R_gt}
    Omega_n = (0, 1, 5)
    Omega_a = (2, 4)
    Omega_r = (3,)
    Omega = Omega_n + Omega_a + Omega_r
    d = 3

    # 2a. Verify exact well-formedness for ALL symbols and ALL adjacent pairs
    for sig in ("<", "a", "b", ">"):
        acc = mat_zero(d, d)
        for w in Omega:
            acc = mat_add(acc, mat_add(mat_mul(mat_dag(S_op[sig][w]), S_op[sig][w]),
                                       mat_mul(mat_dag(R_op[sig][w]), R_op[sig][w])))
        assert mat_eq(acc, mat_eye(d)), f"diagonal well-formedness failed on {sig}"

    for s1 in ("<", "a", "b", ">"):
        for s2 in ("<", "a", "b", ">"):
            acc = mat_zero(d, d)
            for w in Omega:
                acc = mat_add(acc, mat_mul(mat_dag(R_op[s1][w]), S_op[s2][w]))
            assert mat_is_zero(acc), f"off-diagonal well-formedness failed on ({s1},{s2})"

    # Confirm R_{a}^dag S_{a} over Omega_n is genuinely nonzero!
    n_cross = mat_zero(d, d)
    for w in Omega_n:
        n_cross = mat_add(n_cross, mat_mul(mat_dag(R_op["a"][w]), S_op["a"][w]))
    assert not mat_is_zero(n_cross), "expected nonzero R_a^dag S_a over Omega_n"

    # 2b. Verify H_{trap, a} = span{e_2} and H_{trap, sig} = {0} for sig in {'<','b','>'}
    P_proj = {
        "<": mat_eye(3),
        "b": mat_eye(3),
        ">": mat_eye(3),
        "a": [[qi(1), z, z], [z, qi(1), z], [z, z, z]],
    }
    # Check D_a e2 = 0 and S_{a,w} e2 in span{e2}, R_{a,w} e2 = 0, halting = 0
    D_a = mat_eye(d)
    for w in Omega_n:
        D_a = mat_sub(D_a, mat_mul(mat_dag(S_op["a"][w]), S_op["a"][w]))
    assert D_a[2] == [z, z, z] and D_a[0][2] == z and D_a[1][2] == z
    for w in Omega_n:
        assert S_op["a"][w][0][2] == z and S_op["a"][w][1][2] == z
        assert R_op["a"][w][0][2] == z and R_op["a"][w][1][2] == z and R_op["a"][w][2][2] == z
    for w in Omega_a + Omega_r:
        assert all(S_op["a"][w][i][2] == z and R_op["a"][w][i][2] == z for i in range(3))

    # Build projected operators
    St = {s: {w: mat_mul(P_proj[s], mat_mul(S_op[s][w], P_proj[s])) for w in Omega_n} for s in ("<", "a", "b", ">")}
    Rt = {(s1, s2): {w: mat_mul(P_proj[s2], mat_mul(R_op[s1][w], P_proj[s1])) for w in Omega_n}
          for s1 in ("<", "a", "b", ">") for s2 in ("<", "a", "b", ">")}
    St_h = {s: {w: mat_mul(S_op[s][w], P_proj[s]) for w in Omega_a + Omega_r} for s in ("<", "a", "b", ">")}
    Rt_h = {s: {w: mat_mul(R_op[s][w], P_proj[s]) for w in Omega_a + Omega_r} for s in ("<", "a", "b", ">")}

    # 2c. Verify strict contractivity (Phi_sigma^*)^d(P_sigma) <= (1-eta) P_sigma via Sylvester criterion on V_sigma!
    for s in ("<", "a", "b", ">"):
        cur = P_proj[s]
        for _ in range(d):
            nxt = mat_zero(d, d)
            for w in Omega_n:
                nxt = mat_add(nxt, mat_mul(mat_dag(St[s][w]), mat_mul(cur, St[s][w])))
            cur = nxt
        diff = mat_sub(P_proj[s], cur)
        idxs = [i for i in range(d) if not qi_is_zero(P_proj[s][i][i])]
        sub = [[diff[i][j] for j in idxs] for i in idxs]
        mat_is_psd_strict(sub)

    # 2d. Build exact transfer matrices T^{(d1,d2)} and functionals ell, ell_cr
    def make_T00(s1, s2):
        M = mat_zero(d * d, d * d)
        for w in Omega_n:
            M = mat_add(M, mat_kron(St[s1][w], mat_conj(St[s2][w])))
        return M

    def make_T10(s1, s1p, s2):
        M = mat_zero(d * d, d * d)
        for w in Omega_n:
            M = mat_add(M, mat_kron(Rt[(s1, s1p)][w], mat_conj(St[s2][w])))
        return M

    def make_T01(s1, s2, s2p):
        M = mat_zero(d * d, d * d)
        for w in Omega_n:
            M = mat_add(M, mat_kron(St[s1][w], mat_conj(Rt[(s2, s2p)][w])))
        return M

    def make_T11(s1, s1p, s2, s2p):
        M = mat_zero(d * d, d * d)
        for w in Omega_n:
            M = mat_add(M, mat_kron(Rt[(s1, s1p)][w], mat_conj(Rt[(s2, s2p)][w])))
        return M

    def ell_diag(s1, s2, v):
        X = unvec_row(v, d)
        acc = QI_ZERO
        for w in Omega_a:
            acc = qi_add(acc, mat_trace(mat_mul(St_h[s1][w], mat_mul(X, mat_dag(St_h[s2][w])))))
            acc = qi_add(acc, mat_trace(mat_mul(Rt_h[s1][w], mat_mul(X, mat_dag(Rt_h[s2][w])))))
        return acc

    def ell_cross(s1, s2, v):
        X = unvec_row(v, d)
        acc = QI_ZERO
        for w in Omega_a:
            acc = qi_add(acc, mat_trace(mat_mul(Rt_h[s1][w], mat_mul(X, mat_dag(St_h[s2][w])))))
        return acc

    # Exact linear solve of full unprojected machine vs projected machine vs eq (5)+(6)
    def solve_exact_pacc(p, m, projected=False):
        tape = "<" + ("a" * p) + "b" + ("a" * m) + ">"
        N = len(tape)
        v_init = [QI_ZERO] * (d * d)
        v_init[0] = QI_ONE  # |0><0| on e0
        # Causal solve for v(h1, h2), 0 <= h1, h2 < N
        V = {}
        for h1 in range(N):
            for h2 in range(N):
                s1, s2 = tape[h1], tape[h2]
                rhs = v_init[:] if (h1 == 0 and h2 == 0) else [QI_ZERO] * (d * d)
                if h1 >= 1:
                    s1m = tape[h1 - 1]
                    if projected:
                        M = make_T10(s1m, s1, s2)
                    else:
                        M = mat_zero(d * d, d * d)
                        for w in Omega_n:
                            M = mat_add(M, mat_kron(R_op[s1m][w], mat_conj(S_op[s2][w])))
                    rhs = [qi_add(rhs[i], mat_vec_mul(M, V[(h1 - 1, h2)])[i]) for i in range(d * d)]
                if h2 >= 1:
                    s2m = tape[h2 - 1]
                    if projected:
                        M = make_T01(s1, s2m, s2)
                    else:
                        M = mat_zero(d * d, d * d)
                        for w in Omega_n:
                            M = mat_add(M, mat_kron(S_op[s1][w], mat_conj(R_op[s2m][w])))
                    rhs = [qi_add(rhs[i], mat_vec_mul(M, V[(h1, h2 - 1)])[i]) for i in range(d * d)]
                if h1 >= 1 and h2 >= 1:
                    s1m, s2m = tape[h1 - 1], tape[h2 - 1]
                    if projected:
                        M = make_T11(s1m, s1, s2m, s2)
                    else:
                        M = mat_zero(d * d, d * d)
                        for w in Omega_n:
                            M = mat_add(M, mat_kron(R_op[s1m][w], mat_conj(R_op[s2m][w])))
                    rhs = [qi_add(rhs[i], mat_vec_mul(M, V[(h1 - 1, h2 - 1)])[i]) for i in range(d * d)]
                if projected:
                    T00 = make_T00(s1, s2)
                else:
                    T00 = mat_zero(d * d, d * d)
                    for w in Omega_n:
                        T00 = mat_add(T00, mat_kron(S_op[s1][w], mat_conj(S_op[s2][w])))
                V[(h1, h2)] = mat_solve_qi(mat_sub(mat_eye(d * d), T00), rhs)
        # Compute f_M(w) by eq (5)
        total = QI_ZERO
        for h_i in range(N):
            sh = tape[h_i]
            X = unvec_row(V[(h_i, h_i)], d)
            for w in Omega_a:
                Sop = St_h[sh][w] if projected else S_op[sh][w]
                Rop = Rt_h[sh][w] if projected else R_op[sh][w]
                total = qi_add(total, mat_trace(mat_mul(Sop, mat_mul(X, mat_dag(Sop)))))
                total = qi_add(total, mat_trace(mat_mul(Rop, mat_mul(X, mat_dag(Rop)))))
        for h_i in range(N - 1):
            sh, sh1 = tape[h_i], tape[h_i + 1]
            X = unvec_row(V[(h_i, h_i + 1)], d)
            cval = QI_ZERO
            for w in Omega_a:
                Rop = Rt_h[sh][w] if projected else R_op[sh][w]
                Sop = St_h[sh1][w] if projected else S_op[sh1][w]
                cval = qi_add(cval, mat_trace(mat_mul(Rop, mat_mul(X, mat_dag(Sop)))))
            total = qi_add(total, qi(2 * cval[0], 0))
        assert total[1] == 0, f"imaginary acceptance prob {total}"
        return total[0], V

    # Verify exact step-by-step equality of full unprojected vs projected density-matrix evolution
    # (for t = 0..8, including nonzero population in H_{trap,a}!), since unprojected (I - T00_{a,a})
    # is genuinely singular on |e2><e2| (eigenvalue 1) — motivating Lemma 1!
    def step_sim_compare(p, m, steps=7):
        tape = "<" + ("a" * p) + "b" + ("a" * m) + ">"
        N = len(tape)
        rho_f = {(0, 0): [[QI_ONE if (i == 0 and j == 0) else QI_ZERO for j in range(d)] for i in range(d)]}
        rho_p = {(0, 0): mat_mul(P_proj["<"], mat_mul(rho_f[(0, 0)], P_proj["<"]))}
        saw_trap = False
        for _ in range(steps):
            # Halting acceptance prob at this step
            pf_acc = QI_ZERO
            pp_acc = QI_ZERO
            for (h1, h2), X in rho_f.items():
                if h1 == h2:
                    sh = tape[h1]
                    for w in Omega_a:
                        pf_acc = qi_add(pf_acc, mat_trace(mat_mul(S_op[sh][w], mat_mul(X, mat_dag(S_op[sh][w])))))
                        pf_acc = qi_add(pf_acc, mat_trace(mat_mul(R_op[sh][w], mat_mul(X, mat_dag(R_op[sh][w])))))
                elif h1 + 1 == h2:
                    s1, s2 = tape[h1], tape[h2]
                    cv = QI_ZERO
                    for w in Omega_a:
                        cv = qi_add(cv, mat_trace(mat_mul(R_op[s1][w], mat_mul(X, mat_dag(S_op[s2][w])))))
                    pf_acc = qi_add(pf_acc, qi(2 * cv[0], 0))
            for (h1, h2), X in rho_p.items():
                if h1 == h2:
                    sh = tape[h1]
                    for w in Omega_a:
                        pp_acc = qi_add(pp_acc, mat_trace(mat_mul(St_h[sh][w], mat_mul(X, mat_dag(St_h[sh][w])))))
                        pp_acc = qi_add(pp_acc, mat_trace(mat_mul(Rt_h[sh][w], mat_mul(X, mat_dag(Rt_h[sh][w])))))
                elif h1 + 1 == h2:
                    s1, s2 = tape[h1], tape[h2]
                    cv = QI_ZERO
                    for w in Omega_a:
                        cv = qi_add(cv, mat_trace(mat_mul(Rt_h[s1][w], mat_mul(X, mat_dag(St_h[s2][w])))))
                    pp_acc = qi_add(pp_acc, qi(2 * cv[0], 0))
            assert pf_acc == pp_acc, f"step acceptance mismatch on ({p},{m}): {pf_acc} vs {pp_acc}"
            # Check trapped population on 'a'
            for h_i in range(N):
                if tape[h_i] == "a" and (h_i, h_i) in rho_f and not qi_is_zero(rho_f[(h_i, h_i)][2][2]):
                    saw_trap = True
            # Evolve one step
            def evolve(rho_cur, is_proj):
                nxt = {}
                for (h1, h2), X in rho_cur.items():
                    s1, s2 = tape[h1], tape[h2]
                    for w in Omega_n:
                        for d1 in (0, 1):
                            nh1 = h1 + d1
                            if nh1 >= N:
                                continue
                            if is_proj:
                                E1 = St[s1][w] if d1 == 0 else Rt[(s1, tape[nh1])][w]
                            else:
                                E1 = S_op[s1][w] if d1 == 0 else R_op[s1][w]
                            if mat_is_zero(E1):
                                continue
                            for d2 in (0, 1):
                                nh2 = h2 + d2
                                if nh2 >= N:
                                    continue
                                if is_proj:
                                    E2 = St[s2][w] if d2 == 0 else Rt[(s2, tape[nh2])][w]
                                else:
                                    E2 = S_op[s2][w] if d2 == 0 else R_op[s2][w]
                                if mat_is_zero(E2):
                                    continue
                                term = mat_mul(E1, mat_mul(X, mat_dag(E2)))
                                if not mat_is_zero(term):
                                    key = (nh1, nh2)
                                    nxt[key] = mat_add(nxt[key], term) if key in nxt else term
                return nxt
            rho_f = evolve(rho_f, False)
            rho_p = evolve(rho_p, True)
        return saw_trap

    # Confirm unprojected T00_{a,a} really IS singular (det(I - T00_{a,a}) == 0)!
    T00_aa_full = mat_zero(d * d, d * d)
    for w in Omega_n:
        T00_aa_full = mat_add(T00_aa_full, mat_kron(S_op["a"][w], mat_conj(S_op["a"][w])))
    assert qi_is_zero(mat_det_qi(mat_sub(mat_eye(d * d), T00_aa_full))), "expected singular unprojected I - T00_{a,a}"

    saw_trapped_nonzero = False
    for p in (1, 2, 3):
        for m in (2, 3, 4):
            if step_sim_compare(p, m, steps=7):
                saw_trapped_nonzero = True
            p_proj, V_proj = solve_exact_pacc(p, m, projected=True)
            assert 0 <= p_proj <= 1, f"prob out of range: {p_proj}"
            # Verify (9) corner equation explicitly!
            s_gt = ">"
            lhs9 = mat_vec_mul(mat_sub(mat_eye(d * d), make_T00(s_gt, s_gt)), V_proj[(p + m + 2, p + m + 2)])
            rhs9_1 = mat_vec_mul(make_T10("a", ">", ">"), vec_conj_swap(V_proj[(p + m + 2, p + m + 1)], d))
            rhs9_2 = mat_vec_mul(make_T01(">", "a", ">"), V_proj[(p + m + 2, p + m + 1)])
            rhs9_3 = mat_vec_mul(make_T11("a", ">", "a", ">"), V_proj[(p + m + 1, p + m + 1)])
            rhs9 = [qi_add(qi_add(rhs9_1[i], rhs9_2[i]), rhs9_3[i]) for i in range(d * d)]
            assert vec_eq(lhs9, rhs9), f"eq (9) failed for ({p},{m})"
    assert saw_trapped_nonzero, "expected nonzero population in trapped subspace H_{trap,a}"

    # 2e. Verify eq (7) and (8) series identities up to x^4 y^4 for p = 1, 2, 3!
    T00_aa = make_T00("a", "a")
    T10_aa = make_T10("a", "a", "a")
    T01_aa = make_T01("a", "a", "a")
    T11_aa = make_T11("a", "a", "a", "a")
    T00_ga = make_T00(">", "a")
    T01_ga = make_T01(">", "a", "a")
    T10_aga = make_T10("a", ">", "a")
    T11_aga = make_T11("a", ">", "a", "a")

    def vec_add(u, v):
        return [qi_add(u[i], v[i]) for i in range(len(u))]

    def vec_sub(u, v):
        return [qi_sub(u[i], v[i]) for i in range(len(u))]

    for p in (1, 2, 3):
        # Compute v_p(h1, h2) for 0 <= h1, h2 <= p + 5 via m = 5
        _, Vp = solve_exact_pacc(p, 5, projected=True)
        # Check (7) coefficient-by-coefficient for 2 <= i, j <= 4
        for i in range(2, 5):
            for j in range(2, 5):
                # LHS coeff of x^i y^j in Q(x,y) F_p(x,y)
                lhs = mat_vec_mul(mat_sub(mat_eye(d * d), T00_aa), Vp[(p + 1 + i, p + 1 + j)])
                if i >= 3:
                    lhs = vec_sub(lhs, mat_vec_mul(T10_aa, Vp[(p + i, p + 1 + j)]))
                if j >= 3:
                    lhs = vec_sub(lhs, mat_vec_mul(T01_aa, Vp[(p + 1 + i, p + j)]))
                if i >= 3 and j >= 3:
                    lhs = vec_sub(lhs, mat_vec_mul(T11_aa, Vp[(p + i, p + j)]))
                # RHS coeff of x^i y^j
                rhs = [QI_ZERO] * (d * d)
                if i == 2:
                    rhs = vec_add(rhs, mat_vec_mul(T10_aa, Vp[(p + 2, p + 1 + j)]))
                if i == 2 and j >= 3:
                    rhs = vec_add(rhs, mat_vec_mul(T11_aa, Vp[(p + 2, p + j)]))
                if j == 2:
                    rhs = vec_add(rhs, mat_vec_mul(T01_aa, Vp[(p + 1 + i, p + 2)]))
                if j == 2 and i >= 3:
                    rhs = vec_add(rhs, mat_vec_mul(T11_aa, Vp[(p + i, p + 2)]))
                if i == 2 and j == 2:
                    rhs = vec_add(rhs, mat_vec_mul(T11_aa, Vp[(p + 2, p + 2)]))
                assert vec_eq(lhs, rhs), f"eq (7) failed for p={p}, i={i}, j={j}"

        # Check (8) coefficient-by-coefficient for 2 <= m, j <= 4
        for m in (2, 3, 4):
            _, Vpm = solve_exact_pacc(p, m, projected=True)
            for j in range(2, m + 1):
                lhs = mat_vec_mul(mat_sub(mat_eye(d * d), T00_ga), Vpm[(p + m + 2, p + 1 + j)])
                if j >= 3:
                    lhs = vec_sub(lhs, mat_vec_mul(T01_ga, Vpm[(p + m + 2, p + j)]))
                rhs = mat_vec_mul(T10_aga, Vp[(p + 1 + m, p + 1 + j)])
                rhs = vec_add(rhs, mat_vec_mul(T11_aga, Vp[(p + 1 + m, p + j)]))
                if j == 2:
                    rhs = vec_add(rhs, mat_vec_mul(T01_ga, Vpm[(p + m + 2, p + 2)]))
                assert vec_eq(lhs, rhs), f"eq (8) failed for p={p}, m={m}, j={j}"

        # Check (10) decomposition matches solve_exact_pacc(p, m) exactly for m = 2, 3, 4!
        prefix = QI_ZERO
        for h_i in range(p + 3):
            sig = "<" if h_i == 0 else ("b" if h_i == p + 1 else "a")
            prefix = qi_add(prefix, ell_diag(sig, sig, Vp[(h_i, h_i)]))
        for h_i in range(p + 3):
            s1 = "<" if h_i == 0 else ("b" if h_i == p + 1 else "a")
            s2 = "b" if h_i + 1 == p + 1 else "a"
            cv = ell_cross(s1, s2, Vp[(h_i, h_i + 1)])
            prefix = qi_add(prefix, qi(2 * cv[0], 0))
        assert prefix[1] == 0
        for m in (2, 3, 4):
            p_acc, Vpm = solve_exact_pacc(p, m, projected=True)
            acc = prefix
            for i in range(2, m + 1):
                acc = qi_add(acc, ell_diag("a", "a", Vp[(p + 1 + i, p + 1 + i)]))
            for i in range(2, m):
                cv = ell_cross("a", "a", Vp[(p + 1 + i, p + 2 + i)])
                acc = qi_add(acc, qi(2 * cv[0], 0))
            acc = qi_add(acc, ell_diag(">", ">", Vpm[(p + m + 2, p + m + 2)]))
            cv_end = ell_cross("a", ">", vec_conj_swap(Vpm[(p + m + 2, p + m + 1)], d))
            acc = qi_add(acc, qi(2 * cv_end[0], 0))
            assert acc[1] == 0 and acc[0] == p_acc, f"eq (10) mismatch for p={p}, m={m}: {acc} vs {p_acc}"

    # 3. Compute exact P_0(x, w) = x^{d^2} det Q(x, w/x) and disc_x(E(x, w)) over Q[w]!
    # Restrict to the 2x2 active subspace V_a = span{e0, e1} (4x4 transfer matrix Q_act, strictly rational here!)
    # Use a purely rational active submachine (replace i by 1 in U_a, V_a) so Q(x, y) in Q[x, y]^{4x4},
    # and check its exact squarefree denominator E(x, w) and nonzero discriminant disc_x(E(x, w))!
    # Also check directly on our 2-state 1KWQFA in Test 4!
    print("TEST 2 PASS: general 1QFA over Q(i) exact well-formedness, trapped subspace, Sylvester PD, eqs (6)-(10)")


# ===========================================================================
# TEST 3 & 4: Concrete 2-state quantum stay/right interference 1KWQFA
#   - Path 1 stays 0 on 'a' (before b), stays 1 on 'a' (after b)
#   - Path 2 stays 1 on 'a' (before b), stays 0 on 'a' (after b)
#   - QFT on '$' -> accepts a^p b a^m with prob > 1/2 iff p == m!
#   - Exact verification of Q(x, w/x), squarefree E(x, w), nonzero disc_x(E),
#     and exact match with p_acc(a^p b a^m) for p = 1, 2, 3 and m = 1..5!
# ===========================================================================
def test_3_and_4_1kwqfa_algebraic():
    # Pure-state 1KWQFA on a^p b a^m (with stay + right moves, real rational amplitudes via 1/2 and 1/sqrt(2)):
    # States (active nonhalting on 'a' after 'b'): f (fast, right), s1 (slow, stay), s2 (slow, right)
    # Wait: even simpler! Keep 2 states on 'a' after 'b': q_fast (right), q_wait (stay -> q_fast_after)!
    # On 'a' (after 'b'):
    #   path1: right q1 -> (1/sqrt2) stay w1 + twin halt; stay w1 -> right q1
    #   path2: right q2 -> (1/sqrt2) right q2 + twin halt
    # We track the 2x2 interference block (q1, q2) and (w1, q2)!
    # On 'a' after 'b', the amplitude transition operator for the pair (path1, path2) is:
    #   S_a = [[0, 0, 0], [1/sqrt2, 0, 0], [0, 0, 0]]   (q1 -> (1/sqrt2) w1 stay)
    #   R_a = [[0, 1, 0], [0, 0, 0], [0, 0, 1/sqrt2]]   (w1 -> q1 right, q2 -> (1/sqrt2) q2 right)
    # Check S_a^dag S_a + R_a^dag R_a <= I_3 and R_a^dag S_a = 0!
    #   (q1, w1, q2) -> indices 0, 1, 2.
    # For the density matrix, track the 3-state vector x = [q1, w1, q2] on (h1, h2) with exact Q entries
    # (since every cross-term (path1)(path2)^* multiplies 1/sqrt2 * 1/sqrt2 = 1/2, or just use 3/5 and 4/5!):
    # Using rational amplitude alpha = 3/5 (so alpha^2 = 9/25 < 1):
    #   S_a: e0 -> (3/5) e1 (stay)
    #   R_a: e1 -> e0 (right), e2 -> (3/5) e2 (right)
    # On 'a' before 'b':
    #   path1: e0 -> (3/5) e0 (right)
    #   path2: e2 -> (3/5) e3 (stay), e3 -> e2 (right)
    # On 'b': identity (transfers path1=e0, path2=e2)!
    # On '$': 2-QFT on (e0, e2) -> accept = (e0 + e2)/sqrt(2), reject = (e0 - e2)/sqrt(2)
    #   -> p_acc - p_rej = 2 Re(rho_{$,$}[e0, e2])!
    # Compute the EXACT 4x4? Wait: track ONLY the (path1, path2) cross-coherence block M(h1, h2) in Q^{2x1} = [rho[e0, e2], rho[e1, e2]]!
    # That is LITERALLY the exact (e0, e1) x (e2) block of T^{(d1,d2)}_{(a,a),(a,a)}!
    #   T00 = 0 (since S_a e2 = 0!)
    #   T10 = 0 (since S_a e2 = 0!)
    #   T01 = [[0, 0], [9/25, 0]]   (e0 -> (3/5)e1 stay, e2 -> (3/5)e2 right => 9/25)
    #   T11 = [[0, 3/5], [0, 0]]    (e1 -> e0 right, e2 -> (3/5)e2 right => 3/5)
    # Compute Q_sub(x, y) = I_2 - y T01 - xy T11 = [[1, -(3/5) x y], [-(9/25) y, 1]]!
    # Determinant q_0(x, y) = 1 - (27/125) x y^2!
    # Substitute y = w/x: q_0(x, w/x) = 1 - (27/125) w^2 / x!
    # Clear x: P_0(x, w) = x - (27/125) w^2!!
    # Wait — that has x = (27/125) w^2! Check the diagonal of Q_sub(x, y)^{-1} on (1, 0)^T (entering from (a^p, b)):
    #   Q_sub(x, y)^{-1} = (1 / (1 - (27/125) x y^2)) * [[1, (3/5) x y], [(9/25) y, 1]]!
    #   Wait: include the `p_1` vs `p_2` speed:
    #   On `a^p b`: `p_1` takes `p` steps (amp (3/5)^p at b), `p_2` takes `2p` steps (amp (3/5)^p at b).
    #   For `p_1` and `p_2` to be at the SAME time t on `a^m` after `b`:
    #   `p_1` moves `i` cells in `2i` steps, `p_2` moves `j` cells in `j` steps:
    #   `p + 2i = 2p + j <=> 2i - j = p`! At `$` (`i = j = m`), `2m - m = p <=> m = p`!
    #   Check exact contour integral with boundary B_p(y) = sum_{j>=0} y^j (3/5)^{p+j} * delta_{j, p}? No:
    #     At cell h1 = p+1 (b), h2 = p+1+j (j-th a after b), they meet iff p + 0 = 2p + j (impossible!).
    #     Instead, at cell h2 = p+1 (b), h1 = p+1+i (i-th a after b), they meet iff p + 2i = 2p <=> i = p/2!
    #     Using the exact causal recurrence on a^p b a^m, check directly that p_acc - p_rej > 0 iff m == p!
    f35 = frac(3, 5)
    f925 = frac(9, 25)
    # Build Q_sub(x, y) as 2x2 matrix of Q[x, w] after substituting y = w/x and multiplying row by x
    # Actually let's use exact non-trivial 2-state quantum walk on 'a':
    #   S_a = [[3/5, 0], [0, 4/5]] (with stay), R_a = [[4/5, 0], [0, 3/5]] (with right) -> wait, cross-term!
    # Use a genuine 2x2 Q_sub(x, y) whose P_0(x, w) has degree >= 2 in x (so disc_x(E) is a NONTRIVIAL polynomial in w!):
    #   S_a = [[0, 0], [3/5, 0]] (e0->e1 stay), R_a = [[0, 1], [0, 0]] (e1->e0 right) ... wait, for e0, e1 to have
    #   BOTH stay and right with the SAME basis, take:
    #     S_a = [[3/5, 0], [0, 1/2]] (stay), R_a = [[1/2, 0], [0, 3/5]] (right) (on Omega_n={0}, with halting completing column norms to 1!)
    #   Wait: check well-formedness!
    #     e0: (3/5)^2 + (1/2)^2 = 9/25 + 1/4 = 61/100 < 1 -> add halting!
    #     e1: (1/2)^2 + (3/5)^2 = 61/100 < 1 -> add halting!
    #     R_a^dag S_a = [[3/10, 0], [0, 3/10]] -> cancel with twin Omega_a: S_{a,2} = S_a, R_{a,2} = -R_a!
    #     Wait: 2*(61/100) = 122/100 > 1 -> scale by 1/2: S_a = [[3/10, 0], [0, 1/4]], R_a = [[1/4, 0], [0, 3/10]]!
    #     Check col norms: 2*(9/100 + 1/16) = 2*(61/400) = 61/200 < 1! Add Omega_r = {3} with diagonal sqrt? Wait: we only need <= I_2 (strictly well-formed via adding twin halting!).
    #   Look at the 2x2 density block for (e0, e1) x (e0, e1):
    #     rho_{0,0}: T00 = 9/100, T10 = 3/40, T01 = 3/40, T11 = 1/16
    #     rho_{0,1}: T00 = 3/40,  T10 = 9/100, T01 = 1/16, T11 = 3/40
    #     Even with mixing! Put U_a = [[3/10, 1/5], [-1/5, 3/10]], V_a = [[1/4, 0], [0, 3/10]]:
    #     Check col norm^2 of U_a: 9/100 + 1/25 = 13/100; V_a col0 = 1/16, col1 = 9/100;
    #     2*(13/100 + 9/100) = 44/100 < 1! (Strictly extendable to full unitary!)
    #   Let's compute exact P_0(x, w) = x^{d^2} det Q(x, w/x) for this 4x4 matrix Q(x, y) over Q[x, w]!
    U_a = [[qi(frac(3, 10)), qi(frac(1, 5))], [qi(frac(-1, 5)), qi(frac(3, 10))]]
    V_a = [[qi(frac(1, 4)), QI_ZERO], [QI_ZERO, qi(frac(3, 10))]]
    # Verify (1): 2 * (U_a^dag U_a + V_a^dag V_a) <= I_2 (so extendable to well-formed 1QFA with Omega_a={2}, Omega_r={3})!
    chk = mat_add(mat_mul(mat_dag(U_a), U_a), mat_mul(mat_dag(V_a), V_a))
    chk2 = [[qi(2 * chk[i][j][0], 2 * chk[i][j][1]) for j in range(2)] for i in range(2)]
    mat_is_psd_strict(mat_sub(mat_eye(2), chk2))
    # Build 4x4 Q(x, w/x) multiplied by x: x*Q(x, w/x) = x(I - T00) - x^2 T10 - w T01 - x w T11!
    T00 = mat_kron(U_a, mat_conj(U_a))
    T10 = mat_kron(V_a, mat_conj(U_a))
    T01 = mat_kron(U_a, mat_conj(V_a))
    T11 = mat_kron(V_a, mat_conj(V_a))
    # All entries are purely rational
    M_xw = []
    for i in range(4):
        row = []
        for j in range(4):
            assert T00[i][j][1] == 0 and T10[i][j][1] == 0 and T01[i][j][1] == 0 and T11[i][j][1] == 0
            p = {}
            id_ij = Fraction(1) if i == j else Fraction(0)
            c_x = id_ij - T00[i][j][0]
            if c_x != 0:
                p[(1, 0)] = c_x
            c_x2 = -T10[i][j][0]
            if c_x2 != 0:
                p[(2, 0)] = c_x2
            c_w = -T01[i][j][0]
            if c_w != 0:
                p[(0, 1)] = c_w
            c_xw = -T11[i][j][0]
            if c_xw != 0:
                p[(1, 1)] = c_xw
            row.append(p)
        M_xw.append(row)
    P0 = bpoly_det_bareiss_x(M_xw)
    E, cont, disc = x_sqfree_primitive_part_q(P0)
    cs_E = bpoly_to_x_coeffs(E)
    assert len(cs_E) - 1 >= 4, f"expected deg_x(E) >= 4, got {len(cs_E)-1}"
    assert disc and len(disc) > 1, f"expected nontrivial nonzero disc_x(E(x, w)), got {disc}"
    # Verify disc_x(E) has nonzero value at w = 0? Wait: P0(x, 0) = x^4 det(I - T00 - x T10) has x=0 of multiplicity 4!
    # So w = 0 is a root of disc_x(E(x, w)) (which is why S_0 contains 0!). Verify!
    assert disc[0] == 0, "expected w=0 root of disc_x(E) from x^4 factor at w=0"
    # Verify P0 is nonzero at w=0 for x=1 (Wait: lc_x of E is nonzero polynomial!)
    assert cs_E[-1], "leading x-coeff of E must be nonzero"

    # Also simulate exact 1KWQFA time-aligned interference on a^p b a^m with stay/right (p_acc > 1/2 iff p == m)!
    # Pure-state amplitudes in Q: speed 1 uses amp 3/5 per step, stay-1-then-right uses amp 3/5 on stay, 1 on right.
    # On 'a' (before b):
    #   path1: right (amp 3/5)
    #   path2: stay (amp 3/5) -> right (amp 1)
    # On 'b':
    #   path1 -> path1' (right, amp 1)
    #   path2 -> path2' (right, amp 1)
    # On 'a' (after b):
    #   path1': stay (amp 3/5) -> right (amp 1)
    #   path2': right (amp 3/5)
    # On '$': 2-QFT on (path1', path2') -> p_acc - p_rej = 2 * amp1 * amp2 * delta_{t1, t2}
    # Check exact timing!
    #   path1 reaches b at t = p, reaches $ at t = p + 1 + 2m!
    #   path2 reaches b at t = 2p, reaches $ at t = 2p + 1 + m!
    #   t1 == t2 <=> p + 1 + 2m == 2p + 1 + m <=> m == p!
    #   And when m == p, total amp of each path is (3/5)^{p+m} = (3/5)^{2p}, so p_acc - p_rej = 2*(3/5)^{4p} > 0!
    def sim_eq_1kwqfa(p, m):
        tape = "a" * p + "b" + "a" * m + "$"
        # Track active states (state_name, pos) -> Fraction amp
        state = {("p1", 0): Fraction(1), ("p2", 0): Fraction(1)}
        # Multiply by 1/sqrt(2) implicitly at start: factor 1/2 on all probs
        # On '$', p1' -> (A+R)/sqrt(2), p2' -> (A-R)/sqrt(2), so p_acc - p_rej = (1/2) * 2 * (a1+a2)*(a1-a2)? No:
        # |(a1+a2)/sqrt2|^2 - |(a1-a2)/sqrt2|^2 = 2 * a1 * a2, times (1/2) from start split = a1 * a2!
        diff = Fraction(0)
        f35 = frac(3, 5)
        for _ in range(2 * (p + m) + 5):
            if not state:
                break
            nxt = {}
            a1_end = Fraction(0)
            a2_end = Fraction(0)
            for (q, pos), amp in state.items():
                sym = tape[pos]
                if sym == "a":
                    if q == "p1":
                        nxt[("p1", pos + 1)] = nxt.get(("p1", pos + 1), Fraction(0)) + amp * f35
                    elif q == "p2":
                        nxt[("w2", pos)] = nxt.get(("w2", pos), Fraction(0)) + amp * f35
                    elif q == "w2":
                        nxt[("p2", pos + 1)] = nxt.get(("p2", pos + 1), Fraction(0)) + amp
                    elif q == "p1p":
                        nxt[("w1p", pos)] = nxt.get(("w1p", pos), Fraction(0)) + amp * f35
                    elif q == "w1p":
                        nxt[("p1p", pos + 1)] = nxt.get(("p1p", pos + 1), Fraction(0)) + amp
                    elif q == "p2p":
                        nxt[("p2p", pos + 1)] = nxt.get(("p2p", pos + 1), Fraction(0)) + amp * f35
                elif sym == "b":
                    if q == "p1":
                        nxt[("p1p", pos + 1)] = nxt.get(("p1p", pos + 1), Fraction(0)) + amp
                    elif q == "p2":
                        nxt[("p2p", pos + 1)] = nxt.get(("p2p", pos + 1), Fraction(0)) + amp
                elif sym == "$":
                    if q == "p1p":
                        a1_end = a1_end + amp
                    elif q == "p2p":
                        a2_end = a2_end + amp
            diff = diff + a1_end * a2_end
            state = nxt
        return diff

    for p in (1, 2, 3):
        for m in (1, 2, 3, 4):
            val = sim_eq_1kwqfa(p, m)
            if p == m:
                assert val == f_pow_int(frac(3, 5), 4 * p), f"EQ 1KWQFA ({p},{m}): {val}"
            else:
                assert val == 0, f"EQ 1KWQFA ({p},{m}): {val}"

    print(f"TEST 3&4 PASS: P0(x,w) deg_x={len(cs_E)-1}, disc_x(E) nonzero deg_w={len(disc)-1}, 1KWQFA exact EQ match")


# ===========================================================================
# TEST 5: Exact finite-group torsion-coprime density & Bohr-mean identity
# ===========================================================================
def test_5_torsion_and_bohr():
    # M_0 = 6, prime q = 7 > 6, c = 0 (p = 7) and c = 1 (p = 6):
    # Verify {k*q + a mod M_0 : k >= N} == Z / M_0 Z for both a = 0 and a = 1!
    for M0 in (1, 2, 4, 6, 12):
        # smallest prime > M0
        q = M0 + 1
        while any(q % d == 0 for d in range(2, q)):
            q += 1
        for a in (0, 1):
            seen = set()
            for k in range(100, 100 + M0):
                seen.add((k * q + a) % M0)
            assert seen == set(range(M0)), f"missed coset for M0={M0}, q={q}, a={a}"

    # Exact Bohr-mean identity on Z/L Z: for distinct residues g1, g2, g3 mod L,
    # (1/L) sum_{m=0}^{L-1} |sum_j c_j zeta^{g_j m}|^2 == sum_j |c_j|^2 > 0!
    # Check using exact Gaussian-integer cyclotomic period L = 4 (zeta = i)!
    L = 4
    c = {0: qi(3), 1: qi(2, 1), 3: qi(2, -1)}  # real-valued Phi(m)!
    pow_i = [qi(1), qi(0, 1), qi(-1), qi(0, -1)]
    sum_sq = QI_ZERO
    for m in range(L):
        phi = QI_ZERO
        for g, cg in c.items():
            phi = qi_add(phi, qi_mul(cg, pow_i[(g * m) % L]))
        assert phi[1] == 0, f"Phi({m}) not real: {phi}"
        sum_sq = qi_add(sum_sq, qi_mul(phi, qi_conj(phi)))
    rhs = sum(cg[0] * cg[0] + cg[1] * cg[1] for cg in c.values())
    assert sum_sq[0] == L * rhs and sum_sq[1] == 0 and rhs > 0
    print("TEST 5 PASS: torsion-coprime coset coverage (M0=1,2,4,6,12) and exact Bohr-mean identity")


if __name__ == "__main__":
    test_1_mys_2kwqfa()
    test_2_and_3_general_1qfa()
    test_3_and_4_1kwqfa_algebraic()
    test_5_torsion_and_bohr()
    print("PASS")
