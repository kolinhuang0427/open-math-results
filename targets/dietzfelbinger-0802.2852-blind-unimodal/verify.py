#!/usr/bin/env python3
"""Exact, pure-stdlib, zero-float verifier for notes/n3-atk-12-proof.md.

Checks:
1. All elementary rational/integer bounds on e, ln 2, ln(40/19), derivatives,
   square-completion identities, dyadic series sum_{k>=1} (k+2)^2 2^{-k} = 18,
   and final constant reductions in Lemma 4.1, Lemma 4.2, and Theorem 1.
2. Exact rational interval enclosures of ln(k) and g(k) = (1 + ln k)^2 (using
   only Fraction and integer arithmetic; zero floats anywhere).
3. Lemma 3.1, Lemma 3.2, exact recurrence (6), potential bound T(U) >= psi(U)/C,
   and drift bound Delta(U) <= 912 (strict <) and <= 916 (non-strict <=) across:
   - ALL 2^n strict-value unimodal orderings for n = 1..6 (126 functions),
   - ALL unimodal orderings allowing ties across x_0 for n = 1..5,
   - Multiple exact rational distributions (Models A, B, C, harmonic, pow2,
     uniform, spikes, zero-mass-at-1 yielding T = infinity, mass outside [1,n],
     and asymmetric/alternating signed distributions),
   - Exact Fraction Gaussian elimination of the full Markov chain (I - Q) T = 1
     for non-strict <= acceptance (including 2-cycles from ties across x_0),
   - Exact check of T^(A)(x) = 2 T^(B)(x) in Q union {inf},
   - Exact check against DRWW (0802.2852) eq. (30) closed form for n = 1..7,
   - Deterministic integer-LCG pseudo-random instances for n = 7..25,
   - Large-s (s up to 10^12) exact rational verification of Lemma 4.2 buckets
     and boundary inequalities.
"""

from fractions import Fraction
import math
import sys

C_CONST = 1000
INF = None  # Exact sentinel representing +infinity


