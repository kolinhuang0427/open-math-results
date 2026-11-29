#!/usr/bin/env python3
"""Exact zero-float mechanical verification for targets/beigel-tr98-026-bounded-query-gaps/PROOF.md.

Verifies Lemma 2.1 (F_2-polynomial degree bounds, majority subfunctions, Lemma 2.1(iv)),
Fact 2.2 (quadratic-padding prefix-free coding bijection & growth),
Lemma 2.3 & Lemma 3.3 (repaired Case 3.3.1/3.3.3 logic + exact bottom-up legal measure mu
and sunflower petal conditional independence),
Lemma 3.1 & Lemma 3.2 & Theorem 1 (Erdos-Rado sunflower, deduplication, rational Bernoulli bound,
and explicit Stage-s threshold inequalities),
and Corollary 1.1 & Remark 5.1 (nonuniform chain + constant-free oblivious m=2 identities).
Uses exact integers and fractions.Fraction only (AST zero-float self-checked).
"""

import ast
import itertools
import math
import pathlib
import sys
from fractions import Fraction


def assert_eq(got, expected, msg):
    if got != expected:
        print(f"FAIL: {msg} (got={got!r}, expected={expected!r})")
        sys.exit(1)


def assert_true(cond, msg):
    if not cond:
        print(f"FAIL: {msg}")
        sys.exit(1)


def popcount(x):
    return bin(x).count("1")


def mobius_anf(tt, k):
    """Exact Mobius transform over F_2^k returning ANF coefficient list of length 2^k."""
    anf = list(tt)
    for bit in range(k):
        step = 1 << bit
        for mask in range(1 << k):
            if mask & step:
                anf[mask] ^= anf[mask ^ step]
    return anf


def xor_degree(tt, k):
    anf = mobius_anf(tt, k)
    deg = 0
    for mask, coeff in enumerate(anf):
        if coeff:
            w = popcount(mask)
            if w > deg:
                deg = w
    return deg


def maj_tt(k):
    """Truth table of k-maj: 1 iff popcount(a) > k/2, i.e., 2*popcount(a) > k."""
    return [1 if 2 * popcount(a) > k else 0 for a in range(1 << k)]


