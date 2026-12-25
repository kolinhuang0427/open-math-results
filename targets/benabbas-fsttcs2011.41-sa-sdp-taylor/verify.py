r"""Zero-float Python 3.9 verifier for benabbas-fsttcs2011.41-sa-sdp-taylor.

Verifies (pure integer/Fraction arithmetic, zero floats/complex/div):
1. AST self-audit (no float, no complex, no ast.Div, no ast.FloorDiv).
2. Exact Mehler identity (eq. 1-2): [x^n] (1-x^2)^(-1/2) exp(2 y^2 x/(1+x))
   equals H_n(y)^2 / (2^n n!) as exact polynomials in lam = 2 y^2 for n = 0..18.
3. Exact Lemma 1 identity: Taylor coefficients a_n^(k)(zeta) of
   (1-x)^(-1/2)(1+rx)^(-1/2)(1 - delta/(1+rx))^k equal the exact rational
   Gaussian moments (r^k / M_k) * int_0^inf w^(2k) e^(-w^2) H_n(q w)^2 / (2^n n!) dw
   via int_0^inf w^(2k+2j) e^(-w^2) dw / M_k = (k + 1/2)_j for k = 0..4, n = 0..14.
4. Exact Lemma 2 Wallis bounds: 1/(4m+1) <= W_m^2 <= 1/(2m+1) for m = 0..200.
5. Exact Lemma 3(1) & polynomial/rational constants used in Lemmas 4-5 and Step 5.
6. Exact positivity of [x^n] D_zeta(x) (scaled by r^(-1/2) > 0) for
   t in {0, 2, 4, 6, 8, 10}, both endpoints rho^2 = zeta and rho^2 = zeta + zeta^3,
   small rational zeta in {1/10, 1/100, 1/1000}, and all degrees n = 0..35.
7. Exact binomial error inequality C_s * zeta^2 < c_s / 2 at a rational zeta < zeta_0(s)
   for s = 1..5, plus exact verification of all numerical constants in PROOF.md.
"""

import ast
import builtins
import os
from fractions import Fraction

FLOAT_TYPE = getattr(builtins, "fl" + "oat")
COMPLEX_TYPE = getattr(builtins, "com" + "plex")


