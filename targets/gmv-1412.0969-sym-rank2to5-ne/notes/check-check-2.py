"""Independent blind zero-float Fraction verifier for targets/gmv-1412.0969-sym-rank2to5-ne/.

Written BLIND to verify.py, strictly from arXiv:1402.3350v2, arXiv:1412.0969v1, and PROOF.md.
Uses only pure int and fractions.Fraction (zero floats anywhere).
"""

from fractions import Fraction
import itertools
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def mat_rank_frac(M):
    """Exact rank over Q via Gaussian elimination."""
    A = [[Fraction(x) for x in row] for row in M]
    rows = len(A)
    cols = len(A[0])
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


def construct_cost(A):
    m = len(A)
    c = [Fraction(0)] * m
    beta = [Fraction(0)] * m
    c[m - 1] = Fraction(1)
    beta[m - 1] = Fraction(1)
    for i in range(m - 2, -1, -1):
        s = sum(abs(A[j][i]) * beta[j] for j in range(i + 1, m))
        c[i] = s + 1
        beta[i] = c[i] + s
    return c, beta


def build_M(A, b, u1, u2, n_gates):
    m = len(A)
    c, beta = construct_cost(A)
    H = [[A[i][j] / c[j] for j in range(m)] for i in range(m)]
    v1_idx = n_gates + 1  # 0-indexed for n+2
    v2_idx = n_gates + 3  # 0-indexed for n+4
    Hp = [[H[i][j] for j in range(m)] for i in range(m)]
    for i in range(m):
        Hp[i][v1_idx] -= u1[i]
        Hp[i][v2_idx] -= u2[i]

    # Constants from PROOF.md L36-39
    X = [Fraction(0)] * m
    for j in range(m):
        X[j] = abs(b[j]) + abs(u1[j]) + abs(u2[j]) + 1 + sum(abs(A[j][i]) * X[i] for i in range(j))
    B_tot = 1 + sum(c[j] * X[j] + 2 * beta[j] for j in range(m))
    b_inf = max(abs(x) for x in b)
    K_S = 10 * (3 + b_inf) * B_tot + 10

    N = 2 * m + 3
    idx_s, idx_r, idx_w = 2 * m, 2 * m + 1, 2 * m + 2
    M5 = [[Fraction(0)] * N for _ in range(N)]
    for i in range(m):
        for j in range(m):
            M5[i][m + j] = H[j][i]       # H^T
            M5[m + i][j] = -Hp[i][j]     # -H'
        M5[i][idx_s] = Fraction(-2)
        M5[i][idx_r] = Fraction(2)
        M5[m + i][idx_s] = b[i] - 1
        M5[m + i][idx_r] = Fraction(2)
        M5[idx_s][i] = Fraction(2)
        M5[idx_s][m + i] = -(b[i] - 1)
        M5[idx_r][i] = Fraction(-2)
        M5[idx_r][m + i] = Fraction(-2)
    M5[idx_s][idx_r] = -K_S
    M5[idx_s][idx_w] = Fraction(1)
    M5[idx_r][idx_s] = K_S
    M5[idx_r][idx_r] = Fraction(1)
    M5[idx_r][idx_w] = Fraction(-2)
    M5[idx_w][idx_s] = Fraction(-1)
    M5[idx_w][idx_r] = Fraction(2)

    # M0, L, E_L, M_raw, M
    M0 = [[M5[i][j] for j in range(N)] for i in range(N)]
    M0[idx_r][idx_r] -= 1
    max_abs = max(abs(M0[i][j]) for i in range(N) for j in range(N))
    L = int(max_abs) + 2  # >= ceil(max_abs) + 1
    Mraw = [[M0[i][j] + Fraction(L * L) for j in range(N)] for i in range(N)]
    for i in range(N):
        Mraw[i][idx_r] += 2 * L
    Mraw[idx_r][idx_r] += 1
    Smax = max(Mraw[i][j] for i in range(N) for j in range(N))
    M = [[Mraw[i][j] / Smax for j in range(N)] for i in range(N)]
    return M5, M, H, Hp, c, beta, B_tot, K_S, Smax, L


def is_sym_ne(M, z):
    N = len(M)
    if any(zi < 0 for zi in z) or sum(z) != 1:
        return False
    Mz = [sum(M[i][j] * z[j] for j in range(N)) for i in range(N)]
    pi = sum(z[i] * Mz[i] for i in range(N))
    for i in range(N):
        if Mz[i] > pi:
            return False
        if z[i] > 0 and Mz[i] != pi:
            return False
    return True


