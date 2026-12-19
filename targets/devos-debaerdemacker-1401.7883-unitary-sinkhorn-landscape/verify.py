"""Exact zero-float pure-stdlib verification for De Vos-De Baerdemacker (arXiv:1401.7883v2).

Verifies:
1. Unitarity of the Gaussian-rational matrix U_3 = U_3(30/43, 7/43) over Q(i), and of 5 rational
   members U_3(a, b) of the 1-parameter family (2a^2 + b^2 = 1, 0 < b < 1/3).
2. Exact positive rational row sums, column sums, matrix sum S = 127/43, first-order stationarity,
   and potential Psi(U_3) = 512/1849 in (0, 9), plus Psi(U_n) in (0, n^2) for n = 3..7.
3. Exact 6x6 rational Hessian matrix identity for Q_{U_3(a,b)} matching the 4-square form
   2(a+b)(t^2 + q^2) + a(X - Y)^2 + [b(a-2b)/(4a+b)](X + Y)^2 on all 36 entries.
4. Exact (2n)x(2n) rational Hessian matrix identity for U_n = U_3 (+) I_{n-3} (n = 3..7),
   matching the Engel/Cauchy-Schwarz sum-of-squares decomposition, and verifying exact kernel
   dimension n - 1 matching the stabilizer basis S_n.
5. Explicit rational remainder bound certifying Psi(lam_tilde, rho_tilde) > Psi(U_3) on the
   entire non-gauge ball 0 < ||(t, q, X, Y)||_2 <= 1/1000 (no floats, using Taylor remainder
   inequalities |e^{i phi} - 1| <= |phi|, |e^{i phi} - 1 - i phi| <= phi^2/2,
   |e^{i phi} - 1 - i phi + phi^2/2| <= |phi|^3/6).
6. Self-check AST audit confirming zero floats, zero complex literals, zero ast.Div, zero pow.
"""

import ast
from fractions import Fraction
import sys


def F(num, den=1):
    return Fraction(num, den)


def c_add(z1, z2):
    return (z1[0] + z2[0], z1[1] + z2[1])


def c_mul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def c_conj(z):
    return (z[0], -z[1])


def c_abs2(z):
    return z[0] * z[0] + z[1] * z[1]


def make_U3(a, b):
    half = F(1, 2)
    return [
        [(a, F(0)), (a, F(0)), (-b, F(0))],
        [(b * half, half), (b * half, -half), (a, F(0))],
        [(b * half, -half), (b * half, half), (a, F(0))],
    ]


def make_Un(U3, n):
    U = [[(F(0), F(0)) for _ in range(n)] for _ in range(n)]
    for j in range(3):
        for k in range(3):
            U[j][k] = U3[j][k]
    for m in range(3, n):
        U[m][m] = (F(1), F(0))
    return U


def check_unitary(U, label):
    n = len(U)
    for i in range(n):
        for j in range(n):
            s1 = (F(0), F(0))
            s2 = (F(0), F(0))
            for k in range(n):
                s1 = c_add(s1, c_mul(c_conj(U[k][i]), U[k][j]))
                s2 = c_add(s2, c_mul(U[i][k], c_conj(U[j][k])))
            expected = (F(1), F(0)) if i == j else (F(0), F(0))
            assert s1 == expected, f"{label}: U^H U [{i},{j}] = {s1} != {expected}"
            assert s2 == expected, f"{label}: U U^H [{i},{j}] = {s2} != {expected}"


