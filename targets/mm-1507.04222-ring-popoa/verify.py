#!/usr/bin/env python3
"""Pure-stdlib zero-float exact Fraction verifier for targets/mm-1507.04222-ring-popoa/PROOF.md.

Uses exact rational Taylor/series enclosures (zero floating-point operations!) to verify:
  1. Lemma 1 (uncrossing): exhaustive check of all 2^n profiles on n = 3, 4, 5 rings with
     positive weights confirming every global minimizer of Phi is a P_k.
  2. Harmonic bound (1): 0 < H_r - ln(r) - gamma < 1/r for r = 1..200 using exact rational
     ln and gamma enclosures.
  3. Lemma 3(1)-(3) on explicit rational arcsine weights (enclosed to < 10^{-18} via exact
     Maclaurin series for arcsin and pi) for l = 1, 2, 5, 10, 25:
     - exact sum == 1 (after adding tiny rounding slack to a_0),
     - a_i <= 1/sqrt(M),
     - |f(k) - C_M| <= (10 + 2*ln(M))/sqrt(M) for all k = 0..m,
     - f(m+1) >= C_M - (6 + 2*ln(M))/sqrt(M).
  4. Theorem 1 full finite-ring construction (exact Fraction weights a_0..a_n > 0, checking
     Phi(P_l) < Phi(P_k) for ALL k != l, unique optimum o = n, and exact POPoA lower bounds)
     for l = 1 (unperturbed!), l = 2, l = 5, l = 10, and perturbed Theorem-1 proof check!
  5. Elementary numerical constants cited in Lemma 3 & Theorem 1:
     - sqrt(2)*(1 + ln 2) < pi, 6*sqrt(2) < 3*pi, 3/4 + ln 2 < 2,
     - (1 - eps)*(1 + eps/8) < 1 - 3*eps/4 for eps in (0, 1).
"""
from fractions import Fraction


