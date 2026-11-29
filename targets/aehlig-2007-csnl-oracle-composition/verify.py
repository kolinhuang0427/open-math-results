"""Exact zero-float verification of Theorems 1, 2A, and 2B in PROOF.md
for targets/aehlig-2007-csnl-oracle-composition.

All arithmetic uses exact Python int, set, tuple, dict, and exact BFS/graph search.
Zero floating-point literals, zero true division, and zero float/random imports
are enforced by Suite 6 (AST audit).
"""

import ast
from collections import deque
import pathlib


# ============================================================================
# Shared Exact Graph & Encoding Primitives
# ============================================================================

def is_reachable(adj, m, s, t):
    """Exact BFS reachability s -> t in directed graph adj on 0..m-1."""
    if s == t:
        return True
    seen = [False] * m
    seen[s] = True
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v == t:
                return True
            if not seen[v]:
                seen[v] = True
                dq.append(v)
    return False


def reach_vector(adj, m):
    """Exact m-bit reachability vector q(G)[v] = 1 iff v -> m-1 in G."""
    rev = [[] for _ in range(m)]
    for u in range(m):
        for v in adj[u]:
            rev[v].append(u)
    seen = [False] * m
    seen[m - 1] = True
    dq = deque([m - 1])
    while dq:
        x = dq.popleft()
        for p in rev[x]:
            if not seen[p]:
                seen[p] = True
                dq.append(p)
    return tuple(1 if seen[i] else 0 for i in range(m))


def encode_fdag(adj, m):
    """Canonical m^2-bit encoding enc(G) with trailing sentinel 1 at (m-1, m-1)."""
    bits = [0] * (m * m)
    for u in range(m):
        for v in adj[u]:
            assert 0 <= u < v < m, f"Not a forward DAG edge ({u}, {v})"
            bits[u * m + v] = 1
    bits[m * m - 1] = 1
    return tuple(bits)


def decode_fdag(bits):
    """Decode any binary string X of length N into forward DAG G_X on 0..isqrt(N)-1."""
    N = len(bits)
    # Exact integer square root
    m = 0
    while (m + 1) * (m + 1) <= N:
        m += 1
    adj = [[] for _ in range(m)]
    for u in range(m):
        for v in range(u + 1, m):
            if bits[u * m + v] == 1:
                adj[u].append(v)
    return m, adj


# ============================================================================
# Suite 1: NL-Completeness Reduction (H, s, t) -> enc(G) (Lemma 1.1)
# ============================================================================

def reduce_stconn_to_fdag(adj_H, k, s, t):
    """Exact time-layered forward-DAG reduction on m = k^2 vertices."""
    m = k * k

    def idx(layer, v):
        # Swap (0, 0) <-> (0, s) in layer 0, and (k-1, k-1) <-> (k-1, t) in layer k-1
        if layer == 0:
            if v == s:
                v_mapped = 0
            elif v == 0:
                v_mapped = s
            else:
                v_mapped = v
            return v_mapped
        if layer == k - 1:
            if v == t:
                v_mapped = k - 1
            elif v == k - 1:
                v_mapped = t
            else:
                v_mapped = v
            return (k - 1) * k + v_mapped
        return layer * k + v

    adj_G = [[] for _ in range(m)]
    for layer in range(k - 1):
        for u in range(k):
            u_id = idx(layer, u)
            # Self-stay edge (layer, u) -> (layer+1, u)
            w_self = idx(layer + 1, u)
            assert u_id < w_self
            adj_G[u_id].append(w_self)
            for v in adj_H[u]:
                if v != u:
                    w_id = idx(layer + 1, v)
                    assert u_id < w_id
                    adj_G[u_id].append(w_id)
    for u in range(m):
        adj_G[u] = sorted(set(adj_G[u]))
    return m, adj_G


def suite_1_fdag_reduction():
    # Exhaustive check over ALL 64 loopless directed graphs on k = 3 vertices and all 9 (s, t) pairs
    k = 3
    pairs = [(u, v) for u in range(k) for v in range(k) if u != v]
    checked = 0
    for mask in range(1 << len(pairs)):
        adj_H = [[] for _ in range(k)]
        for i, (u, v) in enumerate(pairs):
            if (mask >> i) & 1:
                adj_H[u].append(v)
        for s in range(k):
            for t in range(k):
                m, adj_G = reduce_stconn_to_fdag(adj_H, k, s, t)
                enc = encode_fdag(adj_G, m)
                assert len(enc) == m * m and enc[-1] == 1
                m_dec, adj_dec = decode_fdag(enc)
                assert m_dec == m and adj_dec == adj_G
                qG = reach_vector(adj_G, m)
                assert len(qG) == m and qG[-1] == 1
                assert is_reachable(adj_G, m, 0, m - 1) == is_reachable(adj_H, k, s, t)
                checked += 1

    # Also test 100 deterministic LCG-generated directed graphs on k = 4 vertices
    state = 1234567
    k4 = 4
    pairs4 = [(u, v) for u in range(k4) for v in range(k4) if u != v]
    for _ in range(100):
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        mask = state & ((1 << len(pairs4)) - 1)
        adj_H = [[] for _ in range(k4)]
        for i, (u, v) in enumerate(pairs4):
            if (mask >> i) & 1:
                adj_H[u].append(v)
        s = (state >> 16) % k4
        t = (state >> 20) % k4
        m, adj_G = reduce_stconn_to_fdag(adj_H, k4, s, t)
        assert is_reachable(adj_G, m, 0, m - 1) == is_reachable(adj_H, k4, s, t)
        checked += 1

    print(f"[Suite 1] FDAG-CONN reduction & canonical encoding verified on {checked} instances: PASS")