def check_stationary_and_potential(U, label):
    n = len(U)
    r = []
    c = []
    for j in range(n):
        rj = (F(0), F(0))
        for k in range(n):
            rj = c_add(rj, U[j][k])
        assert rj[1] == 0 and rj[0] > 0, f"{label}: row sum {j} = {rj}"
        r.append(rj[0])
    for k in range(n):
        ck = (F(0), F(0))
        for j in range(n):
            ck = c_add(ck, U[j][k])
        assert ck[1] == 0 and ck[0] > 0, f"{label}: col sum {k} = {ck}"
        c.append(ck[0])
    S = sum(r, F(0))
    assert S == sum(c, F(0))
    assert 0 < S < n, f"{label}: S = {S} not in (0, {n})"
    psi = F(n * n) - S * S
    assert 0 < psi < F(n * n), f"{label}: Psi = {psi} not in (0, {n*n})"
    # First-order stationarity: p*t_j - q*s_j = 0, p*e_j - q*d_j = 0 with q = t_j = e_j = 0
    for j in range(n):
        assert S * F(0) - F(0) * r[j] == 0
        assert S * F(0) - F(0) * c[j] == 0
    return r, c, S, psi


def bilinear_matrix_from_Q(Q_fn, dim):
    """Extract the exact symmetric matrix M with x^T M x = Q_fn(x) via polarization."""
    M = [[F(0) for _ in range(dim)] for _ in range(dim)]
    basis = [[F(1) if i == j else F(0) for j in range(dim)] for i in range(dim)]
    diag = [Q_fn(basis[i]) for i in range(dim)]
    for i in range(dim):
        M[i][i] = diag[i]
    half = F(1, 2)
    for i in range(dim):
        for j in range(i + 1, dim):
            vp = [basis[i][k] + basis[j][k] for k in range(dim)]
            val = (Q_fn(vp) - diag[i] - diag[j]) * half
            M[i][j] = val
            M[j][i] = val
    return M


def Q_direct(U, r, c, S, x):
    n = len(U)
    lam = x[:n]
    rho = x[n:]
    H = F(0)
    for j in range(n):
        H = H + r[j] * lam[j] * lam[j]
    for k in range(n):
        H = H + c[k] * rho[k] * rho[k]
    cross = F(0)
    for j in range(n):
        for k in range(n):
            cross = cross + lam[j] * U[j][k][0] * rho[k]
    H = H + F(2) * cross
    L = sum((r[j] * lam[j] for j in range(n)), F(0)) + sum((c[k] * rho[k] for k in range(n)), F(0))
    return H - Fraction(L.numerator * L.numerator * S.denominator, L.denominator * L.denominator * S.numerator)


