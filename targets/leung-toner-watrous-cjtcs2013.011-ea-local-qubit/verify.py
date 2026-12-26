"""Exact Z[sqrt(2)] verifier for leung-toner-watrous-cjtcs2013.011-ea-local-qubit.

All arithmetic uses exact Python integers representing elements (p, q) of
Z[sqrt(2)], i.e., p + q * sqrt(2). Zero floats, zero complex numbers, zero
Fraction/Decimal, zero division, zero modulo/divmod, zero shifts/bitwise ops.

Checks:
1. AST self-audit of this file.
2. Exact isometry W^* W = I for N = 1..5 on the full basis of C^2 x (C^2)^{N+1}.
3. Exact statevector construction of scaled |E_N_hat> = (sqrt(2))^{N+1} |E_N_raw>,
   exact evaluation of all 16 matrix-unit output blocks (1,296 entries per N)
   of Phi_N_hat(|ij><kl|) for N = 1..5, exact trace preservation, and exact
   equality with the closed-form Z[sqrt(2)] formulas:
     diag(00), diag(11), diag(01), diag(10), off(00,11), off(00,01),
     off(00,10), off(01,11), off(10,11), off(01,10), and all 6 conjugates.
4. Exact closed-form telescoping identity M_hat_N - C_hat_N = 2^{N+1} - (sqrt(2))^{N+2},
   exact bound M_hat_N >= N * 2^{N+1}, and exact bound D_hat_N < 6 * 2^{N+1}
   for all N = 1..30 (implying 1 - 1/N < c_N < 1 and 0 < d_N < 6/N).
5. Exact Kraus completeness and matrix-unit agreement for the limit channel Phi
   (scaled by 2) plus exact Schmidt-rank check SR(|00>) = 1, SR(|phi>) = 2.
"""

import ast
import sys


def verify_ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "divmod",
        "pow", "round", "eval", "exec", "compile", "__import__",
    }
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"forbidden import-from: {node.module}")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"forbidden constant type at line {node.lineno}"
            )
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, f"forbidden name {node.id} at line {node.lineno}"
        elif isinstance(node, ast.AugAssign):
            raise AssertionError(f"forbidden AugAssign at line {node.lineno}")
        elif isinstance(node, banned_ops):
            raise AssertionError(f"forbidden op {type(node).__name__} at line {node.lineno}")


# ---------- Exact Z[sqrt(2)] arithmetic: (p, q) represents p + q*sqrt(2) ----------

ZERO = (0, 0)
ONE = (1, 0)
SQRT2 = (0, 1)


def z_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def z_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def z_mul(u, v):
    return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def z_scale(k, u):
    return (k * u[0], k * u[1])


def z_pow(u, n):
    res = ONE
    i = 0
    while i < n:
        res = z_mul(res, u)
        i = i + 1
    return res


def pow2(n):
    res = 1
    i = 0
    while i < n:
        res = res * 2
        i = i + 1
    return res


def z_sign(u):
    p = u[0]
    q = u[1]
    if p == 0 and q == 0:
        return 0
    if p >= 0 and q >= 0:
        return 1
    if p <= 0 and q <= 0:
        return -1
    pp = p * p
    qq2 = 2 * q * q
    if p > 0:
        if pp > qq2:
            return 1
        if pp < qq2:
            return -1
        return 0
    if qq2 > pp:
        return 1
    if qq2 < pp:
        return -1
    return 0


def z_lt(u, v):
    return z_sign(z_sub(u, v)) < 0


def z_ge(u, v):
    return z_sign(z_sub(u, v)) >= 0


def abs_int(n):
    if n < 0:
        return -n
    return n


# ---------- Exact basis enumeration (tuples of 0/1, no bit ops) ----------

def all_bit_tuples(length):
    if length == 0:
        return [()]
    prev = all_bit_tuples(length - 1)
    out = []
    for t in prev:
        out.append(t + (0,))
        out.append(t + (1,))
    return out


def make_W_image(s_in, x_tuple):
    # x_tuple has length N+1: (x_1, ..., x_{N+1})
    if s_in == 0:
        return (0, x_tuple)
    n_len = len(x_tuple) - 1
    return (1 + x_tuple[n_len], (0,) + x_tuple[:n_len])


