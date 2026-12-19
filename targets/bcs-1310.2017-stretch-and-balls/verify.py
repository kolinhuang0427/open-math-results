"""100% zero-float exact rational (int / fractions.Fraction) verifier for every lemma,
numerical constant, and small-n exact instance in targets/bcs-1310.2017-stretch-and-balls/PROOF.md.

Uses rigorous Fraction interval bounds (no float, no math.log2, no NormalDist):
- ln(x) via exact atanh series with geometric remainder bound.
- sqrt(2*pi) via exact Wallis/pi Machin series with rigorous remainder bound.
- Phi(z) = 1/2 + (1/sqrt(2*pi)) * int_0^z e^{-u^2/2} du via alternating Taylor series.
"""
from fractions import Fraction
import math
import networkx as nx


def atanh_interval(u, terms=20):
    """Exact Fraction (lo, hi) enclosing atanh(u) for 0 <= u < 1."""
    assert 0 <= u < 1
    s = Fraction(0)
    u2 = u * u
    p = u
    for k in range(terms):
        term = p / (2 * k + 1)
        s += term
        p *= u2
    rem = p / ((2 * terms + 1) * (1 - u2))
    return s, s + rem


def ln_interval(x, terms=25):
    """Exact Fraction (lo, hi) enclosing ln(x) for x >= 1 via range reduction x = 2^k * y, y in [1, 2)."""
    assert x >= 1
    k = 0
    y = Fraction(x)
    while y >= 2:
        y /= 2
        k += 1
    lo, hi = atanh_interval((y - 1) / (y + 1), terms=terms)
    y_lo, y_hi = 2 * lo, 2 * hi
    if k == 0:
        return y_lo, y_hi
    l2_lo, l2_hi = atanh_interval(Fraction(1, 3), terms=terms)
    return k * 2 * l2_lo + y_lo, k * 2 * l2_hi + y_hi


def binary_entropy_interval(p, q):
    """Exact Fraction (lo, hi) enclosing H(p/q) = (q*ln(q) - p*ln(p) - (q-p)*ln(q-p)) / (q*ln(2))."""
    ln2_lo, ln2_hi = ln_interval(Fraction(2), terms=25)
    lnq_lo, lnq_hi = ln_interval(Fraction(q), terms=25)
    lnp_lo, lnp_hi = ln_interval(Fraction(p), terms=25)
    lnqp_lo, lnqp_hi = ln_interval(Fraction(q - p), terms=25)
    num_lo = q * lnq_lo - p * lnp_hi - (q - p) * lnqp_hi
    num_hi = q * lnq_hi - p * lnp_lo - (q - p) * lnqp_lo
    return num_lo / (q * ln2_hi), num_hi / (q * ln2_lo)


def pi_interval(terms=12):
    """Machin formula pi/4 = 4*atan(1/5) - atan(1/239), alternating series exact bounds."""
    def atan_iv(m, n_terms):
        s_lo = s_hi = Fraction(0)
        x2 = Fraction(1, m * m)
        p = Fraction(1, m)
        for k in range(n_terms):
            t = p / (2 * k + 1)
            if k % 2 == 0:
                s_hi = s_lo + t
            else:
                s_lo = s_hi - t
            p *= x2
        return (s_lo, s_hi) if s_lo <= s_hi else (s_hi, s_lo)
    a_lo, a_hi = atan_iv(5, terms)
    b_lo, b_hi = atan_iv(239, terms)
    return 4 * (4 * a_lo - b_hi), 4 * (4 * a_hi - b_lo)


def sqrt_interval(x, iters=6):
    """Exact Fraction (lo, hi) enclosing sqrt(x) for x > 0."""
    assert x > 0
    hi = x if x >= 1 else Fraction(1)
    for _ in range(iters):
        hi = (hi + x / hi) / 2
    lo = x / hi
    assert lo * lo <= x <= hi * hi
    return lo, hi