# ============================================================================
# Suite 2 & Suite 3: Clocked Constant-Height csNL Machine, O(h log N) Recomputer,
#                    All-Depth Greedy-Walk D_i, & Multi-Depth Diagonalization
# ============================================================================

def strip_trailing_zeros(q):
    """Canonical finite-subset representative: strip trailing 0-bits."""
    end = len(q)
    while end > 0 and q[end - 1] == 0:
        end -= 1
    return q[:end]


class ClockedCSNLMachine:
    """Formal clocked height-h csNL^alpha machine on forward-DAG inputs (m vertices).
    Configurations are pairs (reg, t) where t in 0..T_max is the global step clock.
    - Height 0: nondeterministic transitions (can branch or deterministically push to height 1).
    - Height d in 1..h: strictly deterministic transitions (MOVE, WRITE, PUSH, POP).
    All oracle tapes are write-only; each pop at height d queries alpha(Q) and transitions
    to the unique resumed configuration at height d-1 determined by (pop_reg, pop_t, ans).
    """

    def __init__(self, m, h, T_max, reg_domain, step_h0, step_hd, pop_resume):
        self.m = m
        self.h = h
        self.T_max = T_max
        self.reg_domain = reg_domain  # iterable of valid local regs at each height
        self.step_h0 = step_h0        # (reg, t, adj) -> ('ACCEPT',) | ('REJECT',) | ('ND', [next_regs]) | ('PUSH', child_reg)
        self.step_hd = step_hd        # (d, reg, t, adj) -> ('MOVE', next_reg) | ('WRITE', bit, next_reg) | ('PUSH', child_reg) | ('POP',)
        self.pop_resume = pop_resume  # (d_popped, pop_reg, pop_t, ans) -> next_reg_at_d_minus_1

    def eval_excursion_full(self, adj, d_start, reg0, t0, alpha_fn, query_log=None):
        """Reference full-stack execution of a deterministic height-d_start excursion.
        Returns (popped: bool, query_tuple, pop_reg, pop_t, oracle_ans) or (False, None, None, None, None).
        """
        stack = [[d_start, reg0, []]]  # [depth, reg, written_bits]
        t = t0
        while stack:
            d, reg, tape = stack[-1]
            if t >= self.T_max:
                return False, None, None, None, None
            act = self.step_hd(d, reg, t, adj)
            t += 1
            kind = act[0]
            if kind == "MOVE":
                stack[-1][1] = act[1]
            elif kind == "WRITE":
                tape.append(act[1])
                stack[-1][1] = act[2]
            elif kind == "PUSH":
                assert d < self.h, "Exceeded stack height bound h"
                init_bits = [act[2]] if len(act) == 3 else []
                stack.append([d + 1, act[1], init_bits])
            elif kind == "POP":
                q = tuple(tape)
                ans = alpha_fn(q)
                if query_log is not None:
                    query_log.append((d, q))
                stack.pop()
                if not stack:
                    return True, q, reg, t, ans
                # Resume parent frame with updated state from pop_resume
                parent_reg = self.pop_resume(d, reg, t, ans)
                stack[-1][1] = parent_reg
            else:
                raise ValueError(f"Unknown action {kind}")
        raise RuntimeError("Unreachable")

    def recompute_excursion_logspace(
        self, adj, d, reg0, t0, alpha_prefix, l_cutoff, target_j=None, init_bit=None
    ):
        """O((h - d + 1)(log N + l_cutoff))-space recursive recomputer (Lemma 1.3):
        Uses exact finite-subset length cutoff |Q|_set < l_cutoff (buffer buf[0..l_cutoff-2],
        over=True iff a 1-bit is written at pos >= l_cutoff - 1), supports PUSH initial bit b_0,
        and never stores query tapes of length >= l_cutoff.
        - If target_j is None: returns (popped, q_len, pop_reg, pop_t, oracle_ans)
        - If target_j is int:  returns bit Q(d, (reg0, t0))[target_j] (or None if not popped / out of range)
        """
        reg = reg0
        t = t0
        pos = 0
        buf = [0] * max(0, l_cutoff - 1)
        over = False
        b_target = None

        def record_bit(bit):
            nonlocal pos, over, b_target
            if target_j is not None and pos == target_j:
                b_target = bit
            if pos < l_cutoff - 1:
                buf[pos] = bit
            elif bit == 1:
                over = True
            pos += 1

        if init_bit is not None:
            record_bit(init_bit)

        while True:
            if t >= self.T_max:
                return None if target_j is not None else (False, 0, None, None, 0)
            act = self.step_hd(d, reg, t, adj)
            t += 1
            kind = act[0]
            if kind == "MOVE":
                reg = act[1]
            elif kind == "WRITE":
                record_bit(act[1])
                reg = act[2]
            elif kind == "PUSH":
                assert d < self.h
                child_init = act[2] if len(act) == 3 else None
                popped, _, child_pop_reg, child_pop_t, ans = self.recompute_excursion_logspace(
                    adj, d + 1, act[1], t, alpha_prefix, l_cutoff, target_j=None, init_bit=child_init
                )
                if not popped:
                    return None if target_j is not None else (False, 0, None, None, 0)
                t = child_pop_t
                reg = self.pop_resume(d + 1, child_pop_reg, child_pop_t, ans)
            elif kind == "POP":
                if target_j is not None:
                    return b_target
                if over:
                    ans = 0
                else:
                    lim = min(pos, max(0, l_cutoff - 1))
                    s_canon = strip_trailing_zeros(tuple(buf[:lim]))
                    ans = alpha_prefix.get(s_canon, 0)
                return True, pos, reg, t, ans
            else:
                raise ValueError(f"Unknown action {kind}")

    def accepts_full(self, adj, start_reg, alpha_fn):
        """Exact height-0 configuration graph BFS acceptance of M^alpha on adj."""
        seen = {(start_reg, 0)}
        dq = deque([(start_reg, 0)])
        all_queries = []
        while dq:
            reg, t = dq.popleft()
            if t >= self.T_max:
                continue
            act = self.step_h0(reg, t, adj)
            kind = act[0]
            if kind == "ACCEPT":
                return 1, all_queries
            if kind == "REJECT":
                continue
            if kind == "ND":
                for nr in act[1]:
                    nxt = (nr, t + 1)
                    if nxt not in seen:
                        seen.add(nxt)
                        dq.append(nxt)
            elif kind == "PUSH":
                popped, q, pop_reg, pop_t, ans = self.eval_excursion_full(
                    adj, 1, act[1], t + 1, alpha_fn, query_log=all_queries
                )
                if popped:
                    nr = self.pop_resume(1, pop_reg, pop_t, ans)
                    nxt = (nr, pop_t)
                    if nxt not in seen:
                        seen.add(nxt)
                        dq.append(nxt)
            else:
                raise ValueError(kind)
        return 0, all_queries


