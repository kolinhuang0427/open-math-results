"""Independent exact Q[i] verifier for targets/stahlke-1405.5254-nc-lovasz.

Written from scratch directly from arXiv:1405.5254v2 (opspc_hom.tex) and PROOF.md,
WITHOUT reading verify.py. Zero floating point (int / Fraction only).
"""

from fractions import Fraction
import random


def qi_add(a, b): return (a[0] + b[0], a[1] + b[1])
def qi_sub(a, b): return (a[0] - b[0], a[1] - b[1])
def qi_mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def qi_conj(a): return (a[0], -a[1])
def qi_div(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    assert d != 0
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)

ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))


def mat_mul(A, B):
    n = len(A)
    out = [[ZERO] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik == ZERO:
                continue
            for j in range(n):
                b = B[k][j]
                if b != ZERO:
                    out[i][j] = qi_add(out[i][j], qi_mul(aik, b))
    return out


def mat_add(A, B):
    n = len(A)
    return [[qi_add(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def mat_sub(A, B):
    n = len(A)
    return [[qi_sub(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def mat_scale(c, A):
    n = len(A)
    return [[qi_mul(c, A[i][j]) for j in range(n)] for i in range(n)]


def mat_T(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def mat_dag(A):
    n = len(A)
    return [[qi_conj(A[j][i]) for j in range(n)] for i in range(n)]


def mat_tr(A):
    s = ZERO
    for i in range(len(A)):
        s = qi_add(s, A[i][i])
    return s


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mat_det_q(A):
    """Exact determinant over Q (for integer/Fraction matrices)."""
    n = len(A)
    M = [[A[i][j][0] for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = -det
        pv = M[i][i]
        det *= pv
        for r in range(i + 1, n):
            if M[r][i] != 0:
                f = M[r][i] / pv
                for c in range(i, n):
                    M[r][c] -= f * M[i][c]
    return det


def rank_qi(rows):
    """Exact rank of list of Q[i] vectors."""
    M = [list(r) for r in rows]
    m = len(M)
    k = len(M[0])
    rk = 0
    for c in range(k):
        piv = next((i for i in range(rk, m) if M[i][c] != ZERO), -1)
        if piv == -1:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for j in range(c, k):
            M[rk][j] = qi_div(M[rk][j], pv)
        for i in range(m):
            if i != rk and M[i][c] != ZERO:
                f = M[i][c]
                for j in range(c, k):
                    M[i][j] = qi_sub(M[i][j], qi_mul(f, M[rk][j]))
        rk += 1
    return rk


def check_n(n):
    I_n = eye(n)
    basis = []
    for a in range(n):
        for b in range(a + 1, n):
            L = [[ZERO] * n for _ in range(n)]
            L[a][b] = ONE
            L[b][a] = (Fraction(-1), Fraction(0))
            assert mat_T(L) == mat_scale((Fraction(-1), Fraction(0)), L)
            assert mat_dag(L) == mat_scale((Fraction(-1), Fraction(0)), L)
            assert mat_tr(L) == ZERO
            basis.append(L)
    assert len(basis) == n * (n - 1) // 2

    # 2. SO(n) generators D_{a,c} and P'
    gens = []
    for a in range(n):
        for c in range(a + 1, n):
            D = eye(n)
            D[a][a] = (Fraction(-1), Fraction(0))
            D[c][c] = (Fraction(-1), Fraction(0))
            gens.append(D)
    P = [[ZERO] * n for _ in range(n)]
    for k in range(n - 1):
        P[k + 1][k] = ONE
    P[0][n - 1] = (Fraction((-1) ** (n - 1)), Fraction(0))
    gens.append(P)
    for R in gens:
        assert mat_mul(R, mat_T(R)) == I_n
        assert mat_det_q(R) == 1
        for L in basis:
            C = mat_mul(mat_mul(R, L), mat_T(R))
            assert mat_T(C) == mat_scale((Fraction(-1), Fraction(0)), C)

    # Exact commutant dimension == 1 over Q[i]: solve R rho R^T - rho == 0 for all R in gens
    eqs = []
    for R in gens:
        RT = mat_T(R)
        for i in range(n):
            for j in range(n):
                row = [ZERO] * (n * n)
                for p in range(n):
                    for q in range(n):
                        row[p * n + q] = qi_add(row[p * n + q], qi_mul(R[i][p], RT[q][j]))
                row[i * n + j] = qi_sub(row[i * n + j], ONE)
                if any(x != ZERO for x in row):
                    eqs.append(row)
    assert n * n - rank_qi(eqs) == 1

    # 3(a). S_n^2 == M_n(C) (rank n^2) and dim(C I_n + S_n) < n^2
    prods = [[x for r in mat_mul(A, B) for x in r] for A in basis for B in basis]
    assert rank_qi(prods) == n * n
    assert 1 + len(basis) < n * n

    # 3(b),(c),(d). Phi_{S_n}(X) = tr(X)I_n - X^T, Phi^2(X) = (n-2)tr(X)I_n + X, A_n Schur-idempotent/irrefl/regular
    def Phi(X):
        out = [[ZERO] * n for _ in range(n)]
        for L in basis:
            out = mat_add(out, mat_mul(mat_mul(L, X), mat_dag(L)))
        return out

    def An(X):
        return mat_scale((Fraction(n, 2), Fraction(0)), mat_sub(mat_scale(mat_tr(X), I_n), mat_T(X)))

    def E(a, b):
        M = [[ZERO] * n for _ in range(n)]
        M[a][b] = ONE
        return M

    rng = random.Random(500 + n)
    for _ in range(5):
        X = [[(Fraction(rng.randint(-3, 3)), Fraction(rng.randint(-3, 3))) for _ in range(n)] for _ in range(n)]
        rhs = mat_sub(mat_scale(mat_tr(X), I_n), mat_T(X))
        assert Phi(X) == rhs
        rhs2 = mat_add(mat_scale(qi_mul((Fraction(n - 2), Fraction(0)), mat_tr(X)), I_n), X)
        assert Phi(rhs) == rhs2
        # KMS symmetry on random X, Y
        Y = [[(Fraction(rng.randint(-3, 3)), Fraction(rng.randint(-3, 3))) for _ in range(n)] for _ in range(n)]
        assert mat_tr(mat_mul(mat_dag(Y), An(X))) == mat_tr(mat_mul(mat_dag(An(Y)), X))
        # Real (*-preserving)
        assert An(mat_dag(X)) == mat_dag(An(X))

    # Check A_n regular, Schur-idempotent, irreflexive on all matrix units E_{a,d}
    assert An(I_n) == mat_scale((Fraction(n * (n - 1), 2), Fraction(0)), I_n)
    inv_n = (Fraction(1, n), Fraction(0))
    for a in range(n):
        for d in range(n):
            schur = [[ZERO] * n for _ in range(n)]
            irref = [[ZERO] * n for _ in range(n)]
            for b in range(n):
                schur = mat_add(schur, mat_mul(An(E(a, b)), An(E(b, d))))
                irref = mat_add(irref, mat_mul(An(E(a, b)), E(b, d)))
            assert mat_scale(inv_n, schur) == An(E(a, d))
            assert mat_scale(inv_n, irref) == [[ZERO] * n for _ in range(n)]

    # Check all 2^n - 2 nontrivial coordinate projections P
    for mask in range(1, (1 << n) - 1):
        Pmat = [[ONE if (i == j and ((mask >> i) & 1)) else ZERO for j in range(n)] for i in range(n)]
        val = mat_tr(mat_mul(mat_sub(I_n, Pmat), Phi(Pmat)))
        assert val[1] == 0 and val[0] >= n - 2 >= 1

    # 4. Check no rank-1 matrix in 100 random nonzero Q[i] combinations of basis
    for _ in range(100):
        A = [[ZERO] * n for _ in range(n)]
        coeffs = [(Fraction(rng.randint(-2, 2)), Fraction(rng.randint(-2, 2))) for _ in basis]
        if all(c == ZERO for c in coeffs):
            coeffs[0] = ONE
        for c, L in zip(coeffs, basis):
            if c != ZERO:
                A = mat_add(A, mat_scale(c, L))
        rk = rank_qi(A)
        assert rk >= 2 and rk % 2 == 0
    print(f"n={n} (dim S_{n}={len(basis)}): SO({n}) commutant=1, S^2=M_n, Phi/A_n/Schur/irref/proj/rank>=2 OK")


def main():
    for n in (3, 4, 5, 6):
        check_n(n)
    print("PASS")


if __name__ == "__main__":
    main()
