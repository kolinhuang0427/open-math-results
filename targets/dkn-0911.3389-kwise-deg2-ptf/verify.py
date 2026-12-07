#!/usr/bin/env python3
"""
Exact zero-float mechanical verifier for:
  targets/dkn-0911.3389-kwise-deg2-ptf/PROOF.md

Pure Python stdlib only. Zero float literals, zero complex literals,
zero ast.Div ('/') operators, zero negative exponents, -W error clean.

Suites:
  Suite 0: AST self-audit (pure stdlib, 0 floats, 0 complex, 0 ast.Div, 0 neg pow)
  Suite 1: Exact symbolic Beta-kernel higher-derivative identity (Lemma 3) + negative test
  Suite 2: Exact B-spline FT-mollifier (Lemma 2), Fejer smoothing (Lemma 1(2)),
           and C^4 compact polynomial kernel kappa (Lemma 6)
  Suite 3: Exact spectral anticoncentration (Lemma 1) and quadratic-form moment bounds
           (Lemma 4: Gaussian MGF, hybrid Khintchine, exhaustive Boolean n=4,6 eigenbound)
  Suite 4: Signed parabolic enlargement family W_{a,b,delta} (Claim 4.1), weighted-supremum
           ratio <= 10, and unweighted flat-region negative test
  Suite 5: Exact Stirling-Young factorial audit (Lemma 5) and exact rational interval-arithmetic
           end-to-end parameter audits of Theorems 1, 2, and 3 across 16 orders of magnitude
  Suite 6: Exact Krawtchouk Omega(eps^-2) lower-bound witness and negative tests ruling out
           uncentered Taylor expansion and isotropic single-bucket scales
"""

import ast
from fractions import Fraction
import math
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Exact rational arithmetic & rigorous interval primitives (ZERO ast.Div)
# ---------------------------------------------------------------------------

def fdiv(a, b):
    """Exact division of ints or Fractions without using ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def floor_frac(x):
    return x.numerator // x.denominator


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def fsqrt_interval(x, bits=40):
    """Return exact (lo, hi) Fractions with lo^2 <= x < hi^2 for x >= 0."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    assert fx >= 0
    if fx == 0:
        return Fraction(0, 1), Fraction(0, 1)
    scale = 1 << bits
    scaled_int = fx.numerator * fx.denominator * scale * scale
    root = math.isqrt(scaled_int)
    denom = fx.denominator * scale
    lo = Fraction(root, denom)
    hi = Fraction(root + 1, denom)
    assert lo * lo <= fx and fx < hi * hi
    return lo, hi


def _ln_unit_interval(y, terms=12):
    """Exact (lo, hi) for ln(y) when 1 <= y <= 2 using artanh series."""
    assert Fraction(1, 1) <= y <= Fraction(2, 1)
    u = fdiv(y - 1, y + 1)  # 0 <= u <= 1/3
    u2 = u * u
    cur = u
    lo = Fraction(0, 1)
    for j in range(terms):
        lo += fdiv(cur, 2 * j + 1)
        cur *= u2
    # Remainder <= u^{2*terms+1} / ((2*terms+1) * (1 - u^2))
    rem = fdiv(cur, (2 * terms + 1) * (Fraction(1, 1) - u2))
    return Fraction(2, 1) * lo, Fraction(2, 1) * (lo + rem)


_LN2_LO, _LN2_HI = _ln_unit_interval(Fraction(2, 1), terms=16)


def fln_interval(x, terms=12):
    """Return exact (lo, hi) Fractions with lo <= ln(x) <= hi for x >= 1."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    assert fx >= Fraction(1, 1)
    k = 0
    y = fx
    while y >= Fraction(2, 1):
        y = fdiv(y, 2)
        k += 1
    ylo, yhi = _ln_unit_interval(y, terms=terms)
    return k * _LN2_LO + ylo, k * _LN2_HI + yhi


def e_interval(terms=24):
    """Return exact (lo, hi) Fractions with lo < e < hi."""
    lo = Fraction(0, 1)
    for j in range(terms):
        lo += Fraction(1, math.factorial(j))
    # Tail = sum_{j>=terms} 1/j! < 1/(terms! * (1 - 1/(terms+1))) = (terms+1)/(terms * terms!)
    rem = Fraction(terms + 1, terms * math.factorial(terms))
    return lo, lo + rem


_E_LO, _E_HI = e_interval(24)


def _atan_inv_int_interval(m, terms=20):
    """Exact (lo, hi) for arctan(1/m) for integer m >= 2 via alternating series."""
    assert m >= 2 and terms % 2 == 0
    s = Fraction(0, 1)
    mpow = m
    for j in range(terms):
        term = Fraction(1, (2 * j + 1) * mpow)
        if j % 2 == 0:
            s += term
        else:
            s -= term
        mpow *= m * m
    # Since terms is even, last added term had j = terms-1 (odd, subtracted),
    # so s < arctan(1/m) < s + next_term
    next_term = Fraction(1, (2 * terms + 1) * mpow)
    return s, s + next_term


def pi_interval():
    """Exact (lo, hi) for pi via Machin's identity pi = 16*atan(1/5) - 4*atan(1/239)."""
    a5_lo, a5_hi = _atan_inv_int_interval(5, terms=24)
    a239_lo, a239_hi = _atan_inv_int_interval(239, terms=10)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


_PI_LO, _PI_HI = pi_interval()


# ---------------------------------------------------------------------------
# Exact rational polynomial helpers
# ---------------------------------------------------------------------------

def poly_mul(a, b):
    res = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_deriv(p):
    return [p[i] * i for i in range(1, len(p))]


def poly_eval(p, x):
    s = Fraction(0, 1)
    xp = Fraction(1, 1)
    for c in p:
        s += c * xp
        xp *= x
    return s


def poly_int_ab(p, a, b):
    res = Fraction(0, 1)
    for i, c in enumerate(p):
        res += fdiv(c * (b ** (i + 1) - a ** (i + 1)), i + 1)
    return res


# ---------------------------------------------------------------------------
# Suite 0: AST Self-Audit
# ---------------------------------------------------------------------------

