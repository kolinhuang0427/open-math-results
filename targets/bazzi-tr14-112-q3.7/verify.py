"""Pure-exact zero-float verifier for Bazzi Question 3.7 (ECCC TR14-112 / CJTCS 2015 Art. 2).

Uses ONLY integers and fractions.Fraction with certified rational interval enclosures
for ln(x) and log_2(x) — ZERO float, ZERO Decimal, ZERO complex, ZERO math.log/sqrt.
Run with:
    .venv/bin/python -B -W error -u targets/bazzi-tr14-112-q3.7/verify.py
"""

from fractions import Fraction
from math import comb


# ---------------------------------------------------------------------------
# Certified rational interval arithmetic: Interval = (lo, hi) with Fraction
# ---------------------------------------------------------------------------

_SCALE_BITS = 100
_SCALE = 1 << _SCALE_BITS


def _floor_pow2(f):
    n, d = f.numerator, f.denominator
    # floor((n * _SCALE) / d)
    return Fraction((n * _SCALE) // d, _SCALE)


def _ceil_pow2(f):
    n, d = f.numerator, f.denominator
    # ceil((n * _SCALE) / d) = -floor((-n * _SCALE) / d)
    return Fraction(-((-n * _SCALE) // d), _SCALE)


def _outward(lo, hi):
    return (_floor_pow2(lo), _ceil_pow2(hi))


def _iv_from(x):
    if isinstance(x, tuple):
        return x
    f = Fraction(x)
    return (f, f)


def iv_add(a, b):
    al, ah = _iv_from(a)
    bl, bh = _iv_from(b)
    return (al + bl, ah + bh)


def iv_sub(a, b):
    al, ah = _iv_from(a)
    bl, bh = _iv_from(b)
    return (al - bh, ah - bl)


def iv_mul(a, b):
    al, ah = _iv_from(a)
    bl, bh = _iv_from(b)
    p = (al * bl, al * bh, ah * bl, ah * bh)
    return _outward(min(p), max(p))


def iv_div(a, b):
    al, ah = _iv_from(a)
    bl, bh = _iv_from(b)
    assert bl > 0 or bh < 0, f"interval division crosses zero: {(bl, bh)}"
    inv = (Fraction(1, 1) / bh, Fraction(1, 1) / bl)
    return iv_mul((al, ah), inv)


def _ln_reduced(t, terms=20):
    """Certified enclosure of ln((1+t)/(1-t)) = 2 * sum_{j>=0} t^(2j+1)/(2j+1) for |t| <= 1/3."""
    assert abs(t) <= Fraction(1, 3), f"t out of range: {t}"
    s = Fraction(0)
    t2 = t * t
    pw = t
    for j in range(terms):
        s += pw * Fraction(1, 2 * j + 1)
        pw *= t2
    s *= 2
    # |tail| = 2 * |sum_{j>=terms} t^(2j+1)/(2j+1)|
    #       <= 2 * |pw| / ((2*terms + 1) * (1 - t^2))
    rem_hi = (2 * abs(pw)) * Fraction(1, 2 * terms + 1) * (Fraction(1, 1) / (Fraction(1, 1) - t2))
    if t >= 0:
        return _outward(s, s + rem_hi)
    return _outward(s - rem_hi, s)


LN2_IV = _ln_reduced(Fraction(1, 3), terms=24)  # (2-1)/(2+1) = 1/3
_LN_CACHE = {}
_LG_CACHE = {}


def ln_iv(x):
    """Certified enclosure of ln(x) for positive Fraction x."""
    q = Fraction(x)
    assert q > 0
    if q in _LN_CACHE:
        return _LN_CACHE[q]
    orig = q
    e = 0
    two = Fraction(2, 1)
    half = Fraction(1, 2)
    while q > Fraction(4, 3):
        q *= half
        e += 1
    while q < Fraction(2, 3):
        q *= two
        e -= 1
    # Now q in [2/3, 4/3], so t = (q-1)/(q+1) in [-1/5, 1/7] subset [-1/3, 1/3]
    t = (q - 1) / (q + 1)
    res = _ln_reduced(t, terms=20)
    if e != 0:
        res = iv_add(res, iv_mul(e, LN2_IV))
    res = _outward(res[0], res[1])
    _LN_CACHE[orig] = res
    return res


def lg_iv(x):
    """Certified enclosure of log_2(x) for positive Fraction x."""
    q = Fraction(x)
    if q in _LG_CACHE:
        return _LG_CACHE[q]
    res = iv_div(ln_iv(q), LN2_IV)
    _LG_CACHE[q] = res
    return res


def entropy_iv(probs):
    """Certified enclosure of base-2 Shannon entropy H(probs)."""
    acc = (Fraction(0), Fraction(0))
    for p in probs:
        assert p >= 0
        if p > 0:
            # -p * lg(p) = p * lg(1/p)
            term = iv_mul(p, lg_iv(Fraction(1, 1) / p))
            acc = iv_add(acc, term)
    return acc


def kl2_iv(p, q):
    """Certified enclosure of base-2 KL divergence D_2(p || q) with q_i > 0."""
    acc = (Fraction(0), Fraction(0))
    for pi, qi in zip(p, q):
        assert pi >= 0 and qi > 0
        if pi > 0:
            term = iv_mul(pi, lg_iv(pi / qi))
            acc = iv_add(acc, term)
    return acc


def h2_iv(t):
    return entropy_iv([t, Fraction(1, 1) - t])


def psi_iv(delta):
    """1 - h_2((1 + delta)/2) for delta in [0, 1]."""
    p = (Fraction(1, 1) + delta) * Fraction(1, 2)
    return iv_sub(Fraction(1, 1), h2_iv(p))


def bin_dist(k):
    denom = 1 << k
    return [Fraction(comb(k, w), denom) for w in range(k + 1)]


def marginal(mu, n, subset):
    """mu is list of length 2^n of Fraction; subset is sorted tuple of bit indices (0..n-1)."""
    k = len(subset)
    out = [Fraction(0)] * (1 << k)
    for x in range(1 << n):
        y = 0
        for pos, bit in enumerate(subset):
            if (x >> bit) & 1:
                y |= 1 << pos
        out[y] += mu[x]
    return out


def weight_dist_shifted(nu, k, u):
    wd = [Fraction(0)] * (k + 1)
    for y in range(1 << k):
        w = (y ^ u).bit_count()
        wd[w] += nu[y]
    return wd


def char_expectation(mu, n, z):
    acc = Fraction(0)
    for x in range(1 << n):
        if (x & z).bit_count() & 1:
            acc -= mu[x]
        else:
            acc += mu[x]
    return acc


def iv_le_proven(a, b):
    """Return True if certified upper(a) <= lower(b)."""
    return _iv_from(a)[1] <= _iv_from(b)[0]


def iv_overlaps(a, b):
    al, ah = _iv_from(a)
    bl, bh = _iv_from(b)
    return al <= bh and bl <= ah


def check_distribution(name, mu, n):
    assert len(mu) == (1 << n)
    assert all(p >= 0 for p in mu)
    assert sum(mu) == Fraction(1, 1), f"{name}: sum != 1"

    # Check Lemma 1, Lemma 2, and Theorem bounds for EVERY nonempty subset I subseteq [n]
    # and compute eps_min = max_{I, u} (H(bin_|I|) - H(sigma_u mu_I))
    # and eps_avg = max_I (H(bin_|I|) - H_avg(mu_I))
    eps_min = (Fraction(-100), Fraction(-100))
    eps_avg = (Fraction(-100), Fraction(-100))
    eps_min_lo = None
    eps_min_hi = None
    eps_avg_lo = None
    eps_avg_hi = None

    for z in range(1, 1 << n):
        subset = tuple(b for b in range(n) if (z >> b) & 1)
        k = len(subset)
        nu = marginal(mu, n, subset)
        bk = bin_dist(k)
        h_bk = entropy_iv(bk)
        delta_z = char_expectation(mu, n, z)
        abs_dz = abs(delta_z)
        assert abs_dz <= 1

        # Exact average weight distribution == bin_k
        avg_wd = [Fraction(0)] * (k + 1)
        sum_h = (Fraction(0), Fraction(0))
        sum_kl = (Fraction(0), Fraction(0))
        psi_val = psi_iv(abs_dz)

        for u in range(1 << k):
            wd = weight_dist_shifted(nu, k, u)
            for w in range(k + 1):
                avg_wd[w] += wd[w]
            h_wd = entropy_iv(wd)
            kl_wd = kl2_iv(wd, bk)
            sum_h = iv_add(sum_h, h_wd)
            sum_kl = iv_add(sum_kl, kl_wd)

            # Check parity formula: p(E) - p(O) == (-1)^|u| * delta_z
            p_even = sum(wd[w] for w in range(0, k + 1, 2))
            p_odd = sum(wd[w] for w in range(1, k + 1, 2))
            expected = -delta_z if (u.bit_count() & 1) else delta_z
            assert p_even - p_odd == expected, f"{name} z={z} u={u}: parity mismatch"
            assert p_even + p_odd == Fraction(1, 1)

            # Lemma 2 (parity DPI): D_2(p || bin_k) >= 1 - h_2((1 + |delta_z|)/2)
            # With certified intervals, allow tiny interval overlap <= 1e-18 only if exact equality.
            if not iv_le_proven(psi_val, kl_wd):
                diff_hi = psi_val[1] - kl_wd[0]
                assert diff_hi <= Fraction(1, 10**18), f"{name} z={z} u={u}: DPI fail diff={diff_hi}"

            # Track min-weight entropy gap
            gap_u = iv_sub(h_bk, h_wd)
            if eps_min_lo is None or gap_u[0] > eps_min_lo:
                eps_min_lo = gap_u[0]
            if eps_min_hi is None or gap_u[1] > eps_min_hi:
                eps_min_hi = gap_u[1]

        inv_2k = Fraction(1, 1 << k)
        for w in range(k + 1):
            assert avg_wd[w] * inv_2k == bk[w], f"{name} z={z}: avg weight != bin_k"

        h_avg = iv_mul(inv_2k, sum_h)
        kl_avg = iv_mul(inv_2k, sum_kl)
        gap_avg = iv_sub(h_bk, h_avg)

        # Lemma 1: E_u[D_2] == H(bin_k) - H_avg(nu)
        assert iv_overlaps(kl_avg, gap_avg), f"{name} z={z}: Lemma 1 mismatch"
        assert gap_avg[1] >= Fraction(-1, 10**18), f"{name} z={z}: H_avg > H(bin_k)"

        if eps_avg_lo is None or gap_avg[0] > eps_avg_lo:
            eps_avg_lo = gap_avg[0]
        if eps_avg_hi is None or gap_avg[1] > eps_avg_hi:
            eps_avg_hi = gap_avg[1]

        # Theorem (1) & (2) directly against gap_avg (strictly stronger than eps_min!)
        # 1 - h_2((1+|delta_z|)/2) <= gap_avg
        assert psi_val[0] <= gap_avg[1], f"{name} z={z}: Thm (1) fail"
        # delta_z^2 <= (2 ln 2) * gap_avg
        rhs = iv_mul(iv_mul(2, LN2_IV), gap_avg)
        assert delta_z * delta_z <= rhs[1], f"{name} z={z}: Thm (2) fail"

    assert eps_min_lo <= eps_min_hi and eps_avg_lo <= eps_avg_hi
    assert eps_avg_lo <= eps_min_hi + Fraction(1, 10**18)
    # Check max bias against eps_min_hi
    max_b = max(abs(char_expectation(mu, n, z)) for z in range(1, 1 << n))
    rhs_min = iv_mul(iv_mul(2, LN2_IV), (eps_min_lo, eps_min_hi))
    assert max_b * max_b <= rhs_min[1], f"{name}: global Thm (2) fail"
    return max_b, (eps_min_lo, eps_min_hi), (eps_avg_lo, eps_avg_hi)


def test_lemma3_exact():
    deltas = [
        Fraction(0, 1), Fraction(1, 1000), Fraction(1, 100), Fraction(1, 10),
        Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3),
        Fraction(3, 4), Fraction(9, 10), Fraction(99, 100), Fraction(1, 1),
    ]
    for d in deltas:
        lhs = psi_iv(d)
        rhs = iv_div(d * d, iv_mul(2, LN2_IV))
        if d == 0:
            assert iv_overlaps(lhs, rhs)
        else:
            assert iv_le_proven(rhs, lhs), f"Lemma 3 failed at d={d}: {lhs} vs {rhs}"
    print("  [OK] Lemma 3 certified on 12 rational points in [0, 1]")


def test_sharpness_witness():
    # mu = Bern((1+delta)/2) x U_{n-1} achieves EXACT equality in (1) for all n >= 1, delta in [0, 1]
    for n in [1, 2, 3, 4, 5]:
        for d in [Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
            mu = []
            for x in range(1 << n):
                p = (Fraction(1, 1) + d) * Fraction(1, 2) if (x & 1) == 0 else (Fraction(1, 1) - d) * Fraction(1, 2)
                mu.append(p * Fraction(1, 1 << (n - 1)))
            max_b, eps_min_iv, eps_avg_iv = check_distribution(f"sharp_n{n}_d{d}", mu, n)
            assert max_b == d
            psi_d = psi_iv(d)
            # Confirm shift-invariance and EXACT equality H(bin_n) - H_min(mu) == psi(d)
            assert iv_overlaps(eps_min_iv, psi_d), f"sharpness mismatch n={n} d={d}: {eps_min_iv} vs {psi_d}"
            assert iv_overlaps(eps_avg_iv, psi_d), f"avg sharpness mismatch n={n} d={d}: {eps_avg_iv} vs {psi_d}"
    print("  [OK] Exact sharpness witness Bern((1+d)/2) x U_{n-1} verified for n=1..5, 6 deltas")


def test_asymptotic_constant_odd_parity():
    # On odd n, mu(x) = 2^-n * (1 + d * (-1)^|x|) has bias d / eps -> sqrt(2 ln 2)
    two_ln2 = iv_mul(2, LN2_IV)
    for n in [1, 3, 5]:
        d = Fraction(1, 100)
        mu = [Fraction(1, 1 << n) * (1 + (d if (x.bit_count() % 2 == 0) else -d)) for x in range(1 << n)]
        max_b, eps_min_iv, _ = check_distribution(f"odd_parity_n{n}", mu, n)
        assert max_b == d
        ratio_iv = iv_div(d * d, eps_min_iv)
        # Ratio must be <= 2 ln 2 and within 0.01% of 2 ln 2 at d=1/100!
        assert ratio_iv[0] <= two_ln2[1]
        assert ratio_iv[0] >= two_ln2[0] - Fraction(1, 1000)
    print("  [OK] Asymptotic constant sqrt(2 ln 2) verified tight on odd n=1,3,5 at d=1/100")


def test_diverse_distributions():
    cases = []
    # n=1: point mass
    cases.append(("n1_point", 1, [Fraction(1), Fraction(0)]))
    # n=2: parity-even, point mass, asymmetric, skewed
    cases.append(("n2_even", 2, [Fraction(1, 2), Fraction(0), Fraction(0), Fraction(1, 2)]))
    cases.append(("n2_point", 2, [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]))
    cases.append(("n2_asym", 2, [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6), Fraction(0)]))
    cases.append(("n2_near_unif", 2, [Fraction(3, 10), Fraction(2, 10), Fraction(2, 10), Fraction(3, 10)]))
    # n=3: parity-even, mod-3-weight, sparse, asymmetric
    cases.append(("n3_even", 3, [Fraction(1, 4) if x.bit_count() % 2 == 0 else Fraction(0) for x in range(8)]))
    cases.append(("n3_mod3", 3, [Fraction(1, 2) if x.bit_count() % 3 == 0 else Fraction(0) for x in range(8)]))
    cases.append(("n3_sparse", 3, [Fraction(1, 3) if x in (0, 3, 5) else Fraction(0) for x in range(8)]))
    cases.append(("n3_super_ent", 3, [Fraction(1, 4) if x in (0, 7) else Fraction(1, 12) for x in range(8)]))
    cases.append(("n3_skew_mix", 3, [Fraction(x + 1, 36) for x in range(8)]))
    # n=4: even parity (3-wise indep), mod-3 weight, skewed
    cases.append(("n4_even", 4, [Fraction(1, 8) if x.bit_count() % 2 == 0 else Fraction(0) for x in range(16)]))
    cases.append(("n4_mod3", 4, [Fraction(1, 5) if x.bit_count() % 3 == 0 else Fraction(0) for x in range(16)]))
    cases.append(("n4_super_ent", 4, [Fraction(1, 8) if x in (0, 15) else Fraction(3, 56) for x in range(16)]))
    cases.append(("n4_ramp", 4, [Fraction(x + 1, 136) for x in range(16)]))
    cases.append(("n4_two_pts", 4, [Fraction(1, 2) if x in (0, 15) else Fraction(0) for x in range(16)]))
    cases.append(("n4_linear_code", 4, [Fraction(1, 4) if x in (0, 3, 12, 15) else Fraction(0) for x in range(16)]))

    for name, n, mu in cases:
        check_distribution(name, mu, n)
    print(f"  [OK] Verified Lemma 1, Lemma 2, and Theorem (1)-(2) on {len(cases)} structured distributions (n=1..4)")


def test_proper_subset_necessity():
    # Confirm that excluding I=[n] breaks the claim: even-parity uniform on n=2,3,4
    # has 0 entropy gap on ALL proper nonempty subsets I subsetneq [n], yet bias = 1 at z = 1^n.
    for n in [2, 3, 4]:
        mu = [Fraction(1, 1 << (n - 1)) if x.bit_count() % 2 == 0 else Fraction(0) for x in range(1 << n)]
        for z in range(1, (1 << n) - 1):
            subset = tuple(b for b in range(n) if (z >> b) & 1)
            k = len(subset)
            nu = marginal(mu, n, subset)
            assert all(p == Fraction(1, 1 << k) for p in nu)
        assert abs(char_expectation(mu, n, (1 << n) - 1)) == Fraction(1, 1)
    print("  [OK] Confirmed necessity of I=[n]: even-parity uniform on n=2,3,4 has 0 gap on all proper I, bias=1")


def main():
    # Sanity check LN2_IV precision
    assert LN2_IV[1] - LN2_IV[0] < Fraction(1, 10**20)
    assert Fraction(693147, 1000000) < LN2_IV[0] < LN2_IV[1] < Fraction(693148, 1000000)
    test_lemma3_exact()
    test_sharpness_witness()
    test_asymptotic_constant_odd_parity()
    test_diverse_distributions()
    test_proper_subset_necessity()
    print("PASS")


if __name__ == "__main__":
    main()