def make_multidepth_test_machine(m):
    """Concrete height-3 csNL machine that poses nested queries at ALL depths 1, 2, 3!
    - Height 0: start reg=0 nondeterministically branches to reg=1 (pushes height 1) or reg=2 (pushes height 1).
    - Height 1:
        reg=10: pushes height 2 (child_reg=20) which computes a 1-hop reachability vector at DEPTH 2!
                (adversarial test: queries an m-bit graph vector at DEPTH 2, NOT depth 1!)
                Then writes a 2-bit query (ans_from_h2, 1) at depth 1 and pops!
        reg=11: pushes height 2 (child_reg=21) which pushes TWO sequential height-3 queries
                ('10' and '01') and writes their XOR as a 1-bit query at depth 2, then height 1
                writes an m-bit 2-hop reachability candidate at depth 1 and pops!
    - Height 0 accepts iff the popped answer from height 1 is 1 (at reg=99).
    """
    T_max = 60

    def step_h0(reg, t, adj):
        if reg == 0:
            return ("ND", [1, 2])
        if reg == 1:
            return ("PUSH", 10)
        if reg == 2:
            return ("PUSH", 11)
        if reg == 99:
            return ("ACCEPT",)
        return ("REJECT",)

    def step_hd(d, reg, t, adj):
        if d == 3:
            # Two different depth-3 sub-excursions: reg 30..32 writes (1, 0), reg 40..42 writes (0, 1)
            if reg == 30:
                return ("WRITE", 1, 31)
            if reg == 31:
                return ("WRITE", 0, 32)
            if reg == 32:
                return ("POP",)
            if reg == 40:
                return ("WRITE", 0, 41)
            if reg == 41:
                return ("WRITE", 1, 42)
            if reg == 42:
                return ("POP",)
            if reg == 45:
                return ("WRITE", 0, 46)
            if reg == 46:
                return ("WRITE", 1, 47)
            if reg == 47:
                return ("POP",)
            return ("MOVE", reg)  # intentional clock-timeout non-popping loop for testing
        if d == 2:
            # reg=20..20+m: writes 1-hop reachability vector of adj at DEPTH 2 (adversarial!)
            if 20 <= reg < 20 + m:
                v = reg - 20
                bit = 1 if (v == m - 1 or (m - 1) in adj[v]) else 0
                return ("WRITE", bit, reg + 1)
            if reg == 20 + m:
                return ("POP",)
            # reg=21 -> pushes two sequential depth-3 queries ('10' then '01'), writes their XOR
            if reg == 21:
                return ("PUSH", 30)
            if reg == 50:  # first d=3 returned 0 -> push second d=3 (reg=40)
                return ("PUSH", 40)
            if reg == 51:  # first d=3 returned 1 -> push second d=3 (reg=45)
                return ("PUSH", 45)
            if reg == 60:  # XOR=0 -> write 0
                return ("WRITE", 0, 65)
            if reg == 61:  # XOR=1 -> write 1
                return ("WRITE", 1, 65)
            if reg == 65:
                return ("POP",)
            return ("MOVE", reg)
        if d == 1:
            if reg == 10:
                return ("PUSH", 20)
            if reg == 70:  # depth-2 1-hop query returned 0 -> write (0, 1)
                return ("WRITE", 0, 72)
            if reg == 71:  # depth-2 1-hop query returned 1 -> write (1, 1)
                return ("WRITE", 1, 72)
            if reg == 72:
                return ("WRITE", 1, 73)
            if reg == 73:
                return ("POP",)
            if reg == 11:
                return ("PUSH", 21)
            if reg == 80:  # depth-2 returned 0 -> write 0^m
                return ("MOVE", 100)
            if reg == 81:  # depth-2 returned 1 -> write 2-hop reachability candidate
                return ("MOVE", 200)
            if 100 <= reg < 100 + m:
                return ("WRITE", 0, reg + 1)
            if reg == 100 + m:
                return ("POP",)
            if 200 <= reg < 200 + m:
                v = reg - 200
                # 2-hop reachability to m-1
                ok = (v == m - 1) or ((m - 1) in adj[v]) or any((m - 1) in adj[w] for w in adj[v])
                return ("WRITE", 1 if ok else 0, reg + 1)
            if reg == 200 + m:
                return ("POP",)
            return ("MOVE", reg)
        raise ValueError(d)

    def pop_resume(d_popped, pop_reg, pop_t, ans):
        if d_popped == 3:
            if pop_reg == 32:
                return 51 if ans == 1 else 50
            if pop_reg == 42:  # ans1 == 0, so XOR == ans2
                return 61 if ans == 1 else 60
            if pop_reg == 47:  # ans1 == 1, so XOR == 1 - ans2
                return 60 if ans == 1 else 61
        if d_popped == 2:
            if pop_reg == 20 + m:
                return 71 if ans == 1 else 70
            if pop_reg == 65:
                return 81 if ans == 1 else 80
        if d_popped == 1:
            return 99 if ans == 1 else 98
        raise ValueError((d_popped, pop_reg))

    reg_dom = {
        1: [10, 11, 70, 71, 72, 73, 80, 81] + list(range(100, 101 + m)) + list(range(200, 201 + m)),
        2: list(range(20, 21 + m)) + [21, 50, 51, 60, 61, 65],
        3: [30, 31, 32, 40, 41, 42, 45, 46, 47, 49],  # 49 is intentional non-popping loop
    }
    return ClockedCSNLMachine(m, h=3, T_max=T_max, reg_domain=reg_dom,
                              step_h0=step_h0, step_hd=step_hd, pop_resume=pop_resume)


