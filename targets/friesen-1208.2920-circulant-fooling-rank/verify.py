#!/usr/bin/env python3
"""Independent verifier for targets/friesen-1208.2920-circulant-fooling-rank/.

Checks:
- Suite 0: Self-AST hygiene (zero floats, zero '/' or '//', zero 'random').
- Suite 1: Explicit m=1 matrix walkthrough and fooling-set verification for m=1..15.
- Suite 2: Exact integer row-reduction Q-rank (rk(M_m) == 4m) for m=1..8.
- Suite 3: Exact algebraic decomposition M_m = U_m + V_m and Q[x] polynomial GCD
  checks (deg gcd(P_m, x^n - 1) == n - 4m) for m=1..10.
- Suite 4: Theorem 2 prime-order linear barrier checks over Q and Z3.
"""

import ast
import math
from pathlib import Path
from sympy import Poly, QQ, Symbol, cyclotomic_poly, gcd, quo, rem
import z3


def build_vectors(m):
    p = 2 * m
    q = 2 * m + 1
    n = p * q
    u = [0] + [1] * (p - 1)
    v = [-1] * (m + 1) + [0] * m
    c = [u[j % p] + v[j % q] for j in range(n)]
    return p, q, n, u, v, c


def build_circulant(c):
    n = len(c)
    return [[c[(k - l) % n] for l in range(n)] for k in range(n)]


def exact_integer_rank(rows):
    """Exact rank over Q using fraction-free integer elimination."""
    mat = [list(r) for r in rows]
    num_rows = len(mat)
    if num_rows == 0:
        return 0
    num_cols = len(mat[0])
    rank = 0
    for col in range(num_cols):
        piv_row = -1
        for r in range(rank, num_rows):
            if mat[r][col] != 0:
                piv_row = r
                break
        if piv_row == -1:
            continue
        mat[rank], mat[piv_row] = mat[piv_row], mat[rank]
        piv = mat[rank][col]
        if piv < 0:
            mat[rank] = [-val for val in mat[rank]]
            piv = -piv
        for r in range(rank + 1, num_rows):
            factor = mat[r][col]
            if factor == 0:
                continue
            new_row = [
                piv * mat[r][j] - factor * mat[rank][j]
                for j in range(col, num_cols)
            ]
            g = math.gcd(*new_row)
            if g > 1:
                reduced = []
                for val in new_row:
                    q_val, r_val = divmod(val, g)
                    assert r_val == 0
                    reduced.append(q_val)
                new_row = reduced
            mat[r][col:] = new_row
        rank += 1
    return rank


def suite0_ast_hygiene():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    floordivs = []
    float_calls = []
    random_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats.append(node.value)
        elif isinstance(node, ast.Div):
            divs.append(getattr(node, "lineno", 0))
        elif isinstance(node, ast.FloorDiv):
            floordivs.append(getattr(node, "lineno", 0))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                float_calls.append(node.func.id)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    random_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            random_imports.append("random")
    assert not floats, f"Floats found: {floats}"
    assert not divs, f"Divs found: {divs}"
    assert not floordivs, f"FloorDivs found: {floordivs}"
    assert not float_calls, f"Float calls found: {float_calls}"
    assert not random_imports, f"Random imports found: {random_imports}"
    print("Suite 0 PASS: AST hygiene clean (floats=0 divs=0 floordivs=0 random=0)")


def suite1_fooling_and_walkthrough():
    # Exact m=1 concrete matrix check from PROOF.md Section 4
    expected_m1 = [
        [-1, 1, -1, 0, 0, 0],
        [0, -1, 1, -1, 0, 0],
        [0, 0, -1, 1, -1, 0],
        [0, 0, 0, -1, 1, -1],
        [-1, 0, 0, 0, -1, 1],
        [1, -1, 0, 0, 0, -1],
    ]
    p, q, n, u, v, c = build_vectors(1)
    assert (p, q, n) == (2, 3, 6)
    assert c == [-1, 0, 0, 0, -1, 1]
    assert build_circulant(c) == expected_m1

    for m in range(1, 16):
        p, q, n, u, v, c = build_vectors(m)
        assert math.gcd(p, q) == 1
        assert n == 2 * m * (2 * m + 1)
        assert all(val in (-1, 0, 1) for val in c)
        assert c[0] == -1
        # Off-diagonal fooling check for circulant c
        for j in range(1, n):
            assert c[j] * c[n - j] == 0, f"Fooling failed at m={m}, j={j}"
        # Explicit full matrix check for m <= 6
        if m <= 6:
            mat = build_circulant(c)
            for k in range(n):
                assert mat[k][k] != 0
                for l in range(k + 1, n):
                    assert mat[k][l] * mat[l][k] == 0
        r = 4 * m
        assert 4 * n == r * r + 2 * r
        assert 4 * n > r * r
    print("Suite 1 PASS: m=1 walkthrough and m=1..15 fooling-set checks")


def suite2_exact_q_rank():
    for m in range(1, 9):
        _, _, n, _, _, c = build_vectors(m)
        mat = build_circulant(c)
        rk = exact_integer_rank(mat)
        assert rk == 4 * m, f"Expected rank {4 * m}, got {rk} for m={m} (n={n})"
    print("Suite 2 PASS: exact Q-rank == 4m verified for m=1..8 (n=6..272)")


