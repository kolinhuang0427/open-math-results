"""Exact verification suite for targets/soltys-1102.1208-median-syncbit.

Pure Python stdlib, exact int/Fraction arithmetic ONLY (zero float, zero complex,
zero ast.Div, zero negative ast.Pow, zero random, zero math).
"""

import ast
from fractions import Fraction
import sys


def ceil_log2(x: int) -> int:
    """Exact ceil(log2(x)) for integer x >= 1."""
    assert isinstance(x, int) and x >= 1
    return (x - 1).bit_length()


def binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    assert num % den == 0
    return num // den


# ---------------------------------------------------------------------------
# Tree helpers for Strategy_H and StrategyBit_H
# Vertices at depth d in {0, ..., H} are indexed by (d, idx) with 0 <= idx < 2^d.
# Root is (0, 0). Children of (d, idx) are (d+1, 2*idx) and (d+1, 2*idx+1).
# Even depths 0, 2, ... belong to Player 0 (Alice); odd depths 1, 3, ... to Player 1 (Bob).
# ---------------------------------------------------------------------------


def level_nodes(H: int):
    even_nodes = []
    odd_nodes = []
    for d in range(H):
        for idx in range(1 << d):
            if d % 2 == 0:
                even_nodes.append((d, idx))
            else:
                odd_nodes.append((d, idx))
    return even_nodes, odd_nodes


def eval_strategy(H: int, x_bits: int, y_bits: int, even_index: dict, odd_index: dict) -> int:
    """Return reached leaf index in [0, 2^H - 1]."""
    idx = 0
    for d in range(H):
        if d % 2 == 0:
            pos = even_index[(d, idx)]
            b = (x_bits >> pos) & 1
        else:
            pos = odd_index[(d, idx)]
            b = (y_bits >> pos) & 1
        idx = (idx << 1) | b
    return idx


def verify_base_case_lemma1():
    """Verify exact optimal 0-round errors under uniform distribution for H = 2, 3, 4."""
    expected = {
        2: (Fraction(1, 2), Fraction(1, 4)),  # depth H-1=1 (odd -> Bob): 1/4
        3: (Fraction(1, 4), Fraction(1, 2)),  # depth H-1=2 (even -> Alice): 1/4
        4: (Fraction(1, 2), Fraction(5, 16)),  # depth H-1=3 (odd -> Bob): 5/16 > 1/4
    }
    for H, (exp_err_p0, exp_err_p1) in expected.items():
        even_nodes, odd_nodes = level_nodes(H)
        even_index = {v: i for i, v in enumerate(even_nodes)}
        odd_index = {v: i for i, v in enumerate(odd_nodes)}
        nx = 1 << len(even_nodes)
        ny = 1 << len(odd_nodes)
        total = nx * ny

        # Optimal 0-round error when Player 0 outputs g(x):
        # For each x, count y giving output 0 vs 1; optimal guess errs on min(c0, c1).
        # Optimal 0-round error when Player 1 outputs h(y):
        # For each y, count x giving output 0 vs 1; optimal guess errs on min(c0, c1).
        y_ones = [0] * ny
        err0_count = 0
        for x in range(nx):
            x_ones = 0
            for y in range(ny):
                leaf = eval_strategy(H, x, y, even_index, odd_index)
                bit = leaf & 1
                x_ones += bit
                y_ones[y] += bit
            err0_count += min(x_ones, ny - x_ones)
        err1_count = sum(min(c, nx - c) for c in y_ones)

        err0 = Fraction(err0_count, total)
        err1 = Fraction(err1_count, total)
        assert err0 == exp_err_p0, f"H={H}: err0={err0} != {exp_err_p0}"
        assert err1 == exp_err_p1, f"H={H}: err1={err1} != {exp_err_p1}"
        assert err0 >= Fraction(1, 4) and err1 >= Fraction(1, 4)