def suite_2_recomputation():
    m = 4
    M = make_multidepth_test_machine(m)
    # Canonical stripped finite-subset table (only nonempty trailing-1 keys)
    alpha_prefix = {(1,): 1, (0, 1): 0, (1, 1): 1}
    l_cutoff = 3  # allows |Q|_set < 3, i.e., stripped length in {0, 1, 2}

    def alpha_fn(q):
        s = strip_trailing_zeros(q)
        return alpha_prefix.get(s, 0) if len(s) < l_cutoff else 0

    adj = [[1], [2], [3], []]  # 3-hop path 0->1->2->3
    tested = 0
    for d in (1, 2, 3):
        for reg0 in M.reg_domain[d]:
            for t0 in (0, 1, 5, 58):  # includes near-timeout t0=58!
                pop_f, q_f, pr_f, pt_f, ans_f = M.eval_excursion_full(adj, d, reg0, t0, alpha_fn)
                pop_r, len_r, pr_r, pt_r, ans_r = M.recompute_excursion_logspace(
                    adj, d, reg0, t0, alpha_prefix, l_cutoff, target_j=None
                )
                assert pop_r == pop_f, f"Pop mismatch at d={d}, reg0={reg0}, t0={t0}"
                if pop_f:
                    assert len_r == len(q_f) and pr_r == pr_f and pt_r == pt_f and ans_r == ans_f
                    q_recomp = tuple(
                        M.recompute_excursion_logspace(adj, d, reg0, t0, alpha_prefix, l_cutoff, target_j=j)
                        for j in range(len_r)
                    )
                    assert q_recomp == q_f, f"Bit mismatch: {q_recomp} != {q_f}"
                tested += 1

    # Explicitly test Lemma 1.3 finite-subset boundary cases:
    # (a) l_cutoff = 1 (Q=(1,) has |Q|_set=1 >= 1 -> must give 0; Q=(0,0) -> 0)
    # (b) l_cutoff = 3 with boundary Q=(0,0,1) (1 at pos=l-1=2 -> must give 0)
    # (c) trailing-zero-padded earlier-stage query Q=(1,0,0,0,0) (|Q|_set=1 < 3 <= |Q|_raw=5 -> must give alpha((1,))=1!)
    # (d) PUSH writing initial bit b_0 in {0, 1} simultaneously with pushing!
    def make_boundary_machine(seq, push_init=None):
        def step_h0(reg, t, _adj):
            return ("PUSH", 0)
        def step_hd(d, reg, t, _adj):
            if d == 1:
                if reg == 0:
                    if push_init is None:
                        return ("PUSH", 0)
                    return ("PUSH", 0, push_init)
                if reg == 1:
                    return ("WRITE", 1, 2)
                return ("POP",)
            # d == 2: write seq[reg:]
            if reg < len(seq):
                return ("WRITE", seq[reg], reg + 1)
            return ("POP",)
        def pop_resume(d_popped, pop_reg, pop_t, ans):
            return 1 if ans == 1 else 2
        return ClockedCSNLMachine(2, h=2, T_max=30, reg_domain={1: [0, 1, 2], 2: [0]},
                                  step_h0=step_h0, step_hd=step_hd, pop_resume=pop_resume)

    boundary_tests = [
        # (l_cut, table, push_init, rest_seq, expected_child_ans)
        (1, {(1,): 1}, None, (1,), 0),                  # l=1, Q=(1,) -> |Q|_set=1 not < 1!
        (1, {(1,): 1}, 1, (), 0),                       # l=1, PUSH b_0=1 -> |Q|_set=1 not < 1!
        (1, {(1,): 1}, 0, (0, 0), 0),                   # l=1, PUSH b_0=0, Q=(0,0,0) -> 0
        (3, {(1,): 1, (1, 1): 1}, None, (0, 0, 1), 0),  # pos=l-1=2 -> |Q|_set=3 not < 3!
        (3, {(1,): 1, (1, 1): 1}, None, (1, 0, 0, 0, 0), 1),  # trailing zeros: |Q|_set=1 < 3 <= 5!
        (3, {(1,): 1, (1, 1): 1}, 1, (0, 0, 0, 0), 1),  # PUSH b_0=1 + trailing zeros!
        (3, {(1,): 1, (1, 1): 1}, 1, (1, 0, 0, 0), 1),  # PUSH b_0=1 + (1,0,0,0) -> (1,1)!
        (3, {(1,): 1, (1, 1): 1}, 1, (0, 1, 0), 0),     # PUSH b_0=1 + (0,1,0) -> 1 at pos=2 -> 0!
    ]
    for l_cut, tbl, p_init, rest, exp_ans in boundary_tests:
        Mb = make_boundary_machine(rest, push_init=p_init)

        def ab_fn(q, t_ref=tbl, lc=l_cut):
            s = strip_trailing_zeros(q)
            return t_ref.get(s, 0) if len(s) < lc else 0

        pop_f, q_f, pr_f, pt_f, ans_f = Mb.eval_excursion_full([], 1, 0, 0, ab_fn)
        pop_r, len_r, pr_r, pt_r, ans_r = Mb.recompute_excursion_logspace(
            [], 1, 0, 0, tbl, l_cut, target_j=None
        )
        assert pop_f and pop_r and len_r == len(q_f) and ans_f == ans_r
        assert len_r == (1 if exp_ans == 1 else 0), f"Boundary mismatch for l={l_cut}, p={p_init}, rest={rest}"
        tested += 1

    print(
        f"[Suite 2] Height-3 O((h-d+1)(log N + l)) recursive bit-recomputer & finite-subset/PUSH-b0 "
        f"boundaries verified across {tested} cases: PASS"
    )