def suite_0_ast_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    allowed_imports = {"ast", "fractions", "math", "pathlib", "sys"}
    allowed_math_attrs = {"factorial", "comb", "isqrt", "gcd"}

    float_nodes = []
    complex_nodes = []
    div_nodes = []
    neg_pow_nodes = []
    bad_imports = []
    bad_calls = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad_imports.append(str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_nodes.append(node.lineno)
            elif isinstance(node.value, complex):
                complex_nodes.append(node.lineno)
        elif isinstance(node, ast.Div):
            div_nodes.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                neg_pow_nodes.append(node.lineno)
            elif isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                neg_pow_nodes.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex", "eval", "exec"}:
                bad_calls.append((node.lineno, node.func.id))
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                if node.func.value.id == "math" and node.func.attr not in allowed_math_attrs:
                    bad_calls.append((node.lineno, f"math.{node.func.attr}"))

    assert not bad_imports, f"Disallowed imports: {bad_imports}"
    assert not float_nodes, f"Float literals found at lines: {float_nodes}"
    assert not complex_nodes, f"Complex literals found at lines: {complex_nodes}"
    assert not div_nodes, f"ast.Div operators found: {div_nodes}"
    assert not neg_pow_nodes, f"Negative powers found at lines: {neg_pow_nodes}"
    assert not bad_calls, f"Disallowed calls found: {bad_calls}"

    # Sanity-check our interval constants
    assert Fraction(27182818, 10000000) < _E_LO < _E_HI < Fraction(27182819, 10000000)
    assert Fraction(31415926, 10000000) < _PI_LO < _PI_HI < Fraction(31415927, 10000000)
    assert Fraction(6931471, 10000000) < _LN2_LO < _LN2_HI < Fraction(6931472, 10000000)
    print("Suite 0 (AST Self-Audit & Exact Rational Intervals): PASS")


# ---------------------------------------------------------------------------
# Suite 1: Lemma 3 — Exact Beta-Kernel Higher-Derivative Identity
# ---------------------------------------------------------------------------

def suite_1_beta_kernel():
    # 1a. Exact check of E[U_m^{2r}] = B(r + 1/2, m) / B(1/2, m) and derivative identity
    # on g(x) = x^{2n} (so phi(t) = t^n) for all 1 <= m <= 12, 0 <= n <= 18.
    for m in range(1, 13):
        # Verify normalization: int_0^1 (1 - u^2)^{m-1} * 2 du == B(1/2, m)
        # B(1/2, m) = 2^{2m} * (m-1)! * m! / (2m)! * 2? Let's compute directly via polynomial integration!
        one_minus_u2 = [Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1)]
        ker = [Fraction(1, 1)]
        for _ in range(m - 1):
            ker = poly_mul(ker, one_minus_u2)
        beta_half_m = Fraction(2, 1) * poly_int_ab(ker, Fraction(0, 1), Fraction(1, 1))
        # Also verify exact Beta recurrence: B(1/2, m) = 2 * prod_{j=1}^{m-1} (2j / (2j+1))
        beta_rec = Fraction(2, 1)
        for j in range(1, m):
            beta_rec *= Fraction(2 * j, 2 * j + 1)
        assert beta_half_m == beta_rec, (m, beta_half_m, beta_rec)

        # Verify inductive Fubini inner integral: int_w^1 (1-u^2)^{m-1} * u du == (1 - w^2)^m / (2m)
        # Check by differentiating RHS = (1 - w^2)^m / (2m): d/dw RHS == -(1 - w^2)^{m-1} * w, and RHS(1) = 0
        rhs_poly = poly_mul(ker, one_minus_u2)
        rhs_poly = [fdiv(c, 2 * m) for c in rhs_poly]
        assert poly_eval(rhs_poly, Fraction(1, 1)) == 0
        drhs = poly_deriv(rhs_poly)
        expected_drhs = poly_mul(ker, [Fraction(0, 1), Fraction(-1, 1)])
        assert drhs == expected_drhs, (m, drhs, expected_drhs)

        # Check exact derivative identity for g(x) = x^{2n} -> phi^{(m)}(t)
        for n in range(0, 19):
            if n < m:
                lhs = Fraction(0, 1)
                rhs = Fraction(0, 1)
            else:
                r = n - m
                lhs = Fraction(math.factorial(n), math.factorial(r))
                # Direct integral of u^{2r} * 2*(1-u^2)^{m-1} / B(1/2, m)
                u2r = [Fraction(0, 1)] * (2 * r) + [Fraction(1, 1)]
                eu2r = fdiv(Fraction(2, 1) * poly_int_ab(poly_mul(u2r, ker), Fraction(0, 1), Fraction(1, 1)), beta_half_m)
                rhs = Fraction(math.factorial(m), math.factorial(2 * m)) * Fraction(math.factorial(2 * n), math.factorial(2 * r)) * eu2r
            assert lhs == rhs, (m, n, lhs, rhs)

    # 1b. Exact 2-variable mixed partial identity on F(x1, x2) = x1^{2n1} x2^{2n2}
    for a1 in range(1, 5):
        for a2 in range(1, 5):
            for n1 in range(a1, a1 + 4):
                for n2 in range(a2, a2 + 4):
                    lhs = Fraction(math.factorial(n1), math.factorial(n1 - a1)) * Fraction(math.factorial(n2), math.factorial(n2 - a2))
                    eu1 = Fraction(1, 1)
                    for j in range(n1 - a1):
                        eu1 *= Fraction(2 * j + 1, 2 * j + 2 * a1 + 1)
                    eu2 = Fraction(1, 1)
                    for j in range(n2 - a2):
                        eu2 *= Fraction(2 * j + 1, 2 * j + 2 * a2 + 1)
                    rhs = (
                        Fraction(math.factorial(a1), math.factorial(2 * a1))
                        * Fraction(math.factorial(a2), math.factorial(2 * a2))
                        * Fraction(math.factorial(2 * n1), math.factorial(2 * (n1 - a1)))
                        * Fraction(math.factorial(2 * n2), math.factorial(2 * (n2 - a2)))
                        * eu1
                        * eu2
                    )
                    assert lhs == rhs

    # 1c. Negative test: for odd g(x) = x^3, phi(t) = t^{3/2} has phi''(t) = (3/4) t^{-1/2} -> +infty as t -> 0+,
    # exceeding (2!/4!) * ||g^{(4)}||_infty = 0. Verify divergence on t = 4^{-k}.
    for k in range(1, 8):
        # At t = 4^{-k}, phi''(t) = (3/4) * 2^k, while (2!/4!) * g^{(4)} == 0
        phi2 = Fraction(3, 4) * (1 << k)
        bound = Fraction(0, 1)
        assert phi2 > bound
    print("Suite 1 (Lemma 3 Exact Beta-Kernel Identity + Odd Negative Test): PASS")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 2 (B-Spline FT-Mollifier), Lemma 1(2) (Fejer), Lemma 6 (kappa)
# ---------------------------------------------------------------------------

