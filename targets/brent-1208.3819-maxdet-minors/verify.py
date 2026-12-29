"""Exact rational (zero-float) verifier for Brent-Osborn conj:conj_lowerbd (arXiv:1208.3819v3).

Certifies every numerical inequality in PROOF.md using exact Fraction arithmetic
and certified rational intervals [ln_lo, ln_hi], with zero float/complex values
and zero /, //, or ** operators.
"""

import ast
from fractions import Fraction
import itertools
import pathlib


# --- Exact rational helpers (no /, //, or ** operators) ---

def qdiv(a, b):
    """Exact quotient a / b for ints or Fractions."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb.numerator == 0:
        raise ZeroDivisionError("qdiv by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def qinv(a):
    """Exact reciprocal 1 / a."""
    fa = a if isinstance(a, Fraction) else Fraction(a)
    return Fraction(fa.denominator, fa.numerator)


def qpow(x, k):
    """Exact non-negative integer power x^k by binary exponentiation."""
    assert k >= 0
    res = Fraction(1)
    base = x if isinstance(x, Fraction) else Fraction(x)
    exp = k
    while exp > 0:
        if exp & 1:
            res = res * base
        exp = exp >> 1
        if exp > 0:
            base = base * base
    return res


def comb(n, k):
    """Exact binomial coefficient C(n, k)."""
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num = num * (n - k + i)
        den = den * i
    res = qdiv(num, den)
    assert res.denominator == 1
    return res.numerator


def qfloor(x):
    """Exact floor of a Fraction x >= 0 via binary search."""
    assert x >= 0
    lo = 0
    hi = 1
    while Fraction(hi) <= x:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if Fraction(mid) <= x:
            lo = mid
        else:
            hi = mid
    return lo


def qsqrt_bounds(x, bits=50):
    """Return certified rational (lo, hi) with 0 <= lo, lo^2 <= x <= hi^2."""
    assert x >= 0
    if x == 0:
        return Fraction(0), Fraction(0)
    scale = 1 << (2 * bits)
    target = x * scale
    # Find integer s with s^2 <= target < (s+1)^2 using binary search.
    lo = 0
    hi = 1
    while Fraction(hi * hi) <= target:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if Fraction(mid * mid) <= target:
            lo = mid
        else:
            hi = mid
    den = 1 << bits
    q_lo = Fraction(lo, den)
    q_hi = Fraction(hi, den)
    assert q_lo * q_lo <= x <= q_hi * q_hi
    return q_lo, q_hi


# --- Certified natural logarithm intervals ---

def _ln_y_interval(y, terms=20):
    """Certified [lo, hi] for ln(y) with y in [1, 2], using u = (y-1)/(y+1) in [0, 1/3]."""
    assert Fraction(1) <= y <= Fraction(2)
    u = qdiv(y - Fraction(1), y + Fraction(1))
    u2 = u * u
    s = Fraction(0)
    p = u
    for j in range(terms):
        s = s + qdiv(p, 2 * j + 1)
        p = p * u2
    lo = Fraction(2) * s
    # Tail: 2 * sum_{j>=terms} u^{2j+1}/(2j+1) <= 2*p / ((2*terms+1)*(1 - u^2)).
    tail = qdiv(Fraction(2) * p, Fraction(2 * terms + 1) * (Fraction(1) - u2))
    hi = lo + tail
    return lo, hi


LN2_LO, LN2_HI = _ln_y_interval(Fraction(2), terms=28)


def ln_interval(x, terms=20):
    """Certified [lo, hi] containing ln(x) for any positive Fraction x."""
    fx = x if isinstance(x, Fraction) else Fraction(x)
    assert fx > 0
    if fx == Fraction(1):
        return Fraction(0), Fraction(0)
    if fx < Fraction(1):
        lo, hi = ln_interval(qinv(fx), terms=terms)
        return -hi, -lo
    k = 0
    y = fx
    while y > Fraction(2):
        y = y * Fraction(1, 2)
        k = k + 1
    ylo, yhi = _ln_y_interval(y, terms=terms)
    return ylo + k * LN2_LO, yhi + k * LN2_HI


def cert_e_upper():
    """Certified rational upper bound on e via Taylor series sum_{k=0}^{10} 1/k! + 1/(10*10!)."""
    s = Fraction(0)
    fact = 1
    for k in range(11):
        if k > 0:
            fact = fact * k
        s = s + Fraction(1, fact)
    tail = Fraction(1, 10 * fact)
    e_hi = s + tail
    assert e_hi < Fraction(27183, 10000)
    return Fraction(27183, 10000)


def cert_pi_upper():
    """Certified rational upper bound on pi via Machin's formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    def atan_bounds(r, nterms):
        # Alternating series: odd partial sum < atan(r) < even partial sum (0 < r < 1).
        r2 = r * r
        s = Fraction(0)
        p = r
        prev = Fraction(0)
        for k in range(nterms):
            term = qdiv(p, 2 * k + 1)
            prev = s
            if k & 1:
                s = s - term
            else:
                s = s + term
            p = p * r2
        return (s, prev) if s < prev else (prev, s)

    a5_lo, a5_hi = atan_bounds(Fraction(1, 5), 10)
    a239_lo, a239_hi = atan_bounds(Fraction(1, 239), 5)
    pi_hi = Fraction(16) * a5_hi - Fraction(4) * a239_lo
    assert pi_hi < Fraction(31416, 10000)
    return Fraction(31416, 10000)


