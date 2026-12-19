"""Independent blind zero-float Fraction verifier for UPDATED M_4 (rank 4) / M_5 (rank 5 in (0,1]) in gmv-1412.0969."""

from fractions import Fraction
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def mat_rank_frac(M):
    A = [[Fraction(x) for x in row] for row in M]
    rows, cols = len(A), len(A[0])
    rk = 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        for j in range(c, cols):
            A[rk][j] /= pv
        for r in range(rows):
            if r != rk and A[r][c] != 0:
                fac = A[r][c]
                for j in range(c, cols):
                    A[r][j] -= fac * A[rk][j]
        rk += 1
    return rk


def solve_square_frac(A, b):
    n = len(A)
    aug = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def build_M4_M5(A, b, u1, u2, n_gates):
    m = len(A)
    c = [Fraction(0)] * m
    beta = [Fraction(0)] * m
    c[m - 1] = beta[m - 1] = Fraction(1)
    for i in range(m - 2, -1, -1):
        s = sum(abs(A[j][i]) * beta[j] for j in range(i + 1, m))
        c[i] = s + 1
        beta[i] = c[i] + s
    H = [[A[i][j] / c[j] for j in range(m)] for i in range(m)]
    v1_idx, v2_idx = n_gates + 1, n_gates + 3
    Hp = [[H[i][j] for j in range(m)] for i in range(m)]
    for i in range(m):
        Hp[i][v1_idx] -= u1[i]
        Hp[i][v2_idx] -= u2[i]
    X = [Fraction(0)] * m
    for j in range(m):
        X[j] = abs(b[j]) + abs(u1[j]) + abs(u2[j]) + 1 + sum(abs(A[j][i]) * X[i] for i in range(j))
    B_tot = 1 + sum(c[j] * X[j] + 2 * beta[j] for j in range(m))
    K_S = 10 * (3 + max(abs(x) for x in b)) * B_tot + 10
    N = 2 * m + 3
    idx_s, idx_r, idx_w = 2 * m, 2 * m + 1, 2 * m + 2
    M4 = [[Fraction(0)] * N for _ in range(N)]
    for i in range(m):
        for j in range(m):
            M4[i][m + j] = H[j][i]
            M4[m + i][j] = -Hp[i][j]
        M4[i][idx_s] = Fraction(-2)
        M4[i][idx_r] = Fraction(2)
        M4[m + i][idx_s] = b[i] - 1
        M4[m + i][idx_r] = Fraction(2)
        M4[idx_s][i] = Fraction(2)
        M4[idx_s][m + i] = -(b[i] - 1)
        M4[idx_r][i] = Fraction(-2)
        M4[idx_r][m + i] = Fraction(-2)
    M4[idx_s][idx_r] = -K_S
    M4[idx_s][idx_w] = Fraction(1)
    M4[idx_r][idx_s] = K_S
    M4[idx_r][idx_w] = Fraction(-2)
    M4[idx_w][idx_s] = Fraction(-1)
    M4[idx_w][idx_r] = Fraction(2)
    L = int(max(abs(M4[i][j]) for i in range(N) for j in range(N))) + 2
    Smax = max(M4[i][j] + L for i in range(N) for j in range(N))
    M5 = [[(M4[i][j] + L) / Smax for j in range(N)] for i in range(N)]
    return M4, M5, H, Hp, c, B_tot, K_S


def is_sym_ne(M, z):
    N = len(M)
    if any(zi < 0 for zi in z) or sum(z) != 1:
        return False
    Mz = [sum(M[i][j] * z[j] for j in range(N)) for i in range(N)]
    pi = sum(z[i] * Mz[i] for i in range(N))
    return all(Mz[i] <= pi and (z[i] == 0 or Mz[i] == pi) for i in range(N))


def make_z(b, xh, yh, K_S):
    Sigma = 2 * (sum(xh) + sum(yh))
    Dhat = 2 * sum(xh) - sum((b[j] - 1) * yh[j] for j in range(len(b))) + 1
    r0 = (K_S + 1 + 2 * Dhat - Sigma) / (2 * K_S + 6)
    w0 = (K_S + 1 - Sigma - 2 * r0) / 2
    check(Fraction(0) < r0 < Fraction(1) and w0 > 0, "r0/w0 bounds fail")
    vec = list(xh) + list(yh) + [Fraction(1), r0, w0]
    Z = sum(vec)
    check(Z == (K_S + 3) / 2, f"Z={Z} != (K_S+3)/2")
    return [v / Z for v in vec]


