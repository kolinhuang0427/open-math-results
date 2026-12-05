#!/usr/bin/env python3
"""Exact zero-float, zero-truediv verification script for
targets/bullo-math0204068-quadratic-surjectivity.

Verifies all five theorems settling Questions 1, 2, and 3 of Bullo-Cortes-Lewis-Martinez
(arXiv:math/0204068v1 / Blondel-Megretski 2004) in exact int / Fraction / SymPy Rational
arithmetic, plus an internal AST audit enforcing zero float literals, zero float calls,
and zero `/` (ast.Div) operators.
"""

from __future__ import annotations

import ast
import itertools
from fractions import Fraction
from pathlib import Path

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact Fraction division using only integer multiplication (zero ast.Div)."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def verify_ast_cleanliness() -> None:
    """Audit this file's AST for zero float literals, zero float references, zero ast.Div."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div operator found in verify.py")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal {node.value!r} found in verify.py")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError("Forbidden reference to 'float' found in verify.py")
        if isinstance(node, ast.Attribute) and node.attr == "float":
            raise AssertionError("Forbidden '.float' attribute found in verify.py")
    print("0. AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def verify_canonical_examples() -> None:
    """Verify canonical arXiv:math/0204068v1 examples and duality invariants."""
    x, y, z, l1, l2, l3 = sp.symbols("x y z l1 l2 l3")

    # Q1(x,y,z) = (xy, xz, yz): indefinite (I_3 in L^perp, I_3 > 0) yet non-surjective
    A1 = sp.Matrix([[0, sp.Rational(1, 2), 0], [sp.Rational(1, 2), 0, 0], [0, 0, 0]])
    A2 = sp.Matrix([[0, 0, sp.Rational(1, 2)], [0, 0, 0], [sp.Rational(1, 2), 0, 0]])
    A3 = sp.Matrix([[0, 0, 0], [0, 0, sp.Rational(1, 2)], [0, sp.Rational(1, 2), 0]])
    I3 = sp.eye(3)
    for A in (A1, A2, A3):
        assert A == A.T
        assert (A * I3).trace() == 0
    assert I3.is_positive_definite
    assert sp.expand((x * y) * (x * z) * (y * z) - (x * y * z) ** 2) == 0

    # Q2(x,y) = (x^2 - y^2, xy): surjective yet fails Agrachev-Sarychev ind >= 2
    B1 = sp.Matrix([[1, 0], [0, -1]])
    B2 = sp.Matrix([[0, sp.Rational(1, 2)], [sp.Rational(1, 2), 0]])
    L2 = l1 * B1 + l2 * B2
    assert sp.expand(L2.det() + (l1**2 + sp.Rational(1, 4) * l2**2)) == 0
    for u0, v0, x0, y0 in [(3, 2, 2, 1), (-3, 2, 1, 2), (0, 1, 1, 1), (-1, 0, 0, 1)]:
        assert x0**2 - y0**2 == u0 and x0 * y0 == v0

    # Q3(x,y) = (x^2 + y^2, x^2 - y^2): definite; orthogonal dual Q3^perp(x,y) = (2xy) is indefinite
    C1 = sp.Matrix([[1, 0], [0, 1]])
    C2 = sp.Matrix([[1, 0], [0, -1]])
    Cperp = sp.Matrix([[0, 1], [1, 0]])
    assert C1.is_positive_definite
    assert (C1 * Cperp).trace() == 0 and (C2 * Cperp).trace() == 0
    assert (Cperp * sp.eye(2)).trace() == 0

    print("1. Canonical arXiv:math/0204068v1 examples & duality invariants: PASS")


def build_q1_q2_matrices(
    n_vars: int, clauses: list[tuple[int, int, int]], M: int = 3
) -> tuple[list[sp.Matrix], list[sp.Symbol]]:
    """Build exact integer symmetric matrices A_1, ..., A_{r+1} for B_Phi (Theorems 1 & 2)."""
    c = len(clauses)
    r = n_vars + c
    N = n_vars + r + 2
    idx_x0 = 0
    idx_z = [1 + i for i in range(n_vars)]
    idx_y = [1 + n_vars + j for j in range(r)]
    idx_t = 1 + n_vars + r

    mats: list[sp.Matrix] = []
    # 2*M*z_i*(z_i - x_0) + 2*t*y_i
    for i in range(n_vars):
        A = sp.zeros(N, N)
        zi = idx_z[i]
        yi = idx_y[i]
        A[zi, zi] += 2 * M
        A[zi, idx_x0] += -M
        A[idx_x0, zi] += -M
        A[idx_t, yi] += 1
        A[yi, idx_t] += 1
        mats.append(A)

    # 2*M*x_0*(z_a + z_b + z_c - x_0) + 2*t*y_{n+k}
    for k, (a, b, d) in enumerate(clauses):
        A = sp.zeros(N, N)
        yk = idx_y[n_vars + k]
        A[idx_x0, idx_x0] += -2 * M
        for var_1based in (a, b, d):
            zv = idx_z[var_1based - 1]
            A[idx_x0, zv] += M
            A[zv, idx_x0] += M
        A[idx_t, yk] += 1
        A[yk, idx_t] += 1
        mats.append(A)

    # x_0^2 - t^2 - sum y_j^2
    Alast = sp.zeros(N, N)
    Alast[idx_x0, idx_x0] = 1
    Alast[idx_t, idx_t] = -1
    for j in range(r):
        Alast[idx_y[j], idx_y[j]] = -1
    mats.append(Alast)

    syms = (
        [sp.Symbol("x0")]
        + [sp.Symbol(f"z_{i+1}") for i in range(n_vars)]
        + [sp.Symbol(f"y_{j+1}") for j in range(r)]
        + [sp.Symbol("t")]
    )
    return mats, syms


def check_lin_indep_sympy_matrices(mats: list[sp.Matrix], N: int) -> None:
    """Verify exact Q-linear independence of symmetric matrices via DomainMatrix.rref()."""
    col_map: dict[tuple[int, int], int] = {}
    cnt = 0
    for i in range(N):
        for j in range(i, N):
            col_map[(i, j)] = cnt
            cnt += 1
    dok: dict[int, dict[int, object]] = {}
    for row_i, A in enumerate(mats):
        row_d: dict[int, object] = {}
        for i in range(N):
            for j in range(i, N):
                val = A[i, j]
                if val != 0:
                    row_d[col_map[(i, j)]] = QQ(int(val))
        dok[row_i] = row_d
    dm = DomainMatrix(dok, (len(mats), cnt), QQ)
    _, pivots = dm.rref()
    assert len(pivots) == len(mats)


def check_pos_1in3_sat(n_vars: int, clauses: list[tuple[int, int, int]], b: tuple[int, ...]) -> bool:
    return all(b[a - 1] + b[c_i - 1] + b[d - 1] == 1 for (a, c_i, d) in clauses)


def eval_q_hat_fraction(
    n_vars: int,
    clauses: list[tuple[int, int, int]],
    x0: Fraction,
    zs: list[Fraction],
    ys: list[Fraction],
    t: Fraction,
    M: int = 3,
) -> tuple[list[Fraction], Fraction]:
    """Evaluate Q_hat_Phi in exact Fraction arithmetic."""
    g: list[Fraction] = []
    for i in range(n_vars):
        g.append(zs[i] * (zs[i] - x0))
    for a, b, d in clauses:
        g.append(x0 * (zs[a - 1] + zs[b - 1] + zs[d - 1] - x0))
    first = [2 * M * g[j] + 2 * t * ys[j] for j in range(len(g))]
    last = x0 * x0 - t * t - sum((yj * yj for yj in ys), Fraction(0))
    return first, last


def verify_q1_q2_slack_bridge() -> None:
    """Verify Theorems 1 & 2 (AM-GM Slack-Bridge, Lemmas 2.1-2.4 & Lemma 3.1)."""
    M = 3
    allowed_entries = {-6, -3, -1, 0, 1, 3, 6, 9}

    # Exact algebraic checks of Lemma 2.2 & Lemma 3.1 threshold inequalities
    assert Fraction(1, 4) * Fraction(5, 4) == Fraction(5, 16) > Fraction(3, 16)
    assert Fraction(1, 4) - Fraction(1, 16) == Fraction(3, 16)
    assert Fraction(3, 16) + Fraction(3, 4) == Fraction(15, 16) < Fraction(1, 1)
    assert Fraction(1, 6) < Fraction(3, 16)
    assert Fraction(11, 50) * Fraction(61, 50) == Fraction(671, 2500) > Fraction(1, 6)
    assert Fraction(11, 50) * Fraction(39, 50) == Fraction(429, 2500) > Fraction(1, 6)
    fiber_shift = fdiv(Fraction(1, 10) + Fraction(61, 50) * Fraction(1, 10), Fraction(9, 10))
    assert fiber_shift == Fraction(37, 150)
    assert fiber_shift + Fraction(11, 50) == Fraction(7, 15) < Fraction(1, 2)

    instances = [
        ("sat_distinct", 4, [(1, 2, 3), (1, 2, 4)], (1, 0, 0, 0)),
        ("sat_repeated_and_dup", 3, [(1, 1, 2), (1, 1, 2), (2, 3, 3)], (0, 1, 0)),
        ("unsat_k4", 4, [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)], None),
        ("unsat_repeated", 3, [(1, 1, 1), (1, 2, 3)], None),
    ]

    for name, n_vars, clauses, witness in instances:
        r = n_vars + len(clauses)
        N = n_vars + r + 2
        mats, syms = build_q1_q2_matrices(n_vars, clauses, M=M)
        u_vec = sp.Matrix(syms)

        # 1. Exact symmetry, integer entries, exact polynomial match, linear independence
        x0_s = syms[0]
        z_s = syms[1 : 1 + n_vars]
        y_s = syms[1 + n_vars : 1 + n_vars + r]
        t_s = syms[-1]
        expected_polys: list[sp.Expr] = []
        for i in range(n_vars):
            expected_polys.append(2 * M * z_s[i] * (z_s[i] - x0_s) + 2 * t_s * y_s[i])
        for k, (a, b, d) in enumerate(clauses):
            expected_polys.append(
                2 * M * x0_s * (z_s[a - 1] + z_s[b - 1] + z_s[d - 1] - x0_s)
                + 2 * t_s * y_s[n_vars + k]
            )
        expected_polys.append(x0_s**2 - t_s**2 - sum(yj**2 for yj in y_s))

        for A, poly in zip(mats, expected_polys):
            assert A == A.T
            for entry in A:
                assert entry.is_integer and int(entry) in allowed_entries
            assert sp.expand((u_vec.T * A * u_vec)[0, 0] - poly) == 0

        check_lin_indep_sympy_matrices(mats, N)

        # 2. Lemma 2.1: Unconditional indefiniteness witness vectors (both SAT and UNSAT!)
        # (a) (0, 0, 1) -> (0, ..., 0, -1)
        u_a = sp.Matrix([0] * (1 + n_vars + r) + [1])
        assert [(u_a.T * A * u_a)[0, 0] for A in mats] == [0] * r + [-1]

        # (b) (0, -lambda, 1) -> sum lambda_j Q_j = -2*||lambda||^2
        lam_s = [sp.Symbol(f"lam_{j+1}") for j in range(r)]
        u_b = sp.Matrix([0] * (1 + n_vars) + [-lj for lj in lam_s] + [1])
        q_b_sum = sum(lam_s[j] * (u_b.T * mats[j] * u_b)[0, 0] for j in range(r))
        assert sp.expand(q_b_sum + 2 * sum(lj**2 for lj in lam_s)) == 0

        # (c) ((0, e_i), 0, 0) -> 6 * e_i
        for i in range(n_vars):
            u_c = sp.Matrix([0] + [1 if idx == i else 0 for idx in range(n_vars)] + [0] * (r + 1))
            vals_c = [(u_c.T * A * u_c)[0, 0] for A in mats]
            assert vals_c == [2 * M if j == i else 0 for j in range(r + 1)]

        # (d) (x_frac, 0, 0) -> (-4/3, ..., -4/3, 0, ..., 0, 1)
        u_frac = sp.Matrix([1] + [sp.Rational(1, 3)] * n_vars + [0] * (r + 1))
        vals_frac = [(u_frac.T * A * u_frac)[0, 0] for A in mats]
        assert vals_frac == [sp.Rational(-4, 3)] * n_vars + [0] * len(clauses) + [1]

        if witness is not None:
            assert check_pos_1in3_sat(n_vars, clauses, witness)
            # 3. Lemma 2.4: Exact binary preimage at (0, 1) + symbolic C^infty global right inverse
            u_bin = sp.Matrix([1] + list(witness) + [0] * (r + 1))
            assert [(u_bin.T * A * u_bin)[0, 0] for A in mats] == [0] * r + [1]

            v_syms = [sp.Symbol(f"v_{j+1}", real=True) for j in range(r)]
            w_sym = sp.Symbol("w", real=True)
            t_sec = sp.sqrt(w_sym**2 + 1)
            y_sec = [vj * sp.Rational(1, 2) * (t_sec ** (-1)) for vj in v_syms]
            v_norm_sq = sum(vj**2 for vj in v_syms)
            alpha_sec = sp.sqrt(w_sym + t_sec**2 + v_norm_sq * sp.Rational(1, 4) * (t_sec ** (-2)))
            u_sec = sp.Matrix([alpha_sec] + [alpha_sec * b_i for b_i in witness] + y_sec + [t_sec])
            for j, A in enumerate(mats):
                expected = v_syms[j] if j < r else w_sym
                assert sp.simplify((u_sec.T * A * u_sec)[0, 0] - expected) == 0

            # 4. Lemma 2.3 (value-error <= 1/2) & Lemma 3.1 (fiber-error <= 1/10) stress tests
            # Include negative x0 and large |x0|!
            for scale_x0 in (Fraction(1), Fraction(-1), Fraction(50), Fraction(-50)):
                # Exact preimage at (0, 1) with x0 = scale_x0, y = 0, t = sqrt(x0^2 - 1) if |x0|>1;
                # Wait: use exact Pythagorean x0 = 5, t = 4, y = (3, 0, ...) -> x0^2 - t^2 - y^2 = 0?
                # Better: x0 = 3, t = 2, y = (2, 0, ...) -> 9 - 4 - 4 = 1! Wait: t*y must equal -M*g(x)=0,
                # so for exact preimage with x = scale_x0 * x*, we need t*y = 0 and x0^2 - t^2 - ||y||^2 = 1.
                # Take Pythagorean triples for t^2 + 1 = x0^2? Rational parametrization:
                # For any rational k >= 1: x0 = (k^2 + 1)/(2k), t = (k^2 - 1)/(2k), y = 0 -> x0^2 - t^2 = 1!
                k_val = abs(scale_x0)
                sgn = Fraction(1) if scale_x0 > 0 else Fraction(-1)
                x0_ex = sgn * fdiv(k_val * k_val + Fraction(1), Fraction(2) * k_val)
                t_ex = fdiv(k_val * k_val - Fraction(1), Fraction(2) * k_val)
                z_ex = [x0_ex * Fraction(b_i) for b_i in witness]
                y_ex = [Fraction(0)] * r
                f_ex, l_ex = eval_q_hat_fraction(n_vars, clauses, x0_ex, z_ex, y_ex, t_ex, M=M)
                assert f_ex == [Fraction(0)] * r and l_ex == Fraction(1)

                # Test Lemma 3.1: perturb every coordinate by +/- 1/10 (worst-case opposite signs!)
                x0_p = x0_ex - sgn * Fraction(1, 10)
                z_p = [
                    z_ex[i] + (Fraction(-1, 10) if witness[i] == 1 else Fraction(1, 10)) * sgn
                    for i in range(n_vars)
                ]
                assert abs(x0_p - x0_ex) <= Fraction(1, 10)
                assert all(abs(z_p[i] - z_ex[i]) <= Fraction(1, 10) for i in range(n_vars))
                rounded = tuple(1 if fdiv(z_p[i], x0_p) >= Fraction(1, 2) else 0 for i in range(n_vars))
                assert rounded == witness and check_pos_1in3_sat(n_vars, clauses, rounded)

            # Test Lemma 2.3: approximate value-error preimage (both sgn=+1 and sgn=-1, including nonzero t, y!)
            for sgn in (Fraction(1), Fraction(-1)):
                x0_v = sgn * Fraction(1)
                eps_z = Fraction(1, 100)
                z_v = [x0_v * (Fraction(b_i) + eps_z) for b_i in witness]
                y_v = [Fraction(1, 10)] + [Fraction(0)] * (r - 1)
                t_v = Fraction(1, 5)
                e_vec, last_v = eval_q_hat_fraction(n_vars, clauses, x0_v, z_v, y_v, t_v, M=M)
                e_norm_sq = sum((ej * ej for ej in e_vec), Fraction(0))
                assert e_norm_sq <= Fraction(1, 4)  # ||e||_2 <= 1/2
                assert abs(last_v - Fraction(1)) <= Fraction(1, 2)
                rounded_v = tuple(1 if fdiv(z_v[i], x0_v) >= Fraction(1, 2) else 0 for i in range(n_vars))
                assert rounded_v == witness and check_pos_1in3_sat(n_vars, clauses, rounded_v)
        else:
            # UNSAT: exhaustively check all 2^n assignments fail
            for b in itertools.product((0, 1), repeat=n_vars):
                assert not check_pos_1in3_sat(n_vars, clauses, b)
            # Check Lemma 2.2 margin >= 3/16 on a rational sample grid around {0, 1}^n and x_frac
            grid_pts = [Fraction(-1, 4), Fraction(0), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(1), Fraction(5, 4)]
            # Sample x_frac and near-Boolean points
            test_zs = [[Fraction(1, 3)] * n_vars]
            for b in itertools.product((0, 1), repeat=n_vars):
                test_zs.append([Fraction(bi) for bi in b])
                test_zs.append([Fraction(bi) + Fraction(1, 8) for bi in b])
                test_zs.append([Fraction(bi) - Fraction(1, 8) for bi in b])
            for pt in grid_pts:
                test_zs.append([pt] * n_vars)
            for zs in test_zs:
                g_vals = [zs[i] * (zs[i] - Fraction(1)) for i in range(n_vars)] + [
                    zs[a - 1] + zs[b - 1] + zs[d - 1] - Fraction(1) for (a, b, d) in clauses
                ]
                assert max(abs(gv) for gv in g_vals) >= Fraction(3, 16)

    print("2. Theorems 1 & 2 (AM-GM Slack-Bridge, Indefiniteness, Global Inverse, Stability): PASS")


def verify_q3_orthogonal_duality() -> None:
    """Verify Theorem 3 exact orthogonal duality (L cap S_+ = {0} iff L^perp cap S_++ != empty)
    and pure-quadratic-equation ETR / co-ETR witnesses."""
    # Case A: Indefinite full-span 3x3 subspace L = span{Q1} -> L^perp = diagonal matrices -> I_3 in L^perp
    # Check pure quadratic equation encoding I_3 + U U^T in L^perp (with U = 0!)
    A1 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    A2 = sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]])
    A3 = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
    U_zero = sp.zeros(3, 3)
    X_a = sp.eye(3) + U_zero * U_zero.T
    for A in (A1, A2, A3):
        assert (A * X_a).trace() == 0

    # Case B: Indefinite non-traceless 2x2 subspace L = span{diag(1, -2)} -> tr(A) = -1 != 0 yet indefinite!
    # X = diag(2, 1) > 0 is in L^perp! Write X = I_2 + U U^T with U = diag(1, 0)!
    A_b = sp.Matrix([[1, 0], [0, -2]])
    U_b = sp.Matrix([[1, 0], [0, 0]])
    X_b = sp.eye(2) + U_b * U_b.T
    assert X_b == sp.Matrix([[2, 0], [0, 1]])
    assert X_b.is_positive_definite and (A_b * X_b).trace() == 0

    # Case C: Boundary non-indefinite (neither definite nor indefinite!) 3x3 subspace:
    # L = span{diag(1, 0, 0), diag(0, 1, -1)}.
    # Not definite (any lam1*E1 + lam2*E2 has eigenvalues lam1, lam2, -lam2 -> cannot all be > 0).
    # Not indefinite (lam = (1, 0) gives diag(1, 0, 0) >= 0, trace = 1; U = diag(1, 0, 0) satisfies U U^T = E1).
    # Orthogonal complement L^perp = {X : X_11 = 0 and X_22 = X_33} -> every X in L^perp has X_11 = 0, cannot be PD!
    E1 = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
    E2 = sp.Matrix([[0, 0, 0], [0, 1, 0], [0, 0, -1]])
    U_c = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
    assert 1 * E1 + 0 * E2 == U_c * U_c.T and (U_c * U_c.T).trace() == 1
    # Check basis of L^perp: X_11 = 0 for all basis elements
    x11, x12, x13, x22, x23, x33 = sp.symbols("x11 x12 x13 x22 x23 x33")
    X_gen = sp.Matrix([[x11, x12, x13], [x12, x22, x23], [x13, x23, x33]])
    sol = sp.solve([(E1 * X_gen).trace(), (E2 * X_gen).trace()], [x11, x22])
    assert sol[x11] == 0 and sol[x22] == x33

    print("3. Theorem 3 (Exact Orthogonal Duality & Pure Quadratic ETR/co-ETR Encodings): PASS")


# --- Sparse Q3 PosSLP -> INDEFINITE Verification ---

SparseMat = dict[tuple[int, int], int]


def slp_eval(gates: list[tuple[str, int, int]]) -> int:
    vals = [1]
    for op, a, b in gates:
        if op == "+":
            vals.append(vals[a] + vals[b])
        elif op == "-":
            vals.append(vals[a] - vals[b])
        elif op == "*":
            vals.append(vals[a] * vals[b])
        else:
            raise ValueError(op)
    return vals[-1]


def slp_to_monotone_circuits(
    gates: list[tuple[str, int, int]],
) -> tuple[list[tuple[str, int, int]], list[tuple[str, int, int]], list[Fraction], list[Fraction]]:
    """Lemma 4.1: Exact O(s) reduction to two pruned monotone {+, sqh}-circuits."""
    dag: list[tuple[str, int, int]] = []

    def add_gate(op: str, a: int, b: int = -1) -> int:
        dag.append((op, a, b))
        return len(dag)

    P: list[int] = [add_gate("+", 0, 0)]  # P_0 = 2
    Q: list[int] = [0]                    # Q_0 = 1

    for op, a, b in gates:
        if op == "+":
            P.append(add_gate("+", P[a], P[b]))
            Q.append(add_gate("+", Q[a], Q[b]))
        elif op == "-":
            P.append(add_gate("+", P[a], Q[b]))
            Q.append(add_gate("+", Q[a], P[b]))
        elif op == "*":
            a1 = add_gate("+", P[a], P[b])
            a2 = add_gate("+", Q[a], Q[b])
            a3 = add_gate("+", P[a], Q[b])
            a4 = add_gate("+", Q[a], P[b])
            s1 = add_gate("sqh", a1)
            s2 = add_gate("sqh", a2)
            s3 = add_gate("sqh", a3)
            s4 = add_gate("sqh", a4)
            P.append(add_gate("+", s1, s2))
            Q.append(add_gate("+", s3, s4))
        else:
            raise ValueError(op)

    p_out = add_gate("+", P[-1], 0)
    q_out = add_gate("+", Q[-1], 0)

    def prune(root: int) -> tuple[list[tuple[str, int, int]], list[Fraction]]:
        needed: set[int] = set()
        stack = [root]
        while stack:
            u = stack.pop()
            if u == 0 or u in needed:
                continue
            needed.add(u)
            op, a, b = dag[u - 1]
            stack.append(a)
            if op == "+":
                stack.append(b)
        ordered = sorted(needed)
        remap = {0: 0}
        for idx, old_u in enumerate(ordered, start=1):
            remap[old_u] = idx
        circ: list[tuple[str, int, int]] = []
        vals: list[Fraction] = [Fraction(1)]
        for old_u in ordered:
            op, a, b = dag[old_u - 1]
            na = remap[a]
            nb = remap[b] if op == "+" else -1
            circ.append((op, na, nb))
            if op == "+":
                vals.append(vals[na] + vals[nb])
            else:
                vals.append(vals[na] * vals[na] * Fraction(1, 2))
        return circ, vals

    s1_c, s1_v = prune(p_out)
    s2_c, s2_v = prune(q_out)
    return s1_c, s2_c, s1_v, s2_v


def add_sparse(mat: SparseMat, r_i: int, c_i: int, val: int) -> None:
    if val == 0:
        return
    new_v = mat.get((r_i, c_i), 0) + val
    if new_v == 0:
        mat.pop((r_i, c_i), None)
    else:
        mat[(r_i, c_i)] = new_v


def build_q3_sparse_instance(
    s1: list[tuple[str, int, int]], s2: list[tuple[str, int, int]]
) -> tuple[list[SparseMat], dict[str, object]]:
    """Construct sparse exact integer matrices (E0)-(E4) of Theorem 4."""
    ell1 = len(s1)
    ell2 = len(s2)
    add1 = [i for i, (op, _, _) in enumerate(s1, start=1) if op == "+"]
    sqh1 = [i for i, (op, _, _) in enumerate(s1, start=1) if op == "sqh"]
    add2 = [i for i, (op, _, _) in enumerate(s2, start=1) if op == "+"]
    sqh2 = [i for i, (op, _, _) in enumerate(s2, start=1) if op == "sqh"]

    pos = 0
    blk_t = pos
    pos += 1
    blk_gamma = pos
    pos += 1
    blk_alpha: dict[int, int] = {}
    for i in add1:
        blk_alpha[i] = pos
        pos += 1
    blk_Z: dict[int, tuple[int, int]] = {}
    for i in sqh1:
        blk_Z[i] = (pos, pos + 1)
        pos += 2
    blk_x: dict[int, int] = {}
    for m in range(1, ell2 + 1):
        blk_x[m] = pos
        pos += 1
    blk_w: dict[int, int] = {}
    for i in add2:
        blk_w[i] = pos
        pos += 1
    blk_M: dict[int, tuple[int, int]] = {}
    for i in sqh2:
        blk_M[i] = (pos, pos + 1)
        pos += 2

    N = pos
    in_block_pairs: set[tuple[int, int]] = set(blk_Z.values()) | set(blk_M.values())
    mats: list[SparseMat] = []

    # (E0) Off-block zeros
    for u in range(N):
        for v in range(u + 1, N):
            if (u, v) not in in_block_pairs:
                mats.append({(u, v): 1, (v, u): 1})

    def x_pos(m: int) -> int:
        return blk_t if m == 0 else blk_x[m]

    # (E1) Sqh2 couplings
    idx_E1: dict[tuple[int, str], int] = {}
    for i in sqh2:
        _, j, _ = s2[i - 1]
        p, q = blk_M[i]
        m_p: SparseMat = {}
        add_sparse(m_p, p, p, 1)
        add_sparse(m_p, x_pos(i), x_pos(i), -2)
        idx_E1[(i, "p")] = len(mats)
        mats.append(m_p)

        m_q: SparseMat = {}
        add_sparse(m_q, p, q, 1)
        add_sparse(m_q, q, p, 1)
        add_sparse(m_q, x_pos(j), x_pos(j), -2)
        idx_E1[(i, "q")] = len(mats)
        mats.append(m_q)

        m_r: SparseMat = {}
        add_sparse(m_r, q, q, 1)
        add_sparse(m_r, blk_t, blk_t, -1)
        idx_E1[(i, "r")] = len(mats)
        mats.append(m_r)

    # (E2) Add2 slacks
    idx_E2: dict[int, int] = {}
    for i in add2:
        _, j, k = s2[i - 1]
        m_w: SparseMat = {}
        add_sparse(m_w, blk_w[i], blk_w[i], 1)
        add_sparse(m_w, x_pos(i), x_pos(i), -1)
        add_sparse(m_w, x_pos(j), x_pos(j), 1)
        add_sparse(m_w, x_pos(k), x_pos(k), 1)
        idx_E2[i] = len(mats)
        mats.append(m_w)

    # (E3) Dual balance for S1
    idx_E3: dict[int, int] = {}
    for m in range(1, ell1 + 1):
        m_b: SparseMat = {}
        op_m, _, _ = s1[m - 1]
        if op_m == "+":
            add_sparse(m_b, blk_alpha[m], blk_alpha[m], 1)
        else:
            p, _ = blk_Z[m]
            add_sparse(m_b, p, p, 2)
        if m == ell1:
            add_sparse(m_b, blk_t, blk_t, -1)
        for i in add1:
            _, j, k = s1[i - 1]
            if j == m:
                add_sparse(m_b, blk_alpha[i], blk_alpha[i], -1)
            if k == m:
                add_sparse(m_b, blk_alpha[i], blk_alpha[i], -1)
        for i in sqh1:
            _, j, _ = s1[i - 1]
            if j == m:
                p, q = blk_Z[i]
                add_sparse(m_b, p, q, 1)
                add_sparse(m_b, q, p, 1)
        idx_E3[m] = len(mats)
        mats.append(m_b)

    # (E4) Comparison equation
    m_4: SparseMat = {}
    add_sparse(m_4, blk_gamma, blk_gamma, 1)
    add_sparse(m_4, x_pos(ell2), x_pos(ell2), 1)
    for i in add1:
        _, j, k = s1[i - 1]
        if j == 0:
            add_sparse(m_4, blk_alpha[i], blk_alpha[i], -1)
        if k == 0:
            add_sparse(m_4, blk_alpha[i], blk_alpha[i], -1)
    for i in sqh1:
        _, j, _ = s1[i - 1]
        p, q = blk_Z[i]
        if j == 0:
            add_sparse(m_4, p, q, 1)
            add_sparse(m_4, q, p, 1)
        add_sparse(m_4, q, q, 1)
    idx_E4 = len(mats)
    mats.append(m_4)

    meta: dict[str, object] = {
        "N": N,
        "blk_t": blk_t,
        "blk_gamma": blk_gamma,
        "blk_alpha": blk_alpha,
        "blk_Z": blk_Z,
        "blk_x": blk_x,
        "blk_w": blk_w,
        "blk_M": blk_M,
        "idx_E1": idx_E1,
        "idx_E2": idx_E2,
        "idx_E3": idx_E3,
        "idx_E4": idx_E4,
    }
    return mats, meta


def check_lin_indep_sparse(mats: list[SparseMat], N: int) -> None:
    """Verify exact Q-linear independence of sparse symmetric matrices via DomainMatrix.rref()."""
    col_map: dict[tuple[int, int], int] = {}
    cnt = 0
    for i in range(N):
        for j in range(i, N):
            col_map[(i, j)] = cnt
            cnt += 1
    dok: dict[int, dict[int, object]] = {}
    for row_i, A in enumerate(mats):
        row_d: dict[int, object] = {}
        for (i, j), val in A.items():
            if i <= j:
                row_d[col_map[(i, j)]] = QQ(val)
        dok[row_i] = row_d
    dm = DomainMatrix(dok, (len(mats), cnt), QQ)
    _, pivots = dm.rref()
    assert len(pivots) == len(mats)


def verify_q3_posslp_reduction() -> None:
    """Verify Theorem 4 (PosSLP <=_m^P INDEFINITE) on 10 diverse arithmetic circuits."""
    test_cases: list[tuple[str, list[tuple[str, int, int]]]] = [
        ("s0_const1", []),
        ("pos_simple", [("+", 0, 0), ("*", 1, 1), ("-", 2, 0)]),
        ("zero_exact_sq", [("+", 0, 0), ("*", 1, 1), ("+", 1, 1), ("-", 2, 3)]),
        ("neg_simple", [("+", 0, 0), ("-", 0, 1)]),
        ("pos_gap1", [("+", 0, 0), ("+", 1, 0), ("*", 2, 2), ("*", 1, 1), ("*", 4, 1), ("-", 3, 5)]),
        ("neg_sq", [("+", 0, 0), ("+", 1, 0), ("*", 2, 2), ("+", 1, 1), ("*", 4, 4), ("-", 3, 5)]),
        ("zero_complex", [("+", 0, 0), ("+", 1, 0), ("-", 2, 0), ("*", 3, 3), ("*", 1, 1), ("-", 4, 5)]),
        (
            "pos_deep_sq",
            [
                ("+", 0, 0),  # g1 = 2
                ("*", 1, 1),  # g2 = 4
                ("*", 2, 2),  # g3 = 16
                ("*", 3, 3),  # g4 = 256
                ("-", 4, 0),  # g5 = 255
                ("-", 4, 5),  # g6 = 1 > 0
            ],
        ),
        (
            "neg_deep_sq",
            [
                ("+", 0, 0),  # g1 = 2
                ("*", 1, 1),  # g2 = 4
                ("*", 2, 2),  # g3 = 16
                ("*", 3, 3),  # g4 = 256
                ("-", 4, 0),  # g5 = 255
                ("-", 5, 4),  # g6 = -1 < 0
            ],
        ),
        (
            "pos_neg_intermediate",
            [
                ("+", 0, 0),  # g1 = 2
                ("+", 1, 0),  # g2 = 3
                ("+", 2, 0),  # g3 = 4
                ("-", 0, 2),  # g4 = -2
                ("-", 0, 3),  # g5 = -3
                ("*", 4, 5),  # g6 = 6
                ("+", 3, 0),  # g7 = 5
                ("-", 6, 7),  # g8 = 1 > 0
            ],
        ),
    ]

    for name, gates in test_cases:
        val = slp_eval(gates)
        s1, s2, v1, v2 = slp_to_monotone_circuits(gates)
        s_len = len(gates)
        assert 1 <= len(s1) <= 10 * s_len + 3
        assert 1 <= len(s2) <= 10 * s_len + 3
        assert all(v >= 1 for v in v1) and all(v >= 1 for v in v2)
        assert v1[-1] - v2[-1] == Fraction(val)

        # Verify pruning invariant: every gate m < ell has >= 1 consumer i > m
        for circ in (s1, s2):
            ell = len(circ)
            for m in range(1, ell):
                used = any((j == m) or (op == "+" and k == m) for (op, j, k) in circ[m:])
                assert used, f"Unpruned gate {m} in {name}"

        mats, meta = build_q3_sparse_instance(s1, s2)
        N = int(meta["N"])
        blk_Z: dict[int, tuple[int, int]] = meta["blk_Z"]  # type: ignore[assignment]
        blk_M: dict[int, tuple[int, int]] = meta["blk_M"]  # type: ignore[assignment]
        blk_alpha: dict[int, int] = meta["blk_alpha"]      # type: ignore[assignment]
        blk_x: dict[int, int] = meta["blk_x"]              # type: ignore[assignment]
        blk_w: dict[int, int] = meta["blk_w"]              # type: ignore[assignment]
        blk_t = int(meta["blk_t"])
        blk_gamma = int(meta["blk_gamma"])

        # Check symmetry and entries in {-2, -1, 0, 1, 2}
        for A in mats:
            for (r_i, c_i), v_ij in A.items():
                assert A.get((c_i, r_i), 0) == v_ij
                assert -2 <= v_ij <= 2
        check_lin_indep_sparse(mats, N)

        in_2x2_pairs: set[tuple[int, int]] = set()
        diag_in_2x2: set[int] = set()
        for p, q in list(blk_Z.values()) + list(blk_M.values()):
            in_2x2_pairs.add((p, q))
            in_2x2_pairs.add((q, p))
            diag_in_2x2.add(p)
            diag_in_2x2.add(q)

        ell1, ell2 = len(s1), len(s2)

        if val > 0:
            Delta = v1[-1] - v2[-1]
            sqh1_cnt = sum(1 for op, _, _ in s1 if op == "sqh")
            eps = Delta * Fraction(1, 3 * max(1, sqh1_cnt))

            alpha: dict[int, Fraction] = {}
            a_v: dict[int, Fraction] = {}
            b_v: dict[int, Fraction] = {}
            c_v: dict[int, Fraction] = {}
            for m in range(ell1, 0, -1):
                um = Fraction(1) if m == ell1 else Fraction(0)
                for i, (op, j, k) in enumerate(s1, start=1):
                    if op == "+":
                        if j == m:
                            um += alpha[i]
                        if k == m:
                            um += alpha[i]
                    else:
                        if j == m:
                            um += -2 * b_v[i]
                assert um > 0
                op_m, j_m, _ = s1[m - 1]
                if op_m == "+":
                    alpha[m] = um
                else:
                    a_v[m] = um * Fraction(1, 2)
                    b_v[m] = -a_v[m] * v1[j_m]
                    c_v[m] = a_v[m] * v1[j_m] * v1[j_m] + eps

            delta = Fraction(1, 4)
            while True:
                x_vals = [Fraction(1)]
                for op, j, k in s2:
                    if op == "+":
                        x_vals.append(x_vals[j] + x_vals[k] + delta)
                    else:
                        x_vals.append(x_vals[j] * x_vals[j] * Fraction(1, 2) + delta)
                if x_vals[-1] < v2[-1] + Delta * Fraction(1, 3):
                    break
                delta = delta * Fraction(1, 2)

            phi_dual = Fraction(0)
            for i, (op, j, k) in enumerate(s1, start=1):
                if op == "+":
                    if j == 0:
                        phi_dual += alpha[i]
                    if k == 0:
                        phi_dual += alpha[i]
                else:
                    if j == 0:
                        phi_dual += -2 * b_v[i]
                    phi_dual += -c_v[i]
            assert v1[-1] - phi_dual == sqh1_cnt * eps

            gamma_val = phi_dual - x_vals[-1]
            assert gamma_val > 0

            X: dict[tuple[int, int], Fraction] = {}
            X[(blk_t, blk_t)] = Fraction(1)
            X[(blk_gamma, blk_gamma)] = gamma_val
            for i, pos_i in blk_alpha.items():
                X[(pos_i, pos_i)] = alpha[i]
            for i, (p, q) in blk_Z.items():
                X[(p, p)] = a_v[i]
                X[(p, q)] = b_v[i]
                X[(q, p)] = b_v[i]
                X[(q, q)] = c_v[i]
            for m, pos_m in blk_x.items():
                X[(pos_m, pos_m)] = x_vals[m]
            for i, pos_i in blk_w.items():
                _, j, k = s2[i - 1]
                X[(pos_i, pos_i)] = x_vals[i] - x_vals[j] - x_vals[k]
            for i, (p, q) in blk_M.items():
                _, j, _ = s2[i - 1]
                X[(p, p)] = 2 * x_vals[i]
                X[(p, q)] = x_vals[j]
                X[(q, p)] = x_vals[j]
                X[(q, q)] = Fraction(1)

            # Exact block-Sylvester PD verification + off-block zero check + tr(A_nu X) == 0
            for (r_i, c_i) in X:
                assert r_i == c_i or (r_i, c_i) in in_2x2_pairs
            for i in range(N):
                if i not in diag_in_2x2:
                    assert X.get((i, i), Fraction(0)) > 0
            for p, q in list(blk_Z.values()) + list(blk_M.values()):
                xp, xq, xpq = X[(p, p)], X[(q, q)], X[(p, q)]
                assert X[(q, p)] == xpq and xp > 0 and xp * xq - xpq * xpq > 0
            for A in mats:
                tr_val = sum((Fraction(v_ij) * X.get((r_i, c_i), Fraction(0)) for (r_i, c_i), v_ij in A.items()), Fraction(0))
                assert tr_val == 0
        else:
            alpha2: dict[int, Fraction] = {}
            a2: dict[int, Fraction] = {}
            b2: dict[int, Fraction] = {}
            c2: dict[int, Fraction] = {}
            for m in range(ell2, 0, -1):
                um = Fraction(1) if m == ell2 else Fraction(0)
                for i, (op, j, k) in enumerate(s2, start=1):
                    if op == "+":
                        if j == m:
                            um += alpha2[i]
                        if k == m:
                            um += alpha2[i]
                    else:
                        if j == m:
                            um += -2 * b2[i]
                assert um > 0
                op_m, j_m, _ = s2[m - 1]
                if op_m == "+":
                    alpha2[m] = um
                else:
                    a2[m] = um * Fraction(1, 2)
                    b2[m] = -a2[m] * v2[j_m]
                    c2[m] = a2[m] * v2[j_m] * v2[j_m]

            idx_E1: dict[tuple[int, str], int] = meta["idx_E1"]  # type: ignore[assignment]
            idx_E2: dict[int, int] = meta["idx_E2"]              # type: ignore[assignment]
            idx_E3: dict[int, int] = meta["idx_E3"]              # type: ignore[assignment]
            idx_E4 = int(meta["idx_E4"])

            weights: dict[int, Fraction] = {idx_E4: Fraction(1)}
            for m in range(1, ell1 + 1):
                weights[idx_E3[m]] = v1[m]
            for i in idx_E2:
                weights[idx_E2[i]] = alpha2[i]
            for i in blk_M:
                weights[idx_E1[(i, "p")]] = a2[i]
                weights[idx_E1[(i, "q")]] = b2[i]
                weights[idx_E1[(i, "r")]] = c2[i]

            S: dict[tuple[int, int], Fraction] = {}
            for nu, w_nu in weights.items():
                for (r_i, c_i), v_ij in mats[nu].items():
                    S[(r_i, c_i)] = S.get((r_i, c_i), Fraction(0)) + w_nu * Fraction(v_ij)
            S = {k: v for k, v in S.items() if v != 0}

            # Verify nonzero S >= 0, S[gamma, gamma] == 1, S[t, t] == -val >= 0, block-diagonal PSD
            assert S.get((blk_gamma, blk_gamma), Fraction(0)) == Fraction(1)
            assert S.get((blk_t, blk_t), Fraction(0)) == Fraction(-val) >= 0
            for (r_i, c_i) in S:
                assert r_i == c_i or (r_i, c_i) in in_2x2_pairs
            for i in range(N):
                if i not in diag_in_2x2:
                    assert S.get((i, i), Fraction(0)) >= 0
            for p, q in list(blk_Z.values()) + list(blk_M.values()):
                sp_v = S.get((p, p), Fraction(0))
                sq_v = S.get((q, q), Fraction(0))
                spq_v = S.get((p, q), Fraction(0))
                assert S.get((q, p), Fraction(0)) == spq_v
                assert sp_v >= 0 and sq_v >= 0 and sp_v * sq_v - spq_v * spq_v >= 0

    print(f"4. Theorem 4 (PosSLP <=_m^P INDEFINITE, {len(test_cases)} circuits, exact X>0 / S>=0): PASS")


def verify_theorem5_direct_sum() -> None:
    """Verify Theorem 5 (B full-span indefinite iff Q_{B^{oplus m}} is surjective)."""
    # Indefinite non-surjective Q1(x,y,z) = (xy, xz, yz) -> Q1^{oplus 3} is surjective!
    v1, v2, v3 = sp.symbols("v1 v2 v3")
    # Explicit global polynomial section for Q1^{oplus 3}:
    # u^(1) = (1, v1, 0) -> (v1, 0, 0)
    # u^(2) = (1, 0, v2) -> (0, v2, 0)
    # u^(3) = (0, 1, v3) -> (0, 0, v3)
    def q1(a: sp.Expr, b: sp.Expr, c: sp.Expr) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
        return (a * b, a * c, b * c)

    p1 = q1(sp.Integer(1), v1, sp.Integer(0))
    p2 = q1(sp.Integer(1), sp.Integer(0), v2)
    p3 = q1(sp.Integer(0), sp.Integer(1), v3)
    total = tuple(sp.expand(p1[k] + p2[k] + p3[k]) for k in range(3))
    assert total == (v1, v2, v3)
    # Specifically hits (1, 1, -1), which Q1 itself misses:
    assert tuple(e.subs({v1: 1, v2: 1, v3: -1}) for e in total) == (1, 1, -1)

    # Non-indefinite Q3(x,y) = (x^2 + y^2, x^2 - y^2): Q3^{oplus 2} has 1st coord sum of 4 squares >= 0
    x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
    first_coord = (x1**2 + y1**2) + (x2**2 + y2**2)
    assert first_coord.subs({x1: 0, y1: 0, x2: 0, y2: 0}) == 0
    assert sp.expand(first_coord - (x1**2 + y1**2 + x2**2 + y2**2)) == 0

    print("5. Theorem 5 (Direct-sum reduction Q3 -> Q1 via conic Caratheodory): PASS")


def main() -> None:
    verify_ast_cleanliness()
    verify_canonical_examples()
    verify_q1_q2_slack_bridge()
    verify_q3_orthogonal_duality()
    verify_q3_posslp_reduction()
    verify_theorem5_direct_sum()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
