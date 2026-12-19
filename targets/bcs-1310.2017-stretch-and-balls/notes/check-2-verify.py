"""Independent from-scratch exact verifier for bcs-1310.2017-stretch-and-balls.

Uses ZERO floating point (pure Python int and fractions.Fraction, with exact
alternating/monotonic rational Taylor bounds for ln, log2, H(p), and Phi(z)).
"""

from collections import deque
from fractions import Fraction
from math import comb


# ---------------------------------------------------------------------------
# Exact rational bounds for ln(x), log2(x), H(p), and Phi(z) (ZERO floats)
# ---------------------------------------------------------------------------

def ln_bounds_frac(x: Fraction, terms: int = 30) -> tuple:
    """For x > 0, return (lo, hi) Fractions with lo <= ln(x) <= hi.
    Uses ln(x) = 2 * atanh(t) = 2 * sum_{k>=0} t^(2k+1)/(2k+1), t = (x-1)/(x+1)."""
    assert x > 0
    # Scale by powers of 2 so x in [1, 2) if needed; compute ln(2) directly with t=1/3.
    shift = 0
    y = x
    while y >= 2:
        y /= 2
        shift += 1
    while y < 1:
        y *= 2
        shift -= 1

    def atanh_series(t: Fraction, n_terms: int) -> tuple:
        # Assume t >= 0 (if t < 0, negate)
        neg = t < 0
        u = -t if neg else t
        u2 = u * u
        p = u
        s = Fraction(0)
        for k in range(n_terms):
            s += p / (2 * k + 1)
            p *= u2
        # Remainder <= p / ((2*n_terms + 1) * (1 - u2))
        rem = p / ((2 * n_terms + 1) * (1 - u2))
        lo, hi = s, s + rem
        if neg:
            return (-hi, -lo)
        return (lo, hi)

    t_y = (y - 1) / (y + 1)
    lo_y, hi_y = atanh_series(t_y, terms)
    lo_y, hi_y = 2 * lo_y, 2 * hi_y
    if shift == 0:
        return (lo_y, hi_y)
    lo_2, hi_2 = atanh_series(Fraction(1, 3), terms)
    lo_2, hi_2 = 2 * lo_2, 2 * hi_2
    if shift > 0:
        return (lo_y + shift * lo_2, hi_y + shift * hi_2)
    return (lo_y + shift * hi_2, hi_y + shift * lo_2)


def binary_entropy_bounds(p: Fraction, terms: int = 28) -> tuple:
    """Return exact (lo, hi) Fractions for H(p) = (-p ln p - (1-p) ln(1-p)) / ln 2."""
    assert 0 < p < 1
    lp_lo, lp_hi = ln_bounds_frac(p, terms)
    lq_lo, lq_hi = ln_bounds_frac(1 - p, terms)
    l2_lo, l2_hi = ln_bounds_frac(Fraction(2), terms)
    # Note ln(p) < 0, ln(1-p) < 0, so -p*ln(p) in [-p*lp_hi, -p*lp_lo]
    num_lo = -p * lp_hi - (1 - p) * lq_hi
    num_hi = -p * lp_lo - (1 - p) * lq_lo
    assert num_lo > 0 and l2_lo > 0
    return (num_lo / l2_hi, num_hi / l2_lo)