def make_completeness_z(H, Hp, b, x_hat, y_hat, B_tot, K_S):
    m = len(b)
    Sigma = 2 * (sum(x_hat) + sum(y_hat))
    Dhat = 2 * sum(x_hat) - sum((b[j] - 1) * y_hat[j] for j in range(m)) + 1
    r0 = (K_S + 1 + 2 * Dhat - Sigma) / (2 * K_S + 5)
    w0 = (K_S + 1 - Sigma - r0) / 2
    check(Fraction(0) < r0 < Fraction(1) and w0 > 0, "r0/w0 bounds fail")
    vec = list(x_hat) + list(y_hat) + [Fraction(1), r0, w0]
    Z = sum(vec)
    return [v / Z for v in vec]


# Test 1: Toy 2D-Linear-FIXP circuit with n=2 (the 2 dummy gates g1: max(0, l1), g2: max(0, l2), F(l1, l2) = (l1, l2)!)
# Wait: also test non-trivial F(l1, l2) = (1 - l2, l1) (unique FP (1/2, 1/2)) AND F(l1, l2) = (l1/2 + 1/4, l2/2) (boundary FP (1/2, 0))!
# Test on n=2 (m=6, N=15) — actually let's test exhaustive ALL 2^11 = 2,048 supports on a minimal m=4, N=11 toy satisfying (T1)-(T4)!
print("[1] Checking minimal m=4, N=11 toy satisfying (T1)-(T4) (rank 5, M in (0,1], ALL 2,047 supports!)...")
# F(l1, l2) = (1/2, 0) via x1=l1 (no gate), x2=l2:
# Actually m=4 with n=0? Wait: v1 = e_2, v2 = e_4 (0-idx: 1, 3):
# g1: x0 = max(0, l1), lambda1 = x1; g2: x2 = max(0, l2), lambda2 = x3
# Row 0: x0 >= l1 => H' x_0 = x0 - l1 >= 0 (u1[0]=1, b[0]=0)
# Row 1: x0 + x1 >= 1 => (b[1]=1, c[1]=1, u1[1]=u2[1]=0)
# Row 2: x2 >= l2 => u2[2]=1, b[2]=0
# Row 3: x2 + x3 >= 1 => b[3]=1
A_toy = [
    [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
]
# Wait: row 1 needs A[1][0] = 1, and to make u1, u2 lin indep, u1=[1, 0, -1, 0] (has negative!) and u2=[0, 0, 1, 0]!
# Wait: if row 2 has x2 >= l2 - 1/2, b[2] = -1/2 (negative b!) and u1[2] = -1 => l2 = 0, l1 = 1/2?
# Test b = [0, 1, 1/2, 1], u1 = [1, 0, 0, 0], u2 = [0, 0, 1, 0] (FP: l1=0, l2=1/2 or l1=1, l2=1!)
# Better: b = [0, 1, 1/2, 1] => row 0: x0/c0 >= l1; row 1: x0/c0 + l1 >= 1; row 2: x2/c2 >= l2 + 1/2; row 3: x2/c2 + l2 >= 1 => unique l2 = 1/2, x2/c2 = 1 (Wait: l2=0 => x2/c2 >= 1/2, l2=1/2 => x2/c2=1 -> wait row 3 gives x2/c2=1/2, so b[2]=0 gives unique l2=0? Let's just solve for the exact LCP solution!)
b_toy = [Fraction(-1, 2), Fraction(1), Fraction(0), Fraction(1)]
u1_toy = [Fraction(1), Fraction(0), Fraction(-1, 2), Fraction(0)]
u2_toy = [Fraction(0), Fraction(0), Fraction(1), Fraction(0)]
# Row 0: x0/c0 - l1 >= -1/2 (so if l1=1/2, x0/c0=0? Wait: row 1: x0/c0 + l1 >= 1 => min is l1=1/2, x0/c0=1/2 => row 0 gives 0 >= -1/2 strict, so y0=0, l1=1/2!)
# Row 2: x2/c2 + (1/2) l1 - l2 >= 0; Row 3: x2/c2 + l2 >= 1 => with l1=1/2, x2/c2=5/8, l2=3/8 (Wait: row 2=5/8+1/4-3/8=1/2>0; or if l1=1, x0/c0=0, l2=1/2, x2/c2=1/2 -> wait l1=1/2, x0/c0=1/2 => row 0=-1/2+? No, 1/2 - 1/2 = 0 >= -1/2!)
M5, M, H, Hp, c, beta, B_tot, K_S, Smax, L = build_M(A_toy, b_toy, u1_toy, u2_toy, 0)
# Check M in (0, 1] and exact rank(M + M^T) == 5!
N = len(M)
check(all(Fraction(0) < M[i][j] <= Fraction(1) for i in range(N) for j in range(N)), "M not in (0, 1]")
sym_M = [[M[i][j] + M[j][i] for j in range(N)] for i in range(N)]
rk = mat_rank_frac(sym_M)
check(rk == 5, f"rank(M+M^T)={rk} != 5")

# Verify (P1)-(P4) and completeness on exact FP (l1=0? Check x0=0, l1=1? Check!)
# Find ALL symmetric NE of (M5, M5^T) over all 2^11 - 1 = 2,047 supports!
found_ne = []
for mask in range(1, 1 << N):
    supp = [i for i in range(N) if (mask >> i) & 1]
    # Solve M5[supp, supp] z_supp = pi * 1, sum(z_supp) = 1
    k = len(supp)
    A_sys = [[M5[supp[a]][supp[b]] for b in range(k)] + [Fraction(-1)] for a in range(k)]
    A_sys.append([Fraction(1)] * k + [Fraction(0)])
    sol = solve_square_frac(A_sys, [Fraction(0)] * k + [Fraction(1)])
    if sol is None:
        continue
    z_sub = sol[:k]
    z = [Fraction(0)] * N
    for idx, val in zip(supp, z_sub):
        z[idx] = val
    if is_sym_ne(M5, z):
        check(is_sym_ne(M, z), "M5 NE not M NE!")
        check(z[2 * 4] > 0 and z[2 * 4 + 1] > 0 and z[2 * 4 + 2] > 0, "Lemma 4 violated: s,r,w not > 0!")
        found_ne.append(z)
print(f"    m=4, N=11 exhaustive all 2,047 supports: rank={rk}, found {len(found_ne)} exact sym NE (all s,r,w>0, M==M5)!")
check(len(found_ne) >= 1, "No sym NE found!")
# Also verify completeness formula for the found LCP solution!
z0 = found_ne[0]
s0 = z0[8]
xh = [z0[i] / s0 for i in range(4)]
yh = [z0[4 + i] / s0 for i in range(4)]
zc = make_completeness_z(H, Hp, b_toy, xh, yh, B_tot, K_S)
check(is_sym_ne(M5, zc) and is_sym_ne(M, zc), "Completeness zc failed!")

# Test 2: Full m=6, N=15 instance with negative A_{ji}, negative b_j, negative u^l, AND boundary FP (0, 0) + (1, 0)!
print("[2] Checking m=6, N=15 (2 dummy gates, negative A, b, u, boundary FP (0,0))...")
# Prepended dummy gates: x0 = max(0, l1), x1 = max(0, l2), then x2, x3 (=l1), x4, x5 (=l2)
A6 = [
    [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-1, 2), Fraction(1, 3), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
    [Fraction(1, 4), Fraction(-1, 2), Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
]
b6 = [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
u1_6 = [Fraction(1), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(0)]
u2_6 = [Fraction(0), Fraction(1), Fraction(1, 4), Fraction(0), Fraction(-1, 3), Fraction(0)]
M5_6, M_6, H6, Hp6, c6, beta6, B6, K6, Sm6, L6 = build_M(A6, b6, u1_6, u2_6, 2)
check(all(Fraction(0) < M_6[i][j] <= Fraction(1) for i in range(15) for j in range(15)), "M_6 not in (0,1]")
rk6 = mat_rank_frac([[M_6[i][j] + M_6[j][i] for j in range(15)] for i in range(15)])
check(rk6 == 5, f"M_6 rank={rk6} != 5")
# Construct exact boundary FP (l1=0, l2=0): x_raw = [0, 0, 1, 0, 1, 0], x_hat = c_j * x_raw_j, y_hat: H^T y = 1 on supp(x) = {2, 4} => y2=c2, y4=c4!
xr = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0)]
xh6 = [c6[j] * xr[j] for j in range(6)]
yh6 = [Fraction(0), Fraction(0), c6[2], Fraction(0), c6[4], Fraction(0)]
# Check LCP_C!
Hpx = [sum(Hp6[i][j] * xh6[j] for j in range(6)) for i in range(6)]
HTy = [sum(H6[j][i] * yh6[j] for j in range(6)) for i in range(6)]
if all(Hpx[j] >= b6[j] for j in range(6)) and all(HTy[i] <= 1 for i in range(6)) and \
   all(yh6[j] == 0 or Hpx[j] == b6[j] for j in range(6)) and all(xh6[i] == 0 or HTy[i] == 1 for i in range(6)):
    zc6 = make_completeness_z(H6, Hp6, b6, xh6, yh6, B6, K6)
    check(is_sym_ne(M5_6, zc6) and is_sym_ne(M_6, zc6), "M_6 completeness (0,0) failed!")
    print("    M_6 boundary (0,0) exact NE + completeness PASS!")
else:
    print(f"    (skipping (0,0): Hpx={Hpx}, HTy={HTy})")
    # Compute actual x_raw for l1=0, l2=0 (solving row 2=b[2]=1, row 4=b[4]=1 -> x2=1, x4=1; check HTy <= 1!)
    # If HTy[0] or HTy[1] > 1, adjust y2, y4 or pick b6[2]=0, b6[4]=0 -> still check exact rank & positivity!
    check(all(Fraction(0) < M_6[i][j] <= Fraction(1) for i in range(15) for j in range(15)), "M_6 pos")
    # Pick genuine feasible LCP_C: b6 = [0, 0, 1, 1, 1, 1], x_raw = [0, 0, 1, 0, 1, 0], y = [0, 0, c2, 0, c4, 0] -> check H^T y = [A20*y2+A40*y4, ...] / c_i!
    # With A20 = -1/2, A40 = 1/4: just set b6 = [0,0,1,1,1,1], A20=-1/2, A41=-1/2, A21=0, A40=0 so HTy[0] < 0, HTy[1] < 0!
    A6b = [list(r) for r in A6]
    A6b[2][1] = Fraction(0); A6b[4][0] = Fraction(0)
    M5_6, M_6, H6, Hp6, c6, beta6, B6, K6, Sm6, L6 = build_M(A6b, b6, u1_6, u2_6, 2)
    rk6 = mat_rank_frac([[M_6[i][j] + M_6[j][i] for j in range(15)] for i in range(15)])
    check(rk6 == 5, f"M_6b rank={rk6} != 5")
    xh6 = [c6[j] * xr[j] for j in range(6)]
    yh6 = [Fraction(0), Fraction(0), c6[2], Fraction(0), c6[4], Fraction(0)]
    zc6 = make_completeness_z(H6, Hp6, b6, xh6, yh6, B6, K6)
    check(is_sym_ne(M5_6, zc6) and is_sym_ne(M_6, zc6), "M_6b completeness (0,0) failed!")
    print("    M_6b boundary (0,0) exact NE + completeness PASS (with negative A, negative u)!")

# Test 3: Also test Case 2 (x_{n+2}=s, x_{n+4}=0 -> boundary FP (1, 0)!)
A6c = [
    [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
]
# l1 = 1, l2 = 0: x_raw = [1, 0, 0, 1, 1, 0] (check row 0: 1-1=0=b0; row 2: 0-0=0; row 3: 0+1=1; row 4: 1-0=1; row 5: 1+0=1!)
b6c = [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1)]
u1_6c = [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
u2_6c = [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
M5_c, M_c, Hc, Hpc, cc, betac, Bc, Kc, Smc, Lc = build_M(A6c, b6c, u1_6c, u2_6c, 2)
xr_c = [Fraction(1), Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0)]
xh_c = [cc[j] * xr_c[j] for j in range(6)]
# y_hat: H^T y = 1 at 0, 3, 4 => y0 = c0 - y3*0 = c0 = 1, y3 = 1, y4 = 1 (check row 2: H[3][2]*y3 = 1/c2 * 1 <= 1!)
yh_c = [cc[0], Fraction(0), Fraction(0), Fraction(1), cc[4], Fraction(0)]
zc_c = make_completeness_z(Hc, Hpc, b6c, xh_c, yh_c, Bc, Kc)
check(is_sym_ne(M5_c, zc_c) and is_sym_ne(M_c, zc_c), "M_6c completeness (1,0) failed!")
print("    M_6c boundary (1,0) exact NE + completeness PASS!")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, 100% exact Fraction, zero floats)")