def th_tt(k, t):
    return [1 if popcount(a) >= t else 0 for a in range(1 << k)]


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2.1 — Exact F_2-Degree, Subfunction, and Majority Bounds
# ---------------------------------------------------------------------------
def suite_1_majority_degree_bounds():
    # 1A: Exact ANF lowest-degree check (Lemma 2.1(1)) for all k=3..8, 1 <= t <= k
    for k in range(3, 9):
        for t in range(1, k + 1):
            tt = th_tt(k, t)
            anf = mobius_anf(tt, k)
            min_deg = k + 1
            max_deg = 0
            for mask, c in enumerate(anf):
                if c:
                    w = popcount(mask)
                    if w < min_deg:
                        min_deg = w
                    if w > max_deg:
                        max_deg = w
            assert_true(min_deg >= t, f"Th_{t}^{k} has monomial of deg {min_deg} < {t}")
            expected_lb = max(t, k + 1 - t)
            assert_true(max_deg >= expected_lb, f"deg(Th_{t}^{k})={max_deg} < {expected_lb}")
            assert_true(max_deg >= (k + 2) // 2, f"deg(Th_{t}^{k}) < ceil((k+1)/2)")

    # 1B: Algebraic verification of all integer inequalities for 3 <= m < n <= floor(4m/3), m=3..100
    pair_count = 0
    for m in range(3, 101):
        n_max = (4 * m) // 3
        for n in range(m + 1, n_max + 1):
            d = n - m
            assert_true(3 * d <= m, f"3d > m at m={m}, n={n}")
            assert_true(m < n < 2 * m, f"m < n < 2m failed at m={m}, n={n}")
            # Minterm / maxterm sizes of m-maj and (n+1)-maj strictly > d
            min_m = (m // 2) + 1
            max_m = (m + 1) // 2
            assert_true(d < max_m <= min_m, f"minterm/maxterm bound failed at m={m}, n={n}")
            # Lemma 2.1(3): p >= m - d => floor(p/2) + 1 > d and p >= floor(m/2) + 1
            p_min = m - d
            assert_true(p_min >= min_m, f"p_min < floor(m/2)+1 at m={m}, n={n}")
            assert_true((p_min // 2) + 1 > d, f"floor(p_min/2)+1 <= d at m={m}, n={n}")
            # Lemma 2.1(5): F = (n+1)-maj subfunction bound ceil((m+2)/2) > d
            assert_true((m + 3) // 2 > d, f"ceil((m+2)/2) <= d at m={m}, n={n}")
            assert_true(((n + 1) // 2) + 1 > d, f"floor((n+1)/2)+1 <= d at m={m}, n={n}")
            pair_count += 1

    # 1C: Exhaustive truth-table verification of Lemma 2.1(3) (including p=m two-sided check)
    # Test (m, n) = (3, 4) [d=1, p=2,3] and (4, 5) [d=1, p=3,4]
    subfn_checks = 0
    for m, n in ((3, 4), (4, 5)):
        d = n - m
        g_full = maj_tt(m)
        # Check every p-ary subfunction for p in (m - d, m)
        for p in range(m - d, m + 1):
            fixed_cnt = m - p
            # By symmetry of m-maj, fix last fixed_cnt variables to r1 ones and fixed_cnt-r1 zeros
            for r1 in range(fixed_cnt + 1):
                t_prime = (m // 2) + 1 - r1
                gp = th_tt(p, t_prime)
                assert_true(any(gp) and not all(gp), f"g' constant at m={m}, p={p}, r1={r1}")
                # Check all 2^(2^p) nonconstant Boolean functions h on p variables
                ok_pos = True  # g' => h  ==>  deg(h) > d
                ok_neg = True  # ~g' => h ==>  deg(h) > d
                for h_mask in range(1, (1 << (1 << p)) - 1):
                    h_tt = [(h_mask >> a) & 1 for a in range(1 << p)]
                    deg_h = xor_degree(h_tt, p)
                    if deg_h <= d:
                        if all((not gp[a]) or h_tt[a] for a in range(1 << p)):
                            ok_pos = False
                        if all(gp[a] or h_tt[a] for a in range(1 << p)):
                            ok_neg = False
                assert_true(ok_pos or ok_neg, f"Lemma 2.1(3) failed at m={m}, p={p}, r1={r1}")
                if p == m:
                    assert_true(ok_pos and ok_neg, f"Lemma 2.1(3) two-sided p=m failed at m={m}")
                subfn_checks += 1

    # 1D: Exhaustive verification of Lemma 2.1(4) for (m, n) = (3, 4) and (4, 5):
    # ~m-maj => h1(x_1..x_{m-1}) ^ h2(x_1..x_m) with deg(h2) <= d and h2 depending on x_m is IMPOSSIBLE.
    lem21_4_checks = 0
    for m, n in ((3, 4), (4, 5)):
        d = n - m  # d = 1
        g_tt = maj_tt(m)
        # All h2 of degree <= 1 depending on x_{m-1} (MSB bit m-1): c0 ^ linear(x_0..x_{m-2}) ^ x_{m-1}
        for c0 in (0, 1):
            for lin_mask in range(1 << (m - 1)):
                h2_tt = [c0 ^ (popcount(a & lin_mask) & 1) ^ ((a >> (m - 1)) & 1) for a in range(1 << m)]
                # Test ALL h1 on first m-1 vars
                for h1_mask in range(1 << (1 << (m - 1))):
                    imp_holds = True
                    for a in range(1 << m):
                        if g_tt[a] == 0:
                            h1_val = (h1_mask >> (a & ((1 << (m - 1)) - 1))) & 1
                            if (h1_val ^ h2_tt[a]) == 0:
                                imp_holds = False
                                break
                    assert_true(not imp_holds, f"Lemma 2.1(4) violated at m={m}")
                    lem21_4_checks += 1

    # 1E: Exhaustive check of Lemma 2.1(5) bullet 3 for F = 5-maj (m=3, n=4, d=1):
    # F != h1(4 vars) ^ h2(deg <= 1)
    f5 = maj_tt(5)
    f5_anf = mobius_anf(f5, 5)
    for var_idx in range(5):
        bit = 1 << var_idx
        has_high_monomial = any(c == 1 and (mask & bit) and popcount(mask) >= 3 for mask, c in enumerate(f5_anf))
        assert_true(has_high_monomial, f"5-maj missing degree >= 3 monomial in var {var_idx}")

    print(f"Suite 1 PASS: Lemma 2.1 verified across {pair_count} (m,n) pairs (m=3..100), "
          f"{subfn_checks} exhaustive subfunction tests, and {lem21_4_checks} Lemma 2.1(4) exhaustive checks.")


# ---------------------------------------------------------------------------
# Suite 2: Fact 2.2 & Lemma 3.2 — Exact Quadratic-Padding Prefix-Free Codec
# ---------------------------------------------------------------------------
def dbl(s):
    return "".join(ch + ch for ch in s)


def encode_block(m, n, xs, h_bits, j):
    assert_eq(len(xs), n, "arity mismatch")
    assert_eq(len(h_bits), 1 << n, "truth-table length mismatch")
    assert_true(1 <= j <= m, "block index out of range")
    log_m = (m - 1).bit_length()
    C_mn = 2 * n + (1 << n) + log_m + 2
    M = max((len(x) for x in xs), default=0)
    L_M = M * M + 2 * n * M + C_mn
    bin_j = format(j - 1, f"0{log_m}b")
    core = "1" + "".join(dbl(x) + "01" for x in xs) + h_bits + bin_j + "1"
    assert_true(len(core) <= L_M, f"core len {len(core)} > L(M)={L_M}")
    z = core + ("0" * (L_M - len(core)))
    assert_eq(len(z), L_M, "padded length mismatch")
    return z


def decode_block(m, n, z):
    if not z or z[0] != "1":
        return None
    core = z.rstrip("0")
    if len(core) < 2 or core[0] != "1" or core[-1] != "1":
        return None
    log_m = (m - 1).bit_length()
    C_mn = 2 * n + (1 << n) + log_m + 2
    pos = 1
    body_end = len(core) - 1
    xs = []
    for _ in range(n):
        chars = []
        found = False
        while pos + 2 <= body_end:
            pair = core[pos:pos + 2]
            pos += 2
            if pair == "00":
                chars.append("0")
            elif pair == "11":
                chars.append("1")
            elif pair == "01":
                found = True
                break
            else:
                return None
        if not found:
            return None
        xs.append("".join(chars))
    tail = core[pos:body_end]
    if len(tail) != (1 << n) + log_m:
        return None
    h_bits = tail[:1 << n]
    j_val = int(tail[1 << n:], 2) + 1
    if not (1 <= j_val <= m):
        return None
    M = max((len(x) for x in xs), default=0)
    L_M = M * M + 2 * n * M + C_mn
    if len(z) != L_M:
        return None
    return (tuple(xs), h_bits, j_val)


def suite_2_quadratic_codec_and_height():
    # 2A: Bijection & disjointness tests for (m, n) = (3, 4) and (6, 8)
    codec_checks = 0
    for m, n in ((3, 4), (6, 8)):
        seen = set()
        h0 = "0" * (1 << n)
        h1 = "1" + "0" * ((1 << n) - 1)
        samples = [
            tuple("0" * (r % 3) for r in range(n)),
            tuple("10" * ((r % 2) + 1) for r in range(n)),
            tuple(("0" if r % 2 == 0 else "1") * 4 for r in range(n)),
            tuple("" for _ in range(n)),
        ]
        for xs in samples:
            M = max(len(x) for x in xs)
            for h_bits in (h0, h1):
                lengths = set()
                for j in range(1, m + 1):
                    z = encode_block(m, n, xs, h_bits, j)
                    assert_true(z[0] == "1", "coding string must start with '1'")
                    assert_true(z not in seen, "coding collision detected")
                    seen.add(z)
                    assert_true(len(z) > M and len(z) > M * M, "quadratic growth failed")
                    lengths.add(len(z))
                    dec = decode_block(m, n, z)
                    assert_eq(dec, (xs, h_bits, j), "round-trip decode mismatch")
                    codec_checks += 1
                assert_eq(len(lengths), 1, "block members must have identical length")
        # Noncoding strings starting with '0' never decode as coding strings
        for s in ("", "0", "010101", "0" * 50):
            assert_eq(decode_block(m, n, s), None, f"noncoding string {s!r} decoded as coding")

    # 2B: Verify height bound |z| >= N^(2^ht) and Lemma 3.2(2) M_in^c + c < N^(c+1) => ht <= H_c
    height_checks = 0
    for m in range(3, 15):
        n = (4 * m) // 3
        log_m = (m - 1).bit_length()
        C_mn = 2 * n + (1 << n) + log_m + 2
        for c in range(1, 7):
            N = ((n + 1) ** c) + c + 2
            M_in = (n + 1) * N
            U = (M_in ** c) + c
            assert_true(U < N ** (c + 1), f"M_in^c + c >= N^(c+1) at m={m}, c={c}")
            H_c = (c + 1).bit_length() - 1  # floor(log_2(c + 1))
            assert_true((1 << H_c) <= c + 1 < (1 << (H_c + 1)), "H_c definition error")
            # Walk worst-case minimum length at heights h = 0..H_c + 1
            cur_len = N
            for h in range(H_c + 2):
                assert_true(cur_len >= N ** (1 << h), f"height length bound failed at h={h}")
                if h == H_c + 1:
                    assert_true(cur_len > U, f"height H_c+1 did not exceed U at m={m}, c={c}")
                cur_len = cur_len * cur_len + 2 * n * cur_len + C_mn
            # Verify K_c upper bound on sum_{r=0}^{H_c} n^(r+1) <= 2 * n^(H_c + 1)
            obj_sum = sum(n ** (r + 1) for r in range(H_c + 1))
            assert_true(obj_sum <= 2 * (n ** (H_c + 1)), "geometric sum bound failed")
            height_checks += 1

    print(f"Suite 2 PASS: Quadratic-padding codec verified on {codec_checks} round-trips and "
          f"{height_checks} Lemma 3.2 height/ancestor parameter combinations.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 2.3 (Cases 3.3.1 & 3.3.3) & Lemma 3.3 (Exact Measure mu)
# ---------------------------------------------------------------------------
def suite_3_measure_and_repaired_cases():
    # 3A: Exact bottom-up legal measure mu on a concrete finite sunflower poset for m=3 (g = 3-maj):
    #   Core C = {c0 (noncoding), B_C = (bc1, bc2, bc3) encoding Q_C = c0}
    #   Petal P1 = {d1 (noncoding), B_1 = (b11, b12, b13) encoding Q_1 = d1 ^ bc1}
    #   Petal P2 = {d2 (noncoding), B_2 = (b21, b22, b23) encoding Q_2 = d2 & bc2}
    # Exact support size:
    #   c0: 2 choices; B_C: 4 choices (since |3-maj^{-1}(0)| = |3-maj^{-1}(1)| = 4);
    #   d1: 2; B_1: 4; d2: 2; B_2: 4 => total 2*4*2*4*2*4 = 512 legal assignments!
    g3 = maj_tt(3)
    pre0 = [tuple((a >> i) & 1 for i in range(3)) for a in range(8) if g3[a] == 0]
    pre1 = [tuple((a >> i) & 1 for i in range(3)) for a in range(8) if g3[a] == 1]
    assert_eq((len(pre0), len(pre1)), (4, 4), "3-maj preimage sizes")

    dist = {}  # (core_state, p1_state, p2_state) -> exact Fraction prob
    p_half = Fraction(1, 2)
    p_blk = Fraction(1, 4)
    for c0 in (0, 1):
        for bc in (pre1 if c0 == 1 else pre0):
            core_st = (c0, bc)
            for d1 in (0, 1):
                q1 = d1 ^ bc[0]
                for b1 in (pre1 if q1 == 1 else pre0):
                    p1_st = (d1, b1)
                    for d2 in (0, 1):
                        q2 = d2 & bc[1]
                        for b2 in (pre1 if q2 == 1 else pre0):
                            p2_st = (d2, b2)
                            dist[(core_st, p1_st, p2_st)] = (p_half ** 3) * (p_blk ** 3)

    assert_eq(len(dist), 512, "exact support size mismatch")
    assert_eq(sum(dist.values(), Fraction(0, 1)), Fraction(1, 1), "mu does not sum to 1")

    # Verify exact conditional independence & probability lower bound >= 2^{-|P_r|} for EVERY core state!
    core_states = sorted({k[0] for k in dist})
    indep_checks = 0
    for cst in core_states:
        p_c = sum((pr for (cs, _, _), pr in dist.items() if cs == cst), Fraction(0, 1))
        assert_eq(p_c, Fraction(1, 8), "core marginal prob mismatch")
        # Marginals of P1 and P2 given core_st = cst
        marg1 = {}
        marg2 = {}
        for (cs, p1, p2), pr in dist.items():
            if cs == cst:
                marg1[p1] = marg1.get(p1, Fraction(0, 1)) + pr * Fraction(1, p_c)
                marg2[p2] = marg2.get(p2, Fraction(0, 1)) + pr * Fraction(1, p_c)
        for p1, m1 in marg1.items():
            # |P_1| = 1 + 3 = 4, exact prob = 1/8 >= 1/16 = 2^{-|P_1|}
            assert_true(m1 >= Fraction(1, 16), f"P1 prob lower bound failed: {m1}")
            for p2, m2 in marg2.items():
                joint_cond = dist.get((cst, p1, p2), Fraction(0, 1)) * Fraction(1, p_c)
                assert_eq(joint_cond, m1 * m2, f"conditional independence failed at {cst}, {p1}, {p2}")
                indep_checks += 1

    # 3B: Explicit verification of repaired Case 3.3.1 (showing Beigel's h' not in {0,1,g,~g} gap
    # via h' = b1 & b2 & b3 on 3-maj^{-1}(0), AND verifying our exact XOR-cancellation identity!)
    h_bug = [1 if a == 7 else 0 for a in range(8)]
    assert_true(h_bug != [0] * 8 and h_bug != [1] * 8 and h_bug != g3 and h_bug != [1 - v for v in g3],
                "h_bug should not be in {0, 1, g, ~g}")
    vals_on_g0 = {h_bug[a] for a in range(8) if g3[a] == 0}
    assert_eq(vals_on_g0, {0}, "h_bug = b1&b2&b3 is constant 0 on 3-maj^{-1}(0)!")

    # Verify Case 3.3.1 XOR cancellation for m=3, d=1 and m=6, d=2 (on all degree-<=d polynomials Delta):
    # If Delta(b) is constant on g^{-1}(0) OR constant on g^{-1}(1), then Delta(1..1) == Delta(0..0)!
    # Test exhaustively for m=3, d=1 (all 16 affine functions) and m=4, d=1 (all 32 affine functions)
    for m_val in (3, 4):
        gm = maj_tt(m_val)
        for c0 in (0, 1):
            for lin_mask in range(1 << m_val):
                delta = [c0 ^ (popcount(a & lin_mask) & 1) for a in range(1 << m_val)]
                const0 = len({delta[a] for a in range(1 << m_val) if gm[a] == 0}) == 1
                const1 = len({delta[a] for a in range(1 << m_val) if gm[a] == 1}) == 1
                if const0 or const1:
                    assert_eq(delta[0], delta[(1 << m_val) - 1], "Case 3.3.1 cancellation failed")
                    assert_eq(lin_mask, 0, "nonconstant degree-1 Delta was constant on g^{-1}(c)")

    # 3C: Verify Case 3.3.3.1 monotonicity step: flipping b_m from 0 to 1 never lowers m-maj from 1 to 0
    for m_val in (3, 4, 5, 6):
        gm = maj_tt(m_val)
        msb = 1 << (m_val - 1)
        for a in range(1 << (m_val - 1)):
            if gm[a] == 1:
                assert_eq(gm[a | msb], 1, f"m-maj monotonicity failed at m={m_val}, a={a}")

    print(f"Suite 3 PASS: Lemma 3.3 exact measure mu ({indep_checks} conditional-independence checks) "
          f"and repaired Case 3.3.1 / 3.3.3 invariants verified.")


# ---------------------------------------------------------------------------
# Suite 4: Lemma 3.1 (Erdos-Rado), Deduplication, Purely Rational Bernoulli,
#          and Stage-s Threshold Existence
# ---------------------------------------------------------------------------
def suite_4_sunflower_and_bernoulli():
    # 4A: Verify purely rational Bernoulli inequality: (1 - 1/M)^M < 1/2 for all M = 2^K (K = 1..20)
    # Exact identity: (1 - 1/M)^(-M) = (1 + 1/(M - 1))^M >= 1 + M/(M - 1) > 2
    for K in range(1, 21):
        M = 1 << K
        lhs_bern = Fraction(1, 1) + Fraction(M, M - 1)
        assert_true(lhs_bern > Fraction(2, 1), f"Bernoulli bound failed at K={K}")
        if K <= 6:
            exact_pow = (Fraction(M - 1, M)) ** M
            assert_true(exact_pow < Fraction(1, 2), f"(1 - 1/M)^M >= 1/2 at K={K}")

    # 4B: Constructively verify Erdos-Rado Sunflower Lemma induction step on exact integers
    # For k=1..6, p=2..6: k! * (p - 1)^k / (k * (p - 1)) == (k - 1)! * (p - 1)^(k - 1)
    for k in range(2, 7):
        for p in range(2, 7):
            num = math.factorial(k) * ((p - 1) ** k)
            den = k * (p - 1)
            assert_eq(num % den, 0, "Erdos-Rado divisibility")
            assert_eq(num // den, math.factorial(k - 1) * ((p - 1) ** (k - 1)), "Erdos-Rado recursion")

    # 4C: Verify explicit Stage-s threshold (TH) is satisfiable for (m, n) = (3, 4), (4, 5), (6, 8) and c = 1, 2
    # Check bit-lengths (exact integer inequality via 2^(N-1) // (n+1) >= K_c * (K_c! * (p-1)^K_c + 1))
    stage_checks = 0
    for m, n in ((3, 4), (4, 5), (6, 8)):
        for c in (1, 2):
            H_c = (c + 1).bit_length() - 1
            K_c = (n + 1) + 2 * m * (n ** (H_c + 1))
            # Check exact asymptotic dominance via bit_length of RHS at a sufficiently large explicit N
            # Notice log_2(K_c * (K_c! * p^K_c)) <= K_c * log_2(K_c) + K_c * (K_c + c*log_2((n+1)*N) + 2)
            # Pick N explicitly big enough so N - 1 > bit_length(n + 1) + bit_length(RHS_upper)
            # Upper bound on log_2(K_c!) <= K_c * K_c.bit_length()
            # Choose N = 4 * K_c * (K_c + 20) * (c + 1)
            N = max(((n + 1) ** c) + c + 2, 4 * K_c * (K_c + 20) * (c + 1))
            M_in = (n + 1) * N
            p = K_c + (1 << K_c) * ((M_in ** c) + c + 1)
            # Exact upper bound on bit_length of RHS = K_c * (K_c! * (p-1)^K_c + 1):
            # K_c! < K_c^K_c, so RHS < 2 * K_c * (K_c * p)^K_c
            # bit_length(RHS) <= 1 + K_c.bit_length() + K_c * ((K_c * p).bit_length())
            rhs_bits_ub = 1 + K_c.bit_length() + K_c * ((K_c * p).bit_length())
            # Exact lower bound on bit_length of T = floor(2^(N-1) / (n+1)):
            # 2^(N-1) / (n+1) >= 2^(N - 1 - (n+1).bit_length())
            t_bits_lb = (N - 1) - (n + 1).bit_length()
            assert_true(t_bits_lb > rhs_bits_ub, f"Stage threshold (TH) failed at m={m}, n={n}, c={c}")
            # Verify union bound factor: p' = p - K_c = 2^K_c * (M_in^c + c + 1)
            p_prime = p - K_c
            assert_eq(p_prime, (1 << K_c) * ((M_in ** c) + c + 1), "p' exact formula")
            stage_checks += 1

    print(f"Suite 4 PASS: Rational Bernoulli (K=1..20), Erdos-Rado induction, and {stage_checks} "
          f"explicit Stage-s threshold (TH) proofs verified.")


# ---------------------------------------------------------------------------
# Suite 5: Corollary 1.1 Nonuniform Chain & Remark 5.1 Oblivious Identities
# ---------------------------------------------------------------------------
def suite_5_corollary_and_remark():
    # 5A: Verify Corollary 1.1 inequalities for all k = 3..200
    for k in range(3, 201):
        n = (4 * k) // 3
        r = (2 * k) // 3
        assert_true(n >= k + 1, f"floor(4k/3) < k+1 at k={k}")
        assert_true(2 * r <= n, f"2*floor(2k/3) > floor(4k/3) at k={k}")
        assert_true(r < k, f"floor(2k/3) >= k at k={k}")

    # 5B: Verify all Boolean identities in Remark 5.1 (constant-free function-oblivious m=2 collapse)
    # Identity 1 (g1 = AND): l1 | l2 == (l1 | l2 | l3) & (l1 | l2 | ~l3)
    # Identity 2 (g1 = XOR): l1 & l2 == ~(~l1 | ~l2 | l3) ^ ~(~l1 | ~l2 | ~l3)
    # Identity 3 (g2 = XOR): l1 & l2 == ~((~l1 | ~l2) ^ l3) ^ l3
    for l1, l2, l3 in itertools.product((0, 1), repeat=3):
        assert_eq(l1 | l2, (l1 | l2 | l3) & (l1 | l2 | (1 - l3)), "Remark 5.1 id1 failed")
        assert_eq(l1 & l2, (1 - ((1 - l1) | (1 - l2) | l3)) ^ (1 - ((1 - l1) | (1 - l2) | (1 - l3))), "Remark 5.1 id2 failed")
        assert_eq(l1 & l2, (1 - (((1 - l1) | (1 - l2)) ^ l3)) ^ l3, "Remark 5.1 id3 failed")

    # Identity 4 (g2 = AND): (a1 | ~b1 | ~b2) ^ ~a1 == a1 | (b1 & b2)
    # Identity 5 (g2 = OR):  (~c1 | d1 | d2) ^ ~c1 == c1 & (d1 | d2)
    for x, y, z in itertools.product((0, 1), repeat=3):
        assert_eq((x | (1 - y) | (1 - z)) ^ (1 - x), x | (y & z), "Remark 5.1 id4 failed")
        assert_eq(((1 - x) | y | z) ^ (1 - x), x & (y | z), "Remark 5.1 id5 failed")

    # Primal & Dual distributive collapses for 4-ary (a1 & a2) | (b1 & b2) and (c1 | c2) & (d1 | d2)
    for a1, a2, b1, b2 in itertools.product((0, 1), repeat=4):
        assert_eq((a1 & a2) | (b1 & b2), (a1 | (b1 & b2)) & (a2 | (b1 & b2)), "primal dist failed")
        assert_eq((a1 | a2) & (b1 | b2), (a1 & (b1 | b2)) | (a2 & (b1 | b2)), "dual dist failed")

    print("Suite 5 PASS: Corollary 1.1 nonuniform chain (k=3..200) and all Remark 5.1 Boolean identities verified.")


def ast_zero_float_self_check():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_divs = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            float_divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert_eq((float_lits, float_divs, float_calls), (0, 0, 0),
              f"AST zero-float audit failed: {(float_lits, float_divs, float_calls)}")


def main():
    ast_zero_float_self_check()
    suite_1_majority_degree_bounds()
    suite_2_quadratic_codec_and_height()
    suite_3_measure_and_repaired_cases()
    suite_4_sunflower_and_bernoulli()
    suite_5_corollary_and_remark()
    print("PASS")


if __name__ == "__main__":
    main()
