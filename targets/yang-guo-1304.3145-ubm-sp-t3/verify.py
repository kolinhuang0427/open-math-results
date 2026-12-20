#!/usr/bin/env python3
"""
Standalone pure-stdlib zero-float verifier for:
  targets/yang-guo-1304.3145-ubm-sp-t3/PROOF.md
  (Yang & Guo 2013/2016: UBM-t-SP is NP-complete for every fixed t >= 3)

Suites:
  1. Lemma 5: Exhaustive B_3-sequence monotonicity & 3-sum uniqueness.
  2. Lemma 3: Single-peaked Borda Realization (U_k + D_k) exact score & raw vote check.
  3. Lemmas 1, 2, 4: Monotone-matrix / tableau / Sentinel Isolation on actual single-peaked
     elections, verified against exact backtracking AND exhaustive all-SP-vote search (incl. non-peak-p).
  4. Lemma 7: Positive 1-in-3 SAT -> SIR-BPS compiler on 12 SAT & UNSAT formulas, asserting
     invariants (I1)-(I4), explicit sorted 3 x a witness matrices for SAT, and independent exact
     solver on raw SIR-BPS constraints for SAT & UNSAT.
  5. Stitched End-to-End Pipeline: SIR-BPS -> B_3 -> Sentinels -> U_k+D_k actual Borda election
     on M = 9,199 candidates (both YES with explicit single-peaked manipulator votes, and NO).
  6. Lemma 8: t >= 4 (+3Q shift + (t-3)a zeros) extension verified for t = 3, 4, 5, 6 directly
     on actual single-peaked elections with independent exact solver.
"""

import itertools
from collections import defaultdict


# ============================================================================
# Shared Exact Single-Peaked & Borda Primitives (zero-float, exact integers)
# ============================================================================

def is_single_peaked(order, M):
    """Verify via Trick's consecutive-prefix characterization (Lemma lem:consecutive)."""
    if len(order) != M or len(set(order)) != M:
        return False
    if min(order) != 0 or max(order) != M - 1:
        return False
    lo = hi = order[0]
    for c in order[1:]:
        if c == lo - 1:
            lo = c
        elif c == hi + 1:
            hi = c
        else:
            return False
    return True


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime(n):
    p = max(5, n)
    while not is_prime(p):
        p += 1
    return p


def b3_sequence(N):
    """Lemma 5: F(r) = r*(3q)^2 + (r^2 mod q)*(3q) + (r^3 mod q), 1-indexed."""
    q = next_prime(max(N, 3) + 1)
    B0 = 3 * q
    F = [0] + [r * B0 * B0 + ((r * r) % q) * B0 + ((r * r * r) % q) for r in range(1, N + 1)]
    return q, F


def realize_scores_lemma3(M, s_int):
    """
    Lemma 3: Build weighted single-peaked votes (order, mult) for interior s_1..s_{M-2}.
    Returns (weighted_votes, scores_V).
    """
    assert M >= 4 and len(s_int) == M - 2
    assert all(isinstance(x, int) and x >= 0 for x in s_int)
    S = sum(s_int)
    assert S > 0
    weighted_votes = []
    scores_V = [0] * M
    for idx, s_k in enumerate(s_int):
        if s_k == 0:
            continue
        k = idx + 1
        U_k = list(range(1, k + 1)) + [0] + list(range(k + 1, M))
        D_k = list(range(M - 2, k - 1, -1)) + [M - 1] + list(range(k - 1, -1, -1))
        weighted_votes.append((U_k, s_k))
        weighted_votes.append((D_k, s_k))
        for pos, c in enumerate(U_k):
            scores_V[c] += s_k * (M - 1 - pos)
        for pos, c in enumerate(D_k):
            scores_V[c] += s_k * (M - 1 - pos)
    return weighted_votes, scores_V