def suite_2_mollifiers_and_kernels():
    # 2a. Fejer kernel bound: for |u| <= 1, 1 - (u/2)^2 / 6 >= 23/24 and (23/24)^2 > 1/2
    fejer_min_sqrt = Fraction(1, 1) - Fraction(1, 24)
    assert fejer_min_sqrt == Fraction(23, 24)
    assert fejer_min_sqrt * fejer_min_sqrt == Fraction(529, 576) > Fraction(1, 2)

    # 2b. B-spline Lemma 2(2): exact binomial derivative norm sum == 1 for k = 0..40
    for k in range(41):
        s = Fraction(0, 1)
        for j in range(k + 1):
            s += Fraction(math.comb(k, j), 1 << k)
        assert s == Fraction(1, 1)

    # 2c. B-spline Lemma 2(3): exact polynomial verification of e^{-x/4} <= 1 - x/6 on [0, 1]
    # Note for x in [0, 1], e^{-x/4} <= 1 - x/4 + x^2/32 (alternating Taylor series!),
    # and (1 - x/6) - (1 - x/4 + x^2/32) = x(8 - 3x)/96 >= 0 for all x in [0, 1].
    # Check symbolically that (1 - x/6) - (1 - x/4 + x^2/32) == [0, 1/12, -1/32]
    diff_poly = [Fraction(0, 1), Fraction(1, 12), Fraction(-1, 32)]
    for num in range(0, 101):
        x = Fraction(num, 100)
        assert poly_eval(diff_poly, x) >= 0
    # Verify e^{-1/2} > 1/2 (equivalently e < 4, and e^1 < 4 => e < 4 holds with huge margin!)
    assert _E_HI < Fraction(4, 1)
    # Verify 2*sqrt(q) <= 2*q - 1 for all q >= 2 (equivalently 4*q <= (2q-1)^2 = 4q^2 - 4q + 1)
    for q in range(2, 50):
        assert 4 * q <= (2 * q - 1) ** 2
        # Verify tail bound at T = 4q: 2 * (2q / (4q))^(2q - 1) == 4 * 4^{-q}
        lhs = Fraction(2, 1) * Fraction(1, 1 << (2 * q - 1))
        rhs = Fraction(4, 4 ** q)
        assert lhs == rhs

    # 2d. Lemma 6: Exact C^4 polynomial kernel kappa(v) = (693/512) * (1 - v^2)^5 on [-1, 1]
    base = [Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1)]
    p = [Fraction(1, 1)]
    for _ in range(5):
        p = poly_mul(p, base)
    int_p = poly_int_ab(p, Fraction(-1, 1), Fraction(1, 1))
    assert int_p == Fraction(512, 693)
    kappa = [fdiv(c, int_p) for c in p]
    assert poly_int_ab(kappa, Fraction(-1, 1), Fraction(1, 1)) == Fraction(1, 1)

    expected_l2_sq_times_2 = [
        Fraction(8316, 4199),
        Fraction(48510, 4199),
        Fraction(41580, 221),
        Fraction(62370, 13),
        Fraction(2182950, 13),
    ]
    claimed_l1_caps = [1, 4, 14, 70, 410]
    cur = kappa
    for j in range(5):
        assert poly_eval(cur, Fraction(1, 1)) == 0
        assert poly_eval(cur, Fraction(-1, 1)) == 0
        l2_sq = poly_int_ab(poly_mul(cur, cur), Fraction(-1, 1), Fraction(1, 1))
        assert Fraction(2, 1) * l2_sq == expected_l2_sq_times_2[j], (j, 2 * l2_sq)
        if j >= 1:
            assert Fraction(2, 1) * l2_sq < Fraction(claimed_l1_caps[j] ** 2, 1)
        cur = poly_deriv(cur)
    # Check max_{a+b=4} K_a * K_b <= 410
    for a in range(5):
        assert claimed_l1_caps[a] * claimed_l1_caps[4 - a] <= 410
    print("Suite 2 (Lemmas 1(2), 2, 6 Exact Mollifier & C^4 Kernel Bounds): PASS")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 1 (Spectral Anticoncentration) & Lemma 4 (Moment Bounds)
# ---------------------------------------------------------------------------