def suite3_algebraic_and_polynomial_gcd():
    x = Symbol("x")
    for m in range(1, 11):
        p, q, n, u, v, c = build_vectors(m)
        # Decomposition M_m = U_m + V_m and all-ones image
        mat_u = [[u[(k - l) % p] for l in range(n)] for k in range(n)]
        mat_v = [[v[(k - l) % q] for l in range(n)] for k in range(n)]
        mat_m = build_circulant(c)
        for k in range(n):
            row_sum_u = sum(mat_u[k])
            row_sum_v = sum(mat_v[k])
            assert row_sum_u == 4 * m * m - 1 and row_sum_u != 0
            assert row_sum_v == -2 * m * (m + 1) and row_sum_v != 0
            for l in range(n):
                assert mat_m[k][l] == mat_u[k][l] + mat_v[k][l]

        if m <= 6:
            assert exact_integer_rank(mat_u) == p
            assert exact_integer_rank(mat_v) == q

        # Exact Q[x] polynomial GCD check
        poly_p = Poly(sum(c[j] * (x ** j) for j in range(n)), x, domain=QQ)
        poly_xn = Poly(x ** n - 1, x, domain=QQ)
        poly_xp = Poly(x ** p - 1, x, domain=QQ)
        poly_xq = Poly(x ** q - 1, x, domain=QQ)
        poly_x1 = Poly(x - 1, x, domain=QQ)

        # Case 1: P_m(1) == 2m^2 - 2m - 1 (odd and nonzero)
        val_1 = int(poly_p.eval(1))
        assert val_1 == 2 * m * m - 2 * m - 1
        assert val_1 % 2 == 1 and val_1 != 0

        # Cases 2 & 3: gcd(P_m, x^p - 1) == 1 and gcd(P_m, x^q - 1) == 1
        assert gcd(poly_p, poly_xp) == Poly(1, x, domain=QQ)
        assert gcd(poly_p, poly_xq) == Poly(1, x, domain=QQ)

        # Exact L_m(x) = (x^p - 1)*(x^q - 1)/(x - 1) divides x^n - 1 with deg 4m
        xq_over_x1 = quo(poly_xq, poly_x1)
        assert rem(poly_xq, poly_x1) == 0
        l_m = poly_xp * xq_over_x1
        assert l_m.degree() == p + q - 1 == 4 * m
        assert rem(poly_xn, l_m) == 0

        # Case 4: gcd(P_m, x^n - 1) equals (x^n - 1) / L_m(x), so rank = 4m
        expected_gcd = quo(poly_xn, l_m)
        actual_gcd = gcd(poly_p, poly_xn)
        assert actual_gcd == expected_gcd
        assert n - actual_gcd.degree() == 4 * m
    print("Suite 3 PASS: M_m = U_m + V_m and Q[x] polynomial GCD == 4m for m=1..10")


def suite4_prime_order_barrier():
    x = Symbol("x")
    # p=2 sharpness: only c=(c0, 0) works, rank=2
    assert exact_integer_rank(build_circulant([1, 0])) == 2

    # Odd primes: explicit c=(1, -1, 0, ..., 0) achieves fooling & rank = p - 1
    for p in (3, 5, 7, 11, 13):
        c = [1, -1] + [0] * (p - 2)
        assert c[0] != 0
        for j in range(1, p):
            assert c[j] * c[p - j] == 0
        mat = build_circulant(c)
        assert exact_integer_rank(mat) == p - 1

        # Irreducibility check of Phi_p over Q[x]: any P of deg < p with Phi_p | P has equal coeffs
        phi_p = Poly(cyclotomic_poly(p, x), x, domain=QQ)
        assert phi_p.is_irreducible
        assert phi_p.degree() == p - 1
        assert rem(Poly(sum(c[j] * (x ** j) for j in range(p)), x, domain=QQ), phi_p) != 0

    # Z3 over Reals check for p=3, 5, 7: if sum c_j == 0 is not forced and Phi_p | P is impossible,
    # wait: directly encode circulant fooling over R with (x^p-1)/(x-1) | P -> UNSAT
    for p in (3, 5, 7):
        s = z3.Solver()
        cs = [z3.Real(f"c_{j}") for j in range(p)]
        s.add(cs[0] == 1)
        for j in range(1, p):
            s.add(z3.Or(cs[j] == 0, cs[p - j] == 0))
        # Phi_p(x) = sum x^j divides P(x) iff all coefficients are equal
        for j in range(1, p):
            s.add(cs[j] == cs[0])
        assert s.check() == z3.unsat
    print("Suite 4 PASS: Theorem 2 prime-order barrier verified (p=2,3,5,7,11,13)")


def main():
    suite0_ast_hygiene()
    suite1_fooling_and_walkthrough()
    suite2_exact_q_rank()
    suite3_algebraic_and_polynomial_gcd()
    suite4_prime_order_barrier()
    print("FRIESEN_1208_2920_CIRCULANT_FOOLING_RANK_PASS")


if __name__ == "__main__":
    main()