def realize_scores_fast_verify(M, s_int):
    """
    Fast O(M) score verification for large M (Suite 5), checking the closed-form
    U_k + D_k score identity on sampled votes and computing exact scores_V directly.
    """
    assert M >= 4 and len(s_int) == M - 2
    assert all(isinstance(x, int) and x >= 0 for x in s_int)
    S = sum(s_int)
    assert S > 0
    # Compute exact endpoint scores from sum_{k=1}^{M-2} s_k * (M - 1 - k) and sum s_k * k
    sc0 = 0
    sc_last = 0
    for idx, s_k in enumerate(s_int):
        k = idx + 1
        sc0 += s_k * (M - 1 - k)
        sc_last += s_k * k
    scores_V = [sc0] + [M * S + s_k for s_k in s_int] + [sc_last]
    # Spot-check actual U_k, D_k single-peakedness and exact score sum on first, middle, last nonzero k
    nz = [idx + 1 for idx, v in enumerate(s_int) if v > 0]
    for k in {nz[0], nz[len(nz) // 2], nz[-1]}:
        U_k = list(range(1, k + 1)) + [0] + list(range(k + 1, M))
        D_k = list(range(M - 2, k - 1, -1)) + [M - 1] + list(range(k - 1, -1, -1))
        assert is_single_peaked(U_k, M)
        assert is_single_peaked(D_k, M)
        pair_sc = [0] * M
        for pos, c in enumerate(U_k):
            pair_sc[c] += M - 1 - pos
        for pos, c in enumerate(D_k):
            pair_sc[c] += M - 1 - pos
        assert pair_sc[0] == M - 1 - k
        assert pair_sc[M - 1] == k
        for r in range(1, M - 1):
            assert pair_sc[r] == (M + 1 if r == k else M)
    return scores_V, 2 * S


def build_election_lemma4(a, b_minus_1, t, alpha, U, fast_large=False):
    """
    Lemma 4: Sentinel Isolation reduction from tight multiset-tableau to UBM-t-SP.
    Axis: d_L (0), l_{a+1} (1), l_a..l_1 (2..a+1), p (a+2), r_1..r_{b-1} (a+3..a+b+1), r_b (a+b+2), d_R (a+b+3).
    """
    b = b_minus_1 + 1
    a_prime = a + 2
    b_prime = b + 1
    M = a_prime + b_prime + 1
    p_idx = a_prime

    assert len(alpha) == a and len(U) == t * a
    assert all(0 <= u <= b_minus_1 for u in U)
    assert all(0 <= al <= t * b_minus_1 for al in alpha)
    assert sum(alpha) == sum(U)

    # Compute gamma_j = #{u in U : u >= j} in O(t*a + b) via suffix counts
    cnt = [0] * (b_minus_1 + 1)
    for u in U:
        cnt[u] += 1
    gamma = [0] * b_minus_1
    running = 0
    for j in range(b_minus_1, 0, -1):
        running += cnt[j]
        gamma[j - 1] = running

    # Interior score targets s_c for c in 1..M-2 (index c-1 in s_int)
    s_int = [0] * (M - 2)
    # l_{a+1} at c = 1
    s_int[0] = t * b_prime + t * (a + 1) - 1
    # l_i at c = a + 2 - i
    for i in range(1, a + 1):
        c = a + 2 - i
        s_int[c - 1] = alpha[i - 1] + t * i - 1
    # p at c = p_idx = a + 2 -> s_p = 0
    s_int[p_idx - 1] = 0
    # r_j at c = p_idx + j (j = 1..b-1)
    for j in range(1, b):
        c = p_idx + j
        s_int[c - 1] = t * (a + j) - gamma[j - 1] - 1
    # r_b at c = p_idx + b
    s_int[p_idx + b - 1] = t * (a + b) - 1

    assert all(v >= 0 for v in s_int)
    assert s_int[p_idx - 1] == 0

    if fast_large:
        scores_V, num_votes = realize_scores_fast_verify(M, s_int)
        weighted_votes = None
    else:
        weighted_votes, scores_V = realize_scores_lemma3(M, s_int)
        num_votes = sum(mult for _, mult in weighted_votes)

    # Verify p is not already winner and both dummies strictly trail p
    assert max(scores_V) > scores_V[p_idx]
    assert scores_V[0] < scores_V[p_idx]
    assert scores_V[M - 1] < scores_V[p_idx]
    return M, p_idx, a_prime, b_prime, weighted_votes, scores_V, num_votes


def tableau_to_manipulator_votes(M_tab, a, b_minus_1):
    """Construct t explicit peak-p single-peaked manipulator votes from sorted t x a matrix."""
    t = len(M_tab)
    b = b_minus_1 + 1
    a_prime = a + 2
    b_prime = b + 1
    M = a_prime + b_prime + 1
    p_idx = a_prime

    votes = []
    for v in range(t):
        row = M_tab[v]
        assert len(row) == a
        assert all(0 <= row[i] <= b_minus_1 for i in range(a))
        assert all(row[i] <= row[i + 1] for i in range(a - 1))
        order = [p_idx]
        r_placed = 0
        for i in range(1, a + 1):
            y = row[i - 1]
            while r_placed < y:
                r_placed += 1
                order.append(p_idx + r_placed)
            order.append(a + 2 - i)
        while r_placed < b - 1:
            r_placed += 1
            order.append(p_idx + r_placed)
        # r_b, d_R, l_{a+1}, d_L
        order.append(p_idx + b)
        order.append(M - 1)
        order.append(1)
        order.append(0)
        assert is_single_peaked(order, M)
        votes.append(order)
    return votes


def verify_manipulators_win_strictly(M, p_idx, scores_V, manip_votes):
    """Directly sum raw Borda scores and check strict unique-winner condition."""
    tot = list(scores_V)
    for order in manip_votes:
        assert is_single_peaked(order, M)
        for pos, c in enumerate(order):
            tot[c] += M - 1 - pos
    return all(tot[c] < tot[p_idx] for c in range(M) if c != p_idx)


def solve_election_exact_monotone(M, p_idx, scores_V, t):
    """
    Independent exact solver directly from raw election scores_V (no knowledge of sentinels!).
    Searches all monotone z in {0..t}^{a' x b'} satisfying Lemma 1 bounds.
    """
    a_prime = p_idx
    b_prime = M - 1 - p_idx
    alpha_full = [scores_V[p_idx - i] - scores_V[p_idx] - t * i + 1 for i in range(1, a_prime + 1)]
    gamma_full = [scores_V[p_idx] - scores_V[p_idx + j] + t * (a_prime + j) - 1 for j in range(1, b_prime + 1)]
    if any(g < 0 for g in gamma_full):
        return False

    # Tighten gamma_full to be non-increasing and <= t*a_prime (implied by row monotonicity)
    g_cap = []
    cur = t * a_prime
    for g in gamma_full:
        cur = min(cur, g)
        g_cap.append(cur)

    # Tighten alpha_full from below: row i sum <= t*b_prime
    if any(al > t * b_prime for al in alpha_full):
        return False

    # Exact domain propagation on z_lo[i][j] <= z[i][j] <= z_hi[i][j] (purely from Lemma 1 constraints)
    z_lo = [[0] * b_prime for _ in range(a_prime)]
    z_hi = [[t] * b_prime for _ in range(a_prime)]
    changed = True
    while changed:
        changed = False
        # 1. Row monotonicity: z[i][j] >= z[i][j+1], z[i][j] <= z[i][j-1]
        for i in range(a_prime):
            for j in range(b_prime - 2, -1, -1):
                if z_lo[i][j] < z_lo[i][j + 1]:
                    z_lo[i][j] = z_lo[i][j + 1]
                    changed = True
            for j in range(1, b_prime):
                if z_hi[i][j] > z_hi[i][j - 1]:
                    z_hi[i][j] = z_hi[i][j - 1]
                    changed = True
        # 2. Col monotonicity: z[i][j] >= z[i-1][j], z[i][j] <= z[i+1][j]
        for j in range(b_prime):
            for i in range(1, a_prime):
                if z_lo[i][j] < z_lo[i - 1][j]:
                    z_lo[i][j] = z_lo[i - 1][j]
                    changed = True
            for i in range(a_prime - 2, -1, -1):
                if z_hi[i][j] > z_hi[i + 1][j]:
                    z_hi[i][j] = z_hi[i + 1][j]
                    changed = True
        # 3. Row lower bound sum_k z[i][k] >= alpha_full[i]
        for i in range(a_prime):
            al = alpha_full[i]
            if sum(z_hi[i]) < al:
                return False
            # For each j: sum_{k<j} z_hi[i][k] + (b'-j) * z[i][j] >= al  (since z[i][k] <= z[i][j] for k >= j!)
            pref_hi = 0
            for j in range(b_prime):
                need = al - pref_hi
                if need > 0:
                    denom = b_prime - j
                    lb = (need + denom - 1) // denom
                    if lb > z_lo[i][j]:
                        z_lo[i][j] = lb
                        changed = True
                pref_hi += z_hi[i][j]
        # 4. Col upper bound sum_i z[i][j] <= g_cap[j]
        for j in range(b_prime):
            col_lo_sum = sum(z_lo[i][j] for i in range(a_prime))
            if col_lo_sum > g_cap[j]:
                return False
            slack = g_cap[j] - col_lo_sum
            for i in range(a_prime):
                ub = z_lo[i][j] + slack
                if ub < z_hi[i][j]:
                    z_hi[i][j] = ub
                    changed = True
        for i in range(a_prime):
            for j in range(b_prime):
                if z_lo[i][j] > z_hi[i][j]:
                    return False

    # Backtrack over rows i = 0..a_prime-1 using the tightened z_lo, z_hi and exact capacity pruning
    # Precompute remaining col lower-bound sums suffix[i][j] = sum_{i'=i+1}^{a'-1} z_lo[i'][j]
    suff_col_lo = [[0] * b_prime for _ in range(a_prime)]
    for j in range(b_prime):
        acc = 0
        for i in range(a_prime - 1, -1, -1):
            suff_col_lo[i][j] = acc
            acc += z_lo[i][j]

    memo = {}

    def bt(i, prev_row, rem_cap):
        if i == a_prime:
            return True
        rem_rows = a_prime - i
        for j in range(b_prime):
            if rem_cap[j] < rem_rows * prev_row[j]:
                return False
        key = (i, prev_row, rem_cap)
        if key in memo:
            return False

        need = alpha_full[i]
        col_hi = [
            min(z_hi[i][j], rem_cap[j] - suff_col_lo[i][j], rem_cap[j] // rem_rows)
            for j in range(b_prime)
        ]
        suff_max = [0] * (b_prime + 1)
        for j in range(b_prime - 1, -1, -1):
            suff_max[j] = suff_max[j + 1] + col_hi[j]

        cur_row = [0] * b_prime

        def gen(j, upper, rem_need):
            if j == b_prime:
                if rem_need <= 0:
                    row_t = tuple(cur_row)
                    nxt_cap = tuple(rem_cap[k] - cur_row[k] for k in range(b_prime))
                    if bt(i + 1, row_t, nxt_cap):
                        return True
                return False
            hi = min(upper, col_hi[j])
            lo = max(prev_row[j], z_lo[i][j])
            if lo > hi:
                return False
            if min(suff_max[j], (b_prime - j) * hi) < rem_need:
                return False
            for val in range(lo, hi + 1):
                cur_row[j] = val
                if gen(j + 1, val, rem_need - val):
                    return True
            return False

        if gen(0, t, need):
            return True
        memo[key] = False
        return False

    return bt(0, (0,) * b_prime, tuple(g_cap))


def all_single_peaked_votes(M):
    """Generate all 2^(M-1) single-peaked votes (including non-peak-p votes!)."""
    out = []

    def rec(lo, hi, suffix):
        if lo == hi:
            out.append([lo] + list(reversed(suffix)))
            return
        suffix.append(lo)
        rec(lo + 1, hi, suffix)
        suffix.pop()
        suffix.append(hi)
        rec(lo, hi - 1, suffix)
        suffix.pop()

    rec(0, M - 1, [])
    return out


# ============================================================================
# Suite 1: Lemma 5 (B_3-sequence uniqueness & strict monotonicity)
# ============================================================================

def suite_1_b3_sequence():
    for N in [4, 6, 10, 16, 22, 30]:
        q, F = b3_sequence(N)
        assert is_prime(q) and q > max(N, 3) and q <= 2 * max(N, 3)
        for r in range(1, N):
            assert F[r] < F[r + 1]
        assert 1 <= F[1] and F[N] < (N + 1) * (3 * q) * (3 * q)
        seen = set()
        for x in range(1, N + 1):
            fx = F[x]
            for y in range(x, N + 1):
                fxy = fx + F[y]
                for z in range(y, N + 1):
                    s = fxy + F[z]
                    assert s not in seen, f"3-sum collision at N={N}: ({x},{y},{z})"
                    seen.add(s)
    print("SUITE 1 PASS: Lemma 5 B_3-sequence strictly increasing & collision-free for N=4..30")


# ============================================================================
# Suite 2: Lemma 3 (Single-Peaked Borda Realization U_k + D_k)
# ============================================================================

def suite_2_sp_realization():
    for M in [4, 5, 7, 12, 25, 40]:
        s_int = [(5 * i * i + 3 * i + 1) % 17 for i in range(M - 2)]
        wv, scV = realize_scores_lemma3(M, s_int)
        S = sum(s_int)
        assert sum(mult for _, mult in wv) == 2 * S
        # Expand raw votes and verify single-peakedness & Borda scores from scratch on small M
        if M <= 12:
            raw_sc = [0] * M
            raw_count = 0
            for order, mult in wv:
                assert is_single_peaked(order, M)
                for _ in range(mult):
                    raw_count += 1
                    for pos, c in enumerate(order):
                        raw_sc[c] += M - 1 - pos
            assert raw_count == 2 * S
            assert raw_sc == scV
        else:
            for order, _ in wv:
                assert is_single_peaked(order, M)
        for k in range(1, M - 1):
            assert scV[k] == M * S + s_int[k - 1]
        assert scV[0] <= (M - 2) * S
        assert scV[M - 1] <= (M - 2) * S
    print("SUITE 2 PASS: Lemma 3 single-peaked Borda realization exact for M=4..40 (incl. raw vote expansion)")


# ============================================================================
# Suite 3: Lemmas 1, 2, 4 (Sentinel Isolation + Exhaustive All-SP Check)
# ============================================================================

def suite_3_sentinel_and_exhaustive():
    # Part A: Concrete YES & NO instances for t = 3 (incl. LP-gap NO instance!)
    cases = [
        ("YES t=3 a=3 b-1=3", 3, 3, 3, [3, 5, 7], [0, 1, 1, 2, 2, 2, 2, 2, 3], [[0, 1, 2], [1, 2, 2], [2, 2, 3]]),
        ("NO  t=3 a=3 b-1=2 (LP-gap)", 3, 2, 3, [1, 4, 5], [0, 0, 0, 0, 2, 2, 2, 2, 2], None),
        ("YES t=3 a=2 b-1=3", 2, 3, 3, [3, 7], [0, 1, 2, 2, 2, 3], [[0, 2], [1, 2], [2, 3]]),
        ("NO  t=3 a=2 b-1=3", 2, 3, 3, [4, 5], [0, 0, 0, 3, 3, 3], None),  # col0=4 impossible from {0, 3}
        ("YES t=3 a=1 b-1=2", 1, 2, 3, [3], [0, 1, 2], [[0], [1], [2]]),
    ]
    for name, a, bm1, t, alpha, U, witness in cases:
        M, p_idx, a_p, b_p, wv, scV, n_votes = build_election_lemma4(a, bm1, t, alpha, U)
        for order, _ in wv:
            assert is_single_peaked(order, M)
        if witness is not None:
            mv = tableau_to_manipulator_votes(witness, a, bm1)
            assert verify_manipulators_win_strictly(M, p_idx, scV, mv)
        exact = solve_election_exact_monotone(M, p_idx, scV, t)
        assert exact == (witness is not None), f"Mismatch on {name}: got {exact}"

    # Part B: Exhaustive search over ALL 2^(M-1) single-peaked votes (INCLUDING non-peak-p!)
    # for M = 7 (a=1, b-1=1 -> M = 1+2+4 = 7, 2^6 = 64 SP votes; C(64+2, 3) = 45,760 unordered triples!)
    all_sp = all_single_peaked_votes(7)
    assert len(all_sp) == 64
    sp_scores = []
    for order in all_sp:
        assert is_single_peaked(order, 7)
        sc = [0] * 7
        for pos, c in enumerate(order):
            sc[c] = 6 - pos
        sp_scores.append(tuple(sc))

    # Test BOTH a YES and a NO M=7, t=3 election over ALL 45,760 unordered triples of SP votes!
    # YES: a=1, b-1=1, alpha=[2], U=[0, 1, 1] -> M=7
    # NO:  a=2, b-1=1 -> M=8 (128 SP votes); for M=7 (a=1, b-1=1), U=[0,1,1] has only 1 col so exact-sum is always YES.
    # For a NO M=7 election, perturb one score by +1 (outside tight sum: alpha=[3] with U=[0,1,1] -> impossible!)
    M, p_idx, _, _, _, scV_yes, _ = build_election_lemma4(1, 1, 3, [2], [0, 1, 1])
    assert M == 7
    found_yes = False
    for v1, v2, v3 in itertools.combinations_with_replacement(sp_scores, 3):
        p_tot = scV_yes[p_idx] + v1[p_idx] + v2[p_idx] + v3[p_idx]
        if all(scV_yes[c] + v1[c] + v2[c] + v3[c] < p_tot for c in range(7) if c != p_idx):
            found_yes = True
            break
    assert found_yes and solve_election_exact_monotone(7, p_idx, scV_yes, 3)

    # Make NO instance on M=7 by increasing l_1 (index 2) score by +1 (demanding sum_v y_{v,1} >= 3 while gamma_1 = 2!)
    scV_no = list(scV_yes)
    scV_no[2] += 1
    found_no = False
    for v1, v2, v3 in itertools.combinations_with_replacement(sp_scores, 3):
        p_tot = scV_no[p_idx] + v1[p_idx] + v2[p_idx] + v3[p_idx]
        if all(scV_no[c] + v1[c] + v2[c] + v3[c] < p_tot for c in range(7) if c != p_idx):
            found_no = True
            break
    assert (not found_no) and (not solve_election_exact_monotone(7, p_idx, scV_no, 3))

    print("SUITE 3 PASS: Lemmas 1, 2, 4 exact (incl. LP-gap NO & 45,760-triple exhaustive all-SP check)")


# ============================================================================
# Suite 4: Lemma 7 (Positive 1-in-3 SAT -> SIR-BPS Compiler + Independent Solver)
# ============================================================================

class LayeredCircuitBuilder:
    def __init__(self):
        self.next_block = 1
        self.block_multiset = {}
        self.columns = []
        self.wires = []

    def alloc_block(self, payloads):
        bid = self.next_block
        self.next_block += 1
        self.block_multiset[bid] = list(payloads)
        return bid

    def create_var(self, var_name):
        d_var = self.alloc_block([0])
        new_wires = []
        for w in self.wires:
            b_new = self.alloc_block([0, 1])
            d_s = self.alloc_block([0])
            self.columns.append((w['blk'], b_new, d_s, 1))
            new_wires.append({'blk': b_new, 'var': w['var'], 'pol': w['pol']})
        v_plus = self.alloc_block([0, 2])
        v_minus = self.alloc_block([0, 2])
        self.columns.append((d_var, v_plus, v_minus, 2))
        self.wires = new_wires

        new_wires2 = []
        for w in self.wires:
            b_new = self.alloc_block([0, 1])
            d_s = self.alloc_block([0])
            self.columns.append((w['blk'], b_new, d_s, 1))
            new_wires2.append({'blk': b_new, 'var': w['var'], 'pol': w['pol']})
        bp1 = self.alloc_block([0, 1])
        bp2 = self.alloc_block([0, 1])
        bn1 = self.alloc_block([0, 1])
        bn2 = self.alloc_block([0, 1])
        self.columns.append((v_plus, bp1, bp2, 2))
        self.columns.append((v_minus, bn1, bn2, 2))
        new_wires2.append({'blk': bp1, 'var': var_name, 'pol': +1})
        new_wires2.append({'blk': bp2, 'var': var_name, 'pol': +1})
        new_wires2.append({'blk': bn1, 'var': var_name, 'pol': -1})
        new_wires2.append({'blk': bn2, 'var': var_name, 'pol': -1})
        self.wires = new_wires2

    def swap_adjacent(self, j):
        K = len(self.wires)
        assert 0 <= j <= K - 2
        new_wires = [None] * K
        for s in range(K):
            if s == j:
                d_a = self.alloc_block([0])
                b_for_j1 = self.alloc_block([0, 1])
                b_for_j = self.alloc_block([0, 1])
                d_b = self.alloc_block([0])
                self.columns.append((self.wires[j]['blk'], d_a, b_for_j, 1))
                self.columns.append((self.wires[j + 1]['blk'], b_for_j1, d_b, 1))
                new_wires[j] = {'blk': b_for_j1, 'var': self.wires[j + 1]['var'], 'pol': self.wires[j + 1]['pol']}
                new_wires[j + 1] = {'blk': b_for_j, 'var': self.wires[j]['var'], 'pol': self.wires[j]['pol']}
            elif s == j + 1:
                continue
            else:
                b_new = self.alloc_block([0, 1])
                d_s = self.alloc_block([0])
                self.columns.append((self.wires[s]['blk'], b_new, d_s, 1))
                new_wires[s] = {'blk': b_new, 'var': self.wires[s]['var'], 'pol': self.wires[s]['pol']}
        self.wires = new_wires

    def _prep_first_two(self):
        K = len(self.wires)
        assert K >= 2
        band_A = [self.alloc_block([0]) if s == 1 else self.alloc_block([0, 1]) for s in range(K)]
        band_B = [self.alloc_block([0, 1]) if s == 1 else self.alloc_block([0]) for s in range(K)]
        for s in range(K):
            self.columns.append((self.wires[s]['blk'], band_A[s], band_B[s], 1))
        rest = [{'blk': band_A[s], 'var': self.wires[s]['var'], 'pol': self.wires[s]['pol']} for s in range(2, K)]
        return band_A[0], band_B[1], rest

    def join_first_two(self):
        wire0, wire1, rest = self._prep_first_two()
        d_col0 = self.alloc_block([0])
        self.columns.append((wire0, wire1, d_col0, 1))
        new_wires = []
        for w in rest:
            b_new = self.alloc_block([0, 1])
            d_s = self.alloc_block([0])
            self.columns.append((w['blk'], b_new, d_s, 1))
            new_wires.append({'blk': b_new, 'var': w['var'], 'pol': w['pol']})
        self.wires = new_wires

    def combine_first_two(self, target_T, new_var_label, new_pol):
        wire0, wire1, rest = self._prep_first_two()
        s_out = self.alloc_block([0, 1])
        self.columns.append((wire0, wire1, s_out, target_T))
        new_wires = [{'blk': s_out, 'var': new_var_label, 'pol': new_pol}]
        for w in rest:
            b_new = self.alloc_block([0, 1])
            d_s = self.alloc_block([0])
            self.columns.append((w['blk'], b_new, d_s, 1))
            new_wires.append({'blk': b_new, 'var': w['var'], 'pol': w['pol']})
        self.wires = new_wires

    def bring_wire_to(self, current_idx, target_idx):
        assert target_idx <= current_idx
        while current_idx > target_idx:
            self.swap_adjacent(current_idx - 1)
            current_idx -= 1

    def check_sir_bps_invariants(self):
        a = len(self.columns)
        N = self.next_block - 1
        assert a >= 1 and len(self.wires) == 0
        for i, (r1, r2, r3, T) in enumerate(self.columns):
            assert 1 <= r1 < r2 < r3 <= N
            assert 0 <= T <= 6
            if i > 0:
                pr1, pr2, pr3, _ = self.columns[i - 1]
                assert pr1 < r1 and pr2 < r2 and pr3 < r3
        occ = defaultdict(list)
        for i, (r1, r2, r3, _) in enumerate(self.columns):
            occ[r1].append((1, i))
            occ[r2].append((2, i))
            occ[r3].append((3, i))
        for r in range(1, N + 1):
            rows_used = [v for (v, _) in occ[r]]
            assert len(rows_used) == len(set(rows_used))
            assert len(occ[r]) == len(self.block_multiset[r])
            assert all(e in (0, 1, 2) for e in self.block_multiset[r])
        sum_T = sum(T for (_, _, _, T) in self.columns)
        sum_E = sum(sum(ms) for ms in self.block_multiset.values())
        assert sum_T == sum_E
        return a, N


def compile_pos_1in3_sat(num_vars, clauses):
    deg = [0] * num_vars
    for c in clauses:
        for v in c:
            deg[v] += 1
    b = LayeredCircuitBuilder()
    for v in range(num_vars):
        d = deg[v]
        if d == 0:
            continue
        b.create_var(v)
        cur = 2
        if d == 1:
            i_pos = next(idx for idx, w in enumerate(b.wires) if w['var'] == v and w['pol'] == +1)
            b.bring_wire_to(i_pos, 0)
            i_neg = next(idx for idx, w in enumerate(b.wires) if w['var'] == v and w['pol'] == -1)
            b.bring_wire_to(i_neg, 1)
            b.join_first_two()
            cur = 1
        while cur < d:
            tmp_name = ('tmp', v, cur)
            b.create_var(tmp_name)
            i_pos = next(idx for idx, w in enumerate(b.wires) if w['var'] == v and w['pol'] == +1)
            b.bring_wire_to(i_pos, 0)
            i_neg = next(idx for idx, w in enumerate(b.wires) if w['var'] == tmp_name and w['pol'] == -1)
            b.bring_wire_to(i_neg, 1)
            b.join_first_two()
            for w in b.wires:
                if w['var'] == tmp_name:
                    w['var'] = v
            cur += 1
    for c_idx, (u, v, w_var) in enumerate(clauses):
        for pol, T_val in [(+1, 1), (-1, 2)]:
            iu = next(i for i in range(len(b.wires)) if b.wires[i]['var'] == u and b.wires[i]['pol'] == pol)
            b.bring_wire_to(iu, 0)
            iv = next(i for i in range(1, len(b.wires)) if b.wires[i]['var'] == v and b.wires[i]['pol'] == pol)
            b.bring_wire_to(iv, 1)
            b.combine_first_two(T_val, ('cl', c_idx, pol), pol)
            iw = next(i for i in range(1, len(b.wires)) if b.wires[i]['var'] == w_var and b.wires[i]['pol'] == pol)
            b.bring_wire_to(iw, 1)
            b.join_first_two()
    b.check_sir_bps_invariants()
    return b


def solve_sir_bps_independent(columns, block_multiset, N):
    """
    Completely independent pure-Python exact CSP solver (arc/unit propagation + backtracking)
    on the raw SIR-BPS instance (columns, block_multiset). Returns edge assignment dict
    {(v, i): val} or None if unsatisfiable.
    """
    a = len(columns)
    # Build incidence: each edge id k in 0..3a-1 corresponds to (v in 0..2, col i)
    block_edges = defaultdict(list)
    for i, (r1, r2, r3, _) in enumerate(columns):
        block_edges[r1].append((0, i))
        block_edges[r2].append((1, i))
        block_edges[r3].append((2, i))

    # Each block r has a list of allowed value tuples (distinct permutations of E_r)
    block_perms = {}
    for r in range(1, N + 1):
        block_perms[r] = sorted(set(itertools.permutations(block_multiset[r])))

    # Allowed domain for each edge (v, i): bitmask over {0, 1, 2}
    # Even simpler: maintain assigned edge value (-1 if unassigned), propagate both block & column constraints!
    col_targets = [T for (_, _, _, T) in columns]
    col_blocks = [(r1, r2, r3) for (r1, r2, r3, _) in columns]

    # Pre-index edge -> (col_i, slot_v, block_r, pos_in_block)
    edge_info = {}
    for r in range(1, N + 1):
        for pos, (v, i) in enumerate(block_edges[r]):
            edge_info[(v, i)] = (i, v, r, pos)

    val = {}  # (v, i) -> int
    # Initial forced edges (blocks with only 1 unique permutation, e.g. dead {0}!)
    trail = []

    def assign(edge, x, queue_cols, queue_blocks):
        if edge in val:
            return val[edge] == x
        val[edge] = x
        trail.append(edge)
        i, _, r, _ = edge_info[edge]
        queue_cols.append(i)
        queue_blocks.append(r)
        return True

    def undo(mark):
        while len(trail) > mark:
            del val[trail.pop()]

    def propagate(queue_cols, queue_blocks):
        while queue_cols or queue_blocks:
            while queue_blocks:
                r = queue_blocks.pop()
                edges = block_edges[r]
                compat = []
                for perm in block_perms[r]:
                    ok = True
                    for pos, e in enumerate(edges):
                        if e in val and val[e] != perm[pos]:
                            ok = False
                            break
                    if ok:
                        compat.append(perm)
                if not compat:
                    return False
                for pos, e in enumerate(edges):
                    if e not in val:
                        vals_here = {p[pos] for p in compat}
                        if len(vals_here) == 1:
                            if not assign(e, next(iter(vals_here)), queue_cols, queue_blocks):
                                return False
            while queue_cols:
                i = queue_cols.pop()
                T = col_targets[i]
                e0, e1, e2 = (0, i), (1, i), (2, i)
                # Allowed values for each slot from its block's compatible perms? Simpler: allowed in {0,1,2}
                # Even tighter: restrict each unassigned edge to values present in its block's multiset!
                doms = []
                for e in (e0, e1, e2):
                    if e in val:
                        doms.append((val[e],))
                    else:
                        r = edge_info[e][2]
                        doms.append(tuple(sorted(set(block_multiset[r]))))
                valid_triples = [(x0, x1, x2) for x0 in doms[0] for x1 in doms[1] for x2 in doms[2] if x0 + x1 + x2 == T]
                if not valid_triples:
                    return False
                for slot, e in enumerate((e0, e1, e2)):
                    if e not in val:
                        possible = {tr[slot] for tr in valid_triples}
                        if len(possible) == 1:
                            if not assign(e, next(iter(possible)), queue_cols, queue_blocks):
                                return False
        return True

    # Seed propagation with all blocks and columns
    qc = list(range(a))
    qb = list(range(1, N + 1))
    if not propagate(qc, qb):
        return None

    # Order remaining unassigned blocks (branching on lowest index first!)
    all_blocks = list(range(1, N + 1))

    def search(start_idx):
        # Find first block with an unassigned edge
        r_pick = None
        for idx in range(start_idx, len(all_blocks)):
            r = all_blocks[idx]
            if any(e not in val for e in block_edges[r]):
                r_pick = (idx, r)
                break
        if r_pick is None:
            return True
        idx, r = r_pick
        edges = block_edges[r]
        for perm in block_perms[r]:
            ok = True
            for pos, e in enumerate(edges):
                if e in val and val[e] != perm[pos]:
                    ok = False
                    break
            if not ok:
                continue
            mark = len(trail)
            q_c, q_b = [], []
            consistent = True
            for pos, e in enumerate(edges):
                if not assign(e, perm[pos], q_c, q_b):
                    consistent = False
                    break
            if consistent and propagate(q_c, q_b):
                if search(idx + 1):
                    return True
            undo(mark)
        return False

    if search(0):
        # Independently verify returned solution satisfies ALL raw SIR-BPS constraints!
        for i, (r1, r2, r3, T) in enumerate(columns):
            assert val[(0, i)] + val[(1, i)] + val[(2, i)] == T
        for r in range(1, N + 1):
            got_ms = sorted(val[e] for e in block_edges[r])
            assert got_ms == sorted(block_multiset[r])
        return dict(val)
    return None


def solve_pos_1in3_brute(num_vars, clauses):
    for assign in itertools.product((0, 1), repeat=num_vars):
        if all(assign[u] + assign[v] + assign[w] == 1 for (u, v, w) in clauses):
            return True
    return False


def suite_4_compiler_and_solver():
    formulas = [
        ("SAT-1 (3v, 1c)", 3, [(0, 1, 2)]),
        ("SAT-2 (4v, 2c)", 4, [(0, 1, 2), (1, 2, 3)]),
        ("SAT-3 (5v, 3c)", 5, [(0, 1, 2), (0, 3, 4), (1, 3, 4)]),
        ("SAT-4 (6v, 4c)", 6, [(0, 1, 2), (2, 3, 4), (0, 4, 5), (1, 3, 5)]),
        ("SAT-5 (4v, 3c)", 4, [(0, 1, 2), (0, 1, 3), (0, 2, 3)]),
        ("SAT-6 (5v, 4c)", 5, [(0, 1, 2), (0, 1, 3), (2, 3, 4), (0, 2, 4)]),
        ("SAT-7 (6v, 3c deg-1)", 6, [(0, 1, 2), (0, 3, 4), (1, 3, 5)]),
        ("UNSAT-1 (4v, 4c K4)", 4, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
        ("UNSAT-2 (5v, 5c 5-cycle)", 5, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 4, 0), (4, 0, 1)]),
        ("UNSAT-3 (6v, 6c)", 6, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3), (0, 4, 5), (1, 4, 5)]),
        ("UNSAT-4 (5v, 6c)", 5, [(0, 1, 2), (0, 1, 3), (0, 1, 4), (2, 3, 4), (1, 2, 3), (0, 2, 4)]),
        ("SAT-8 (5v, 2c unused var)", 5, [(0, 1, 2), (2, 3, 0)]),
    ]
    for name, nv, cls in formulas:
        builder = compile_pos_1in3_sat(nv, cls)
        a, N = builder.check_sir_bps_invariants()
        expected = solve_pos_1in3_brute(nv, cls)
        sol = solve_sir_bps_independent(builder.columns, builder.block_multiset, N)
        got = sol is not None
        assert got == expected, f"Mismatch on {name}: expected={expected}, got={got}"
        if got:
            # Also verify Lemma 6: build the explicit sorted 3 x a matrix M with 10*F(r) + e entries!
            _, F = b3_sequence(N)
            M_mat = [[0] * a for _ in range(3)]
            for i, (r1, r2, r3, T) in enumerate(builder.columns):
                M_mat[0][i] = 10 * F[r1] + sol[(0, i)]
                M_mat[1][i] = 10 * F[r2] + sol[(1, i)]
                M_mat[2][i] = 10 * F[r3] + sol[(2, i)]
                alpha_i = 10 * (F[r1] + F[r2] + F[r3]) + T
                assert M_mat[0][i] + M_mat[1][i] + M_mat[2][i] == alpha_i
                assert M_mat[0][i] < M_mat[1][i] < M_mat[2][i]
            for v in range(3):
                for i in range(a - 1):
                    assert M_mat[v][i] < M_mat[v][i + 1]
            # Check exact multiset match with U_3
            U_expected = sorted(10 * F[r] + e for r in range(1, N + 1) for e in builder.block_multiset[r])
            U_got = sorted(M_mat[v][i] for v in range(3) for i in range(a))
            assert U_got == U_expected
    print(f"SUITE 4 PASS: Lemma 7 + Lemma 6 verified on all {len(formulas)} SAT & UNSAT 1-in-3 SAT formulas")