def verify_claim_a_balanced_reachability():
    """Verify Claim A: for every s in {0, 1, 2} and every x_top, V(x_top, Y_top) is
    uniform over a set R(x_top) of exact size 2^s."""
    # Full exhaustive brute force for s = 0, 1:
    for s in (0, 1):
        depth = 2 * s + 1
        even_nodes, odd_nodes = level_nodes(depth)
        even_index = {v: i for i, v in enumerate(even_nodes)}
        odd_index = {v: i for i, v in enumerate(odd_nodes)}
        nx = 1 << len(even_nodes)
        ny = 1 << len(odd_nodes)
        expected_preimages = ny >> s
        assert expected_preimages * (1 << s) == ny

        for x in range(nx):
            counts = {}
            for y in range(ny):
                v = eval_strategy(depth, x, y, even_index, odd_index)
                counts[v] = counts.get(v, 0) + 1
            assert len(counts) == (1 << s), f"s={s}, x={x}: |R|={len(counts)}"
            for c in counts.values():
                assert c == expected_preimages

    # For s = 2 (depth = 5): enumerate ALL 2^(1+2+4) = 128 distinct reachable Alice
    # strategies across ALL 2^10 = 1024 Bob inputs, and verify unreachable-bit invariance.
    s = 2
    depth = 5
    even_nodes, odd_nodes = level_nodes(depth)
    even_index = {v: i for i, v in enumerate(even_nodes)}
    odd_index = {v: i for i, v in enumerate(odd_nodes)}
    ny = 1 << len(odd_nodes)  # 1024
    expected_preimages = ny >> s  # 256
    all_even_mask = (1 << len(even_nodes)) - 1

    for strat in range(1 << 7):
        b0 = (strat >> 0) & 1
        d2_nodes = [(2, (b0 << 1) | 0), (2, (b0 << 1) | 1)]
        b2 = [(strat >> 1) & 1, (strat >> 2) & 1]
        d4_nodes = []
        for i, (_, idx2) in enumerate(d2_nodes):
            c3 = (idx2 << 1) | b2[i]
            d4_nodes.append((4, (c3 << 1) | 0))
            d4_nodes.append((4, (c3 << 1) | 1))
        b4 = [(strat >> (3 + j)) & 1 for j in range(4)]

        reach_mask = 0
        x_zero_unreach = 0
        reach_pairs = [((0, 0), b0)] + list(zip(d2_nodes, b2)) + list(zip(d4_nodes, b4))
        for node, bit in reach_pairs:
            pos = even_index[node]
            reach_mask |= 1 << pos
            if bit:
                x_zero_unreach |= 1 << pos
        x_one_unreach = x_zero_unreach | (all_even_mask ^ reach_mask)

        counts0 = {}
        for y in range(ny):
            v0 = eval_strategy(depth, x_zero_unreach, y, even_index, odd_index)
            v1 = eval_strategy(depth, x_one_unreach, y, even_index, odd_index)
            assert v0 == v1
            counts0[v0] = counts0.get(v0, 0) + 1
        assert len(counts0) == 4
        for c in counts0.values():
            assert c == expected_preimages


