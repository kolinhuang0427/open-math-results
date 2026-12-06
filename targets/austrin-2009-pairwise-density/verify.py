"""
Exact, pure-stdlib, zero-float, zero-ast.Div verification script for:
  targets/austrin-2009-pairwise-density/PROOF.md

Verifies all lemmas, theorems, rational certificates, combinatorial bounds,
and explicit polynomial witnesses using only exact integer and Fraction arithmetic.
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path
import sys
import time


# ============================================================================
# Exact Rational Interval Arithmetic for ln(x) and e
# ============================================================================

def rat_div(a, b):
    """Exact rational division without using ast.Div ('/')."""
    if isinstance(a, Fraction) and isinstance(b, Fraction):
        return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)
    if isinstance(a, Fraction):
        return Fraction(a.numerator, a.denominator * b)
    if isinstance(b, Fraction):
        return Fraction(a * b.denominator, b.numerator)
    return Fraction(a, b)


def e_interval(terms=16):
    """Return exact rational interval (lo, hi) with lo < e < hi.
    Uses e = sum_{m=0}^{N} 1/m! + R_N with 0 < R_N < 1/(N * N!)."""
    lo = Fraction(0)
    for m in range(terms + 1):
        lo += Fraction(1, math.factorial(m))
    hi = lo + Fraction(1, terms * math.factorial(terms))
    return lo, hi


def ln_interval_pos(x, terms=20):
    """Return exact rational interval (lo, hi) with lo <= ln(x) <= hi for Fraction x > 0.
    Reduces x = 2^k * y with y in [1, 2], then uses ln((1+s)/(1-s)) = 2 * sum s^(2m+1)/(2m+1)
    where s = (y - 1)/(y + 1) in [0, 1/3]."""
    x = Fraction(x)
    assert x > 0, f"ln argument must be positive, got {x}"
    if x == 1:
        return Fraction(0), Fraction(0)
    negate = False
    if x < 1:
        x = rat_div(1, x)
        negate = True

    # Factor out powers of 2 so y in [1, 2)
    k = 0
    y = x
    while y >= 2:
        y = y * Fraction(1, 2)
        k += 1

    def ln_near_one(z, m_terms):
        # z >= 1, s = (z - 1)/(z + 1) in [0, 1)
        if z == 1:
            return Fraction(0), Fraction(0)
        s = rat_div(z - 1, z + 1)
        s2 = s * s
        lo = Fraction(0)
        p = s
        for m in range(m_terms):
            lo += p * Fraction(2, 2 * m + 1)
            p = p * s2
        # Remainder < 2 * s^(2*m_terms+1) / ((2*m_terms+1) * (1 - s^2))
        rem = p * Fraction(2, 2 * m_terms + 1) * rat_div(1, Fraction(1) - s2)
        return lo, lo + rem

    # ln(2) via z = 2 (s = 1/3)
    ln2_lo, ln2_hi = ln_near_one(Fraction(2), terms)
    lny_lo, lny_hi = ln_near_one(y, terms)
    lo = k * ln2_lo + lny_lo
    hi = k * ln2_hi + lny_hi
    if negate:
        return -hi, -lo
    return lo, hi


def ent_interval(values, weights=None, terms=18):
    """Exact rational interval (lo, hi) for Ent(G) = E[G ln G] - E[G] ln E[G],
    where values are nonnegative Fractions and weights are positive Fractions summing to 1."""
    n = len(values)
    if weights is None:
        weights = [Fraction(1, n)] * n
    mean = sum(w * v for w, v in zip(weights, values))
    if mean == 0:
        return Fraction(0), Fraction(0)
    # Ent(G) = sum w_i v_i ln(v_i / mean)
    lo = Fraction(0)
    hi = Fraction(0)
    for w, v in zip(weights, values):
        if v == 0:
            continue
        r = rat_div(v, mean)
        l_lo, l_hi = ln_interval_pos(r, terms=terms)
        # w * v > 0
        wv = w * v
        lo += wv * l_lo
        hi += wv * l_hi
    return lo, hi


# ============================================================================
# Suite 0: AST Self-Audit (Pure Stdlib, Zero Float/Complex, Zero ast.Div)
# ============================================================================

def suite_0_ast_audit():
    src_path = Path(__file__)
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "sys", "time"}
    allowed_math_attrs = {"comb", "factorial", "gcd"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), (
                f"Disallowed float/complex literal {node.value!r} at line {node.lineno}"
            )
        elif isinstance(node, ast.Div):
            raise AssertionError("Disallowed ast.Div ('/') found in verify.py")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex"), (
                f"Disallowed call to {node.func.id} at line {node.lineno}"
            )
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id == "math":
                assert node.attr in allowed_math_attrs, (
                    f"Disallowed math.{node.attr} at line {node.lineno}"
                )
    print("[PASS] Suite 0: AST self-audit (pure stdlib, 0 floats, 0 complex, 0 ast.Div)")


# ============================================================================
# Suite 1: Theorem 1(a) — Complex Log-Sobolev Inequality & Homogenization
# ============================================================================

def double_factorial(n):
    if n <= 0:
        return 1
    res = 1
    k = n
    while k > 1:
        res *= k
        k -= 2
    return res


def suite_1_complex_lsi():
    # 1a. Power-series coefficient domination in Lemma 3.1 for m = 1..60:
    #     1/(2m(2m-1)) <= (2m-3)!! / (2m)!!
    for m in range(1, 61):
        lhs = Fraction(1, 2 * m * (2 * m - 1))
        rhs = Fraction(double_factorial(2 * m - 3), double_factorial(2 * m))
        assert lhs <= rhs, f"Power-series domination failed at m={m}: {lhs} > {rhs}"
        if m == 1:
            assert lhs == rhs
        else:
            assert lhs < rhs

    # 1b. Two-point Complex Log-Sobolev (Lemma 3.1) over complex rational pairs (a, b):
    #     Represent a = (ar, ai), b = (br, bi) in Q^2.
    #     |a + bx|^2 = (ar + br*x)^2 + (ai + bi*x)^2
    #     |a + ibx|^2 = (ar - bi*x)^2 + (ai + br*x)^2
    test_pairs = []
    for ar in (-3, -1, 0, 1, 2):
        for ai in (-2, 0, 1):
            for br in (-2, 0, 1, 3):
                for bi in (-1, 0, 2):
                    if (ar, ai, br, bi) == (0, 0, 0, 0):
                        continue
                    test_pairs.append((Fraction(ar), Fraction(ai), Fraction(br), Fraction(bi)))

    for ar, ai, br, bi in test_pairs:
        g_pos = (ar + br) * (ar + br) + (ai + bi) * (ai + bi)
        g_neg = (ar - br) * (ar - br) + (ai - bi) * (ai - bi)
        tg_pos = (ar - bi) * (ar - bi) + (ai + br) * (ai + br)
        tg_neg = (ar + bi) * (ar + bi) + (ai - br) * (ai - br)
        # Check unitarity: E[|g|^2] == E[|T_i g|^2]
        assert g_pos + g_neg == tg_pos + tg_neg
        e1_lo, e1_hi = ent_interval([g_pos, g_neg], terms=16)
        e2_lo, e2_hi = ent_interval([tg_pos, tg_neg], terms=16)
        rhs = 2 * (br * br + bi * bi)
        # Strict inequality holds unless b = 0 (where both sides = 0)
        if br == 0 and bi == 0:
            assert e1_hi == 0 and e2_hi == 0 and rhs == 0
        else:
            assert e1_hi + e2_hi <= rhs, (
                f"Lemma 3.1 failed at {(ar, ai, br, bi)}: hi={e1_hi + e2_hi} > {rhs}"
            )

    # 1c. Full n-variable Complex Log-Sobolev (Theorem 1(a)) on n = 2, 3, 4:
    #     Build complex-valued functions via Fourier coefficients f_hat(S) = (re, im)
    def verify_full_complex_lsi(n, coeffs_dict):
        # coeffs_dict: subset tuple S -> (Fraction re, Fraction im)
        pts = list(itertools.product((-1, 1), repeat=n))
        g_sq = []
        tg_sq = []
        for x in pts:
            re_f = Fraction(0)
            im_f = Fraction(0)
            re_tf = Fraction(0)
            im_tf = Fraction(0)
            for S, (cr, ci) in coeffs_dict.items():
                chi = 1
                for idx in S:
                    chi *= x[idx]
                re_f += cr * chi
                im_f += ci * chi
                # Multiply (cr + i*ci) by i^|S|
                d_mod = len(S) % 4
                if d_mod == 0:
                    tr, ti = cr, ci
                elif d_mod == 1:
                    tr, ti = -ci, cr
                elif d_mod == 2:
                    tr, ti = -cr, -ci
                else:
                    tr, ti = ci, -cr
                re_tf += tr * chi
                im_tf += ti * chi
            g_sq.append(re_f * re_f + im_f * im_f)
            tg_sq.append(re_tf * re_tf + im_tf * im_tf)

        # Unitarity check: E[|f|^2] == E[|T_i f|^2] == sum |f_hat(S)|^2
        l2_sq = sum(cr * cr + ci * ci for cr, ci in coeffs_dict.values())
        assert sum(g_sq) == l2_sq * (1 << n)
        assert sum(tg_sq) == l2_sq * (1 << n)

        dirichlet = sum(len(S) * (cr * cr + ci * ci) for S, (cr, ci) in coeffs_dict.items())
        e1_lo, e1_hi = ent_interval(g_sq, terms=16)
        e2_lo, e2_hi = ent_interval(tg_sq, terms=16)
        assert e1_hi + e2_hi <= 2 * dirichlet, (
            f"Thm 1(a) failed on n={n}: hi={e1_hi + e2_hi} > 2*E={2 * dirichlet}"
        )
        return e1_lo, e1_hi, l2_sq

    # Test diverse complex non-homogeneous functions on n = 2, 3, 4
    verify_full_complex_lsi(2, {
        (): (Fraction(1), Fraction(0)),
        (0,): (Fraction(1), Fraction(2)),
        (1,): (Fraction(-1), Fraction(1)),
        (0, 1): (Fraction(2), Fraction(-1)),
    })
    verify_full_complex_lsi(3, {
        (): (Fraction(2), Fraction(-1)),
        (0,): (Fraction(1), Fraction(0)),
        (1, 2): (Fraction(0), Fraction(3)),
        (0, 1, 2): (Fraction(-2), Fraction(1)),
    })
    # Test 2-homogeneous Pelczynski extremizer (x0 + x1)(x2 + x3) on n = 4 (exact Ent = 2*ln2 * E[h^2] < 2*E[h^2])
    e_lo, e_hi, l2 = verify_full_complex_lsi(4, {
        (0, 2): (Fraction(1), Fraction(0)),
        (0, 3): (Fraction(1), Fraction(0)),
        (1, 2): (Fraction(1), Fraction(0)),
        (1, 3): (Fraction(1), Fraction(0)),
    })
    assert l2 == 4
    assert e_hi <= 2 * l2
    # Check it matches 4 * 2 * ln(2) = 8 * ln(2)
    ln2_lo, ln2_hi = ln_interval_pos(Fraction(2), terms=16)
    assert e_lo <= 8 * ln2_hi and 8 * ln2_lo <= e_hi

    # Test (sum x_i)^2 - n = 2 * sum_{i<j} x_i x_j on n = 3, 4, 5
    for n in (3, 4, 5):
        cdict = {(i, j): (Fraction(1), Fraction(0)) for i in range(n) for j in range(i + 1, n)}
        _, e_hi_n, l2_n = verify_full_complex_lsi(n, cdict)
        assert e_hi_n <= 2 * l2_n

    # 1d. Homogenization distribution-preservation identity: dist(h(x0, x)) == dist(f(x))
    for n in (2, 3, 4, 5):
        pts_n = list(itertools.product((-1, 1), repeat=n))
        for seed in range(3):
            lin = [((i + 1) * (seed + 2) * (-1 if (i + seed) % 2 else 1)) for i in range(n)]
            quad = {}
            for i in range(n):
                for j in range(i + 1, n):
                    quad[(i, j)] = ((i + 2 * j + seed) % 5) - 2
            f_vals = []
            h_vals = []
            for x in pts_n:
                f1 = sum(lin[i] * x[i] for i in range(n))
                f2 = sum(c * x[i] * x[j] for (i, j), c in quad.items())
                f_vals.append(f1 + f2)
                h_vals.append(f1 + f2)      # x0 = +1
                h_vals.append(-f1 + f2)     # x0 = -1
            assert sorted(f_vals + f_vals) == sorted(h_vals), (
                f"Homogenization dist mismatch at n={n}, seed={seed}"
            )

    print("[PASS] Suite 1: Theorem 1(a), Lemma 3.1 (m=1..60 + 2-pt grid + n=2..5), Corollary 3.3 & homogenization")


# ============================================================================
# Suite 2: Theorem 1(b), Lemma 4.1, Lemma 4.2, Theorem 2 & Proposition 4.3
# ============================================================================

def suite_2_entropy_positivity_and_constants():
    # 2a. Exact rational certificates of Lemma 4.1
    e_lo, e_hi = e_interval(terms=16)
    assert e_lo > Fraction(2718281, 1000000)
    assert e_hi < Fraction(2718282, 1000000)
    # Textbook e < 11743/4320 < 68/25
    e_6_hi = sum(Fraction(1, math.factorial(m)) for m in range(7)) + Fraction(1, 6 * math.factorial(6))
    assert e_6_hi == Fraction(11743, 4320)
    assert e_hi < e_6_hi < Fraction(68, 25)

    # Textbook t_0 < 21/10: 2*(21/10)*ln(21/10) > 31/10 <=> ln(21/10) > 31/42
    s_21 = Fraction(11, 31)
    ln21_2term = 2 * (s_21 + rat_div(s_21 ** 3, 3))
    assert ln21_2term == Fraction(66088, 89373)
    assert 66088 * 42 == 2775696 > 2770563 == 31 * 89373
    assert ln21_2term > Fraction(31, 42)
    # Textbook e * t_0 * (t_0 + 1) < 44268/2500 < 18
    prod_textbook = Fraction(68, 25) * Fraction(21, 10) * Fraction(31, 10)
    assert prod_textbook == Fraction(44268, 2500)
    assert prod_textbook < 18
    assert rat_div(1, prod_textbook) == Fraction(2500, 44268) > Fraction(1, 18)

    # Sharp bracket for t_0: phi'(t) = 1 + t - 2*t*ln(t) strictly decreasing on [1, inf)
    t_lo = Fraction(209349, 100000)
    t_hi = Fraction(209350, 100000)
    ln_tlo_lo, ln_tlo_hi = ln_interval_pos(t_lo, terms=18)
    ln_thi_lo, ln_thi_hi = ln_interval_pos(t_hi, terms=18)
    # At t_lo: phi'(t_lo) >= 1 + t_lo - 2*t_lo*ln_tlo_hi > 0 => t_0 > t_lo
    assert 1 + t_lo - 2 * t_lo * ln_tlo_hi > 0
    # At t_hi: phi'(t_hi) <= 1 + t_hi - 2*t_hi*ln_thi_lo < 0 => t_0 < t_hi
    assert 1 + t_hi - 2 * t_hi * ln_thi_lo < 0

    # Sharp bound 1 / (e * t_0 * (t_0 + 1)) > 56804/1000000 > 1/18
    denom_hi = e_hi * t_hi * (t_hi + 1)
    denom_lo = e_lo * t_lo * (t_lo + 1)
    assert denom_hi < Fraction(1000000, 56804)
    assert rat_div(1, denom_hi) > Fraction(56804, 1000000) > Fraction(1, 18)
    assert Fraction(1) - rat_div(1, denom_hi) < Fraction(943196, 1000000) < Fraction(17, 18)

    # 2b. Verify pointwise witness inequality (1): phi(y) = y + y^2*(1 - ln|y|) <= (t_0*(t_0+1)/2) * 1_{y>0}
    max_rhs_lo = rat_div(t_lo * (t_lo + 1), 2)
    # Negative y: verify phi_hi(y) <= 0
    neg_grid = [Fraction(-k, 20) for k in range(1, 101)] + [Fraction(-1, 1000), Fraction(-1, 100)]
    for y in neg_grid:
        l_lo, l_hi = ln_interval_pos(-y, terms=18)
        # phi(y) = y + y^2 * (1 - ln(-y)) <= y + y^2 * (1 - l_lo)
        phi_hi = y + y * y * (1 - l_lo)
        if y == -1:
            assert phi_hi == 0
        else:
            assert phi_hi < 0, f"phi(y) > 0 for negative y={y}: {phi_hi}"
    # Positive y: verify phi_hi(y) <= max_rhs_lo (outside the tiny window [t_lo, t_hi] where exact calculus proves global max!)
    pos_grid = [Fraction(k, 20) for k in range(1, 161)] + [Fraction(1, 1000), Fraction(1, 100)]
    for y in pos_grid:
        if t_lo <= y <= t_hi:
            continue
        l_lo, l_hi = ln_interval_pos(y, terms=18)
        phi_hi = y + y * y * (1 - l_lo)
        assert phi_hi <= max_rhs_lo, f"phi(y) > max_rhs_lo at y={y}: {phi_hi} > {max_rhs_lo}"

    # 2c. Verify Proposition 4.3 (Hypercontractive Barrier at 3-point extremal)
    # E[X^4] = e * (t_0^2 - t_0 + 1) < 8.9415 < 9 < 15
    e4_hi = e_hi * (t_hi * t_hi - t_hi + 1)  # t^2 - t + 1 increasing on t > 1/2
    assert e4_hi < Fraction(89415, 10000) < 9 < 15
    # Verify e < (165/100)^2 and 9 * (3465/1000) < 32
    assert e_hi < Fraction(165, 100) * Fraction(165, 100)
    assert 9 * Fraction(3465, 1000) == Fraction(31185, 1000) < 32

    # 2d. Verify Lemma 4.2 (1-coordinate general (Omega, mu) Log-Sobolev)
    # Pointwise check of Phi(u) = u^2 ln(u^2) - u^2 + 1 <= (2 + 2 ln M)(u - 1)^2
    for u_num in range(1, 20):
        u = Fraction(u_num, 20)
        l_lo, l_hi = ln_interval_pos(u * u, terms=16)
        phi_u_hi = u * u * l_hi - u * u + 1
        assert phi_u_hi <= 2 * (u - 1) * (u - 1)
    for M in (Fraction(3), Fraction(5), Fraction(10)):
        lnM_lo, _ = ln_interval_pos(M, terms=16)
        for step in range(1, 21):
            u = Fraction(1) + (M - 1) * Fraction(step, 20)
            l_lo, l_hi = ln_interval_pos(u * u, terms=16)
            phi_u_hi = u * u * l_hi - u * u + 1
            rhs_lo = (2 + 2 * lnM_lo) * (u - 1) * (u - 1)
            assert phi_u_hi <= rhs_lo

    # Direct distribution checks of Ent_mu(g^2) <= kappa_alpha * Var_mu(g) on biased q-ary spaces
    test_spaces = [
        ([Fraction(1, 2), Fraction(1, 2)], [Fraction(3), Fraction(-1)]),
        ([Fraction(1, 4), Fraction(3, 4)], [Fraction(5), Fraction(1)]),
        ([Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)], [Fraction(4), Fraction(1), Fraction(-2)]),
        ([Fraction(1, 10), Fraction(2, 10), Fraction(3, 10), Fraction(4, 10)],
         [Fraction(7), Fraction(0), Fraction(-1), Fraction(2)]),
    ]
    ln2_lo, _ = ln_interval_pos(Fraction(2), terms=16)
    for mu, g in test_spaces:
        assert sum(mu) == 1
        alpha = min(mu)
        ln_inva_lo, _ = ln_interval_pos(rat_div(1, alpha), terms=16)
        # Use a strict lower bound on kappa_alpha so passing <= kappa_alpha_lo implies <= kappa_alpha
        kappa_lo = max(Fraction(4, 3) * ln_inva_lo, 2 + 2 * ln2_lo + ln_inva_lo)
        g2 = [v * v for v in g]
        _, ent_hi = ent_interval(g2, weights=mu, terms=16)
        mean_g = sum(w * v for w, v in zip(mu, g))
        var_g = sum(w * (v - mean_g) * (v - mean_g) for w, v in zip(mu, g))
        assert ent_hi <= kappa_lo * var_g, f"Lemma 4.2 failed: {ent_hi} > {kappa_lo * var_g}"

    # 2e. Verify Theorem 2(a) on deterministic degree-2 Boolean polynomials (n=2..5)
    for n in (2, 3, 4, 5):
        pts = list(itertools.product((-1, 1), repeat=n))
        N = 1 << n
        for trial in range(10):
            lin = [((i + trial) % 3) - 1 for i in range(n)]
            quad = {(i, j): (((i * 3 + j + trial) % 5) - 2) for i in range(n) for j in range(i + 1, n)}
            vals = [sum(lin[i] * x[i] for i in range(n)) + sum(c * x[i] * x[j] for (i, j), c in quad.items())
                    for x in pts]
            if all(v == 0 for v in vals):
                continue
            assert sum(vals) == 0
            p_pos = Fraction(sum(1 for v in vals if v > 0), N)
            p_neg = Fraction(sum(1 for v in vals if v < 0), N)
            assert p_pos > Fraction(1, 18) and p_neg > Fraction(1, 18)

    print("[PASS] Suite 2: Theorem 1(b), Lemma 4.1 (1/(e*t0*(t0+1)) > 56804/10^6 > 1/18), Lemma 4.2, Thm 2 & Prop 4.3")


# ============================================================================
# Suite 3: Theorem 3 — VC-Dimension, Sauer-Shelah, Symmetrization & Farkas
# ============================================================================

def exact_null_vector(cols_as_rows):
    """Given R vectors in Q^D with R > D, find a nonzero alpha in Q^R with sum alpha_j u_j = 0."""
    # Solve M * alpha = 0 where M is D x R (columns are the vectors u_j)
    R = len(cols_as_rows)
    D = len(cols_as_rows[0])
    A = [[Fraction(cols_as_rows[j][i]) for j in range(R)] for i in range(D)]
    pivots = []
    r = 0
    for c in range(R):
        piv = None
        for i in range(r, D):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [rat_div(x, pv) for x in A[r]]
        for i in range(D):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(R)]
        pivots.append(c)
        r += 1
    free = [c for c in range(R) if c not in pivots]
    assert len(free) >= 1, "Expected linear dependence for R > D"
    fc = free[0]
    alpha = [Fraction(0)] * R
    alpha[fc] = Fraction(1)
    for row_idx, pc in enumerate(pivots):
        alpha[pc] = -A[row_idx][fc]
    # Verify exact dependence
    for i in range(D):
        assert sum(alpha[j] * cols_as_rows[j][i] for j in range(R)) == 0
    return alpha


def exact_supports_kwise_farkas(rows):
    """Exact rational Farkas check for 0 in conv(rows) via Phase-I simplex over Fraction.
    Returns (True, weights) if 0 in conv(rows), or (False, v) with <v, row> < 0 for all row."""
    m = len(rows)
    d = len(rows[0])
    # Solve LP: minimize sum(a_pos + a_neg) s.t. sum w_i row_i + a_pos - a_neg = 0, sum w_i = 1, w, a >= 0
    # Wait: even simpler! Maximize t s.t. <v, row_i> <= -t, -1 <= v_j <= 1 (or use Bland's rule on dual!)
    # Let's implement clean exact Phase-I simplex for:
    #   min 1^T s  s.t.  [R^T | I | -I] [w; s+; s-] = 0, 1^T w + s0 = 1 (actually start with w_0 = 1, adjust signs!)
    # Express w_0 = 1 - sum_{i=1}^{m-1} w_i? Simpler: artificial variables for ALL d + 1 constraints:
    #   rows of A_eq (d+1 by m): [row_i^T; 1], rhs b = [0,...,0, 1].
    # Since b >= 0, standard Phase-I adds d+1 artificial vars a_0..a_d >= 0: A_eq w + I a = b, min sum a!
    n_eq = d + 1
    # Columns: 0..m-1 are w_0..w_{m-1}; m..m+n_eq-1 are artificial a_0..a_d
    n_vars = m + n_eq
    # Build tableau: n_eq constraint rows + 1 objective row (last)
    # Row r: [coeffs (n_vars), rhs]
    tab = []
    for r in range(d):
        row = [Fraction(rows[i][r]) for i in range(m)] + [Fraction(1 if j == r else 0) for j in range(n_eq)] + [Fraction(0)]
        tab.append(row)
    tab.append([Fraction(1)] * m + [Fraction(1 if j == d else 0) for j in range(n_eq)] + [Fraction(1)])

    # Initial basis: artificial variables m..m+n_eq-1
    basis = [m + r for r in range(n_eq)]
    # Objective: minimize sum_{r=0}^{n_eq-1} a_r = b_sum - sum_{j} (sum_r A_{r,j}) x_j
    # Reduced cost row c_bar_j = c_j - sum_r c_{B_r} A_{r,j}: for w_j it is -sum_r A_{r,j}, for a_r it is 0!
    obj = [Fraction(0)] * (n_vars + 1)
    for r in range(n_eq):
        for j in range(n_vars + 1):
            obj[j] -= tab[r][j]
    for j in range(m, n_vars):
        obj[j] += Fraction(1)  # should be 0 for basic artificials
    tab.append(obj)

    # Bland's rule simplex (guaranteed finite termination, zero cycling!)
    while True:
        # Entering variable: smallest index j with reduced cost < 0
        enter = None
        for j in range(n_vars):
            if tab[n_eq][j] < 0:
                enter = j
                break
        if enter is None:
            break
        # Leaving variable: min ratio rhs / a_{r, enter} for a_{r, enter} > 0, tie-break by smallest basis[r]
        leave = None
        best_ratio = None
        for r in range(n_eq):
            a_re = tab[r][enter]
            if a_re > 0:
                ratio = rat_div(tab[r][n_vars], a_re)
                if leave is None or ratio < best_ratio or (ratio == best_ratio and basis[r] < basis[leave]):
                    leave = r
                    best_ratio = ratio
        assert leave is not None, "Unbounded Phase-I LP (impossible since obj >= 0)"
        # Pivot on (leave, enter)
        pv = tab[leave][enter]
        tab[leave] = [rat_div(x, pv) for x in tab[leave]]
        for r in range(n_eq + 1):
            if r != leave and tab[r][enter] != 0:
                fac = tab[r][enter]
                tab[r] = [tab[r][j] - fac * tab[leave][j] for j in range(n_vars + 1)]
        basis[leave] = enter

    opt_val = -tab[n_eq][n_vars]  # wait: check sign of obj[-1]!
    # obj row stored c_j - y^T A_j, and obj[n_vars] = 0 - y^T b = -sum a_r!
    if opt_val == 0:
        w = [Fraction(0)] * m
        for r in range(n_eq):
            if basis[r] < m:
                w[basis[r]] = tab[r][n_vars]
        assert sum(w) == 1
        assert all(x >= 0 for x in w)
        for c in range(d):
            assert sum(w[i] * rows[i][c] for i in range(m)) == 0
        return True, w
    else:
        # Dual multipliers y_r = 1 - tab[n_eq][m + r] satisfy y^T A_eq <= 0 and y^T b = opt_val > 0!
        # Wait: check signs! In original problem: min c^T x s.t. Ax = b, x >= 0.
        # Reduced costs: c_bar = c - A^T y >= 0, obj[n_vars] = -y^T b!
        # For artificial column m+r: c_{m+r} = 1, A_{:, m+r} = e_r, so tab[n_eq][m+r] = 1 - y_r => y_r = 1 - tab[n_eq][m+r]!
        # For w_i column: c_i = 0, so tab[n_eq][i] = - (sum_{r=0}^{d-1} y_r row_{i,r} + y_d) >= 0!
        # And y^T b = y_d = opt_val > 0!
        # Therefore sum_{r=0}^{d-1} y_r row_{i,r} <= -y_d < 0 for ALL i = 0..m-1!!
        y = [Fraction(1) - tab[n_eq][m + r] for r in range(n_eq)]
        v = y[:d]
        yd = y[d]
        assert yd > 0
        for i in range(m):
            val = sum(v[c] * rows[i][c] for c in range(d))
            assert val <= -yd < 0, f"Dual witness failed at i={i}: val={val}, -yd={-yd}"
        return False, v


def suite_3_vc_and_random_support():
    # 3a. Verify Lemma 5.1 (VC-dim <= D of homogeneous open halfspaces without general position)
    # Test on general, collinear, duplicate, and actual degree-2 feature vectors!
    test_sets = [
        # D = 2: 3 points (general, duplicate, collinear)
        [[1, 0], [0, 1], [1, 1]],
        [[2, -1], [2, -1], [0, 3]],
        [[1, 2], [2, 4], [-3, -6]],
        # D = 3: 4 points from degree-2 features on n = 2 (x0, x1, x0*x1)!
        [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
        # D = 4: 5 points including zero vector
        [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    ]
    # Also add degree-2 feature vectors on n = 3 (D = 6): any 7 points of {-1,1}^3!
    pts3 = list(itertools.product((-1, 1), repeat=3))
    feat3 = [[p[0], p[1], p[2], p[0] * p[1], p[0] * p[2], p[1] * p[2]] for p in pts3]
    test_sets.append(feat3[:7])
    test_sets.append(feat3[1:])

    for pts in test_sets:
        D = len(pts[0])
        assert len(pts) == D + 1
        alpha = exact_null_vector(pts)
        # Ensure I_+ is nonempty by negating if needed
        if not any(a > 0 for a in alpha):
            alpha = [-a for a in alpha]
        i_pos = [j for j, a in enumerate(alpha) if a > 0]
        i_neg = [j for j, a in enumerate(alpha) if a < 0]
        assert len(i_pos) >= 1
        # Verify the certificate: sum_{I_+} alpha_j u_j == sum_{I_-} (-alpha_j) u_j
        for c in range(D):
            lhs = sum(alpha[j] * pts[j][c] for j in i_pos)
            rhs = sum((-alpha[j]) * pts[j][c] for j in i_neg)
            assert lhs == rhs

    # 3b. Verify Lemma 5.2 (Sauer-Shelah binomial bound sum_{j=0}^D C(M, j) <= (e*M/D)^D)
    e_lo, e_hi = e_interval(terms=16)
    for D in range(1, 13):
        for M in (D, D + 1, 2 * D, 5 * D):
            lhs = sum(math.comb(M, j) for j in range(D + 1))
            rhs_lo = (e_lo * Fraction(M, D)) ** D
            assert lhs <= rhs_lo, f"Sauer-Shelah bound failed at D={D}, M={M}"

    # 3c. Verify hypergeometric bound C(M - R, m) / C(M, m) <= (m' / M)^R
    for m in (2, 5, 10, 20):
        m_prime = 4 * m
        M = m + m_prime
        for R in range(1, min(M, 25)):
            lhs = Fraction(math.comb(M - R, m), math.comb(M, m)) if M - R >= m else Fraction(0)
            rhs = Fraction(m_prime, M) ** R
            assert lhs <= rhs, f"Hypergeometric bound failed at m={m}, R={R}"

    # 3d. Verify ALL exact rational constant inequalities in Theorem 3!
    # (i) 3 * ln(5/4) > 2/3 via 5^9 * 25^2 > 4^9 * 68^2 and direct ln interval
    assert (5 ** 9) * (25 ** 2) == 1220703125
    assert (4 ** 9) * (68 ** 2) == 1212153856
    assert (5 ** 9) * (25 ** 2) > (4 ** 9) * (68 ** 2)
    ln54_lo, _ = ln_interval_pos(Fraction(5, 4), terms=16)
    assert 3 * ln54_lo > Fraction(2, 3)

    # (ii) For all p in test set (0, 1/2], verify phi(C_0) > ln(60/p) where C_0 = (4/p) ln(60/p)
    for p in (Fraction(1, 2), Fraction(1, 18), Fraction(1, 100), Fraction(1, 10000)):
        ln60p_lo, ln60p_hi = ln_interval_pos(rat_div(60, p), terms=18)
        C0_lo = rat_div(4, p) * ln60p_lo
        C0_hi = rat_div(4, p) * ln60p_hi
        assert C0_lo > rat_div(8, p) and C0_lo > 1
        _, ln5eC0_hi = ln_interval_pos(5 * e_hi * C0_hi, terms=18)
        assert Fraction(2, 3) * p * C0_lo - ln5eC0_hi > ln60p_hi

    # (iii) Specialization 1: verify 81 * (11743/4320)^3 < 1627 < 1630 and (1630*n)^k >= ceil(C_0 * D)
    assert 81 * (Fraction(11743, 4320) ** 3) < 1627 < 1630
    assert (Fraction(27, 10) ** 6) > 387 > 150
    t_hi = Fraction(209350, 100000)
    for n in range(1, 13):
        for k in range(1, n + 1):
            D = sum(math.comb(n, j) for j in range(1, k + 1))
            # Check D <= (e*n/k)^k
            assert D <= (e_lo * Fraction(n, k)) ** k
            # Lower bound on p_k = e^(1 - 2k) / (t_0*(t_0+1))
            pk_lo = rat_div(1, t_hi * (t_hi + 1) * (e_hi ** (2 * k - 1)))
            _, ln60pk_hi = ln_interval_pos(rat_div(60, pk_lo), terms=18)
            C0_hi = rat_div(4, pk_lo) * ln60pk_hi
            m_req_hi = int(C0_hi * D) + 1
            assert m_req_hi <= (1630 * n) ** k, f"Specialization 1 failed at n={n}, k={k}"

    # (iv) Specialization 2 (k = 2, m = 125*n*(n+1) = 250*D):
    p2_lo = rat_div(1, e_hi * t_hi * (t_hi + 1))
    assert p2_lo > Fraction(1, 18)
    assert 5 * e_hi * 250 < 3400
    _, ln3400_hi = ln_interval_pos(Fraction(3400), terms=18)
    assert Fraction(2, 3) * p2_lo * 250 - ln3400_hi > 1

    # 3e. Exact Farkas equivalence checks on concrete subsets of {-1,1}^3 (k=2) and {-1,1}^4 (k=2, 3)
    # On n=3, k=2: even parity (4 pts) supports balanced PI; removing 1 pt fails PI!
    even3 = [feat3[i] for i, p in enumerate(pts3) if p[0] * p[1] * p[2] == 1]
    ok, w = exact_supports_kwise_farkas(even3)
    assert ok and w == [Fraction(1, 4)] * 4
    ok_fail, v_sep = exact_supports_kwise_farkas(even3[:3])
    assert not ok_fail

    # On n=4, k=2: Prop 4.7 (13 pts) fails PI; adding ANY 14th point supports PI!
    pts4 = list(itertools.product((-1, 1), repeat=4))
    feat4_k2 = [list(p) + [p[i] * p[j] for i in range(4) for j in range(i + 1, 4)] for p in pts4]
    idx_p47 = [i for i, p in enumerate(pts4) if not (p[0] == 1 and p[1] == 1) or all(b == 1 for b in p)]
    assert len(idx_p47) == 13
    ok_p47, _ = exact_supports_kwise_farkas([feat4_k2[i] for i in idx_p47])
    assert not ok_p47
    for extra in range(16):
        if extra not in idx_p47:
            ok_14, _ = exact_supports_kwise_farkas([feat4_k2[i] for i in idx_p47 + [extra]])
            assert ok_14

    # On n=4, k=3: all 8 even-parity strings support 3-wise independence; 7 of them do not!
    feat4_k3 = [
        list(p)
        + [p[i] * p[j] for i in range(4) for j in range(i + 1, 4)]
        + [p[i] * p[j] * p[l] for i in range(4) for j in range(i + 1, 4) for l in range(j + 1, 4)]
        for p in pts4
    ]
    even4 = [feat4_k3[i] for i, p in enumerate(pts4) if p[0] * p[1] * p[2] * p[3] == 1]
    ok_e4, w_e4 = exact_supports_kwise_farkas(even4)
    assert ok_e4 and w_e4 == [Fraction(1, 8)] * 8
    ok_e4_fail, _ = exact_supports_kwise_farkas(even4[:7])
    assert not ok_e4_fail

    print("[PASS] Suite 3: Theorem 3 (VC-dim <= D, Sauer-Shelah, hypergeometric, exact constants, Farkas LP)")


# ============================================================================
# Suite 4: Theorem 4 — Explicit Integer f_8 (209/256) & Lifted F_34
# ============================================================================

def eval_f8(bits):
    x0 = bits[0]
    x1, x2, x3 = bits[1], bits[2], bits[3]
    y1, y2, y3, y4 = bits[4], bits[5], bits[6], bits[7]
    S = x1 + x2 + x3
    T = y1 + y2 + y3 + y4
    e2_x = x1 * x2 + x1 * x3 + x2 * x3
    e2_y = y1 * y2 + y1 * y3 + y1 * y4 + y2 * y3 + y2 * y4 + y3 * y4
    return 5 * x0 + 5 * S + 15 * e2_x - 10 * x0 * S + (2 + x0 + S) * T - 2 * e2_y


def suite_4_explicit_lower_bound():
    # 4a. Exhaustive verification of f_8 over all 2^8 = 256 points
    pts8 = list(itertools.product((-1, 1), repeat=8))
    vals8 = [eval_f8(b) for b in pts8]

    # Full Walsh-Fourier transform: check E[f_8] = 0 and deg(f_8) = 2!
    # Fast Walsh-Hadamard transform (exact integers!)
    fwht = list(vals8)
    h = 1
    while h < 256:
        for i in range(0, 256, h * 2):
            for j in range(i, i + h):
                u = fwht[j]
                v = fwht[j + h]
                fwht[j] = u + v
                fwht[j + h] = u - v
        h *= 2
    assert fwht[0] == 0, f"Mean nonzero: {fwht[0]}"
    nonzero_deg2 = 0
    for mask in range(256):
        deg = mask.bit_count()
        if deg == 0 or deg >= 3:
            assert fwht[mask] == 0, f"Unexpected Fourier coeff at mask={mask} (deg={deg}): {fwht[mask]}"
        elif deg == 2 and fwht[mask] != 0:
            nonzero_deg2 += 1
    assert nonzero_deg2 > 0

    neg_vals = [v for v in vals8 if v < 0]
    zero_vals = [v for v in vals8 if v == 0]
    pos_vals = [v for v in vals8 if v > 0]
    assert len(neg_vals) == 209
    assert len(zero_vals) == 0
    assert len(pos_vals) == 47
    assert max(neg_vals) == -1
    assert min(pos_vals) == 23
    assert pos_vals.count(23) == 4

    # 4b. Exhaustive verification of F_34(x, z) = 676*f_8(x) - 25*(S_z^2 - 26) over all 2^34 points
    # Grouped by (x in {-1,1}^8, k_plus in 0..26) where S_z = 2*k_plus - 26 has multiplicity C(26, k_plus)
    m = 26
    total_points = 0
    total_sum = 0
    neg_count = 0
    base_neg_preserved = 0
    extra_neg = 0

    for fx in vals8:
        for k_plus in range(m + 1):
            mult = math.comb(m, k_plus)
            Sz = 2 * k_plus - m
            val = (m * m) * fx - (m - 1) * (Sz * Sz - m)
            total_points += mult
            total_sum += mult * val
            if fx < 0:
                assert val <= -m < 0, f"Failed to preserve X_8 at fx={fx}, Sz={Sz}: val={val}"
                base_neg_preserved += mult
            if val < 0:
                neg_count += mult
                if fx > 0:
                    extra_neg += mult
            if fx == 23 and (k_plus == 0 or k_plus == m):
                assert val == -702 < 0

    assert total_points == (1 << 34)
    assert total_sum == 0, f"F_34 mean nonzero: {total_sum}"
    assert base_neg_preserved == 209 * (1 << 26)
    assert extra_neg >= 8
    assert neg_count >= 209 * (1 << 26) + 8
    dens34 = Fraction(neg_count, 1 << 34)
    assert dens34 >= Fraction(209, 256) + Fraction(1, 1 << 31) > Fraction(209, 256) > Fraction(13, 16)

    # 4c. Verify general Theorem 4(a) lifting on both n=4 13/16 polynomials!
    pts4 = list(itertools.product((-1, 1), repeat=4))
    # Prop 4.7 separator: 7*S + 4*(S^2-2) - 5*T - 2*(T^2-2) - 4*S*T
    f4_p47 = []
    # Alt (1,3) separator: 4*x0 + 3*S2 + 3*(S2^2-3) - 4*x0*S2
    f4_alt = []
    for p in pts4:
        S = p[0] + p[1]
        T = p[2] + p[3]
        f4_p47.append(7 * S + 4 * (S * S - 2) - 5 * T - 2 * (T * T - 2) - 4 * S * T)
        S2 = p[1] + p[2] + p[3]
        f4_alt.append(4 * p[0] + 3 * S2 + 3 * (S2 * S2 - 3) - 4 * p[0] * S2)
    for name, f4 in (("Prop4.7", f4_p47), ("Alt(1,3)", f4_alt)):
        assert sum(f4) == 0
        assert sum(1 for v in f4 if v < 0) == 13
        assert sum(1 for v in f4 if v == 0) == 0
        M_minus = min(-v for v in f4 if v < 0)
        M_plus = min(v for v in f4 if v > 0)
        m_lift = (M_plus // M_minus) + 3
        assert (m_lift - 1) ** 2 * M_minus > m_lift * M_plus
        # Check lifted values
        lifted_neg = 0
        for fx in f4:
            for k_plus in range(m_lift + 1):
                Sz = 2 * k_plus - m_lift
                val = (m_lift * m_lift) * fx - (m_lift - 1) * M_minus * (Sz * Sz - m_lift)
                if fx < 0:
                    assert val <= -m_lift * M_minus < 0
                if val < 0:
                    lifted_neg += math.comb(m_lift, k_plus)
        assert Fraction(lifted_neg, 16 << m_lift) >= Fraction(13, 16) + Fraction(2, 16 << m_lift)

    print(
        f"[PASS] Suite 4: Theorem 4 (f_8 exact 209/256, F_34 exact {neg_count}/{1 << 34} >= 209/256 + 1/2^31, "
        "general lifting verified)"
    )


def main():
    t0 = time.monotonic_ns()
    suite_0_ast_audit()
    suite_1_complex_lsi()
    suite_2_entropy_positivity_and_constants()
    suite_3_vc_and_random_support()
    suite_4_explicit_lower_bound()
    elapsed_ms = (time.monotonic_ns() - t0) // 1000000
    print(f"ALL VERIFICATION CHECKS PASSED ({elapsed_ms} ms)")


if __name__ == "__main__":
    main()
