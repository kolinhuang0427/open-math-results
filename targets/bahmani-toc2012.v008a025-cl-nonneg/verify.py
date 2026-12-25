"""Exact zero-float verification for Conjecture 3.12 of Bahmani-Mehta-Motwani (ToC 2012, v008a025).

Checks:
1. Pure-AST self-audit (zero float/complex/Div/FloorDiv).
2. Exact rational identity (*) and strict positivity c_l > 0 for l = 1..8 across
   representative rational alpha in (0, 1) (1/10, 1/2, 2/3, 9/10) and for l = 1..6
   at the explicit rational bracket endpoints [alpha_lo, alpha_hi] containing 1 - 1/e
   derived from the Taylor series of e.
3. Rigorous outward-rounded Fraction interval propagation for alpha = 1 - 1/e in
   [alpha_lo, alpha_hi] proving 0 < g_{l+1} < g_l <= 1, Lemma 3.7 bounds, and
   c_l >= c_{l,lo} > 0 for all l = 1..40 (plus competitive ratios for K = 1..5 and
   Corollary 3.11 positivity for K = 1..10).
"""

import ast
import builtins
from fractions import Fraction
import sys


def _ast_self_audit() -> None:
    forbidden_names = {"fl" + "oat", "com" + "plex", "truediv", "floordiv"}
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator in AST: %s" % type(node).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden augmented division in AST")
        if isinstance(node, ast.Constant):
            bad_t = (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
            if isinstance(node.value, bad_t):
                raise AssertionError("Forbidden numeric constant: %r" % (node.value,))
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("Forbidden identifier in AST: %s" % node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError("Forbidden attribute in AST: %s" % node.attr)


def _frac_inv(x: Fraction) -> Fraction:
    return Fraction(x.denominator, x.numerator)


def _e_bounds(terms: int) -> tuple:
    """Return exact rational (e_lo, e_hi) with e_lo < e < e_hi using Taylor series of e."""
    s = Fraction(0)
    fact = 1
    for k in range(terms + 1):
        if k > 0:
            fact *= k
        s += Fraction(1, fact)
    # Remainder R_terms = sum_{k>=terms+1} 1/k! satisfies
    # 1/(terms+1)! < R_terms < 1/(terms! * terms).
    e_lo = s + Fraction(1, fact * (terms + 1))
    e_hi = s + Fraction(1, fact * terms)
    assert e_lo < e_hi
    return (e_lo, e_hi)


def _seq_g_c(alpha: Fraction, max_l: int) -> tuple:
    """Exact g[0..max_l] and c[1..max_l] (c[0] = None) for rational alpha."""
    g = [Fraction(1)]
    for _ in range(max_l):
        gl = g[-1]
        g.append(gl - alpha * gl * gl)
    c = [None]
    for l in range(1, max_l + 1):
        cl = g[l] - sum(c[j] * g[l - j] for j in range(1, l))
        c.append(cl)
    return (g, c)


def _verify_exact_alpha(alpha: Fraction, max_l: int) -> None:
    assert Fraction(0) < alpha < Fraction(1)
    g, c = _seq_g_c(alpha, max_l)

    # Step 1: 0 < g_{l+1} < g_l <= 1
    assert g[0] == Fraction(1)
    for l in range(max_l):
        assert Fraction(0) < g[l + 1] < g[l] <= Fraction(1)

    # Strict log-convexity: g_m^2 < g_{m-1} * g_{m+1} for 1 <= m < max_l
    for m in range(1, max_l):
        assert g[m] * g[m] < g[m - 1] * g[m + 1]

    # Step 2: base case l = 1 and identity (*) for l >= 2
    assert c[1] == g[1] == Fraction(1) - alpha
    assert c[1] > Fraction(0)
    for l in range(2, max_l + 1):
        rhs = alpha * sum(
            c[j] * g[l - 1 - j] * (g[l - 1 - j] - g[l - 1])
            for j in range(1, l)
        )
        assert c[l] == rhs, "Identity (*) failed at l=%d, alpha=%s" % (l, alpha)
        assert c[l] > Fraction(0), "Positivity failed at l=%d, alpha=%s" % (l, alpha)

        # Formal power series reciprocal check: coeff of x^l in G(x)*(1 - sum c_j x^j) == 0
        conv = g[l] - sum(c[j] * g[l - j] for j in range(1, l + 1))
        assert conv == Fraction(0)


def _floor_frac(x: Fraction, scale: int) -> Fraction:
    """Return greatest k/scale <= x using divmod (no Div/FloorDiv)."""
    q, _ = divmod(x.numerator * scale, x.denominator)
    return Fraction(q, scale)


def _ceil_frac(x: Fraction, scale: int) -> Fraction:
    """Return least k/scale >= x using divmod (no Div/FloorDiv)."""
    q, r = divmod(x.numerator * scale, x.denominator)
    if r != 0:
        q += 1
    return Fraction(q, scale)


def _verify_interval_one_minus_inv_e(max_l: int) -> tuple:
    """Propagate rigorous outward-rounded Fraction intervals for alpha = 1 - 1/e."""
    scale = 1 << 128
    e_lo, e_hi = _e_bounds(40)
    # 2 < e_lo < e < e_hi
    assert Fraction(2) < e_lo < e_hi
    # 1/e in [1/e_hi, 1/e_lo], so alpha = 1 - 1/e in [1 - 1/e_lo, 1 - 1/e_hi]
    a_lo = _floor_frac(Fraction(1) - _frac_inv(e_lo), scale)
    a_hi = _ceil_frac(Fraction(1) - _frac_inv(e_hi), scale)
    assert Fraction(0) < a_lo < a_hi < Fraction(1)

    # Intervals for g_l: f_alpha(x) = x - alpha*x^2.
    # For x in (0, 1/2], df/dx = 1 - 2*alpha*x >= 1 - alpha > 0, so f is increasing in x
    # and strictly decreasing in alpha. For l=0, g_0 = [1, 1]; for l=1, g_1 = [1-a_hi, 1-a_lo]
    # with 1-a_lo < 1/2 since e_lo > 2.
    g_lo = [Fraction(1)]
    g_hi = [Fraction(1)]
    g1_lo = _floor_frac(Fraction(1) - a_hi, scale)
    g1_hi = _ceil_frac(Fraction(1) - a_lo, scale)
    assert Fraction(0) < g1_lo < g1_hi < Fraction(1, 2)
    g_lo.append(g1_lo)
    g_hi.append(g1_hi)

    for l in range(1, max_l):
        # Monotone on (0, 1/2]: min at (g_lo[l], a_hi), max at (g_hi[l], a_lo).
        assert g_hi[l] < Fraction(1, 2)
        nxt_lo = _floor_frac(g_lo[l] - a_hi * g_lo[l] * g_lo[l], scale)
        nxt_hi = _ceil_frac(g_hi[l] - a_lo * g_hi[l] * g_hi[l], scale)
        assert Fraction(0) < nxt_lo <= nxt_hi < g_lo[l]
        g_lo.append(nxt_lo)
        g_hi.append(nxt_hi)

    # Check paper's Lemma 3.7 bounds: (1/5) * 1/(alpha*l) <= g_l <= 1/(alpha*l)
    for l in range(1, max_l + 1):
        lb = _frac_inv(Fraction(5) * a_hi * l)
        ub = _frac_inv(a_lo * l)
        assert lb <= g_lo[l] and g_hi[l] <= ub

    # Propagate c_l using identity (*):
    # c_1 in [g1_lo, g1_hi]
    # For l >= 2, each term alpha * c_j * g_{l-1-j} * (g_{l-1-j} - g_{l-1}) has strictly
    # positive factors because g_lo[l-1-j] > g_hi[l-1].
    c_lo = [None, g1_lo]
    c_hi = [None, g1_hi]
    for l in range(2, max_l + 1):
        s_lo = Fraction(0)
        s_hi = Fraction(0)
        for j in range(1, l):
            idx = l - 1 - j
            diff_lo = g_lo[idx] - g_hi[l - 1]
            diff_hi = g_hi[idx] - g_lo[l - 1]
            assert diff_lo > Fraction(0)
            s_lo += c_lo[j] * g_lo[idx] * diff_lo
            s_hi += c_hi[j] * g_hi[idx] * diff_hi
        c_lo.append(_floor_frac(a_lo * s_lo, scale))
        c_hi.append(_ceil_frac(a_hi * s_hi, scale))
        assert Fraction(0) < c_lo[l] <= c_hi[l]

    # Sanity check: competitive ratio (1 - r_K) + S_K from §3.1.2 (p. 591) for K = 1..5
    # matches the paper's table (1.6, 1.43, 1.35, 1.30, 1.26). Note that the paper writes
    # A_j = sum_{l=1}^j c_{j-l+1} A_l, so solving for A_j gives (1 - c_1) A_j = sum_{l=1}^{j-1} c_{j-l+1} A_l,
    # with A_1 = r_1 / (1 - 1/e) (the slash is omitted in the PDF text layer).
    expected_upper = {
        1: Fraction(16, 10),
        2: Fraction(143, 100),
        3: Fraction(135, 100),
        4: Fraction(130, 100),
        5: Fraction(126, 100),
    }
    for K in range(1, 6):
        denom_lo = sum(g_lo[j] for j in range(K))
        denom_hi = sum(g_hi[j] for j in range(K))
        r1_lo = _frac_inv(denom_hi)
        r1_hi = _frac_inv(denom_lo)
        rK_lo = g_lo[K - 1] * r1_lo
        rK_hi = g_hi[K - 1] * r1_hi
        A_lo = [None, _floor_frac(r1_lo * _frac_inv(a_hi), scale)]
        A_hi = [None, _ceil_frac(r1_hi * _frac_inv(a_lo), scale)]
        # 1 - c_1 = 1 - 1/e = alpha in [a_lo, a_hi]
        for j in range(2, K + 1):
            num_lo = sum(c_lo[j - l + 1] * A_lo[l] for l in range(1, j))
            num_hi = sum(c_hi[j - l + 1] * A_hi[l] for l in range(1, j))
            A_lo.append(_floor_frac(num_lo * _frac_inv(a_hi), scale))
            A_hi.append(_ceil_frac(num_hi * _frac_inv(a_lo), scale))
        SK_lo = sum(g_lo[K - j] * A_lo[j] for j in range(1, K + 1))
        SK_hi = sum(g_hi[K - j] * A_hi[j] for j in range(1, K + 1))
        ratio_lo = Fraction(1) - rK_hi + SK_lo
        ratio_hi = Fraction(1) - rK_lo + SK_hi
        tol = Fraction(2, 100) if K == 1 else Fraction(1, 100)
        assert ratio_lo <= expected_upper[K]
        assert expected_upper[K] - ratio_hi < tol

    # Verify Corollary 3.11 / Lemma 3.10 recurrence stays strictly positive for K = 1..10
    # using mid-guarantee lower bounds c_lo (non-negative matrix/recurrence of c_l).
    K_check = 10
    L_check = 6
    N_lo = [[Fraction(0) for _ in range(K_check + 1)] for _ in range(L_check + 1)]
    r1_lo = _frac_inv(sum(g_hi[j] for j in range(K_check)))
    N_lo[1][1] = r1_lo
    for i in range(1, L_check):
        for j in range(1, K_check + 1):
            N_lo[i + 1][j] = _floor_frac(
                sum(c_lo[l] * N_lo[i][j - l + 1] for l in range(1, j + 1)), scale
            )
            assert N_lo[i + 1][j] > Fraction(0)

    return (a_lo, a_hi, c_lo, c_hi)


def main() -> None:
    _ast_self_audit()

    # Exact rational checks (avoid exponential bit-growth: max_l = 8 suffices for exactness).
    for alpha in (Fraction(1, 10), Fraction(1, 2), Fraction(2, 3), Fraction(9, 10)):
        _verify_exact_alpha(alpha, 8)

    # Check exact rational bracket endpoints for 1 - 1/e directly at modest depth
    e_lo, e_hi = _e_bounds(12)
    _verify_exact_alpha(Fraction(1) - _frac_inv(e_lo), 6)
    _verify_exact_alpha(Fraction(1) - _frac_inv(e_hi), 6)

    # Rigorous outward-rounded Fraction interval propagation up to l = 40
    _verify_interval_one_minus_inv_e(40)

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
    sys.exit(0)