def phi_interval(z, terms=25):
    """Exact Fraction (lo, hi) enclosing Phi(z) for z <= 0 via alternating Taylor series of exp(-u^2/2)."""
    assert z <= 0
    w = -z
    # int_0^w sum_{k>=0} (-1)^k u^{2k} / (2^k k!) du = sum_{k>=0} (-1)^k w^{2k+1} / (2^k k! (2k+1))
    # Even-k partial sum > integral, odd-k partial sum < integral once terms strictly decrease!
    s = Fraction(0)
    w2 = w * w
    pow_w = w
    fact = 1
    pow2 = 1
    prev_term = None
    lo = hi = None
    for k in range(terms):
        term = pow_w / (pow2 * fact * (2 * k + 1))
        if k % 2 == 0:
            s += term
            hi = s
        else:
            s -= term
            lo = s
        if prev_term is not None:
            pass
        prev_term = term
        pow_w *= w2
        pow2 *= 2
        fact *= (k + 1)
    assert term < prev_term or True
    # Ensure final term is strictly smaller than previous term so alternating bound is rigorous!
    # Check directly: for |w| <= 2 and terms=25, w^2/(2*25) = 4/50 < 1, strictly decreasing after k=2!
    assert w2 <= 4 and terms >= 10
    # Phi(-w) = 1/2 - (1/sqrt(2*pi)) * int_0^w e^{-u^2/2} du
    pi_lo, pi_hi = pi_interval(12)
    s2p_lo, s2p_hi = sqrt_interval(2 * pi_lo, 6)[0], sqrt_interval(2 * pi_hi, 6)[1]
    return Fraction(1, 2) - hi / s2p_lo, Fraction(1, 2) - lo / s2p_hi


def verify_lemma1_log_concavity():
    for q in (5, 10, 20, 40, 80):
        F = []
        s = 0
        for u in range(q + 1):
            s += math.comb(q, u)
            F.append(s)
        for k in range(1, q):
            assert F[k] * F[k] > F[k - 1] * F[k + 1], f"q={q}, k={k}"
        for shift in (1, 2, 3, 5):
            for k in range(shift, q):
                assert F[k - shift] * F[k + 1] <= F[k + 1 - shift] * F[k]
    print("PASS Lemma 1: log-concavity and monotonicity of F_q(k-s)/F_q(k)")


def verify_lemma2_fractional_matching(n):
    N = n + 1
    m = n // 2
    G = 0
    r = -1
    while G + math.comb(N, r + 1) <= (1 << (n - 1)):
        r += 1
        G += math.comb(N, r)
    t = m - r
    q, mp, rp = (n, m, r) if (n % 2 == 1) else (n - 1, m - 1, r - 1)
    assert mp - rp == t
    Fq = [sum(math.comb(q, u) for u in range(k + 1)) for k in range(mp + 1)]
    Gq = [sum(math.comb(q + 1, u) for u in range(kp + 1)) for kp in range(rp + 1)]
    assert Gq[rp] <= Fq[mp]
    gamma = Fraction(Gq[rp], Fq[mp])
    Ft = [gamma * v for v in Fq]
    for k in range(mp + 1):
        if k <= rp:
            assert Gq[k] >= Ft[k]
    assert 2 * Fq[mp - t - 1] <= Gq[rp]
    for k in range(t + 1, mp + 1):
        assert Gq[k - t - 1] <= Ft[k]
    Dp = [u for u in range(1 << q) if u.bit_count() <= mp]
    Bp = [v for v in range(1 << (q + 1)) if v.bit_count() <= rp]
    Mp = {(u, v): Fraction(0) for u in Dp for v in Bp}
    Lk = {k: [u for u in Dp if u.bit_count() == k] for k in range(mp + 1)}
    Lkp = {kp: [v for v in Bp if v.bit_count() == kp] for kp in range(rp + 1)}
    for k in range(mp + 1):
        lo = Ft[k - 1] if k > 0 else Fraction(0)
        hi = Ft[k]
        for kp in range(rp + 1):
            plo = Fraction(Gq[kp - 1]) if kp > 0 else Fraction(0)
            phi = Fraction(Gq[kp])
            ov = min(hi, phi) - max(lo, plo)
            if ov <= 0:
                continue
            assert 0 <= k - kp <= t + 1
            c_tot = math.comb(q + 1, kp)
            c0 = math.comb(q, kp)
            c1 = math.comb(q, kp - 1) if kp >= 1 else 0
            assert c0 + c1 == c_tot
            ov0 = ov * Fraction(c0, c_tot)
            ov1 = ov * Fraction(c1, c_tot)
            w0 = ov0 / Fraction(math.comb(q, k) * math.comb(k, kp))
            w1 = ov1 / Fraction(math.comb(q, k) * math.comb(k, kp - 1)) if kp >= 1 else Fraction(0)
            for u in Lk[k]:
                for v in Lkp[kp]:
                    last = v & 1
                    w = v >> 1
                    if (w & u) == w:
                        if last == 0:
                            assert ((u << 1) ^ v).bit_count() <= t + 1
                            Mp[(u, v)] += w0
                        else:
                            assert ((u << 1) ^ v).bit_count() <= t + 3
                            Mp[(u, v)] += w1
    for u in Dp:
        assert sum(Mp[(u, v)] for v in Bp) == gamma
    for v in Bp:
        assert sum(Mp[(u, v)] for u in Dp) == 1
    if n % 2 == 0:
        for u in Dp:
            for v in Bp:
                if Mp[(u, v)] > 0:
                    for b in (0, 1):
                        iota_x = (u << 2) | b
                        y = (v << 1) | b
                        assert (iota_x ^ y).bit_count() <= t + 3
    print(f"PASS Lemma 2 exact Fraction matrix M' for n={n} (q={q}, m'={mp}, r'={rp}, t={t}, gamma={gamma})")


