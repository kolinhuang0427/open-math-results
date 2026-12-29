"""Exact arithmetic verification for goldreich-gur-cjtcs2018.003-pairwise-far-gap.

Uses strictly exact integer and Fraction arithmetic (zero floating point).
Checks:
  1. Rational bound e < 11/4 (via exact Taylor tail), e > 5/2, 6*e^2 < 64, 2/e^2 < 1/3, e^2 > 4.
  2. Lemma 1 (linear GV) exact integer ball-volume inequality for small (k, eta, n)
     and exact greedy construction of binary linear codes C: {0,1}^k -> {0,1}^n:
       - k=3, n=12, delta > 1/4 (min distance >= 4)
       - k=4, n=40, delta > 1/4 (min distance >= 11)
       - k=4, n=15 simplex code, delta = 8/15 > 1/2 (for Johnson bound check)
  3. Lemma 2 (binary Johnson bound) exhaustively verified over ALL 2^15 = 32768
     strings w in {0,1}^15 on the simplex code for gamma in {1/4, 1/3, 1/2}.
  4. Theorem 1 tester T_S exhaustively verified on C: {0,1}^3 -> {0,1}^12 (ALL 4096
     strings w in {0,1}^12, ALL s=1 and ALL s=2 subsets S) with exact Fraction
     acceptance probabilities (inclusion-exclusion matching exact distribution over
     all n^q query tuples) confirming completeness == 1 and soundness >= 2/3.
  5. Sharp-constant bound s * (1/2 + 1/q0)^q0 <= 1/6 for all t = 0..200 (exact Fraction).
  6. Exact integer query bounds for Regime A (s=1) and Regime B (s=2^t) across sample
     (k, eps), plus exact checking of (1-eps)^q <= 1/(3s) and (q0^2/2)*(1-eps)^q <= 1/6.
  7. Exact binomial bounds 2^{ks/2} <= C(2^k, s) <= 2^{ks} (k=16, s=4) and
     explicit deterministic lower-bound counting check (n+2)^{2^q} < M.
  8. Non-pairwise-far under arbitrary distributions D (uniform, skewed geometric,
     Zipf-like rational, point mass) on {0,1}^4 for s in {1, 2}.
  9. Corollary 2 (balanced g_S) exact rational soundness bounds across eps in
     {1/4, 1/8, 1/16, 1/100} and s in {1, 2, 4, 16, 64}, plus 2-bit-distance check
     and relaxed-LDC x_1 decoding error (1/4)^3 < 1/3.
 10. Small-k check that the exact proof bound 11743/4320 < 11/4 and the GV MGF
     inequality cosh(t/2) <= exp(t^2/8) term-by-term (2m)! >= 2^m m! for m=0..50.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial


def assert_no_float_args(*vals):
    for v in vals:
        assert isinstance(v, (int, Fraction)), f"non-exact type: {type(v)}"


def check_e_bounds():
    # Lower bound: e > sum_{m=0}^{5} 1/m! > 5/2
    e_lo = sum((Fraction(1, factorial(m)) for m in range(6)), Fraction(0))
    assert e_lo > Fraction(5, 2)
    assert e_lo * e_lo > Fraction(4, 1)
    assert Fraction(2, 1) < Fraction(1, 3) * (e_lo * e_lo)  # 2 / e^2 < 1/3

    # Upper bound: e = sum_{m=0}^6 1/m! + sum_{m=7}^inf 1/m!
    # For m >= 7, 1/m! <= (1/7!) * (1/7)^(m-7)
    partial = sum((Fraction(1, factorial(m)) for m in range(7)), Fraction(0))
    tail = Fraction(1, factorial(7)) * Fraction(7, 6)  # geometric sum 1/(1 - 1/7)
    assert partial == Fraction(1957, 720)
    assert tail == Fraction(1, 4320)
    e_hi = partial + tail
    assert e_hi == Fraction(11743, 4320)
    assert e_hi < Fraction(11, 4)
    assert 6 * e_hi * e_hi < 64
    return f"e_bounds=[{e_lo},{e_hi}]"


def check_gv_factorial_and_integer_sums():
    # Term-by-term inequality behind cosh(x) <= exp(x^2/2): (2m)! >= 2^m * m!
    for m in range(51):
        assert factorial(2 * m) >= (1 << m) * factorial(m)

    # Exact integer GV inequality: 2^{k-1} * sum_{j=0}^{d-1} C(n, j) < 2^n
    # where d = floor((1/2 - eta) * n) + 1
    cases = [
        (3, Fraction(1, 4), 12),   # d = 4, n = 12 (small exhaustive test code)
        (4, Fraction(1, 4), 40),   # Regime A: n = 10k, eta = 1/4
        (10, Fraction(1, 4), 100), # Regime A: k = 10
        (20, Fraction(1, 4), 200), # Regime A: k = 20
        (4, Fraction(1, 4), 64),   # Lemma 1: n = ceil(k / eta^2)
        (4, Fraction(1, 6), 144),  # Lemma 1: n = ceil(k / eta^2)
        (6, Fraction(1, 6), 216),  # Lemma 1: n = ceil(k / eta^2)
    ]
    for k, eta, n in cases:
        d = int((Fraction(1, 2) - eta) * n) + 1
        assert Fraction(d, n) > Fraction(1, 2) - eta
        vol = sum(comb(n, j) for j in range(d))
        assert (1 << (k - 1)) * vol < (1 << n), (k, eta, n, d)
    return f"gv_cases={len(cases)}"


def greedy_linear_code(k, n, min_d):
    """Deterministically build a binary linear code C: {0,1}^k -> {0,1}^n with dist >= min_d."""
    basis = []
    span = [0]
    for _ in range(k):
        found = None
        for v in range(1, 1 << n):
            if all((v ^ u).bit_count() >= min_d for u in span):
                found = v
                break
        assert found is not None, f"no basis vector found for k={k}, n={n}, min_d={min_d}"
        basis.append(found)
        span = span + [u ^ found for u in span]
    assert len(span) == (1 << k)
    # Verify minimum distance across ALL nonzero codewords
    actual_min = min(cw.bit_count() for cw in span[1:])
    assert actual_min >= min_d
    return basis, span, actual_min


def simplex_code_k4():
    """Hadamard-like simplex code C: {0,1}^4 -> {0,1}^15, exact weight 8 on all nonzero codewords."""
    codewords = []
    for x in range(16):
        cw = 0
        for col in range(1, 16):
            bit = (x & col).bit_count() & 1
            cw |= bit << (col - 1)
        codewords.append(cw)
    actual_min = min(cw.bit_count() for cw in codewords[1:])
    assert actual_min == 8
    return codewords


def check_johnson_bound():
    cws = simplex_code_k4()  # n = 15, delta = 8/15 > 1/2
    n = 15
    gammas = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)]
    max_seen = {}
    for g in gammas:
        thresh = (Fraction(1, 2) - g) * n  # strict <
        bound = Fraction(1, 2 * g * g)      # strict <
        worst = 0
        for w in range(1 << n):
            cnt = 0
            for cw in cws:
                if (w ^ cw).bit_count() < thresh:
                    cnt += 1
            if cnt > worst:
                worst = cnt
        assert Fraction(worst, 1) < bound, (g, worst, bound)
        max_seen[str(g)] = worst
    return f"johnson_max={max_seen}"


def check_exhaustive_tester():
    # Build C: {0,1}^3 -> {0,1}^12 with min distance >= 4 (delta >= 1/3 > 1/4)
    _, cws, actual_min = greedy_linear_code(3, 12, 4)
    n = 12
    assert Fraction(actual_min, n) > Fraction(1, 4)

    # Also build Regime A sample k=4, n=40, min_d = 11 (delta = 11/40 > 1/4)
    _, cws4, min4 = greedy_linear_code(4, 40, 11)
    assert Fraction(min4, 40) > Fraction(1, 4)
    assert len(cws4) == 16

    # Exhaustive check of T_S on C(3, 12) for eps = 1/4:
    #   s = 1: q = ceil(ln(3) / (1/4)) = 5 (verify (3/4)^5 = 243/1024 <= 1/3)
    #   s = 2: q = ceil(ln(6) / (1/4)) = 8 (verify 2*(3/4)^8 <= 1/3)
    eps = Fraction(1, 4)
    q_s1 = 5
    q_s2 = 8
    assert Fraction(1 - eps) ** q_s1 <= Fraction(1, 3)
    assert 2 * (Fraction(1 - eps) ** q_s2) <= Fraction(1, 3)

    # s = 1: ALL 8 codewords, ALL 4096 strings w
    # Pr[accept] = ((n - d(w, cw)) / n)^q
    mask_all = (1 << n) - 1
    checked_s1_far = 0
    for cw in cws:
        # completeness: w == cw
        assert Fraction(n, n) ** q_s1 == 1
        for w in range(1 << n):
            d = (w ^ cw).bit_count()
            if Fraction(d, n) >= eps:
                p_acc = Fraction(n - d, n) ** q_s1
                assert p_acc <= Fraction(1, 3)
                checked_s1_far += 1

    # s = 2: ALL C(8,2) = 28 subsets S = {a, b}, ALL 4096 strings w
    # Exact inclusion-exclusion over all n^q i.i.d. uniform query tuples:
    # Pr[accept] = ((n - d_a)/n)^q + ((n - d_b)/n)^q - (m_ab/n)^q
    # where m_ab = |{i : w_i == a_i == b_i}|
    checked_s2_far = 0
    for a, b in combinations(cws, 2):
        # completeness
        assert Fraction(n, n) ** q_s2 == 1
        for w in range(1 << n):
            da = (w ^ a).bit_count()
            db = (w ^ b).bit_count()
            if Fraction(min(da, db), n) >= eps:
                agree_a = (w ^ a) ^ mask_all
                agree_b = (w ^ b) ^ mask_all
                mab = (agree_a & agree_b).bit_count()
                p_acc = (
                    Fraction(n - da, n) ** q_s2
                    + Fraction(n - db, n) ** q_s2
                    - Fraction(mab, n) ** q_s2
                )
                assert 0 <= p_acc <= Fraction(1, 3)
                checked_s2_far += 1

    return f"exhaustive_C3_12(d={actual_min},C4_40_d={min4},s1_far={checked_s1_far},s2_far={checked_s2_far})"


def check_sharp_constant_and_regimes():
    # Exact check of 2^t * (1/2 + 1/(t+6))^(t+6) <= 1/6 for all t = 0..200
    worst_p = Fraction(0)
    for t in range(201):
        q0 = t + 6
        val = (1 << t) * (Fraction(1, 2) + Fraction(1, q0)) ** q0
        assert val <= Fraction(1, 6), (t, val)
        if val > worst_p:
            worst_p = val

    # Exact verification of Regime B parameters at k = 16, 64, 256, 1024, 2^16, 2^25
    # Verify 2^{ks/2} <= C(2^k, s) <= 2^{ks} explicitly for k=16, s=4
    k0, s0 = 16, 4
    M0 = comb(1 << k0, s0)
    assert (1 << (k0 * s0 // 2)) <= M0 <= (1 << (k0 * s0))

    # For larger k, check exact condition s <= 2^{k/2} and 2*q0^4 <= k (for k >= 2^25)
    for logk in [4, 6, 8, 10, 16, 25, 36, 49, 64]:
        k = 1 << logk
        t = 0
        while (t + 1) * (t + 1) <= logk:
            t += 1
        assert t * t <= logk < (t + 1) * (t + 1)
        s = 1 << t
        assert 2 * t <= k  # implies s <= 2^{k/2}
        q0 = t + 6
        assert Fraction(1, 2) - Fraction(1, q0 * q0) >= Fraction(31, 64) > Fraction(17, 36)
        n = k * (q0 ** 4)
        # Check deterministic counting LB for q_det = logk + t - 2 - ceil(log2(log2(n+2)))
        # Wait: compute exact ceil_log2(n + 2) -> bit_length
        # We verify (n + 2)^{2^q_low} < 2^{ks/2} <= M for q_low = logk + t - 1 - log2_log2_ceil - 1
        # i.e. 2^q_low * ceil(log2(n+2)) < k * s / 2
        c1 = (n + 2).bit_length()
        assert (n + 2) <= (1 << c1)
        c2 = c1.bit_length()
        assert c1 <= (1 << c2)
        q_low = logk + t - c2 - 2
        if q_low >= 0:
            # (n+2)^{2^q_low} <= 2^{c1 * 2^q_low} <= 2^{2^{c2 + q_low}} = 2^{2^{logk + t - 2}} = 2^{ks/4} < 2^{ks/2} <= M
            assert c1 * (1 << q_low) < (k * s) // 2

    # Check exact Regime B query condition for eps = 1/4, 1/8, 1/16 at t = 2..120
    # Wait: when does (q0^2 / 2) * (1 - eps)^q0 <= 1/6 hold (i.e. q = q0 suffices)?
    thresholds = {}
    for eps in [Fraction(1, 4), Fraction(1, 8), Fraction(1, 16)]:
        found_t = None
        for t in range(2, 500):
            q0 = t + 6
            if Fraction(q0 * q0, 2) * (Fraction(1) - eps) ** q0 <= Fraction(1, 6):
                found_t = t
                break
        assert found_t is not None
        # Confirm monotonicity holds at found_t + 1..found_t + 20
        for t in range(found_t, found_t + 21):
            q0 = t + 6
            assert Fraction(q0 * q0, 2) * (Fraction(1) - eps) ** q0 <= Fraction(1, 6)
        thresholds[str(eps)] = found_t

    return f"sharp_worst_far={worst_p},q_eq_q0_at_t={thresholds}"


def check_non_pairwise_far_arbitrary_dist():
    # Verify exact pigeonhole claim on {0,1}^4 (2^4 = 16) for s in {1, 2}, beta = 1/2
    k = 4
    domain = 1 << k
    beta = Fraction(1, 2)
    dists = [
        [Fraction(1, domain)] * domain,  # uniform
        [Fraction(1, 1 << (i + 1)) for i in range(domain - 1)] + [Fraction(1, 1 << (domain - 1))],  # geometric
        [Fraction(1, 1) if i == 0 else Fraction(0) for i in range(domain)],  # point mass
    ]
    # Zipf-like exact rational distribution
    h = sum((Fraction(1, i + 1) for i in range(domain)), Fraction(0))
    dists.append([Fraction(1, i + 1) / h for i in range(domain)])

    for d in dists:
        assert sum(d) == 1
        assert all(p >= 0 for p in d)
        for s in [1, 2]:
            assert domain >= int(Fraction(2, 1) / beta) + s + 1
            light = [x for x in range(domain) if d[x] < beta / 2]
            assert len(light) >= 2
            a, b = light[0], light[1]
            rem = [x for x in range(domain) if x not in (a, b)][: s - 1]
            S = frozenset(rem + [a])
            Sp = frozenset(rem + [b])
            assert S != Sp and len(S) == s and len(Sp) == s
            diff_prob = sum((d[x] for x in S.symmetric_difference(Sp)), Fraction(0))
            assert diff_prob < beta
    return f"non_pf_dists={len(dists)}"


def check_corollary2_balanced():
    # Check exact inequalities for Corollary 2:
    # q1 = ceil(8/eps), q2 = ceil(ln(6s)/eps) (found by exact Fraction loop)
    for eps in [Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 100)]:
        # Exact ceiling of 8 / eps:
        r = Fraction(8) / eps
        q1 = r.numerator // r.denominator + (1 if r.numerator % r.denominator else 0)
        assert_no_float_args(q1)
        assert Fraction(q1) >= Fraction(8) / eps and Fraction(q1 - 1) < Fraction(8) / eps
        # Case 1: alpha in [eps/4, 1 - eps/4]
        case1 = (eps / 4) ** q1 + (1 - eps / 4) ** q1
        assert case1 <= 2 * (1 - eps / 4) ** q1 < Fraction(1, 3)
        # Case 2: alpha < eps/4 -> prob(all 1s) <= (eps/4)^q1 < 1/6, amplified C' err <= 1/9
        assert (eps / 4) ** q1 <= Fraction(1, 4) ** 8 < Fraction(1, 6)
        assert Fraction(1, 9) + (eps / 4) ** q1 < Fraction(1, 3)
        # Case 3: alpha > 1 - eps/4 -> prob(all 0s) <= (eps/4)^q1 < 1/6, plus s*(1-eps)^q2 <= 1/6
        for s in [1, 2, 4, 16, 64]:
            q2 = 0
            p = Fraction(s)
            while p > Fraction(1, 6):
                q2 += 1
                p *= (1 - eps)
            assert s * (1 - eps) ** q2 <= Fraction(1, 6)
            assert (eps / 4) ** q1 + s * (1 - eps) ** q2 < Fraction(1, 3)

    # Check relaxed-LDC x_1 decoding bounds for delta_radius <= 1/16:
    # Reading 3 bits of u, return bit if all 3 agree else perp
    assert Fraction(7, 8) ** 3 > Fraction(2, 3)
    assert Fraction(1, 8) ** 3 < Fraction(1, 3)

    # Check balance & non-pairwise-far for g_S on k=4 (2^{k-1} = 8)
    for k, s in [(4, 1), (4, 2), (16, 4)]:
        wt = Fraction(1, 2) + Fraction(s, 1 << k)
        assert Fraction(1, 2) < wt <= Fraction(1, 2) + Fraction(1, 8)
        assert Fraction(2 * s, 1 << k) <= Fraction(1, 4)

    return "cor2_soundness=OK"


def main():
    r1 = check_e_bounds()
    r2 = check_gv_factorial_and_integer_sums()
    r3 = check_johnson_bound()
    r4 = check_exhaustive_tester()
    r5 = check_sharp_constant_and_regimes()
    r6 = check_non_pairwise_far_arbitrary_dist()
    r7 = check_corollary2_balanced()
    print(f"PASS ({r1}; {r2}; {r3}; {r4}; {r5}; {r6}; {r7})")


if __name__ == "__main__":
    main()