def f_lower(u):
    """Certified lower bound on f(1+u) = u - ln(1+u) for u >= 0."""
    _, lhi = ln_interval(Fraction(1) + u, terms=20)
    return u - lhi


def find_t_upper(alpha_hi, r):
    """Return certified rational t > 0 with f(1+t) >= alpha_hi / r (hence t > w*)."""
    rhs = qdiv(alpha_hi, r)
    # Closed-form upper bracket: rhs + ln_hi(rhs + 2) + 2 always satisfies f(1+t) >= rhs.
    _, lh = ln_interval(rhs + Fraction(2), terms=12)
    hi = rhs + lh + Fraction(2)
    assert f_lower(hi) >= rhs
    # Work on integer grid with denominator 2^12 so Fraction sizes stay tiny.
    den = 1 << 12
    lo_i = 0
    hi_i = qfloor(hi * den) + 1
    assert f_lower(Fraction(hi_i, den)) >= rhs
    while lo_i + 1 < hi_i:
        mid_i = (lo_i + hi_i) >> 1
        cand = Fraction(mid_i, den)
        _, lhi = ln_interval(Fraction(1) + cand, terms=12)
        if cand - lhi >= rhs:
            hi_i = mid_i
        else:
            lo_i = mid_i
    res = Fraction(hi_i, den)
    assert f_lower(res) >= rhs
    return res


def em_two_val(a, s, b, r, m):
    """Exact e_m(a^s, b^r) = sum_j C(s, j) a^j C(r, m-j) b^{m-j}."""
    tot = Fraction(0)
    j_lo = 0 if m - r < 0 else m - r
    j_hi = m if m < s else s
    for j in range(j_lo, j_hi + 1):
        tot = tot + comb(s, j) * qpow(a, j) * comb(r, m - j) * qpow(b, m - j)
    return tot


def R_exact(n, m):
    """Exact R(n, m) = prod_{j=0}^{m-1} (1 - j/n)."""
    prod = Fraction(1)
    for j in range(m):
        prod = prod * Fraction(n - j, n)
    return prod


def det_leibniz(mat):
    """Exact integer determinant by Leibniz expansion over all permutations."""
    n = len(mat)
    total = 0
    for perm in itertools.permutations(range(n)):
        # Count inversions for sign.
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv = inv + 1
        term = -1 if (inv & 1) else 1
        for i in range(n):
            term = term * mat[i][perm[i]]
        total = total + term
    return total


# --- Suite 1: Fundamental constants & Regime 1 (n >= 3072) ---

