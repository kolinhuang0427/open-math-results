"""Pure-stdlib exact rational/Gaussian-rational verifier for
targets/stahlke-1405.5254-nc-lovasz/PROOF.md (arXiv:1405.5254v2 L3147-3159).
Zero IEEE-754 floating point.
"""

from fractions import Fraction
import random


def mat_mul(A, B):
    n = len(A)
    return [
        [sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def mat_T(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def mat_conj_T(A):
    n = len(A)
    return [[A[j][i].conjugate() if isinstance(A[j][i], complex) else A[j][i] for j in range(n)] for i in range(n)]


def mat_trace(A):
    return sum(A[i][i] for i in range(len(A)))


def mat_I(n, one=Fraction(1)):
    zero = one - one
    return [[one if i == j else zero for j in range(n)] for i in range(n)]


def mat_zero(n, zero=Fraction(0)):
    return [[zero for _ in range(n)] for _ in range(n)]


def mat_add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def mat_sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def mat_scale(c, A):
    n = len(A)
    return [[c * A[i][j] for j in range(n)] for i in range(n)]


def rank_fraction(rows):
    """Exact rank over Q via Gaussian elimination."""
    if not rows:
        return 0
    M = [[Fraction(x) for x in r] for r in rows]
    nrows = len(M)
    ncols = len(M[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = Fraction(1, 1) / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(r + 1, nrows):
            f = M[i][c]
            if f != 0:
                M[i] = [M[i][j] - f * M[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def det_fraction(A):
    n = len(A)
    M = [[Fraction(x) for x in row] for row in A]
    sgn = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            sgn = -sgn
        pv = M[c][c]
        sgn *= pv
        for i in range(c + 1, n):
            f = M[i][c] / pv
            for j in range(c, n):
                M[i][j] -= f * M[c][j]
    return sgn


class Qi:
    """Exact Gaussian rational a + b*i with a, b in Fraction."""

    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, other):
        return Qi(self.re + other.re, self.im + other.im)

    def __sub__(self, other):
        return Qi(self.re - other.re, self.im - other.im)

    def __mul__(self, other):
        return Qi(self.re * other.re - self.im * other.im, self.re * other.im + self.im * other.re)

    def __truediv__(self, other):
        denom = other.re * other.re + other.im * other.im
        return Qi((self.re * other.re + self.im * other.im) / denom, (self.im * other.re - self.re * other.im) / denom)

    def __eq__(self, other):
        return self.re == other.re and self.im == other.im

    def __bool__(self):
        return bool(self.re or self.im)


def rank_qi(rows):
    M = [list(r) for r in rows]
    nrows = len(M)
    ncols = len(M[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if M[i][c]:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(r + 1, nrows):
            f = M[i][c]
            if f:
                M[i] = [M[i][j] - f * M[r][j] for j in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def basis_so(n):
    out = []
    for a in range(n):
        for b in range(a + 1, n):
            M = mat_zero(n, Fraction(0))
            M[a][b] = Fraction(1)
            M[b][a] = Fraction(-1)
            out.append(M)
    return out


def is_in_so(M):
    return mat_add(M, mat_T(M)) == mat_zero(len(M), Fraction(0))


def check_dim(n, rng):
    L = basis_so(n)
    assert len(L) == n * (n - 1) // 2
    I = mat_I(n)

    # 1. Trace-free, skew-symmetric, dagger-closed (L_ab^† = -L_ab in S_n)
    for M in L:
        assert is_in_so(M)
        assert mat_trace(M) == 0
        assert is_in_so(mat_T(M))

    # 2. Generators of finite subgroup of SO(n) preserve S_n and have commutant C*I_n
    so_gens = []
    for a in range(n):
        for c in range(a + 1, n):
            D = mat_I(n)
            D[a][a] = Fraction(-1)
            D[c][c] = Fraction(-1)
            so_gens.append(D)
    Pprime = mat_zero(n, Fraction(0))
    for k in range(n - 1):
        Pprime[k + 1][k] = Fraction(1)
    Pprime[0][n - 1] = Fraction((-1) ** (n - 1))
    so_gens.append(Pprime)

    for R in so_gens:
        assert mat_mul(R, mat_T(R)) == I
        assert det_fraction(R) == 1
        for M in L:
            assert is_in_so(mat_mul(mat_mul(R, M), mat_T(R)))

    # Verify commutant equation: R * rho * R^T - rho = 0 has rank n^2 - 1
    eqs = []
    for R in so_gens:
        RT = mat_T(R)
        for i in range(n):
            for j in range(n):
                row = [Fraction(0)] * (n * n)
                for p in range(n):
                    for q in range(n):
                        row[p * n + q] += R[i][p] * RT[q][j]
                row[i * n + j] -= Fraction(1)
                if any(row):
                    eqs.append(row)
    assert rank_fraction(eqs) == n * n - 1

    # 3a. S_n^2 = M_n(C) (rank n^2 over Q), and dim(C*I + S_n) < n^2
    prod_rows = []
    for A in L:
        for B in L:
            P = mat_mul(A, B)
            prod_rows.append([P[i][j] for i in range(n) for j in range(n)])
    assert rank_fraction(prod_rows) == n * n
    assert 1 + len(L) < n * n

    # 3b/c. Exact identity Phi_S(X) = Tr(X) I_n - X^T on all matrix units E_{ij}
    def phi(X):
        acc = mat_zero(n, Fraction(0))
        for M in L:
            acc = mat_add(acc, mat_mul(mat_mul(M, X), mat_T(M)))
        return acc

    def A_mrv(X):
        return mat_scale(Fraction(n, 2), mat_sub(mat_scale(mat_trace(X), I), mat_T(X)))

    units = {}
    for i in range(n):
        for j in range(n):
            E = mat_zero(n, Fraction(0))
            E[i][j] = Fraction(1)
            units[(i, j)] = E
            expected = mat_sub(mat_scale(mat_trace(E), I), mat_T(E))
            assert phi(E) == expected
            expected2 = mat_add(mat_scale(Fraction(n - 2) * mat_trace(E), I), E)
            assert phi(phi(E)) == expected2

    # 3d. Exact MRV Schur idempotence A_n • A_n == A_n, irreflexivity A_n • id == 0, regularity A_n(I) == n(n-1)/2 I
    for a in range(n):
        for d in range(n):
            s_aa = mat_zero(n, Fraction(0))
            s_ai = mat_zero(n, Fraction(0))
            for b in range(n):
                s_aa = mat_add(s_aa, mat_mul(A_mrv(units[(a, b)]), A_mrv(units[(b, d)])))
                s_ai = mat_add(s_ai, mat_mul(A_mrv(units[(a, b)]), units[(b, d)]))
            assert mat_scale(Fraction(1, n), s_aa) == A_mrv(units[(a, d)])
            assert mat_scale(Fraction(1, n), s_ai) == mat_zero(n, Fraction(0))
    assert A_mrv(I) == mat_scale(Fraction(n * (n - 1), 2), I)

    # Coordinate projection connectedness check: Tr((I - P) Phi(P)) >= n - 2 >= 1
    for mask in range(1, (1 << n) - 1):
        P = mat_zero(n, Fraction(0))
        for i in range(n):
            if (mask >> i) & 1:
                P[i][i] = Fraction(1)
        val = mat_trace(mat_mul(mat_sub(I, P), phi(P)))
        assert val >= n - 2 >= 1

    # 4. Verify all basis elements have rank 2, and 200 random nonzero matrices in so(n, Q[i]) have even rank >= 2
    for M in L:
        assert rank_fraction(M) == 2
    for _ in range(200):
        M = [[Qi(0) for _ in range(n)] for _ in range(n)]
        nonzero = False
        for a in range(n):
            for b in range(a + 1, n):
                re = rng.randint(-3, 3)
                im = rng.randint(-3, 3)
                if re or im:
                    nonzero = True
                M[a][b] = Qi(re, im)
                M[b][a] = Qi(-re, -im)
        if not nonzero:
            continue
        rk = rank_qi(M)
        assert rk >= 2 and rk % 2 == 0
    print(f"OK [n={n}]: dim S={len(L)}, commutant=C*I, S^2=M_{n}, diam=2, Phi=Tr(I)-T, A_n idemp/irrefl/reg, all 200 random Q[i] matrices even rank >= 2.")


def main():
    rng = random.Random(14055254)
    for n in (3, 4, 5, 6):
        check_dim(n, rng)
    print("PASS")


if __name__ == "__main__":
    main()
