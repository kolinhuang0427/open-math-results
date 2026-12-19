"""Pure-stdlib, zero-float exact rational verification for PROOF.md:
Symmetric NE in symmetric bimatrix games is PPAD-complete at:
  (1) exact rank(M_4 + M_4^T) = 4 over Q, and
  (2) exact rank(M_5 + M_5^T) = 5 with strictly positive M_5 in (0, 1]^{N x N}.
"""
from fractions import Fraction
import itertools


def F(*args):
    return Fraction(*args)


def mat_rank_exact(mat):
    rows = [list(r) for r in mat]
    nrows, ncols = len(rows), len(rows[0])
    r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, nrows) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        for i in range(r + 1, nrows):
            if rows[i][c] != 0:
                fac = rows[i][c] / pv
                for j in range(c, ncols):
                    rows[i][j] -= fac * rows[r][j]
        r += 1
    return r


def solve_linear_exact(mat, rhs):
    n = len(mat)
    aug = [list(mat[i]) + [rhs[i]] for i in range(n)]
    for c in range(n):
        piv = next((i for i in range(c, n) if aug[i][c] != 0), None)
        if piv is None:
            return None
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        for j in range(c, n + 1):
            aug[c][j] /= pv
        for i in range(n):
            if i != c and aug[i][c] != 0:
                fac = aug[i][c]
                for j in range(c, n + 1):
                    aug[i][j] -= fac * aug[c][j]
    return [aug[i][n] for i in range(n)]