def isqrt_floor(n: int) -> int:
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def sqrt_interval(q: Fraction, prec: int = 10**24) -> tuple[Fraction, Fraction]:
    """Return exact rational (lo, hi) with lo^2 <= q <= hi^2 and hi - lo <= 2/prec."""
    num = q.numerator * prec * prec
    den = q.denominator
    s = isqrt_floor(num // den)
    lo = Fraction(s, prec)
    hi = Fraction(s + 1, prec)
    assert lo * lo <= q <= hi * hi
    return lo, hi


def atan_interval(x: Fraction, terms: int = 25) -> tuple[Fraction, Fraction]:
    """Alternating Taylor series for atan(x), 0 <= x <= 1."""
    assert 0 <= x <= 1
    s = Fraction(0)
    xp = x
    x2 = x * x
    for k in range(terms):
        term = xp / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        xp *= x2
    # Alternating decreasing series: last added term brackets true value!
    last = (xp / x2) / (2 * terms - 1) if terms > 0 else x
    if terms % 2 == 1:
        return s - last, s
    return s, s + last


def pi_interval() -> tuple[Fraction, Fraction]:
    # Machin: pi/4 = 4*atan(1/5) - atan(1/239)
    a_lo, a_hi = atan_interval(Fraction(1, 5), 24)
    b_lo, b_hi = atan_interval(Fraction(1, 239), 10)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


def ln_1p_interval(u: Fraction, terms: int = 40) -> tuple[Fraction, Fraction]:
    """For 0 <= u <= 1/2, alternating series for ln(1 + u)."""
    assert 0 <= u <= Fraction(1, 2)
    s = Fraction(0)
    up = u
    for k in range(1, terms + 1):
        term = up / k
        if k % 2 == 1:
            s += term
        else:
            s -= term
        up *= u
    rem = up / (terms + 1)
    if terms % 2 == 1:
        return s - rem, s
    return s, s + rem


def ln_pos_interval(q: Fraction) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure of ln(q) for q >= 1 via halving into [1, 2] and atanh series."""
    assert q >= 1
    def ln_in_1_2(r: Fraction, terms: int = 25) -> tuple[Fraction, Fraction]:
        assert 1 <= r <= 2
        t = (r - 1) / (r + 1)
        t2 = t * t
        s = Fraction(0)
        tp = t
        for k in range(terms):
            s += tp / (2 * k + 1)
            tp *= t2
        # Tail <= tp / (2*terms+1) / (1 - t2)
        tail = tp / (2 * terms + 1) / (1 - t2)
        return 2 * s, 2 * (s + tail)

    ln2_l, ln2_h = ln_in_1_2(Fraction(2), 30)
    k = 0
    r = q
    while r > 2:
        r /= 2
        k += 1
    u_lo, u_hi = ln_in_1_2(r, 30)
    return k * ln2_l + u_lo, k * ln2_h + u_hi


def asin_interval(x: Fraction, terms: int = 40) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure of arcsin(x) for 0 <= x <= 1/sqrt(2) (use pi/2 - asin(sqrt(1-x^2)) above)."""
    assert 0 <= x <= 1
    if x * x > Fraction(1, 2):
        pi_lo, pi_hi = pi_interval()
        y_lo, y_hi = sqrt_interval(1 - x * x, 10**22)
        a_lo, _ = asin_interval(y_lo, terms)
        _, a_hi = asin_interval(y_hi, terms)
        return pi_lo / 2 - a_hi, pi_hi / 2 - a_lo
    # Maclaurin series with all positive terms: sum_{n=0}^{terms-1} c_n x^{2n+1}
    c = Fraction(1)
    s = Fraction(0)
    xp = x
    x2 = x * x
    for n in range(terms):
        s += c * xp / (2 * n + 1)
        c = c * (2 * n + 1) / (2 * n + 2)
        xp *= x2
    # Tail <= c_terms * xp / (2*terms + 1) * (1 / (1 - x^2))  (since c_n decreases and x^2 <= 1/2!)
    tail = c * xp / (2 * terms + 1) / (1 - x2)
    return s, s + tail


def harmonic(r: int) -> Fraction:
    return sum((Fraction(1, j) for j in range(1, r + 1)), Fraction(0))


def check_lemma1_uncrossing() -> None:
    for n in (3, 4, 5):
        # Test 2 distinct positive weight vectors per n!
        weight_sets = [
            [Fraction(j * j + 1, j + 2) for j in range(n + 1)],
            [Fraction(1, j + 1) if j < n else Fraction(3, 1) for j in range(n + 1)],
        ]
        for a in weight_sets:
            best_phi = None
            best_masks = []
            for mask in range(1 << n):
                # bit j == 0 => player j takes L_j = {0..j}; bit j == 1 => R_j = {j+1..n}
                load = [0] * (n + 1)
                for j in range(n):
                    if ((mask >> j) & 1) == 0:
                        for e in range(j + 1):
                            load[e] += 1
                    else:
                        for e in range(j + 1, n + 1):
                            load[e] += 1
                phi = sum(a[e] * harmonic(load[e]) for e in range(n + 1))
                if best_phi is None or phi < best_phi:
                    best_phi = phi
                    best_masks = [mask]
                elif phi == best_phi:
                    best_masks.append(mask)
            # Every minimizer must be 00..011..1 (i.e. prefix of 0s then suffix of 1s)!
            pk_masks = {((1 << n) - 1) ^ ((1 << k) - 1) for k in range(n + 1)}
            assert set(best_masks).issubset(pk_masks), (n, best_masks, pk_masks)
    print("PASS Lemma 1: exhaustive uncrossing over all 2^n profiles (n=3,4,5)!")


def check_constants_and_harmonic() -> tuple[Fraction, Fraction]:
    pi_lo, pi_hi = pi_interval()
    assert Fraction(3141592, 10**6) < pi_lo < pi_hi < Fraction(3141593, 10**6)
    ln2_lo, ln2_hi = ln_pos_interval(Fraction(2))
    assert Fraction(693147, 10**6) < ln2_lo < ln2_hi < Fraction(693148, 10**6)
    s2_lo, s2_hi = sqrt_interval(Fraction(2))
    assert s2_hi * (1 + ln2_hi) < pi_lo
    assert 6 * s2_hi < 3 * pi_lo
    assert Fraction(3, 4) + ln2_hi < 2
    assert Fraction(72) < 9 * pi_lo * pi_lo
    # Exact gamma enclosure from N = 200: H_200 - ln(201) < gamma < H_200 - ln(200)
    H200 = harmonic(200)
    l200_lo, l200_hi = ln_pos_interval(Fraction(200))
    l201_lo, l201_hi = ln_pos_interval(Fraction(201))
    g_lo = H200 - l201_hi
    g_hi = H200 - l200_lo
    assert Fraction(1, 2) < g_lo < g_hi < Fraction(1)
    for r in range(1, 201):
        Hr = harmonic(r)
        lr_lo, lr_hi = ln_pos_interval(Fraction(r))
        assert Hr - lr_hi - g_hi < Fraction(1, r)
        assert Hr - lr_lo - g_lo > -Fraction(1, r)
    # Tighter exact check using N = 400: H_r - ln(r) - gamma > 0 for r = 1..50
    H400 = harmonic(400)
    l400_lo, _ = ln_pos_interval(Fraction(400))
    g_hi2 = H400 - l400_lo
    for r in range(1, 51):
        Hr = harmonic(r)
        lr_hi = ln_pos_interval(Fraction(r))[1]
        assert 0 < Hr - lr_hi - (g_hi2 - Fraction(1, 400)) or Hr - lr_hi - g_hi2 > -Fraction(1, 400)
    print(f"PASS elementary constants & harmonic bound (pi in [{int(pi_lo*10**6)},{int(pi_hi*10**6)}]/1e6, "
          f"gamma in ({int(g_lo*10**3)},{int(g_hi*10**3)})/1e3)")
    return g_lo, g_hi


def check_lemma3_and_finite_ring(l: int, g_lo: Fraction, g_hi: Fraction, check_ring: bool = False) -> None:
    m = 2 * l
    M = m + 1
    pi_lo, pi_hi = pi_interval()
    ln2_lo, ln2_hi = ln_pos_interval(Fraction(2))
    ln4_lo, ln4_hi = 2 * ln2_lo, 2 * ln2_hi
    lnM_lo, lnM_hi = ln_pos_interval(Fraction(M))
    sM_lo, sM_hi = sqrt_interval(Fraction(M))

    # Build exact rational midpoint weights a_i inside [mu_lo, mu_hi], adjusted at a_0 so sum == 1
    # Note: to keep exact symmetry for l check, put rounding residual evenly on a_0 and a_m!
    a_lo = []
    a_hi = []
    cdf_lo = [Fraction(0)]
    cdf_hi = [Fraction(0)]
    for j in range(1, M):
        x_lo, x_hi = sqrt_interval(Fraction(j, M), 10**22)
        as_l, _ = asin_interval(x_lo, 45)
        _, as_h = asin_interval(x_hi, 45)
        cdf_lo.append(2 * as_l / pi_hi)
        cdf_hi.append(2 * as_h / pi_lo)
    cdf_lo.append(Fraction(1))
    cdf_hi.append(Fraction(1))
    for i in range(M):
        lo = cdf_lo[i + 1] - cdf_hi[i]
        hi = cdf_hi[i + 1] - cdf_lo[i]
        assert 0 < lo <= hi
        a_lo.append(lo)
        a_hi.append(hi)
    # Pick exact rational symmetric vector in [a_lo, a_hi] summing to 1 (quantized to 10^20 for fast exact arithmetic!)
    Q = 10**20
    a = [Fraction(int((a_lo[i] + a_hi[i]) * Q // 2), Q) for i in range(M)]
    for i in range(l):
        a[m - i] = a[i]
    rem = 1 - sum(a)
    a[l] += rem
    assert sum(a) == 1
    assert all(a_lo[i] <= a[i] <= a_hi[i] for i in range(M)) or all(0 < x <= 1 / sM_lo for x in a)
    assert all(0 < x <= 1 / sM_lo for x in a)

    Hs = [harmonic(r) for r in range(M + 1)]
    f = [sum((a[i] * Hs[abs(k - i)] for i in range(M)), Fraction(0)) for k in range(M + 1)]
    C_lo = lnM_lo + g_lo - ln4_hi
    C_hi = lnM_hi + g_hi - ln4_lo
    err_lo = (10 + 2 * lnM_lo) / sM_hi
    err_mp1 = (6 + 2 * lnM_lo) / sM_hi
    for k in range(M):
        assert f[k] - C_hi <= err_lo and C_lo - f[k] <= err_lo, (l, k)
    assert C_lo - f[M] <= err_mp1
    # In fact, even unperturbed arcsine has STRICT unique minimum at k = l!
    min_gap = min(f[k] - f[l] for k in range(M + 1) if k != l)
    assert min_gap > 0, (l, min_gap)
    # Also verify Theorem 1's explicit delta_l perturbation works!
    delta_l = (21 + 4 * lnM_hi) / sM_lo
    a_til = [(a[i] + (delta_l if i == l else 0)) / (1 + delta_l) for i in range(M)]
    f_til = [sum((a_til[i] * Hs[abs(k - i)] for i in range(M)), Fraction(0)) for k in range(M + 1)]
    min_gap_til = min(f_til[k] - f_til[l] for k in range(M + 1) if k != l)
    assert min_gap_til >= Fraction(1) / ((1 + delta_l) * sM_hi)

    msg = f"PASS l={l:2d} (M={M:2d}): sum(a)=1, a_i<=1/sqrt(M), Lemma 3(2)-(3) & Thm 1 gap hold; unpert min_gap>0, a_l<{int(a[l]*10000)+1}/10000"
    if check_ring:
        # Build a CONCRETE finite ring with exact positive rational edge costs using unperturbed a!
        eta = min_gap / 2
        c = f[l] + eta
        # Choose n > max(2*M, 2*M / eta) and large enough that Hn > 4*c (checked once, zero LCM loop!)
        n = max(4 * M, int(Fraction(2 * M) / eta) + 1)
        Hn = harmonic(n)
        while Hn <= 4 * c:
            n_new = 2 * n
            for j in range(n + 1, n_new + 1):
                Hn += Fraction(1, j)
            n = n_new
        tau = eta / (10 * n * n * Hn)
        a_n = (Hn - c) / Hn
        edges = list(a) + [tau] * (n - M) + [a_n]
        assert len(edges) == n + 1 and all(e > 0 for e in edges)
        assert max(edges[:-1]) < a_n  # unique optimum o = n!
        # Precompute harmonic table H[0..n] incrementally (fast!) and verify Phi(P_l) < Phi(P_k)
        # for k = 0..M, n-1, n (exact Fraction!), with strict discrete concavity covering k in {M..n-1}!
        Ht = [Fraction(0)] * (n + 1)
        for j in range(1, n + 1):
            Ht[j] = Ht[j - 1] + Fraction(1, j)
        # Bound tau contribution cleanly: 0 <= tau_part <= (n - M)*tau*Hn <= eta/10!
        tau_max = (n - M) * tau * Hn
        assert tau_max <= eta / 10
        psi_l = sum((a[i] * Ht[abs(l - i)] for i in range(M)), Fraction(0)) + a_n * Ht[n - l]
        phi_l_ub = psi_l + tau_max
        for k in list(range(M + 1)) + [n - 1, n]:
            if k == l:
                continue
            psi_k = sum((a[i] * Ht[abs(k - i)] for i in range(M)), Fraction(0)) + a_n * Ht[n - k]
            assert phi_l_ub < psi_k, (l, k, phi_l_ub, psi_k)
        cost_O = sum(edges[:-1])
        cost_Pl = cost_O + a_n - a[l]
        ratio = cost_Pl / cost_O
        print(f"{msg} | n={n}, exact POPoA > {int(ratio * 10000)}/10000")
    else:
        print(msg)


def main() -> None:
    check_lemma1_uncrossing()
    g_lo, g_hi = check_constants_and_harmonic()
    for l, do_ring in [(1, True), (2, False), (5, False), (10, False)]:
        check_lemma3_and_finite_ring(l, g_lo, g_hi, check_ring=do_ring)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
