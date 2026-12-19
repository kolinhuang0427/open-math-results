#!/usr/bin/env python3
"""Independent zero-float verifier for targets/gmv-1412.0969-sym-rank2to5-ne/.

Written strictly from arXiv:1412.0969v1, arXiv:1402.3350v2, and PROOF.md,
BLIND to both verify.py and notes/check-check-2.py.

Pure Python stdlib, exact int/Fraction only (zero floats, zero random).
"""

from __future__ import annotations

from fractions import Fraction
import sys


def exact_rank(mat: list[list[Fraction]]) -> int:
    rows = len(mat)
    cols = len(mat[0])
    a = [list(r) for r in mat]
    rk = 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if a[r][c] != 0), None)
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        pv = a[rk][c]
        a[rk] = [x / pv for x in a[rk]]
        for r in range(rows):
            if r != rk and a[r][c] != 0:
                f = a[r][c]
                a[r] = [a[r][j] - f * a[rk][j] for j in range(cols)]
        rk += 1
    return rk


def solve_linear_system(a_in: list[list[Fraction]], b_in: list[Fraction]) -> list[Fraction] | None:
    """Solve A x = b over Q; return unique solution if full column rank and consistent, else None."""
    m = len(a_in)
    n = len(a_in[0])
    aug = [list(a_in[r]) + [b_in[r]] for r in range(m)]
    piv_cols = []
    rk = 0
    for c in range(n):
        piv = next((r for r in range(rk, m) if aug[r][c] != 0), None)
        if piv is None:
            continue
        aug[rk], aug[piv] = aug[piv], aug[rk]
        pv = aug[rk][c]
        aug[rk] = [x / pv for x in aug[rk]]
        for r in range(m):
            if r != rk and aug[r][c] != 0:
                f = aug[r][c]
                aug[r] = [aug[r][j] - f * aug[rk][j] for j in range(n + 1)]
        piv_cols.append(c)
        rk += 1
    for r in range(rk, m):
        if aug[r][n] != 0:
            return None
    if len(piv_cols) != n:
        return None
    return [aug[i][n] for i in range(n)]


def construct_cost(A: list[list[Fraction]]) -> tuple[list[Fraction], list[Fraction]]:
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