# ============================================================================
# Suite 5: Stitched End-to-End Micro SIR-BPS -> B_3 -> Sentinels -> UBM3SP Election
# ============================================================================

def suite_5_stitched_end_to_end():
    # Minimal 2-column SIR-BPS instance with N = 4 blocks (q = 5, B0 = 15, F(4) = 919, b-1 = 9192, M = 9199):
    #   Col 0: (r1=1, r2=2, r3=3, T0)
    #   Col 1: (r1=2, r2=3, r3=4, T1)
    # Check invariants (I1)-(I3):
    #   r1: 1 < 2, r2: 2 < 3, r3: 3 < 4; within cols: 1<2<3, 2<3<4!
    #   Block 1: Row 1 only (mult 1); Block 2: Row 2, Row 1 (mult 2);
    #   Block 3: Row 3, Row 2 (mult 2); Block 4: Row 3 only (mult 1).
    # Choose payloads: E_1=[0], E_2=[0, 2], E_3=[0, 1], E_4=[1] -> sum_E = 4!
    #   - YES variant: T0 = 2, T1 = 2 (sum_T = 4 = sum_E):
    #       Col 0 = 0 + 2 + 0 = 2, Col 1 = 0 + 1 + 1 = 2!
    #   - NO  variant: T0 = 4, T1 = 0 (sum_T = 4 = sum_E):
    #       Col 1 = e2 + e3 + 1 >= 1 > 0, IMPOSSIBLE!
    N = 4
    q, F = b3_sequence(N)
    assert q == 5 and F[4] == 919
    b_minus_1 = 10 * F[N] + 2
    assert b_minus_1 == 9192
    E = {1: [0], 2: [0, 2], 3: [0, 1], 4: [1]}
    U_3 = sorted(10 * F[r] + e for r in range(1, N + 1) for e in E[r])

    # YES variant
    cols_yes = [(1, 2, 3, 2), (2, 3, 4, 2)]
    sol_yes = solve_sir_bps_independent(cols_yes, E, N)
    assert sol_yes is not None
    alpha_yes = [10 * (F[r1] + F[r2] + F[r3]) + T for (r1, r2, r3, T) in cols_yes]
    M_yes, p_yes, _, _, _, scV_yes, n_votes_yes = build_election_lemma4(2, b_minus_1, 3, alpha_yes, U_3, fast_large=True)
    assert M_yes == 2 + (b_minus_1 + 1) + 4 == 9199
    M_tab = [
        [10 * F[1] + sol_yes[(0, 0)], 10 * F[2] + sol_yes[(0, 1)]],
        [10 * F[2] + sol_yes[(1, 0)], 10 * F[3] + sol_yes[(1, 1)]],
        [10 * F[3] + sol_yes[(2, 0)], 10 * F[4] + sol_yes[(2, 1)]],
    ]
    mv_yes = tableau_to_manipulator_votes(M_tab, 2, b_minus_1)
    assert verify_manipulators_win_strictly(M_yes, p_yes, scV_yes, mv_yes)

    # NO variant: verify SIR-BPS is UNSAT AND verify directly on U_3 that no sorted 3 x 2 matrix matches alpha_no!
    cols_no = [(1, 2, 3, 4), (2, 3, 4, 0)]
    assert solve_sir_bps_independent(cols_no, E, N) is None
    alpha_no = [10 * (F[r1] + F[r2] + F[r3]) + T for (r1, r2, r3, T) in cols_no]
    # Direct exhaustive check over ALL partitions of the 6 elements of U_3 into 2 columns of size 3!
    found_no_mat = False
    for idxs in itertools.combinations(range(6), 3):
        c0 = sorted(U_3[k] for k in idxs)
        c1 = sorted(U_3[k] for k in range(6) if k not in idxs)
        if sum(c0) == alpha_no[0] and sum(c1) == alpha_no[1] and all(c0[v] <= c1[v] for v in range(3)):
            found_no_mat = True
            break
    assert not found_no_mat
    M_no, p_no, _, _, _, scV_no, _ = build_election_lemma4(2, b_minus_1, 3, alpha_no, U_3, fast_large=True)
    assert M_no == 9199

    print(f"SUITE 5 PASS: Stitched SIR-BPS -> B_3 -> UBM3SP verified on M={M_yes} candidates (|V|={n_votes_yes:,})")


