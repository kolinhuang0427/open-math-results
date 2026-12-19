"""Zero-binary-float verification (50-digit Decimal + exact Fraction) of
targets/hod-1711.00762-entropy-lipschitz/PROOF.md (Open Problem 3 of arXiv:1711.00762v1).
"""

from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 50
TWO = Decimal(2)
ONE = Decimal(1)
ZERO = Decimal(0)
LN2 = TWO.ln()
E = ONE.exp()


def log2_d(x):
    return x.ln() / LN2


def phi(t):
    if t == 0:
        return ZERO
    dt = Decimal(t)
    return TWO * dt * dt * log2_d(abs(dt))


def psi(a):
    return phi(a + 1) - phi(a - 1)


def e_rem(a):
    da = Decimal(a)
    return psi(a) - Decimal(8) * da * log2_d(da) - Decimal(4) * da / LN2


def H_from_counts(N, hist):
    """hist: dict mapping integer c = N * f_hat(S) to multiplicity."""
    N2 = Decimal(N * N)
    ent = ZERO
    for c, mult in hist.items():
        if c != 0:
            p = Decimal(c * c) / N2
            ent -= Decimal(mult) * p * log2_d(p)
    return ent


def wht_counts(n, f):
    N = 1 << n
    a = list(f)
    h = 1
    while h < N:
        for i in range(0, N, 2 * h):
            for j in range(i, i + h):
                x, y = a[j], a[j + h]
                a[j], a[j + h] = x + y, x - y
        h *= 2
    hist = {}
    for c in a:
        hist[c] = hist.get(c, 0) + 1
    return hist


def verify_constants():
    assert Fraction(1, 2) < Fraction(693, 1000) and Decimal("0.693") < LN2 < ONE
    assert Decimal("2.718") < E < Decimal("2.72")
    assert E * E < Decimal(8)
    assert Decimal(4) / LN2 > Decimal(4) and Decimal(4) / LN2 < Decimal(8)
    assert Decimal("2.718") * Decimal("0.693") == Decimal("1.883574")
    assert E * LN2 > Decimal("1.883574")
    assert Decimal("8.5") * Decimal("1.883574") == Decimal("16.010379") > Decimal(16)
    c_main = Decimal(16) / (E * LN2)
    assert c_main < Decimal("8.5")
    assert c_main + Decimal("0.5") < Decimal(9)
    print(f"OK: Constants verified: 16/(e ln 2) = {str(c_main)[:10]} < 8.5, 2/(3 ln 2) = {str(TWO/(3*LN2))[:10]} < 1.")


def verify_remainder_series():
    e1 = e_rem(1)
    assert e1 == Decimal(8) - Decimal(4) / LN2
    assert ZERO < e1 < Decimal(4)
    for a in range(3, 100, 2):
        lhs = e_rem(a)
        rhs = ZERO
        da = Decimal(a)
        pow_a = da
        for j in range(1, 120):
            rhs += ONE / (Decimal(j) * Decimal(4 * j * j - 1) * pow_a)
            pow_a *= da * da
        rhs *= Decimal(4) / LN2
        assert abs(lhs - rhs) < Decimal("1e-40"), (a, lhs, rhs)
        assert ZERO < lhs <= TWO / (Decimal(3) * LN2) < ONE
    # Also check oddness of psi and a -> 8a log2|a| + 4a/ln2
    for a in range(1, 30, 2):
        assert psi(-a) == -psi(a)
    print("OK: Exact Taylor series and 0 < e(a) < 1 verified for odd a in [3..99] to 1e-40.")


def verify_pointwise_bounds():
    coef = Decimal(8) / (E * LN2)
    for n in (2, 3, 4, 6, 8, 12):
        N = 1 << n
        sN = Decimal(N).sqrt()
        for a in range(-199, 200, 2):
            t = Decimal(a) / sN
            sgn = ONE if a > 0 else -ONE
            r = sgn * e_rem(abs(a)) + (Decimal(8) * sN / LN2) * t * abs(t).ln()
            if a == 1:
                assert r < ZERO
            elif a <= -1:
                assert r < coef * sN
            else:
                assert r < ONE + coef * sN * t * t
    print("OK: Pointwise upper bound on r(a) verified across odd a in [-199..199], n in {2,3,4,6,8,12}.")


def verify_small_n_exhaustive():
    c_main = Decimal(16) / (E * LN2)
    for n in (1, 2, 3):
        N = 1 << n
        sN = Decimal(N).sqrt()
        bound = c_main / sN + ONE / Decimal(N)
        best = ZERO
        for mask in range(1 << (N - 1)):
            f = [-1] + [1 if (mask >> i) & 1 else -1 for i in range(N - 1)]
            g = [1] + f[1:]
            hf = H_from_counts(N, wht_counts(n, f))
            hg = H_from_counts(N, wht_counts(n, g))
            diff = abs(hf - hg)
            assert diff <= bound and diff < Decimal(9) / sN
            # Verify formula (2): H[f] - H[g] == (1/N^2) sum_S psi(a_S)
            hf_hist = wht_counts(n, f)
            s_psi = sum(Decimal(mult) * psi(c + 1) for c, mult in hf_hist.items())
            assert abs((hf - hg) - s_psi / Decimal(N * N)) < Decimal("1e-42")
            if diff * sN > best:
                best = diff * sN
        print(f"OK: Exhaustive n={n} (N={N}): max |H[f]-H[g]|*sqrt(N) = {str(best)[:10]} < 9.")


def verify_niho_spectrum():
    c_main = Decimal(16) / (E * LN2)
    for n in (4, 8, 12, 16):
        N = 1 << n
        sN = 1 << (n // 2)
        # Spectrum of f(x) = (-1)^{Tr(x^{2 sqrt(N) - 1})} from Table 1 of 1711.00762
        # N*f_hat values: -sN, 0, +sN, +2*sN
        m_neg = (N - sN) // 3
        m_zero = (N - sN) // 2
        m_pos1 = sN
        m_pos2 = (N - sN) // 6
        assert 3 * m_neg == N - sN and 2 * m_zero == N - sN and 6 * m_pos2 == N - sN
        assert m_neg + m_zero + m_pos1 + m_pos2 == N
        # Flipping f(0^n) = +1 to g(0^n) = -1 shifts every N*f_hat by -2
        hist_f = {-sN: m_neg, 0: m_zero, sN: m_pos1, 2 * sN: m_pos2}
        hist_g = {c - 2: m for c, m in hist_f.items()}
        # Check Parseval for both
        assert sum(m * c * c for c, m in hist_f.items()) == N * N
        assert sum(m * c * c for c, m in hist_g.items()) == N * N
        diff = abs(H_from_counts(N, hist_f) - H_from_counts(N, hist_g)) * Decimal(sN)
        if n >= 8:
            assert Decimal(8) / Decimal(3) < diff < c_main + ONE / Decimal(sN)
            print(f"OK: Niho n={n} (N={N}): |H[f]-H[g]|*sqrt(N) = {str(diff)[:10]} in (8/3, 9).")
        else:
            assert ZERO < diff < c_main + ONE / Decimal(sN)
            print(f"OK: Niho n={n} (N={N}): |H[f]-H[g]|*sqrt(N) = {str(diff)[:10]} in (0, 9).")


def main():
    verify_constants()
    verify_remainder_series()
    verify_pointwise_bounds()
    verify_small_n_exhaustive()
    verify_niho_spectrum()
    print("PASS")


if __name__ == "__main__":
    main()
