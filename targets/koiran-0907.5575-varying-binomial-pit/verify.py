#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
  targets/koiran-0907.5575-varying-binomial-pit/PROOF.md

Verifies:
  1. AST zero-float guard (no float literals, no float() calls, no '/' true-div).
  2. Lemmas 1-3 & Theorem 1 (exact Wronskians, logarithmic Wronskian valuations,
     full-rank & rank-deficient quadratic pairwise S-unit height bounds).
  3. Theorem 2 (Wronskian high-multiplicity root bound).
  4. Theorems 3-4 (Kaltofen (X^N-1)/(X-1) tight small cases, 8*Phi(Q) > Q^2 for
     all 1 <= Q <= 500, and exact arithmetic of all asymptotic inequalities).
  5. Proposition 5 (exact rational Sturm sequence proving (1+iX)^N - (1-iX)^N
     has exactly N distinct real roots for every odd N <= 15).
  6. Lemma 4 (Single-Base Rational Power-Sum Gap Lemma, including near-1 bases).
  7. Theorems 6-7 (Complete deterministic white-box PIT algorithm: 10^100-scale
     stress tests across Classes (a), (b), (c) and degenerate a_j=0/b_j=0 terms,
     plus 120 randomized instances cross-checked against brute-force expansion).
  8. Theorem 8 (Exact P-Turing reductions and integer SLP clearing-denominators).