def verify_exact_rational_constants():
    """Verify all rational bounds used in Lemma 2, Theorem 1, and Theorem 2."""
    # 1. Elementary proof of ln(2) < 7/10 via truncated Taylor series of exp(7/10) > 2:
    t = Fraction(7, 10)
    exp_lb = Fraction(1, 1) + t + Fraction(t.numerator ** 2, 2 * t.denominator ** 2) + Fraction(t.numerator ** 3, 6 * t.denominator ** 3)
    assert exp_lb == Fraction(12013, 6000)
    assert exp_lb > 2  # Hence exp(7/10) > 2, so ln(2) < 7/10.

    ln2_ub = Fraction(7, 10)

    # 2. Lemma 2 heavy-vertex bound: for beta <= 1/32, (2 * sqrt((ln2 / 2) * beta))^2 = 2 * ln2 * beta < (1/4)^2.
    beta_max = Fraction(1, 32)
    assert 2 * ln2_ub * beta_max == Fraction(7, 160)
    assert Fraction(7, 160) < Fraction(1, 16)  # => 2 * TV < 1/4 => Q_V(G) > 3/4.

    # 3. Inductive invariant preservation (alpha <= 1/32, beta <= 1/96):
    alpha_inv = Fraction(1, 32)
    beta_inv = Fraction(1, 96)
    assert Fraction(8, 3) * beta_inv == Fraction(1, 36)
    assert Fraction(1, 36) < alpha_inv
    for ell in range(0, 1025):
        s_r = 9 + ceil_log2(ell + 1)
        two_s = 1 << s_r
        assert two_s >= 512 * ell + 16
        new_beta = Fraction(16, 3) * (alpha_inv + ell) * Fraction(1, two_s)
        assert new_beta <= beta_inv
        # Exact cancellation at 512*ell + 16:
        assert Fraction(16, 3) * (alpha_inv + ell) * Fraction(1, 512 * ell + 16) == beta_inv

    # 4. Final Pinsker contradiction in Theorem 1:
    # TV^2 <= (ln2 / 2) * (1/32 + 1/96) < (7/20) * (1/24) = 7/480 < 1/64 = (1/8)^2.
    assert alpha_inv + beta_inv == Fraction(1, 24)
    assert ln2_ub * Fraction(1, 2) * Fraction(1, 24) == Fraction(7, 480)
    assert Fraction(7, 480) < Fraction(1, 64)
    assert Fraction(1, 4) - Fraction(1, 8) == Fraction(1, 8) > 0

    # 5. Theorem 2 randomized 7-fold parallel amplification of 1/3-error protocol:
    eps0 = Fraction(0, 1)
    for j in range(4, 8):
        eps0 += binom(7, j) * Fraction(1, 3 ** j) * Fraction(2 ** (7 - j), 3 ** (7 - j))
    assert eps0 == Fraction(379, 2187)
    assert eps0 < Fraction(1, 5) < Fraction(1, 4)
    gap = Fraction(1, 4) - eps0
    assert gap == Fraction(671, 8748)
    assert gap > Fraction(1, 14)

    # Check Pinsker threshold: (ln2 / 2) / gap^2 < 69, and 69 * 7 = 483 < 512.
    thresh_ub = ln2_ub * Fraction(1, 2) * Fraction(gap.denominator ** 2, gap.numerator ** 2)
    assert thresh_ub < Fraction(69, 1)
    assert 69 * 7 == 483
    for R in (1, 2, 10, 100):
        for B in (0, 1, 5, 100):
            assert 483 * R * R * B + 1 < 512 * R * R * (B + 1)


