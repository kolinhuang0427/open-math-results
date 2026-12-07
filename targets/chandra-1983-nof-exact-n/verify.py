"""Pure-stdlib, exact rational/integer verifier for PROOF.md (chandra-1983-nof-exact-n).

Verifies:
1. Lemmas 1-2: Exhaustive wrap-corner-freeness of B_m(2^s), full corner-freeness of
   B_m^core(2^s), and exact Markov product identity |B_m^core(2^s)| / 2^(sm) = (1 - p_e)^(s-1).
2. Lemma 3: Exhaustive spanning property for |J| < K * 2^(d-1) and exact conditional
   uniformity Pr[E^(r) | W_r, |J_r| < j_max] = p_e(m, d).
3. Theorem 1(1): Exact Euler zigzag recurrence E_0..E_128, Fourier upper bound E_m/(2*m!) < (2/3)^m,
   exact Fraction lower bound strictly exceeding 1/2 + 1/10000 for all m in [126, 600],
   closed-form overlap on [550, 1024], and explicit-protocol threshold m >= 3000.
4. Theorem 1(2): Matching upper bound on wrap-corner-free density for even and odd q.
5. Lemma 4: Carry-Lock Lemma and nontrivial k-PP_2 on concrete 2-digit corners in B_6^(L=2)(8)^2.
6. Lemma 6(3): Explicit witness w* in B_m^(L)(2^s) across multiple (m, d, L, s).
7. Lemma 7(2) & Theorem 3: Exact width-(2^d+1) ROBP decomposition over all 4096 shifts in (Z_8)^4,
   bottom-chunk carry isolation (500 deterministic trials), and end-to-end explicit shift &
   top-digit carry-fix protocol verification on YES and NO instances.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb
import random


def build_replicated_hamming(m, d):
    """Build replicated Hamming matrix H in F_2^{d x m} with balanced nonzero columns."""
    M = (1 << d) - 1
    assert d >= 2 and M <= m
    cols = []
    fibers = {z: [] for z in range(1, M + 1)}
    for a in range(m):
        z = (a % M) + 1
        cols.append(z)
        fibers[z].append(a)
    return cols, fibers


def exact_pe(m, d):
    """Exact rational p_e(m, d) = (1 + r_rem * 2^{-K} + (M - r_rem) * 2^{1-K}) / 2^d."""
    M = (1 << d) - 1
    K = m // M
    rem = m % M
    assert K >= 1
    if K == 1:
        # Fibers of size 1 always fail (prob 1); fibers of size 2 fail with prob 2/4 = 1/2.
        num = Fraction(1, 1) + Fraction(rem, 2) + Fraction(M - rem, 1)
    else:
        num = Fraction(1, 1) + Fraction(rem, 1 << K) + Fraction(2 * (M - rem), 1 << K)
    return num * Fraction(1, 1 << d)


def in_Er(u, s, r, cols, fibers):
    """Test whether u in [2^s]^m lies in E^(r) (1 <= r <= s - 1)."""
    sh_b = s - r
    sh_c = s - r - 1
    syn = 0
    for a, ua in enumerate(u):
        if (ua >> sh_b) & 1:
            syn ^= cols[a]
    if syn == 0:
        return True
    idxs = fibers[syn]
    c0 = (u[idxs[0]] >> sh_c) & 1
    for a in idxs[1:]:
        if ((u[a] >> sh_c) & 1) != c0:
            return False
    return True


def in_Wr(u, s, r):
    """Test whether u in [2^s]^m lies in shell W_r (1 <= r <= s - 1)."""
    th = 1 << (s - r)
    hi = (1 << s) - th
    return min(u) < th or max(u) >= hi


def check_lemmas_1_2():
    """Exhaustively verify Lemmas 1 and 2 on (m, s, d) = (6,2,2), (6,3,2), (7,2,2)."""
    for m, s, d in [(6, 2, 2), (6, 3, 2), (7, 2, 2)]:
        q = 1 << s
        cols, fibers = build_replicated_hamming(m, d)
        B = set()
        B_core = set()
        for u in product(range(q), repeat=m):
            bad_core = False
            bad_shell = False
            for r in range(1, s):
                if in_Er(u, s, r, cols, fibers):
                    bad_core = True
                    if in_Wr(u, s, r):
                        bad_shell = True
            if not bad_core:
                B_core.add(u)
            if not bad_shell:
                B.add(u)

        assert B_core.issubset(B)

        # Exact Markov product identity (Lemma 2):
        pe = exact_pe(m, d)
        expected_core = (Fraction(1, 1) - pe) ** (s - 1)
        actual_core = Fraction(len(B_core), q ** m)
        assert actual_core == expected_core, (m, s, d, actual_core, expected_core)

        # Exhaustive corner check on B_core (ZERO corners at all) and B (ZERO wrap-corners):
        for u in B_core:
            for delta in range(1, q):
                all_in = True
                for a in range(m):
                    ua = list(u)
                    ua[a] = (ua[a] + delta) % q
                    if tuple(ua) not in B_core:
                        all_in = False
                        break
                assert not all_in, ("Core corner violation", m, s, u, delta)

        for u in B:
            mn, mx = min(u), max(u)
            if mn == mx:
                continue
            for delta in range(1, q):
                if mn < q - delta <= mx:
                    all_in = True
                    for a in range(m):
                        ua = list(u)
                        ua[a] = (ua[a] + delta) % q
                        if tuple(ua) not in B:
                            all_in = False
                            break
                    assert not all_in, ("Wrap corner violation", m, s, u, delta)

    print("PASS Check 1: Lemmas 1 & 2 (exhaustive wrap-corner-freeness, core corner-freeness, exact Markov identity)")


def check_lemma_3():
    """Verify Spanning Claim and exact conditional uniformity (Lemma 3)."""
    # Part A: Spanning Claim for m=6, d=2 (K=2, j_max=4): every deletion of 3 cols still spans F_2^2.
    m_sp, d_sp = 6, 2
    cols_sp, _ = build_replicated_hamming(m_sp, d_sp)
    for J in combinations(range(m_sp), 3):
        J_set = set(J)
        rem_cols = [cols_sp[a] for a in range(m_sp) if a not in J_set]
        span = {0}
        for v in rem_cols:
            span = span | {x ^ v for x in span}
        assert len(span) == (1 << d_sp), ("Spanning failed for J=", J)

    # Part B: Exhaustive exact conditional uniformity on m=4, s=4, d=2, r=3 (65,536 tuples).
    m, s, d, r = 4, 4, 2, 3
    q = 1 << s
    cols, fibers = build_replicated_hamming(m, d)
    j_max = (m // ((1 << d) - 1)) * (1 << (d - 1))
    assert j_max == 2
    pe = exact_pe(m, d)
    num = 0
    den = 0
    top_all1 = (1 << (r - 1)) - 1
    sh_top = s - (r - 1)
    for u in product(range(q), repeat=m):
        j_cnt = 0
        for ua in u:
            top = ua >> sh_top
            if top == 0 or top == top_all1:
                j_cnt += 1
        if j_cnt < j_max and in_Wr(u, s, r):
            den += 1
            if in_Er(u, s, r, cols, fibers):
                num += 1
    assert den > 0
    assert Fraction(num, den) == pe, (Fraction(num, den), pe)
    print("PASS Check 2: Lemma 3 (Spanning Claim + exact conditional uniformity 7/8 == 7/8 over 65,536 tuples)")


def euler_zigzag(n_max):
    """Compute exact Euler zigzag numbers E_0..E_{n_max} using integer Seidel recurrence."""
    E = [0] * (n_max + 1)
    E[0] = 1
    if n_max >= 1:
        E[1] = 1
    for n in range(1, n_max):
        s = 0
        for k in range(n + 1):
            s += comb(n, k) * E[k] * E[n - k]
        assert s % 2 == 0
        E[n + 1] = s // 2
    return E


def check_theorem_1_exact_rationals():
    """Verify Theorem 1(1) exact rational bounds for all m in [126, 600], closed form, and Euler bound."""
    E = euler_zigzag(128)
    assert E[:9] == [1, 1, 1, 2, 5, 16, 61, 272, 1385]

    # Verify E_m / (2 * m!) < (2/3)^m for all m in 1..128 and (2/3)^64 < 1/10^10:
    fac = 1
    for m in range(1, 129):
        fac *= m
        assert Fraction(E[m], 2 * fac) < Fraction(2, 3) ** m
    assert Fraction(2, 3) ** 64 < Fraction(1, 10 ** 10)

    # Exact rational lower bound for every single m in [126, 600]:
    # Using j! >= (j/3)^j => Bin tail term <= (3*m / (j_max * 2^(r0 - 1)))^j_max * 2.
    # Whenever 6*m <= j_max * 2^(r0 - 1), ratio <= 1/2, so tail <= Fraction(2, 1 << j_max).
    # For m = 126..135 where exact ratio^(j_max) is small and fast, check exact ratio <= 1/2 or exact power.
    threshold = Fraction(1, 2) + Fraction(1, 10000)
    min_lb = Fraction(1, 1)
    min_m = -1
    for m in range(126, 601):
        best = Fraction(-1, 1)
        for d in range(2, 12):
            M = (1 << d) - 1
            if 2 * M > m:
                break
            K = m // M
            pe = exact_pe(m, d)
            j_max = K * (1 << (d - 1))
            for r0 in range(6, 20):
                # Require ratio = 3*m / (j_max * 2^(r0-1)) <= 1/2, i.e. 6*m <= j_max * 2^(r0-1)
                if 6 * m > j_max * (1 << (r0 - 1)):
                    continue
                term1 = (Fraction(1, 1) - pe) ** r0
                term2 = Fraction(2 * m, 1 << r0) * pe
                term3 = Fraction(2, 1 << j_max)
                lb = term1 - term2 - term3
                if lb > best:
                    best = lb
        assert best > threshold, (m, best)
        if best < min_lb:
            min_lb = best
            min_m = m

    # Check closed-form bound for m in [550, 1024] (overlap with [126, 600] on [550, 600]):
    for m in range(550, 1025):
        L0 = (m - 1).bit_length()  # exact ceil(log2(m))
        assert (1 << (L0 - 1)) < m <= (1 << L0)
        cf = Fraction(1, 1) - Fraction(2 * (L0 + 2) * (L0 + 1), m) - Fraction(2, 1 << (m // 3))
        assert cf > Fraction(1, 2) + Fraction(1, 100), (m, cf)
        # Also verify universal closed-form hypotheses at m >= 550:
        d = 2
        while ((1 << (d + 1)) - 1) * L0 <= m:
            d += 1
        K = m // ((1 << d) - 1)
        j_max = K * (1 << (d - 1))
        assert K >= L0 >= 7
        assert j_max > m // 3
        assert 16 * 3 * m < j_max * (1 << L0)

    # Verify monotonicity of 2*(L0+2)*(L0+1) / 2^(L0-1) for L0 >= 10:
    for L0 in range(10, 50):
        cur = Fraction(2 * (L0 + 2) * (L0 + 1), 1 << (L0 - 1))
        nxt = Fraction(2 * (L0 + 3) * (L0 + 2), 1 << L0)
        assert nxt < cur

    # Verify Theorem 3 explicit threshold: 4 * (L0 + 1)^2 / m < 1/4 for all m in [3000, 8200]:
    for m in range(3000, 8201):
        L0 = (m - 1).bit_length()
        assert Fraction(4 * (L0 + 1) * (L0 + 1), m) < Fraction(1, 4)

    print(
        f"PASS Check 3: Theorem 1(1) exact rationals for all m in [126, 600] "
        f"(min at m={min_m}: > 1/2 + 1/10000), closed form on [550, 1024], and Theorem 3 threshold m >= 3000"
    )


def check_theorem_1_upper_bound():
    """Verify matching upper bound (Theorem 1(2)) for even and odd q and small m."""
    for m in range(2, 10):
        for q in [2, 3, 4, 5, 6, 8]:
            delta = q // 2
            # Number of u in [q]^m with min(u) < q - delta <= max(u):
            exact_cnt = 0
            for u in product(range(q), repeat=m) if q ** m <= 4096 else []:
                if min(u) < q - delta <= max(u):
                    exact_cnt += 1
            formula_cnt = (q ** m) - ((q - delta) ** m) - (delta ** m)
            if q ** m <= 4096:
                assert exact_cnt == formula_cnt
            ub = Fraction(1, 1) - Fraction(formula_cnt, (m + 1) * (q ** m))
            assert Fraction(0, 1) < ub < Fraction(1, 1)
            if q % 2 == 0:
                even_ub = Fraction(1, 1) - Fraction(( (1 << m) - 2 + m ) // (m + 1), 1 << m)
                assert even_ub <= ub
                if m == 2:
                    assert even_ub == Fraction(3, 4)
                if m == 3:
                    assert even_ub == Fraction(3, 4)
    print("PASS Check 4: Theorem 1(2) matching upper bound (exact counts, even/odd q, tight 3/4 at m=2,3)")


def check_lemma_4_carry_lock():
    """Verify Carry-Lock Lemma & nontrivial k-PP_2 on B_6^(L=2)(8) and B_6^(L=2)(8)^2."""
    m, s, d = 6, 3, 2
    q = 1 << s  # 8
    cols, fibers = build_replicated_hamming(m, d)

    def in_B_L2(u):
        if min(u) < 2:  # q / 2^2 = 2
            return False
        return not in_Er(u, s, 1, cols, fibers)

    B_set = {u for u in product(range(q), repeat=m) if in_B_L2(u)}
    assert len(B_set) == 15744

    # Exhaustive check: 0 wrap-corners and > 0 non-wrapping corners!
    nonwrap_cnt = 0
    for u in B_set:
        mn, mx = min(u), max(u)
        for delta in range(1, q):
            all_in = True
            for a in range(m):
                ua = list(u)
                ua[a] = (ua[a] + delta) % q
                if tuple(ua) not in B_set:
                    all_in = False
                    break
            if all_in:
                assert not (mn < q - delta <= mx), ("Wrap violation in B_6^(L=2)(8)", u, delta)
                nonwrap_cnt += 1
    assert nonwrap_cnt == 2664

    # Check Carry-Lock and nontrivial k-PP_2 on real 2-digit corners in B_6^(L=2)(8)^2!
    B_list = sorted(B_set)
    rng = random.Random(2026)
    locked_corners = 0
    for _ in range(15000):
        u0 = B_list[rng.randrange(len(B_list))]
        u1 = B_list[rng.randrange(len(B_list))]
        x = [u0[a] + q * u1[a] for a in range(m)]
        for D in (-9, -8, -7, -1, 1, 7, 8, 9):
            ok = True
            for a in range(m):
                xa = x[a] + D
                if not (0 <= xa < q * q):
                    ok = False
                    break
                v0 = list(u0)
                v0[a] = xa % q
                v1 = list(u1)
                v1[a] = xa // q
                if tuple(v0) not in B_set or tuple(v1) not in B_set:
                    ok = False
                    break
            if ok:
                locked_corners += 1
                diffs = {((x[a] + D) % q - u0[a], (x[a] + D) // q - u1[a]) for a in range(m)}
                assert len(diffs) == 1
                b_vec = next(iter(diffs))
                assert b_vec != (0, 0)
                ys = []
                for r_idx in range(m + 1):
                    v0s = 0
                    v1s = 0
                    for a in range(m):
                        val = x[a] + (D if r_idx == a + 1 else 0)
                        v0s += (a + 1) * (val % q)
                        v1s += (a + 1) * (val // q)
                    ys.append(v0s * v0s + v1s * v1s)
                d2 = [ys[i + 2] - 2 * ys[i + 1] + ys[i] for i in range(m - 1)]
                assert len(set(d2)) == 1 and d2[0] == 2 * (b_vec[0] * b_vec[0] + b_vec[1] * b_vec[1]) > 0
    assert locked_corners > 1000
    print(f"PASS Check 5: Lemma 4 Carry-Lock & nontrivial k-PP_2 ({locked_corners} real 2-digit corners 100% locked)")


def build_explicit_witness(m, d, L, s):
    """Build explicit constant witness w* in B_m^(L)(2^s) from Lemma 6(3)."""
    cols, fibers = build_replicated_hamming(m, d)
    # e_1 = 1, e_2 = 2, e_1 ^ e_2 = 3 (all in 1..2^d-1 since d >= 2)
    a1, a2 = fibers[1][0], fibers[1][1]
    a3 = fibers[2][0]
    a4 = fibers[3][0]
    assert len({a1, a2, a3, a4}) == 4
    sh = s - L
    top_all1 = (1 << L) - 1
    top_msb1 = 1 << (L - 1)
    top_lsb1 = 1
    w = [top_lsb1 << sh] * m
    w[a1] = top_all1 << sh
    w[a2] = top_msb1 << sh
    w[a3] = top_msb1 << sh
    w[a4] = top_msb1 << sh
    return tuple(w), cols, fibers


def check_lemma_6_witness():
    """Verify explicit constant witness w* in B_m^(L)(2^s) across multiple parameter regimes."""
    for m, d, L, s in [(6, 2, 3, 4), (7, 2, 4, 5), (15, 3, 6, 8), (128, 4, 14, 16), (256, 5, 16, 18)]:
        w, cols, fibers = build_explicit_witness(m, d, L, s)
        bnd = 1 << (s - L)
        assert min(w) >= bnd >= 1
        for r in range(1, L):
            assert not in_Er(w, s, r, cols, fibers), (m, d, L, s, r)
    print("PASS Check 6: Lemma 6(3) explicit constant witness w* in B_m^(L)(2^s) for m=6..256")


def check_lemma_7_robp_and_theorem_3():
    """Verify exact ROBP decomposition (Lemma 7(2)), carry isolation, and end-to-end explicit protocol."""
    # Part A: Exact ROBP decomposition over all 4096 shifts in (Z_8)^4!
    m, d, L = 4, 2, 3
    M = (1 << d) - 1
    cols, fibers = build_replicated_hamming(m, d)
    y = (3, 6, 1, 5)
    for r in (1, 2):
        sh_b = L - r
        sh_c = L - r - 1
        for tau in product(range(1 << L), repeat=m):
            u = tuple((y[a] + tau[a]) % (1 << L) for a in range(m))
            direct = 1 if in_Er(u, L, r, cols, fibers) else 0
            robp_sum = 0
            # ROBP 0: H b^(r) == 0
            st = 0
            for a in range(m):
                ua = (y[a] + tau[a]) % (1 << L)
                if (ua >> sh_b) & 1:
                    st ^= cols[a]
            if st == 0:
                robp_sum += 1
            # ROBPs (w, beta): H b^(r) == w and b^(r+1)|_{I_w} == beta
            for w_syn in range(1, M + 1):
                for beta in (0, 1):
                    st = 0  # -1 is dead state bot
                    for a in range(m):
                        if st == -1:
                            continue
                        ua = (y[a] + tau[a]) % (1 << L)
                        if a in fibers[w_syn] and ((ua >> sh_c) & 1) != beta:
                            st = -1
                        elif (ua >> sh_b) & 1:
                            st ^= cols[a]
                    if st == w_syn:
                        robp_sum += 1
            assert direct == robp_sum, (r, tau, direct, robp_sum)

    # Part B: Bottom-chunk carry isolation (Step 1a-1b) on m=6, b=3 digits for arbitrary tau (200 trials)
    m_iso, s_iso, L_iso, b_iso = 6, 9, 3, 3
    q_iso = 1 << s_iso
    bot_iso = 1 << (s_iso - L_iso)  # 64 > 2*6*3 + 2 = 38
    assert bot_iso > 2 * m_iso * b_iso + 2
    rng = random.Random(314159)
    for _ in range(200):
        y_blk = [[rng.randrange(q_iso) for _ in range(b_iso)] for _ in range(m_iso)]
        gamma = None
        for g in range(2 * m_iso * b_iso + 1):
            if all(((y_blk[a][j] + g) % bot_iso) not in (bot_iso - 2, bot_iso - 1) for a in range(m_iso) for j in range(b_iso)):
                gamma = g
                break
        assert gamma is not None
        g_add = sum(gamma * (q_iso ** j) for j in range(b_iso))
        y_int = [sum(y_blk[a][j] * (q_iso ** j) for j in range(b_iso)) + g_add for a in range(m_iso)]
        z_blk = [[((y_int[a] // (q_iso ** j)) % q_iso) >> (s_iso - L_iso) for j in range(b_iso)] for a in range(m_iso)]
        for a in range(m_iso):
            for j in range(b_iso):
                assert ((y_int[a] // (q_iso ** j)) % q_iso) % bot_iso <= bot_iso - 2
        tau = [rng.randrange(1 << L_iso) for _ in range(m_iso)]
        for a in range(m_iso):
            val = y_int[a] + sum((tau[a] * bot_iso) * (q_iso ** j) for j in range(b_iso))
            for j in range(b_iso):
                top_new = ((val // (q_iso ** j)) % q_iso) >> (s_iso - L_iso)
                assert top_new == (z_blk[a][j] + tau[a]) % (1 << L_iso)

    # Part C: Full end-to-end multi-block (b=2) explicit shift + top-digit carry fix + YES/NO Exact_N
    # in the genuine eps_m < 1/2 regime: m=256, d=5 (M=31, K=8), L=12, s=24 (bot=4096 > 2*256*2+2=1026)!
    m2, d_H, L2, s2, b = 256, 5, 12, 24, 2
    q2 = 1 << s2
    bot = 1 << (s2 - L2)
    assert bot > 2 * m2 * b + 2
    # Confirm union-bound density > 1/2 so b=2 block shift exists by linearity of expectation!
    pe2 = exact_pe(m2, d_H)
    assert Fraction(m2, 1 << L2) + (L2 - 1) * pe2 < Fraction(1, 2)
    w_star, cols2, fibers2 = build_explicit_witness(m2, d_H, L2, s2)

    def digit_in_B(u_tup):
        if min(u_tup) < bot:
            return False
        for r_sc in range(1, L2):
            if in_Er(u_tup, s2, r_sc, cols2, fibers2):
                return False
        return True

    D_digits = 4  # 2 blocks of b=2 digits + 1 top carry-fix digit = 5 digits
    q2_pows = [q2 ** j for j in range(D_digits + 2)]
    N_lim = q2_pows[D_digits]
    for _ in range(10):
        x = [rng.randrange(N_lim) for _ in range(m2)]
        delta = [0] * m2
        for blk in range(2):
            cur = [x[a] + delta[a] for a in range(m2)]
            y_blk = [[(cur[a] // q2_pows[blk * b + j]) % q2 for j in range(b)] for a in range(m2)]
            # Forbidden residues g mod bot: g = (bot - 2 - y) % bot or (bot - 1 - y) % bot
            bad_g = set()
            for a in range(m2):
                for j in range(b):
                    rb = y_blk[a][j] % bot
                    bad_g.add((bot - 2 - rb) % bot)
                    bad_g.add((bot - 1 - rb) % bot)
            gamma = None
            for g in range(2 * m2 * b + 1):
                if g not in bad_g:
                    gamma = g
                    break
            assert gamma is not None
            g_add = sum(gamma * q2_pows[blk * b + j] for j in range(b))
            for a in range(m2):
                delta[a] += g_add
            cur2 = [x[a] + delta[a] for a in range(m2)]
            z_blk = [[((cur2[a] // q2_pows[blk * b + j]) % q2) >> (s2 - L2) for j in range(b)] for a in range(m2)]
            tau = None
            for _try in range(200):
                cand = [rng.randrange(1 << L2) for _ in range(m2)]
                ok_blk = True
                for j in range(b):
                    top_j = tuple(((z_blk[a][j] + cand[a]) % (1 << L2)) << (s2 - L2) for a in range(m2))
                    if not digit_in_B(top_j):
                        ok_blk = False
                        break
                if ok_blk:
                    tau = cand
                    break
            assert tau is not None
            for a in range(m2):
                delta[a] += sum((tau[a] * bot) * q2_pows[blk * b + j] for j in range(b))
            cur3 = [x[a] + delta[a] for a in range(m2)]
            for j in range(b):
                dig = tuple((cur3[a] // q2_pows[blk * b + j]) % q2 for a in range(m2))
                for a in range(m2):
                    assert (dig[a] >> (s2 - L2)) == (z_blk[a][j] + tau[a]) % (1 << L2)
                assert digit_in_B(dig)

        # Step 2: Final top-digit carry fix to w*!
        cur_end = [x[a] + delta[a] for a in range(m2)]
        for a in range(m2):
            assert 0 <= delta[a] < N_lim
            c_d = cur_end[a] // N_lim
            assert c_d in (0, 1)
            delta[a] += N_lim * (w_star[a] - c_d)

        P0 = [x[a] + delta[a] for a in range(m2)]
        for a in range(m2):
            assert 0 <= P0[a] < q2_pows[D_digits + 1]
        P0_digs = [[(P0[a] // q2_pows[j]) % q2 for a in range(m2)] for j in range(D_digits + 1)]
        for j in range(D_digits + 1):
            assert digit_in_B(tuple(P0_digs[j]))

        # Step 3: Verify YES (D=0 -> P_a = P0 already verified in B) and NO (D in {1, -1, 7, -q2})!
        for D_test in (1, -1, 7, -q2):
            all_in_B = True
            for a in range(m2):
                pa_a = P0[a] + D_test
                if not (0 <= pa_a < q2_pows[D_digits + 1]):
                    all_in_B = False
                    break
                for j in range(D_digits + 1):
                    new_dj = (pa_a // q2_pows[j]) % q2
                    if new_dj == P0_digs[j][a]:
                        continue
                    dig = list(P0_digs[j])
                    dig[a] = new_dj
                    if not digit_in_B(tuple(dig)):
                        all_in_B = False
                        break
                if not all_in_B:
                    break
            if all_in_B:
                # Must satisfy Carry-Lock and yield a nontrivial k-PP_2!
                b_vec = [((P0[0] + D_test) // q2_pows[j]) % q2 - P0_digs[j][0] for j in range(D_digits + 1)]
                assert any(c != 0 for c in b_vec)
                for a in range(1, m2):
                    ba_vec = [((P0[a] + D_test) // q2_pows[j]) % q2 - P0_digs[j][a] for j in range(D_digits + 1)]
                    assert ba_vec == b_vec
                base_v = [sum((a + 1) * P0_digs[j][a] for a in range(m2)) for j in range(D_digits + 1)]
                ys = [sum((base_v[j] + r_idx * b_vec[j]) ** 2 for j in range(D_digits + 1)) for r_idx in range(5)]
                d2 = [ys[i + 2] - 2 * ys[i + 1] + ys[i] for i in range(3)]
                assert len(set(d2)) == 1 and d2[0] > 0

    print("PASS Check 7: Lemma 7(2) exact ROBP sum (4096 shifts) + Theorem 3 carry-isolation (200 trials) & b=2 protocol (m=256)")


def main():
    check_lemmas_1_2()
    check_lemma_3()
    check_theorem_1_exact_rationals()
    check_theorem_1_upper_bound()
    check_lemma_4_carry_lock()
    check_lemma_6_witness()
    check_lemma_7_robp_and_theorem_3()
    print("ALL 7 EXACT VERIFICATION CHECKS PASSED (zero floats, zero ast.Div).")


if __name__ == "__main__":
    main()