def build_m4_m5(
    A: list[list[Fraction]],
    b: list[Fraction],
    u1: list[Fraction],
    u2: list[Fraction],
    n_gates: int,
):
    m = len(A)
    assert m == n_gates + 4
    c, beta = construct_cost(A)
    # Check lower triangular with 1s on diagonal
    for i in range(m):
        assert A[i][i] == 1
        for j in range(i + 1, m):
            assert A[i][j] == 0
    # Check T2 (P1-P4)
    for ell_idx in (1, 2):
        idx = n_gates + 2 * ell_idx - 1
        assert c[idx] == 1 and b[idx] == 1 and u1[idx] == 0 and u2[idx] == 0
        assert all(A[j][idx] == (1 if j == idx else 0) for j in range(m))
        assert A[idx][idx - 1] == 1
    # Check T3: u1, u2 linearly independent
    assert exact_rank([u1, u2]) == 2

    H = [[A[i][j] / c[j] for j in range(m)] for i in range(m)]
    v1_idx = n_gates + 1  # n + 2 (0-indexed)
    v2_idx = n_gates + 3  # n + 4 (0-indexed)
    Hp = [[H[i][j] for j in range(m)] for i in range(m)]
    for i in range(m):
        Hp[i][v1_idx] -= u1[i]
        Hp[i][v2_idx] -= u2[i]

    # X_j, B_tot, K_S
    X = [Fraction(0)] * m
    for j in range(m):
        X[j] = abs(b[j]) + abs(u1[j]) + abs(u2[j]) + 1 + sum(abs(A[j][i]) * X[i] for i in range(j))
    B_tot = 1 + sum(c[j] * X[j] + 2 * beta[j] for j in range(m))
    b_inf = max(abs(x) for x in b)
    K_S = 10 * (3 + b_inf) * B_tot + 10

    N = 2 * m + 3
    M4 = [[Fraction(0)] * N for _ in range(N)]
    # (1,2) H^T, (2,1) -H'
    for i in range(m):
        for j in range(m):
            M4[i][m + j] = H[j][i]
            M4[m + i][j] = -Hp[i][j]
    s_i, r_i, w_i = 2 * m, 2 * m + 1, 2 * m + 2
    for i in range(m):
        M4[i][s_i] = Fraction(-2)
        M4[s_i][i] = Fraction(2)
        M4[i][r_i] = Fraction(2)
        M4[r_i][i] = Fraction(-2)
        M4[m + i][s_i] = b[i] - 1
        M4[s_i][m + i] = -(b[i] - 1)
        M4[m + i][r_i] = Fraction(2)
        M4[r_i][m + i] = Fraction(-2)
    M4[s_i][r_i] = -K_S
    M4[r_i][s_i] = K_S
    M4[s_i][w_i] = Fraction(1)
    M4[w_i][s_i] = Fraction(-1)
    M4[r_i][w_i] = Fraction(-2)
    M4[w_i][r_i] = Fraction(2)

    mx_abs = max(abs(M4[i][j]) for i in range(N) for j in range(N))
    L = (mx_abs.numerator // mx_abs.denominator) + 1
    assert L > mx_abs
    S_max = max(M4[i][j] + L for i in range(N) for j in range(N))
    M5 = [[(M4[i][j] + L) / S_max for j in range(N)] for i in range(N)]
    assert all(Fraction(0) < M5[i][j] <= Fraction(1) for i in range(N) for j in range(N))

    R4 = [[M4[i][j] + M4[j][i] for j in range(N)] for i in range(N)]
    R5 = [[M5[i][j] + M5[j][i] for j in range(N)] for i in range(N)]
    assert exact_rank(R4) == 4
    assert exact_rank(R5) == 5
    return M4, M5, H, Hp, c, beta, B_tot, K_S, S_max, L


def is_sym_ne(M: list[list[Fraction]], z: list[Fraction]) -> tuple[bool, Fraction]:
    N = len(M)
    assert sum(z) == 1 and all(x >= 0 for x in z)
    Mz = [sum(M[i][j] * z[j] for j in range(N)) for i in range(N)]
    pi = sum(z[i] * Mz[i] for i in range(N))
    for i in range(N):
        if Mz[i] > pi:
            return False, pi
        if z[i] > 0 and Mz[i] != pi:
            return False, pi
    return True, pi


def build_completeness_ne(
    x_hat: list[Fraction], y_hat: list[Fraction], b: list[Fraction], K_S: Fraction
) -> list[Fraction]:
    m = len(x_hat)
    Sigma = 2 * (sum(x_hat) + sum(y_hat))
    Delta_hat = 2 * sum(x_hat) - sum((b[j] - 1) * y_hat[j] for j in range(m)) + 1
    r0 = (K_S + 1 + 2 * Delta_hat - Sigma) / (2 * K_S + 6)
    w0 = (K_S + 1 - Sigma - 2 * r0) / 2
    assert Fraction(0) < r0 < Fraction(1) and w0 > 0
    Z = sum(x_hat) + sum(y_hat) + 1 + r0 + w0
    assert Z == (K_S + 3) / 2
    return [v / Z for v in x_hat + y_hat + [Fraction(1), r0, w0]]


def test_mehta_circuit_with_dummy_gates() -> None:
    # Build a genuine 2D-Linear-FIXP circuit with 2 prepended dummy gates + 2 non-trivial gates:
    #   g1: x1 = max(0, l1)
    #   g2: x2 = max(0, l2)
    #   g3: tau1 = (1/2) l1 - (1/3) l2 + 1/2 -> inner max: x3 = max(0, 1 - tau1), outer: x4 = max(0, 1 - x3)
    #   g4: tau2 = (1/4) l1 + (1/2) l2 + 1/4 -> inner max: x5 = max(0, 1 - tau2), outer: x6 = max(0, 1 - x5)
    # Fixed point: l1 = 1/2 l1 - 1/3 l2 + 1/2, l2 = 1/4 l1 + 1/2 l2 + 1/4
    #   => 1/2 l1 + 1/3 l2 = 1/2, -1/4 l1 + 1/2 l2 = 1/4
    #   => l1 = 1/2, l2 = 3/4! (Wait: check 1/4 + 1/4 = 1/2, -1/8 + 3/8 = 1/4! Both in (0,1)!)
    n_gates = 2
    m = 6
    A = [[Fraction(1 if i == j else 0) for j in range(m)] for i in range(m)]
    A[3][2] = Fraction(1)
    A[5][4] = Fraction(1)
    b = [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 4), Fraction(1)]
    u1 = [Fraction(1), Fraction(0), Fraction(-1, 2), Fraction(0), Fraction(-1, 4), Fraction(0)]
    u2 = [Fraction(0), Fraction(1), Fraction(1, 3), Fraction(0), Fraction(-1, 2), Fraction(0)]
    # Check inner max constraints:
    #   x3 >= 1 - (1/2 l1 - 1/3 l2 + 1/2) = 1/2 - 1/2 l1 + 1/3 l2  => A x >= b + l1 u1 + l2 u2 exact!
    #   x5 >= 1 - (1/4 l1 + 1/2 l2 + 1/4) = 3/4 - 1/4 l1 - 1/2 l2  => exact!
    M4, M5, H, Hp, c, beta, B_tot, K_S, S_max, L = build_m4_m5(A, b, u1, u2, n_gates)
    l1, l2 = Fraction(1, 2), Fraction(3, 4)
    x_raw = [l1, l2, Fraction(1) - l1, l1, Fraction(1) - l2, l2]
    x_hat = [c[j] * x_raw[j] for j in range(m)]
    # Solve H^T y = 1 on support of x_hat (all positive!) -> unique y_hat!
    # Check all H' x_hat == b!
    for j in range(m):
        hx = sum(Hp[j][i] * x_hat[i] for i in range(m))
        assert hx == b[j]
    # y_hat = (H^T)^{-1} 1
    HT = [[H[j][i] for j in range(m)] for i in range(m)]
    y_hat = solve_linear_system(HT, [Fraction(1)] * m)
    assert y_hat is not None and all(y >= 0 for y in y_hat)
    z = build_completeness_ne(x_hat, y_hat, b, K_S)
    ok4, pi4 = is_sym_ne(M4, z)
    ok5, pi5 = is_sym_ne(M5, z)
    assert ok4 and ok5
    assert pi5 == (pi4 + L) / S_max
    # Check recovered fixed point
    s = z[2 * m]
    assert z[n_gates + 1] / s == l1 and z[n_gates + 3] / s == l2
    # Check (*) identity: pi4 == y^T (H - H') x
    xs = z[:m]; ys = z[m:2 * m]
    star = sum(ys[i] * (H[i][j] - Hp[i][j]) * xs[j] for i in range(m) for j in range(m))
    assert pi4 == star
    print(f"  N=15 (m=6, 2 dummy gates + 2D-Linear-FIXP FP (1/2,3/4)): rank(R4)=4, rank(R5)=5, exact NE & (*) PASS")

    # 2. Boundary fixed point (0, 0): F(l1, l2) = (max(0, l1 - 1/2), max(0, -1/2)) -> unique FP (0, 0)
    #    Check Case 1 of Lemma 4 (x_{n+2} = x_{n+4} = 0 => pi4 = 0, s=2r, w>0, delta=0)!
    b_bd = [Fraction(0), Fraction(0), Fraction(3, 2), Fraction(1), Fraction(3, 2), Fraction(1)]
    u1_bd = [Fraction(1), Fraction(0), Fraction(-1), Fraction(0), Fraction(0), Fraction(0)]
    u2_bd = [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    M4b, M5b, Hb, Hpb, cb, _, _, KSb, _, _ = build_m4_m5(A, b_bd, u1_bd, u2_bd, n_gates)
    x_raw_b = [Fraction(0), Fraction(0), Fraction(3, 2), Fraction(0), Fraction(3, 2), Fraction(0)]
    xh_b = [cb[j] * x_raw_b[j] for j in range(m)]
    # y_hat: y_2 = c_2, y_4 = c_4 (so (H^T y)_2 = y_2/c_2 = 1, (H^T y)_4 = y_4/c_4 = 1; all others 0)
    yh_b = [Fraction(0), Fraction(0), cb[2], Fraction(0), cb[4], Fraction(0)]
    for i in range(m):
        assert sum(Hb[j][i] * yh_b[j] for j in range(m)) <= Fraction(1)
        if xh_b[i] > 0:
            assert sum(Hb[j][i] * yh_b[j] for j in range(m)) == Fraction(1)
        hx = sum(Hpb[i][j] * xh_b[j] for j in range(m))
        assert hx >= b_bd[i]
        if yh_b[i] > 0:
            assert hx == b_bd[i]
    zb = build_completeness_ne(xh_b, yh_b, b_bd, KSb)
    ok4b, pi4b = is_sym_ne(M4b, zb)
    ok5b, _ = is_sym_ne(M5b, zb)
    assert ok4b and ok5b and pi4b == 0
    print(f"  N=15 Case 1 boundary FP (0, 0): rank(R4)=4, rank(R5)=5, pi4=0, exact NE PASS")


def test_exhaustive_all_supports_n11() -> None:
    # Smallest possible system: n_gates=0, m=4, N=11 (2^11 - 1 = 2047 supports)
    # Test uniqueness & soundness across ALL 2047 supports for an interior FP (1/3, 2/5)
    #   tau1 = 1/3 => b[0] = 2/3, tau2 = 2/5 => b[2] = 3/5
    m = 4
    A = [[Fraction(1 if i == j else 0) for j in range(m)] for i in range(m)]
    A[1][0] = Fraction(1)
    A[3][2] = Fraction(1)
    b = [Fraction(2, 3), Fraction(1), Fraction(3, 5), Fraction(1)]
    u1 = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    u2 = [Fraction(0), Fraction(0), Fraction(1), Fraction(0)]
    M4, M5, H, Hp, c, beta, B_tot, K_S, S_max, L = build_m4_m5(A, b, u1, u2, 0)
    N = 2 * m + 3
    nes = []
    for mask in range(1, 1 << N):
        supp = [i for i in range(N) if (mask >> i) & 1]
        # Unknowns: z_i (i in supp) and pi -> |supp| + 1 variables
        # Equations: (M4 z)_i - pi = 0 (i in supp), sum_{i in supp} z_i = 1
        eqs = [[M4[i][j] for j in supp] + [Fraction(-1)] for i in supp]
        rhs = [Fraction(0)] * len(supp)
        eqs.append([Fraction(1)] * len(supp) + [Fraction(0)])
        rhs.append(Fraction(1))
        sol = solve_linear_system(eqs, rhs)
        if sol is None:
            continue
        z_sub, pi = sol[:-1], sol[-1]
        if any(v <= 0 for v in z_sub):
            continue
        z = [Fraction(0)] * N
        for idx, i in enumerate(supp):
            z[i] = z_sub[idx]
        ok, pi_chk = is_sym_ne(M4, z)
        if ok:
            assert pi_chk == pi
            # Verify Lemma 4 conclusion!
            s, r, w = z[8], z[9], z[10]
            assert s > 0 and r > 0 and w > 0 and pi == 2 * r - s
            assert z[1] / s == Fraction(1, 6) and z[3] / s == Fraction(1, 5)
            nes.append(z)
    assert len(nes) == 1, f"Expected unique NE, got {len(nes)}"
    print(f"  N=11 exhaustive all 2047 supports (interior FP (1/6, 1/5)): UNIQUE exact NE, s,r,w>0, delta=0 PASS")


def main() -> int:
    print("Independent zero-float check for targets/gmv-1412.0969-sym-rank2to5-ne/")
    test_mehta_circuit_with_dummy_gates()
    test_exhaustive_all_supports_n11()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