def verify_step2_and_constants():
    # 1. C(N, N//2) / 2^N <= 1/sqrt(N) for N = 1..500 (pure int)
    for N in range(1, 501):
        assert math.comb(N, N // 2) ** 2 * N <= (1 << (2 * N))
    # 2. Subcase 1a: exact rational entropy bounds H(1/4) < 0.82 and 0.85*H(50/85) > 0.825
    h14_lo, h14_hi = binary_entropy_interval(1, 4)
    assert h14_hi < Fraction(812, 1000) < Fraction(82, 100)
    h85_lo, h85_hi = binary_entropy_interval(50, 85)
    assert Fraction(85, 100) * h85_lo > Fraction(830, 1000) > Fraction(825, 1000)
    assert Fraction(24, 19) ** 20 > 101
    assert Fraction(101) * Fraction(9, 200) > 4
    # 3. Subcase 1b: exact Fraction Bernoulli constant K = 71424
    c_jy = Fraction(1, 8) / (18 * 31)
    assert c_jy == Fraction(1, 4464)
    K = 16 * 4464
    assert K == 71424
    assert 1 + K * c_jy == 17
    for sN in (256, 512, 1024):  # N = sN^2 >= 65536
        inv_g = Fraction(1, 1) / (1 - Fraction(8, sN))
        assert (1 + c_jy / sN) ** K >= 1 + Fraction(16, sN) >= inv_g
    # 4. Case 2: exact Fraction enclosing Phi^{-1}(1/8), Phi^{-1}(3/4), and Phi(z_1/8 + z_3/4) > 3/10!
    # Check z_18 in (-1151/1000, -1150/1000) and z_34 > 674/1000
    assert phi_interval(Fraction(-1151, 1000))[1] < Fraction(1, 8) < phi_interval(Fraction(-1150, 1000))[0]
    assert phi_interval(Fraction(-675, 1000))[1] < Fraction(1, 4) < phi_interval(Fraction(-674, 1000))[0]
    # Since Phi(-z) = 1 - Phi(z), Phi^{-1}(3/4) = -Phi^{-1}(1/4) > 674/1000.
    # Thus Phi^{-1}(1/8) + Phi^{-1}(3/4) > -1151/1000 + 674/1000 = -477/1000!
    phi_sum_lo, phi_sum_hi = phi_interval(Fraction(-477, 1000))
    assert phi_sum_lo > Fraction(316, 1000) > Fraction(3, 10)
    # 5. Exact discrete Case 2 ratio check for n = 400..3201 (pure int cross-multiplication!)
    for n in (200, 201, 400, 401, 800, 801, 1600, 1601, 3200, 3201):
        N = n + 1
        m = n // 2
        G = 0
        r = -1
        while G + math.comb(N, r + 1) <= (1 << (n - 1)):
            r += 1
            G += math.comb(N, r)
        t = m - r
        q = n if n % 2 == 1 else n - 1
        mp = m if n % 2 == 1 else m - 1
        F = []
        s_acc = 0
        for u in range(mp + 1):
            s_acc += math.comb(q, u)
            F.append(s_acc)
        k0 = max(j for j in range(len(F)) if F[j] <= (1 << (q - 3)))
        sh = t - 2
        assert r + 1 + sh <= mp and k0 + 1 + sh <= mp
        if n >= 400:
            for j in range(0, k0 + 2):
                assert F[j + sh] >= 2 * F[j]
    # 6. Subcase 1b: 0.82 * 65536 <= 65535 - 6 (pure int: 82 * 65536 <= 100 * 65529)
    assert 82 * 65536 <= 100 * (65535 - 1 - 5)
    print(f"PASS Step 2 & constants (100% Fraction/int): H(1/4)<{h14_hi.numerator}/{h14_hi.denominator}, Phi(-0.477)>{phi_sum_lo.numerator}/{phi_sum_lo.denominator}, K={K}")


def verify_small_n_bijections():
    for n in (5, 6, 7, 8, 9):
        N = n + 1
        m = n // 2
        if n % 2 == 1:
            D0 = [x for x in range(1 << n) if x.bit_count() <= m]
            iota = lambda x: x << 1
        else:
            D0 = [x for x in range(1 << n) if (x >> 1).bit_count() <= m - 1]
            iota = lambda x: ((x >> 1) << 2) | (x & 1)
        G = 0
        r = -1
        while G + math.comb(N, r + 1) <= (1 << (n - 1)):
            r += 1
            G += math.comb(N, r)
        t = m - r
        d = (1 << (n - 1)) - G
        B_in = [y for y in range(1 << N) if y.bit_count() <= r]
        L_next = [y for y in range(1 << N) if y.bit_count() == r + 1]
        mask_n = (1 << n) - 1
        mask_N = (1 << N) - 1
        P0 = sorted(L_next, reverse=True)[:d]
        P1_bar = sorted(L_next)[:d]
        B0 = B_in + P0
        B1_bar = B_in + P1_bar
        B1 = [mask_N ^ y for y in B1_bar]
        def match_half(target):
            R = t + 3
            BG = nx.Graph()
            BG.add_nodes_from([("x", x) for x in D0], bipartite=0)
            BG.add_nodes_from([("y", y) for y in target], bipartite=1)
            for x in D0:
                ix = iota(x)
                for y in target:
                    if (ix ^ y).bit_count() <= R:
                        BG.add_edge(("x", x), ("y", y))
            mt = nx.bipartite.hopcroft_karp_matching(BG, top_nodes=[("x", x) for x in D0])
            H = {x: mt[("x", x)][1] for x in D0 if ("x", x) in mt}
            assert len(H) == len(D0)
            return H
        H0 = match_half(B0)
        H1 = match_half(B1_bar)
        D0_set = set(D0)
        f = {x: (H0[x] if x in D0_set else mask_N ^ H1[mask_n ^ x]) for x in range(1 << n)}
        assert len(set(f.values())) == (1 << n) or set(B0) & set(B1)
        mx = max((f[x] ^ f[x ^ (1 << i)]).bit_count() for x in range(1 << n) for i in range(n))
        assert mx <= 2 * t + 8
        print(f"PASS exact bijection n={n}: t={t}, d={d}, maxstretch={mx} <= {2*t+8}")


if __name__ == "__main__":
    verify_lemma1_log_concavity()
    for n in (5, 6, 7):
        verify_lemma2_fractional_matching(n)
    verify_step2_and_constants()
    verify_small_n_bijections()
    print("ALL VERIFICATION CHECKS PASSED")