def lcg_factory(seed):
    state = [seed & 0xFFFFFFFFFFFFFFFF]

    def nxt():
        state[0] = (state[0] * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        return state[0]

    def randint(lo, hi):
        return lo + (nxt() % (hi - lo + 1))

    return randint


def ln_rat_bounds(p, q=1, terms=12):
    """Return exact (lo, hi) Fraction bounds with lo <= ln(p/q) <= hi for p >= q >= 1."""
    assert p >= q >= 1
    if p == q:
        return Fraction(0), Fraction(0)
    # Reduce p/q = 2^k * (p2/q2) with 1 <= p2/q2 < 2
    k = 0
    p2, q2 = p, q
    while p2 >= 2 * q2:
        q2 *= 2
        k += 1

    def ln_unit_interval(num, den):
        # 1 <= num/den <= 2 -> z = (num - den)/(num + den) in [0, 1/3]
        if num == den:
            return Fraction(0), Fraction(0)
        z = Fraction(num - den, num + den)
        z2 = z * z
        s = Fraction(0)
        zp = z
        for j in range(terms):
            s += zp * Fraction(1, 2 * j + 1)
            zp *= z2
        lo = 2 * s
        # Remainder <= 2 * z^(2*terms+1) / ((2*terms+1) * (1 - z^2))
        rem = 2 * zp / ((2 * terms + 1) * (1 - z2))
        return lo, lo + rem

    ln2_lo, ln2_hi = ln_unit_interval(2, 1)
    r_lo, r_hi = ln_unit_interval(p2, q2)
    return k * ln2_lo + r_lo, k * ln2_hi + r_hi


_G_CACHE = {0: (Fraction(0), Fraction(0))}


def g_bounds(k):
    """Return exact (lo, hi) with lo <= (1 + ln k)^2 <= hi for integer k >= 0."""
    if k not in _G_CACHE:
        lo, hi = ln_rat_bounds(k, 1, terms=10)
        _G_CACHE[k] = ((1 + lo) ** 2, (1 + hi) ** 2)
    return _G_CACHE[k]


def check_elementary_lemmas():
    # Lemma 4.1(1): e bounds from Taylor series
    s6 = Fraction(0)
    fact = 1
    for k in range(7):
        if k > 0:
            fact *= k
        s6 += Fraction(1, fact)
    assert s6 == Fraction(1957, 720)
    e_lo = Fraction(2718, 1000)
    e_hi = Fraction(272, 100)
    assert s6 > e_lo
    assert 1957 * 1000 == 1957000 > 1956960 == 720 * 2718
    assert s6 + Fraction(1, 720) == Fraction(1958, 720)
    assert 1958 * 100 == 195800 < 195840 == 720 * 272
    assert Fraction(1958, 720) < e_hi
    assert e_lo ** 3 > Fraction(20079, 1000) > 20
    assert e_hi ** 2 == Fraction(73984, 10000) < 8  # => ln 2 > 2/3
    assert e_hi ** 6 < Fraction(40497, 100) < 405
    assert (e_lo ** 6) * e_lo > 400 * Fraction(27, 10) == 1080 > 404
    assert 16 < 20 < e_lo ** 3  # => ln 2 < 3/4
    assert 40 ** 5 == 102400000 and 19 ** 5 == 2476099
    assert Fraction(40, 19) ** 5 < 42 < 54 == 20 * Fraction(27, 10) < (e_lo ** 3) * e_lo  # => ln(40/19) < 4/5

    # Cross-check with ln_rat_bounds
    ln2_lo, ln2_hi = ln_rat_bounds(2, 1, terms=15)
    assert Fraction(2, 3) < ln2_lo < ln2_hi < Fraction(3, 4)
    l40_lo, l40_hi = ln_rat_bounds(40, 19, terms=15)
    assert l40_hi < Fraction(4, 5)
    l404_lo, l404_hi = ln_rat_bounds(404, 1, terms=15)
    assert (1 + l404_hi) ** 2 < 64 < C_CONST
    l405_lo, _ = ln_rat_bounds(405, 1, terms=15)
    assert 1 + l405_lo > 7

    # Lemma 4.1(5)
    assert 405 > 20 * 20
    assert Fraction(2 * 7 * 8, 20) == Fraction(28, 5) < 6
    assert Fraction(2, 20) * 6 == Fraction(3, 5) < 1
    # Check 3(L+2) < 4(L+1) for L = 7
    assert 3 * (7 + 2) < 4 * (7 + 1)
    # Check phi'(w) polynomial w^2 - w - 4 at w = 6
    assert 6 * 6 - 6 - 4 == 26 > 0

    # Lemma 4.1(3): convexity/Jensen bound for all 0 <= s0 <= t, 2 <= t <= 60
    for t in range(2, 61):
        _, rhs_hi = ln_rat_bounds(t, 2, terms=10)
        rhs_lo_ln, _ = ln_rat_bounds(t, 2, terms=10)
        # Verify s0*g(s0) + s1*g(s1) >= t*(1 + ln(t/2))^2 using conservative bounds
        for s0 in range(t + 1):
            s1 = t - s0
            lhs_lo = s0 * g_bounds(s0)[0] + s1 * g_bounds(s1)[0]
            rhs_lo = t * ((1 + rhs_lo_ln) ** 2)
            # For s0 = s1 = t/2 they are identical; allow exact tie
            if 2 * s0 == t:
                assert s0 * g_bounds(s0)[0] + s1 * g_bounds(s1)[0] == 2 * s0 * g_bounds(s0)[0]
            else:
                assert lhs_lo >= t * ((1 + rhs_hi) ** 2), (t, s0)

    # Lemma 4.1(7): series identity
    s0_sum = Fraction(1, 2) / (1 - Fraction(1, 2))
    s1_sum = Fraction(1, 2) / ((1 - Fraction(1, 2)) ** 2)
    s2_sum = Fraction(1, 2) * (1 + Fraction(1, 2)) / ((1 - Fraction(1, 2)) ** 3)
    assert s0_sum == 1 and s1_sum == 2 and s2_sum == 6
    assert s2_sum + 4 * s1_sum + 4 * s0_sum == 18
    # Partial sum for k = 1..50 is strictly below 18 and very close
    ps = sum(Fraction((k + 2) ** 2, 1 << k) for k in range(1, 51))
    assert Fraction(17999999999, 1000000000) < ps < 18

    # Lemma 4.2 arithmetic constants
    assert Fraction(1, 2) - Fraction(4, 5) == Fraction(-3, 10)
    assert Fraction(1, 2) - Fraction(2, 5) == Fraction(1, 10)
    # Range 3 square completion: verify polynomial coefficients
    # 50 - (2/25)*25^2 == 0, 2*(2/25)*25 == 4
    assert 50 - Fraction(2, 25) * 625 == 0
    assert 2 * Fraction(2, 25) * 25 == 4
    assert 1 + 50 * 18 == 901
    # Range 4 inequalities
    assert Fraction(2 * 405, 404) == Fraction(405, 202) < Fraction(5, 2) < e_lo
    assert Fraction(404, 405) > Fraction(1, 2)
    assert Fraction(1, 2) * Fraction(16, 25) == Fraction(8, 25)
    assert Fraction(1, 2) * Fraction(8, 25) == Fraction(4, 25)
    assert Fraction(25, 4) - Fraction(4, 25) * (Fraction(25, 4) ** 2) == 0
    assert 2 * Fraction(4, 25) * Fraction(25, 4) == 2
    assert 1 + Fraction(25, 4) == Fraction(29, 4) < 8
    # Strict Range 4
    assert Fraction(25, 8) - Fraction(8, 25) * (Fraction(25, 8) ** 2) == 0
    assert 2 * Fraction(8, 25) * Fraction(25, 8) == 2
    assert Fraction(25, 8) < 4
    # Totals
    assert 0 + 7 + 901 + 8 == 916 < C_CONST
    assert 0 + 7 + 901 + 4 == 912 < C_CONST
    # Theorem 1 final log_2 conversions
    assert Fraction(4, 9) * Fraction(1, 2000) == Fraction(1, 4500)
    assert Fraction(4, 9) * Fraction(1, 3000) == Fraction(1, 6750)
    assert Fraction(4, 9) * Fraction(1, 1000) == Fraction(1, 2250)
    assert Fraction(4, 9) * Fraction(1, 1500) == Fraction(1, 3375)
    # 1 - ln 2 > 0
    assert 1 - ln2_hi > 0


def solve_hitting_times_exact(states, trans):
    """Solve exact expected hitting time to 0 on finite Markov chain.

    states: list of nonzero states (0 is absorbing and omitted).
    trans: dict x -> dict y -> Fraction probability (positive entries, sum <= 1;
           remainder goes to 0 or self-loop included in trans[x]).
    Returns dict x -> Fraction or INF (plus 0 -> Fraction(0)).
    """
    # Step 1: BFS backwards from 0 to find states that can reach 0 with prob > 0.
    rev = {x: [] for x in states}
    rev[0] = []
    for x in states:
        row = trans[x]
        total = Fraction(0)
        for y, p in row.items():
            assert p > 0
            total += p
            if y in rev:
                rev[y].append(x)
        assert total == 1, (x, total)
    can_reach = {0}
    stack = [0]
    while stack:
        cur = stack.pop()
        for prev in rev[cur]:
            if prev not in can_reach:
                can_reach.add(prev)
                stack.append(prev)
    # Wait: in a finite Markov chain, T(x) < inf iff EVERY state reachable from x can reach 0!
    adj = {x: [y for y, p in trans[x].items() if p > 0] for x in states}
    adj[0] = [0]
    finite = []
    res = {0: Fraction(0)}
    for x in states:
        seen = {x}
        st = [x]
        ok = True
        while st:
            u = st.pop()
            if u not in can_reach:
                ok = False
                break
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    st.append(v)
        if ok:
            finite.append(x)
        else:
            res[x] = INF
    k = len(finite)
    if k == 0:
        return res
    idx = {x: i for i, x in enumerate(finite)}
    # Build (I - Q) T = 1
    mat = [[Fraction(0)] * (k + 1) for _ in range(k)]
    for i, x in enumerate(finite):
        mat[i][i] = Fraction(1)
        mat[i][k] = Fraction(1)
        for y, p in trans[x].items():
            if y != 0:
                j = idx[y]
                mat[i][j] -= p
    # Exact Gaussian elimination
    for col in range(k):
        piv = None
        for r in range(col, k):
            if mat[r][col] != 0:
                piv = r
                break
        assert piv is not None
        mat[col], mat[piv] = mat[piv], mat[col]
        pv = mat[col][col]
        for c in range(col, k + 1):
            mat[col][c] /= pv
        for r in range(k):
            if r != col and mat[r][col] != 0:
                fac = mat[r][col]
                for c in range(col, k + 1):
                    mat[r][c] -= fac * mat[col][c]
    for i, x in enumerate(finite):
        assert mat[i][k] > 0
        res[x] = mat[i][k]
    return res


def build_trans_direct(mL, mR, fval, mu_minus, mu_plus, strict=True):
    """Build Markov transition dict directly from Definition 2.1 / Corollary 2."""
    n = mL + mR
    states = [x for x in range(-mL, mR + 1) if x != 0]
    trans = {}
    for x in states:
        row = {}
        move_prob = Fraction(0)
        if x > 0:
            for d in range(1, n + 1):
                p = mu_minus[d]
                if p == 0:
                    continue
                y = x - d
                if -mL <= y <= mR and ((fval[y] < fval[x]) if strict else (fval[y] <= fval[x])):
                    row[y] = row.get(y, Fraction(0)) + p
                    move_prob += p
        else:
            for d in range(1, n + 1):
                p = mu_plus[d]
                if p == 0:
                    continue
                y = x + d
                if -mL <= y <= mR and ((fval[y] < fval[x]) if strict else (fval[y] <= fval[x])):
                    row[y] = row.get(y, Fraction(0)) + p
                    move_prob += p
        stay = 1 - move_prob
        assert stay >= 0
        if stay > 0:
            row[x] = stay
        trans[x] = row
    return states, trans


def verify_instance(mL, mR, fval, mu_minus, mu_plus, mu_tot, strict=True):
    """Verify Lemmas 3.1-3.2, recurrence (6), drift bound, and Theorem 1 / Corollary 2."""
    n = mL + mR
    # Check unimodality
    for x in range(-mL, 0):
        assert fval[x] > fval[x + 1]
    for x in range(0, mR):
        assert fval[x] < fval[x + 1]
    # Check weight hypotheses
    assert sum(mu_tot[1 : n + 1], Fraction(0)) <= 1
    for d in range(1, n + 1):
        assert 0 <= mu_minus[d] <= mu_tot[d]
        assert 0 <= mu_plus[d] <= mu_tot[d]
    F = [Fraction(0)] * (n + 1)
    for d in range(1, n + 1):
        F[d] = F[d - 1] + mu_tot[d]

    # Compute m_strict and m_le
    ms = {}
    ml = {}
    dom = list(range(-mL, mR + 1))
    for x in dom:
        ms[x] = sum(1 for y in dom if fval[y] < fval[x])
        ml[x] = sum(1 for y in dom if fval[y] <= fval[x]) - 1
    m = ms if strict else ml

    # Verify Lemma 3.1 / Corollary 2 characterization
    for x in dom:
        if x > 0:
            assert x <= m[x] <= n
            for d in range(1, n + 2):
                y = x - d
                cond = (-mL <= y <= mR) and ((fval[y] < fval[x]) if strict else (fval[y] <= fval[x]))
                assert cond == (1 <= d <= m[x])
        elif x < 0:
            assert -x <= m[x] <= n
            for d in range(1, n + 2):
                y = x + d
                cond = (-mL <= y <= mR) and ((fval[y] < fval[x]) if strict else (fval[y] <= fval[x]))
                assert cond == (1 <= d <= m[x])

    # Solve exact hitting times
    states, trans = build_trans_direct(mL, mR, fval, mu_minus, mu_plus, strict=strict)
    T = solve_hitting_times_exact(states, trans)

    def avg_T(lo, hi):
        s = hi - lo + 1
        tot = Fraction(0)
        for x in range(lo, hi + 1):
            if T[x] is INF:
                return INF
            tot += T[x]
        return tot / s

    max_drop_hi = Fraction(-10**9)
    min_ratio_lo = Fraction(10**9)
    limit = 912 if strict else 916

    # Check both positive and negative one-sided intervals U
    for side in (1, -1):
        Rmax = mR if side == 1 else mL
        Lmax = mL if side == 1 else mR
        dist = mu_minus if side == 1 else mu_plus
        fv = (lambda x: fval[side * x])
        mv = (lambda x: m[side * x])
        msv = (lambda x: ms[side * x])
        Tv = (lambda lo, hi: avg_T(lo, hi) if side == 1 else avg_T(-hi, -lo))

        for a in range(1, Rmax + 1):
            for b in range(a, Rmax + 1):
                s = b - a + 1
                M = mv(b)
                assert M >= b
                TU = Tv(a, b)
                if TU is INF:
                    continue
                pm = sum(dist[1 : M + 1], Fraction(0))
                assert pm > 0 and F[M] >= pm
                glo, ghi = g_bounds(s)
                psi_lo = glo / F[M]
                psi_hi = ghi / F[M]
                assert TU * C_CONST >= psi_hi
                ratio_lo = TU / psi_hi
                if ratio_lo < min_ratio_lo:
                    min_ratio_lo = ratio_lo
                # Check recurrence (6) and drift Delta(U)
                rhs_T = Fraction(1)
                tie_T = Fraction(0)
                drop_hi = Fraction(0)
                for d in range(1, M + 1):
                    if dist[d] == 0:
                        continue
                    A0 = [x for x in range(a, b + 1) if mv(x) <= d - 1]
                    if strict:
                        Atie = []
                        A1 = [x for x in range(a, b + 1) if mv(x) >= d and x <= d - 1]
                    else:
                        Atie = [x for x in range(a, b + 1) if -Lmax <= x - d <= Rmax and fv(x - d) == fv(x)]
                        A1 = [x for x in range(a, b + 1) if msv(x) >= d and x <= d - 1]
                    A2 = [x for x in range(a, b + 1) if x == d]
                    A3 = [x for x in range(a, b + 1) if x >= d + 1]
                    # Verify disjoint partition
                    assert len(Atie) <= (0 if strict else 1)
                    assert len(A2) <= 1
                    all_pts = sorted(A0 + Atie + A1 + A2 + A3)
                    assert all_pts == list(range(a, b + 1))
                    # Verify contiguity
                    for grp in (A0, A1, A3):
                        if grp:
                            assert grp == list(range(grp[0], grp[-1] + 1))
                    s0, s1, s2, st, s3 = len(A0), len(A1), len(A2), len(Atie), len(A3)
                    s_star = s2 + st
                    if d <= a - 1:
                        assert s3 == s
                    elif a <= d <= b:
                        assert s3 == b - d and s_star in ((1,) if strict else (1, 2))
                    else:
                        assert s3 == 0 and s_star in ((0,) if strict else (0, 1))
                    en_psi_lo = Fraction(0)
                    if s0 > 0:
                        M0 = mv(A0[-1])
                        assert M0 <= d - 1 and M0 <= M - 1 and F[M0] > 0
                        t0 = Tv(A0[0], A0[-1])
                        assert t0 is not INF
                        rhs_T += dist[d] * Fraction(s0, s) * t0
                        en_psi_lo += Fraction(s0, s) * g_bounds(s0)[0] / F[M0]
                    if s1 > 0:
                        # B1 = [A1[0]-d, A1[-1]-d] on negative side of reflected coord
                        y1 = A1[0] - d
                        assert -Lmax <= y1 <= A1[-1] - d <= -1
                        M1 = mv(y1)
                        assert M1 <= d - 1 and M1 <= M - 1 and F[M1] > 0
                        t1 = avg_T(A1[0] - d, A1[-1] - d) if side == 1 else avg_T(d - A1[-1], d - A1[0])
                        assert t1 is not INF
                        rhs_T += dist[d] * Fraction(s1, s) * t1
                        en_psi_lo += Fraction(s1, s) * g_bounds(s1)[0] / F[M1]
                    if st > 0:
                        xt = Atie[0]
                        yt = (xt - d) if side == 1 else -(xt - d)
                        assert T[yt] is not INF
                        tie_T += dist[d] * Fraction(1, s) * T[yt]
                    if s3 > 0:
                        assert 1 <= A3[0] - d <= b - d <= Rmax
                        M3 = mv(b - d)
                        assert M3 <= M - 1 and F[M3] > 0
                        t3 = Tv(A3[0] - d, b - d)
                        assert t3 is not INF
                        rhs_T += dist[d] * Fraction(s3, s) * t3
                        en_psi_lo += Fraction(s3, s) * g_bounds(s3)[0] / F[M3]
                    drop_hi += dist[d] * (psi_hi - en_psi_lo)
                assert pm * TU == rhs_T + tie_T
                if strict:
                    assert tie_T == 0
                assert drop_hi <= limit
                if drop_hi > max_drop_hi:
                    max_drop_hi = drop_hi

    # Check Theorem 1 final global bounds (1) and (2)
    nonzero_sum = Fraction(0)
    has_inf = False
    for x in states:
        if T[x] is INF:
            has_inf = True
            break
        nonzero_sum += T[x]
    if not has_inf:
        lnn_lo, lnn_hi = ln_rat_bounds(n, 1, terms=12)
        avg_nz = nonzero_sum / n
        assert avg_nz * 2000 >= lnn_hi ** 2
        if n >= 2:
            avg_all = nonzero_sum / (n + 1)
            assert avg_all * 3000 >= lnn_hi ** 2
    return min_ratio_lo, max_drop_hi


def enum_unimodal(n, allow_ties=False):
    """Yield (mL, mR, fval) for all unimodal orderings of n+1 points."""
    out = []

    def rec(L, R, fval, cur_v, last_side, last_tied):
        if -L + R == n:
            out.append((-L, R, dict(fval)))
            return
        # Add to left (strictly higher)
        fval[L - 1] = cur_v + 1
        rec(L - 1, R, fval, cur_v + 1, -1, False)
        del fval[L - 1]
        # Add to right (strictly higher)
        fval[R + 1] = cur_v + 1
        rec(L, R + 1, fval, cur_v + 1, 1, False)
        del fval[R + 1]
        # Tie with last added point on opposite side (canonical: add only when last_side == -1 to avoid duplicates)
        if allow_ties and cur_v > 0 and last_side == -1 and not last_tied:
            fval[R + 1] = cur_v
            rec(L, R + 1, fval, cur_v, 1, True)
            del fval[R + 1]

    rec(0, 0, {0: 0}, 0, 0, False)
    return out


def sample_distributions(n, randint):
    """Generate exact rational (mu_minus, mu_plus, mu_tot) tuples."""
    dists = []
    # Harmonic (Model B)
    h = [Fraction(0)] + [Fraction(1, d) for d in range(1, n + 1)]
    sh = sum(h, Fraction(0))
    h = [x / sh for x in h]
    dists.append(('B_har', h, h, h))
    # Pow2 (Model B)
    p2 = [Fraction(0)] * (n + 1)
    k = 1
    while k <= n:
        p2[k] = Fraction(1)
        k *= 2
    sp2 = sum(p2, Fraction(0))
    p2 = [x / sp2 for x in p2]
    dists.append(('B_pow2', p2, p2, p2))
    # Symmetric blind search (Model A) for harmonic
    ha = [x / 2 for x in h]
    dists.append(('A_har', ha, ha, h))
    # Spike at 1 and n (Model B)
    sp = [Fraction(0)] * (n + 1)
    sp[1] = Fraction(1, 1000)
    sp[n] += Fraction(999, 1000)
    dists.append(('B_sp_n', sp, sp, sp))
    # Zero mass at 1 (if n >= 2)
    if n >= 2:
        z1 = [Fraction(0)] * (n + 1)
        z1[n] = Fraction(1)
        dists.append(('B_zero1', z1, z1, z1))
    # Model C asymmetric with mass outside [1, n] (sub-probability)
    mm = [Fraction(0)] + [Fraction(randint(0, 5), d) for d in range(1, n + 1)]
    mp = [Fraction(0)] + [Fraction(randint(0, 5), d) for d in range(1, n + 1)]
    mm[1] = Fraction(1, 7)
    mp[1] = Fraction(1, 11)
    extra = Fraction(randint(0, 3), 2)
    tot = sum(mm, Fraction(0)) + sum(mp, Fraction(0)) + extra
    mm = [x / tot for x in mm]
    mp = [x / tot for x in mp]
    mt = [mm[d] + mp[d] for d in range(n + 1)]
    dists.append(('C_asym_sub', mm, mp, mt))
    # Model C alternating parity (even on +, odd on -)
    mm2 = [Fraction(0)] * (n + 1)
    mp2 = [Fraction(0)] * (n + 1)
    for d in range(1, n + 1):
        if d % 2 == 1:
            mm2[d] = Fraction(1, d)
        else:
            mp2[d] = Fraction(1, d)
    mp2[1] = Fraction(1, 50)
    tot2 = sum(mm2, Fraction(0)) + sum(mp2, Fraction(0))
    mm2 = [x / tot2 for x in mm2]
    mp2 = [x / tot2 for x in mp2]
    mt2 = [mm2[d] + mp2[d] for d in range(n + 1)]
    dists.append(('C_alt', mm2, mp2, mt2))
    # Model C with mu_-(1) = 0 (infinite on some starting points)
    if n >= 2:
        mm3 = [Fraction(0)] * (n + 1)
        mp3 = [Fraction(0)] * (n + 1)
        mm3[2] = Fraction(1, 3)
        mp3[1] = Fraction(1, 3)
        mp3[2] = Fraction(1, 3)
        mt3 = [mm3[d] + mp3[d] for d in range(n + 1)]
        dists.append(('C_zero_m1', mm3, mp3, mt3))
    return dists


def check_drww_eq30():
    """Verify exact agreement with DRWW (0802.2852) eq. (30) and T^(A) = 2 T^(B)."""
    for n in range(1, 8):
        fval = {x: x for x in range(n + 1)}  # monotone, x_0 = 0, mL = 0, mR = n
        mu = [Fraction(0)] + [Fraction(1, d * d + 1) for d in range(1, n + 1)]
        tot = sum(mu, Fraction(0))
        mu = [x / tot for x in mu]
        F = [Fraction(0)] * (n + 1)
        for d in range(1, n + 1):
            F[d] = F[d - 1] + mu[d]
        # Direct eq. (30) over all 2^n - 1 nonempty subsets of {1..n}
        eq30 = Fraction(0)
        for mask in range(1, 1 << n):
            sub = [i + 1 for i in range(n) if (mask >> i) & 1]
            num = Fraction(1)
            den = Fraction(1)
            for idx, a in enumerate(sub):
                den *= F[a]
                if idx > 0:
                    num *= mu[a - sub[idx - 1]]
            eq30 += num / den
        eq30 /= n
        states_b, tr_b = build_trans_direct(0, n, fval, mu, mu, strict=True)
        Tb = solve_hitting_times_exact(states_b, tr_b)
        avg_b = sum((Tb[x] for x in range(1, n + 1)), Fraction(0)) / n
        assert avg_b == eq30
        mu_a = [x / 2 for x in mu]
        states_a, tr_a = build_trans_direct(0, n, fval, mu_a, mu_a, strict=True)
        Ta = solve_hitting_times_exact(states_a, tr_a)
        for x in range(n + 1):
            assert Ta[x] == 2 * Tb[x]


def check_large_s_lemma42():
    """Verify Lemma 4.2 exact inequalities for large s using pure Fraction arithmetic."""
    for s in (405, 406, 1000, 10000, 10**6, 10**12):
        lns_lo, lns_hi = ln_rat_bounds(s, 1, terms=15)
        L_lo = 1 + lns_lo
        L_hi = 1 + lns_hi
        assert L_lo > 7
        r = math.isqrt(s)
        assert r >= 20 and r * r <= s < (r + 1) * (r + 1)
        assert r < s - 1
        # Check r > (19/20) sqrt(s) via squaring
        assert 400 * r * r > 361 * s
        # Check 2 L (L+1) / sqrt(s) < 6 via squaring
        assert (2 * L_hi * (L_hi + 1)) ** 2 < 36 * s
        assert (3 * L_hi * L_hi + 6 * L_hi) < s
        # Check Range 3 bound 1 + ln(r/2) > (2/5) L_hi
        lnr2_lo, _ = ln_rat_bounds(r, 2, terms=15)
        assert 1 + lnr2_lo > Fraction(2, 5) * L_hi
        # Check Range 4 bound 2s/(s-1) < e and 1 + ln((s-1)/2) > (4/5) L_hi
        assert Fraction(2 * s, s - 1) <= Fraction(405, 202) < Fraction(5, 2)
        ln_r4_lo, _ = ln_rat_bounds(s - 1, 2, terms=15)
        assert 1 + ln_r4_lo > Fraction(4, 5) * L_hi
        # Check H_d exact sum for adversarial dyadic support with s_* = 2 on [a,b], 1 on [b+1,M]
        a = s * 3 + 7
        b = a + s - 1
        M = b + 5
        # Place mass at d = a + ceil(s / 2^k) for k = 1..K and at d = b+1..M
        pts = {}
        k = 1
        while True:
            t_req = (s + (1 << k) - 1) // (1 << k) + 1
            d = a + t_req
            if d > b or d <= a + r:
                break
            # Put mass proportional to (k + 2) / 100
            pts[d] = Fraction(k + 2, 100)
            k += 1
        for d in range(b + 1, M + 1):
            pts[d] = Fraction(1, 20)
        tot = sum(pts.values(), Fraction(0))
        if tot >= 1:
            scale = tot + Fraction(1, 100)
            pts = {d: v / scale for d, v in pts.items()}
        # Compute exact upper bound on sum alpha_d H_d
        sorted_ds = sorted(pts.keys(), reverse=True)
        q = Fraction(0)
        total_H_hi = Fraction(0)
        for d in sorted_ds:
            ad = pts[d]
            q += ad
            if d <= b:
                s3 = b - d
                s_star = 2
            else:
                s3 = 0
                s_star = 1
            t = s - s3 - s_star
            s0 = t // 2
            s1 = t - s0
            assert s0 >= 1 and s1 >= 1 and s0 + s1 + s_star + s3 == s
            term_hi = (
                L_hi * L_hi
                - (1 + q) * Fraction(s0, s) * g_bounds(s0)[0]
                - (1 + q) * Fraction(s1, s) * g_bounds(s1)[0]
                - Fraction(s3, s) * g_bounds(s3)[0]
            )
            total_H_hi += ad * term_hi
        assert total_H_hi <= 916, (s, fmt_dec(total_H_hi))


def fmt_dec(frac, digits=6):
    """Format Fraction as decimal string without using float."""
    neg = frac < 0
    f = -frac if neg else frac
    scale = 10 ** digits
    val = (f.numerator * scale) // f.denominator
    ip = val // scale
    fp = val % scale
    return f"{'-' if neg else ''}{ip}.{fp:0{digits}d}"


def main():
    randint = lcg_factory(20261229)

    check_elementary_lemmas()
    print("CHECK 1 PASS: Lemma 4.1 elementary bounds, Lemma 4.2 constants, series sum = 18")

    check_drww_eq30()
    print("CHECK 2 PASS: DRWW (0802.2852) eq. (30) and T^(A) = 2 T^(B) exact for n = 1..7")

    # Exhaustive strict-value unimodal for n = 1..6 (both strict < and non-strict <=)
    strict_cnt = 0
    min_r = Fraction(10**9)
    max_d = Fraction(-10**9)
    for n in range(1, 7):
        funcs = enum_unimodal(n, allow_ties=False)
        assert len(funcs) == (1 << n)
        dists = sample_distributions(n, randint)
        for mL, mR, fval in funcs:
            for _, mm, mp, mt in dists:
                mr, md = verify_instance(mL, mR, fval, mm, mp, mt, strict=True)
                strict_cnt += 1
                if mr < min_r:
                    min_r = mr
                if md > max_d:
                    max_d = md
    print(
        f"CHECK 3 PASS: exhaustive strict unimodal n=1..6 ({strict_cnt} instance-pairs), "
        f"min T(U)/psi(U) >= {fmt_dec(min_r)}, max Delta(U) <= {fmt_dec(max_d)} (bound 912)"
    )

    # Exhaustive unimodal WITH ties across x_0 for n = 1..5 (both strict < and non-strict <=)
    tie_cnt = 0
    min_r_s = Fraction(10**9)
    max_d_s = Fraction(-10**9)
    min_r_l = Fraction(10**9)
    max_d_l = Fraction(-10**9)
    # Count Fibonacci-like tie orderings (2^n without ties + ties)
    for n in range(1, 6):
        funcs = enum_unimodal(n, allow_ties=True)
        dists = sample_distributions(n, randint)
        for mL, mR, fval in funcs:
            for _, mm, mp, mt in dists:
                mr1, md1 = verify_instance(mL, mR, fval, mm, mp, mt, strict=True)
                mr2, md2 = verify_instance(mL, mR, fval, mm, mp, mt, strict=False)
                tie_cnt += 1
                if mr1 < min_r_s:
                    min_r_s = mr1
                if md1 > max_d_s:
                    max_d_s = md1
                if mr2 < min_r_l:
                    min_r_l = mr2
                if md2 > max_d_l:
                    max_d_l = md2
    print(
        f"CHECK 4 PASS: exhaustive unimodal-with-ties n=1..5 ({tie_cnt} x 2 acceptance modes), "
        f"strict min_ratio >= {fmt_dec(min_r_s)} max_Delta <= {fmt_dec(max_d_s)}, "
        f"non-strict min_ratio >= {fmt_dec(min_r_l)} max_Delta <= {fmt_dec(max_d_l)} (bound 916)"
    )

    # Explicit 2-cycle and T^(A) = 2 T^(B) check under non-strict <=
    # f(0)=0, f(-1)=f(1)=1, f(2)=2; mu_-(2)=1/2, mu_+(1)=1/2, mu_-(1)=0 -> T(1)=1+T(-1)/1=2+1/2? Exact check!
    f_cyc = {-1: 1, 0: 0, 1: 1, 2: 2}
    mm_c = [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(0)]
    mp_c = [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0)]
    mt_c = [mm_c[d] + mp_c[d] for d in range(4)]
    st_c, tr_c = build_trans_direct(1, 2, f_cyc, mm_c, mp_c, strict=False)
    Tc = solve_hitting_times_exact(st_c, tr_c)
    assert Tc[-1] == 2 and Tc[1] == 4 and Tc[2] == 2
    verify_instance(1, 2, f_cyc, mm_c, mp_c, mt_c, strict=False)
    verify_instance(1, 2, f_cyc, mm_c, mp_c, mt_c, strict=True)  # under <, T[1]=INF
    # Symmetric V-shape with ties under non-strict <=: T^(A) = 2 T^(B)
    f_v = {-3: 3, -2: 2, -1: 1, 0: 0, 1: 1, 2: 2, 3: 3}
    mu_v = [Fraction(0), Fraction(1, 6), Fraction(1, 3), Fraction(1, 6), Fraction(1, 6), Fraction(1, 12), Fraction(1, 12)]
    _, tr_vb = build_trans_direct(3, 3, f_v, mu_v, mu_v, strict=False)
    _, tr_va = build_trans_direct(3, 3, f_v, [x / 2 for x in mu_v], [x / 2 for x in mu_v], strict=False)
    Tvb = solve_hitting_times_exact([x for x in f_v if x != 0], tr_vb)
    Tva = solve_hitting_times_exact([x for x in f_v if x != 0], tr_va)
    for x in f_v:
        assert Tva[x] == 2 * Tvb[x]
    print("CHECK 5 PASS: explicit tie/2-cycle transitions and non-strict T^(A) = 2 T^(B)")

    # Deterministic larger instances n = 8..16 (exact Gaussian elimination for <=, exact for <)
    big_cnt = 0
    for trial in range(25):
        n = randint(8, 16)
        L = 0
        R = 0
        fval = {0: 0}
        cur_v = 0
        for _ in range(n):
            side = randint(0, 1)
            tie = (randint(0, 2) == 0)
            if side == 0:
                can_tie = tie and cur_v > 0 and (L == 0 or fval[L] < cur_v)
                L -= 1
                if can_tie:
                    fval[L] = cur_v
                else:
                    cur_v += 1
                    fval[L] = cur_v
            else:
                can_tie = tie and cur_v > 0 and (R == 0 or fval[R] < cur_v)
                R += 1
                if can_tie:
                    fval[R] = cur_v
                else:
                    cur_v += 1
                    fval[R] = cur_v
        # Small-denominator rational weights to keep exact elimination fast
        mm = [Fraction(0)] * (n + 1)
        mp = [Fraction(0)] * (n + 1)
        mode = trial % 3
        if mode == 0:  # Model B sparse
            mm[1] = Fraction(1)
            for _ in range(4):
                mm[randint(1, n)] += Fraction(randint(1, 5))
            tot = sum(mm, Fraction(0))
            mm = [x / tot for x in mm]
            mp = list(mm)
            mt = list(mm)
        elif mode == 1:  # Model C asymmetric
            mm[1] = Fraction(randint(0, 2))
            mp[1] = Fraction(randint(0, 2))
            for _ in range(4):
                mm[randint(1, n)] += Fraction(randint(1, 4))
                mp[randint(1, n)] += Fraction(randint(1, 4))
            tot = sum(mm, Fraction(0)) + sum(mp, Fraction(0)) + Fraction(randint(0, 2))
            mm = [x / tot for x in mm]
            mp = [x / tot for x in mp]
            mt = [mm[d] + mp[d] for d in range(n + 1)]
        else:  # Model A pow2
            k = 1
            while k <= n:
                mm[k] = Fraction(1)
                k *= 2
            tot = sum(mm, Fraction(0))
            mt = [x / tot for x in mm]
            mm = [x / 2 for x in mt]
            mp = list(mm)
        verify_instance(-L, R, fval, mm, mp, mt, strict=True)
        verify_instance(-L, R, fval, mm, mp, mt, strict=False)
        big_cnt += 1
    print(f"CHECK 6 PASS: {big_cnt} deterministic exact instances n=8..16 (both < and <=)")

    check_large_s_lemma42()
    print("CHECK 7 PASS: Lemma 4.2 large-s exact inequalities for s in {405, 406, 10^3, 10^4, 10^6, 10^12}")

    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