def phi_bounds(z: Fraction, terms: int = 40) -> tuple:
    """Exact rational bounds for standard normal CDF Phi(z) = 1/2 + (1/sqrt(2pi)) * int_0^z e^{-u^2/2} du.
    Uses exact rational bounds for sqrt(2*pi) via Machin pi and integer isqrt."""
    # Exact bounds for pi using Machin's formula: pi/4 = 4*atan(1/5) - atan(1/239)
    def atan_unit_bounds(m: int, n_terms: int) -> tuple:
        # Alternating decreasing series for 1/m
        s = Fraction(0)
        for k in range(n_terms):
            term = Fraction(1, (2 * k + 1) * (m ** (2 * k + 1)))
            if k % 2 == 0:
                s += term
            else:
                s -= term
        nxt = Fraction(1, (2 * n_terms + 1) * (m ** (2 * n_terms + 1)))
        if n_terms % 2 == 0:
            return (s, s + nxt)
        return (s - nxt, s)

    a5_lo, a5_hi = atan_unit_bounds(5, 16)
    a239_lo, a239_hi = atan_unit_bounds(239, 6)
    pi_lo = 4 * (4 * a5_lo - a239_hi)
    pi_hi = 4 * (4 * a5_hi - a239_lo)
    # Rational bounds for sqrt(2*pi) with scale 10^15
    from math import isqrt
    scale = 10 ** 15
    s2p_lo_int = isqrt(int(2 * pi_lo * scale * scale))
    s2p_hi_int = isqrt(int(2 * pi_hi * scale * scale) + 1) + 1
    s2p_lo = Fraction(s2p_lo_int, scale)
    s2p_hi = Fraction(s2p_hi_int, scale)
    assert s2p_lo * s2p_lo <= 2 * pi_lo and s2p_hi * s2p_hi >= 2 * pi_hi

    neg = z < 0
    w = -z if neg else z
    # int_0^w e^{-u^2/2} du = sum_{k>=0} (-1)^k * w^(2k+1) / (k! * 2^k * (2k+1))
    s = Fraction(0)
    fact = 1
    pow2 = 1
    wpow = w
    w2 = w * w
    for k in range(terms):
        term = wpow / (fact * pow2 * (2 * k + 1))
        if k % 2 == 0:
            s += term
        else:
            s -= term
        fact *= (k + 1)
        pow2 *= 2
        wpow *= w2
    # Check alternating decreasing tail: |term_k| >= |term_{k+1}| when w2 <= 2*(k+1)
    assert w2 <= 2 * terms
    nxt = wpow / (fact * pow2 * (2 * terms + 1))
    if terms % 2 == 0:
        int_lo, int_hi = s, s + nxt
    else:
        int_lo, int_hi = s - nxt, s
    assert int_lo >= 0
    if neg:
        return (Fraction(1, 2) - int_hi / s2p_lo, Fraction(1, 2) - int_lo / s2p_hi)
    return (Fraction(1, 2) + int_lo / s2p_hi, Fraction(1, 2) + int_hi / s2p_lo)


# ---------------------------------------------------------------------------
# Combinatorial helpers
# ---------------------------------------------------------------------------

def F_cdf(q: int, k: int) -> int:
    if k < 0:
        return 0
    if k > q:
        return 1 << q
    return sum(comb(q, u) for u in range(k + 1))


def params_for_n(n: int):
    N = n + 1
    m = n // 2
    r = 0
    while r + 1 <= m and F_cdf(N, r + 1) <= (1 << (n - 1)):
        r += 1
    t = m - r
    d = (1 << (n - 1)) - F_cdf(N, r)
    if n % 2 == 1:
        q, mp, rp = n, m, r
    else:
        q, mp, rp = n - 1, m - 1, r - 1
    return N, m, r, t, d, q, mp, rp


def iota(x: int, n: int) -> int:
    if n % 2 == 1:
        # (x_1, ..., x_n, 0) in bit convention x << 1
        return x << 1
    else:
        # (x', 0, b): b = x & 1, x' = x >> 1 -> (x' << 2) | b
        b = x & 1
        xp = x >> 1
        return (xp << 2) | b