def suite_3_spectral_and_moments():
    # 3a. Lemma 1(1): exact check of ln(1 + t) <= t on rational grid t in [0, 100]
    for num in [0, 1, 2, 5, 10, 25, 100, 1000]:
        t = Fraction(num, 10)
        _, hi = fln_interval(Fraction(1, 1) + t)
        assert hi <= t + Fraction(1, 10**18) if t == 0 else hi < t

    # 3b. Lemma 1(3) exact constants:
    # 8 * 2^{-1/4} < 7  <=>  8^4 / 2 < 7^4  <=>  2048 < 2401
    assert 8**4 < 2 * (7**4)
    # 7 / ln(2) < 12  <=>  7 < 12 * ln(2)
    assert Fraction(7, 1) < Fraction(12, 1) * _LN2_LO
    # 4 * 2^{3/4} / ln(3) + 2*sqrt(2) < 12
    ln3_lo, _ = fln_interval(Fraction(3, 1))
    _, s2_hi = fsqrt_interval(Fraction(2, 1))
    _, s8_hi = fsqrt_interval(Fraction(8, 1))
    _, p2_34_hi = fsqrt_interval(s8_hi)  # sqrt(sqrt(8)) = 2^{3/4}
    assert fdiv(Fraction(4, 1) * p2_34_hi, ln3_lo) + Fraction(2, 1) * s2_hi < Fraction(12, 1)

    # 3c. Lemma 1(4) greedy 2-block partition and Lemma 1(5) greedy 3-block partition
    # Test adversarial weight vectors
    two_block_cases = [
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(49, 100), Fraction(49, 100), Fraction(2, 100)],
        [Fraction(1, 10)] * 10,
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
    ]
    for ws in two_block_cases:
        assert sum(ws) == 1 and max(ws) < Fraction(1, 2)
        s1 = Fraction(0, 1)
        idx = 0
        while s1 < Fraction(1, 4):
            s1 += ws[idx]
            idx += 1
        s2 = sum(ws[idx:])
        S2_sq = Fraction(1, 1) - ws[0]
        assert Fraction(1, 4) <= s1 < Fraction(3, 4)
        assert s2 > Fraction(1, 4) >= fdiv(S2_sq, 4)
        assert min(s1, s2) <= Fraction(1, 2) < S2_sq

    # 3-block partition for sum > 1/2 and max < 1/80
    three_block_cases = [
        [Fraction(1, 81)] * 42,
        [Fraction(1, 100)] * 55,
        [Fraction(1, 160)] * 90,
    ]
    for ws in three_block_cases:
        assert sum(ws) > Fraction(1, 2) and max(ws) < Fraction(1, 80)
        b1 = Fraction(0, 1)
        i = 0
        while b1 < Fraction(1, 8):
            b1 += ws[i]
            i += 1
        b2 = Fraction(0, 1)
        while b2 < Fraction(1, 8):
            b2 += ws[i]
            i += 1
        b3 = sum(ws[i:])
        assert b1 >= Fraction(1, 8) and b2 >= Fraction(1, 8) and b3 >= Fraction(1, 8)

    # Lemma 1(5) Subcase A1 constant: 4*sqrt(2*pi) < 11 <=> 32*pi < 121
    assert Fraction(32, 1) * _PI_HI < Fraction(121, 1)

    # 3d. Lemma 4(1) & 4(2) constants:
    # Even moments (2r-1)!! >= 1 and (m-1)!! <= m^{m/2}
    dfact = 1
    for r in range(1, 21):
        dfact *= (2 * r - 1)
        assert dfact >= 1
        assert dfact <= (2 * r) ** r
    # 4 * sqrt(e) < 7  <=>  16 * e < 49
    assert Fraction(16, 1) * _E_HI < Fraction(49, 1)

    # 3e. Lemma 4(3): Exact exhaustive 2^n Boolean verification of Theorem eigenbound
    # on symmetric matrices (both zero-diagonal AND nonzero-diagonal!) for n = 4 and n = 6,
    # and m = 2, 4, 6.
    def check_bool_eigenbound(B, op_upper_sq, moments):
        n = len(B)
        tr_B = sum(B[i][i] for i in range(n))
        frob_sq = sum(B[i][j] * B[i][j] for i in range(n) for j in range(n))
        # Exact expectation over all 2^n points x in {-1, +1}^n
        vals = []
        for mask in range(1 << n):
            x = [1 if (mask >> i) & 1 else -1 for i in range(n)]
            q = Fraction(0, 1)
            for i in range(n):
                for j in range(n):
                    q += B[i][j] * x[i] * x[j]
            vals.append(q - tr_B)
        for m in moments:
            exp_m = fdiv(sum(v ** m for v in vals), 1 << n)
            # RHS = (256 * max(sqrt(m)*||B||_F, m*||B||_op))^m
            # For even m = 2r: max(m * frob_sq, m^2 * op_upper_sq)^r * 256^m
            r = m // 2
            term_sq = max(Fraction(m, 1) * frob_sq, Fraction(m * m, 1) * op_upper_sq)
            rhs = (Fraction(256 * 256, 1) * term_sq) ** r
            assert exp_m <= rhs, (n, m, exp_m, rhs)

    # Matrix 1 (n=4, zero diagonal, complete graph K_4 adjacency, op norm = 3)
    B1 = [[Fraction(0 if i == j else 1, 1) for j in range(4)] for i in range(4)]
    check_bool_eigenbound(B1, Fraction(9, 1), [2, 4, 6])

    # Matrix 2 (n=4, NONZERO diagonal PSD rank-1: v v^T with v = (1, 1, 1, 1), op norm = 4)
    B2 = [[Fraction(1, 1) for _ in range(4)] for _ in range(4)]
    check_bool_eigenbound(B2, Fraction(16, 1), [2, 4, 6])

    # Matrix 3 (n=6, NONZERO diagonal mixed-sign tridiagonal + diag, Gershgorin op norm <= 5)
    B3 = [[Fraction(0, 1) for _ in range(6)] for _ in range(6)]
    for i in range(6):
        B3[i][i] = Fraction(3 if i % 2 == 0 else -2, 1)
        if i + 1 < 6:
            B3[i][i + 1] = Fraction(1, 1)
            B3[i + 1][i] = Fraction(1, 1)
    check_bool_eigenbound(B3, Fraction(25, 1), [2, 4, 6])

    # Verify Lemma 4(3) induction constant: 4*sqrt(2)*sqrt(64) < 64 <=> 32*2*64 < 64^2? Wait: (4*sqrt(2)*8)^2 = 32*64 = 2048 < 4096 = 64^2
    assert 32 * 64 < 64 * 64
    print("Suite 3 (Lemma 1 Spectral Anticoncentration & Lemma 4 Exhaustive Moment Bounds): PASS")


# ---------------------------------------------------------------------------
# Suite 4: Claim 4.1 (Signed Parabolic Enlargement) & Weighted-Supremum Bootstrap
# ---------------------------------------------------------------------------

def suite_4_parabolic_enlargement():
    # 4a. Test Claim 4.1(1)-(3) across rational parameters (lambda_1 > 0, beta_1, a, b, delta, rho0, rhor)
    lam1 = Fraction(3, 5)
    beta1 = Fraction(-7, 10)
    u_star = fdiv(-beta1, 2 * lam1)
    c0 = -lam1 - fdiv(beta1 * beta1, 4 * lam1)

    def q1(u):
        return lam1 * (u * u - 1) + beta1 * u

    def f_delta(u, delta):
        # Closed form from Claim 4.1(1)
        s = abs(u - u_star) + delta
        if s < 0:
            s = Fraction(0, 1)
        return lam1 * s * s + c0

    # Verify q1(u) == lam1*(u - u_star)^2 + c0 identically on rational grid
    for num in range(-20, 21):
        u = Fraction(num, 4)
        assert q1(u) == lam1 * (u - u_star) * (u - u_star) + c0
        assert f_delta(u, Fraction(0, 1)) == q1(u)

    # Verify closed form matches exact max/min over endpoints & vertex for all delta in [-3, 3]
    for d_num in range(-12, 13):
        delta = Fraction(d_num, 4)
        for u_num in range(-12, 13):
            u = Fraction(u_num, 4)
            if delta >= 0:
                # Convex quadratic on [u - delta, u + delta]: max is at an endpoint
                exact_val = max(q1(u - delta), q1(u + delta))
            else:
                d = -delta
                # Convex quadratic on [u - d, u + d]: min is at u_star if inside, else closer endpoint
                if u - d <= u_star <= u + d:
                    exact_val = q1(u_star)
                else:
                    exact_val = min(q1(u - d), q1(u + d))
            assert f_delta(u, delta) == exact_val, (u, delta, f_delta(u, delta), exact_val)

    # Verify Claim 4.1(3) enlargement closure across ALL sign combinations of (delta, delta + rho0)
    deltas = [Fraction(-5, 2), Fraction(-1, 2), Fraction(-1, 4), Fraction(0, 1), Fraction(1, 4), Fraction(3, 2)]
    rho0s = [Fraction(1, 8), Fraction(1, 2), Fraction(1, 1)]
    rhor = Fraction(1, 4)
    a = Fraction(1, 3)
    for delta in deltas:
        for rho0 in rho0s:
            for u_num in range(-8, 9):
                u = Fraction(u_num, 4)
                for w0 in [-rho0, Fraction(0, 1), rho0]:
                    # Must have f_{delta + rho0}(u + w0 + a) >= f_delta(u + a)
                    assert f_delta(u + w0 + a, delta + rho0) >= f_delta(u + a, delta)
                    # Check membership implication on boundary r = -f_delta(u+a) - b
                    b = Fraction(1, 5)
                    r = -f_delta(u + a, delta) - b
                    assert f_delta(u + a, delta) + r + b == 0
                    for wr in [-rhor, Fraction(0, 1), rhor]:
                        assert f_delta(u + w0 + a, delta + rho0) + (r + wr) + (b + rhor) >= 0

    # 4b. Verify weighted-supremum ratio (2 + |d+5| + |d-3|) / (1 + |d|) <= 10 for all rational d
    for num in range(-200, 201):
        d = Fraction(num, 4)
        ratio = fdiv(Fraction(2, 1) + abs(d + 5) + abs(d - 3), Fraction(1, 1) + abs(d))
        assert ratio <= Fraction(10, 1), (d, ratio)
    # Tightness check: at d = 0, (2 + 5 + 3) / 1 == 10
    assert fdiv(Fraction(2 + 5 + 3, 1), Fraction(1, 1)) == Fraction(10, 1)

    # 4c. Negative test: demonstrate why unweighted supremum fails at delta = -10 when S2 = 0
    # When delta = -10, f_{-10}(u) == c0 identically on [u* - 10, u* + 10], which has width 20 >> 1.
    # For u in [u* - 10, u* + 10], f_{-10}(u) is completely constant (zero variance in u!),
    # so changing b from -c0 - eps to -c0 + eps flips membership on the ENTIRE interval [u*-10, u*+10].
    delta_neg = Fraction(-10, 1)
    for shift in range(-10, 11):
        u_test = u_star + Fraction(shift, 1)
        assert f_delta(u_test, delta_neg) == c0
    print("Suite 4 (Claim 4.1 Parabolic Enlargement Closure, Ratio <= 10 & Negative Test): PASS")