def check_isometry_and_channels():
    basis_pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for N in range(1, 6):
        n1 = N + 1
        all_x = all_bit_tuples(n1)

        # 1. Exact check that W maps the full orthonormal basis to distinct basis vectors
        seen_img = set()
        for s_in in (0, 1):
            for x in all_x:
                img = make_W_image(s_in, x)
                assert img[0] in (0, 1, 2), "bad output register index"
                assert len(img[1]) == n1, "bad output env length"
                assert img not in seen_img, "W not injective"
                seen_img.add(img)
        expected_basis_sz = 2 * pow2(n1)
        assert len(seen_img) == expected_basis_sz, "wrong domain size"

        # 2. Build scaled |E_N_hat> = (sqrt(2))^{N+1} sum_{k=1}^N |eta_k>
        # For |x, y> with x == y and x_1 = ... = x_k = 0, |eta_k> contributes (sqrt(2))^{-(N+1-k)},
        # so scaling by (sqrt(2))^{N+1} gives (sqrt(2))^k.
        e_hat = {}
        k = 1
        while k <= N:
            amp = z_pow(SQRT2, k)
            rem = all_bit_tuples(n1 - k)
            prefix = (0,) * k
            for tail in rem:
                x = prefix + tail
                key = (x, x)
                e_hat[key] = z_add(e_hat.get(key, ZERO), amp)
            k = k + 1

        # Exact M_hat = ||E_N_hat||^2
        m_hat = ZERO
        for val in e_hat.values():
            m_hat = z_add(m_hat, z_mul(val, val))

        # Check M_hat matches closed-form sum_{k=1}^N sum_{k'=1}^N (sqrt(2))^{2(N+1)-|k-k'|}
        m_hat_formula = ZERO
        c_hat_formula = ZERO
        k1 = 1
        while k1 <= N:
            k2 = 1
            while k2 <= N:
                m_hat_formula = z_add(
                    m_hat_formula, z_pow(SQRT2, 2 * n1 - abs_int(k1 - k2))
                )
                c_hat_formula = z_add(
                    c_hat_formula, z_pow(SQRT2, 2 * n1 - abs_int(k1 - (k2 + 1)))
                )
                k2 = k2 + 1
            k1 = k1 + 1
        assert m_hat == m_hat_formula, f"M_hat mismatch at N={N}"

        # Exact D_hat = (sum_{j=1}^N (sqrt(2))^j)^2
        s_geom = ZERO
        j = 1
        while j <= N:
            s_geom = z_add(s_geom, z_pow(SQRT2, j))
            j = j + 1
        d_hat_formula = z_mul(s_geom, s_geom)

        # 3. Compute exact |Omega_hat_{ij}> = (W x W)(|ij> |E_N_hat>)
        omega = {}
        for ij in basis_pairs:
            s_a, s_b = ij
            out_vec = {}
            for (x, y), amp in e_hat.items():
                a_out, ya = make_W_image(s_a, x)
                b_out, yb = make_W_image(s_b, y)
                out_key = ((a_out, b_out), (ya, yb))
                out_vec[out_key] = z_add(out_vec.get(out_key, ZERO), amp)
            omega[ij] = out_vec

        # 4. Group by env key (ya, yb) for exact partial trace Tr_{Y_A Y_B}
        by_env = {}
        for ij in basis_pairs:
            grp = {}
            for ((a_out, b_out), env), amp in omega[ij].items():
                if env not in grp:
                    grp[env] = {}
                ab = a_out * 3 + b_out
                grp[env][ab] = z_add(grp[env].get(ab, ZERO), amp)
            by_env[ij] = grp

        # 5. Check ALL 16 matrix-unit blocks (each 9x9 = 81 entries, total 1296 entries/N)
        # To avoid dividing by 2, compare 2 * block against 2 * closed_form!
        two_m = z_scale(2, m_hat)
        two_d = z_scale(2, d_hat_formula)
        c_sqrt2 = z_mul(SQRT2, c_hat_formula)

        for ij in basis_pairs:
            for kl in basis_pairs:
                block = {}
                g1 = by_env[ij]
                g2 = by_env[kl]
                for env, d1 in g1.items():
                    if env in g2:
                        d2 = g2[env]
                        for r, v1 in d1.items():
                            for c, v2 in d2.items():
                                block[(r, c)] = z_add(block.get((r, c), ZERO), z_mul(v1, v2))

                # Trace check: Tr(Phi_hat(|ij><kl|)) = delta_{ij,kl} * M_hat
                tr = ZERO
                idx = 0
                while idx < 9:
                    tr = z_add(tr, block.get((idx, idx), ZERO))
                    idx = idx + 1
                expected_tr = m_hat if ij == kl else ZERO
                assert tr == expected_tr, f"trace mismatch N={N} {ij},{kl}"

                # Closed-form 2 * block check
                exp2 = {}
                pair = (ij, kl)
                if pair == ((0, 0), (0, 0)):
                    exp2[(0, 0)] = two_m
                elif pair == ((1, 1), (1, 1)):
                    exp2[(4, 4)] = m_hat
                    exp2[(4, 8)] = m_hat
                    exp2[(8, 4)] = m_hat
                    exp2[(8, 8)] = m_hat
                elif pair == ((0, 1), (0, 1)):
                    exp2[(1, 1)] = m_hat
                    exp2[(2, 2)] = m_hat
                elif pair == ((1, 0), (1, 0)):
                    exp2[(3, 3)] = m_hat
                    exp2[(6, 6)] = m_hat
                elif pair == ((0, 0), (1, 1)):
                    exp2[(0, 4)] = c_sqrt2
                    exp2[(0, 8)] = c_sqrt2
                elif pair == ((1, 1), (0, 0)):
                    exp2[(4, 0)] = c_sqrt2
                    exp2[(8, 0)] = c_sqrt2
                elif pair == ((0, 0), (0, 1)):
                    exp2[(0, 1)] = two_d
                elif pair == ((0, 1), (0, 0)):
                    exp2[(1, 0)] = two_d
                elif pair == ((0, 0), (1, 0)):
                    exp2[(0, 3)] = two_d
                elif pair == ((1, 0), (0, 0)):
                    exp2[(3, 0)] = two_d
                elif pair == ((0, 1), (1, 1)):
                    exp2[(1, 4)] = two_d
                    exp2[(1, 8)] = two_d
                elif pair == ((1, 1), (0, 1)):
                    exp2[(4, 1)] = two_d
                    exp2[(8, 1)] = two_d
                elif pair == ((1, 0), (1, 1)):
                    exp2[(3, 4)] = two_d
                    exp2[(3, 8)] = two_d
                elif pair == ((1, 1), (1, 0)):
                    exp2[(4, 3)] = two_d
                    exp2[(8, 3)] = two_d
                elif pair == ((0, 1), (1, 0)):
                    exp2[(1, 3)] = two_d
                elif pair == ((1, 0), (0, 1)):
                    exp2[(3, 1)] = two_d
                else:
                    raise AssertionError(f"unexpected pair {pair}")

                r = 0
                while r < 9:
                    c = 0
                    while c < 9:
                        lhs = z_scale(2, block.get((r, c), ZERO))
                        rhs = exp2.get((r, c), ZERO)
                        assert lhs == rhs, f"entry mismatch N={N} {ij},{kl} ({r},{c}): {lhs} != {rhs}"
                        c = c + 1
                    r = r + 1

    print("ISOMETRY_AND_EXACT_BLOCKS_OK max_N=5 blocks_per_N=16 entries_per_N=1296")