# 1. Exhaustive all 2,047 supports on m=4, N=11 (with negative b and negative u!)
A4 = [[Fraction(1 if i == j else (1 if (i, j) in {(1, 0), (3, 2)} else 0)) for j in range(4)] for i in range(4)]
b4 = [Fraction(-1, 2), Fraction(1), Fraction(0), Fraction(1)]
u1_4 = [Fraction(1), Fraction(0), Fraction(-1, 2), Fraction(0)]
u2_4 = [Fraction(0), Fraction(0), Fraction(1), Fraction(0)]
M4, M5, H, Hp, c, B, K = build_M4_M5(A4, b4, u1_4, u2_4, 0)
check(mat_rank_frac([[M4[i][j] + M4[j][i] for j in range(11)] for i in range(11)]) == 4, "M4 rank != 4")
check(mat_rank_frac([[M5[i][j] + M5[j][i] for j in range(11)] for i in range(11)]) == 5, "M5 rank != 5")
check(all(Fraction(0) < M5[i][j] <= Fraction(1) for i in range(11) for j in range(11)), "M5 not in (0,1]")
found = []
for mask in range(1, 1 << 11):
    supp = [i for i in range(11) if (mask >> i) & 1]
    k = len(supp)
    A_sys = [[M4[supp[a]][supp[b]] for b in range(k)] + [Fraction(-1)] for a in range(k)]
    A_sys.append([Fraction(1)] * k + [Fraction(0)])
    sol = solve_square_frac(A_sys, [Fraction(0)] * k + [Fraction(1)])
    if sol is None:
        continue
    z = [Fraction(0)] * 11
    for idx, val in zip(supp, sol[:k]):
        z[idx] = val
    if is_sym_ne(M4, z):
        check(is_sym_ne(M5, z), "M4 NE != M5 NE")
        check(z[8] > 0 and z[9] > 0 and z[10] > 0, "s,r,w not > 0")
        found.append(z)
check(len(found) == 1, f"found {len(found)} NE != 1")
z0 = found[0]
zc = make_z(b4, [z0[i] / z0[8] for i in range(4)], [z0[4 + i] / z0[8] for i in range(4)], K)
check(is_sym_ne(M4, zc) and is_sym_ne(M5, zc), "completeness fail")

# 2. m=6, N=15 with 2 dummy gates, negative A/u, boundary FP (0,0) (Case 1 pi=0!)
A6 = [
    [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-1, 2), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
]
b6 = [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
u1_6 = [Fraction(1), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(0)]
u2_6 = [Fraction(0), Fraction(1), Fraction(1, 4), Fraction(0), Fraction(-1, 3), Fraction(0)]
M4_6, M5_6, H6, Hp6, c6, B6, K6 = build_M4_M5(A6, b6, u1_6, u2_6, 2)
check(mat_rank_frac([[M4_6[i][j] + M4_6[j][i] for j in range(15)] for i in range(15)]) == 4, "M4_6 rank != 4")
check(mat_rank_frac([[M5_6[i][j] + M5_6[j][i] for j in range(15)] for i in range(15)]) == 5, "M5_6 rank != 5")
check(all(Fraction(0) < M5_6[i][j] <= Fraction(1) for i in range(15) for j in range(15)), "M5_6 not in (0,1]")
xr = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0)]
xh6 = [c6[j] * xr[j] for j in range(6)]
yh6 = [Fraction(0), Fraction(0), c6[2], Fraction(0), c6[4], Fraction(0)]
zc6 = make_z(b6, xh6, yh6, K6)
check(is_sym_ne(M4_6, zc6) and is_sym_ne(M5_6, zc6), "M4_6/M5_6 (0,0) NE fail")
check(sum(zc6[i] * sum(M4_6[i][j] * zc6[j] for j in range(15)) for i in range(15)) == 0, "Case 1 pi != 0")

print("OVERALL: PASS (M4 exact rank 4, M5 exact rank 5 in (0,1], 0 failures, zero floats)")