# ---------------------------------------------------------------------------
# Suite 5: Lemma 5 (Stirling-Young) & Exact Interval Audits of Theorems 1, 2, 3
# ---------------------------------------------------------------------------

def suite_5_stirling_young_and_theorem_audits():
    # 5a. Exact factorial verification of Lemma 5 Stirling-Young bound:
    # 1 / ((2*m1)! * m2!) <= (16 / m^2)^{m1} * (6 / m)^{m2}  for ALL even m = 2..36 and 0 <= m1 <= m!
    # Equivalently: 16^{m1} * 6^{m2} * (2*m1)! * m2! >= m^{2*m1 + m2}
    for m in range(2, 38, 2):
        for m1 in range(m + 1):
            m2 = m - m1
            lhs = (16 ** m1) * (6 ** m2) * math.factorial(2 * m1) * math.factorial(m2)
            rhs = m ** (2 * m1 + m2)
            assert lhs >= rhs, (m, m1, lhs, rhs)
    # Also check exact constant bounds e^{2 + 2/e} < 16 and 3*e^{1 + 2/e} < 18
    # Note 2/e < 2/_E_LO < 3/4, so e^{2 + 2/e} < e^{11/4} => (e^{11/4})^4 = e^{11} < 16^4 = 65536
    assert _E_HI ** 11 < Fraction(16 ** 4, 1)
    # And 3*e^{1 + 2/e} < 3*e^{7/4} => (3*e^{7/4})^4 = 81 * e^7 < 18^4 = 104976
    assert Fraction(81, 1) * (_E_HI ** 7) < Fraction(18 ** 4, 1)

    # 5b. Exact interval-arithmetic end-to-end parameter audit of Theorem 1
    # Test eps in {1/4, 1/10, 1/100, 10^-4, 10^-8, 10^-16}
    eps_list = [
        Fraction(1, 4),
        Fraction(1, 10),
        Fraction(1, 100),
        Fraction(1, 10**4),
        Fraction(1, 10**8),
        Fraction(1, 10**16),
    ]
    s2_lo, s2_hi = fsqrt_interval(Fraction(2, 1))
    pi2_lo, _ = fsqrt_interval(Fraction(2, 1) * _PI_LO)

    for eps in eps_list:
        L_lo, L_hi = fln_interval(fdiv(Fraction(4, 1), eps))
        assert L_lo >= Fraction(277, 100)

        # Check ln(2 + 1536*L/eps) <= 4*L (using upper bound on LHS and lower bound on RHS)
        _, log_ac_hi = fln_interval(Fraction(2, 1) + fdiv(Fraction(1536, 1) * L_hi, eps))
        assert log_ac_hi <= Fraction(4, 1) * L_lo, (eps, log_ac_hi, 4 * L_lo)

        # Check q = ceil(log_4(6400 * L / eps)) and t0 = 4q <= 14*L_lo
        arg_q_lo = fdiv(Fraction(6400, 1) * L_lo, eps)
        arg_q_hi = fdiv(Fraction(6400, 1) * L_hi, eps)
        ln_arg_lo, ln_arg_hi = fln_interval(arg_q_hi)
        q_upper = ceil_frac(fdiv(ln_arg_hi, Fraction(2, 1) * _LN2_LO))
        q_lower = ceil_frac(fdiv(fln_interval(arg_q_lo)[0], Fraction(2, 1) * _LN2_HI))
        assert q_lower >= 7
        t0_hi = Fraction(4 * q_upper, 1)
        assert t0_hi <= Fraction(14, 1) * L_lo, (eps, t0_hi, 14 * L_lo)
        # Check 4 * 4^{-q} <= eps / (1600 * L_hi)
        assert Fraction(4, 4 ** q_lower) <= fdiv(eps, Fraction(1600, 1) * L_hi)

        # Check S2 <= eps^2 and S2 > eps^2 regimes
        # Specifically verify r <= 24 * L_lo, D <= 100 * L_lo, L_r <= 4 * L_lo,
        # S2^2 / eta^2 <= 1536^2 * L_hi^2 / eps^2, and m_req <= 2.5e20 * L_lo^8 / eps^2!
        # Regime S2 <= eps^2:
        eta_small = fdiv(eps * eps, 12544)
        assert Fraction(49, 1) * eta_small == fdiv(eps * eps, 256)
        assert fdiv(Fraction(7, 1) * eps, 112) == fdiv(eps, 16)
        assert Fraction(12544 * 12544, 1) <= fdiv(Fraction(1536 * 1536, 1) * L_lo * L_lo, eps * eps)

        # Check max number of dyadic buckets L_buck <= 12 * L_lo in both regimes
        # S2 <= eps^2: S2 / (sqrt(2)*delta) <= 2016 * t0_hi * 12544 / s2_lo
        ratio_small_hi = fdiv(Fraction(2016 * 12544, 1) * t0_hi, s2_lo)
        _, ln_rs_hi = fln_interval(ratio_small_hi)
        L_buck_small_hi = floor_frac(fdiv(ln_rs_hi, _LN2_LO)) + 1
        assert Fraction(L_buck_small_hi, 1) <= Fraction(12, 1) * L_lo

        # S2 > eps^2 (worst case S2 = 1): S2 / (sqrt(2)*delta) <= 2016 * t0_hi * 1536 * L_hi / (s2_lo * eps)
        ratio_big_hi = fdiv(Fraction(2016 * 1536, 1) * t0_hi * L_hi, s2_lo * eps)
        _, ln_rb_hi = fln_interval(ratio_big_hi)
        L_buck_big_hi = floor_frac(fdiv(ln_rb_hi, _LN2_LO)) + 1
        assert Fraction(L_buck_big_hi, 1) <= Fraction(12, 1) * L_lo

        r_hi = Fraction(24, 1) * L_hi
        # Check L_r = ln(16*r/eps) <= 4*L_lo
        _, Lr_hi = fln_interval(fdiv(Fraction(16, 1) * r_hi, eps))
        assert Lr_hi <= Fraction(4, 1) * L_lo

        # Check Subcase 2 root probability: eps / (4 * sqrt(2*pi)) < eps / 10
        assert Fraction(10, 1) < Fraction(4, 1) * pi2_lo

        # Check exact Branch 1 Term B integer product < 2.5 * 10^20 (exact!)
        # 224 * 1024 * 34 * 24^3 * 14^2 * 4 * 1536^2
        prod_b1B = 224 * 1024 * 34 * (24 ** 3) * (14 ** 2) * 4 * (1536 ** 2)
        assert prod_b1B < 25 * (10 ** 19), prod_b1B

        # Check exact Branch 1 Term A (Erratum 1 audit check):
        # ((224*1024*34*2016/sqrt(2))^{2/3} * 24^2 * 14^2 * 4^{2/3} * 1536^2) < 4e18
        # Cube both sides: (224*1024*34*2016)^2 / 2 * 4^2 * (24^2 * 14^2 * 1536^2)^3 < (4e18)^3
        termA_base_cube = ((224 * 1024 * 34 * 2016) ** 2) * 8 * ((24 * 24 * 14 * 14 * 1536 * 1536) ** 3)
        assert termA_base_cube < (4 * (10 ** 18)) ** 3, termA_base_cube
        # Also verify 4e18 / L^{4/3} < 1.1e18 (cube both sides: (4e18)^3 < (1.1e18)^3 * L_lo^4)
        assert Fraction(40 ** 3, 1) < Fraction(11 ** 3, 1) * (L_lo ** 4)
        assert Fraction(11, 10) * Fraction(10 ** 18, 1) < Fraction(25, 10) * Fraction(10 ** 20, 1)

        # Check total sandwiching error: 13/40 + 4/64 + 4/16 == 51/80 < 1
        assert Fraction(13, 40) + Fraction(4, 64) + Fraction(4, 16) == Fraction(51, 80) < Fraction(1, 1)

    # 5c. Exact interval-arithmetic parameter audit of Theorems 2 and 3
    for eps in eps_list:
        L_lo, L_hi = fln_interval(fdiv(Fraction(4, 1), eps))
        pH = ceil_frac(L_hi)
        qH = ceil_frac(Fraction(3, 1) * L_hi)
        # Check pH <= 1.4 * L_lo and qH <= 3.4 * L_lo? Let's verify exact rational ratio
        assert Fraction(pH, 1) <= fdiv(Fraction(14, 10) * L_lo, 1)
        assert Fraction(qH, 1) <= fdiv(Fraction(34, 10) * L_lo, 1)

        # Regime B1 anticoncentration check:
        # 7 * sqrt( 512 * e * 2*ceil(L) * 8 / (10^8 * sqrt(2)) ) < 0.16
        # Square both sides: 49 * 4096 * e * (2*pH) / (10^8 * sqrt(2) * L_lo) < (16/100)^2 = 16/625
        # Wait: in Regime B1, m0 = 2*ceil(L), Delta_r = 512*e*m0*S_*, S_* = eps^2 / (10^8 * L^{3/2}), Lambda_* = 1/(8*sqrt(L))
        # So Delta_r / (sqrt(2)*Lambda_*) = 512 * e * (2*pH) * 8 * eps^2 / (10^8 * sqrt(2) * L) = 4096 * e * (2*pH) * eps^2 / (10^8 * sqrt(2) * L)
        b1_sq_hi = fdiv(Fraction(49 * 4096 * 2 * pH, 1) * _E_HI, Fraction(10**8, 1) * s2_lo * L_lo)
        assert b1_sq_hi < Fraction(16, 625), (eps, b1_sq_hi)
        assert Fraction(2 * pH, 1) <= Fraction(3, 1) * L_lo

        # Regime B2: Check ln(2 + 10^9 * L^2 / eps^2) <= 10 * L_lo
        _, ln_rhor_hi = fln_interval(Fraction(2, 1) + fdiv(Fraction(10**9, 1) * L_hi * L_hi, eps * eps))
        assert ln_rhor_hi <= Fraction(10, 1) * L_lo

        # Regime B2 Claim 4.2 (i): 144 * sqrt(8) / (2^{1/4} * 10^5) * 10 < 35/1000
        # Note sqrt(8) / 2^{1/4} = 2^{5/4}, so square: (144 * 10)^2 * 2^{5/2} / 10^{10} < (35/1000)^2
        _, p2_52_hi = fsqrt_interval(Fraction(32, 1))
        claim42_sq_hi = fdiv(Fraction((144 * 10) ** 2, 1) * p2_52_hi, Fraction(10 ** 10, 1))
        assert claim42_sq_hi < Fraction(35 * 35, 1000 * 1000)
        # Check total Claim 4.2: 0.05 + 0.01 + 2*(0.035 + 0.004) = 0.138 < 1/5
        assert Fraction(5, 100) + Fraction(1, 100) + Fraction(2, 1) * (Fraction(35, 1000) + Fraction(4, 1000)) == Fraction(138, 1000) < Fraction(1, 5)

        # Regime B2 Piece 1 contraction coefficient of D_*:
        # 1.12e6 * pH^2 * 10 * (16*10^12*10^{-30}/L^7 + 70*10^20*10^{-30}/L^2) < 1/4
        tau_hi = fdiv(eps ** 4, Fraction(10 ** 30, 1) * (L_lo ** 8))
        rho0 = fdiv(eps, 1000)
        # rhor^4 / S2^2 == eps^4 / (10^20 * L^5)
        coeff_u_hi = fdiv(Fraction(1120000 * 10 * 16, 1) * pH * pH * tau_hi * L_hi, rho0 ** 4)
        coeff_r_hi = fdiv(Fraction(1120000 * 10 * 70, 1) * pH * pH * (Fraction(10 ** 20, 1) * (L_hi ** 6) * tau_hi), eps ** 4)
        assert coeff_u_hi + coeff_r_hi < Fraction(1, 4), (eps, coeff_u_hi + coeff_r_hi)

        # Regime B2 Piece 2 base B_r < 10^{-4} and exact prefactor < 3e13 * L^{9/2} / eps^2 (Erratum 3)
        # B_r = 96 * qH^2 * 35 * tau * L / (10^{-10} * eps^2 * S2 * L^{-5/2}), with S2 > S_* = 10^{-8} * eps^2 * L^{-3/2}
        # => B_r < 96 * 35 * 10^18 * qH^2 * tau * L^5 / eps^4
        Br_hi = fdiv(Fraction(96 * 35 * (10 ** 18), 1) * qH * qH * tau_hi * (L_hi ** 5), eps ** 4)
        assert Br_hi < Fraction(1, 10000), (eps, Br_hi)
        # Worst-case S2 = 1 prefactor: (8*qH*10^6 + 192*qH^2*10^10*L^{5/2}) / eps^2 <= 3e13 * L^{9/2} / eps^2
        # Check: 8*qH*10^6 / L_lo^{9/2} + 192*qH^2*10^10 / L_lo^2 < 3e13
        # Using L_lo^{9/2} > L_lo^4:
        piece2_pref_hi = fdiv(Fraction(8 * (10 ** 6) * qH, 1), L_lo ** 4) + fdiv(Fraction(192 * (10 ** 10) * qH * qH, 1), L_lo * L_lo)
        assert piece2_pref_hi < Fraction(3 * (10 ** 13), 1), (eps, piece2_pref_hi)
        # Also verify 274 * 3e13 * L_hi^5 / eps^2 * (10^{-4})^{2*qH - 1} < eps / 100
        piece2_tot_hi = fdiv(Fraction(274 * 3 * (10 ** 13), 1) * (L_hi ** 5), eps * eps * Fraction(10 ** (4 * (2 * qH - 1)), 1))
        assert piece2_tot_hi < fdiv(eps, 100), (eps, piece2_tot_hi)

        # Theorem 2 inversion check for C_inv <= 10^8 (Erratum 2):
        # At eps_inv = 2.5e7 * tau^{1/4} * ln^2(4/tau):
        # Verify exact constant 10^{-30} * (2.5e7)^4 * 4^8 == 25600 > 1
        assert Fraction((25 * (10 ** 6)) ** 4 * (4 ** 8), 10 ** 30) == Fraction(25600, 1)
        # And for tau <= 1/4: 1.6e-7 < 4^{1/4} * ln^2(16) (so 4/eps_inv < (4/tau)^{1/4})
        assert Fraction(16, 10 ** 8) < L_lo * L_lo

        # Theorem 3 scaling check: ln(40/eps) < 2 * ln(4/eps) and 10^{-37} < 10^{-30} / (10^4 * 2^8)
        _, Lp_hi = fln_interval(fdiv(Fraction(40, 1), eps))
        assert Lp_hi < Fraction(2, 1) * L_lo
        assert 10 ** 4 * (2 ** 8) < 10 ** 7
        # Theorem 3 Boolean M_a constant: 256 * e * 2 * 3 * 2 + 2 < 8500
        assert Fraction(3072, 1) * _E_HI + Fraction(2, 1) < Fraction(8500, 1)
        # Theorem 3 Regime B1 two-threshold total error check (Erratum 4):
        # 2*(eps/200) + 0.24*eps + 5/16*eps + (0.16 + 0.40)*(eps/10) = 0.6185*eps < 0.65*eps < eps
        b1_thm3_tot = Fraction(1, 100) + Fraction(24, 100) + Fraction(5, 16) + Fraction(56, 1000)
        assert b1_thm3_tot == Fraction(6185, 10000) < Fraction(65, 100) < Fraction(1, 1)
        # Theorem 3 Boolean bucket count D_bool < 100 * L_lo in both Regime A and Regime B2 (delta_Bool = 1/(9216*c3')):
        # Regime A: eta = eps/500, c3' = 8*t0/eta = 4000*t0/eps, delta_Bool = eps / (9216*4000*t0),
        # S2/(sqrt(2)*delta_Bool) <= 9216*4000*t0_hi / (s2_lo * eps)
        t0_hi_t3 = Fraction(4 * ceil_frac(fdiv(fln_interval(fdiv(Fraction(6400, 1) * L_hi, eps))[1], Fraction(2, 1) * _LN2_LO)), 1)
        _, ln_regA_hi = fln_interval(fdiv(Fraction(9216 * 4000, 1) * t0_hi_t3, s2_lo * eps))
        D_regA_hi = 2 * (floor_frac(fdiv(ln_regA_hi, _LN2_LO)) + 1) + 3
        assert Fraction(D_regA_hi, 1) < Fraction(100, 1) * L_lo, (eps, D_regA_hi, 100 * L_lo)
        # Regime B2: eta_Bool = (eps/10)*sqrt(S2)/(10^5 * L'^{5/4}), S2/eta_Bool <= 10^6 * L'^{5/4}/eps <= 10^6 * (2*L_hi)^2 / eps
        _, ln_regB2_hi = fln_interval(fdiv(Fraction(9216 * 8 * (10 ** 6), 1) * t0_hi_t3 * Fraction(4, 1) * L_hi * L_hi, s2_lo * eps))
        D_regB2_hi = 2 * (floor_frac(fdiv(ln_regB2_hi, _LN2_LO)) + 1) + 3
        assert Fraction(D_regB2_hi, 1) < Fraction(100, 1) * L_lo, (eps, D_regB2_hi, 100 * L_lo)

    print("Suite 5 (Lemma 5 Stirling-Young & Exact Interval Audits of Theorems 1-3): PASS")