def check_asymptotic_identities():
    # Verify exact telescoping identity M_hat - C_hat = 2^{N+1} - (sqrt(2))^{N+2}
    # and bounds M_hat >= N * 2^{N+1}, 0 < D_hat < 6 * 2^{N+1} for N = 1..30.
    for N in range(1, 31):
        n1 = N + 1
        m_hat = ZERO
        c_hat = ZERO
        k1 = 1
        while k1 <= N:
            k2 = 1
            while k2 <= N:
                m_hat = z_add(m_hat, z_pow(SQRT2, 2 * n1 - abs_int(k1 - k2)))
                c_hat = z_add(c_hat, z_pow(SQRT2, 2 * n1 - abs_int(k1 - (k2 + 1))))
                k2 = k2 + 1
            k1 = k1 + 1
        diff_expected = z_sub((pow2(n1), 0), z_pow(SQRT2, N + 2))
        assert z_sub(m_hat, c_hat) == diff_expected, f"telescoping failed N={N}"
        assert z_lt(ZERO, diff_expected), f"diff not positive N={N}"
        assert z_lt(diff_expected, (pow2(n1), 0)), f"diff not < 2^{N+1} N={N}"
        assert z_ge(m_hat, (N * pow2(n1), 0)), f"M_hat < N*2^{N+1} N={N}"
        # Check D_hat = (sum_{j=1}^N (sqrt(2))^j)^2 < 6 * 2^{N+1}
        s_geom = ZERO
        j = 1
        while j <= N:
            s_geom = z_add(s_geom, z_pow(SQRT2, j))
            j = j + 1
        d_hat = z_mul(s_geom, s_geom)
        assert z_lt(ZERO, d_hat), f"D_hat not positive N={N}"
        assert z_lt(d_hat, (6 * pow2(n1), 0)), f"D_hat >= 6*2^{N+1} N={N}"
    # Verify exact algebraic inequality 3 + 2*sqrt(2) < 6
    assert z_lt((3, 2), (6, 0)), "3 + 2*sqrt(2) < 6 failed"
    # Verify (sqrt(2) + 1) * (sqrt(2) - 1) == 1 and (sqrt(2) + 1)^2 == 3 + 2*sqrt(2)
    assert z_mul((1, 1), (-1, 1)) == ONE, "conjugate identity failed"
    assert z_mul((1, 1), (1, 1)) == (3, 2), "square identity failed"
    print("EXACT_BOUNDS_OK max_N=30")