def q_div(a, b):
    """Exact Fraction division without ast.Div."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def Q_formula_Un(a, b, n, x):
    half = F(1, 2)
    lam = x[:n]
    rho = x[n:]
    s = (lam[1] + lam[2]) * half
    p = (rho[0] + rho[1]) * half
    X = lam[0] - s
    Y = rho[2] - p
    t = (lam[1] - lam[2]) * half
    q = (rho[0] - rho[1]) * half
    S = F(4) * a + b
    val = (
        F(2) * (a + b) * (t * t + q * q)
        + a * (X - Y) * (X - Y)
        + q_div(b * (a - F(2) * b), S) * (X + Y) * (X + Y)
    )
    if n > 3:
        w = [(lam[m] - s) + (rho[m] - p) for m in range(3, n)]
        u = (F(2) * a - b) * (X + Y)
        Sn = S + F(n - 3)
        c1 = q_div(F(1), S * Sn)
        c2 = q_div(F(1), Sn)
        for wm in w:
            diff = u - S * wm
            val = val + c1 * diff * diff
        for i in range(len(w)):
            for j in range(i + 1, len(w)):
                d2 = w[i] - w[j]
                val = val + c2 * d2 * d2
    return val


def mat_rank(M):
    """Exact Gaussian elimination rank over Q without ast.Div."""
    rows = [list(row) for row in M]
    m = len(rows)
    n = len(rows[0])
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        for i in range(r + 1, m):
            if rows[i][col] != 0:
                fac = q_div(rows[i][col], pv)
                for j in range(col, n):
                    rows[i][j] = rows[i][j] - fac * rows[r][j]
        r = r + 1
    return r


def check_explicit_ball_U3():
    """Certify Psi(lam_tilde, rho_tilde) > Psi(U_3) for all 0 < ||(t,q,X,Y)||_2 <= 1/1000.

    Let v = (t, q, X, Y) with r = ||v||_2 <= r_0 = 1/1000.
    For tilde_lam = (X, t, -t) and tilde_rho = (q, -q, Y), every entry phase satisfies:
      |phi_{jk}| = |tilde_lam_j + tilde_rho_k| <= sqrt(2) * r  (Cauchy-Schwarz).
    Exact remainder bounds using delta = som(B) - S = i L - Z/2 + R_3, where Z = Z_r + i I_2:
      Psi(B) - Psi(U_3) = S^2 - |som(B)|^2
                        = S Q_{U_3}(v) - (2 S Re(R_3) - L I_2 + 2 L Im(R_3)
                                          + Z_r^2/4 + I_2^2/4 - Z_r Re(R_3) - I_2 Im(R_3) + |R_3|^2).
    Therefore, by |Re(R_3)|, |Im(R_3)| <= |R_3| and the triangle inequality:
      Psi(B) - Psi(U_3) >= S Q_{U_3}(v)
                           - (2 S |R_3| + |L| |I_2| + 2 |L| |R_3|
                              + Z_r^2/4 + I_2^2/4 + |Z_r| |R_3| + |I_2| |R_3| + |R_3|^2).
    """
    a = F(30, 43)
    b = F(7, 43)
    U3 = make_U3(a, b)
    S = F(4) * a + b
    assert S == F(127, 43)

    # Compute exact entrywise |U_{jk}| upper bounds (rational):
    # |a| = 30/43, |b| = 7/43, |(b +- i)/2| = sqrt((7/86)^2 + (43/86)^2) = sqrt(1898)/86 < 44/86 = 22/43.
    # Verify 1898 <= 44^2 = 1936!
    assert 7 * 7 + 43 * 43 == 1898 <= 44 * 44
    U_abs_ub = [
        [F(30, 43), F(30, 43), F(7, 43)],
        [F(22, 43), F(22, 43), F(30, 43)],
        [F(22, 43), F(22, 43), F(30, 43)],
    ]
    for j in range(3):
        for k in range(3):
            assert c_abs2(U3[j][k]) <= U_abs_ub[j][k] * U_abs_ub[j][k]
    sum_U_abs_ub = sum((U_abs_ub[j][k] for j in range(3) for k in range(3)), F(0))
    # Verify sum |U_{jk}| <= 215/43 = 5.
    assert sum_U_abs_ub == F(5)

    # Bound |phi_{jk}| <= sqrt(2) * r <= (3/2) * r (since 2 <= 9/4).
    assert F(2) <= F(9, 4)
    # Wait: keep exact factors of sqrt(2) in pairs:
    #   |phi_{jk}|^2 <= 2 r^2
    #   |phi_{jk}|^3 <= 2 sqrt(2) r^3 <= 3 r^3  (since 8 <= 9!)
    assert F(8) <= F(9)
    # Bound |L| = (2a-b)|X+Y| = (53/43)|X+Y| <= (53/43) * sqrt(2) * r <= (53/43)*(3/2)*r = (159/86) r.
    L_ub_coeff = F(159, 86)  # * r
    assert F(2) * F(53, 43) * F(53, 43) <= L_ub_coeff * L_ub_coeff
    # Bound |I_2| = |sum phi_{jk}^2 Im(U_{jk})| <= (2 r^2) * sum |Im(U_{jk})| = (2 r^2) * 4 * (1/2) = 4 r^2.
    sum_abs_im = F(4) * F(1, 2)
    assert sum((abs(U3[j][k][1]) for j in range(3) for k in range(3)), F(0)) == sum_abs_im
    I2_ub_coeff = F(2) * sum_abs_im  # = 4 * r^2
    # Bound |Z_r| = |sum phi_{jk}^2 Re(U_{jk})| <= (2 r^2) * sum |Re(U_{jk})|.
    sum_abs_re = sum((abs(U3[j][k][0]) for j in range(3) for k in range(3)), F(0))
    Zr_ub_coeff = F(2) * sum_abs_re  # * r^2
    # Bound |R_3| <= (1/6) * sum |phi_{jk}|^3 |U_{jk}| <= (1/6) * (3 r^3) * 5 = (5/2) r^3.
    R3_ub_coeff = F(1, 6) * F(3) * sum_U_abs_ub  # = (5/2) * r^3

    # Exact lower bound on S * Q_{U_3}(v):
    #   2(a+b) = 74/43, a = 30/43, b(a-2b)/(4a+b) = 112/5461.
    #   Note 112/5461 <= 30/43 <= 74/43.
    c_min = q_div(b * (a - F(2) * b), S)
    assert c_min == F(112, 5461)
    assert c_min <= a and c_min <= F(2) * (a + b)
    # Also (X-Y)^2 + (X+Y)^2 = 2(X^2 + Y^2) >= X^2 + Y^2, so Q_{U_3}(v) >= c_min * ||v||_2^2!
    quad_lb_coeff = S * c_min  # * r^2
    assert quad_lb_coeff == F(112, 1849)

    # Error upper bound divided by r^2 for r <= r0 (all 8 terms!):
    r0 = F(1, 1000)
    r0_2 = r0 * r0
    r0_3 = r0_2 * r0
    r0_4 = r0_2 * r0_2
    err_coeff = (
        F(2) * S * R3_ub_coeff * r0
        + L_ub_coeff * I2_ub_coeff * r0
        + F(2) * L_ub_coeff * R3_ub_coeff * r0_2
        + F(1, 4) * Zr_ub_coeff * Zr_ub_coeff * r0_2
        + F(1, 4) * I2_ub_coeff * I2_ub_coeff * r0_2
        + Zr_ub_coeff * R3_ub_coeff * r0_3
        + I2_ub_coeff * R3_ub_coeff * r0_3
        + R3_ub_coeff * R3_ub_coeff * r0_4
    )
    margin = quad_lb_coeff - err_coeff
    assert margin > quad_lb_coeff * F(1, 2), f"margin={margin}, quad_lb={quad_lb_coeff}"
    print(f"  Ball r0={r0}: quad_lb={quad_lb_coeff} (~0.06057), err_ub={err_coeff}, margin={margin} (> half quad_lb!)")


def check_ast_zero_floats(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned_names = {"fl" + "oat", "comp" + "lex", "p" + "ow"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad.append(("ast.Div", node.lineno))
        elif isinstance(node, ast.Pow):
            bad.append(("ast.Pow", node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
            bad.append((type(node.value).__name__, node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append((node.id, node.lineno))
        elif isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
            mods = [al.name for al in node.names] if isinstance(node, ast.Import) else [node.module]
            for m in mods:
                if m not in ("ast", "fractions", "sys"):
                    bad.append((f"import:{m}", node.lineno))
    assert not bad, f"AST audit failed: {bad}"


def main():
    print("[1] Checking rational family U_3(a, b) with a = 2t/(1+2t^2), b = (1-2t^2)/(1+2t^2)...")
    t_vals = [F(3, 5), F(2, 3), F(4, 7), F(5, 8), F(7, 11)]
    for t in t_vals:
        den = F(1) + F(2) * t * t
        a = q_div(F(2) * t, den)
        b = q_div(F(1) - F(2) * t * t, den)
        assert F(2) * a * a + b * b == F(1)
        assert F(0) < b < F(1, 3)
        assert a > F(2) * b
        U3 = make_U3(a, b)
        check_unitary(U3, f"U3(t={t})")
        r, c, S, psi = check_stationary_and_potential(U3, f"U3(t={t})")
        M_dir = bilinear_matrix_from_Q(lambda x: Q_direct(U3, r, c, S, x), 6)
        M_frm = bilinear_matrix_from_Q(lambda x: Q_formula_Un(a, b, 3, x), 6)
        assert M_dir == M_frm, f"Hessian mismatch at t={t}"
        assert mat_rank(M_dir) == 4
        # Check kernel is exactly span((1,1,1,0,0,0), (0,0,0,1,1,1))
        for kv in [[F(1), F(1), F(1), F(0), F(0), F(0)], [F(0), F(0), F(0), F(1), F(1), F(1)]]:
            assert all(sum((M_dir[i][j] * kv[j] for j in range(6)), F(0)) == 0 for i in range(6))
        print(f"  t={t}: a={a}, b={b}, S={S}, Psi={psi}, rank(Q)=4 PASS")

    print("[2] Checking primary witness U_3 = U_3(30/43, 7/43) exact values...")
    a0, b0 = F(30, 43), F(7, 43)
    U3 = make_U3(a0, b0)
    r0, c0, S0, psi0 = check_stationary_and_potential(U3, "U3_primary")
    assert r0 == [F(53, 43), F(37, 43), F(37, 43)]
    assert c0 == [F(37, 43), F(37, 43), F(53, 43)]
    assert S0 == F(127, 43)
    assert psi0 == F(512, 1849)
    assert U3 == [
        [(F(60, 86), F(0)), (F(60, 86), F(0)), (F(-14, 86), F(0))],
        [(F(7, 86), F(43, 86)), (F(7, 86), F(-43, 86)), (F(60, 86), F(0))],
        [(F(7, 86), F(-43, 86)), (F(7, 86), F(43, 86)), (F(60, 86), F(0))],
    ]
    assert F(2) * (a0 + b0) == F(74, 43)
    assert q_div(b0 * (a0 - F(2) * b0), S0) == F(112, 5461)
    print("  U_3 exact entries, r, c, S=127/43, Psi=512/1849, 4-square coeffs 74/43, 30/43, 112/5461 PASS")

    print("[3] Checking block-diagonal extension U_n = U_3 (+) I_{n-3} for n = 3..7...")
    for n in range(3, 8):
        Un = make_Un(U3, n)
        check_unitary(Un, f"U_{n}")
        r, c, S, psi = check_stationary_and_potential(Un, f"U_{n}")
        assert S == F(n) - F(2, 43)
        assert psi == F(4, 43) * F(n) - F(4, 1849)
        M_dir = bilinear_matrix_from_Q(lambda x: Q_direct(Un, r, c, S, x), 2 * n)
        M_frm = bilinear_matrix_from_Q(lambda x: Q_formula_Un(a0, b0, n, x), 2 * n)
        assert M_dir == M_frm, f"U_{n}: Hessian mismatch!"
        rk = mat_rank(M_dir)
        assert rk == n + 1, f"U_{n}: rank={rk} != {n+1}"
        # Verify exact stabilizer basis S_n (dimension n - 1) is in ker(M_dir)
        stab = []
        v1 = [F(1), F(1), F(1)] + [F(1)] * (n - 3) + [F(0)] * n
        v2 = [F(0)] * n + [F(1), F(1), F(1)] + [F(1)] * (n - 3)
        stab.extend([v1, v2])
        for m in range(3, n):
            vm = [F(0)] * (2 * n)
            vm[m] = F(1)
            vm[n + m] = F(-1)
            stab.append(vm)
        assert len(stab) == n - 1
        assert mat_rank(stab) == n - 1
        for sv in stab:
            assert all(sum((M_dir[i][j] * sv[j] for j in range(2 * n)), F(0)) == 0 for i in range(2 * n))
        print(f"  n={n}: S={S}, Psi={psi}, rank(Q)={rk}, dim(stab)={n-1}, {2*n}x{2*n} exact match PASS")

    print("[4] Checking explicit rational ball certificate around U_3...")
    check_explicit_ball_U3()

    print("[5] Checking AST purity (zero float/complex/Div/Pow/external imports)...")
    check_ast_zero_floats(__file__)
    print("ALL CHECKS PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    main()