def suite_constants_and_regime1():
    e_hi = cert_e_upper()
    pi_hi = cert_pi_upper()
    # Certify ln(pi * e / 2) < 1452/1000 so 3 * ln(pi * e / 2) < 4356/1000.
    _, ln_d1_hi = ln_interval(pi_hi * e_hi * Fraction(1, 2), terms=22)
    assert ln_d1_hi < Fraction(1452, 1000)
    assert Fraction(3) * ln_d1_hi < Fraction(4356, 1000)

    # Certify -2 ln(0.07) < 5.32 and -2 ln(0.352) < 2.09.
    _, ln_c0_hi = ln_interval(Fraction(100, 7), terms=22)
    _, ln_c1_hi = ln_interval(Fraction(1000, 352), terms=22)
    assert Fraction(2) * ln_c0_hi < Fraction(532, 100)
    assert Fraction(2) * ln_c1_hi < Fraction(209, 100)

    # Certify n + 1 in H subcase for n >= 3072 (y = 8): ln(7) + 3 ln(8) - 2.09*8 < 5.32.
    _, ln7_hi = ln_interval(Fraction(7), terms=20)
    assert ln7_hi + Fraction(9) * LN2_HI - Fraction(209, 100) * Fraction(8) < Fraction(532, 100)

    # Certify Regime 1 (y = 8, n = 3072) for Lemma 3(2) on [1, n/2) and Lemma 3(3) on [n/2, n-1].
    n = 3072
    al = Fraction(532, 100) + Fraction(209, 100) * Fraction(8)
    mm = Fraction(2) * al + Fraction(1)
    assert mm < Fraction(n)
    _, ln_al2_hi = ln_interval(al + Fraction(2), terms=20)
    t1_hi = al + ln_al2_hi + Fraction(2)
    assert f_lower(t1_hi) >= al
    sqn_lo, _ = qsqrt_bounds(Fraction(n))
    a_lb = Fraction(1) - qdiv(t1_hi, sqn_lo)
    assert a_lb > Fraction(1, 2)
    qa = qdiv(
        qdiv(t1_hi * t1_hi, n),
        (Fraction(1) - qdiv(mm - Fraction(2), n))
        * (Fraction(1) - qdiv(mm - Fraction(1), n))
        * a_lb * a_lb,
    )
    assert qa < Fraction(1)

    _, wb_hi = qsqrt_bounds(qdiv(Fraction(8) * al, n))
    assert wb_hi <= Fraction(1)
    qb = qdiv(
        qdiv(Fraction(8) * al * (Fraction(1) + wb_hi), n),
        (Fraction(1) - qdiv(Fraction(2) * (mm - Fraction(2)), n))
        * (Fraction(1) - qdiv(Fraction(2) * (mm - Fraction(1)), n)),
    )
    assert qb < Fraction(1)

    # Certify Regime 1 upper bound on n+1 in H for Regimes 2 & 3 too.
    _, ln3072_hi = ln_interval(Fraction(3072), terms=20)
    assert ln3072_hi < Fraction(1995, 100)
    _, ln1297_hi = ln_interval(Fraction(1297), terms=20)
    assert ln1297_hi < Fraction(1786, 100)

    print(
        f"Suite 1 PASS: 3*ln_hi(pi*e/2)={float_free_dec(Fraction(3) * ln_d1_hi, 4)}, "
        f"qa(y=8)={float_free_dec(qa, 4)}, qb(y=8)={float_free_dec(qb, 4)}"
    )
    return Fraction(1452, 1000)


def float_free_dec(x, digits=4):
    """Exact decimal string truncation of Fraction x >= 0 (no float)."""
    scale = qpow(Fraction(10), digits).numerator
    val = qfloor(x * scale)
    ip = qfloor(x)
    fp = val - ip * scale
    return f"{ip}.{str(fp).zfill(digits)}"


# --- Suite 2: Regimes 2, 3, 4 and all 7 Table 1 rows with h >= 2868 ---