def verify_upper_bound_protocol():
    """Implement and exhaustively verify the matching deterministic upper-bound
    protocol for Strategy_H across all inputs for H = 2, 3, 4."""
    for H in (2, 3, 4):
        even_nodes, odd_nodes = level_nodes(H)
        even_index = {v: i for i, v in enumerate(even_nodes)}
        odd_index = {v: i for i, v in enumerate(odd_nodes)}
        nx = 1 << len(even_nodes)
        ny = 1 << len(odd_nodes)

        def get_bit(d: int, idx: int, x_bits: int, y_bits: int) -> int:
            if d % 2 == 0:
                return (x_bits >> even_index[(d, idx)]) & 1
            return (y_bits >> odd_index[(d, idx)]) & 1

        for s in (0, 1, 2):
            step_h = 2 * s + 1
            expected_rounds = (H + step_h - 1) // step_h
            max_bits_r1 = (1 << (s + 1)) - 1
            max_bits_r2 = (1 << (s + 1)) + s - 1

            for x in range(nx):
                for y in range(ny):
                    # Simulate the alternating chunked protocol
                    cur_d = 0
                    cur_idx = 0
                    prev_path_bits = []  # bits chosen by current speaker in previous chunk
                    rounds_used = 0

                    while cur_d < H:
                        rounds_used += 1
                        rem = H - cur_d
                        chunk = min(step_h, rem)
                        speaker = cur_d % 2  # 0 = Alice, 1 = Bob

                        # Message consists of:
                        # (a) prev_path_bits (at most s bits, empty in round 1)
                        # (b) reachable speaker bits in the chunk of height `chunk`
                        bits_sent = len(prev_path_bits)
                        # Traverse reachable subtree owned by `speaker`:
                        # At relative depth 2j < chunk, there are 2^j reachable nodes.
                        # Build a map (rel_d, local_idx) -> bit sent by speaker.
                        sent_table = {}
                        frontier = [cur_idx]
                        for rel_d in range(0, chunk, 2):
                            d_abs = cur_d + rel_d
                            next_frontier = []
                            for node_idx in frontier:
                                b = get_bit(d_abs, node_idx, x, y)
                                sent_table[(rel_d, node_idx)] = b
                                bits_sent += 1
                                child_idx = (node_idx << 1) | b
                                if rel_d + 1 < chunk:
                                    # Other player has 2 choices at d_abs + 1
                                    next_frontier.append(child_idx << 1)
                                    next_frontier.append((child_idx << 1) | 1)
                            frontier = next_frontier

                        if rounds_used == 1:
                            assert bits_sent <= max_bits_r1
                        else:
                            assert bits_sent <= max_bits_r2

                        # Receiver locally descends `chunk` levels using sent_table and own bits:
                        new_path_bits = []
                        for rel_d in range(chunk):
                            d_abs = cur_d + rel_d
                            if rel_d % 2 == 0:
                                b = sent_table[(rel_d, cur_idx)]
                            else:
                                b = get_bit(d_abs, cur_idx, x, y)
                                new_path_bits.append(b)
                            cur_idx = (cur_idx << 1) | b
                        cur_d += chunk
                        prev_path_bits = new_path_bits

                    assert rounds_used == expected_rounds
                    true_leaf = eval_strategy(H, x, y, even_index, odd_index)
                    assert cur_idx == true_leaf


# ---------------------------------------------------------------------------
# Sołtys Strategy -> Median reduction & equal-sized extension
# ---------------------------------------------------------------------------


def build_median_instance(k: int, x_bits: int, y_bits: int, d_root: int, idx_root: int, even_index: dict, odd_index: dict):
    """Return (A, B, l_k, w_k) for height-k subtree rooted at (d_root, idx_root).
    A belongs to the root owner; B belongs to the other player."""
    if d_root % 2 == 0:
        f_root = (x_bits >> even_index[(d_root, idx_root)]) & 1
    else:
        f_root = (y_bits >> odd_index[(d_root, idx_root)]) & 1

    if k == 1:
        A = {1} if f_root == 0 else {2}
        B = set()
        return A, B, 2, 1

    # Children belong to the other player; roles swap in the recursive calls.
    Al, Bl, l_prev, w_prev = build_median_instance(k - 1, x_bits, y_bits, d_root + 1, idx_root << 1, even_index, odd_index)
    Ar, Br, l_prev2, w_prev2 = build_median_instance(k - 1, x_bits, y_bits, d_root + 1, (idx_root << 1) | 1, even_index, odd_index)
    assert l_prev == l_prev2 and w_prev == w_prev2

    l_k = 2 * w_prev + 2 * l_prev
    w_k = 3 * w_prev

    A = {v + w_prev for v in Bl} | {v + w_prev + l_prev for v in Br}
    if f_root == 0:
        A |= set(range(1, w_prev + 1))
    else:
        A |= set(range(l_k - w_prev + 1, l_k + 1))

    B = {v + w_prev for v in Al} | {v + w_prev + l_prev for v in Ar}
    return A, B, l_k, w_k