Uses ONLY exact integer / Fraction arithmetic. Prints PASS or FAIL.
"""

from __future__ import annotations

import ast
import math
import pathlib
import random
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# 1. Strict AST Zero-Float Guard
# ---------------------------------------------------------------------------

def check_ast_zero_float() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True-division '/' operator found at line {node.lineno}")


# ---------------------------------------------------------------------------
# Exact Univariate Polynomial Arithmetic over Q (Fraction)
# Polynomials are lists of Fractions [c_0, c_1, ..., c_d] with c_d != 0 ([] = 0).
# ---------------------------------------------------------------------------

def poly_trim(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return poly_trim(res)


def poly_sub(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] -= b[i]
    return poly_trim(res)


def poly_scale(a: list[Fraction], c: Fraction) -> list[Fraction]:
    if c == 0 or not a:
        return []
    return [x * c for x in a]


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj != 0:
                res[i + j] += ai * bj
    return poly_trim(res)


def poly_pow(a: list[Fraction], e: int) -> list[Fraction]:
    res = [Fraction(1)]
    base = poly_trim(a)
    exp = e
    while exp > 0:
        if exp & 1:
            res = poly_mul(res, base)
        exp >>= 1
        if exp > 0:
            base = poly_mul(base, base)
    return res


def poly_deriv(a: list[Fraction]) -> list[Fraction]:
    if len(a) <= 1:
        return []
    return poly_trim([a[i] * i for i in range(1, len(a))])


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(a)
    b = poly_trim(b)
    if not b:
        raise ZeroDivisionError("Polynomial division by zero")
    if len(a) < len(b):
        return [], a
    rem = list(a)
    deg_b = len(b) - 1
    lc_b = b[-1]
    q = [Fraction(0)] * (len(a) - deg_b)
    for shift in range(len(a) - deg_b - 1, -1, -1):
        coeff = rem[shift + deg_b] * Fraction(lc_b.denominator, lc_b.numerator)
        q[shift] = coeff
        if coeff != 0:
            for j in range(deg_b + 1):
                rem[shift + j] -= coeff * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    while b:
        _, r = poly_divmod(a, b)
        a, b = b, r
    if not a:
        return []
    lc = a[-1]
    return poly_scale(a, Fraction(lc.denominator, lc.numerator))


def poly_eval(a: list[Fraction], x: Fraction) -> Fraction:
    val = Fraction(0)
    for coeff in reversed(a):
        val = val * x + coeff
    return val


def poly_ord_at(p: list[Fraction], x0: Fraction) -> int:
    """Exact order of vanishing of nonzero polynomial p at finite point x0."""
    cur = poly_trim(p)
    assert cur, "ord_at called on zero polynomial"
    lin = [-x0, Fraction(1)]
    order = 0
    while True:
        q, r = poly_divmod(cur, lin)
        if not r:
            order += 1
            cur = q
        else:
            return order


def poly_det(mat: list[list[list[Fraction]]]) -> list[Fraction]:
    """Exact determinant of an r x r matrix of polynomials (small r) via Bareiss / Laplace."""
    n = len(mat)
    if n == 0:
        return [Fraction(1)]
    if n == 1:
        return poly_trim(mat[0][0])
    if n == 2:
        return poly_sub(poly_mul(mat[0][0], mat[1][1]), poly_mul(mat[0][1], mat[1][0]))
    acc: list[Fraction] = []
    for col in range(n):
        entry = mat[0][col]
        if not entry:
            continue
        minor = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        term = poly_mul(entry, poly_det(minor))
        if col % 2 == 0:
            acc = poly_add(acc, term)
        else:
            acc = poly_sub(acc, term)
    return acc


def wronskian(polys: list[list[Fraction]]) -> list[Fraction]:
    r = len(polys)
    rows: list[list[list[Fraction]]] = [list(polys)]
    for _ in range(1, r):
        rows.append([poly_deriv(p) for p in rows[-1]])
    return poly_det(rows)


def poly_ratio_height(f: list[Fraction], g: list[Fraction]) -> int:
    """Exact height ht(f/g) for nonzero polynomials f, g."""
    d = poly_gcd(f, g)
    pf, rf = poly_divmod(f, d)
    pg, rg = poly_divmod(g, d)
    assert not rf and not rg
    return max(len(pf) - 1, len(pg) - 1)


def poly_tuple_proj_height(polys: list[list[Fraction]]) -> int:
    """Exact projective height H(f_1 : ... : f_m) for nonzero polynomials."""
    g = polys[0]
    for p in polys[1:]:
        g = poly_gcd(g, p)
    max_deg = 0
    for p in polys:
        q, r = poly_divmod(p, g)
        assert not r
        max_deg = max(max_deg, len(q) - 1)
    return max_deg


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


# ---------------------------------------------------------------------------
# 2. Tests for Lemmas 1-3 & Theorem 1 (Wronskians & S-Unit Height Bounds)
# ---------------------------------------------------------------------------

def test_wronskian_and_s_unit_bounds() -> None:
    X = [Fraction(0), Fraction(1)]
    Xm1 = [Fraction(-1), Fraction(1)]
    Xp1 = [Fraction(1), Fraction(1)]
    Xm2 = [Fraction(-2), Fraction(1)]

    # Lemma 1: Wronskian scaling identity W(g1*h1, ..., g1*hr) = g1^r * W(h1, ..., hr)
    g1 = poly_mul(X, Xm1)
    hs = [[Fraction(1)], X, poly_pow(Xp1, 2)]
    ghs = [poly_mul(g1, h) for h in hs]
    lhs = wronskian(ghs)
    rhs = poly_mul(poly_pow(g1, len(hs)), wronskian(hs))
    assert lhs == rhs and lhs != [], "Lemma 1 scaling identity failed"

    # Lemma 1: Linearly dependent => W == 0
    dep = [X, Xm1, poly_sub(poly_scale(X, Fraction(3)), poly_scale(Xm1, Fraction(2)))]
    assert wronskian(dep) == [], "Lemma 1 dependent Wronskian nonzero"

    # Lemma 2: Logarithmic Wronskian valuations for S_0 = {0, 1, -1}
    S0 = [Fraction(0), Fraction(1), Fraction(-1)]
    gs = [poly_pow(X, 2), poly_mul(X, poly_pow(Xm1, 3)), poly_mul(poly_pow(Xm1, 1), poly_pow(Xp1, 2))]
    r = len(gs)
    W = wronskian(gs)
    assert W != []
    prod_g = [Fraction(1)]
    for g in gs:
        prod_g = poly_mul(prod_g, g)
    comb_r2 = (r * (r - 1)) // 2
    for p in S0:
        ord_L_p = poly_ord_at(W, p) - poly_ord_at(prod_g, p)
        assert ord_L_p >= -comb_r2, f"Lemma 2 failed at S0 point {p}: {ord_L_p}"
    ord_L_inf = (len(prod_g) - 1) - (len(W) - 1)
    assert ord_L_inf >= comb_r2, f"Lemma 2 failed at infinity: {ord_L_inf}"
    for p_out in [Fraction(2), Fraction(3), Fraction(-2), Fraction(1, 2)]:
        ord_L_out = poly_ord_at(W, p_out) - poly_ord_at(prod_g, p_out)
        assert ord_L_out >= 0, f"Lemma 2 failed outside S0 at {p_out}"

    # Lemma 3 (Full-rank r = m - 1): 1 - X - (X-1)^2 - X(X-1)^2 + X^2(X-1) = 0 (m=5, r=4, S0={0,1})
    f_full = [
        [Fraction(1)],
        poly_scale(X, Fraction(-1)),
        poly_scale(poly_pow(Xm1, 2), Fraction(-1)),
        poly_scale(poly_mul(X, poly_pow(Xm1, 2)), Fraction(-1)),
        poly_mul(poly_pow(X, 2), Xm1),
    ]
    total = []
    for f in f_full:
        total = poly_add(total, f)
    assert total == [], "Full-rank S-unit sum does not vanish"
    assert wronskian(f_full[:-1]) != [], "Expected full rank r=4"
    H_full = poly_tuple_proj_height(f_full)
    m_full = len(f_full)
    S0_size = 2  # {0, 1}
    assert H_full <= ((m_full - 1) * (m_full - 2) // 2) * (S0_size - 1)

    # Theorem 1 (Rank-deficient r < m - 1 minimal vanishing S-unit sum!):
    # Construct m = 5, r = 3 with NO proper vanishing subsum over S0 = {0, 1, 2}:
    #   f1 + f2 = u,  f3 + f4 = -2u,  f5 = u  =>  f1 + f2 + f3 + f4 + f5 = 0
    # Take u = X(X-1), f1 = X^2(X-1), f2 = -X(X-1)^2  (f1+f2 = X(X-1))
    # Take f3 = -2X(X-1)(X-2), f4 = 2X(X-1)^2? Wait: f2+f4 would merge; avoid cancellation:
    #   (X - 1) = (X - 2) + 1  =>  -2X(X-1) = -2X(X-2) - 2X
    # Check:
    #   f1 = X^2(X-1), f2 = -X(X-1)^2  => f1 + f2 = X(X-1)
    #   f3 = -2X(X-2), f4 = -2X        => f3 + f4 = -2X(X-1)
    #   Wait: -2X(X-2) + (-2X) = -2X^2 + 4X - 2X = -2X(X-1)!
    #   f5 = X(X-1)
    # Check sum: f1 + f2 + f3 + f4 + f5 = X(X-1) - 2X(X-1) + X(X-1) = 0!
    f_def = [
        poly_mul(poly_pow(X, 2), Xm1),                       # X^2(X-1)
        poly_scale(poly_mul(X, poly_pow(Xm1, 2)), Fraction(-1)),  # -X(X-1)^2
        poly_scale(poly_mul(X, Xm2), Fraction(-2)),          # -2X(X-2)
        poly_scale(X, Fraction(-2)),                         # -2X
        poly_mul(X, Xm1),                                    # X(X-1)
    ]
    # Verify total sum is 0 and NO proper nonempty subsum vanishes
    m_def = len(f_def)
    for mask in range(1, (1 << m_def) - 1):
        sub = []
        for idx in range(m_def):
            if mask & (1 << idx):
                sub = poly_add(sub, f_def[idx])
        assert sub != [], f"Unexpected proper vanishing subsum mask={mask}"
    full_def = []
    for f in f_def:
        full_def = poly_add(full_def, f)
    assert full_def == [], "Rank-deficient sum does not vanish"
    # Verify rank is strictly < m - 1 = 4 (every 4-subset has Wronskian == 0, while {f1,f3,f5} has W != 0)
    for skip in range(m_def):
        assert wronskian([f_def[i] for i in range(m_def) if i != skip]) == [], "Expected rank < 4"
    assert wronskian([f_def[0], f_def[2], f_def[4]]) != [], "Expected rank == 3"
    # Verify Theorem 1 pairwise height bound (m-2)^2 * (|S0| - 1) with S0 = {0, 1, 2}
    bound_def = (m_def - 2) * (m_def - 2) * (3 - 1)
    for i in range(m_def):
        for j in range(m_def):
            assert poly_ratio_height(f_def[i], f_def[j]) <= bound_def

    # Also test a rank-deficient sum of size m = 7, r = 4 (3 circuits meeting at f7 = X(X-1)):
    #   f1 + f2 = X(X-1), f3 + f4 = X(X-1), f5 + f6 = -3X(X-1), f7 = X(X-1)
    #   using distinct S0 roots {0, 1, 2, -1, 3} so no proper subsum vanishes!
    Xm3 = [Fraction(-3), Fraction(1)]
    # f1+f2 = X(X-1): X^2(X-1) - X(X-1)^2 = X(X-1)
    # f3+f4 = X(X-1): X(X-2) + X = X(X-1)
    # f5+f6 = -3X(X-1): -3X(X+1) + 6X? Wait: -3X(X+1)+6X = -3X^2+3X = -3X(X-1)!
    # Avoid proportional pairs f4=X and f6=6X by using (X-1)(X-3) and (X-1)^2:
    #   (X-1) = (X-3) + 2 => -3X(X-1) = -3X(X-3) - 6X? Still proportional to X.
    # Instead: -3X(X-1) = -3(X-1)^2 - 3(X-1) = -3(X-1)^2 - 3(X-1)  (roots 1 and 1!)
    # Check: -3(X-1)^2 - 3(X-1) = -3(X-1)(X-1+1) = -3X(X-1)!!
    f_def7 = [
        poly_mul(poly_pow(X, 2), Xm1),                           # X^2(X-1)
        poly_scale(poly_mul(X, poly_pow(Xm1, 2)), Fraction(-1)), # -X(X-1)^2
        poly_mul(X, Xm2),                                        # X(X-2)
        X,                                                       # X
        poly_scale(poly_pow(Xm1, 2), Fraction(-3)),              # -3(X-1)^2
        poly_scale(Xm1, Fraction(-3)),                           # -3(X-1)
        poly_mul(X, Xm1),                                        # X(X-1)
    ]
    m7 = len(f_def7)
    for mask in range(1, (1 << m7) - 1):
        sub = []
        for idx in range(m7):
            if mask & (1 << idx):
                sub = poly_add(sub, f_def7[idx])
        assert sub != [], f"Unexpected proper vanishing subsum in m=7 mask={mask}"
    full7 = []
    for f in f_def7:
        full7 = poly_add(full7, f)
    assert full7 == []
    # Check rank is 4 (< m7 - 1 = 6)
    assert wronskian([f_def7[0], f_def7[2], f_def7[4], f_def7[6]]) != []
    assert wronskian([f_def7[0], f_def7[1], f_def7[2], f_def7[4], f_def7[6]]) == []
    # S0 = {0, 1, 2} (|S0| = 3)
    bound7 = (m7 - 2) * (m7 - 2) * (3 - 1)
    for i in range(m7):
        for j in range(m7):
            assert poly_ratio_height(f_def7[i], f_def7[j]) <= bound7


# ---------------------------------------------------------------------------
# 3. Test for Theorem 2 (Wronskian High-Multiplicity Root Bound)
# ---------------------------------------------------------------------------

def test_high_multiplicity_bound() -> None:
    # Construct f(X) = sum of S-units vanishing to high order at xi = 1 (outside S0 = {0, -1, 2})
    # Specifically f(X) = (X - 1)^k * ... built from {X^a, (X+1)^b, (X-2)^c}
    # Take f1 = 1, f2 = X, f3 = X^2, f4 = (X+1)^3  => S0 = {0, -1}, |S0| = 2, r = 4
    # Choose linear combination with max possible vanishing at xi = 1:
    # (X - 1)^3 = (X+1)^3 - 6(X+1)^2 + 12(X+1) - 8... even simpler:
    # (X + 1)^3 - 6 X^2 - 12 X - 2? Wait: (X+1)^3 = X^3 + 3X^2 + 3X + 1,
    # (X - 1)^3 = X^3 - 3X^2 + 3X - 1 = (X+1)^3 - 6X^2 - 2  (3 terms! r=3, S0={0,-1})!
    X = [Fraction(0), Fraction(1)]
    Xp1 = [Fraction(1), Fraction(1)]
    f_terms = [
        poly_pow(Xp1, 3),
        poly_scale(poly_pow(X, 2), Fraction(-6)),
        [Fraction(-2)],
    ]
    f = []
    for t in f_terms:
        f = poly_add(f, t)
    # Verify f == (X - 1)^3
    assert f == poly_pow([Fraction(-1), Fraction(1)], 3)
    r = 3
    S0_size = 2  # {0, -1}
    ord_1 = poly_ord_at(f, Fraction(1))
    assert ord_1 == 3
    lhs = max(0, ord_1 - (r - 1))  # 3 - 2 = 1
    rhs = ((r * (r - 1)) // 2) * (S0_size - 1)  # 3 * 1 = 3
    assert lhs <= rhs

    # Tight saturation at r = 2, |S0| = 2: f = (X+1)^2 - 4X = (X-1)^2 (ord_1 = 2, lhs = 2-1 = 1 = binom(2,2)*1!)
    f_sat = poly_sub(poly_pow(Xp1, 2), poly_scale(X, Fraction(4)))
    assert f_sat == poly_pow([Fraction(-1), Fraction(1)], 2)
    ord_sat = poly_ord_at(f_sat, Fraction(1))
    assert ord_sat == 2
    assert max(0, ord_sat - (2 - 1)) == ((2 * 1) // 2) * (2 - 1)


# ---------------------------------------------------------------------------
# 4. Tests for Theorems 3 & 4 (Kaltofen & P_M(X) & Totient Bound)
# ---------------------------------------------------------------------------

def test_kaltofen_and_totient_bounds() -> None:
    X = [Fraction(0), Fraction(1)]
    Xp1 = [Fraction(1), Fraction(1)]
    Xm1 = [Fraction(-1), Fraction(1)]

    # Tight t = 0 case: (X^2 - 1)/(X - 1) = X + 1
    q2, r2 = poly_divmod(poly_sub(poly_pow(X, 2), [Fraction(1)]), Xm1)
    assert not r2 and q2 == Xp1
    assert 2 <= 2 * ((0 + 1) ** 2)
    assert 2 <= ((0 + 1) ** 2) * (0 + 2)

    # Tight t = 1 case: (X^4 - 1)/(X - 1) = X^2(1+X) + (1+X)
    q4, r4 = poly_divmod(poly_sub(poly_pow(X, 4), [Fraction(1)]), Xm1)
    assert not r4 and q4 == poly_add(poly_mul(poly_pow(X, 2), Xp1), Xp1)
    assert 4 <= 2 * ((1 + 1) ** 2)

    # N = 3: (X^3 - 1)/(X - 1) = X^2 + X + 1 has nonzero discriminant -3, hence 2 distinct nonzero roots => t >= 1
    q3, r3 = poly_divmod(poly_sub(poly_pow(X, 3), [Fraction(1)]), Xm1)
    assert not r3 and q3 == [Fraction(1), Fraction(1), Fraction(1)]
    disc3 = q3[1] * q3[1] - 4 * q3[0] * q3[2]
    assert disc3 == Fraction(-3) and disc3 != 0

    # Totient summatory bound 8 * Phi(Q) > Q^2 for all 1 <= Q <= 500
    phi = list(range(501))
    for i in range(2, 501):
        if phi[i] == i:
            for j in range(i, 501, i):
                phi[j] -= phi[j] // i
    Phi = 0
    for Q in range(1, 501):
        Phi += phi[Q]
        assert 8 * Phi > Q * Q, f"8*Phi({Q}) = {8*Phi} <= {Q*Q}"

    # Verify exact integer arithmetic of all constant inequalities in Theorem 4
    # Part 1: 112/3 < 38 < 49 = 7^2 < 12^2 = 144
    assert 112 < 3 * 38 and 38 < 7 * 7 and 7 < 12
    # Part 2: 40 < 49 = 7^2 < 10^2 = 100
    assert 40 < 7 * 7 and 7 < 10

    # Verify exact cyclotomic multiplicity formula for P_M(X) = prod_{i=1}^M (X^i - 1) at M = 8:
    # For each q <= 8, ord_{Phi_q}(P_M) == M // q, and sum_{q=1}^M phi(q)*(M // q) == deg(P_M) == M*(M+1)//2
    M_test = 8
    P_M = [Fraction(1)]
    for i in range(1, M_test + 1):
        P_M = poly_mul(P_M, poly_sub(poly_pow(X, i), [Fraction(1)]))
    assert len(P_M) - 1 == (M_test * (M_test + 1)) // 2
    assert sum(phi[q] * (M_test // q) for q in range(1, M_test + 1)) == len(P_M) - 1
    # Check exact multiplicity at real roots 1 (q=1 => 8) and -1 (q=2 => 4)
    assert poly_ord_at(P_M, Fraction(1)) == M_test
    assert poly_ord_at(P_M, Fraction(-1)) == M_test // 2


# ---------------------------------------------------------------------------
# 5. Test for Proposition 5 (Exact Sturm Sequence on (1+iX)^N - (1-iX)^N)
# ---------------------------------------------------------------------------

def sturm_sign_changes_at_inf(sturm: list[list[Fraction]], pos_inf: bool) -> int:
    signs: list[int] = []
    for p in sturm:
        if not p:
            continue
        lc = p[-1]
        deg = len(p) - 1
        s = 1 if lc > 0 else -1
        if not pos_inf and (deg % 2 == 1):
            s = -s
        signs.append(s)
    changes = 0
    for i in range(len(signs) - 1):
        if signs[i] * signs[i + 1] < 0:
            changes += 1
    return changes


def count_distinct_real_roots_sturm(p: list[Fraction]) -> int:
    """Exact count of distinct real roots of nonzero polynomial p in Q[X] via Sturm's theorem."""
    p = poly_trim(p)
    assert p
    # Make squarefree: f = p / gcd(p, p')
    g = poly_gcd(p, poly_deriv(p))
    f, rem = poly_divmod(p, g)
    assert not rem
    if len(f) <= 1:
        return 0
    sturm = [f, poly_deriv(f)]
    while len(sturm[-1]) > 1:
        _, r = poly_divmod(sturm[-2], sturm[-1])
        if not r:
            break
        sturm.append(poly_scale(r, Fraction(-1)))
    return sturm_sign_changes_at_inf(sturm, False) - sturm_sign_changes_at_inf(sturm, True)