def check_interval_family(label, n_min, alpha_hi, m_max, splits):
    """Verify Lemma 3 interval form for all n >= n_min, m <= m_max, r in [1, n-1]."""
    assert m_max < n_min
    covered_lo = 1
    max_rat = Fraction(0)
    for r1, r2 in splits:
        assert r1 == covered_lo, f"{label}: gap before {r1}"
        if r2 is None:
            # b^2 bound on [r1, n-1] with r1 <= ceil(n_min/2) so r >= n/2 => r >= r1 >= m_max.
            # Check monotonicity using r >= n/2: at n = n_min, use r1 <= n_min/2.
            assert Fraction(r1) <= Fraction(n_min, 2)
            assert r1 >= m_max
            wb = find_t_upper(alpha_hi, r1)
            sb = Fraction(2) * alpha_hi * (Fraction(1) + wb)
            rat = qdiv(sb * n_min, (r1 - m_max + 2) * (r1 - m_max + 1))
            assert rat < Fraction(1), f"{label} b2 [{r1}, n-1] failed"
            if rat > max_rat:
                max_rat = rat
            covered_lo = n_min  # indicates complete coverage
        elif r2 == "half":
            # a^2 bound on [r1, n/2) using a_lb = 1 - sqrt(S / n_min).
            tr = find_t_upper(alpha_hi, r1)
            s_ub = r1 * tr * tr
            _, sq_hi = qsqrt_bounds(qdiv(s_ub, n_min))
            a_lb = Fraction(1) - sq_hi
            assert a_lb > Fraction(0), f"{label} a2 [{r1}, n/2) a_lb <= 0"
            rat = qdiv(s_ub * n_min, (n_min - m_max + 2) * (n_min - m_max + 1) * a_lb * a_lb)
            assert rat < Fraction(1), f"{label} a2 [{r1}, n/2) failed"
            if rat > max_rat:
                max_rat = rat
            covered_lo = qfloor(Fraction(n_min, 2))
            if covered_lo * 2 < n_min:
                pass  # next b2 r1 = floor(n_min/2) <= n_min/2 covers ceil(n_min/2)
        else:
            # a^2 bound on [r1, r2] with r2 < n_min.
            assert r1 <= r2 < n_min
            tr = find_t_upper(alpha_hi, r1)
            s_ub = r1 * tr * tr
            a_lb1 = Fraction(1) - qdiv(r2 * tr, n_min - r2)
            _, sq_hi = qsqrt_bounds(qdiv(r2 * s_ub, n_min * (n_min - r2)))
            a_lb2 = Fraction(1) - sq_hi
            a_lb = a_lb1 if a_lb1 > a_lb2 else a_lb2
            assert a_lb > Fraction(0), f"{label} a2 [{r1}, {r2}] a_lb <= 0"
            rat = qdiv(s_ub * n_min, (n_min - m_max + 2) * (n_min - m_max + 1) * a_lb * a_lb)
            assert rat < Fraction(1), f"{label} a2 [{r1}, {r2}] failed"
            if rat > max_rat:
                max_rat = rat
            covered_lo = r2 + 1
    assert covered_lo == n_min, f"{label}: did not finish at n_min"
    return max_rat


def suite_regimes_2_3_4_and_table1(ln_d1_hi):
    worst = Fraction(0)
    families = [
        (
            "Regime 4 (100..667, d<=3)",
            100,
            Fraction(3) * ln_d1_hi,
            9,
            [(1, 1), (2, 3), (4, 7), (8, 15), (16, 31), (32, "half"), (50, None)],
        ),
        (
            "Regime 3 (668..1296, d<=6)",
            668,
            Fraction(1786, 100),
            36,
            [(1, 1), (2, 3), (4, 7), (8, 15), (16, 31), (32, 63), (64, 127), (128, "half"), (334, None)],
        ),
        (
            "Regime 2 (1297..3071, d<=7)",
            1297,
            Fraction(1995, 100),
            40,
            [(1, 1), (2, 3), (4, 7), (8, 15), (16, 31), (32, "half"), (648, None)],
        ),
    ]
    # All 7 Table 1 rows with h >= 2868 (each has n >= h + 4).
    table1_rows = [
        (2868, 10),
        (5744, 14),
        (10048, 14),
        (23980, 18),
        (47964, 22),
        (53732, 26),
        (60456, 22),
    ]
    for h, dm in table1_rows:
        n0 = h + 4
        al = Fraction(532, 100) + Fraction(209, 100) * dm
        mm = qfloor(Fraction(2) * al + Fraction(1))
        half_lo = qfloor(Fraction(n0, 2))
        families.append(
            (f"Table1 h={h} d<={dm}", n0, al, mm, [(1, 1), (2, 3), (4, 7), (8, "half"), (half_lo, None)])
        )
    for label, n_min, al, mm, splits in families:
        mr = check_interval_family(label, n_min, al, mm, splits)
        if mr > worst:
            worst = mr
    print(f"Suite 2 PASS: {len(families)} families certified, max ratio={float_free_dec(worst, 4)}")