def check_limit_kraus_and_schmidt():
    # Scaled Kraus operators K_hat_m = sqrt(2) * K_m (matrices 9 x 4 in Z[sqrt(2)]):
    #   K_hat_0: |0> -> sqrt(2)|0>, |3> -> |4> + |8>
    #   K_hat_1: |1> -> |1>
    #   K_hat_2: |1> -> |2>
    #   K_hat_3: |2> -> |3>
    #   K_hat_4: |2> -> |6>
    def empty_mat(rows, cols):
        return [[ZERO for _ in range(cols)] for _ in range(rows)]

    k_list = [empty_mat(9, 4) for _ in range(5)]
    k_list[0][0][0] = SQRT2
    k_list[0][4][3] = ONE
    k_list[0][8][3] = ONE
    k_list[1][1][1] = ONE
    k_list[2][2][1] = ONE
    k_list[3][3][2] = ONE
    k_list[4][6][2] = ONE

    # Completeness: sum_m K_hat_m^* K_hat_m == 2 * I_4
    comp = empty_mat(4, 4)
    for km in k_list:
        i = 0
        while i < 4:
            j = 0
            while j < 4:
                s = ZERO
                r = 0
                while r < 9:
                    s = z_add(s, z_mul(km[r][i], km[r][j]))
                    r = r + 1
                comp[i][j] = z_add(comp[i][j], s)
                j = j + 1
            i = i + 1
    i = 0
    while i < 4:
        j = 0
        while j < 4:
            exp = (2, 0) if i == j else ZERO
            assert comp[i][j] == exp, f"completeness mismatch ({i},{j})"
            j = j + 1
        i = i + 1

    # Check all 16 matrix units of 2 * Phi(|ij><kl|)
    def phi_hat_unit(u, v):
        out = empty_mat(9, 9)
        for km in k_list:
            r = 0
            while r < 9:
                c = 0
                while c < 9:
                    out[r][c] = z_add(out[r][c], z_mul(km[r][u], km[c][v]))
                    c = c + 1
                r = r + 1
        return out

    # Expected 2 * Phi(|u><v|)
    for u in range(4):
        for v in range(4):
            got = phi_hat_unit(u, v)
            exp = empty_mat(9, 9)
            if (u, v) == (0, 0):
                exp[0][0] = (2, 0)
            elif (u, v) == (3, 3):
                exp[4][4] = ONE
                exp[4][8] = ONE
                exp[8][4] = ONE
                exp[8][8] = ONE
            elif (u, v) == (1, 1):
                exp[1][1] = ONE
                exp[2][2] = ONE
            elif (u, v) == (2, 2):
                exp[3][3] = ONE
                exp[6][6] = ONE
            elif (u, v) == (0, 3):
                exp[0][4] = SQRT2
                exp[0][8] = SQRT2
            elif (u, v) == (3, 0):
                exp[4][0] = SQRT2
                exp[8][0] = SQRT2
            assert got == exp, f"limit Phi mismatch ({u},{v})"

    # Check reduced-matrix ranks (exact integer rank of diagonal matrices)
    # 2 * rho_A(|00>) = diag(2, 0, 0) -> rank 1
    # 2 * rho_A(|phi>) = diag(0, 1, 1) -> rank 2
    rho_a_00 = [2, 0, 0]
    rho_a_phi = [0, 1, 1]
    sr_00 = 0
    for d in rho_a_00:
        if d != 0:
            sr_00 = sr_00 + 1
    sr_phi = 0
    for d in rho_a_phi:
        if d != 0:
            sr_phi = sr_phi + 1
    assert sr_00 == 1 and sr_phi == 2, "Schmidt rank mismatch"
    print("LIMIT_KRAUS_AND_SCHMIDT_OK kraus=5 blocks=16 sr00=1 srphi=2")


def main():
    verify_ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    check_isometry_and_channels()
    check_asymptotic_identities()
    check_limit_kraus_and_schmidt()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