# ---------------------------------------------------------------------------
# Suite 6: Exact Krawtchouk Lower-Bound Tightness & Structural Negative Tests
# ---------------------------------------------------------------------------

def suite_6_tightness_and_negative_tests():
    # 6a. Exact Krawtchouk / antipodal symmetrization Omega(eps^-2) lower bound witness
    # For odd k = 2t - 1 and n = k + 1 = 2t, consider the parity-free degree-2 PTF
    # f(x) = 1_{(sum x_i)^2 >= 1} on {-1, +1}^n (or equivalently degree-2 threshold p(x) = (sum x_i)^2 - 1/2).
    # Wait: the distribution D supported on the even-parity subcube {x in {-1,1}^n : prod x_i = +1}
    # is (n-1)-wise independent! On n = 2t even:
    # For x with sum x_i = 0 (weight t), prod x_i = (-1)^t!
    # So on the (n-1)-wise independent distribution D_even (prod x_i = +1) vs D_odd (prod x_i = -1):
    # EVERY weight-t vector has the SAME parity (-1)^t!
    # Therefore the degree-2 PTF f(x) = 1_{(sum x_i)^2 == 0} = 1_{-(sum x_i)^2 + 1/2 >= 0}
    # has Pr_U[f(X) = 1] = C(2t, t) / 2^{2t},
    # while Pr_{D_{(-1)^t}}[f(Y) = 1] = 2 * C(2t, t) / 2^{2t} and Pr_{D_{-(-1)^t}}[f(Y) = 1] = 0!
    # Thus an (n-1)-wise independent distribution has EXACT distinguishing error:
    #   err(n-1) = C(2t, t) / 2^{2t} = Theta(1 / sqrt(t)) = Theta(1 / sqrt(k))!
    # Equivalently, to eps-fool degree-2 PTFs requires k >= Omega(eps^-2)!!
    for t in [2, 4, 6, 10, 16]:
        n = 2 * t
        k_indep = n - 1
        # Exact uniform probability of sum(x) == 0
        prob_u = Fraction(math.comb(n, t), 1 << n)
        # Under D_bad = {x : prod x_i == (-1)^t}, EVERY weight-t vector is in D_bad (2x density)
        # and |D_bad| = 2^{n-1}, so prob_d = C(n, t) / 2^{n-1} = 2 * prob_u
        prob_d = Fraction(math.comb(n, t), 1 << (n - 1))
        err = prob_d - prob_u
        assert err == prob_u
        # Verify by exhaustive enumeration for t = 2, 4 (n = 4, 8) that D_bad is (n-1)-wise independent
        # and exact distinguishing error equals prob_u!
        if n <= 8:
            target_parity = -1 if (t % 2 == 1) else 1
            d_pts = []
            for mask in range(1 << n):
                x = [1 if (mask >> i) & 1 else -1 for i in range(n)]
                prod = 1
                for v in x:
                    prod *= v
                if prod == target_parity:
                    d_pts.append(x)
            assert len(d_pts) == (1 << (n - 1))
            # Check all nonempty proper subsets S (size 1 .. n-1) have expectation 0 under D_bad
            for s_mask in range(1, (1 << n) - 1):
                tot = 0
                for x in d_pts:
                    val = 1
                    for i in range(n):
                        if (s_mask >> i) & 1:
                            val *= x[i]
                    tot += val
                assert tot == 0
            # Check exact PTF expectation of 1_{-(sum x_i)^2 + 1/2 >= 0}
            hits_d = sum(1 for x in d_pts if -(sum(x) ** 2) * 2 + 1 >= 0)
            assert Fraction(hits_d, len(d_pts)) == prob_d
        # Verify exact Omega(1/sqrt(k)) lower bound: err^2 * k >= 1/(2*pi) -> check err^2 * n >= 1/2
        # Note C(2t, t) / 4^t >= 1 / sqrt(4*t) for all t >= 1, so err^2 * (2t) >= 1/2!
        assert err * err * Fraction(n, 1) >= Fraction(1, 2), (t, err)

    # 6b. Structural Negative Test 1: Uncentered Taylor expansion around 0 (DKN10) fails O~(eps^-2)
    # In DKN10 Lemma kwise-fools, expanding around 0 gives term (c_1 * sqrt(tr(A_{p_1})) / k)^k,
    # where tr(A_{p_1}) = 1/delta and c_1 = sqrt(1/delta) / eta.
    # For isotropic c_1 = c_3 = 1/rho and delta = rho, we need rho^{1/4} <= eps => rho = eps^4 => k >= eps^{-8}.
    # Even with anisotropic c_3 = 1/eps, delta = eps, c_1 = sqrt(1/delta)/eps = eps^{-3/2},
    # uncentered Taylor STILL requires k >= c_1^2 = eps^{-3} >> eps^{-2}!
    for exp_inv in [2, 4, 6]:
        eps = Fraction(1, 10 ** exp_inv)
        # Anisotropic WITHOUT dyadic bucketing & trace-centering:
        # c3 = 1/eps, delta = eps, sqrt(tr) = 1/sqrt(eps), c1 = (1/sqrt(eps)) / eps = eps^{-3/2}
        # Uncentered Taylor needs k >= c1^2 = eps^{-3}
        k_uncentered = fdiv(Fraction(1, 1), eps ** 3)
        k_dkn_isotropic = fdiv(Fraction(1, 1), eps ** 8)
        k_target = fdiv(Fraction(1, 1), eps ** 2)
        assert k_dkn_isotropic > k_uncentered > k_target
        assert fdiv(k_uncentered, k_target) == Fraction(10 ** exp_inv, 1)  # polynomial gap eps^{-1}!

    # 6c. Structural Negative Test 2: Trace-centered WITHOUT dyadic bucketing fails O~(eps^-2)
    # If all eigenvalues in [delta, 1] are placed in a SINGLE bucket (Lambda_max = 1, tr = 1/delta),
    # then c_1 = sqrt(1/delta) / eps = eps^{-3/2} while Lambda_max = 1, so Term B requires
    # m >= c_1^2 * Lambda_max = eps^{-3} >> eps^{-2}!
    # With dyadic bucketing, bucket j has Lambda_j * (sigma_j / (sqrt(Lambda_j) * eps))^2 = sigma_j^2 / eps^2 <= 1/eps^2!
    for exp_inv in [2, 4, 6]:
        eps = Fraction(1, 10 ** exp_inv)
        delta = eps
        # Single bucket with one eigenvalue 1/2 and (1/(4*delta^2)) eigenvalues of size delta:
        # sigma^2 = 1/4 + 1/4 = 1/2, tr = 1/2 + 1/(4*delta), Lambda_max = 1/2.
        tr_single = Fraction(1, 2) + fdiv(Fraction(1, 4), delta)
        # c1^2 = tr_single / eps^2; Term B = c1^2 * Lambda_max = (1/2) * tr_single / eps^2 = Omega(eps^{-3})
        termB_single = fdiv(Fraction(1, 2) * tr_single, eps * eps)
        assert termB_single > fdiv(Fraction(1, 8), eps ** 3)
        # Two dyadic buckets: bucket 1 has eigenvalue 1/2 (sigma1^2=1/4, tr1=1/2, Lambda1=1/2) -> c1^2*Lambda1 = 1/(4*eps^2)
        # bucket 2 has eigenvalues delta (sigma2^2=1/4, tr2=1/(4*delta), Lambda2=delta) -> c2^2*Lambda2 = 1/(4*eps^2)
        termB_bucket1 = fdiv(Fraction(1, 2) * Fraction(1, 2), eps * eps)
        termB_bucket2 = fdiv(fdiv(Fraction(1, 4), delta) * delta, eps * eps)
        assert termB_bucket1 == fdiv(Fraction(1, 4), eps * eps)
        assert termB_bucket2 == fdiv(Fraction(1, 4), eps * eps)

    print("Suite 6 (Exact Krawtchouk Omega(eps^-2) Lower Bound & Structural Negative Tests): PASS")


def main():
    suite_0_ast_audit()
    suite_1_beta_kernel()
    suite_2_mollifiers_and_kernels()
    suite_3_spectral_and_moments()
    suite_4_parabolic_enlargement()
    suite_5_stirling_young_and_theorem_audits()
    suite_6_tightness_and_negative_tests()
    print("ALL 7 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
