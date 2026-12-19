"""Independent from-scratch exact-arithmetic verifier for Yang-Wu-Hong Conjecture 4.1
(arXiv:1212.1611v2): N_{F_{l,e}^n} = wt(F_{l,e}^n) for all l >= 5 (with n not | e).

Written directly from main.tex ll. 120-133, 668-687 and PROOF.md without reading
verify.py. Strictly zero floating point: pure Python int and fractions.Fraction.
"""

from __future__ import annotations

from fractions import Fraction
from typing import List, Tuple


def fwht(vals: List[int]) -> List[int]:
    """Exact in-place-style Walsh-Hadamard transform using pure Python ints."""
    a = list(vals)
    n_tot = len(a)
    h = 1
    while h < n_tot:
        for i in range(0, n_tot, h * 2):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h *= 2
    return a


def f_cyclic_sign(n: int, l: int, e: int) -> List[int]:
    """Return (-1)^{F_{l,e}^n(x)} for x in 0..2^n - 1."""
    size = 1 << n
    # Precompute bit masks for each monomial i = 0..n-1
    masks = []
    for i in range(n):
        mk = 0
        for t in range(l):
            mk |= 1 << ((i + t * e) % n)
        masks.append(mk)
    out = [1] * size
    for x in range(size):
        parity = 0
        for mk in masks:
            if (x & mk) == mk:
                parity ^= 1
        out[x] = -1 if parity else 1
    return out


def f_open_sign(m: int, l: int, prefix_ones: int = 0, suffix_ones: int = 0) -> List[int]:
    """Return (-1)^{F_open(1^prefix_ones, y, 1^suffix_ones)} for y in 0..2^m - 1."""
    tot = prefix_ones + m + suffix_ones
    size = 1 << m
    # Build masks over the full string, fixing prefix and suffix bits to 1
    pre_mask = (1 << prefix_ones) - 1
    suf_shift = prefix_ones + m
    suf_mask = ((1 << suffix_ones) - 1) << suf_shift
    fixed = pre_mask | suf_mask
    var_masks = []
    for i in range(tot - l + 1):
        mk = ((1 << l) - 1) << i
        var_masks.append(mk)
    out = [1] * size
    for y in range(size):
        full = fixed | (y << prefix_ones)
        parity = 0
        for mk in var_masks:
            if (full & mk) == mk:
                parity ^= 1
        out[y] = -1 if parity else 1
    return out


def test_lemma1_exact() -> None:
    # Check exact recurrences g_m, S_m and bounds for l=5..15, m=0..40
    for l in range(5, 16):
        rho = Fraction(2) - Fraction(1, 1 << (l - 2))
        assert Fraction(15, 8) <= rho < 2
        # Check Lemma 1(1): (2/rho)^(l-1) < 3/2 < rho
        lhs = (Fraction(2) / rho) ** (l - 1)
        assert lhs < Fraction(3, 2) < rho
        # Compute g_m and S_m by recurrence and verify against open-chain brute force for small m
        g = [0] * 41
        S = [0] * 41
        g[0] = 1
        S[0] = 1
        for m in range(1, 41):
            S[m] = g[m - 1] - S[m - 1]
            g[m] = 2 * g[m - 1] if m < l else 2 * g[m - 1] - 2 * S[m - l]
            assert g[m] > 0
            assert 0 <= S[m] <= g[m]
            assert rho * g[m - 1] <= g[m] <= 2 * g[m - 1]
        # Verify against explicit FWHT for m <= 10 (l <= 7)
        if l <= 7:
            for m in range(0, 11):
                assert sum(f_open_sign(m, l)) == g[m]
                assert sum(f_open_sign(m, l, prefix_ones=l - 1)) == S[m]
    print("  [OK] Lemma 1 exact recurrences, growth bounds, and brute-force match (l=5..15)")