def suite_3_all_depth_diagonalization():
    alpha_prefix = {(1,): 1, (0, 1): 0, (1, 1): 1}
    l_cutoff = 4  # cut off below m = 4 and m = 5!

    def alpha_prev_fn(q):
        s = strip_trailing_zeros(q)
        return alpha_prefix.get(s, 0) if len(s) < l_cutoff else 0

    total_dags = 0
    for m in (4, 5):
        M = make_multidepth_test_machine(m)
        pairs = [(u, v) for u in range(m) for v in range(u + 1, m)]
        # Entry configurations that can actually be pushed at depths 1, 2, 3
        entry_regs = {1: (10, 11), 2: (20, 21), 3: (30, 40, 45)}

        def D_i_decide(adj):
            """All-depth logspace greedy-walk machine D_i (scanning d = 1..h and entry configs)."""
            for d in (1, 2, 3):
                for reg0 in entry_regs[d]:
                    # Try canonical step offset t0 = d (matching exact reach in our machine; full D_i loops all t0)
                    pop, qlen, _, _, _ = M.recompute_excursion_logspace(
                        adj, d, reg0, d, alpha_prefix, l_cutoff, target_j=None
                    )
                    if not pop or qlen < m:
                        continue
                    # Recompute bit 0
                    if M.recompute_excursion_logspace(adj, d, reg0, d, alpha_prefix, l_cutoff, target_j=0) != 1:
                        continue
                    curr = 0
                    while curr < m - 1:
                        nxt = None
                        for w in adj[curr]:
                            if M.recompute_excursion_logspace(adj, d, reg0, d, alpha_prefix, l_cutoff, target_j=w) == 1:
                                nxt = w
                                break
                        if nxt is None:
                            break
                        curr = nxt
                    if curr == m - 1:
                        return 1
            return 0

        fail_witnesses = []
        depth2_caught = 0
        for mask in range(1 << len(pairs)):
            adj = [[] for _ in range(m)]
            for idx, (u, v) in enumerate(pairs):
                if (mask >> idx) & 1:
                    adj[u].append(v)
            total_dags += 1
            qG = reach_vector(adj, m)
            true_yes = qG[0]
            di_ans = D_i_decide(adj)
            # 1. Unconditional soundness
            if di_ans == 1:
                assert true_yes == 1, f"Soundness failed on m={m}, adj={adj}"
            # Check adversarial depth-2 catch on 1-hop graph 0 -> m-1 (where depth 2 writes qG!)
            if (m - 1) in adj[0]:
                assert di_ans == 1
                depth2_caught += 1
            if true_yes == 1 and di_ans == 0:
                fail_witnesses.append((adj, qG))

        assert depth2_caught > 0
        assert len(fail_witnesses) > 0, f"Expected multi-hop failure witness for m={m}"

        # Verify Exclusion & Full Multi-Depth Diagonalization on the first 5 failure witnesses
        for adj_star, q_star in fail_witnesses[:5]:
            # Check q_star is absent from ALL queries at ALL depths 1..3 and ALL t0=0..T_max!
            out_before, qs_before = M.accepts_full(adj_star, 0, alpha_prev_fn)
            assert q_star not in [q for _, q in qs_before], "Failure witness q* was queried!"
            # Also check EVERY (d, reg0, t0) across the entire configuration space
            for d in (1, 2, 3):
                for reg0 in entry_regs[d]:
                    for t0 in range(0, M.T_max + 1):
                        pop, q, _, _, _ = M.eval_excursion_full(adj_star, d, reg0, t0, alpha_prev_fn)
                        if pop:
                            assert q[:m] != q_star, "Query has q_star as prefix (raw or trailing-zero match)!"

            # Flip alpha(q_star) = 1 - out_before (0 everywhere else >= l_cutoff)
            diag_val = 1 - out_before

            def alpha_diag_fn(q, q_s=q_star, dv=diag_val):
                s = strip_trailing_zeros(q)
                if len(s) < l_cutoff:
                    return alpha_prefix.get(s, 0)
                if s == q_s:
                    return dv
                return 0

            out_after, qs_after = M.accepts_full(adj_star, 0, alpha_diag_fn)
            assert qs_after == qs_before, "Excursion queries changed after diagonalization!"
            assert out_after == out_before, "Machine output changed after diagonalization!"
            assert out_after != alpha_diag_fn(q_star), "Diagonalization failed to disagree with L_alpha!"
            # Trailing-zero invariance check on q_star * 0^r
            assert alpha_diag_fn(q_star + (0, 0, 0)) == alpha_diag_fn(q_star)

    print(
        f"[Suite 3] All-depth (d=1,2,3) D_i soundness, exclusion, and diagonalization verified "
        f"across all {total_dags} forward DAGs (m=4,5): PASS"
    )