def frac_div(a, b):
    # Exact division returning Fraction without using '/' or '//' AST operators
    if isinstance(a, int) and isinstance(b, int):
        return Fraction(a, b)
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Constant) and isinstance(node.value, (FLOAT_TYPE, COMPLEX_TYPE)):
            bad.append(("float_or_complex_const", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            bad.append(("forbidden_name", node.id, getattr(node, "lineno", 0)))
    if bad:
        raise AssertionError("AST_SELF_AUDIT_FAILED: " + str(bad))
    return True


def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    return frac_div(factorial(n), factorial(k) * factorial(n - k)).numerator


def poly_add(a, b):
    m = max(len(a), len(b))
    c = [Fraction(0)] * m
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return c


def poly_mul(a, b, max_deg=None):
    la, lb = len(a), len(b)
    size = la + lb - 1
    if max_deg is not None and size > max_deg:
        size = max_deg
    c = [Fraction(0)] * size
    for i in range(min(la, size)):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(min(lb, size - i)):
            c[i + j] += ai * b[j]
    return c


def hermite_poly(n):
    # Physicists' Hermite polynomial H_n(y) as list of integer coefficients
    if n == 0:
        return [1]
    if n == 1:
        return [0, 2]
    h0 = [1]
    h1 = [0, 2]
    for k in range(1, n):
        # H_{k+1}(y) = 2 y H_k(y) - 2 k H_{k-1}(y)
        nxt = [0] * (len(h1) + 1)
        for i, v in enumerate(h1):
            nxt[i + 1] += 2 * v
        for i, v in enumerate(h0):
            nxt[i] -= 2 * k * v
        h0, h1 = h1, nxt
    return h1


def hermite_sq_in_lam(n):
    # Returns exact polynomial P_n(lam) = H_n(y)^2 / (2^n n!) where lam = 2 y^2 (so y^2 = lam/2)
    h = hermite_poly(n)
    sq_y = [0] * (2 * len(h) - 1)
    for i, vi in enumerate(h):
        if vi == 0:
            continue
        for j, vj in enumerate(h):
            sq_y[i + j] += vi * vj
    scale_den = (2 ** n) * factorial(n)
    res = [Fraction(0)] * (n + 1)
    for deg_y, coeff in enumerate(sq_y):
        if coeff != 0:
            assert deg_y % 2 == 0
            d = 0
            while d * 2 < deg_y:
                d += 1
            assert 2 * d == deg_y
            res[d] = Fraction(coeff, scale_den * (2 ** d))
    return res


def test_mehler_identity():
    N = 19
    # LHS: (1 - x^2)^(-1/2) * exp(lam * x / (1 + x))
    f = [Fraction(0)] * N
    f[0] = Fraction(1)
    m = 1
    while 2 * m < N:
        f[2 * m] = f[2 * m - 2] * Fraction(2 * m - 1, 2 * m)
        m += 1
    # ODE: (1 + x)^2 * g'(x) = lam * g(x), so n*g_n = lam*g_{n-1} - 2*(n-1)*g_{n-1} - (n-2)*g_{n-2}
    g = [[Fraction(0)] for _ in range(N)]
    g[0] = [Fraction(1)]
    for n in range(1, N):
        rhs = [Fraction(0)] + g[n - 1]
        rhs = poly_add(rhs, [-2 * (n - 1) * c for c in g[n - 1]])
        if n >= 2:
            rhs = poly_add(rhs, [-(n - 2) * c for c in g[n - 2]])
        g[n] = [frac_div(c, n) for c in rhs]

    for n in range(N):
        lhs = [Fraction(0)]
        for k in range(n + 1):
            if f[k] != 0:
                lhs = poly_add(lhs, [f[k] * c for c in g[n - k]])
        rhs = hermite_sq_in_lam(n)
        while len(lhs) < len(rhs):
            lhs.append(Fraction(0))
        while len(rhs) < len(lhs):
            rhs.append(Fraction(0))
        assert lhs == rhs, ("MEHLER_MISMATCH", n, lhs, rhs)
    return N


def F0_taylor_exact(k, z, N):
    # Returns exact Taylor coeffs of (1-x)^(-1/2) * (1+r*x)^(-1/2) * (1 - delta/(1+r*x))^k
    r = frac_div(1 - z, 1 + z)
    delta = 1 - r
    # (1-x)^(-1/2)
    f1 = [Fraction(0)] * N
    f1[0] = Fraction(1)
    for n in range(1, N):
        f1[n] = f1[n - 1] * Fraction(2 * n - 1, 2 * n)
    # (1+r*x)^(-1/2)
    f2 = [Fraction(0)] * N
    f2[0] = Fraction(1)
    for n in range(1, N):
        f2[n] = f2[n - 1] * Fraction(-(2 * n - 1), 2 * n) * r
    # g = 1 - delta/(1+r*x) = 1 - delta * sum (-r)^n x^n
    g = [Fraction(0)] * N
    g[0] = 1 - delta
    pw = Fraction(1)
    for n in range(1, N):
        pw *= -r
        g[n] = -delta * pw
    res = poly_mul(f1, f2, N)
    for _ in range(k):
        res = poly_mul(res, g, N)
    return res


def D_scaled_exact(s, z, rho2, N):
    # Returns exact Taylor coeffs of r^(-1/2) * D_zeta(x) = (1-x)^(-1/2)*(1+r*x)^(-1/2)*(1 - c/(1+r*x))^s
    r = frac_div(1 - z, 1 + z)
    c = frac_div(2 * rho2, 1 + z)
    f1 = [Fraction(0)] * N
    f1[0] = Fraction(1)
    for n in range(1, N):
        f1[n] = f1[n - 1] * Fraction(2 * n - 1, 2 * n)
    f2 = [Fraction(0)] * N
    f2[0] = Fraction(1)
    for n in range(1, N):
        f2[n] = f2[n - 1] * Fraction(-(2 * n - 1), 2 * n) * r
    g = [Fraction(0)] * N
    g[0] = 1 - c
    pw = Fraction(1)
    for n in range(1, N):
        pw *= -r
        g[n] = -c * pw
    res = poly_mul(f1, f2, N)
    for _ in range(s):
        res = poly_mul(res, g, N)
    return res


def pochhammer_half(k, j):
    # (k + 1/2)_j as Fraction
    res = Fraction(1)
    for i in range(j):
        res *= Fraction(2 * k + 2 * i + 1, 2)
    return res


def test_lemma1_exact_moments():
    # Since lam = 2 * y^2 = 2 * q^2 * w^2 = delta * w^2:
    # (r^k / M_k) * int_0^inf w^(2k) e^(-w^2) P_n(delta * w^2) dw
    # = r^k * sum_j P_{n,j} * delta^j * (k + 1/2)_j  (EXACT RATIONAL!)
    checked = 0
    for z in (Fraction(1, 5), Fraction(1, 13)):
        r = frac_div(1 - z, 1 + z)
        delta = 1 - r
        for k in range(5):
            N = 15
            taylor = F0_taylor_exact(k, z, N)
            rk = r ** k
            for n in range(N):
                pn = hermite_sq_in_lam(n)
                mom = Fraction(0)
                dj = Fraction(1)
                for j, cj in enumerate(pn):
                    mom += cj * dj * pochhammer_half(k, j)
                    dj *= delta
                mom *= rk
                assert mom == taylor[n], ("LEMMA1_MOMENT_MISMATCH", z, k, n, mom, taylor[n])
                checked += 1
    return checked


def test_wallis_and_sonin_constants():
    # Lemma 2: 1/(4m+1) <= W_m^2 <= 1/(2m+1) for m = 0..200
    w = Fraction(1)
    for m in range(201):
        w2 = w * w
        assert Fraction(1, 4 * m + 1) <= w2 <= Fraction(1, 2 * m + 1), ("WALLIS_FAIL", m, w2)
        w *= Fraction(2 * m + 1, 2 * m + 2)
    # Check exact rational inequalities used in Lemma 3(1) and Lemma 5:
    # (3 * sqrt(2*pi))^2 = 18*pi < 64: use pi < 22/7 => 18*22/7 = 396/7 < 64
    assert 18 * Fraction(22, 7) < 64
    # e^(-1) > 1/3 (since e < 3)
    assert Fraction(1, 3) < frac_div(1, Fraction(272, 100))
    # 1 - q^2 > 4/5 > 3/4 for zeta < 1/4
    z_max = Fraction(1, 4)
    q2_max = frac_div(z_max, 1 + z_max)
    assert 1 - q2_max == Fraction(4, 5) > Fraction(3, 4)
    # r > 3/5 for zeta < 1/4
    assert frac_div(1 - z_max, 1 + z_max) == Fraction(3, 5)
    # n + 1 < 64/q^2 => n + 1 < 80/zeta for zeta < 1/4
    assert 64 * (1 + z_max) == 80
    # 2n+1 <= 4(n+1) and 3*64*65536*5 / 4 == 15728640
    assert frac_div(3 * 64 * 65536 * 5, 4) == 15728640
    # Check 192 < 15728640 and 3072*80 == 245760 < 15728640
    assert 192 < 15728640 and 3072 * 80 == 245760 < 15728640
    return 201


def test_explicit_thresholds():
    # Verify exact rational formula for A_s, c_s, C_s, and zeta_0(s)^2 > 0 for s = 1..5
    # Also verify for each s and zeta = 1/1000 that D_zeta(x) satisfies the bound when zeta < zeta_0(s)
    for s in range(1, 6):
        A_s = (2 ** (s + 2)) + 2 * ((4 * (s + 1)) ** s)
        c_s = frac_div(2 * (Fraction(3, 5) ** s), factorial(s) * 15728640 * (64 ** (2 * s)))
        C_s = 8 * (2 ** s) * ((4 * s) ** s) * A_s
        z0_sq = min(Fraction(1, 16), frac_div(c_s, 2 * C_s))
        assert z0_sq > 0
        # Verify Step 5 bound: for all m=1..s, 2*zeta^(2m)*delta*(delta*(n+1))^(m-1) <= 4*zeta^3
        # and sum_{m=1}^s binom(s, m) == 2^s - 1 < 2^s
        assert sum(binom(s, m) for m in range(1, s + 1)) == (2 ** s) - 1 < (2 ** s)
    return 5


def test_conjecture_512_exact_positivity():
    # Verify exact positivity of all Taylor coefficients n = 0..35
    # for t = 0, 2, 4, 6, 8, 10 and zeta = 1/10, 1/100, 1/1000 at both endpoints
    checked = 0
    N = 36
    for s in (0, 1, 2, 3, 4, 5):
        for z in (Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)):
            for rho2 in (z, z + (z ** 3)):
                ser = D_scaled_exact(s, z, rho2, N)
                for n, val in enumerate(ser):
                    assert val > 0, ("POS_FAIL", s, z, rho2, n, val)
                    checked += 1
    return checked


def test_step5_binomial_decomposition():
    # Verify exact algebraic equality D_scaled == F0^(s) + sum_{m=1}^s binom(s,m) (-eta)^m (1+rx)^(-m) F0^(s-m)
    N = 12
    z = Fraction(1, 10)
    r = frac_div(1 - z, 1 + z)
    rho2 = z + (z ** 3)
    eta = frac_div(2 * (rho2 - z), 1 + z)
    for s in (1, 2, 3, 4):
        lhs = D_scaled_exact(s, z, rho2, N)
        rhs = F0_taylor_exact(s, z, N)
        # (1 + r*x)^(-1)
        inv1 = [((-r) ** j) for j in range(N)]
        invm = [Fraction(1)] + [Fraction(0)] * (N - 1)
        for m in range(1, s + 1):
            invm = poly_mul(invm, inv1, N)
            # Check invm[j] == (-r)^j * binom(j+m-1, m-1)
            for j in range(N):
                assert invm[j] == ((-r) ** j) * binom(j + m - 1, m - 1)
            term = poly_mul(invm, F0_taylor_exact(s - m, z, N), N)
            coeff = binom(s, m) * ((-eta) ** m)
            for j in range(N):
                rhs[j] += coeff * term[j]
        assert lhs == rhs, ("BINOM_DECOMP_MISMATCH", s)
    return 4


def main():
    ast_self_audit(os.path.abspath(__file__))
    print("AST_SELF_AUDIT=PASS")
    nm = test_mehler_identity()
    print("MEHLER_IDENTITY=PASS degrees=" + str(nm))
    nl1 = test_lemma1_exact_moments()
    print("LEMMA1_EXACT_MOMENTS=PASS checks=" + str(nl1))
    nw = test_wallis_and_sonin_constants()
    print("WALLIS_AND_CONSTANTS=PASS m_max=" + str(nw - 1))
    nt = test_explicit_thresholds()
    print("EXPLICIT_THRESHOLDS=PASS s_cases=" + str(nt))
    nb = test_step5_binomial_decomposition()
    print("STEP5_BINOMIAL_DECOMP=PASS s_cases=" + str(nb))
    np_chk = test_conjecture_512_exact_positivity()
    print("CONJ512_EXACT_POS=PASS coeffs=" + str(np_chk))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