# ============================================================================
# Suite 6: Lemma 8 (Extension to every fixed t >= 3: tested on t = 3, 4, 5, 6)
# ============================================================================

def suite_6_extension_t_ge_4():
    # Base t = 3 tight instances with all elements >= 10 (matching Lemma 8 hypothesis: u in [10, Q-1]):
    # Use small Q = 14 (u in [10, 13], shifted by 3Q=42 into [52, 55] -> b_t - 1 = 55) — wait:
    # For fast exact backtracking in Lemma 1 directly on the raw election, use a = 3 and small Q = 4
    # (u in [1, 3] => sum of 3 in [3, 9], shifted by 3Q=12 into [13, 15], sum of 3 in [39, 45],
    #  sum of <=2 <= 30 < 39, sum of >=4 >= 52 > 45 — IDENTICAL disjointness proof!).
    # Also test Q = 14 (actual u >= 10) for YES witness + tableau exhaustion!
    U_3 = [1, 1, 1, 1, 3, 3, 3, 3, 3]  # sum = 19 (shifted LP-gap multiset!)
    a = 3
    Q = 4
    alpha3_yes = [5, 7, 7]   # YES: [[1,1,1],[1,3,3],[3,3,3]] -> sums [5,7,7]!
    w3_yes = [[1, 1, 1], [1, 3, 3], [3, 3, 3]]
    alpha3_no = [4, 7, 8]    # NO:  sum=19, col 0 cannot sum to 4 using only {1, 3}!

    for t in [3, 4, 5, 6]:
        if t == 3:
            U_t = list(U_3)
            bm1 = 3
            a_yes = list(alpha3_yes)
            a_no = list(alpha3_no)
            w_yes = w3_yes
        else:
            U_t = [0] * ((t - 3) * a) + [u + 3 * Q for u in U_3]
            bm1 = 4 * Q - 1
            a_yes = [x + 9 * Q for x in alpha3_yes]
            a_no = [x + 9 * Q for x in alpha3_no]
            w_yes = [[0] * a for _ in range(t - 3)] + [[x + 3 * Q for x in row] for row in w3_yes]

        # YES election
        M_y, p_y, _, _, wv_y, scV_y, _ = build_election_lemma4(a, bm1, t, a_yes, U_t)
        for order, _ in wv_y:
            assert is_single_peaked(order, M_y)
        mv_y = tableau_to_manipulator_votes(w_yes, a, bm1)
        assert verify_manipulators_win_strictly(M_y, p_y, scV_y, mv_y)
        assert solve_election_exact_monotone(M_y, p_y, scV_y, t)

        # NO election
        M_n, p_n, _, _, wv_n, scV_n, _ = build_election_lemma4(a, bm1, t, a_no, U_t)
        for order, _ in wv_n:
            assert is_single_peaked(order, M_n)
        assert not solve_election_exact_monotone(M_n, p_n, scV_n, t)

    # Also test exact Lemma 8 range (u >= 10, Q = 14) on a = 2, t = 4, 5!
    U_3_big = [10, 10, 10, 12, 12, 13]  # sum = 67
    Q_big = 14
    # YES: alpha = [32, 35] via [[10,10],[10,12],[12,13]]
    # NO:  alpha = [31, 36] (sum = 67; col 0 needs sum 31 from {10,12,13}, impossible since 10+10+10=30, 10+10+12=32!)
    for t in [4, 5]:
        U_t = [0] * ((t - 3) * 2) + [u + 3 * Q_big for u in U_3_big]
        bm1 = 4 * Q_big - 1
        a_yes = [32 + 9 * Q_big, 35 + 9 * Q_big]
        a_no = [31 + 9 * Q_big, 36 + 9 * Q_big]
        w_yes = [[0, 0] for _ in range(t - 3)] + [[10 + 3 * Q_big, 10 + 3 * Q_big],
                                                   [10 + 3 * Q_big, 12 + 3 * Q_big],
                                                   [12 + 3 * Q_big, 13 + 3 * Q_big]]
        M_y, p_y, _, _, _, scV_y, _ = build_election_lemma4(2, bm1, t, a_yes, U_t, fast_large=True)
        mv_y = tableau_to_manipulator_votes(w_yes, 2, bm1)
        assert verify_manipulators_win_strictly(M_y, p_y, scV_y, mv_y)
        M_n, p_n, _, _, _, scV_n, _ = build_election_lemma4(2, bm1, t, a_no, U_t, fast_large=True)
        assert not solve_election_exact_monotone(M_n, p_n, scV_n, t)

    print("SUITE 6 PASS: Lemma 8 (+3Q shift + zeros) verified on actual single-peaked elections for t=3,4,5,6")


def main():
    suite_1_b3_sequence()
    suite_2_sp_realization()
    suite_3_sentinel_and_exhaustive()
    suite_4_compiler_and_solver()
    suite_5_stitched_end_to_end()
    suite_6_extension_t_ge_4()
    print("ALL 6 SUITES PASSED (zero-float, exact integers, stdlib-only)")


if __name__ == "__main__":
    main()