# ============================================================================
# Suite 4: Theorem 2A — Syntactic csNL^call(alpha) = AC^0(STCONN, alpha)
# ============================================================================

def suite_4_syntactic_csnl_call():
    """Verify bidirectional equivalence between AC^0(STCONN, alpha) and syntactic csNL^call(alpha)
    (constant-height call stack of interleaved deterministic Q-frames and nondeterministic NL-frames)
    on a nested 2-oracle-depth circuit:
      Layer 1: q1(G)[v] = STCONN(G, v, m-1) for v in 0..m-1
      Layer 2: b1 = alpha(q1(G))
      Layer 3: G2 has edges of G if b1==1, else reversed-index forward edges (u, v) iff (m-1-v, m-1-u) in G
      Layer 4: q2(G)[v] = STCONN(G2, v, m-1)
      Layer 5: out = alpha(q2(G))
    """
    m = 4
    pairs = [(u, v) for u in range(m) for v in range(u + 1, m)]

    # Test 3 different oracles alpha on {0,1}^4
    oracles = [
        lambda q: 1 if sum(q) % 2 == 1 else 0,
        lambda q: 1 if (len(q) == 4 and q[0] == 1 and q[1] == 0) else 0,
        lambda q: 1 if q in {(1, 1, 1, 1), (0, 1, 0, 1), (1, 0, 1, 1)} else 0,
    ]

    def eval_circuit_ref(adj, alpha):
        q1 = reach_vector(adj, m)
        b1 = alpha(q1)
        if b1 == 1:
            adj2 = adj
        else:
            adj2 = [[] for _ in range(m)]
            for u in range(m):
                for v in adj[u]:
                    adj2[m - 1 - v].append(m - 1 - u)
        q2 = reach_vector(adj2, m)
        return alpha(q2)

    def eval_csnl_call(adj, alpha):
        """Exact syntactic csNL^call(alpha) machine (max stack height 4: Q -> NL -> Q -> NL)."""
        max_h = 0

        def push_nl(depth, graph_mode, start_v, target_v):
            nonlocal max_h
            if depth > max_h:
                max_h = depth
            # Nondeterministic logspace reachability frame: returns 1 iff accepting path exists!
            # Evaluates each edge (u, v) deterministically via child calls if graph_mode == 2.
            seen = {start_v}
            dq = deque([start_v])
            while dq:
                u = dq.popleft()
                if u == target_v:
                    return 1
                for v in range(m):
                    if graph_mode == 1:
                        has_edge = v in adj[u]
                    else:
                        # Push child Q-frame to get b1 = alpha(q1(G))
                        b1 = push_q(depth + 1, 1)
                        if b1 == 1:
                            has_edge = v in adj[u]
                        else:
                            has_edge = (m - 1 - u) in adj[m - 1 - v]
                    if has_edge and v not in seen:
                        seen.add(v)
                        dq.append(v)
            return 0

        def push_q(depth, stage):
            nonlocal max_h
            if depth > max_h:
                max_h = depth
            # Deterministic query-writing frame: writes m bits via child NL-frames, pops alpha(Q)
            tape = []
            for v in range(m):
                bit = push_nl(depth + 1, stage, v, m - 1)
                tape.append(bit)
            return alpha(tuple(tape))

        out = push_q(1, 2)
        assert max_h == 4
        return out

    # Also verify reverse compilation: csNL^call -> layered STCONN + length-multiplexed alpha circuit
    def eval_reverse_compiled_circuit(adj, alpha):
        # Level 4 (NL, stage 1): compute ret_4(v) = STCONN(G, v, m-1)
        ret_4 = {v: (1 if is_reachable(adj, m, v, m - 1) else 0) for v in range(m)}
        # Level 3 (Q, stage 1): extract deterministic path length L=m and bits from ret_4, apply alpha_L
        q1 = tuple(ret_4[v] for v in range(m))
        ret_3 = alpha(q1)
        # Level 2 (NL, stage 2): build G_2 from ret_3, compute ret_2(v) = STCONN(G_2, v, m-1)
        adj2 = [[] for _ in range(m)]
        for u in range(m):
            for v in range(m):
                edge = (v in adj[u]) if ret_3 == 1 else ((m - 1 - u) in adj[m - 1 - v])
                if edge:
                    adj2[u].append(v)
        ret_2 = {v: (1 if is_reachable(adj2, m, v, m - 1) else 0) for v in range(m)}
        # Level 1 (Q, stage 2): extract bits from ret_2, apply alpha_L
        q2 = tuple(ret_2[v] for v in range(m))
        return alpha(q2)

    checked = 0
    for alpha in oracles:
        for mask in range(1 << len(pairs)):
            adj = [[] for _ in range(m)]
            for idx, (u, v) in enumerate(pairs):
                if (mask >> idx) & 1:
                    adj[u].append(v)
            ref = eval_circuit_ref(adj, alpha)
            sim = eval_csnl_call(adj, alpha)
            rev = eval_reverse_compiled_circuit(adj, alpha)
            assert ref == sim == rev
            checked += 1

    print(f"[Suite 4] Syntactic csNL^call(alpha) <-> AC^0(STCONN, alpha) bidirectional check ({checked} runs): PASS")