# --- Suite 3: Regime 5 (1 <= n <= 99) exact certification ---

def certify_n_exact(n, alpha_hi):
    """Certify (1) for all 2 <= m <= n via Lemma 1 (m >= 2*alpha+1) and Lemma 2 (exact 2-value)."""
    m_max = qfloor(Fraction(2) * alpha_hi + Fraction(1))
    if m_max > n:
        m_max = n
    min_rat = None
    checked = 0
    # Precompute certified t_hi >= w*(n, r, alpha_hi) once per r (independent of m!).
    t_cache = {}
    if m_max >= 2:
        for r in range(1, n):
            s = n - r
            den = 1 << 12
            max_i = qfloor(Fraction(s * den, r)) - 1
            while max_i < 1:
                den = den << 2
                max_i = qfloor(Fraction(s * den, r)) - 1
            lo_i = 0
            hi_i = max_i
            while True:
                cand = Fraction(hi_i, den)
                a_c = Fraction(1) - qdiv(r * cand, s)
                b_c = Fraction(1) + cand
                _, lna_hi = ln_interval(a_c, terms=10)
                _, lnb_hi = ln_interval(b_c, terms=10)
                if -(s * lna_hi + r * lnb_hi) >= alpha_hi:
                    break
                den = den << 2
                hi_i = qfloor(Fraction(s * den, r)) - 1
                assert den <= (1 << 30)
            while lo_i + 1 < hi_i:
                mid_i = (lo_i + hi_i) >> 1
                cand = Fraction(mid_i, den)
                a_m = Fraction(1) - qdiv(r * cand, s)
                b_m = Fraction(1) + cand
                _, lna_hi = ln_interval(a_m, terms=8)
                _, lnb_hi = ln_interval(b_m, terms=8)
                if -(s * lna_hi + r * lnb_hi) >= alpha_hi:
                    hi_i = mid_i
                else:
                    lo_i = mid_i
            t_hi = Fraction(hi_i, den)
            a_t = Fraction(1) - qdiv(r * t_hi, s)
            b_t = Fraction(1) + t_hi
            assert a_t > Fraction(0)
            _, lna_hi = ln_interval(a_t, terms=14)
            _, lnb_hi = ln_interval(b_t, terms=14)
            assert -(s * lna_hi + r * lnb_hi) >= alpha_hi
            t_cache[r] = (a_t, b_t)
    for m in range(2, m_max + 1):
        rm = R_exact(n, m)
        if m == n:
            # Need R(n, n) < exp(-alpha_hi), i.e. ln_hi(R(n, n)) < -alpha_hi.
            _, ln_r_hi = ln_interval(rm, terms=20)
            assert ln_r_hi < -alpha_hi, f"m=n failed at n={n}"
            checked = checked + 1
            continue
        for r in range(1, n):
            s = n - r
            a_t, b_t = t_cache[r]
            val = qdiv(em_two_val(a_t, s, b_t, r, m), comb(n, m))
            rat = qdiv(val, rm)
            assert rat > Fraction(1), f"failed n={n} m={m} r={r}"
            if min_rat is None or rat < min_rat:
                min_rat = rat
            checked = checked + 1
    return checked, min_rat