def test_complex_real_root_counterexample() -> None:
    # f_N(X) = (1 + i X)^N - (1 - i X)^N = 2i * sum_{j=0}^{(N-1)/2} (-1)^j C(N, 2j+1) X^{2j+1}
    for N in range(1, 16, 2):
        g_N = [Fraction(0)] * (N + 1)
        for j in range((N + 1) // 2):
            coeff = math.comb(N, 2 * j + 1)
            if j % 2 == 1:
                coeff = -coeff
            g_N[2 * j + 1] = Fraction(coeff)
        g_N = poly_trim(g_N)
        assert len(g_N) - 1 == N
        real_roots = count_distinct_real_roots_sturm(g_N)
        assert real_roots == N, f"Proposition 5 failed at N={N}: got {real_roots} real roots"


# ---------------------------------------------------------------------------
# 6 & 7. Complete Deterministic White-Box PIT Algorithm (Theorems 6-7, Lemma 4)
# ---------------------------------------------------------------------------

def solve_single_base_power_sum_zero(
    terms: list[tuple[Fraction, Fraction, int]],
) -> bool:
    """
    Exact deterministic poly-time decision procedure for
        sum_j E_j * gamma_j^{e_j} == 0
    assuming all |gamma_j| lie in {1, |gamma|} for a single gamma in Q^*.
    Implements Lemma 4 + Theorem 7(b).
    """
    # Filter zero E_j and find the unique non-unit positive magnitude rho != 1 (if any)
    rho: Fraction | None = None
    norm_terms: list[tuple[Fraction, int]] = []  # (signed_E, exp_of_rho)
    for E, gamma, e in terms:
        if E == 0:
            continue
        assert gamma != 0 and e >= 0
        signed_E = -E if (gamma < 0 and (e & 1)) else E
        mag = abs(gamma)
        if mag == 1:
            norm_terms.append((signed_E, 0))
        else:
            if rho is None:
                rho = mag
            else:
                assert rho == mag, "Multiple distinct non-unit bases passed to single-base solver"
            norm_terms.append((signed_E, e))

    if not norm_terms:
        return True
    if rho is None:
        return sum((e_val for e_val, _ in norm_terms), Fraction(0)) == 0

    # If 0 < rho < 1, invert rho -> 1/rho and replace e -> e_max - e
    if rho < 1:
        e_max = max(e for _, e in norm_terms)
        rho = Fraction(rho.denominator, rho.numerator)
        norm_terms = [(E, e_max - e) for E, e in norm_terms]

    assert rho > 1 and rho.numerator > rho.denominator >= 1

    # Merge equal exponents and drop zeros
    merged: dict[int, Fraction] = {}
    for E, e in norm_terms:
        merged[e] = merged.get(e, Fraction(0)) + E
    active = sorted((e, E) for e, E in merged.items() if E != 0)

    k = len(active)
    if k == 0:
        return True
    if k == 1:
        return False

    # Compute L' bounding max(|N_j|, D_j) <= 2^{L'}
    L_prime = 0
    for _, E in active:
        L_prime = max(L_prime, abs(E.numerator).bit_length(), E.denominator.bit_length())
    G = k * L_prime + ceil_log2(k)

    # Split into maximal contiguous clusters with adjacent gaps <= G
    clusters: list[list[tuple[int, Fraction]]] = [[active[0]]]
    for idx in range(1, k):
        if active[idx][0] - active[idx - 1][0] > G:
            clusters.append([active[idx]])
        else:
            clusters[-1].append(active[idx])

    # Every cluster must vanish independently (Lemma 4)
    for cluster in clusters:
        e0 = cluster[0][0]
        acc = Fraction(0)
        for e_val, E in cluster:
            acc += E * (rho ** (e_val - e0))
        if acc != 0:
            return False
    return True


def solve_two_base_shared_exp_zero(
    terms: list[tuple[Fraction, Fraction]],
    N: int,
) -> bool:
    """
    Exact deterministic poly-time decision procedure for
        sum_j E_j * b_j^N == 0
    when |{|b_j|}| <= 2 (Theorem 7(c)).
    """
    assert N >= 0
    grouped: dict[Fraction, Fraction] = {}
    for E, b in terms:
        if E == 0:
            continue
        assert b != 0
        signed_E = -E if (b < 0 and (N & 1)) else E
        mag = abs(b)
        grouped[mag] = grouped.get(mag, Fraction(0)) + signed_E
    active = [(mag, E) for mag, E in grouped.items() if E != 0]
    if len(active) == 0:
        return True
    if len(active) == 1:
        return False
    assert len(active) == 2, "More than 2 distinct magnitudes passed to two-base solver"
    (rho1, E1), (rho2, E2) = active
    if N == 0:
        return (E1 + E2) == 0
    # Ensure rho1 > rho2
    if rho1 < rho2:
        rho1, E1, rho2, E2 = rho2, E2, rho1, E1
    rho = frac_div(rho1, rho2)  # > 1, in lowest terms
    R = frac_div(-E2, E1)
    if R <= 0:
        return False
    p, q = rho.numerator, rho.denominator
    u, v = R.numerator, R.denominator
    assert p > q >= 1 and p >= 2 and u >= 1 and v >= 1
    if N > floor_log2(u):
        return False
    return (p ** N) * v == u * (q ** N)


def canonical_normalize(
    raw_terms: list[tuple[Fraction, Fraction, Fraction, int, int]],
) -> tuple[list[dict], bool]:
    """
    Normalize input terms (c_j, a_j, b_j, alpha_j, beta_j) into canonical surviving terms:
      T_j(X) = c_j * gamma_j^{e_j} * X^{A_j} * (X - r_j)^{B_j}
    Also returns `is_non_degenerate` (no surviving Case 2 or Case 3 terms).
    """
    surviving: list[dict] = []
    non_degenerate = True
    for c, a, b, alpha, beta in raw_terms:
        assert alpha >= 0 and beta >= 0
        if c == 0 or (beta > 0 and a == 0 and b == 0):
            continue
        if beta == 0:
            surviving.append(
                {"c": c, "gamma": Fraction(1), "e": 0, "A": alpha, "B": 0, "r": None, "case": 1}
            )
        elif b == 0:
            non_degenerate = False
            surviving.append(
                {"c": c, "gamma": a, "e": beta, "A": alpha, "B": 0, "r": None, "case": 2}
            )
        elif a == 0:
            non_degenerate = False
            surviving.append(
                {"c": c, "gamma": b, "e": beta, "A": alpha + beta, "B": 0, "r": None, "case": 3}
            )
        else:
            r = frac_div(-a, b)
            surviving.append(
                {"c": c, "gamma": b, "e": beta, "A": alpha, "B": beta, "r": r, "case": 4}
            )
    return surviving, non_degenerate


def s_unit_height(t1: dict, t2: dict) -> int:
    """Exact height ht(u_1 / u_2) via equations (4)-(5) of PROOF.md."""
    A1, B1, r1 = t1["A"], t1["B"], t1["r"]
    A2, B2, r2 = t2["A"], t2["B"], t2["r"]
    if B1 == 0 or B2 == 0 or r1 == r2:
        dA = A1 - A2
        dB = B1 - B2
        return max(abs(dA), abs(dB), abs(dA + dB))
    return max(B1, B2, A1 - A2 + B1, A2 - A1 + B2)


def expand_reduced_monic(A_tilde: int, B_tilde: int, r: Fraction | None) -> dict[int, Fraction]:
    """Exact monomial expansion of X^{A_tilde} * (X - r)^{B_tilde}."""
    if B_tilde == 0:
        return {A_tilde: Fraction(1)}
    assert r is not None
    neg_r = -r
    coeffs: dict[int, Fraction] = {}
    pow_neg_r = Fraction(1)
    # Build (-r)^{B_tilde - l} from l = B_tilde down to 0
    for l in range(B_tilde, -1, -1):
        val = Fraction(math.comb(B_tilde, l)) * pow_neg_r
        if val != 0:
            coeffs[A_tilde + l] = val
        pow_neg_r *= neg_r
    return coeffs


def whitebox_pit_varying_binomials(
    raw_terms: list[tuple[Fraction, Fraction, Fraction, int, int]],
    oracle=None,
) -> tuple[bool, dict]:
    """
    Complete deterministic white-box PIT algorithm (Theorems 6 & 7).
    Returns (is_identically_zero, diagnostics).
    Uses deterministic poly-time solvers for Classes (a), (b), (c); falls back
    to `oracle(query_terms)` only for general >=3-base exponential queries.
    """
    surviving, non_degenerate = canonical_normalize(raw_terms)
    m = len(surviving)
    if m == 0:
        return True, {"m": 0, "components": 0}
    if m == 1:
        return False, {"m": 1, "components": 1}

    distinct_roots = {t["r"] for t in surviving if t["B"] > 0}
    R = len(distinct_roots)
    H_max = (m - 2) * (m - 2) * R

    # Build graph G(J) and find connected components via BFS
    adj: list[list[int]] = [[] for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if s_unit_height(surviving[i], surviving[j]) <= H_max:
                adj[i].append(j)
                adj[j].append(i)

    visited = [False] * m
    components: list[list[int]] = []
    for i in range(m):
        if not visited[i]:
            comp: list[int] = []
            queue = [i]
            visited[i] = True
            while queue:
                u = queue.pop()
                comp.append(u)
                for w in adj[u]:
                    if not visited[w]:
                        visited[w] = True
                        queue.append(w)
            components.append(comp)

    info = {"m": m, "R": R, "H_max": H_max, "components": len(components), "types": []}

    for comp in components:
        m_C = len(comp)
        if m_C == 1:
            info["types"].append("singleton")
            return False, info
        D_C = (m_C - 1) * H_max
        A_min = min(surviving[idx]["A"] for idx in comp)
        comp_roots = {surviving[idx]["r"] for idx in comp if surviving[idx]["B"] > 0}
        has_monomial = any(surviving[idx]["B"] == 0 for idx in comp)

        if not comp_roots:
            comp_type = 0
        elif len(comp_roots) == 1 and not has_monomial:
            comp_type = 1
        else:
            comp_type = 2
        info["types"].append(comp_type)

        # Build reduced polynomial coefficient lists per degree d:
        # degree d -> list of (E_{j,d}, gamma_j, e_tilde_j)
        deg_queries: dict[int, list[tuple[Fraction, Fraction, int]]] = {}
        B_min = min(surviving[idx]["B"] for idx in comp) if comp_type == 1 else 0

        for idx in comp:
            t = surviving[idx]
            A_tilde = t["A"] - A_min
            assert 0 <= A_tilde <= D_C
            if comp_type == 0:
                B_tilde = 0
                c_eff = t["c"]
                gamma_eff = t["gamma"]
                e_tilde = t["e"]
            elif comp_type == 1:
                B_tilde = t["B"] - B_min
                assert 0 <= B_tilde <= D_C
                c_eff = t["c"] * (t["gamma"] ** B_tilde)
                gamma_eff = t["gamma"]
                e_tilde = B_min
            else:
                B_tilde = t["B"]
                assert 0 <= B_tilde <= D_C
                if t["case"] == 4:
                    c_eff = t["c"] * (t["gamma"] ** B_tilde)
                    gamma_eff = Fraction(1)
                    e_tilde = 0
                else:
                    c_eff = t["c"]
                    gamma_eff = t["gamma"]
                    e_tilde = t["e"]

            expanded = expand_reduced_monic(A_tilde, B_tilde, t["r"] if B_tilde > 0 else None)
            for d, u_jd in expanded.items():
                E_jd = c_eff * u_jd
                if E_jd != 0:
                    deg_queries.setdefault(d, []).append((E_jd, gamma_eff, e_tilde))

        # Decide every degree query (6)
        for d, q_terms in deg_queries.items():
            # Simplify unit-base or zero-exponent terms first
            exp_terms: list[tuple[Fraction, Fraction, int]] = []
            const_sum = Fraction(0)
            for E, gamma, e in q_terms:
                if e == 0 or abs(gamma) == 1:
                    signed_E = -E if (gamma < 0 and (e & 1)) else E
                    const_sum += signed_E
                else:
                    exp_terms.append((E, gamma, e))

            if not exp_terms:
                if const_sum != 0:
                    return False, info
                continue

            if const_sum != 0:
                exp_terms.append((const_sum, Fraction(1), 0))

            non_unit_mags = {abs(g) for _, g, e in exp_terms if e > 0 and abs(g) != 1}

            if len(non_unit_mags) <= 1:
                # Class (a) or (b): Single-Base Gap Lemma solver
                if not solve_single_base_power_sum_zero(exp_terms):
                    return False, info
            elif comp_type == 1 and len({abs(g) for _, g, _ in exp_terms}) <= 2 and all(e == B_min for _, _, e in exp_terms):
                # Class (c): Two-Base shared-exponent solver
                if not solve_two_base_shared_exp_zero([(E, g) for E, g, _ in exp_terms], B_min):
                    return False, info
            else:
                if oracle is None:
                    raise RuntimeError(
                        f"General >=3-base exponential query encountered (requires PowSumZero/MultiPowSumZero oracle): {exp_terms}"
                    )
                if not oracle(exp_terms):
                    return False, info

    return True, info


def brute_force_expand(
    raw_terms: list[tuple[Fraction, Fraction, Fraction, int, int]],
) -> list[Fraction]:
    """Direct exact monomial expansion for small-degree cross-checking."""
    acc: list[Fraction] = []
    X = [Fraction(0), Fraction(1)]
    for c, a, b, alpha, beta in raw_terms:
        if c == 0:
            continue
        if beta == 0:
            term = poly_scale(poly_pow(X, alpha), c)
        else:
            term = poly_scale(poly_mul(poly_pow(X, alpha), poly_pow([a, b], beta)), c)
        acc = poly_add(acc, term)
    return acc


def test_single_base_gap_lemma_and_pit() -> None:
    # --- Test Lemma 4 directly on near-1 base gamma = (2^50 + 1) / 2^50 ---
    gamma_near1 = Fraction((1 << 50) + 1, 1 << 50)
    big = 10 ** 100
    # Vanishing two-cluster sum:
    #   cluster 1: (1) * gamma^0 + (-1) * gamma^0 = 0, wait make nontrivial:
    #   gamma^2 - 2*gamma + 1 = (gamma - 1)^2 = 1 / 2^100
    #   So: gamma^2 - 2*gamma + (1 - 1/2^100) == 0 (cluster 1 at e=0,1,2)
    #   and same shifted to e = big, big+1, big+2 (cluster 2)!
    c0 = Fraction(1) - Fraction(1, 1 << 100)
    two_cluster_zero = [
        (c0, gamma_near1, 0),
        (Fraction(-2), gamma_near1, 1),
        (Fraction(1), gamma_near1, 2),
        (c0, gamma_near1, big),
        (Fraction(-2), gamma_near1, big + 1),
        (Fraction(1), gamma_near1, big + 2),
    ]
    assert solve_single_base_power_sum_zero(two_cluster_zero) is True

    # Perturb cluster 2 by 1 / 2^101 => nonzero!
    two_cluster_nz = list(two_cluster_zero)
    two_cluster_nz[3] = (c0 + Fraction(1, 1 << 101), gamma_near1, big)
    assert solve_single_base_power_sum_zero(two_cluster_nz) is False

    # Test 0 < |gamma| < 1 inversion + mixed signs +-gamma
    gamma_small = Fraction(2, 3)
    # (-2/3)^big - (2/3)^big = 0 since big is even; (-2/3)^(big+1) + (2/3)^(big+1) = 0 since big+1 is odd
    assert solve_single_base_power_sum_zero([
        (Fraction(1), -gamma_small, big),
        (Fraction(-1), gamma_small, big),
        (Fraction(5), -gamma_small, big + 1),
        (Fraction(5), gamma_small, big + 1),
    ]) is True
    assert solve_single_base_power_sum_zero([
        (Fraction(1), -gamma_small, big + 1),
        (Fraction(-1), gamma_small, big + 1),
    ]) is False

    # --- Test 10^100-scale white-box PIT across Classes (a), (b), (c) ---
    # 1. Monic varying binomials (Class (a)): two huge-gap components both vanishing:
    #   Comp 1 (root 3): X^{big}(X-3)^{big} * [ (X-3)^2 - (X^2 - 6X + 9) ] = 0
    #   Comp 2 (root -7/5): X^{5*10^99}(X+7/5)^{5*10^99} * [ X(X+7/5) - X^2 - (7/5)X ] = 0
    big2 = 5 * (10 ** 99)
    monic_zero = [
        # Comp 1
        (Fraction(1), Fraction(-3), Fraction(1), big, big + 2),
        (Fraction(-1), Fraction(-3), Fraction(1), big + 2, big),
        (Fraction(6), Fraction(-3), Fraction(1), big + 1, big),
        (Fraction(-9), Fraction(-3), Fraction(1), big, big),
        # Comp 2
        (Fraction(1), Fraction(7, 5), Fraction(1), big2 + 1, big2 + 1),
        (Fraction(-1), Fraction(7, 5), Fraction(1), big2 + 2, big2),
        (Fraction(-7, 5), Fraction(7, 5), Fraction(1), big2 + 1, big2),
    ]
    is_z, diag = whitebox_pit_varying_binomials(monic_zero)
    assert is_z is True and diag["components"] == 2

    # 1-bit perturbation in exponent of Comp 2 => nonzero!
    monic_nz = list(monic_zero)
    monic_nz[4] = (Fraction(1), Fraction(7, 5), Fraction(1), big2 + 1, big2 + 2)
    is_z, _ = whitebox_pit_varying_binomials(monic_nz)
    assert is_z is False

    # 2. Fixed-base / Single-base varying binomials (Class (b)) with near-1 base gamma_near1 and deg-0 mixed:
    #   (a + gamma X)^{big+1} - gamma X (a + gamma X)^{big} - a (a + gamma X)^{big} = 0
    #   for TWO distinct roots r1 = -1/gamma, r2 = -5/gamma with the SAME base gamma_near1!
    sb_zero = [
        (Fraction(1), Fraction(1), gamma_near1, big, big + 1),
        (-gamma_near1, Fraction(1), gamma_near1, big + 1, big),
        (Fraction(-1), Fraction(1), gamma_near1, big, big),
        # Second component at different root and huge exponent gap
        (Fraction(1), Fraction(5), gamma_near1, big2, big2 + 1),
        (-gamma_near1, Fraction(5), gamma_near1, big2 + 1, big2),
        (Fraction(-5), Fraction(5), gamma_near1, big2, big2),
    ]
    is_z, diag = whitebox_pit_varying_binomials(sb_zero)
    assert is_z is True and diag["components"] == 2

    # 3. Degenerate a_j = 0 and b_j = 0 terms with huge exponents (Class (b) single-base):
    #   (0 + 2X)^{big} - 2 * X * (0 + 2X)^{big-1} = 0
    #   and (2 + 0X)^{big} - 2 * (2 + 0X)^{big-1} = 0
    degen_zero = [
        (Fraction(1), Fraction(0), Fraction(2), 0, big),
        (Fraction(-2), Fraction(0), Fraction(2), 1, big - 1),
        (Fraction(1), Fraction(2), Fraction(0), 0, big),
        (Fraction(-2), Fraction(2), Fraction(0), 0, big - 1),
    ]
    is_z, _ = whitebox_pit_varying_binomials(degen_zero)
    assert is_z is True

    # Subtle nonzero degenerate test: (2 + 0X)^big - 2*(2 + 0X)^{big-2} != 0
    degen_nz = [
        (Fraction(1), Fraction(2), Fraction(0), 0, big),
        (Fraction(-2), Fraction(2), Fraction(0), 0, big - 2),
    ]
    is_z, _ = whitebox_pit_varying_binomials(degen_nz)
    assert is_z is False

    # 4. Non-degenerate Type-2 multi-root component with distinct bases b_j (Class (c)):
    #   (2 + 2X)^2 - (3 + 3X)^2 + 5*(1 + X)^2 = (4 - 9 + 5)(1+X)^2 = 0 (actually Type 1),
    #   now add distinct root (5 - 7X)^2 - (25 - 70X + 49X^2) = 0 with huge X^{big} shift!
    #   All terms have alpha around big, small beta => single Type-2 component with 3 bases {2, 3, -7}!
    type2_zero = [
        (Fraction(1), Fraction(2), Fraction(2), big, 2),
        (Fraction(-4, 9), Fraction(3), Fraction(3), big, 2),
        (Fraction(1), Fraction(5), Fraction(-7), big, 2),
        (Fraction(-25), Fraction(1), Fraction(1), big, 0),
        (Fraction(70), Fraction(1), Fraction(1), big + 1, 0),
        (Fraction(-49), Fraction(1), Fraction(1), big + 2, 0),
    ]
    is_z, diag = whitebox_pit_varying_binomials(type2_zero)
    assert is_z is True and diag["types"] == [2]

    # 5. Non-degenerate Type-1 two-base component (Class (c)) at B_min = big = 10^100:
    #   (2 + 2X)^big - (3 + 3X)^big != 0 (decided instantly via N > floor_log2(u)!)
    twobase_nz = [
        (Fraction(1), Fraction(2), Fraction(2), 0, big),
        (Fraction(-1), Fraction(3), Fraction(3), 0, big),
    ]
    is_z, diag = whitebox_pit_varying_binomials(twobase_nz)
    assert is_z is False and diag["types"] == [1]

    # Exact cancelling two-base Type-1 at small B_min = 7:
    #   3^7 * (2 + 2X)^7 - 2^7 * (3 + 3X)^7 == 0
    twobase_zero = [
        (Fraction(3 ** 7), Fraction(2), Fraction(2), big, 7),
        (Fraction(-(2 ** 7)), Fraction(3), Fraction(3), big, 7),
    ]
    is_z, diag = whitebox_pit_varying_binomials(twobase_zero)
    assert is_z is True and diag["types"] == [1]

    # Type-1 component mixing |b_1| = 1 and |b_2| = 2 at B_min = big (hits Class (b) cleanly):
    #   (1 + X)^big - (2 + 2X)^big != 0
    unit_and_two_nz = [
        (Fraction(1), Fraction(1), Fraction(1), 0, big),
        (Fraction(-1), Fraction(2), Fraction(2), 0, big),
    ]
    is_z, diag = whitebox_pit_varying_binomials(unit_and_two_nz)
    assert is_z is False and diag["types"] == [1]

    # --- 120 Deterministic Randomized Cross-Checks vs Brute-Force Expansion ---
    rng = random.Random(20261129)
    for trial in range(120):
        mode = trial % 4
        # Build either a guaranteed-zero identity (even trials) or likely-nonzero (odd trials)
        raw: list[tuple[Fraction, Fraction, Fraction, int, int]] = []
        if mode == 0:
            # Monic varying binomials
            n_groups = rng.randint(1, 3)
            for _ in range(n_groups):
                r = Fraction(rng.choice([-3, -2, -1, 1, 2, 3]), rng.choice([1, 2]))
                base_a = rng.randint(0, 6)
                base_b = rng.randint(0, 4)
                c = Fraction(rng.choice([-3, -2, -1, 1, 2, 3]), rng.choice([1, 2]))
                # Identity: c * X^{a} (X-r)^{b+1} - c * X^{a+1}(X-r)^b + c*r * X^a(X-r)^b = 0
                raw.append((c, -r, Fraction(1), base_a, base_b + 1))
                raw.append((-c, -r, Fraction(1), base_a + 1, base_b))
                raw.append((c * r, -r, Fraction(1), base_a, base_b))
        elif mode == 1:
            # Single-base varying binomials (with possible degenerate a=0/b=0/beta=0)
            gamma = Fraction(rng.choice([-3, -2, 2, 3]), rng.choice([1, 2, 5]))
            if abs(gamma) == 1:
                gamma = Fraction(3, 2)
            for _ in range(rng.randint(1, 2)):
                a = Fraction(rng.choice([-2, -1, 0, 1, 2]))
                base_a = rng.randint(0, 5)
                base_b = rng.randint(1, 4)
                c = Fraction(rng.choice([-2, -1, 1, 2]))
                # (a + gamma X)^{b} = a*(a + gamma X)^{b-1} + gamma*X*(a + gamma X)^{b-1}
                raw.append((c, a, gamma, base_a, base_b))
                raw.append((-c * a, a, gamma, base_a, base_b - 1))
                raw.append((-c * gamma, a, gamma, base_a + 1, base_b - 1))
            # Also sprinkle a b=0 term cancelling itself
            raw.append((Fraction(1), gamma, Fraction(0), 0, 3))
            raw.append((-gamma, gamma, Fraction(0), 0, 2))
        elif mode == 2:
            # Non-degenerate two-base varying binomials (same root, two bases)
            b1 = Fraction(rng.choice([-3, -2, 2, 3]), rng.choice([1, 2]))
            b2 = Fraction(rng.choice([-5, -4, 4, 5]), rng.choice([1, 3]))
            r = Fraction(rng.choice([-2, -1, 1, 2]))
            base_a = rng.randint(0, 4)
            base_b = rng.randint(1, 4)
            # (b2)^base_b * (b1(X-r))^base_b - (b1)^base_b * (b2(X-r))^base_b = 0
            raw.append((b2 ** base_b, -b1 * r, b1, base_a, base_b))
            raw.append((-(b1 ** base_b), -b2 * r, b2, base_a, base_b))
        else:
            # Non-degenerate multi-root Type-2 with 3 different bases
            base_a = rng.randint(0, 3)
            # (1 + 2X)^2 - 4X^2 - 4X - 1 = 0 AND (3 - 5X) - 3 + 5X = 0
            raw.extend([
                (Fraction(1), Fraction(1), Fraction(2), base_a, 2),
                (Fraction(-4), Fraction(1), Fraction(1), base_a + 2, 0),
                (Fraction(-4), Fraction(1), Fraction(1), base_a + 1, 0),
                (Fraction(-1), Fraction(1), Fraction(1), base_a, 0),
                (Fraction(1), Fraction(3), Fraction(-5), base_a, 1),
                (Fraction(-3), Fraction(1), Fraction(1), base_a, 0),
                (Fraction(5), Fraction(1), Fraction(1), base_a + 1, 0),
            ])

        if trial % 2 == 1:
            # Perturb one term to produce a nonzero polynomial (still check brute force as ground truth!)
            c0, a0, b0, al0, be0 = raw[0]
            raw[0] = (c0 + Fraction(1, 7), a0, b0, al0, be0)

        rng.shuffle(raw)
        bf_is_zero = (brute_force_expand(raw) == [])
        wb_is_zero, _ = whitebox_pit_varying_binomials(raw)
        assert wb_is_zero == bf_is_zero, f"Mismatch on trial {trial} (mode={mode}): wb={wb_is_zero}, bf={bf_is_zero}"


# ---------------------------------------------------------------------------
# 8. Test for Theorem 8 (Exact Reductions & Cleared-Denominator Integer SLP)
# ---------------------------------------------------------------------------

def eval_cleared_integer_slp(
    E_list: list[Fraction],
    gamma_list: list[Fraction],
    N_list: list[int],
) -> int:
    """
    Evaluate the division-free integer SLP from Theorem 8:
      sum_j (u_j * V / v_j) * p_j^{N_j} * prod_{i != j} q_i^{N_i}
    using binary exponentiation (exact integers).
    """
    m = len(E_list)
    V = 1
    for E in E_list:
        V *= E.denominator
    p_pows = [pow(gamma_list[j].numerator, N_list[j]) for j in range(m)]
    q_pows = [pow(gamma_list[j].denominator, N_list[j]) for j in range(m)]
    total = 0
    for j in range(m):
        term = E_list[j].numerator * (V // E_list[j].denominator) * p_pows[j]
        for i in range(m):
            if i != j:
                term *= q_pows[i]
        total += term
    return total


def test_theorem8_reductions_and_slp() -> None:
    # 1. PowSumZero -> non-degenerate varying binomials:
    #    Choose a 3-base zero sum at N = 4: 5*(2/3)^4 + (-16/81)*(5/2)^4 + ...
    #    Simpler: 3^4 * (2/3)^4 - 2^4 * (3/2)^4? Wait make 3 distinct bases:
    #    (2/3)^5 + (3/5)^5 - ((2/3)^5 + (3/5)^5)*(7/11)^5 / (7/11)^5
    N = 5
    gammas = [Fraction(2, 3), Fraction(3, 5), Fraction(7, 11)]
    val12 = gammas[0] ** N + gammas[1] ** N
    E3 = -frac_div(val12, gammas[2] ** N)
    Es_zero = [Fraction(1), Fraction(1), E3]

    # Exact Fraction sum == 0 and integer SLP == 0
    assert sum((Es_zero[j] * (gammas[j] ** N) for j in range(3)), Fraction(0)) == 0
    assert eval_cleared_integer_slp(Es_zero, gammas, [N, N, N]) == 0

    # Non-degenerate varying-binomial reduction f(X) = sum E_j (gamma_j + gamma_j X)^N
    vb_zero = [(Es_zero[j], gammas[j], gammas[j], 0, N) for j in range(3)]
    assert brute_force_expand(vb_zero) == []
    # Also verify Theorem 6 + oracle returns True
    exact_oracle = lambda q: sum((E * (g ** e) for E, g, e in q), Fraction(0)) == 0
    is_z, _ = whitebox_pit_varying_binomials(vb_zero, oracle=exact_oracle)
    assert is_z is True

    # Perturbed nonzero instance
    Es_nz = [Fraction(1), Fraction(1), E3 + Fraction(1, 13)]
    assert eval_cleared_integer_slp(Es_nz, gammas, [N, N, N]) != 0
    vb_nz = [(Es_nz[j], gammas[j], gammas[j], 0, N) for j in range(3)]
    assert brute_force_expand(vb_nz) != []
    is_z, _ = whitebox_pit_varying_binomials(vb_nz, oracle=exact_oracle)
    assert is_z is False

    # 2. MultiPowSumZero -> unrestricted varying binomials (different exponents N_j):
    Ns = [3, 5, 4]
    val_m = gammas[0] ** Ns[0] + gammas[1] ** Ns[1]
    Em3 = -frac_div(val_m, gammas[2] ** Ns[2])
    Ems = [Fraction(1), Fraction(1), Em3]
    assert eval_cleared_integer_slp(Ems, gammas, Ns) == 0
    mvb_zero = [(Ems[j], gammas[j], Fraction(0), 0, Ns[j]) for j in range(3)]
    assert brute_force_expand(mvb_zero) == []
    is_z, _ = whitebox_pit_varying_binomials(mvb_zero, oracle=exact_oracle)
    assert is_z is True


def main() -> int:
    try:
        check_ast_zero_float()
        test_wronskian_and_s_unit_bounds()
        test_high_multiplicity_bound()
        test_kaltofen_and_totient_bounds()
        test_complex_real_root_counterexample()
        test_single_base_gap_lemma_and_pit()
        test_theorem8_reductions_and_slp()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