# ============================================================================
# Suite 5: Theorem 2B — Purely Existential sv-csNL(alpha) = AC^0(STCONN, alpha)
#          (Immerman-Szelepcsenyi Query-Writer + (v, pos) STCONN Bit Extraction)
# ============================================================================

def immerman_szelepcsenyi_all_branches(adj, m, s, t):
    """Enumerate ALL nondeterministic branches of Immerman-Szelepcsenyi inductive counting
    on graph adj (0..m-1) deciding STCONN(adj, s, t), returning set of outputs on all
    non-aborting branches. (Exact exhaustive branch tree for small m.)
    """
    # Exact step-by-step witness verification (branching over guesses r_v in {0, 1}):
    # To keep exhaustive branching tiny while remaining 100% genuine nondeterministic I-S:
    # Step d: given exact N_d, for each v guess r_v in {0,1}:
    #   - r_v == 1: guess a path of length <= d+1 from s to v (branch over all simple paths <= d+1)
    #   - r_v == 0: guess subset S of size N_d of vertices with valid paths <= d from s,
    #               verify for EVERY u in S that u != v and v not in adj[u] (else ABORT!).
    # Precompute valid distance-<=d witnesses (path existence) via exact nondeterministic path enumeration
    def all_paths_le(src, dst, max_len):
        """Return list of all paths of length <= max_len from src to dst."""
        res = []
        dq = deque([(src, (src,))])
        while dq:
            u, path = dq.popleft()
            if u == dst:
                res.append(path)
            if len(path) - 1 < max_len:
                for w in adj[u]:
                    dq.append((w, path + (w,)))
        return res

    # Inductive count branches: maintain set of surviving (N_d,) states
    surviving_counts = {1}  # d = 0: only {s} reachable in 0 steps
    for d in range(m - 1):
        next_surviving = set()
        # Precompute vertices reachable in <= d steps (those with >= 1 valid witness path)
        reach_d = [u for u in range(m) if all_paths_le(s, u, d)]
        for N_d in surviving_counts:
            # Nondeterministically process v = 0..m-1
            possible_N_next = {0}
            for v in range(m):
                updated = set()
                for c_next in possible_N_next:
                    # Branch r_v = 1: requires a valid path s -> v of length <= d + 1
                    if all_paths_le(s, v, d + 1):
                        updated.add(c_next + 1)
                    # Branch r_v = 0: requires finding N_d distinct vertices u with valid <=d path
                    # such that NONE equals v and NONE has an edge to v!
                    valid_non_preds = [u for u in reach_d if u != v and v not in adj[u]]
                    if len(valid_non_preds) >= N_d:
                        updated.add(c_next)
                possible_N_next = updated
            next_surviving |= possible_N_next
        surviving_counts = next_surviving

    # Final decision branches for target t using N_{m-1}
    reach_all = [u for u in range(m) if all_paths_le(s, u, m - 1)]
    outputs = set()
    for N_final in surviving_counts:
        if all_paths_le(s, t, m - 1):
            outputs.add(1)
        valid_non_t = [u for u in reach_all if u != t]
        if len(valid_non_t) >= N_final:
            outputs.add(0)
    return outputs