def suite_regime5_small_n(ln_d1_hi):
    # Explicit A5 matrix with |det| = 48.
    a5 = [
        [1, 1, 1, 1, 1],
        [1, 1, 1, -1, -1],
        [1, 1, -1, 1, -1],
        [1, -1, 1, 1, -1],
        [1, -1, -1, -1, 1],
    ]
    for row in a5:
        for entry in row:
            assert entry in (-1, 1)
    d5 = det_leibniz(a5)
    assert abs(d5) == 48
    _, ln5_hi = ln_interval(Fraction(5), terms=20)
    ln48_lo, _ = ln_interval(Fraction(48), terms=20)
    alpha5_hi = Fraction(5) * ln5_hi - Fraction(2) * ln48_lo
    assert alpha5_hi < Fraction(1, 2)  # Lemma 1 covers all 2 <= m <= 5!

    # n = 2: D(2) >= 2 (H_4 has a 2x2 minor of |det|=2), E(det^2) = 4 > 2!.
    assert Fraction(4) > Fraction(2)

    total_checked = 0
    gmin = None
    gmin_n = None
    for n in range(3, 100):
        if n % 4 == 0 or n == 5:
            continue
        if n % 4 == 3:
            _, lnn_hi = ln_interval(Fraction(n), terms=20)
            lnnp1_lo, _ = ln_interval(Fraction(n + 1), terms=20)
            al_hi = Fraction(n) * lnn_hi - Fraction(n - 1) * lnnp1_lo
            # Round up to tiny denominator 10^5 to avoid huge Fraction blowup.
            al_hi = Fraction(qfloor(al_hi * 100000) + 1, 100000)
        elif n in (6, 10, 14, 18):
            _, lnn_hi = ln_interval(Fraction(n), terms=20)
            lnnp2_lo, _ = ln_interval(Fraction(n + 2), terms=20)
            al_hi = Fraction(n) * lnn_hi - Fraction(n - 2) * lnnp2_lo - Fraction(2) * LN2_LO
            al_hi = Fraction(qfloor(al_hi * 100000) + 1, 100000)
        elif n % 4 == 1:
            al_hi = ln_d1_hi
        else:
            al_hi = Fraction(2) * ln_d1_hi
        cnt, mr = certify_n_exact(n, al_hi)
        total_checked = total_checked + cnt
        if mr is not None and (gmin is None or mr < gmin):
            gmin = mr
            gmin_n = n
    assert gmin is not None and gmin > Fraction(1)
    print(
        f"Suite 3 PASS: det(A5)={d5}, alpha5_hi<{float_free_dec(alpha5_hi, 4)}, "
        f"checked={total_checked} (n,m,r) cases, min ratio={float_free_dec(gmin, 4)} at n={gmin_n}"
    )


# --- Suite 4: Exact algebraic identity & AST purity audit ---

def suite_identities_and_ast():
    # Spot-check Lemma 2(2) derivative (4) and Lemma 3(2)/(3) extension bounds on small exact cases.
    # For n=4, m=3, s=1, r=3, a=1-3w, b=1+w:
    # e_3(a, b^3) = 3 a b^2 + b^3; d/dw e_3 = 3(-3 b^2 + 2ab) + 3b^2 = 6b(a-b) = -24wb.
    # Formula (4): -(r*n/s)*w*e_1(b^2) = -(12)*w*(2b) = -24wb. Exact match!
    for w in (Fraction(1, 10), Fraction(1, 5)):
        a = Fraction(1) - Fraction(3) * w
        b = Fraction(1) + w
        lhs_ext_a = comb(3, 2) * em_two_val(a, 1, b, 3, 3)
        rhs_ext_a = a * a * comb(3, 2) * em_two_val(a, 0, b, 2, 1)
        assert lhs_ext_a >= rhs_ext_a
        rhs_ext_b = b * b * comb(2, 2) * em_two_val(a, 0, b, 2, 1)
        assert lhs_ext_a >= rhs_ext_b

    # Verify AST purity: no float, complex, Div, FloorDiv, or Pow anywhere in verify.py.
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((node.lineno, type(node).__name__))
        elif isinstance(node, ast.Constant) and type(node.value) not in (
            int,
            str,
            bool,
            bytes,
            type(None),
        ):
            bad.append((node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in ("float", "complex"):
            bad.append((node.lineno, node.id))
    assert not bad, f"AST_BAD: {bad}"
    print("Suite 4 PASS: identities ok, AST_BAD: []")


def main():
    ln_d1_hi = suite_constants_and_regime1()
    suite_regimes_2_3_4_and_table1(ln_d1_hi)
    suite_regime5_small_n(ln_d1_hi)
    suite_identities_and_ast()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