def mat_vec(M, z):
    return [sum(M[i][j] * z[j] for j in range(len(z))) for i in range(len(M))]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def construct_system(A, b, u1, u2, n, require_dummy=True, v_idx=None):
    m = len(A)
    for i in range(m):
        assert A[i][i] == 1
        for j in range(i + 1, m):
            assert A[i][j] == 0
    c = [F(0)] * m
    beta = [F(0)] * m
    c[m - 1] = F(1)
    beta[m - 1] = F(1)
    for i in range(m - 2, -1, -1):
        sa = sum(abs(A[j][i]) * beta[j] for j in range(i + 1, m))
        c[i] = sa + F(1)
        beta[i] = c[i] + sa
        assert c[i] >= 1 and beta[i] >= 1

    if require_dummy:
        assert m == n + 4 and n >= 2
        assert (u1[0], u1[1]) == (F(1), F(0))
        assert (u2[0], u2[1]) == (F(0), F(1))
        for ell in (1, 2):
            idx = n + 2 * ell - 1
            assert c[idx] == 1 and b[idx] == 1 and u1[idx] == 0 and u2[idx] == 0
            for i in range(m):
                assert A[i][idx] == (F(1) if i == idx else F(0))
            assert A[idx][idx - 1] == 1
        i1, i2 = n + 1, n + 3
    else:
        i1, i2 = v_idx

    H = [[A[i][j] / c[j] for j in range(m)] for i in range(m)]
    v1 = [F(1) / c[i1] if j == i1 else F(0) for j in range(m)]
    v2 = [F(1) / c[i2] if j == i2 else F(0) for j in range(m)]
    Hp = [[H[i][j] - u1[i] * v1[j] - u2[i] * v2[j] for j in range(m)] for i in range(m)]

    X = [F(0)] * m
    for j in range(m):
        X[j] = abs(b[j]) + abs(u1[j]) + abs(u2[j]) + F(1) + sum(abs(A[j][i]) * X[i] for i in range(j))
    B_tot = F(1) + sum(c[j] * X[j] + F(2) * beta[j] for j in range(m))
    b_inf = max(abs(x) for x in b)
    K_S = F(10) * (F(3) + b_inf) * B_tot + F(10)

    N = 2 * m + 3
    is_, ir, iw = 2 * m, 2 * m + 1, 2 * m + 2
    M4 = [[F(0)] * N for _ in range(N)]
    for i in range(m):
        for j in range(m):
            M4[i][m + j] = H[j][i]
            M4[m + i][j] = -Hp[i][j]
    for i in range(m):
        M4[i][is_] = F(-2); M4[is_][i] = F(2)
        M4[m + i][is_] = b[i] - F(1); M4[is_][m + i] = -(b[i] - F(1))
        M4[i][ir] = F(2); M4[ir][i] = F(-2)
        M4[m + i][ir] = F(2); M4[ir][m + i] = F(-2)
    M4[is_][ir] = -K_S; M4[ir][is_] = K_S
    M4[ir][ir] = F(0)
    M4[ir][iw] = F(-2); M4[iw][ir] = F(2)
    M4[is_][iw] = F(1); M4[iw][is_] = F(-1)

    max_abs = max(abs(M4[p][q]) for p in range(N) for q in range(N))
    L = (max_abs.numerator // max_abs.denominator) + 2
    assert F(L) > max_abs
    M5_raw = [[M4[p][q] + F(L) for q in range(N)] for p in range(N)]
    S_max = max(M5_raw[p][q] for p in range(N) for q in range(N))
    M5 = [[M5_raw[p][q] / S_max for q in range(N)] for p in range(N)]

    for p in range(N):
        for q in range(N):
            assert F(0) < M5[p][q] <= F(1)
    assert mat_rank_exact([[M4[p][q] + M4[q][p] for q in range(N)] for p in range(N)]) == 4
    assert mat_rank_exact([[M5[p][q] + M5[q][p] for q in range(N)] for p in range(N)]) == 5

    return {
        "m": m, "n": n, "N": N, "A": A, "b": b, "u1": u1, "u2": u2,
        "c": c, "beta": beta, "H": H, "Hp": Hp, "X": X,
        "B_tot": B_tot, "K_S": K_S, "L": L, "S_max": S_max,
        "M4": M4, "M5": M5, "is": is_, "ir": ir, "iw": iw,
    }


def check_sym_ne_exact(M, z):
    N = len(M)
    assert all(x >= 0 for x in z) and sum(z) == F(1)
    pay = mat_vec(M, z)
    pi = dot(z, pay)
    for i in range(N):
        assert pay[i] <= pi, f"Row {i}: {pay[i]} > {pi}"
        if z[i] > 0:
            assert pay[i] == pi, f"Support row {i}: {pay[i]} != {pi}"
    return pi


def verify_completeness(inst, lam1, lam2):
    m, n, A, b, u1, u2, c = inst["m"], inst["n"], inst["A"], inst["b"], inst["u1"], inst["u2"], inst["c"]
    H, Hp, K_S = inst["H"], inst["Hp"], inst["K_S"]
    x_raw = [F(0)] * m
    for j in range(m):
        rhs = lam1 * u1[j] + lam2 * u2[j] + b[j] - sum(A[j][i] * x_raw[i] for i in range(j))
        x_raw[j] = rhs if rhs > 0 else F(0)
    assert x_raw[n + 1] == lam1 and x_raw[n + 3] == lam2
    x_hat = [x_raw[j] * c[j] for j in range(m)]
    y_hat = [F(0)] * m
    for j in range(m - 1, -1, -1):
        y_hat[j] = F(0) if x_raw[j] == 0 else c[j] - sum(A[i][j] * y_hat[i] for i in range(j + 1, m))
    Hpx = mat_vec(Hp, x_hat)
    HT = [[H[j][i] for j in range(m)] for i in range(m)]
    HTy = mat_vec(HT, y_hat)
    for i in range(m):
        assert Hpx[i] >= b[i] and y_hat[i] * (Hpx[i] - b[i]) == 0
        assert HTy[i] <= F(1) and x_hat[i] * (HTy[i] - F(1)) == 0
    assert sum(x_hat) + sum(y_hat) <= inst["B_tot"]

    Sigma = F(2) * (sum(x_hat) + sum(y_hat))
    Delta_hat = F(2) * sum(x_hat) - sum((b[j] - F(1)) * y_hat[j] for j in range(m)) + F(1)
    assert Sigma <= F(1, 5) * K_S and abs(Delta_hat) <= F(1, 10) * K_S
    r0 = (K_S + F(1) + F(2) * Delta_hat - Sigma) / (F(2) * K_S + F(6))
    w0 = (K_S + F(1) - Sigma - F(2) * r0) / F(2)
    assert F(0) < r0 < F(1) and w0 > F(0)
    z_un = list(x_hat) + list(y_hat) + [F(1), r0, w0]
    Z = sum(z_un)
    assert Z == (K_S + F(3)) / F(2)
    z = [val / Z for val in z_un]
    pi4 = check_sym_ne_exact(inst["M4"], z)
    assert pi4 == (F(2) * r0 - F(1)) / Z
    pi5 = check_sym_ne_exact(inst["M5"], z)
    assert pi5 == (pi4 + F(inst["L"])) / inst["S_max"]
    s = z[inst["is"]]
    assert z[n + 1] / s == lam1 and z[n + 3] / s == lam2
    # Check (*) identity: z^T M_4 z = y^T (H - H') x
    rhs = sum(z[m + i] * sum((H[i][j] - Hp[i][j]) * z[j] for j in range(m)) for i in range(m))
    assert pi4 == rhs
    return z


def exhaust_all_sym_ne_exact(M):
    N = len(M)
    found, seen = [], set()
    for sz in range(1, N + 1):
        for S in itertools.combinations(range(N), sz):
            mat = [[M[i][j] for j in S] + [F(-1)] for i in S] + [[F(1)] * sz + [F(0)]]
            sol = solve_linear_exact(mat, [F(0)] * sz + [F(1)])
            if sol is None:
                continue
            zS, pi = sol[:sz], sol[sz]
            if any(v <= 0 for v in zS):
                continue
            z = [F(0)] * N
            for a, i in enumerate(S):
                z[i] = zS[a]
            pay = mat_vec(M, z)
            if all(pay[i] <= pi for i in range(N)):
                k = tuple(z)
                if k not in seen:
                    seen.add(k)
                    found.append((S, z, pi))
    return found


def make_2gate_circuit(c0, a01, a02, c1, a11, a12):
    n, m = 4, 8
    A = [[F(1) if i == j else F(0) for j in range(m)] for i in range(m)]
    A[4][2] = F(1); A[5][4] = F(1)
    A[6][3] = F(1); A[7][6] = F(1)
    b = [F(0), F(0), F(c0), F(c1), F(1), F(1), F(1), F(1)]
    u1 = [F(1), F(0), F(a01), F(a11), F(0), F(0), F(0), F(0)]
    u2 = [F(0), F(1), F(a02), F(a12), F(0), F(0), F(0), F(0)]
    return construct_system(A, b, u1, u2, n)


def main():
    # Tests 1-5: full prepended-dummy-gate Mehta systems (m=8, N=19), exact rank(M4+M4^T)=4 & rank(M5+M5^T)=5, M5 in (0,1]
    verify_completeness(make_2gate_circuit(F(3, 10), F(0), F(1, 5), F(1, 2), F(1, 10), F(0)), F(20, 49), F(53, 98))
    print("Test 1 (interior FP, m=8, N=19, exact rank 4 / pos rank 5): PASS")

    verify_completeness(make_2gate_circuit(F(7, 10), F(0), F(-3, 10), F(4, 5), F(-2, 5), F(0)), F(23, 44), F(13, 22))
    print("Test 2 (negative u1/u2, Delta<0, m=8, N=19, exact rank 4 / pos rank 5): PASS")

    verify_completeness(make_2gate_circuit(F(-1, 2), F(0), F(1, 5), F(-1, 3), F(1, 5), F(0)), F(0), F(0))
    print("Test 3 (boundary FP (0,0), Case 1 pi=0, m=8, N=19, exact rank 4 / pos rank 5): PASS")

    n, m = 4, 8
    A4 = [[F(1) if i == j else F(0) for j in range(m)] for i in range(m)]
    A4[3][2] = F(-1, 2); A4[4][2] = F(1); A4[5][4] = F(1); A4[6][3] = F(1); A4[7][6] = F(1)
    b4 = [F(0), F(0), F(3, 2), F(-1), F(1), F(1), F(1), F(1)]
    u1_4 = [F(1), F(0), F(0), F(1, 4), F(0), F(0), F(0), F(0)]
    u2_4 = [F(0), F(1), F(-1, 2), F(0), F(0), F(0), F(0), F(0)]
    verify_completeness(construct_system(A4, b4, u1_4, u2_4, n), F(1), F(0))
    print("Test 4 (negative A[3,2]=-1/2, boundary FP (1,0), m=8, N=19, exact rank 4 / pos rank 5): PASS")

    inst5 = make_2gate_circuit(F(-1, 2), F(2), F(0), F(1, 2), F(0), F(0))
    for l1 in (F(0), F(1, 2), F(1)):
        verify_completeness(inst5, l1, F(1, 2))
    print("Test 5 (3 distinct FPs incl. 2 boundary + 1 interior, exact rank 4 / pos rank 5): PASS")

    # Tests 6-8: EXHAUSTIVE exact-Q support enumeration over ALL 2^11 - 1 = 2,047 supports (m=4, N=11)
    m6 = 4
    A6 = [[F(1) if i == j else F(0) for j in range(m6)] for i in range(m6)]
    A6[1][0] = F(1); A6[2][1] = F(1)
    cases = [
        ("Test 6 (interior/clamped, FP=(1, 7/10))", [F(3, 10), F(1), F(1), F(1, 5)],
         [F(0), F(0), F(0), F(1, 2)], [F(3, 2), F(0), F(0), F(0)], (F(1), F(7, 10))),
        ("Test 7 (boundary FP=(0, 0), Case 1 pi=0)", [F(-1, 2), F(1), F(1), F(-1, 2)],
         [F(0), F(0), F(0), F(1, 2)], [F(3, 2), F(0), F(0), F(0)], (F(0), F(0))),
        ("Test 8 (negative u1/u2, FP=(0, 4/5))", [F(1), F(1), F(1), F(4, 5)],
         [F(0), F(0), F(0), F(-1, 2)], [F(-3, 2), F(0), F(0), F(0)], (F(0), F(4, 5))),
    ]
    for label, b6, u1_6, u2_6, fp_exp in cases:
        inst6 = construct_system(A6, b6, u1_6, u2_6, 2, require_dummy=False, v_idx=(2, 3))
        nes = exhaust_all_sym_ne_exact(inst6["M4"])
        assert len(nes) == 1, f"{label}: expected 1 NE, got {len(nes)}"
        _, z, pi4 = nes[0]
        s, r, w = z[inst6["is"]], z[inst6["ir"]], z[inst6["iw"]]
        assert s > 0 and r > 0 and w > 0
        assert (z[2] / s, z[3] / s) == fp_exp
        check_sym_ne_exact(inst6["M5"], z)
        print(f"{label} [EXHAUSTIVE 2,047 supports, M4 rank=4, M5 rank=5 in (0,1]]: PASS")

    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