def suite_5_sv_csnl():
    # 5a. Verify Immerman-Szelepcsenyi single-valued query-writing across ALL 64 forward DAGs on m = 4!
    m = 4
    pairs = [(u, v) for u in range(m) for v in range(u + 1, m)]
    for mask in range(1 << len(pairs)):
        adj = [[] for _ in range(m)]
        for idx, (u, v) in enumerate(pairs):
            if (mask >> idx) & 1:
                adj[u].append(v)
        q_true = reach_vector(adj, m)
        # Build all non-aborting query strings written bit-by-bit via Immerman-Szelepcsenyi
        written_bits_sets = []
        for v in range(m):
            outs = immerman_szelepcsenyi_all_branches(adj, m, v, m - 1)
            # Single-valuedness: EVERY non-aborting branch outputs the UNIQUE true bit!
            assert outs == {q_true[v]}, f"I-S single-valuedness failed: outs={outs}, true={q_true[v]}"
            written_bits_sets.append(outs)

    # 5b. Verify (v, pos) STCONN bit-extraction circuit on a genuine nondeterministic height-2
    #     sv-csNL machine with aborting branches and multiple distinct popping paths writing the same query!
    #
    # Level 2 (from entry w0=0):
    #   nondeterministically branches to state 1 (aborts at state 2), OR state 3 (writes '1', '0', pops at state 5),
    #   OR state 6 (writes '1', then nondet moves to 7 or 8, both write '0' and pop at 9 or 10!).
    #   Notice: TWO distinct popping configurations (5 and 9/10) and an aborting branch, ALL popping paths write (1, 0)!
    # Level 1 (from entry v0=0):
    #   writes bit x0, pushes level 2 (w0=0), receives ans2 = alpha(1,0), nondeterministically forks into
    #   an aborting branch OR writes (ans2 ^ x1) and pops!
    alpha_sv = {(1, 0): 1, (0, 1): 1, (1, 0, 1): 1}  # test oracle

    def alpha_fn(q):
        return alpha_sv.get(q, 0)

    def extract_sv_level(nodes, edges, write_transitions, entry_node, pop_nodes, max_len):
        """Exact Theorem 2B (v, pos) STCONN bit-extraction circuit!
        nodes: list of (reg, pos) vertices; edges: dict u -> list of v;
        write_transitions: list of ((reg, pos), bit, (next_reg, pos+1)).
        """
        idx = {u: i for i, u in enumerate(nodes)}
        n_v = len(nodes)
        adj_g = [[] for _ in range(n_v)]
        for u, vs in edges.items():
            for v in vs:
                adj_g[idx[u]].append(idx[v])

        # Find reachable pop nodes and check unique length L
        reach_pops = [p for p in pop_nodes if is_reachable(adj_g, n_v, idx[entry_node], idx[p])]
        if not reach_pops:
            return False, None, []
        lengths = {p[1] for p in reach_pops}
        assert len(lengths) == 1, f"Non-unique pop length: {lengths}"
        L = next(iter(lengths))

        # Extract each bit j in 0..L-1 via STCONN((v0,0)->(v,j)) AND STCONN((v',j+1)->(v_pop,L))
        bits = []
        for j in range(L):
            can_write = set()
            for (u, b, w) in write_transitions:
                if u[1] != j:
                    continue
                if is_reachable(adj_g, n_v, idx[entry_node], idx[u]):
                    if any(is_reachable(adj_g, n_v, idx[w], idx[p]) for p in reach_pops):
                        can_write.add(b)
            assert len(can_write) == 1, f"Non-single-valued bit at pos {j}: {can_write}"
            bits.append(next(iter(can_write)))
        return True, tuple(bits), reach_pops

    # Build Level 2 (v, pos) graph
    L2_nodes = [(r, p) for r in range(11) for p in range(3)]
    L2_edges = {u: [] for u in L2_nodes}
    L2_writes = []

    def add_move(E, r1, r2, max_p):
        for p in range(max_p + 1):
            E[(r1, p)].append((r2, p))

    def add_write(E, W, r1, b, r2, max_p):
        for p in range(max_p):
            E[(r1, p)].append((r2, p + 1))
            W.append(((r1, p), b, (r2, p + 1)))

    # 0 -> ND {1 (abort), 3, 6}
    add_move(L2_edges, 0, 1, 2)
    add_move(L2_edges, 1, 2, 2)  # dead end (abort)
    add_move(L2_edges, 0, 3, 2)
    add_write(L2_edges, L2_writes, 3, 1, 4, 2)
    add_write(L2_edges, L2_writes, 4, 0, 5, 2)  # pop at 5
    add_move(L2_edges, 0, 6, 2)
    add_write(L2_edges, L2_writes, 6, 1, 7, 2)
    add_move(L2_edges, 7, 8, 2)
    add_write(L2_edges, L2_writes, 7, 0, 9, 2)   # pop at 9
    add_write(L2_edges, L2_writes, 8, 0, 10, 2)  # pop at 10
    L2_pops = [(5, p) for p in range(3)] + [(9, p) for p in range(3)] + [(10, p) for p in range(3)]

    pops2, q2, reach_pops2 = extract_sv_level(L2_nodes, L2_edges, L2_writes, (0, 0), L2_pops, 2)
    assert pops2 and q2 == (1, 0) and len(reach_pops2) == 3
    ans2 = alpha_fn(q2)
    assert ans2 == 1

    # Now test Level 1 across all 4 inputs (x0, x1) in {0, 1}^2!
    for x0 in (0, 1):
        for x1 in (0, 1):
            L1_nodes = [(r, p) for r in range(8) for p in range(4)]
            L1_edges = {u: [] for u in L1_nodes}
            L1_writes = []
            # 0 writes x0 -> 1; 1 pushes level 2 -> resumes at 2 (since pops2 and ans2 == 1)
            add_write(L1_edges, L1_writes, 0, x0, 1, 3)
            if pops2:
                add_move(L1_edges, 1, 2 if ans2 == 1 else 3, 3)
            # From 2: ND to aborting branch 4, or write (ans2 ^ x1) -> 5, write 1 -> 6 (pop)
            add_move(L1_edges, 2, 4, 3)  # abort
            add_write(L1_edges, L1_writes, 2, ans2 ^ x1, 5, 3)
            add_write(L1_edges, L1_writes, 5, 1, 6, 3)  # pop at 6
            L1_pops = [(6, p) for p in range(4)]
            pops1, q1, _ = extract_sv_level(L1_nodes, L1_edges, L1_writes, (0, 0), L1_pops, 3)
            assert pops1 and q1 == (x0, ans2 ^ x1, 1)
            assert alpha_fn(q1) == (1 if (x0 == 1 and (ans2 ^ x1) == 0) else 0)

    print("[Suite 5] Purely existential sv-csNL I-S single-valued query writing (64/64 DAGs) & (v,pos) STCONN extraction: PASS")


# ============================================================================
# Suite 6: AST Zero-Float Audit
# ============================================================================

def suite_6_ast_zero_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_modules = {"math", "cmath", "numpy", "scipy", "statistics", "random", "decimal"}
    forbidden_calls = {"float", "truediv"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' operator found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in forbidden_modules
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden_modules
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden_calls
    print("[Suite 6] AST zero-float / zero-truediv audit: PASS")


def main():
    suite_1_fdag_reduction()
    suite_2_recomputation()
    suite_3_all_depth_diagonalization()
    suite_4_syntactic_csnl_call()
    suite_5_sv_csnl()
    suite_6_ast_zero_float()
    print("PASS")


if __name__ == "__main__":
    main()