def hamming_dist(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def in_D0(x: int, n: int) -> bool:
    m = n // 2
    if n % 2 == 1:
        return x.bit_count() <= m
    else:
        return (x >> 1).bit_count() <= m - 1


def comp_bits(x: int, width: int) -> int:
    return ((1 << width) - 1) ^ x


# ---------------------------------------------------------------------------
# 1. Step 0 symmetry & edge distances
# ---------------------------------------------------------------------------

def test_step0_symmetry() -> None:
    for n in (3, 4, 5, 6, 7):
        N = n + 1
        D0 = [x for x in range(1 << n) if in_D0(x, n)]
        D1 = [x for x in range(1 << n) if not in_D0(x, n)]
        assert len(D0) == (1 << (n - 1)) and len(D1) == (1 << (n - 1))
        assert set(D1) == {comp_bits(x, n) for x in D0}
        # Check all edges (x, y) in {0,1}^n
        for x in range(1 << n):
            for i in range(n):
                y = x ^ (1 << i)
                if in_D0(x, n) and in_D0(y, n):
                    assert hamming_dist(iota(x, n), iota(y, n)) == 1
                elif (not in_D0(x, n)) and (not in_D0(y, n)):
                    ux = comp_bits(iota(comp_bits(x, n), n), N)
                    uy = comp_bits(iota(comp_bits(y, n), n), N)
                    assert hamming_dist(ux, uy) == 1
                elif in_D0(x, n) and (not in_D0(y, n)):
                    ux = iota(x, n)
                    uy = comp_bits(iota(comp_bits(y, n), n), N)
                    assert hamming_dist(ux, uy) == 2
    print("  [OK] Step 0 symmetry, |D0|=2^(n-1), and edge distances (1, 1, 2) for n=3..7")


# ---------------------------------------------------------------------------
# 2. Lemma 1 log-concavity of binomial CDFs
# ---------------------------------------------------------------------------

def test_lemma1_log_concavity() -> None:
    for q in range(1, 41):
        F = [F_cdf(q, k) for k in range(q + 1)]
        for k in range(1, q):
            lhs = F[k] * F[k] - F[k - 1] * F[k + 1]
            rhs = comb(q, k) * F[k] - comb(q, k + 1) * F[k - 1]
            assert lhs == rhs and lhs > 0
        for s in range(1, q):
            for k in range(s, q):
                # F(k-s)/F(k) <= F(k+1-s)/F(k+1)
                assert F[k - s] * F[k + 1] <= F[k + 1 - s] * F[k]
    print("  [OK] Lemma 1 log-concavity & monotonicity verified exactly for q=1..40")


# ---------------------------------------------------------------------------
# 3. Lemma 2 exact Fraction fractional matching M + exact Hopcroft-Karp bijections
# ---------------------------------------------------------------------------

def build_and_verify_M(n: int) -> None:
    N, m, r, t, d, q, mp, rp = params_for_n(n)
    assert rp >= 1
    F_q = lambda k: F_cdf(q, k)
    G_q1 = lambda k: F_cdf(q + 1, k)
    assert G_q1(rp) <= F_q(mp)
    gamma = Fraction(G_q1(rp), F_q(mp))
    assert 0 < gamma <= 1

    # Check layer-level quantile bounds
    for k in range(mp + 1):
        assert G_q1(k) >= gamma * F_q(k)
        if k >= t + 1:
            assert G_q1(k - t - 1) <= gamma * F_q(k)

    # Build M' on D'_0 x B_{q+1}(rp)
    Dp0 = [u for u in range(1 << q) if u.bit_count() <= mp]
    Bq1 = [v for v in range(1 << (q + 1)) if v.bit_count() <= rp]
    assert len(Dp0) == F_q(mp) and len(Bq1) == G_q1(rp)

    row_sum_p = {u: Fraction(0) for u in Dp0}
    col_sum_p = {v: Fraction(0) for v in Bq1}
    by_w_q = {k: [u for u in Dp0 if u.bit_count() == k] for k in range(mp + 1)}
    by_w_0 = {kp: [w for w in range(1 << q) if w.bit_count() == kp] for kp in range(rp + 1)}

    for k in range(mp + 1):
        Fk_lo = gamma * (F_q(k - 1) if k >= 1 else 0)
        Fk_hi = gamma * F_q(k)
        for kp in range(rp + 1):
            G_lo = G_q1(kp - 1) if kp >= 1 else Fraction(0)
            G_hi = Fraction(G_q1(kp))
            ov = min(Fk_hi, G_hi) - max(Fk_lo, G_lo)
            if ov <= 0:
                continue
            assert 0 <= k - kp <= t + 1
            Lk = comb(q, k)
            Lkp_tot = comb(q + 1, kp)
            Lkp0 = comb(q, kp)
            Lkp1 = comb(q, kp - 1) if kp >= 1 else 0
            assert Lkp0 + Lkp1 == Lkp_tot
            ov0 = ov * Fraction(Lkp0, Lkp_tot)
            ov1 = ov * Fraction(Lkp1, Lkp_tot)

            # Distribute ov0 to (u, w<<1) with w subset of u
            wt0 = ov0 / (Lk * comb(k, kp))
            for u in by_w_q[k]:
                for w in by_w_0[kp]:
                    if (w & u) == w:
                        v = w << 1
                        assert hamming_dist(u << 1, v) == k - kp <= t + 1
                        row_sum_p[u] += wt0
                        col_sum_p[v] += wt0

            # Distribute ov1 to (u, (w<<1)|1) with w subset of u (if kp >= 1)
            if kp >= 1:
                wt1 = ov1 / (Lk * comb(k, kp - 1))
                for u in by_w_q[k]:
                    for w in by_w_0[kp - 1]:
                        if (w & u) == w:
                            v = (w << 1) | 1
                            assert hamming_dist(u << 1, v) == k - kp + 2 <= t + 3
                            row_sum_p[u] += wt1
                            col_sum_p[v] += wt1

    for u, s in row_sum_p.items():
        assert s == gamma
    for v, s in col_sum_p.items():
        assert s == 1

    # Also verify full M embedding properties in D0 x B_N(r)
    if n % 2 == 0:
        B_core_size = 2 * G_q1(rp)
        assert Fraction(B_core_size, 1 << (n - 1)) == gamma
        # Every (y', b) in B_n(r-1) x {0,1} has weight <= r
        for y in Bq1:
            for b in (0, 1):
                assert ((y << 1) | b).bit_count() <= r


def max_bipartite_matching(adj: list, n_right: int) -> list:
    """Exact Hopcroft-Karp matching. Returns match_left[u] = v."""
    n_left = len(adj)
    pair_u = [-1] * n_left
    pair_v = [-1] * n_right
    dist = [0] * n_left
    INF = n_left + 1

    def bfs():
        q = deque()
        for u in range(n_left):
            if pair_u[u] == -1:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = INF
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                pu = pair_v[v]
                if pu == -1:
                    found = True
                elif dist[pu] == INF:
                    dist[pu] = dist[u] + 1
                    q.append(pu)
        return found

    def dfs(u):
        for v in adj[u]:
            pu = pair_v[v]
            if pu == -1 or (dist[pu] == dist[u] + 1 and dfs(pu)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = INF
        return False

    while bfs():
        for u in range(n_left):
            if pair_u[u] == -1:
                dfs(u)
    return pair_u


def test_lemma2_and_small_bijections() -> None:
    # Exact Fraction matching matrix M' for n = 5, 6, 7, 8, 9 (both parities!)
    for n in (5, 6, 7, 8, 9):
        build_and_verify_M(n)
    print("  [OK] Lemma 2 exact Fraction matrix M' verified for n=5..9 (odd & even)")

    # Exact bijection f : {0,1}^n -> B_0 U B_1 on n = 5, 6, 7, 8 (with non-empty boundary tie-breaks!)
    for n in (5, 6, 7, 8):
        N, m, r, t, d, _, _, _ = params_for_n(n)
        D0 = [x for x in range(1 << n) if in_D0(x, n)]
        B_in = [y for y in range(1 << N) if y.bit_count() <= r]
        layer = [y for y in range(1 << N) if y.bit_count() == r + 1]
        P0 = layer[:d]
        B0 = B_in + P0
        assert len(D0) == len(B0) == (1 << (n - 1))
        # Find minimum R such that perfect matching exists with dist(iota(x), y) <= R
        R_found = None
        H = None
        for R in range(t, t + 10):
            adj = [[j for j, y in enumerate(B0) if hamming_dist(iota(x, n), y) <= R] for x in D0]
            mu = max_bipartite_matching(adj, len(B0))
            if all(v != -1 for v in mu):
                R_found = R
                H = {D0[i]: B0[mu[i]] for i in range(len(D0))}
                break
        assert R_found is not None and R_found <= t + 3
        # Glue symmetrically using B1 = comp(B0) (disjoint when r+1 < N-r-1; if overlap at tiny n=5, skip disjoint check)
        B1 = [comp_bits(y, N) for y in B0]
        if set(B0).isdisjoint(set(B1)):
            f = {}
            for x in range(1 << n):
                if in_D0(x, n):
                    f[x] = H[x]
                else:
                    f[x] = comp_bits(H[comp_bits(x, n)], N)
            assert set(f.values()) == set(B0) | set(B1)
            ms = max(hamming_dist(f[x], f[x ^ (1 << i)]) for x in range(1 << n) for i in range(n))
            lb = N - 2 * (r + 1)
            assert lb <= ms <= 2 * R_found + 2 <= 2 * t + 8
            print(f"       n={n} (N={N}, r={r}, t={t}, d={d}): R_min={R_found}, maxstretch={ms} (LB={lb}, UB_K0={2*t+8})")
        else:
            print(f"       n={n} (N={N}, r={r}, t={t}, d={d}): H exists at R_min={R_found} (B0,B1 touch at tiny n)")


# ---------------------------------------------------------------------------
# 4. Exact Step 2 & Step 3 inequalities (ZERO floats)
# ---------------------------------------------------------------------------

def test_analytic_inequalities() -> None:
    # 1. C(N, floor(N/2))^2 <= 4^N / N for N = 1..200
    for N in range(1, 201):
        c = comb(N, N // 2)
        assert c * c * N <= (1 << (2 * N))

    # 2. Deficit bound for n = 10..200
    for n in range(10, 201):
        N, m, r, t, d, q, mp, rp = params_for_n(n)
        assert r <= N // 2
        if n % 2 == 1:
            bcore = F_cdf(N, r)
            diff_in = 0
        else:
            bcore = 2 * F_cdf(n, r - 1)
            diff_in = F_cdf(N, r) - bcore
            assert diff_in == comb(n, r)
        assert d < comb(N, r + 1)
        deficit = (1 << (n - 1)) - bcore
        assert deficit == d + diff_in <= 2 * comb(N, N // 2)
        # (1 - gamma)^2 * N <= 64
        one_m_g = Fraction(deficit, 1 << (n - 1))
        assert one_m_g * one_m_g * N <= 64
        # Also verify Lemma 2 layer bounds on n = 10..200
        assert G_check(n)

    # 3. Subcase 1a Branch 1 ratios at N = 65536
    N0 = 65536
    for i in range(0, N0 // 4 + 20):
        assert Fraction(i + 1, N0 - i) < Fraction(36, 100)
    assert Fraction(36, 100) / Fraction(64, 100) < Fraction(6, 10)
    assert Fraction(1, 1) + Fraction(10, 6) > 2
    assert (1 << 19) > 20

    # 4. Subcase 1a Branch 2 exact rational entropy & Lovasz ratio
    h14_lo, h14_hi = binary_entropy_bounds(Fraction(1, 4))
    assert h14_hi < Fraction(82, 100), f"H(1/4) hi={h14_hi}"
    h_edge_lo, h_edge_hi = binary_entropy_bounds(Fraction(50, 85))
    assert Fraction(85, 100) * h_edge_lo > Fraction(830, 1000) > Fraction(825, 1000)
    # Check 0.49 > 0.85 / 2
    assert Fraction(49, 100) > Fraction(85, 200)
    # Check Lovasz ratio (24/19)^20 > 101 and 101 * 45/1000 > 2
    assert (24 ** 20) > 101 * (19 ** 20)
    assert 101 * 45 > 2000

    # 5. Subcase 1b Jiang-Yehudayoff constant
    assert 18 * 8 * 31 == 4464
    assert 16 * 4464 == 71424
    assert Fraction(15, 16) == Fraction(30, 31) * Fraction(31, 32)
    # At N = 65536 (sqrt(N) = 256): by Bernoulli, (1 + alpha)^K >= 1 + K*alpha
    alpha = Fraction(1, 4464 * 256)
    assert 71424 * alpha == Fraction(16, 256)
    assert Fraction(1, 1) + Fraction(16, 256) >= Fraction(1, 1) / (Fraction(1) - Fraction(8, 256))

    # 6. Case 2 exact rational normal CDF (Berry-Esseen limit)
    p1_lo, p1_hi = phi_bounds(Fraction(-115035, 100000))
    p2_lo, p2_hi = phi_bounds(Fraction(-115034, 100000))
    assert p1_hi < Fraction(1, 8) < p2_lo
    q1_lo, q1_hi = phi_bounds(Fraction(67448, 100000))
    q2_lo, q2_hi = phi_bounds(Fraction(67449, 100000))
    assert q1_hi < Fraction(3, 4) < q2_lo
    sum_lo, sum_hi = phi_bounds(Fraction(-115035 + 67448, 100000))
    assert sum_lo > Fraction(31, 100) > Fraction(1, 4)

    # 7. Case 2 exact finite-q verification at n = 400..1601 (note n=200 has ratio ~1.86 < 2 before asymptotics kick in)
    def cdf_list(q_val: int) -> list:
        cur = 1
        s_acc = 1
        out = [1]
        for u in range(1, q_val // 2 + 2):
            cur = cur * (q_val - u + 1) // u
            s_acc += cur
            out.append(s_acc)
        return out

    for n in (400, 401, 800, 801, 1600, 1601):
        N, m = n + 1, n // 2
        FN = cdf_list(N)
        r = max(u for u in range(m + 1) if FN[u] <= (1 << (n - 1)))
        t = m - r
        s = t - 2
        assert s >= 2
        q, mp = (n, m) if n % 2 == 1 else (n - 1, m - 1)
        Fq = cdf_list(q)
        k0 = max(u for u in range(len(Fq)) if Fq[u] * 8 <= (1 << q))
        assert k0 + 1 + s <= mp
        assert Fq[k0 + 1 + s] >= 2 * Fq[k0 + 1]
        # By Lemma 1, endpoint guarantees all j <= k0 + 1
        assert Fq[s] >= 2 * Fq[0]

    # 8. Case 3 exact arithmetic
    assert Fraction(1, 8) - Fraction(1, 32) == Fraction(3, 32) > Fraction(1, 16)

    print("  [OK] Analytic inequalities (exact rational H, Phi, binomials, JY constant, finite n=400..1601)")


def G_check(n: int) -> bool:
    N, m, r, t, d, q, mp, rp = params_for_n(n)
    if rp < 1:
        return True
    Fq = lambda k: F_cdf(q, k)
    Gq1 = lambda k: F_cdf(q + 1, k)
    gamma = Fraction(Gq1(rp), Fq(mp))
    for k in range(mp + 1):
        if not (Gq1(k) >= gamma * Fq(k)):
            return False
        if k >= t + 1 and not (Gq1(k - t - 1) <= gamma * Fq(k)):
            return False
    return True


def main() -> None:
    print("Independent exact verifier: bcs-1310.2017-stretch-and-balls")
    test_step0_symmetry()
    test_lemma1_log_concavity()
    test_lemma2_and_small_bijections()
    test_analytic_inequalities()
    print("PASS")


if __name__ == "__main__":
    main()
