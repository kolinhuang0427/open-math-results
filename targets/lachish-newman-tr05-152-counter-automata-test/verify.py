"""Exact rational/integer verification suite for PROOF.md (Lachish-Newman TR05-152).

Uses ONLY pure Python stdlib exact arithmetic (int, Fraction, collections,
itertools, and exact integer math.{comb,gcd,lcm,isqrt,factorial,perm,prod}).
ZERO float, complex, '/', '**', pow(), or random.

Verifies:
1. Lemma 4.1 (1D Shapley-Folkman with bounded slope cutoff Lambda and M_0 in {1, 2}).
2. Lemma 2.2 (Low-Zone traps M1/M2, H_mid/H_high/H_low/S_max, deduplicated simple-cycle
   count <= (3 s_Q)^{s_Q}, scaled K_adj >= 2 M_max & K* divisibilities, constructive
   Arch-Shaped rank-2 walk realization, 3-state boundary-gap counterexample + all 5
   endpoint-margin fixes, and non-dipping cyclic rotations of gamma_+/gamma_-).
3. Lemma 3.1 (General Shrinking Lemma) and Lemma 3.2 (State-Independence): multi-SCC
   DCAs plus regressions for Type +- interior lifting P_lift (trichotomy + exact-zero
   cancellation + Subcase 2B handoff), 5-state Type + / Type - Eulerian zero-cycle bridge
   signing, rank-2 visited-cycle boundary extension (W_br = 0), and m_0 slack dominance.
4. Lemma 4.2 & 4.3 (EstHill & EstChain): regressions for 5-state intermediate-buffer dip
   repair, buf-dip +10/-14 self-loop & nested-walk Markov shortest-interval in-place
   deletion, elevated Low-Zone excursion repair, Type +- macro-boundary Arch-Shaped
   lifting, Step 2a Pass 1/Pass 2 (both startup-lowering counterexamples + (8 s_Q + 6)
   L_blk threshold & j > 4 s_Q guard), and full Section 4.2/4.3 zeta^2 parameter chains.
5. Theorem 5.3 (Telescopic (4/tau)-robustness + shifted-leaf repair) and Theorem 6.1
   (amplification recurrence and recursion depth).
6. Section 7 (Multi-SCC Assembly): regressions for periodic nonzero-phase SCC M4
   (L = a{0^t 1^t}^* on odd n), infeasible long-gap soundness M5 (L = a{0^t 1^t}^* b^*
   on even n), exact N_prof bound (s_Q <= 50), and completeness/soundness margins.
"""

from collections import deque
from fractions import Fraction
import math


def ipow(base, exp):
    """Exact non-negative integer exponentiation without ast.Pow or pow()."""
    result = 1
    factor = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * factor
        e = e >> 1
        if e > 0:
            factor = factor * factor
    return result


def frac_div(a, b):
    """Exact rational division without ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    return fa * Fraction(fb.denominator, fb.numerator)


def ceil_div(num, den):
    """Exact ceil(num / den) for positive integer den."""
    assert den > 0
    return -((-num) // den)


def ceil_frac(x):
    """Exact ceil of a Fraction."""
    return ceil_div(x.numerator, x.denominator)


def lcm_range(limit):
    """Exact lcm(1, 2, ..., limit)."""
    res = 1
    for k in range(2, limit + 1):
        res = math.lcm(res, k)
    return res


def exact_infimal_conv(block_costs):
    """Exact infimal convolution of dicts {delta: cost}."""
    dp = {0: 0}
    for f in block_costs:
        ndp = {}
        for s, c in dp.items():
            for d, fc in f.items():
                ns = s + d
                nc = c + fc
                if ns not in ndp or nc < ndp[ns]:
                    ndp[ns] = nc
        dp = ndp
    return dp


def exact_dca_distance(alphabet, delta0, delta_plus, start_states, accept_states, word):
    """Exact Hamming distance from word to L(M) via DP over (pos, state, counter)."""
    m = len(word)
    INF = m + 1
    dp = {(q, 0): 0 for q in start_states}
    for i, ch in enumerate(word):
        rem = m - i - 1
        ndp = {}
        for (q, c), cost in dp.items():
            trans = delta0 if c == 0 else delta_plus
            for sym in alphabet:
                res = trans.get((q, sym))
                if res is None:
                    continue
                nq, dc = res
                nc = c + dc
                if nc < 0 or nc > rem:
                    continue
                ncost = cost + (0 if sym == ch else 1)
                key = (nq, nc)
                if key not in ndp or ncost < ndp[key]:
                    ndp[key] = ncost
        dp = ndp
    best = INF
    for q in accept_states:
        if (q, 0) in dp and dp[(q, 0)] < best:
            best = dp[(q, 0)]
    return best


def exact_dca_nonempty_len(alphabet, delta0, delta_plus, start_q, accept_states, length):
    """Offline exact check (0 queries) whether L_{start_q, accept_states} cap Sigma^length != empty."""
    cur = {(start_q, 0)}
    for i in range(length):
        rem = length - i - 1
        nxt = set()
        for q, c in cur:
            trans = delta0 if c == 0 else delta_plus
            for sym in alphabet:
                res = trans.get((q, sym))
                if res is None:
                    continue
                nq, dc = res
                nc = c + dc
                if 0 <= nc <= rem:
                    nxt.add((nq, nc))
        cur = nxt
    return any((q, 0) in cur for q in accept_states)


def dp_walk_weights(comp, weighted_adj, u, v, length):
    """Return exact (min_wt, max_wt) of length-L walks u -> v inside comp."""
    comp_set = set(comp)
    lo = {u: 0}
    hi = {u: 0}
    for _ in range(length):
        nlo = {}
        nhi = {}
        for x in lo:
            lx = lo[x]
            hx = hi[x]
            for y, dw in weighted_adj.get(x, ()):
                if y not in comp_set:
                    continue
                if y not in nlo or lx + dw < nlo[y]:
                    nlo[y] = lx + dw
                if y not in nhi or hx + dw > nhi[y]:
                    nhi[y] = hx + dw
        lo = nlo
        hi = nhi
    if v not in lo:
        return None, None
    return lo[v], hi[v]


def peel_simple_cycles(start_v, edge_seq):
    """Peel simple directed cycles from a walk [(u, v, w), ...].

    Returns (simple_path_edges, cycle_list) where each cycle is a tuple of (u, v, w) edges.
    """
    stack_v = [start_v]
    stack_e = []
    pos = {start_v: 0}
    cycles = []
    for u, v, w in edge_seq:
        assert u == stack_v[-1]
        if v in pos:
            idx = pos[v]
            cyc = tuple(stack_e[idx:] + [(u, v, w)])
            cycles.append(cyc)
            for rv in stack_v[idx + 1 :]:
                del pos[rv]
            stack_v = stack_v[: idx + 1]
            stack_e = stack_e[:idx]
        else:
            pos[v] = len(stack_v)
            stack_v.append(v)
            stack_e.append((u, v, w))
    return stack_e, cycles


def build_eulerian_walk(start_v, edges):
    """Hierholzer's algorithm constructing a valid directed Eulerian trail from start_v."""
    adj = {}
    for u, v, w in edges:
        adj.setdefault(u, []).append((v, w))
    stack = [(start_v, None)]
    rev_edges = []
    while stack:
        u, in_edge = stack[-1]
        nbrs = adj.get(u)
        if nbrs:
            v, w = nbrs.pop()
            stack.append((v, (u, v, w)))
        else:
            stack.pop()
            if in_edge is not None:
                rev_edges.append(in_edge)
    rev_edges.reverse()
    assert len(rev_edges) == len(edges)
    cur = start_v
    for u, v, _w in rev_edges:
        assert u == cur
        cur = v
    return rev_edges


def rotate_cycle_nondipping(cycle_edges, positive=True):
    """Lemma 2.2(5): rotate positive (resp. negative) cycle so all prefix (resp. suffix) sums >= 0 (resp. <= 0)."""
    k = len(cycle_edges)
    pref = [0]
    for _u, _v, w in cycle_edges:
        pref.append(pref[-1] + w)
    total_w = pref[-1]
    if positive:
        assert total_w >= 1
        j_star = min(range(k), key=lambda j: pref[j])
        rot = cycle_edges[j_star:] + cycle_edges[:j_star]
        s = 0
        for _u, _v, w in rot:
            s = s + w
            assert s >= 0
        return rot
    assert total_w <= -1
    j_star = min(range(k), key=lambda j: pref[j])
    rot = cycle_edges[j_star:] + cycle_edges[:j_star]
    s = 0
    for _u, _v, w in reversed(rot):
        s = s + w
        assert s <= 0
    return rot


def exact_walk_weight_set(comp, weighted_adj, u, v, length):
    """Return exact set of all achievable integer weights of length-L walks u -> v inside comp."""
    comp_set = set(comp)
    dp = {u: {0}}
    for _ in range(length):
        ndp = {}
        for x, wset in dp.items():
            for y, dw in weighted_adj.get(x, ()):
                if y not in comp_set:
                    continue
                target = ndp.setdefault(y, set())
                for wt in wset:
                    target.add(wt + dw)
        dp = ndp
    return dp.get(v, set())


def canonical_cycle_sig(cyc):
    """Canonical rotation of a simple directed cycle tuple [(u, v, w), ...]."""
    k = len(cyc)
    return min(cyc[i:] + cyc[:i] for i in range(k))


def peel_cycles_with_spans(start_v, edge_seq):
    """Stack-peel simple cycles from edge_seq, tracking laminar span intervals [a, b] and exact edge positions."""
    stack_v = [(start_v, 0)]
    stack_e = []
    pos = {start_v: 0}
    popped = []
    for step_idx, (u, v, w) in enumerate(edge_seq):
        assert u == stack_v[-1][0]
        t_after = step_idx + 1
        if v in pos:
            idx = pos[v]
            span_start = stack_v[idx][1]
            cyc_items = stack_e[idx:] + [((u, v, w), step_idx)]
            cyc_edges = tuple(item[0] for item in cyc_items)
            edge_positions = tuple(item[1] for item in cyc_items)
            popped.append((span_start, t_after, cyc_edges, edge_positions))
            for rv, _ts in stack_v[idx + 1 :]:
                del pos[rv]
            stack_v = stack_v[: idx + 1]
            stack_v[-1] = (v, t_after)
            stack_e = stack_e[:idx]
        else:
            pos[v] = len(stack_v)
            stack_v.append((v, t_after))
            stack_e.append(((u, v, w), step_idx))
    return popped