def test_lemma2_exact_rationals() -> None:
    def sigma_l(l: int) -> Fraction:
        rho = Fraction(2) - Fraction(1, 1 << (l - 2))
        c = Fraction(1, 1) / (rho - 1)
        phi = [Fraction(1, 1 << p) for p in range(l - 1)] + [c * (rho ** (-(l - 1)))]
        total = Fraction(0)
        for p in range(l):
            for q in range(l):
                if p + q >= l - 1 and (p + q) % 2 == (l - 1) % 2:
                    total += phi[p] * phi[q]
        return total

    # Check exact l=5 decomposition in PROOF.md lines 109-113
    s5 = sigma_l(5)
    part1 = Fraction(13, 64)
    part2 = Fraction(16384, 70875)
    part3 = Fraction(1073741824, 125581640625)
    assert s5 == part1 + part2 + part3
    assert part1 < Fraction(21, 100)
    assert part2 < Fraction(24, 100)
    assert part3 < Fraction(1, 100)
    assert s5 < Fraction(46, 100) < Fraction(1, 2)

    # Check l=6..30 exact values < 33/84 < 1/2
    for l in range(6, 31):
        sl = sigma_l(l)
        assert sl < Fraction(33, 84) < Fraction(1, 2), (l, sl)
        # Also verify consequence: rho^(-(p+1)) <= 2^(-p) for 0 <= p <= l-2
        rho = Fraction(2) - Fraction(1, 1 << (l - 2))
        for p in range(l - 1):
            assert rho ** (-(p + 1)) <= Fraction(1, 1 << p)
    # Also verify Step 2 inequality 6l - 4 < 2^l for l=5..100
    for l in range(5, 101):
        assert 6 * l - 4 < (1 << l)
    print("  [OK] Lemma 2 exact Fractions (l=5 exact split, l=6..30 < 33/84 < 1/2) & Step 2 PASS")


def test_lemma3_exhaustive() -> None:
    for l in (5, 6):
        rho = Fraction(2) - Fraction(1, 1 << (l - 2))
        c = Fraction(1, 1) / (rho - 1)
        max_m = 10 if l == 5 else 9
        for m in range(0, max_m + 1):
            h_spec = fwht(f_open_sign(m, l))
            g_m = h_spec[0]
            sr_spec = fwht(f_open_sign(m, l, prefix_ones=l - 1))
            sl_spec = fwht(f_open_sign(m, l, suffix_ones=l - 1))
            u_spec = fwht(f_open_sign(m, l, prefix_ones=l - 1, suffix_ones=l - 1))
            for a in range(1 << m):
                assert abs(h_spec[a]) <= g_m
                if a != 0 and m >= l:
                    assert abs(h_spec[a]) < g_m
                assert abs(sr_spec[a]) <= c * g_m
                assert abs(sl_spec[a]) <= c * g_m
                assert abs(u_spec[a]) <= (c * c) * g_m
    print("  [OK] Lemma 3 exhaustive FWHT bounds (l=5 m<=10, l=6 m<=9)")


def test_cyclic_and_step5() -> None:
    # Verify Conjecture 4.1 Theorem + Step 5 bound |M(b)| <= Sigma_l * g_{n-1}
    cases = 0
    for l in (5, 6, 7):
        rho = Fraction(2) - Fraction(1, 1 << (l - 2))
        c = Fraction(1, 1) / (rho - 1)
        phi = [Fraction(1, 1 << p) for p in range(l - 1)] + [c * (rho ** (-(l - 1)))]
        sig_l = sum(
            phi[p] * phi[q]
            for p in range(l)
            for q in range(l)
            if p + q >= l - 1 and (p + q) % 2 == (l - 1) % 2
        )
        max_n = 12 if l == 5 else (11 if l == 6 else 10)
        for n in range(2, max_n + 1):
            for e in range(1, n + 1):
                if n % e == 0 and e == n:
                    # Degenerate case n | e: linear function, N=0 != 2^(n-1) = wt
                    spec = fwht(f_cyclic_sign(n, l, e))
                    assert spec[0] == 0
                    max_abs = max(abs(v) for v in spec)
                    assert max_abs == (1 << n)
                    continue
                spec = fwht(f_cyclic_sign(n, l, e))
                w0 = spec[0]
                assert w0 > 0, (l, n, e, w0)
                for a in range(1, 1 << n):
                    assert abs(spec[a]) < w0, (l, n, e, a, spec[a], w0)
                # Check N_F = N_F^aff = wt(F)
                wt = ((1 << n) - w0) // 2
                n_lin = ((1 << n) - max(spec)) // 2
                n_aff = ((1 << n) - max(abs(v) for v in spec)) // 2
                assert n_lin == wt and n_aff == wt
                # Check Step 5 exact inequality when e=1 and n >= 2l - 1
                if e == 1 and n >= 2 * l - 1:
                    g_nm1 = sum(f_open_sign(n - 1, l))
                    assert w0 >= 2 * (1 - sig_l) * g_nm1
                    for a in range(1, 1 << n):
                        assert abs(spec[a]) <= 2 * sig_l * g_nm1
                cases += 1
    print(f"  [OK] Cyclic Conjecture 4.1 + Step 5 exact bounds PASS ({cases} (l,n,e) instances + n|e edge case)")


def main() -> None:
    print("Running check-1 independent verifier for Yang-Wu-Hong (arXiv:1212.1611v2)...")
    test_lemma1_exact()
    test_lemma2_exact_rationals()
    test_lemma3_exhaustive()
    test_cyclic_and_step5()
    print("PASS")


if __name__ == "__main__":
    main()
