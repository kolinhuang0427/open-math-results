"""Independent exact/high-precision verifier for targets/hod-1711.00762-entropy-lipschitz.

Written from scratch directly from arXiv:1711.00762v1 (FEI_lb.tex) and PROOF.md,
WITHOUT reading verify.py. Zero binary float (uses Decimal at 60 digits & Fraction only).
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import itertools

getcontext().prec = 60

ONE = Decimal(1)
TWO = Decimal(2)
THREE = Decimal(3)
E = ONE.exp()
LN2 = TWO.ln()


def log2_d(x):
    return x.ln() / LN2


def phi_d(t):
    if t == 0:
        return Decimal(0)
    at = abs(t)
    return TWO * t * t * log2_d(at)


def psi_d(a):
    return phi_d(a + 1) - phi_d(a - 1)


def e_exact(a):
    ad = Decimal(a)
    if a == 1:
        return psi_d(ad) - Decimal(4) * ad / LN2
    return psi_d(ad) - Decimal(8) * ad * log2_d(ad) - Decimal(4) * ad / LN2


def e_series(a, terms=120):
    ad = Decimal(a)
    inv_a = ONE / ad
    inv_a2 = inv_a * inv_a
    pw = inv_a
    s = Decimal(0)
    for j in range(1, terms + 1):
        s += pw / Decimal(j * (4 * j * j - 1))
        pw *= inv_a2
    return (Decimal(4) / LN2) * s


def test_rational_and_claim():
    # Proof constants
    assert Fraction(1, 2) < Fraction(1)  # sanity
    assert Decimal("0.5") < LN2 < ONE
    assert Decimal("2.718") < E
    assert Decimal("0.693") < LN2
    assert Fraction(2718, 1000) * Fraction(693, 1000) == Fraction(1883574, 1000000)
    assert Fraction(17, 2) * Fraction(1883574, 1000000) > 16
    assert Fraction(272, 100) ** 2 < 8
    assert E * E < Decimal(8)
    assert Decimal(16) / (E * LN2) < Decimal("8.5")

    # Claim: e(1) in (0, 4); e(a) == series for odd a in 3..99; 0 < e(a) < 1
    e1 = e_exact(1)
    assert Decimal(0) < e1 < Decimal(4)
    assert abs(e1 - (Decimal(8) - Decimal(4) / LN2)) < Decimal("1e-55")
    for a in range(3, 100, 2):
        ev = e_exact(a)
        sv = e_series(a)
        assert abs(ev - sv) < Decimal("1e-45"), (a, ev, sv)
        assert Decimal(0) < ev < ONE, (a, ev)

    # Check telescoping upper bound 2/(3 ln 2) < 1
    assert TWO / (THREE * LN2) < ONE
    print(f"Constants & Claim OK: 16/(e ln 2)={Decimal(16)/(E*LN2):.6f}, e(1)={e1:.6f}, e(3)={e_exact(3):.6f}")


def test_step3_and_exhaustive():
    # Step 3 pointwise check on odd a in [-201, 201], n in {2, 3, 4, 6, 8, 12}
    coeff = Decimal(8) / (E * LN2)
    for n in (2, 3, 4, 6, 8, 12):
        N = Decimal(1 << n)
        sqN = N.sqrt()
        for a in range(-201, 202, 2):
            ad = Decimal(a)
            t = ad / sqN
            sgn = ONE if a > 0 else -ONE
            r_val = sgn * e_exact(abs(a)) + (Decimal(8) * sqN / LN2) * t * (abs(t).ln())
            if a == 1:
                assert r_val < Decimal(0), (n, a, r_val)
            elif a <= -1:
                assert r_val < coeff * sqN, (n, a, r_val)
            else:
                assert r_val < ONE + coeff * sqN * t * t, (n, a, r_val)

    # Exhaustive check of ALL Boolean functions f : {0,1}^n -> {-1, 1} for n = 1, 2, 3
    # Flip entry 0 (by symmetry suffices to check f(0)=-1, g(0)=+1)!
    def entropy_from_truth(vals, n):
        N = 1 << n
        # Fast Walsh-Hadamard transform (integer!)
        a = list(vals)
        step = 1
        while step < N:
            for i in range(0, N, step * 2):
                for j in range(i, i + step):
                    u, v = a[j], a[j + step]
                    a[j] = u + v
                    a[j + step] = u - v
            step *= 2
        # H = sum (a_S/N)^2 log2(N^2 / a_S^2) = 2n - (1/N^2) sum phi(a_S)
        s_phi = sum(phi_d(Decimal(x)) for x in a)
        return Decimal(2 * n) - s_phi / Decimal(N * N), a

    for n in (1, 2, 3):
        N = 1 << n
        sqN = Decimal(N).sqrt()
        ub_exact = Decimal(16) / (E * LN2 * sqN) + ONE / Decimal(N)
        ub_9 = Decimal(9) / sqN
        max_diff = Decimal(0)
        count = 0
        for mask in range(1 << (N - 1)):
            # f(0) = -1, remaining entries from mask
            f = [-1] + [1 if (mask >> i) & 1 else -1 for i in range(N - 1)]
            g = [1] + f[1:]
            hf, cf = entropy_from_truth(f, n)
            hg, cg = entropy_from_truth(g, n)
            # Check eq (1) and eq (2)
            if n >= 2:
                a_vec = [x + 1 for x in cf]
                assert all(x % 2 == 1 for x in a_vec)
                assert sum(a_vec) == 0
                assert sum(x * x for x in a_vec) == N * (N - 1)
                rhs2 = sum(psi_d(Decimal(x)) for x in a_vec) / Decimal(N * N)
                assert abs((hf - hg) - rhs2) < Decimal("1e-50")
            diff = abs(hf - hg)
            assert diff <= ub_exact and diff < ub_9
            if n >= 2:
                assert ub_exact < ub_9
            if diff > max_diff:
                max_diff = diff
            count += 1
        print(f"n={n} (N={N}): checked {count} pairs, max |H[f]-H[g]|*sqrt(N) = {max_diff * sqN:.6f} < {ub_exact * sqN:.6f} < 9")

    # Check Niho spectrum lower bound > 8/(3 sqrt(N)) for n = 4, 8, 12, 16
    for n in (4, 8, 12, 16, 20):
        N = 1 << n
        sqN_int = 1 << (n // 2)
        sqN = Decimal(sqN_int)
        # Spectrum of f from FEI_lb.tex Table tab:niho-spectrum:
        # (-1/sqN): (N - sqN)/3, (0): (N - sqN)/2, (+1/sqN): sqN, (+2/sqN): (N - sqN)/6
        assert (N - sqN_int) % 6 == 0
        spec = [
            (-sqN_int, (N - sqN_int) // 3),
            (0, (N - sqN_int) // 2),
            (sqN_int, sqN_int),
            (2 * sqN_int, (N - sqN_int) // 6),
        ]
        # Verify Parseval sum = N^2 and sum mult = N
        assert sum(m for _, m in spec) == N
        assert sum(v * v * m for v, m in spec) == N * N
        # Niho has sum(f_hat) = f(0) = +1, so flipping 0 gives g = f - 2*1_0, i.e., a = Nf_hat - 1
        a_spec = [(v - 1, m) for v, m in spec]
        assert sum(a * m for a, m in a_spec) == 0
        assert sum(a * a * m for a, m in a_spec) == N * (N - 1)
        dh = sum(Decimal(m) * psi_d(Decimal(a)) for a, m in a_spec) / Decimal(N * N)
        if n >= 8:
            assert abs(dh) > Decimal(8) / (THREE * sqN)
        # Also verify Theorem 1 upper bound holds on Niho!
        assert abs(dh) < Decimal(16) / (E * LN2 * sqN) + ONE / Decimal(N)
        print(f"Niho n={n}: (H[g]-H[f])*sqrt(N) = {dh * sqN:.6f} (vs 8/3 = {Decimal(8)/THREE:.6f})")

    # Check Remark relaxation optimum max_{b>1} 16 b log2(b)/(1+b^2) approx 7.6491
    best_rel = Decimal(0)
    best_b = Decimal(0)
    for k in range(3000, 3600):
        b = Decimal(k) / Decimal(1000)
        val = Decimal(16) * b * log2_d(b) / (ONE + b * b)
        if val > best_rel:
            best_rel = val
            best_b = b
    print(f"Relaxation max ≈ {best_rel:.6f} at b={best_b}")
    assert Decimal("7.64") < best_rel < Decimal("7.66")


if __name__ == "__main__":
    test_rational_and_claim()
    test_step3_and_exhaustive()
    print("PASS")