def markov_inplace_delete_cycle(start_v, edge_seq, target_sig, num_delete):
    """PROOF.md §4.2 Step 2c Case (buf-dip): Markov shortest-interval in-place deletion + kept-copy splicing."""
    popped = peel_cycles_with_spans(start_v, edge_seq)
    copies = [item for item in popped if canonical_cycle_sig(item[2]) == target_sig]
    assert len(copies) >= num_delete + 1
    # Verify pairwise edge-disjointness of all same-cycle span intervals [a_r, b_r]
    copies_sorted_pos = sorted(copies, key=lambda x: x[0])
    for i in range(len(copies_sorted_pos) - 1):
        assert copies_sorted_pos[i][1] <= copies_sorted_pos[i + 1][0]
    total_span = sum(b - a for a, b, _c, _p in copies)
    assert total_span <= len(edge_seq)
    # Sort by span length and pick num_delete shortest-interval copies; keep one remaining copy r*
    copies_by_span = sorted(copies, key=lambda x: (x[1] - x[0], x[0]))
    to_delete = copies_by_span[:num_delete]
    kept = copies_by_span[num_delete]
    max_deleted_span = max(b - a for a, b, _c, _p in to_delete)
    # Markov check: if num_delete <= len(copies) // 2, every deleted span <= 2 * len(edge_seq) / len(copies)
    if num_delete * 2 <= len(copies):
        assert max_deleted_span * len(copies) <= 2 * len(edge_seq)
    # Collect detached inner closed walks W_{r, j} grouped by root vertex u_j in V(gamma_-^*)
    detached_by_v = {}
    deleted_ranges = []
    for a, b, cyc_edges, edge_pos in to_delete:
        assert edge_pos[0] == a and edge_pos[-1] == b - 1
        deleted_ranges.append((a, b))
        for j in range(len(edge_pos) - 1):
            p_cur = edge_pos[j]
            p_nxt = edge_pos[j + 1]
            inner = edge_seq[p_cur + 1 : p_nxt]
            if inner:
                root_v = edge_seq[p_cur][1]
                assert inner[0][0] == root_v and inner[-1][1] == root_v
                detached_by_v.setdefault(root_v, []).extend(inner)
    deleted_ranges.sort()
    # Map each vertex of V(gamma_-^*) to the step index of the edge in the kept copy r* landing on it
    splice_after = {}
    for pos_in_kept in kept[3]:
        v_land = edge_seq[pos_in_kept][1]
        if v_land not in splice_after:
            splice_after[v_land] = pos_in_kept
    for root_v in detached_by_v:
        assert root_v in splice_after
    splice_at_idx = {}
    for root_v, walk_edges in detached_by_v.items():
        splice_at_idx.setdefault(splice_after[root_v], []).extend(walk_edges)
    # Rebuild walk in place
    rebuilt = []
    del_ptr = 0
    i = 0
    n_edges = len(edge_seq)
    while i < n_edges:
        if del_ptr < len(deleted_ranges) and i == deleted_ranges[del_ptr][0]:
            i = deleted_ranges[del_ptr][1]
            del_ptr = del_ptr + 1
            continue
        rebuilt.append(edge_seq[i])
        if i in splice_at_idx:
            rebuilt.extend(splice_at_idx[i])
        i = i + 1
    assert del_ptr == len(deleted_ranges)
    # Verify exact connectivity, exact length, exact weight
    cur = start_v
    for u, v, _w in rebuilt:
        assert u == cur
        cur = v
    cyc_len = len(target_sig)
    cyc_wt = sum(e[2] for e in target_sig)
    assert len(rebuilt) == n_edges - num_delete * cyc_len
    assert sum(e[2] for e in rebuilt) == sum(e[2] for e in edge_seq) - num_delete * cyc_wt
    return rebuilt, max_deleted_span, len(copies)


def run_step2a_pass1_pass2(s_q, h0, h_mid, l_blk, w_up, w_min, orig_seq, h_exit_plan):
    """Repaired PROOF.md §4.2 Step 2a Pass 1 + Pass 2: threshold +(8 s_Q + 6) L_blk, never lower i < 4 s_Q."""
    startup_cap = 4 * s_q
    floor_val = h_mid + 2 * l_blk
    seq = list(orig_seq)
    lifted = set()
    # Pass 1: greedy forward lift
    h_cur = h0
    for i in range(len(seq)):
        if h_cur < floor_val:
            if seq[i] < w_up:
                seq[i] = w_up
                lifted.add(i)
        else:
            if h_cur + seq[i] < floor_val:
                assert seq[i] < 0
                seq[i] = w_up
                lifted.add(i)
        h_cur = h_cur + seq[i]

    def get_heights(arr, h_start):
        out = [h_start]
        for w in arr:
            out.append(out[-1] + w)
        return out

    hs = get_heights(seq, h0)
    assert min(hs) >= min(h0, floor_val)
    assert len(hs) > startup_cap and min(hs[startup_cap:]) >= floor_val

    # Pass 2: loop threshold +(8*s_q + 6)*l_blk, NEVER lower startup blocks i < 4*s_q!
    threshold = h_exit_plan + (8 * s_q + 6) * l_blk
    pass2_edits = 0
    while hs[-1] > threshold:
        m_star = min(hs[startup_cap:])
        i_star = max(i for i in range(startup_cap, len(hs)) if hs[i] == m_star)
        if m_star < hs[-1] - 2 * l_blk:
            cand = None
            for j in range(i_star, len(seq)):
                if hs[j] <= m_star + 2 * l_blk and hs[j + 1] > m_star + 2 * l_blk:
                    cand = j
            assert cand is not None and cand >= startup_cap and seq[cand] > 0
            seq[cand] = w_min
            lifted.discard(cand)
        else:
            # Bullet 2: guaranteed a Pass-1-lifted non-startup block j >= 4*s_q exists!
            non_startup_lifted = [j for j in lifted if j >= startup_cap]
            assert non_startup_lifted, "Bullet 2 must always have a non-startup Pass-1-lifted block j >= 4*s_q!"
            cand = min(non_startup_lifted)
            assert cand >= startup_cap and hs[cand] >= m_star and seq[cand] == w_up
            seq[cand] = w_min
            lifted.remove(cand)
        pass2_edits = pass2_edits + 1
        hs = get_heights(seq, h0)
        assert min(hs) >= min(h0, floor_val) > 0
        assert min(hs[startup_cap:]) >= floor_val
    assert h_exit_plan - l_blk <= hs[-1] <= threshold
    return seq, hs, pass2_edits


# ---------------------------------------------------------------------------
# Test 1: Lemma 4.1 (1D Shapley-Folkman with Bounded Slope and M_0 in {1, 2})
# ---------------------------------------------------------------------------


def verify_shapley_folkman_1d():
    """Verify Lemma 4.1: lower bound and rounded upper bound with slope cutoff Lambda and M_0 in {1, 2}."""
    L = 4
    blocks = [
        {-4: 1, -1: 4, 0: 3, 2: 4, 4: 0},
        {-3: 2, 0: 4, 1: 3, 3: 1},
        {-4: 0, -2: 4, 1: 4, 4: 2},
        {-2: 3, 0: 1, 3: 4, 4: 0},
        {-4: 2, 0: 4, 2: 0},
        {-3: 0, -1: 3, 2: 3, 4: 1},
    ]
    N = len(blocks)
    NL = N * L
    exact = exact_infimal_conv(blocks)

    lam_bound = 2
    lambdas = [Fraction(k, 8) for k in range(-lam_bound * 8, lam_bound * 8 + 1)]
    for S, f_val in exact.items():
        alpha = Fraction(S, NL)
        g_tilde = max(
            lam * alpha
            + Fraction(1, N)
            * sum(min(Fraction(c, L) - lam * Fraction(d, L) for d, c in f.items()) for f in blocks)
            for lam in lambdas
        )
        assert g_tilde <= Fraction(f_val, NL), f"Lower bound failed at S={S}"

    for num in range(-NL, NL + 1):
        alpha = Fraction(num, NL)
        slope_set = {Fraction(-lam_bound, 1), Fraction(lam_bound, 1)}
        for f in blocks:
            pts = list(f.items())
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    d1, c1 = pts[i]
                    d2, c2 = pts[j]
                    sl = Fraction(c2 - c1, d2 - d1)
                    if Fraction(-lam_bound, 1) <= sl <= Fraction(lam_bound, 1):
                        slope_set.add(sl)
        g_tilde = max(
            lam * alpha
            + Fraction(1, N)
            * sum(min(Fraction(c, L) - lam * Fraction(d, L) for d, c in f.items()) for f in blocks)
            for lam in slope_set
        )
        for m0 in (1, 2):
            if g_tilde <= Fraction(m0, 1):
                tol = Fraction(m0, lam_bound) + Fraction(2, N)
                candidates = [
                    Fraction(f_val, NL)
                    for S, f_val in exact.items()
                    if abs(Fraction(S, NL) - alpha) <= tol
                ]
                assert candidates, f"No S' within tolerance for alpha={alpha}, M_0={m0}"
                assert min(candidates) <= g_tilde + Fraction(1, N)
    print("PASS [1/6]: Lemma 4.1 (1D Shapley-Folkman with slope cutoff and M_0 in {1, 2})")


# ---------------------------------------------------------------------------
# Test 2: Lemma 2.2 (Low-Zone Traps, Arch-Shaped Realization, Cycle Bounds, K*)
# ---------------------------------------------------------------------------