def decode_leaf_from_median(k: int, med: int) -> int:
    """Recover the exact Strategy_k leaf index from Median(A_k | B_k)."""
    leaf = 0
    val = med
    for level in range(k, 0, -1):
        if level == 1:
            assert val in (1, 2)
            leaf = (leaf << 1) | (val - 1)
        else:
            w_prev = 3 ** (level - 2)
            l_prev = 2 * w_prev
            mid = w_prev + l_prev  # = 3^(level-1)
            if val <= mid:
                leaf = (leaf << 1) | 0
                val -= w_prev
            else:
                leaf = (leaf << 1) | 1
                val -= w_prev + l_prev
    return leaf


def verify_soltys_median_reduction():
    """Verify closed-form recurrences (k=1..30) and exhaustive correctness (k=1..4)
    for both arbitrary-subset Median and equal-sized Median."""
    a_size = 1
    b_size = 0
    for k in range(1, 31):
        w_k = 3 ** (k - 1)
        l_k = 2 * w_k
        num = 3 ** (k - 1) + 4 * ((-2) ** (k - 1))
        assert num % 5 == 0
        d_k = num // 5
        assert a_size + b_size == w_k
        assert a_size - b_size == d_k
        assert d_k % 2 != 0  # always odd
        abs_d = abs(d_k)
        assert (w_k + abs_d) % 2 == 0
        m_k = (w_k + abs_d) // 2
        q_k = (abs_d - 1) // 2
        l_prime = l_k + abs_d
        assert l_prime == 4 * m_k - abs_d
        assert l_prime < 4 * m_k
        assert l_prime <= 3 ** k
        assert q_k + (w_k + 1) // 2 == m_k

        # Next recurrence step
        next_a = 2 * b_size + w_k
        next_b = 2 * a_size
        a_size, b_size = next_a, next_b

    # Exhaustive check over ALL inputs for k = 1, 2, 3, 4 (up to 32768 inputs):
    for k in (1, 2, 3, 4):
        even_nodes, odd_nodes = level_nodes(k)
        even_index = {v: i for i, v in enumerate(even_nodes)}
        odd_index = {v: i for i, v in enumerate(odd_nodes)}
        nx = 1 << len(even_nodes)
        ny = 1 << len(odd_nodes)
        w_exp = 3 ** (k - 1)
        l_exp = 2 * w_exp
        d_exp = (3 ** (k - 1) + 4 * ((-2) ** (k - 1))) // 5
        abs_d = abs(d_exp)
        m_exp = (w_exp + abs_d) // 2
        q_exp = (abs_d - 1) // 2
        l_prime_exp = l_exp + abs_d

        for x in range(nx):
            for y in range(ny):
                A, B, l_k, w_k = build_median_instance(k, x, y, 0, 0, even_index, odd_index)
                assert l_k == l_exp and w_k == w_exp
                assert A.isdisjoint(B)
                U = sorted(A | B)
                assert len(U) == w_exp
                assert U[0] >= 1 and U[-1] <= l_exp
                assert len(A) - len(B) == d_exp

                med = U[(w_exp - 1) // 2]
                true_leaf = eval_strategy(k, x, y, even_index, odd_index)
                assert decode_leaf_from_median(k, med) == true_leaf
                assert (med % 2) == ((k + (true_leaf & 1)) % 2)

                # Equal-sized padding to |A'| = |B'| = m_exp inside {1, ..., l_prime_exp}:
                Ap = {v + q_exp for v in A}
                Bp = {v + q_exp for v in B}
                pad = set(range(1, q_exp + 1)) | set(range(q_exp + l_exp + 1, l_prime_exp + 1))
                if d_exp > 0:
                    Bp |= pad
                else:
                    Ap |= pad
                assert len(Ap) == m_exp and len(Bp) == m_exp
                assert Ap.isdisjoint(Bp)
                Up = sorted(Ap | Bp)
                assert Up[0] >= 1 and Up[-1] <= l_prime_exp
                lower_med = Up[m_exp - 1]
                assert lower_med == med + q_exp


# ---------------------------------------------------------------------------
# Synchronized bit model -> Alternating bounded-round simulation verification
# ---------------------------------------------------------------------------


def run_sync_true(T: int, alice_fn, bob_fn, x, y):
    """Exact step-by-step execution of a simultaneous-capable synchronized bit protocol."""
    hist_a = []  # symbols received by Alice from Bob
    hist_b = []  # symbols received by Bob from Alice
    transcript = []
    non_blanks = 0
    for t in range(1, T + 1):
        sa = alice_fn(x, t, tuple(hist_a))
        sb = bob_fn(y, t, tuple(hist_b))
        assert sa in (0, 1, None) and sb in (0, 1, None)
        if sa is not None:
            non_blanks += 1
        if sb is not None:
            non_blanks += 1
        transcript.append((sa, sb))
        hist_a.append(sb)
        hist_b.append(sa)
    return tuple(transcript), non_blanks


def next_nonblank(player_fn, inp, tau: int, T: int, hist_recv: list):
    """Find earliest t in {tau+1, ..., T} where player emits 0 or 1 assuming silence."""
    h = list(hist_recv)
    for t in range(tau + 1, T + 1):
        s = player_fn(inp, t, tuple(h))
        if s is not None:
            return t, s
        h.append(None)
    return None, None  # infinity


def simulate_sync_in_rounds(T: int, b: int, alice_fn, bob_fn, x, y):
    """Execute our exact (2b+2)-round simulation and check potential & alphabet size."""
    tau = 0
    k = 0
    prop = 0
    pending = None  # (t_Q, c_Q) where t_Q is int or None (infinity)
    transcript = []
    speaker = 0  # 0 = Alice, 1 = Bob
    rounds = 0
    phi_prev = 0
    msgs_seen_prop0 = set()
    msgs_seen_prop1 = set()

    def recv_hist(player: int):
        # Alice receives sb (index 1); Bob receives sa (index 0)
        idx = 1 - player
        return [pair[idx] for pair in transcript]

    while True:
        rounds += 1
        p_fn = alice_fn if speaker == 0 else bob_fn
        p_inp = x if speaker == 0 else y
        t_P, c_P = next_nonblank(p_fn, p_inp, tau, T, recv_hist(speaker))

        if prop == 0:
            msg = ("PROP", t_P, c_P)
            msgs_seen_prop0.add(msg)
            pending = (t_P, c_P)
            prop = 1
            phi = 2 * k + prop
            assert phi >= phi_prev + 1
            phi_prev = phi
            speaker = 1 - speaker
        else:
            t_Q, c_Q = pending
            if t_P is None and t_Q is None:
                msg = ("DONE",)
                msgs_seen_prop1.add(msg)
                for _ in range(tau + 1, T + 1):
                    transcript.append((None, None))
                break

            # Compare t_P and t_Q (with None treated as +infinity)
            p_lt_q = (t_P is not None) and (t_Q is None or t_P < t_Q)
            q_lt_p = (t_Q is not None) and (t_P is None or t_Q < t_P)

            if p_lt_q:
                msg = ("P_WINS", t_P, c_P)
                msgs_seen_prop1.add(msg)
                for _ in range(tau + 1, t_P):
                    transcript.append((None, None))
                pair = (c_P, None) if speaker == 0 else (None, c_P)
                transcript.append(pair)
                tau = t_P
                k += 1
                prop = 0
                pending = None
            elif q_lt_p:
                for _ in range(tau + 1, t_Q):
                    transcript.append((None, None))
                pair = (None, c_Q) if speaker == 0 else (c_Q, None)
                transcript.append(pair)
                tau = t_Q
                k += 1
                t_P2, c_P2 = next_nonblank(p_fn, p_inp, tau, T, recv_hist(speaker))
                msg = ("Q_WINS", t_P2, c_P2)
                msgs_seen_prop1.add(msg)
                pending = (t_P2, c_P2)
                prop = 1
            else:
                # Tie: t_P == t_Q <= T
                assert t_P is not None and t_P == t_Q
                for _ in range(tau + 1, t_Q):
                    transcript.append((None, None))
                pair = (c_P, c_Q) if speaker == 0 else (c_Q, c_P)
                transcript.append(pair)
                tau = t_Q
                k += 2
                t_P2, c_P2 = next_nonblank(p_fn, p_inp, tau, T, recv_hist(speaker))
                msg = ("TIE", c_P, t_P2, c_P2)
                msgs_seen_prop1.add(msg)
                pending = (t_P2, c_P2)
                prop = 1

            phi = 2 * k + prop
            assert phi >= phi_prev + 1
            assert k <= b
            phi_prev = phi
            speaker = 1 - speaker

    assert rounds <= 2 * b + 2
    assert len(transcript) == T
    return tuple(transcript), rounds, msgs_seen_prop0, msgs_seen_prop1


def verify_sync_bit_simulation():
    """Verify synchronized-bit-to-rounds simulation on diverse adaptive protocols
    (including simultaneous ties, zero-bit silence, and adaptive reactions)."""
    # Verify exact alphabet bound 8T + 4 <= 2^(ceil(log2 T) + 4) for T = 1..1000:
    for T in range(1, 1001):
        B = ceil_log2(T) + 4
        assert 2 * T + 1 <= 8 * T + 4 <= (1 << B)

    # Test 1: Silence-only protocol (b = 0)
    def silent_fn(inp, t, hist):
        return None

    for T in (1, 2, 5):
        true_tr, nb = run_sync_true(T, silent_fn, silent_fn, 0, 0)
        sim_tr, r, m0, m1 = simulate_sync_in_rounds(T, 0, silent_fn, silent_fn, 0, 0)
        assert nb == 0 and sim_tr == true_tr and r == 2

    # Test 2: Adaptive simultaneous-capable protocol on T = 6 where each player can send
    # at most 2 non-blank bits (so b = 4), with timings & bits depending adaptively on
    # what was received from the other player (covering P_WINS, Q_WINS, TIE, PROP, DONE).
    T = 6
    b = 4

    def adaptive_alice(x, t, hist):
        # x = (t1, c1, shift, c2) with t1 in 1..7 (7=never), shift in 1..3
        t1, c1, shift, c2 = x
        # If Alice already received a bit from Bob at step s, respond at s + shift
        recv_times = [i + 1 for i, sym in enumerate(hist) if sym is not None]
        sent_count = 0
        # Determine first send
        if t == t1:
            return c1
        if t1 < t:
            sent_count += 1
        if recv_times:
            resp_t = recv_times[0] + shift
            if t == resp_t and sent_count < 2 and resp_t != t1:
                return c2 ^ hist[recv_times[0] - 1]
        return None

    def adaptive_bob(y, t, hist):
        t1, c1, shift, c2 = y
        recv_times = [i + 1 for i, sym in enumerate(hist) if sym is not None]
        if t == t1:
            return c1
        if recv_times:
            resp_t = recv_times[0] + shift
            if t == resp_t and resp_t != t1:
                return c2 ^ hist[recv_times[0] - 1]
        return None

    all_m0 = set()
    all_m1 = set()
    tie_observed = False
    max_rounds = 0
    inputs = [(t1, c1, sh, c2) for t1 in (1, 2, 4, 7) for c1 in (0, 1) for sh in (1, 2) for c2 in (0, 1)]
    for x in inputs:
        for y in inputs:
            true_tr, nb = run_sync_true(T, adaptive_alice, adaptive_bob, x, y)
            assert nb <= b
            sim_tr, r, m0, m1 = simulate_sync_in_rounds(T, b, adaptive_alice, adaptive_bob, x, y)
            assert sim_tr == true_tr
            all_m0 |= m0
            all_m1 |= m1
            if r > max_rounds:
                max_rounds = r
            if any(sa is not None and sb is not None for sa, sb in true_tr):
                tie_observed = True

    assert tie_observed
    assert max_rounds <= 2 * b + 2
    assert len(all_m0) <= 2 * T + 1
    assert len(all_m1) <= 8 * T + 4 <= (1 << (ceil_log2(T) + 4))


def verify_pointer_jumping_remark():
    """Verify the exact parameter inequalities in the Remark on median3.tex L134:
    for N = 2^t, k = floor(N^(1/5)) = 2^(t//5), m = 2^(k*(2t-1)+1) - 1,
    r(m) = (1/12) * (log2 m) / (log2 log2 m) violates both r(m) >= k - 1 and
    r(m) * log2(m) >= N / k^2 (already refuting o(log m / log log m) via NW93)."""
    for t in (50, 100, 200):
        N = 1 << t
        k = 1 << (t // 5)  # k = 2^(t//5) <= N^(1/5)
        log2_m = k * (2 * t - 1) + 1  # upper bound on log2(m+1)
        log2_log2_m_lb = (t // 5) + ceil_log2(2 * t - 1) - 1
        assert (1 << log2_log2_m_lb) <= log2_m

        # Test r_ub = (1/12) * log2_m / log2_log2_m_lb:
        r_ub = Fraction(log2_m, 12 * log2_log2_m_lb)
        assert r_ub < k - 1  # Fewer than k - 1 rounds!
        # Check total communication r_ub * log2_m << N / k^2 - k * t:
        comm_ub = r_ub * log2_m
        nw_rand_lb = Fraction(N, k * k) - k * t
        factor = 10 if t == 50 else 1000
        assert comm_ub * factor < nw_rand_lb


def verify_self_ast_purity():
    """Verify this script contains ZERO float/complex literals, ZERO ast.Div,
    ZERO negative ast.Pow, and ZERO forbidden imports."""
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    forbidden_modules = {"random", "math", "cmath", "numpy", "scipy", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/) operator found")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            # Ensure exponent is not a negative constant or UnaryOp(USub)
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative ast.Pow exponent found")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Forbidden negative ast.Pow exponent found")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root not in forbidden_modules, f"Forbidden import: {root}"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                assert root not in forbidden_modules, f"Forbidden import from: {root}"
        elif isinstance(node, ast.Name):
            assert node.id not in ("float", "complex"), f"Forbidden builtin: {node.id}"


def main():
    verify_self_ast_purity()
    print("[PASS] 0. Self-AST purity audit (zero float/complex/Div/neg-Pow/random/math)")
    verify_base_case_lemma1()
    print("[PASS] 1. Base case Lemma 1 exact 0-round errors for H = 2, 3, 4")
    verify_claim_a_balanced_reachability()
    print("[PASS] 2. Claim A exact 2^s-balanced reachability for s = 0, 1, 2")
    verify_exact_rational_constants()
    print("[PASS] 3. Exact rational constants (ln 2 < 7/10, KL invariants 1/32 & 1/96, 7-fold amp 379/2187)")
    verify_upper_bound_protocol()
    print("[PASS] 4. Matching deterministic upper-bound protocol verified exhaustively (H = 2, 3, 4; s = 0, 1, 2)")
    verify_soltys_median_reduction()
    print("[PASS] 5. Sołtys Strategy -> Median & equal-sized [4m] extension verified (k = 1..30 closed forms; k = 1..4 exhaustive)")
    verify_sync_bit_simulation()
    print("[PASS] 6. Synchronized-bit -> (2b+2)-round simulation verified (incl. simultaneous ties & 8T+4 <= 2^(ceil(log2 T)+4))")
    verify_pointer_jumping_remark()
    print("[PASS] 7. Pointer-Jumping Remark on median3.tex L134 verified at t = 50, 100, 200")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