def verify_lemma22_structure_and_arch():
    """Verify M1/M2 traps, H_mid/H_high/H_low, cycle count, K*/K_adj, Arch-Shaped walks, and cycle rotations."""
    # M1 (Type 0 Low-Zone trap)
    d0_m1 = {(0, "x"): (1, 1)}
    dp_m1 = {
        (1, "a"): (1, 0),
        (1, "b"): (2, 0),
        (2, "c"): (2, 0),
        (2, "d"): (3, -1),
        (2, "y"): (4, -1),
        (3, "e"): (1, 1),
    }
    # M2 (Type +- Low-Zone trap)
    d0_m2 = {(0, "x"): (1, 1)}
    dp_m2 = {
        (1, "a"): (3, 0),
        (3, "a"): (1, 0),
        (1, "y"): (0, -1),
        (1, "b"): (2, -1),
        (2, "c"): (2, 1),
        (2, "e"): (2, -1),
        (2, "d"): (1, 1),
    }

    def max_reachable_positive_height(d0, dp, start_q, cap):
        seen = {(start_q, 0)}
        q = deque([(start_q, 0)])
        max_c = 0
        while q:
            st, c = q.popleft()
            if c > max_c:
                max_c = c
            if c >= cap:
                return cap
            trans = d0 if c == 0 else dp
            for (s0, _sym), (s1, dc) in trans.items():
                if s0 != st:
                    continue
                nc = c + dc
                if nc > 0 and (s1, nc) not in seen:
                    seen.add((s1, nc))
                    q.append((s1, nc))
        return max_c

    assert max_reachable_positive_height(d0_m1, dp_m1, 0, 10) == 1
    assert max_reachable_positive_height(d0_m2, dp_m2, 0, 10) == 1

    # Verify height thresholds, deduplicated simple-cycle count <= (3 s_Q)^{s_Q} for s_Q = 1..20
    for s_q in range(1, 21):
        h_mid = 2 * s_q * s_q + 2 * s_q + 1
        h_high = 4 * s_q * s_q + 4 * s_q + 1
        h_low = 4 * s_q * s_q + 5 * s_q + 1
        assert h_low <= 10 * s_q * s_q
        assert s_q * h_low <= 10 * ipow(s_q, 3)
        assert 21 * ipow(s_q, 4) >= s_q * (1 + 2 * s_q * h_low)
        assert h_mid - 2 * s_q > s_q - 1
        assert h_high - s_q - 2 * s_q * s_q >= h_mid
        exact_cyc = sum(math.perm(s_q, k) * ipow(3, k) // k for k in range(1, s_q + 1))
        assert exact_cyc <= ipow(3 * s_q, s_q)

    # Verify D*, L_det, scaled K_adj >= 2 M_max, and K* exact divisibilities for all slope pairs up to s_Q = 6
    for s_q in range(1, 7):
        d_star = lcm_range(10 * ipow(s_q, 3))
        l_det = lcm_range(2 * s_q * s_q)
        fact = math.factorial(s_q)
        k_base = d_star * l_det * l_det * fact
        # Test BOTH small M_max and large M_max > k_base (non-circular scaling!)
        for m_max_test in (100 * ipow(s_q, 6) + 50, 3 * k_base + 7):
            k_adj = 2 * ceil_div(m_max_test, k_base) * k_base
            k_star = k_adj * fact
            assert k_adj >= 2 * m_max_test and k_star >= k_adj
            assert k_adj % k_base == 0 and k_star % k_adj == 0
            slopes = sorted({Fraction(p, q) for q in range(1, s_q + 1) for p in range(-q, q + 1)})
            for a1 in slopes:
                v1 = a1 * k_star
                assert v1.denominator == 1 and v1.numerator % k_adj == 0
                for a2 in slopes:
                    if a1 == a2:
                        continue
                    v2 = frac_div(1, a1 - a2) * k_adj
                    assert v2.denominator == 1
                    assert v2.numerator % (d_star * l_det * fact) == 0

    # Constructive verification of Arch-Shaped Lemma 2.2(2) on a Type +- rank-2 SCC with g(C) = 2:
    s_q_arch = 2
    h_start_test = 2 * s_q_arch + 1  # 5
    for u in (0, 1):
        for v in (0, 1):
            L = 20
            pi_uz = [] if u == 0 else [(1, 0, -1)]
            pi_zv = [] if v == 1 else [(1, 0, -1)]
            pi_mid = [(0, 1, 1)]  # len 1, weight +1
            l_fix = len(pi_uz) + len(pi_mid) + len(pi_zv)
            rem_l = L - l_fix
            for a in range(2, rem_l - 1):
                b = rem_l - a
                walk = pi_uz + [(0, 0, 1)] * a + pi_mid + [(1, 1, -1)] * b + pi_zv
                assert len(walk) == L
                h = h_start_test
                min_h = h
                cur = u
                for x, y, dw in walk:
                    assert x == cur
                    cur = y
                    h = h + dw
                    if h < min_h:
                        min_h = h
                assert cur == v
                h_end = h
                assert min_h >= min(h_start_test, h_end) - 2 * (s_q_arch - 1)
                if h_end >= 2 * s_q_arch + 1:
                    assert min_h >= 3 > 0

    # Defect 1 Regression: 3-state rank-2 Type +- boundary-gap counterexample!
    # Q = {0, 1, 2}, d_C = 1, edges: 0->0 (+1), 0->1 (0), 0->1 (-1), 1->2 (-1), 2->0 (-1).
    # Simple cycles: (0->0, +1, len 1), (0->1->2->0, -2, len 3), (0->1->2->0, -3, len 3).
    # Here g(C) = gcd(3*1 - (-2), 3*1 - (-3)) = gcd(5, 6) = 1, yet weights L-1, L-2, L-3, L-4 are IMPOSSIBLE!
    wadj_gap = {0: [(0, 1), (1, 0), (1, -1)], 1: [(2, -1)], 2: [(0, -1)]}
    assert math.gcd(5, 6) == 1
    for L_gap in (10, 20, 50):
        wset = exact_walk_weight_set([0, 1, 2], wadj_gap, 0, 0, L_gap)
        assert L_gap in wset and (L_gap - 5) in wset and (L_gap - 6) in wset
        for missing in (L_gap - 1, L_gap - 2, L_gap - 3, L_gap - 4):
            assert missing not in wset
    # Confirm EVERY integer weight in [-L + M_eff, L - M_eff] IS achievable at L = 50 (M_eff = 20):
    wset_50 = exact_walk_weight_set([0, 1, 2], wadj_gap, 0, 0, 50)
    m_eff_gap = 20
    for w_cand in range(-50 + m_eff_gap, 50 - m_eff_gap + 1):
        assert w_cand in wset_50
    # Verify ALL 5 Defect-1 endpoint-margin repairs on this exact 3-state SCC (with scaled M_max = 25, K_adj = 50):
    s_q_gap = 3
    m_c_gap = m_eff_gap  # 20
    m_max_gap = m_c_gap + 2 * (s_q_gap - 1) + 1  # 25 > M_C + 2(s_Q - 1)
    k_adj_gap = 2 * m_max_gap  # 50
    k_star_gap = k_adj_gap  # symbolic K* >= K_adj >= 2 M_max
    l_lift_gap = 20 * k_star_gap  # 1000 (scaled representative of 20 s_Q^3 K*)
    # (1) Step 1 item 6 (W_0 = 0, W_1 = 2*K_adj = 100 on L_lift = 1000):
    #     both W_0, W_1 stay deep inside [-L_lift + M_C, L_lift - M_C] = [-980, 980],
    #     and for EVERY possible wt(pi_orig), choosing W_j in {W_0, W_1} gives Delta_L = 0 or |Delta_L| >= K_adj!
    for w_orig in range(-200, 201):
        d0 = 0 - w_orig
        d1 = 2 * k_adj_gap - w_orig
        chosen_d = 0 if d0 == 0 else (d0 if abs(d0) >= abs(d1) else d1)
        assert chosen_d == 0 or abs(chosen_d) >= k_adj_gap >= 2 * m_max_gap
    # (2) Step 2A-1 interior lifting walk P_lift (weight W_lift = (1/2) * alpha_max * L_lift = 500):
    #     Contrast with old P_max (weight +L_lift): on Delta_cur = -2*L_lift + 1 and wt(b) = -L_lift,
    #     P_max gave Delta_cand = +1 and impossible target W' = L_lift - 1 (MISSING in wadj_gap!).
    #     Interior P_lift gives Delta_cand = -500 + 1 = -499 <= -M_max (safe!), and for ANY Delta_cand in
    #     (-M_max, M_max), exact-zero target W' = W_lift - Delta_cand in [476, 524] lies deep in [-980, 980]!
    w_lift_gap = l_lift_gap // 2  # 500
    assert -l_lift_gap + m_c_gap < w_lift_gap - m_max_gap and w_lift_gap + m_max_gap < l_lift_gap - m_c_gap
    # Direct exact-DP check at L = 50 (scaled M_max = 4, W_lift = 25): every W' in [21, 29] is in wset_50!
    for d_cand_small in range(-4, 5):
        assert (25 - d_cand_small) in wset_50
    # (3) Step 2A-2 B_pen lowering shift s_pen = k*g(C) + K_adj in (K_adj, 2*K_adj):
    #     Even on extreme block 0^{m_0} (weight m_0), m_0 - s_pen <= m_0 - K_adj < m_0 - M_C!
    m0_gap = 2000
    for k_pen in range(1, k_adj_gap):
        s_pen = k_pen + k_adj_gap
        assert -m0_gap + m_c_gap < m0_gap - s_pen < m0_gap - m_c_gap
    # (4) Step 2A-2 Subcase (ii) & Step 2c rank-2 B_first raised m'_L threshold:
    #     (alpha' - alpha_2) * m'_L >= |Delta| + M_max + 4*s_Q^2 forces delta_over >= M_max > M_C + 2(s_Q - 1)!
    delta_over_min = m_max_gap
    assert -m0_gap + m_c_gap < m0_gap + 2 * (s_q_gap - 1) - delta_over_min < m0_gap - m_c_gap
    # (5) Step 2b Bezout shift delta_s = sigma_s * (k_s * g + K*) in +-(K*, 2*K*):
    #     Even for k_s = 1, g = 1 on 0^{L_blk} (weight L_blk), L_blk - (1 + K*) < L_blk - M_C!
    l_blk_gap = 500
    for k_bz in range(1, k_star_gap):
        w_bz_dn = l_blk_gap - (k_bz + k_star_gap)
        w_bz_up = -l_blk_gap + (k_bz + k_star_gap)
        assert -l_blk_gap + m_c_gap < w_bz_dn < l_blk_gap - m_c_gap
        assert -l_blk_gap + m_c_gap < w_bz_up < l_blk_gap - m_c_gap

    # Verify Lemma 2.2(5) non-dipping cyclic rotation on dipping positive and negative cycles
    pos_cyc = [(0, 1, -1), (1, 2, -1), (2, 3, 1), (3, 4, 1), (4, 0, 1)]  # sum = +1, dips -2 from 0
    rot_pos = rotate_cycle_nondipping(pos_cyc, positive=True)
    assert rot_pos[0][0] == 2  # starts at vertex 2 (minimum prefix height)
    neg_cyc = [(0, 1, -1), (1, 2, -1), (2, 3, -1), (3, 4, 1), (4, 0, 1)]  # sum = -1, min at vertex 3
    rot_neg = rotate_cycle_nondipping(neg_cyc, positive=False)
    assert rot_neg[0][0] == 3
    print(
        "PASS [2/6]: Lemma 2.2 (M1/M2 traps, thresholds, (3 s_Q)^{s_Q} cycles, "
        "scaled K_adj/K*, Arch-Shaped walks, 3-state boundary-gap fixes, rotations)"
    )


# ---------------------------------------------------------------------------
# Test 3: Lemma 3.1 (General Shrinking Lemma) & Defect 4 Regressions
# ---------------------------------------------------------------------------


def verify_shrinking_and_defect4_regressions():
    """Verify Lemma 3.1/3.2 on multi-SCC DCAs plus all 4 Defect-4 regression witnesses."""
    # (A) Original 3 multi-SCC / periodic / nested-shield DCAs
    alpha1 = ("0", "1", "2", "3", "4", "5", "6", "7", "8")
    d0_1 = {(0, "0"): (1, 1), (0, "5"): (6, 1)}
    dp_1 = {
        (1, "1"): (2, 0), (2, "0"): (1, 1), (2, "2"): (3, 0), (3, "3"): (4, 0),
        (4, "4"): (5, -1), (5, "2"): (3, 0), (6, "6"): (7, 0), (7, "5"): (6, 1),
        (7, "7"): (8, 0), (8, "8"): (9, -1), (9, "7"): (8, 0),
    }
    for st in (5, 9):
        d0_1[(st, "0")] = (1, 1)
        d0_1[(st, "5")] = (6, 1)
    hill1 = "01" * 8 + "234" * 8
    for r1 in range(0, 6):
        for r2 in range(0, 6):
            sub = hill1[r1 : len(hill1) - r2]
            assert exact_dca_distance(alpha1, d0_1, dp_1, (0,), (0, 5, 9), sub) <= 2 * (r1 + r2) + 16

    alpha2 = ("a", "b", "0", "1")
    d0_2 = {
        (0, "a"): (1, 0), (1, "b"): (0, 0), (0, "0"): (2, 1),
        (1, "0"): (2, 1), (3, "a"): (1, 0), (3, "0"): (2, 1),
    }
    dp_2 = {(2, "0"): (2, 1), (2, "1"): (3, -1), (3, "1"): (3, -1)}
    for w in ("0" * 8 + "1" * 8, "a" * 16, "1" * 16, "00001111abab0011"):
        d_00 = exact_dca_distance(alpha2, d0_2, dp_2, (0,), (0,), w)
        d_33 = exact_dca_distance(alpha2, d0_2, dp_2, (3,), (3,), w)
        d_03 = exact_dca_distance(alpha2, d0_2, dp_2, (0,), (3,), w)
        assert abs(d_00 - d_33) <= 4 and abs(d_00 - d_03) <= 4

    alpha3 = ("+", "0", "1")
    d0_3 = {
        (0, "0"): (1, 1), (0, "+"): (3, 1), (2, "0"): (1, 1),
        (2, "+"): (3, 1), (5, "0"): (1, 1), (5, "+"): (3, 1),
    }
    dp_3 = {
        (1, "0"): (1, 1), (1, "1"): (2, -1), (2, "1"): (2, -1), (3, "+"): (3, 1),
        (3, "0"): (4, 0), (3, "1"): (4, 0), (4, "+"): (5, -1), (4, "0"): (5, -1),
        (4, "1"): (5, -1), (5, "+"): (4, 0), (5, "0"): (4, 0), (5, "1"): (4, 0),
    }
    hill3 = "+" * 8 + "1" + "01+10+1100+1011"
    assert exact_dca_distance(alpha3, d0_3, dp_3, (0,), (0, 2, 5), hill3) == 0
    for r1 in range(0, 5):
        for r2 in range(0, 5):
            sub = hill3[r1 : len(hill3) - r2]
            assert exact_dca_distance(alpha3, d0_3, dp_3, (0,), (0, 2, 5), sub) <= 3 * (r1 + r2) + 6

    # (B) Defect 4a + Defect 1e Regression: Type +- interior lifting walk P_lift with trichotomy!
    # Q={0,1}, alpha_max=+1, alpha_min=-1, s_Q=2, H_high=25, scaled M_max=10, K_adj=20, L_lift=160, W_lift=80
    s_q_4a = 2
    h_high_4a = 4 * s_q_4a * s_q_4a + 4 * s_q_4a + 1  # 25
    m_max_4a = 10
    l_lift = 20 * ipow(s_q_4a, 3) * 1  # 160
    w_lift = l_lift // 2  # 80 = (1/2) * alpha_max * L_lift (deep interior!)
    h_guard = l_lift + 2 * s_q_4a + 1  # 165
    m0_sim = 32000  # multiple of l_lift = 160
    # Test FOUR starting deficits covering startup AND main-scan Outcome I-A (exact0) & Outcome I-B (2B)!
    for init_delta, expected_mode in ((-400, "2B"), (-475, "exact0"), (-680, "2B"), (-715, "exact0")):
        x_l_sim = -init_delta
        drop_len = x_l_sim + h_high_4a
        b1_weights = [-1] * drop_len + [1] * (m0_sim - drop_len)
        assert Fraction(sum(b1_weights), m0_sim) > Fraction(1, 1) - Fraction(1, 4 * s_q_4a * s_q_4a)
        c_e = h_high_4a + x_l_sim + 1
        c_new = h_high_4a + 1
        delta_cur = c_new - c_e  # init_delta <= -M_max
        assert delta_cur <= -m_max_4a
        min_c_new = c_new
        lifted_subblocks = 0
        outcome = None
        idx = 0
        # Startup phase (reaching c_new >= h_guard) + main scan using interior P_lift (weight w_lift)
        while idx < m0_sim and outcome is None:
            sub = b1_weights[idx : idx + l_lift]
            sub_w = sum(sub)
            in_startup = c_new < h_guard
            need_lift = (in_startup and sub_w < l_lift // (4 * s_q_4a)) or (
                not in_startup and c_new + sub_w < h_guard
            )
            if need_lift:
                delta_cand = delta_cur + w_lift - sub_w
                if delta_cand <= -m_max_4a:
                    # Replace with interior P_lift (arch stays >= c_new - 2*(s_Q - 1) >= 3)
                    assert c_new - 2 * (s_q_4a - 1) >= 3
                    c_new = c_new + w_lift
                    c_e = c_e + sub_w
                    delta_cur = c_new - c_e
                    assert delta_cur <= -m_max_4a
                    lifted_subblocks = lifted_subblocks + 1
                elif -m_max_4a < delta_cand < m_max_4a:
                    # Outcome I-A: exact-zero Arch-Shaped cancellation with W' = w_lift - delta_cand!
                    w_exact = w_lift - delta_cand
                    assert w_exact == sub_w - delta_cur
                    assert -l_lift + m_max_4a < w_exact < l_lift - m_max_4a and w_exact > 0
                    assert c_new - 2 * (s_q_4a - 1) >= 3
                    c_new = c_new + w_exact
                    c_e = c_e + sub_w
                    delta_cur = c_new - c_e
                    assert delta_cur == 0
                    outcome = "exact0"
                else:
                    # Outcome I-B: Delta_cand >= +M_max -> hand off to Subcase 2B!
                    assert delta_cand >= m_max_4a and delta_cand <= 2 * l_lift
                    assert c_new - 2 * (s_q_4a - 1) >= 3
                    c_new = c_new + w_lift
                    c_e = c_e + sub_w
                    delta_cur = c_new - c_e
                    assert delta_cur == delta_cand and c_e <= h_guard + 2 * l_lift
                    outcome = "2B"
            else:
                for step in sub:
                    c_new = c_new + step
                    c_e = c_e + step
                    if c_new < min_c_new:
                        min_c_new = c_new
            idx = idx + l_lift
        assert min_c_new >= 1 and outcome == expected_mode
        assert lifted_subblocks <= 4 * s_q_4a + 4 * s_q_4a * (x_l_sim // l_lift + 2)

    # (C) Defect 4b Regression: BOTH 5-state Type + (alpha_min=0) AND Type - (alpha_max=0) bridge witnesses!
    # Witness 1 (5-state 0-cycle + 0-self-loop at 4 + (+1)-self-loops at 0,1,2,3; N_C = 4):
    edges_5plus = [
        (0, 1, 0), (1, 2, 0), (2, 3, 0), (3, 4, 0), (4, 0, 0),
        (4, 4, 0), (0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1),
    ]
    wadj_5p = {}
    for u, v, w in edges_5plus:
        wadj_5p.setdefault(u, []).append((v, w))
    # Confirm short N_C = 4 bridge fails (min weight 4 > 0):
    w4_min, _ = dp_walk_weights([0, 1, 2, 3, 4], wadj_5p, 0, 0, 4)
    assert w4_min == 4
    # Now run repaired Step 1 item 4 (Eulerian zero-weight cycle deletion) on pi_orig of length x_l + L_br!
    # Take x_l_5 = 60 (divisible by all simple cycle lengths <= 5: lcm(1..5)=60), pi_orig = 0->1->2->3->4->(4^k)->0
    x_l_5 = 60
    l_br_5 = 200  # enough so 4->4 appears >= x_l_5 + 1 times
    pi_orig_5p = (
        [(0, 1, 0), (1, 2, 0), (2, 3, 0), (3, 4, 0)]
        + [(4, 4, 0)] * (x_l_5 + l_br_5 - 5)
        + [(4, 0, 0)]
    )
    assert len(pi_orig_5p) == x_l_5 + l_br_5 and sum(e[2] for e in pi_orig_5p) == 0
    path0, cycs = peel_simple_cycles(0, pi_orig_5p)
    # Count zero-weight simple cycles
    counts = {}
    for c in cycs:
        counts[c] = counts.get(c, 0) + 1
    chosen = next(c for c, cnt in counts.items() if sum(e[2] for e in c) == 0 and cnt >= x_l_5 // len(c) + 1)
    counts[chosen] = counts[chosen] - (x_l_5 // len(chosen))
    assert counts[chosen] >= 1  # connectivity preserved!
    rem_edges = list(path0)
    for c, cnt in counts.items():
        for _ in range(cnt):
            rem_edges.extend(c)
    p_br_5p = build_eulerian_walk(0, rem_edges)
    assert len(p_br_5p) == l_br_5
    assert sum(e[2] for e in p_br_5p) == sum(e[2] for e in pi_orig_5p)  # Delta_L = 0 identically!

    # Witness 1-dual (Type - with alpha_max=0: negate all weights of edges_5plus):
    pi_orig_5m = [(u, v, -w) for u, v, w in pi_orig_5p]
    p_br_5m = [(u, v, -w) for u, v, w in p_br_5p]
    assert len(p_br_5m) == l_br_5 and sum(e[2] for e in p_br_5m) == sum(e[2] for e in pi_orig_5m)  # Delta_L = 0!
    # Also test Case 5ii (pi_orig_5m takes negative cycles instead of 0-cycles -> bridge via gamma_0 gives Delta_L > 0!)
    pi_neg_heavy = [(0, 0, -1)] * (x_l_5 + l_br_5)
    # Bridge via gamma_0 (0->1->2->3->4->4^{l_br-5}->0) has weight 0, so Delta_L = 0 - (-(x_l_5+l_br_5)) > 0!
    delta_l_5m_heavy = 0 - sum(e[2] for e in pi_neg_heavy)
    assert delta_l_5m_heavy > 0

    # Witness 2 (5-state mixed-edge Type + SCC where N_C = 4 gave Delta_L = +2 > 0):
    edges_mix = [
        (0, 1, 0), (1, 2, 0), (2, 3, -1), (3, 4, 1), (4, 0, 0),
        (0, 0, 1), (4, 0, 1), (1, 4, 0), (3, 0, 1), (1, 3, 1),
    ]
    wadj_mix = {}
    for u, v, w in edges_mix:
        wadj_mix.setdefault(u, []).append((v, w))
    w_nc4, _ = dp_walk_weights([0, 1, 2, 3, 4], wadj_mix, 0, 2, 4)
    w_long_mix, _ = dp_walk_weights([0, 1, 2, 3, 4], wadj_mix, 0, 2, 64)
    assert w_nc4 == 2 and w_long_mix == 0  # old N_C=4 bridge failed!
    # Repaired Eulerian zero-cycle deletion on 0->1->2->(3->4->0->1->2)^{12} (zero-weight 5-cycle!):
    zcyc5 = [(2, 3, -1), (3, 4, 1), (4, 0, 0), (0, 1, 0), (1, 2, 0)]
    pi_mix = [(0, 1, 0), (1, 2, 0)] + zcyc5 * (x_l_5 // 5 + 3)
    path_m, cycs_m = peel_simple_cycles(0, pi_mix)
    assert len(cycs_m) == x_l_5 // 5 + 3
    rem_m = list(path_m)
    for c in cycs_m[x_l_5 // 5 :]:  # delete x_l_5/5 = 12 copies, keeping 3 >= 1!
        rem_m.extend(c)
    p_br_mix = build_eulerian_walk(0, rem_m)
    assert len(p_br_mix) == len(pi_mix) - x_l_5
    assert sum(e[2] for e in p_br_mix) == sum(e[2] for e in pi_mix)  # Delta_L = 0 identically!

    # (D) Defect 4c, 4d & Defect 1 Regressions: visited-vertex gamma'^k (W_br = 0) + exact L_lift / m_0 slack dominance for s_Q = 1..20!
    for s_q in range(1, 21):
        c_br = 3 * ipow(3 * s_q, s_q) + 20 * s_q * s_q
        # Symbolic K_adj = 2 * M_max, K* = K_adj * s_q!, x_L >= K*
        m_max_u = 100 * ipow(s_q, 6) + 1
        k_adj_u = 2 * m_max_u
        k_u = k_adj_u * math.factorial(s_q)
        x_u = k_u
        l_lift_u = 20 * ipow(s_q, 3) * k_u
        l_br_u = c_br * x_u
        m0_u = 1000 * ipow(s_q, 5) * c_br * x_u
        assert l_lift_u <= l_br_u and l_lift_u >= 40 * ipow(s_q, 3) * m_max_u
        assert m0_u % l_lift_u == 0 and m0_u % k_u == 0
        assert 20 * ipow(s_q, 3) + 4 <= 2 * c_br + 1
        # Worst-case |Delta'_L| <= (2 C_br + 1) x_L + (4 s_Q + 2) K_adj <= 3 C_br x_L
        delta_prime_bound = (2 * c_br + 1) * x_u + (4 * s_q + 2) * k_adj_u
        assert delta_prime_bound <= 3 * c_br * x_u
        delta_prime_max = 3 * c_br * x_u
        # Raised m'_L threshold: (alpha' - alpha_2) m'_L >= |Delta'_L| + M_max + 4 s_Q^2
        m_p_l_max = s_q * s_q * (delta_prime_max + m_max_u + 4 * s_q * s_q) + k_u
        assert m_p_l_max < m0_u
        delta_over_max = 2 * m_p_l_max + 2 * s_q * s_q
        assert delta_over_max <= 10 * s_q * s_q * c_br * x_u
        down_slack = Fraction(3, 4 * s_q * s_q) * m0_u - m_max_u
        assert down_slack > delta_over_max, f"m0 down_slack failed at s_Q={s_q}"
        up_slack = Fraction(1, 4 * s_q * s_q) * m0_u - m_max_u
        assert up_slack > delta_prime_max and up_slack > (2 * c_br + 1) * x_u + 4 * l_lift_u
        # Subcase 2B L164 extended block slope margin: 2 L_lift << (1 / (8 s_Q^2)) m_0
        assert 2 * l_lift_u * 8 * s_q * s_q < m0_u
    # Exact rank-2 residue congruence for g(C_{i_a}) | delta_over with raised m'_L threshold:
    d_star_4 = lcm_range(10 * ipow(4, 3))
    l_det_4 = lcm_range(2 * 16)
    k_base_4 = d_star_4 * l_det_4 * l_det_4 * math.factorial(4)
    m_max_4 = 100 * ipow(4, 6) + 1
    k_adj_4 = 2 * ceil_div(m_max_4, k_base_4) * k_base_4
    k_star_4 = k_adj_4 * math.factorial(4)
    g_ia = 6
    assert k_adj_4 >= 2 * m_max_4 and k_adj_4 % g_ia == 0 and k_star_4 % (4 * g_ia) == 0
    alpha_p = Fraction(3, 4)
    alpha_2 = Fraction(1, 3)
    delta_p_l = -2 * k_adj_4
    m_l = frac_div(-delta_p_l, alpha_p - alpha_2)
    assert m_l.denominator == 1 and m_l.numerator % 4 == 0 and m_l.numerator % d_star_4 == 0
    assert delta_p_l + m_l * alpha_p - m_l * alpha_2 == 0
    m_p_l = ceil_frac(frac_div(-delta_p_l + m_max_4 + 64, (alpha_p - alpha_2) * k_star_4)) * k_star_4
    term2 = alpha_p * m_p_l
    assert term2.denominator == 1 and term2.numerator % g_ia == 0
    assert (alpha_p - alpha_2) * m_p_l - (-delta_p_l) - 64 >= m_max_4
    print(
        "PASS [3/6]: Lemma 3.1/3.2 + Defects 1 & 4 regressions "
        "(Type +- P_lift trichotomy, 5-state Type +/- bridges, W_br=0, L_lift/m_0)"
    )


# ---------------------------------------------------------------------------
# Test 4: Lemma 4.2 (EstHill) — Defects 3 & 5 Regressions + Parameter Chain
# ---------------------------------------------------------------------------


def verify_esthill_defect3_and_defect5_regressions():
    """Verify repaired Step 2c (5-state buffer dip & elevated Low-Zone), Step 2a, Type +- lifting, and params."""
    # (A) Defect 3a Regression: 5-state intermediate-buffer-dip DCA!
    # C_1 (rank-2 Type +, alpha in [0, 1/2], len 10*s_Q^2*m_mac = 250*m_mac, planned slope 1/2 -> climbs +125 m_mac)
    # -> B_1 (short C_mid alpha = -1, drops from 125 m_mac back to H_mid = 61)
    # -> C_2 (rank-1 Type +, alpha = 1/2, climbs +125 m_mac) -> B_b (drains to 0).
    s_q = 5
    h_mid = 2 * s_q * s_q + 2 * s_q + 1  # 61
    m_mac = 10000
    ell1 = 10 * s_q * s_q * m_mac  # 2,500,000
    # Drift error on C_1: -e_drift = -200 (would crash B_1 exit from 61 to -139 < 0 if skipped!)
    e_drift = 200
    e_prime_tot = 600  # multiple of K* (simulated unit), >= 2 * e_drift
    h_start_b1_plan = h_mid + ell1 // 2  # 1,250,061
    h_start_b1_actual = h_start_b1_plan - e_drift  # 1,249,861 > 6 * m_mac!
    h_end_b1_plan = h_mid  # 61
    # Unrepaired height at end of B_1 would be 61 - 200 = -139 < 0:
    assert h_end_b1_plan - e_drift < 0
    # Repaired Step 2c catches B_1 dipping below 3 * m_mac = 30,000!
    assert h_end_b1_plan < 3 * m_mac and h_start_b1_actual > 6 * m_mac
    # Upper portion of B_1 drops from h_start_b1_actual down to 3 * m_mac using gamma_-^* (alpha_-^* = -1):
    alpha_p = Fraction(1, 2)
    alpha_m = Fraction(-1, 1)
    m_del = frac_div(2 * e_prime_tot, alpha_p - alpha_m)  # 1200 / (3/2) = 800
    assert m_del.denominator == 1 and int(m_del) == 800
    # Insert 800 steps of gamma'_+ (slope +1/2 -> +400) at end of C_1, delete 800 steps of gamma_-^* (slope -1 -> +800) in upper B_1
    gain_total = int(m_del * alpha_p - m_del * alpha_m)
    assert gain_total == 2 * e_prime_tot == 1200
    # Check heights everywhere along B_1 and entry of C_2 after upward lift!
    h_upper_min_after = 3 * m_mac - e_drift + gain_total
    h_end_b1_after = h_end_b1_plan - e_drift + gain_total  # 61 - 200 + 1200 = 1061
    assert h_upper_min_after > 2 * m_mac > 0
    assert h_end_b1_after == 1061 >= h_mid + e_prime_tot > 0
    # Symmetric backward drop -(2 * e_prime_tot - e_drift) = -1000 at (C_2, B_b) cancels back to exact h_end = 0!
    d_drop = 2 * e_prime_tot - e_drift  # 1000
    h_end_final = 0 - e_drift + gain_total - d_drop
    assert h_end_final == 0

    # (B) Defect 3b Regression: Elevated Low-Zone excursion with NO positive cycle in B_a!
    # s_Q = 3, anchored/elevated threshold = 2*s_Q = 6; elevated C_1 sits at c^* = 2*s_Q + 1 = 7!
    # B_a rises from anchored h_start = 5 to c^* = 7 (gain +2 = s_Q - 1, acyclic path, NO gamma_+ in B_a!).
    # B_1 then rises from c^* = 7 to H_mid = 25 (gain +18 > s_Q - 1 -> MUST contain gamma_+!).
    s_q_3b = 3
    h_mid_3b = 2 * s_q_3b * s_q_3b + 2 * s_q_3b + 1  # 25
    h_start_3b = 5  # <= 2*s_Q = 6
    c_star_elev = 2 * s_q_3b + 1  # 7
    assert c_star_elev - h_start_3b <= s_q_3b - 1  # B_a needs no positive cycle!
    assert h_mid_3b - h_start_3b > s_q_3b - 1  # Full prefix W_pre = B_a C_1 B_1 MUST contain gamma_+!
    # Subcase A (gamma_+ touches C_1): Arch-Shaped Lemma 2.2(2) inside last m' steps of C_1 from c^* = 7 to 7 + 2*E'
    # stays >= min(7, 7 + 2*E') - 2*(s_Q - 1) = 7 - 4 = 3 > 0!
    assert c_star_elev - 2 * (s_q_3b - 1) == 3 > 0
    # Subcase B (gamma_+ in B_j before elevated C_{j+1}): non-dipping rotation stays >= h >= 1,
    # and chopping m_ins (multiple of D*) off C_{j+1} changes weight by 0!
    # Subcase C (gamma_+ in B_1 right before High-Zone C_2): B_a and C_1 have ZERO drift error -> exact!
    assert h_start_3b + (c_star_elev - h_start_3b) + 0 == c_star_elev

    # (C) Defect 5a Regression: Type +- macro-boundary dip in Completeness!
    # Word u = +^{H_high} -^{H_high - 1} a^{m - 4 H_high} +^{H_high - 1} -^{H_high}
    # dips to c_u(t_in) = 1 < H_high - s_Q at first macro-boundary t_in!
    s_q_5a = 2
    h_high_5a = 4 * s_q_5a * s_q_5a + 4 * s_q_5a + 1  # 25
    m_c_5a = 200
    g_c_5a = 1
    l_in = 10000  # >= m_mac
    # Even worst case where W_in dropped at alpha_min = -1 from c_u(tau_up) = 10001 down to c_u(t_in) = 1:
    c_tau_up = l_in + 1
    c_t_in = 1
    h_in_new = h_high_5a + m_c_5a + 2 * s_q_5a  # 229
    w_new = h_in_new - c_tau_up  # -9772
    # Check BOTH ends of [alpha_min * L_in + M_C, alpha_max * L_in - M_C] = [-9800, +9800]:
    assert -l_in + m_c_5a < w_new < l_in - m_c_5a
    # Check arch positivity: min(c_tau_up, h_in_new) - 2*(s_Q - 1) = 229 - 2 = 227 > 0!
    assert min(c_tau_up, h_in_new) - 2 * (s_q_5a - 1) > 0
    # Also check flat case c_tau_up = H_high = 25, c_t_in = 1 -> w_new = 229 - 25 = +204 in (-9800, 9800)!
    assert -l_in + m_c_5a < (h_in_new - h_high_5a) < l_in - m_c_5a

    # (D) Defect 2 + Defect 5b Regressions: Step 2a Pass 1 + Pass 2 (threshold +(8*s_Q + 6)*L_blk, j >= 4*s_Q only)!
    # (D1) Original all-non-lifted-(W_min + 1) adversary
    s_q_5b = 2
    h_mid_5b = 2 * s_q_5b * s_q_5b + 2 * s_q_5b + 1  # 13
    l_blk_5b = 20
    orig_5b = [-16] * 15 + [16] * 25 + [-15] * 10
    _seq_5b, hs_5b, p2_5b = run_step2a_pass1_pass2(
        s_q_5b, 200, h_mid_5b, l_blk_5b, 16, -16, orig_5b, 200 + sum(orig_5b)
    )
    assert min(hs_5b) >= h_mid_5b + 2 * l_blk_5b and p2_5b <= len(orig_5b) // 2

    # (D2) EXACT counterexample 1 (s_Q=2, H_0=H_mid=13, L_blk=1000, W_up=500, W_min=-1000):
    #      orig = [-1000]*5 + [1000]*5 + [0]*2 (H_exit_plan = 13).
    #      Old rule (threshold +6*L_blk, lowering j=0) crashed hs[1] = 13 - 1000 = -987 < 0!
    orig_ce1 = [-1000] * 5 + [1000] * 5 + [0] * 2
    assert 13 + (-1000) == -987 < 0  # confirms old j=0 lowering crashed
    seq_ce1, hs_ce1, p2_ce1 = run_step2a_pass1_pass2(2, 13, 13, 1000, 500, -1000, orig_ce1, 13)
    assert p2_ce1 == 0 and min(hs_ce1) == 13 > 0 and hs_ce1[-1] == 7513 <= 13 + (8 * 2 + 6) * 1000

    # (D3) EXACT counterexample 2 (s_Q=10, H_0=H_mid=221, L_blk=3000, W_up=1000, W_min=-3000):
    #      orig = [-3000]*6 + [1000]*34 + [0]*10 (H_exit_plan = 16221).
    #      Old rule crashed hs[1] = -2779 < 0 (and even reverse-order j=5, j=4 crashed hs[6] = -1779 < 0)!
    orig_ce2 = [-3000] * 6 + [1000] * 34 + [0] * 10
    assert 221 + (-3000) == -2779 < 0
    assert 221 + 4 * 1000 + 2 * (-3000) == -1779 < 0
    seq_ce2, hs_ce2, p2_ce2 = run_step2a_pass1_pass2(
        10, 221, 221, 3000, 1000, -3000, orig_ce2, 221 + sum(orig_ce2)
    )
    assert p2_ce2 == 0 and min(hs_ce2) == 221 > 0 and hs_ce2[-1] == 40221 <= 16221 + (8 * 10 + 6) * 3000

    # (D4) Combined startup + non-startup Pass-2 stress witness (s_Q=2, startup_cap=8):
    #      Lifts BOTH startup blocks (0..4, +7500) AND 17 non-startup blocks (in 8..32, +25500),
    #      pushing total excess (+33000) above (8*2+6)*1000 = 22000 so Pass 2 genuinely fires!
    #      Verifies Pass 2 lowers ONLY j >= 8 (never touches 0..7) and stays strictly > 0 everywhere!
    orig_ce3 = [-1000] * 5 + [0] * 3 + [-1000] * 25 + [1000] * 30
    h_exit_ce3 = 13 + sum(orig_ce3)  # 13 == H_mid
    seq_ce3, hs_ce3, p2_ce3 = run_step2a_pass1_pass2(2, 13, 13, 1000, 500, -1000, orig_ce3, h_exit_ce3)
    assert p2_ce3 > 0 and min(hs_ce3) == 13 > 0 and min(hs_ce3[8:]) >= 13 + 2000
    assert seq_ce3[:5] == [500] * 5  # startup blocks were NEVER lowered in Pass 2!

    # (E) Defect 3 Regression: Case (buf-dip) Markov shortest-interval in-place deletion!
    # (E1) EXACT +10/-14 self-loop counterexample: P_up starts at 7*m_mac, climbs +10*m_mac, drops -14*m_mac to 3*m_mac!
    m_mac_bd = 50
    m_del_bd = 10
    p_up_self = [(0, 0, 1)] * (10 * m_mac_bd) + [(0, 0, -1)] * (14 * m_mac_bd)
    # Confirm arbitrary Eulerian re-ordering (taking -1 self-loops first) crashes to -7*m_mac + m_del < 0!
    euler_bad_min = 7 * m_mac_bd - (14 * m_mac_bd - m_del_bd)
    assert euler_bad_min == -340 < 0
    # Run Markov shortest-interval in-place deletion of m_del_bd copies of (0 -> 0, -1)!
    sig_neg_self = canonical_cycle_sig(((0, 0, -1),))
    p_up_fixed, max_span_1, n_copies_1 = markov_inplace_delete_cycle(0, p_up_self, sig_neg_self, m_del_bd)
    assert n_copies_1 == 14 * m_mac_bd and max_span_1 == 1
    # Trace exact height profile starting from 7*m_mac + alpha'_+*m_del (even without +alpha'_+*m_del gain!):
    h_bd = 7 * m_mac_bd
    min_h_bd = h_bd
    for _u, _v, dw in p_up_fixed:
        h_bd = h_bd + dw
        if h_bd < min_h_bd:
            min_h_bd = h_bd
    assert min_h_bd == 3 * m_mac_bd + m_del_bd > 3 * m_mac_bd > 2 * m_mac_bd > 0
    assert h_bd == 3 * m_mac_bd + m_del_bd

    # (E2) Adversarial nested-inner-walk counterexample!
    # gamma_-^* = (0 -(-1)-> 1 -(0)-> 0) (len 2, wt -1).
    # Copy #1 has a HUGE +10*m_mac inner closed walk at vertex 1: (1 -(+1)-> 1)^{10*m_mac};
    # followed by 14*m_mac short-span copies of gamma_-^* (each carrying a tiny 4-edge inner walk 1->2->1->2->1
    # of net weight 0 and max drop -2 at vertex 1, testing non-trivial inner-walk splicing onto the kept copy!).
    tiny_inner = [(1, 2, -1), (2, 1, 1), (1, 2, -1), (2, 1, 1)]  # closed walk at 1, len 4, wt 0
    big_copy = [(0, 1, -1)] + [(1, 1, 1)] * (10 * m_mac_bd) + [(1, 0, 0)]
    short_copy = [(0, 1, -1)] + tiny_inner + [(1, 0, 0)]
    p_up_nested = big_copy + short_copy * (14 * m_mac_bd - 1)
    # Naive deletion of big_copy (re-splicing its +10*m_mac inner walk onto the last copy) crashes to -7*m_mac < 0!
    assert 7 * m_mac_bd - (14 * m_mac_bd - 1) < 0
    # Markov shortest-interval deletion skips big_copy (span 502) and deletes k=5 shortest-span copies (span 6)!
    sig_neg_2 = canonical_cycle_sig(((0, 1, -1), (1, 0, 0)))
    k_del_2 = 5
    p_up_nfixed, max_span_2, n_copies_2 = markov_inplace_delete_cycle(0, p_up_nested, sig_neg_2, k_del_2)
    assert n_copies_2 == 14 * m_mac_bd and max_span_2 == 6
    # Verify exact Markov height perturbation bound and strict positivity (> 2*m_mac everywhere)!
    h_old_min = 3 * m_mac_bd
    h_n = 7 * m_mac_bd
    min_h_n = h_n
    for _u, _v, dw in p_up_nfixed:
        h_n = h_n + dw
        if h_n < min_h_n:
            min_h_n = h_n
    # Bound: drop below h_old_min is <= 2 * k * max_span <= 2 * 5 * 6 = 60, actually here min_h_n >= 3*m_mac - 2!
    assert min_h_n >= h_old_min - 2 * k_del_2 * max_span_2
    assert min_h_n > 2 * m_mac_bd > 0
    assert h_n == 3 * m_mac_bd + k_del_2

    # (F) Defect 2, 3 & 5c Regression: Full Section 4.2 (EstHill) & Section 4.3 (EstChain) zeta^2 parameter chains + shifted Bezout!
    for s_q_c in (1, 2, 3):
        n_cyc = ipow(3 * s_q_c, s_q_c)
        d_star = lcm_range(10 * ipow(s_q_c, 3))
        l_det = lcm_range(2 * s_q_c * s_q_c)
        fact = math.factorial(s_q_c)
        k_base = d_star * l_det * l_det * fact
        m_max_c = 100 * ipow(s_q_c, 6) + 1000  # representative M_max >= M_C + N_C + 100 s_Q^6 + N_M + 1
        k_adj = 2 * ceil_div(m_max_c, k_base) * k_base
        k_star = k_adj * fact
        p_s = 2 * k_star  # representative P_S = N_S + K*
        beta = Fraction(1, 40)
        # Verify BOTH EstHill (S_max = 21 s_Q^4) AND EstChain (S_max^chain = s_Q * S_max = 21 s_Q^5)!
        for s_max in (21 * ipow(s_q_c, 4), 21 * ipow(s_q_c, 5)):
            zeta = frac_div(beta, 1000 * s_q_c * s_q_c * s_max * s_max)
            k_mac = ceil_frac(frac_div(1, zeta))
            delta_s = frac_div(zeta * zeta, 1000000 * ipow(s_q_c, 6) * n_cyc * s_max)
            lam = ceil_frac(frac_div(2, delta_s))
            delta_h = frac_div(beta, 100 * lam)
            l_blk = ceil_frac(frac_div(1000 * ipow(s_q_c, 6) * lam, delta_h) + 100 * s_q_c * s_q_c * m_max_c) * k_star
            n_min = max(
                ceil_frac(frac_div(1000 * s_q_c * s_max, delta_s)),
                ceil_frac(frac_div(1000, delta_h)),
                ceil_div(10 * p_s, l_blk),
                ceil_frac(frac_div(100, beta)),
            )
            m_test = (n_min + 1) * k_mac * l_blk + 10 * p_s + 1
            n_nu = m_test // (k_mac * l_blk)
            m_mac_c = n_nu * l_blk
            # Verify ALL small-m cutoff inequalities!
            assert n_nu >= n_min
            assert frac_div(k_mac * l_blk, m_test) < beta * Fraction(1, 100)
            assert frac_div(m_test, m_mac_c) < frac_div(3, zeta)
            assert m_mac_c >= 10 * p_s
            assert delta_h * m_mac_c >= 1000 * l_blk
            assert frac_div(2, lam) + frac_div(2, n_nu) <= 2 * delta_s
            assert Fraction(1, n_nu) <= beta * Fraction(1, 100)
            assert (8 * s_q_c + 6) * s_max * l_blk < delta_s * m_test
            assert 2 * s_max * k_star < delta_s * m_test
            # Verify Eq. (4.1) sandwich bounds (High-Zone & Low-Zone)
            assert frac_div((2 + 4 * lam) * s_q_c * s_q_c, l_blk) <= delta_s * Fraction(1, 100)
            assert frac_div(200 * ipow(s_q_c, 6), l_blk) <= delta_s * Fraction(1, 100)
            # Verify Step 2b slack > 2 K* + M_max and Step 2c block size m' << m_mac / 100
            assert l_blk >= 100 * s_q_c * s_q_c * m_max_c * k_star
            e_p_tot = ceil_frac(frac_div(12 * delta_s * m_test, k_star)) * k_star
            assert e_p_tot <= 13 * delta_s * m_test
            m_prime = ceil_div(100 * ipow(s_q_c, 4) * e_p_tot, l_blk) * l_blk
            assert 100 * m_prime < m_mac_c
            # Verify Markov shortest-interval deletion for worst-case |P_up| = m_test (covers BOTH EstHill & EstChain!)
            pigeonhole_mult = frac_div(2 * m_mac_c, s_q_c * n_cyc)
            k_max = 26 * s_q_c * delta_s * m_test
            assert k_max + 1 < pigeonhole_mult * Fraction(1, 2)
            markov_perturb = 2 * k_max * frac_div(s_q_c * n_cyc * m_test, m_mac_c)
            assert markov_perturb < m_mac_c * Fraction(1, 100)

    # Verify shifted Bezout mod K*: delta_s = sigma_s * (k_s * g(C_s) + K*) in +-(K*, 2*K*) when k_s >= 1!
    g1, g2 = 4, 6
    k_ex = 12 * 12 * 24
    g_star = math.gcd(g1, g2)
    for err in range(-20, 21, g_star):
        for s1 in (1, -1):
            for s2 in (1, -1):
                found = False
                for k1 in range(k_ex // g1):
                    rem = (-err - s1 * k1 * g1) % k_ex
                    if rem % g2 == 0:
                        k2 = (rem // g2) if s2 == 1 else ((k_ex - rem) % k_ex) // g2
                        if 0 <= k2 < k_ex // g2:
                            d1 = 0 if k1 == 0 else s1 * (k1 * g1 + k_ex)
                            d2 = 0 if k2 == 0 else s2 * (k2 * g2 + k_ex)
                            if (err + d1 + d2) % k_ex == 0:
                                assert d1 == 0 or (k_ex < abs(d1) < 2 * k_ex)
                                assert d2 == 0 or (k_ex < abs(d2) < 2 * k_ex)
                                found = True
                                break
                assert found

    print(
        "PASS [4/6]: Lemma 4.2 & 4.3 (EstHill/EstChain) + Defects 1-3 & 5 regressions "
        "(Step 2a startup guards, buf-dip Markov deletion, shifted Bezout, zeta^2 cutoff chain)"
    )


# ---------------------------------------------------------------------------
# Test 5: Theorem 5.3 (Telescopic (4/tau)-Robustness) & Theorem 6.1
# ---------------------------------------------------------------------------


def verify_telescopic_robustness_and_amplification():
    """Verify Theorem 5.3 (active-weighted telescopic (4/tau)-robustness + shifted leaf) & Theorem 6.1."""
    B = 6
    kappa = 2
    tau = Fraction(1, 10)
    beta0 = Fraction(1, 40)

    def lcg_stream(seed):
        x = seed
        while True:
            x = (1103515245 * x + 12345) % 2147483648
            yield x

    def check_node(depth, gen, active_mask):
        if depth == 0:
            mu = active_mask
            f_true = Fraction(next(gen) % 4, 20)
            d_val = Fraction(next(gen) % 5, 40)
            tilde_w = min(Fraction(1, 1), f_true + d_val)
            assert tilde_w <= f_true + frac_div(4, tau) * d_val + tau
            return mu, f_true, d_val, tilde_w

        children = []
        for j in range(B):
            mu_j = active_mask[j]
            if mu_j == 0 or (isinstance(mu_j, tuple) and sum(mu_j) == 0):
                children.append((0, Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)))
            else:
                children.append(check_node(depth - 1, gen, mu_j))

        mu_I = sum(c[0] for c in children)
        ft_c = [c[1] for c in children]
        d_c = [c[2] for c in children]
        tw_c = [c[3] for c in children]
        mu_c = [c[0] for c in children]

        full_child = max(mu_c)
        d_I = sum((Fraction(mu_c[j], mu_I) * d_c[j] for j in range(B) if mu_c[j] > 0), Fraction(0, 1))

        eligible = [
            (u, v)
            for u in range(B)
            for v in range(u + kappa - 1, B)
            if all(mu_c[j] == full_child for j in range(u, v + 1))
        ]

        true_edges = []
        if eligible and (next(gen) % 3 != 0):
            u1, v1 = eligible[next(gen) % len(eligible)]
            true_edges.append((u1, v1))
            rem = [(u, v) for (u, v) in eligible if u > v1]
            if rem and (next(gen) % 2 == 0):
                true_edges.append(rem[next(gen) % len(rem)])

        covered = {j for u, v in true_edges for j in range(u, v + 1)}
        ft_I = sum(
            (Fraction(mu_c[j], mu_I) * ft_c[j] for j in range(B) if j not in covered and mu_c[j] > 0),
            Fraction(0, 1),
        )

        e_hat = {}
        for u, v in true_edges:
            d_uv = sum((d_c[j] for j in range(u, v + 1)), Fraction(0, 1)) * Fraction(1, v - u + 1)
            hat_h = min(Fraction(1, 1), Fraction(1, 4) * tau + d_uv + beta0)
            if hat_h <= Fraction(3, 4) * tau:
                e_hat[(u, v)] = hat_h
            else:
                assert d_uv > Fraction(1, 4) * tau

        for _ in range(next(gen) % 4):
            if eligible:
                e = eligible[next(gen) % len(eligible)]
                if e not in e_hat:
                    e_hat[e] = Fraction(next(gen) % 4, 4) * tau

        if not e_hat:
            tw_I = sum(
                (Fraction(mu_c[j], mu_I) * tw_c[j] for j in range(B) if mu_c[j] > 0),
                Fraction(0, 1),
            )
        else:
            INF = Fraction(1000000, 1)
            dp = [[INF, INF] for _ in range(B + 1)]
            dp[0][0] = Fraction(0, 1)
            for pos in range(B):
                for used in (0, 1):
                    if dp[pos][used] == INF:
                        continue
                    w_pos = Fraction(mu_c[pos], mu_I) * tw_c[pos] if mu_c[pos] > 0 else Fraction(0, 1)
                    if dp[pos][used] + w_pos < dp[pos + 1][used]:
                        dp[pos + 1][used] = dp[pos][used] + w_pos
                    for (u, v), hval in e_hat.items():
                        if u == pos:
                            w_sc = Fraction((v - u + 1) * full_child, mu_I) * hval
                            if dp[pos][used] + w_sc < dp[v + 1][1]:
                                dp[v + 1][1] = dp[pos][used] + w_sc
            tw_I = dp[B][1]

        assert tw_I <= ft_I + frac_div(4, tau) * d_I + tau
        return mu_I, ft_I, d_I, tw_I

    full_d1 = tuple(10 for _ in range(B))
    tree_d2 = ((0, 3, 10, 10, 10, 4), full_d1, full_d1, full_d1, full_d1, (10, 10, 7, 0, 0, 0))
    for seed in range(1, 61):
        check_node(2, lcg_stream(seed * 997), tree_d2)

    # Shifted-leaf repair bound on {0^t 1^t}^*
    d0_ln = {(0, "0"): (1, 1), (2, "0"): (1, 1)}
    dp_ln = {(1, "0"): (1, 1), (1, "1"): (2, -1), (2, "1"): (2, -1)}
    shifted_leaf = "11" + "0011" * 3 + "00"
    assert exact_dca_distance(("0", "1"), d0_ln, dp_ln, (0,), (0, 2), shifted_leaf) == 2

    # Theorem 6.1 amplification recurrence
    for B_amp in (16, 64, 256):
        for k_amp in (2, 4, 8):
            frac = Fraction(k_amp, B_amp)
            delta = Fraction(1, 20)
            delta_child_A = frac_div(delta, Fraction(1, 1) - frac)
            assert (Fraction(1, 1) - frac) * delta_child_A == delta
            assert delta_child_A >= (Fraction(1, 1) + frac) * delta

            delta_samp = Fraction(k_amp, 2 * B_amp) * delta
            delta_walk = (Fraction(1, 1) - Fraction(k_amp, 2 * B_amp)) * delta
            assert delta_samp + delta_walk == delta
            delta_child_B = frac_div(delta_walk, Fraction(1, 1) - frac)
            assert (Fraction(1, 1) - frac) * delta_child_B == delta_walk
            assert delta_child_B >= (Fraction(1, 1) + Fraction(k_amp, 2 * B_amp)) * delta

            cur = delta
            steps = 0
            while cur < Fraction(1, 2):
                cur = cur * (Fraction(1, 1) + Fraction(k_amp, 2 * B_amp))
                steps = steps + 1
            assert steps <= 40 * B_amp
    print("PASS [5/6]: Theorem 5.3 (Telescopic (4/tau)-robustness + shifted leaf) & Theorem 6.1 amplification")


# ---------------------------------------------------------------------------
# Test 6: Section 7 Multi-SCC Assembly — Defects 1 & 2 Regressions (M4, M5) + Margins
# ---------------------------------------------------------------------------


def verify_section7_m4_m5_and_margins():
    """Verify M4 completeness (Defect 1), M5 soundness (Defect 2), N_prof bound, and exact margins."""
    # (A) Defect 1 Regression: M4 recognizing L(M4) = a {0^t 1^t : t >= 1}^* (d_S = 2, S_0={q1}, S_1=empty)!
    alph_m4 = ("a", "0", "1")
    d0_m4 = {(0, "a"): (1, 0), (1, "0"): (2, 1)}
    dp_m4 = {(2, "0"): (2, 1), (2, "1"): (1, -1), (1, "1"): (1, -1)}
    # Check odd n in {21, 31, 41}: YES-word w = a (01)^{(n-1)/2}
    for n in (21, 31, 41):
        w_yes = "a" + "01" * ((n - 1) // 2)
        assert exact_dca_distance(alph_m4, d0_m4, dp_m4, (0,), (1,), w_yes) == 0
        # Phase offset for S^{(2)} = {1}: a_2 = 1, r_S(1) = 0 => phi_2 = (1 - 0) % 2 = 1!
        delta_grid = 2  # even multiple of D_0 = 2
        a2, b2 = 1, n
        phi2 = 1
        A_s = phi2 + (ceil_div(a2 - phi2, delta_grid) + 1) * delta_grid  # 1 + 2 = 3 (ODD!)
        B_s = phi2 + (((b2 - phi2) // delta_grid) - 1) * delta_grid  # n - 2 (ODD!)
        assert A_s % 2 == 1 and B_s % 2 == 1 and (B_s - A_s) % delta_grid == 0
        assert delta_grid <= A_s - a2 < 2 * delta_grid
        assert delta_grid <= b2 - B_s < 2 * delta_grid
        # Both gaps G_0 = [0, A_s] (odd len) and G_1 = [B_s, n] (even len) are offline-feasible!
        assert exact_dca_nonempty_len(alph_m4, d0_m4, dp_m4, 0, (1,), A_s)
        assert exact_dca_nonempty_len(alph_m4, d0_m4, dp_m4, 1, (1,), n - B_s)
        # And w_yes[A_s : B_s] lies in L_{1,1}(S^{(2)}) with exact distance 0!
        assert exact_dca_distance(alph_m4, d0_m4, dp_m4, (1,), (1,), w_yes[A_s:B_s]) == 0
        # Contrast with old unshifted even grid A_bad = 2, B_bad = n - 1: gap G_0 infeasible AND distance >= 1/2!
        assert not exact_dca_nonempty_len(alph_m4, d0_m4, dp_m4, 0, (1,), 2)
        assert exact_dca_distance(alph_m4, d0_m4, dp_m4, (1,), (1,), w_yes[2 : n - 1]) >= (n - 3) // 2

    # (B) Defect 2 Regression: M5 recognizing L(M5) = a {0^t 1^t : t >= 1}^* b^*!
    alph_m5 = ("a", "b", "0", "1")
    d0_m5 = {(0, "a"): (1, 0), (1, "0"): (2, 1), (1, "b"): (3, 0), (3, "b"): (3, 0)}
    dp_m5 = {(2, "0"): (2, 1), (2, "1"): (1, -1), (1, "1"): (1, -1)}
    n_m5 = 40
    w_no = "01" * (n_m5 // 2)
    dist_m5 = exact_dca_distance(alph_m5, d0_m5, dp_m5, (0,), (1, 3), w_no)
    assert dist_m5 == 22 and Fraction(dist_m5, n_m5) >= Fraction(1, 2)
    # Test ALL candidate macro-profile intervals I_1 = [A_1, B_1] for S_1 = {1}:
    # - Every even-phase profile (phi_1 = 0 => even A_1) has L_{0, 1} cap Sigma^{A_1} == empty -> REJECTED OFFLINE!
    for a_even in range(2, n_m5, 2):
        assert not exact_dca_nonempty_len(alph_m5, d0_m5, dp_m5, 0, (1,), a_even)
    # - Every odd-phase profile (phi_1 = 1 => odd A_1, odd B_1) has L_{0, 1} cap Sigma^{A_1} != empty,
    #   AND w_no[A_1 : B_1] = (10)^{(B_1 - A_1)/2} has relative Hamming distance >= 1/2 to L_{1, 1}(S_1)!
    for a_odd in (3, 5, 7):
        b_odd = n_m5 - 3  # 37 (odd)
        assert exact_dca_nonempty_len(alph_m5, d0_m5, dp_m5, 0, (1,), a_odd)
        assert exact_dca_nonempty_len(alph_m5, d0_m5, dp_m5, 1, (1, 3), n_m5 - b_odd)
        sub_dist = exact_dca_distance(alph_m5, d0_m5, dp_m5, (1,), (1,), w_no[a_odd:b_odd])
        assert Fraction(sub_dist, b_odd - a_odd) >= Fraction(1, 2)

    # (C) Exact N_prof upper bound verified for ALL s_Q = 1..50 (zero crossover failure!)
    for s_q in range(1, 51):
        assert (s_q + 1) * ipow(s_q, s_q + 1) <= ipow(s_q + 1, s_q + 2)

    # (D) Exact Section 5-7 completeness/soundness margins and error bounds
    for eps in (Fraction(1, 2), Fraction(1, 10), Fraction(1, 100)):
        tau = eps * Fraction(1, 10)
        eta0 = eps * Fraction(1, 10)
        beta0 = tau * Fraction(1, 4)
        delta0 = eps * Fraction(1, 10)
        threshold = eps * Fraction(55, 100)

        comp_bound = (
            eta0
            + eps * Fraction(2, 100)
            + tau
            + delta0
            + eps * Fraction(1, 100)
            + eps * Fraction(2, 100)
            + eps * Fraction(2, 100)
            + eps * Fraction(2, 100)
        )
        assert comp_bound == eps * Fraction(39, 100)
        assert comp_bound < threshold

        sound_loss = delta0 + beta0 + eps * Fraction(2, 100) + eps * Fraction(1, 100) + eps * Fraction(1, 100)
        sound_bound = eps - sound_loss
        assert sound_bound == eps * Fraction(835, 1000)
        assert sound_bound > threshold
        assert sound_bound - comp_bound > eps * Fraction(4, 10)

        comp_fail = Fraction(1, 20) + Fraction(1, 50) + Fraction(1, 50)
        assert comp_fail == Fraction(9, 100) < Fraction(1, 3)
        sound_fail = Fraction(1, 50) + Fraction(1, 50)
        assert sound_fail == Fraction(1, 25) < Fraction(1, 3)

    print("PASS [6/6]: Section 7 assembly (M4 phase offset, M5 offline long-gap check, N_prof, exact margins)")


if __name__ == "__main__":
    verify_shapley_folkman_1d()
    verify_lemma22_structure_and_arch()
    verify_shrinking_and_defect4_regressions()
    verify_esthill_defect3_and_defect5_regressions()
    verify_telescopic_robustness_and_amplification()
    verify_section7_m4_m5_and_margins()
    print("ALL VERIFICATIONS PASSED")
