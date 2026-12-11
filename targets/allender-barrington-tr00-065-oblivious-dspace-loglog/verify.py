#!/usr/bin/env python3
"""
Exact pure-stdlib mechanical verification for:
  Resolution of the Obliviousness Question for DSPACE(log log n) and
  Polylog-Width Branching Programs (Allender-Barrington TR00-065 §5 / HAB02 §7).

Suites:
  1. Lemma 2.1 & Theorem 2.2: Exact bit-field & bit-slicing layer-oblivious
     leveled BP simulating arbitrary (possibly looping) 2DFAs, interval-contract
     verification, exhaustive small-n tests, 1M-layer H=3 multi-bounce test,
     and exact integer inequality verification up to n = 10^18.
  2. Theorem 3.1: Direct non-oblivious endmarker-delimited DSPACE TM to
     bit-sliced layer-oblivious BP end-to-end verification.
  3. Lemma 4.1 & Theorem 4.2: Exact schoolbook multiply-add BP P_mac(A,B,C,D),
     Horner EQ_IDX_k (testing BOTH power-of-2 n=2 and non-power-of-2 n=3!),
     and full FO[<,+,*,BIT](B) structural-induction BP combinators including
     oracle quantifier with binary candidate-length dispatch and m=0.
  4. Theorem 4.3: Exact step-by-step sub-cell 8-sweep one-way oblivious TM
     M_comp (explicit O(m^2) unary-doubling init, start_mark/end_mark zero-
     overshoot sweeps, exact power-of-2 T_step(m)=8*b(m), uniform halting step
     T(N), step-for-step equality with closed-form bit-shift pos(N, tau)),
     N=1 boundary guard, and DLOGTIME-computable m(n) padding invariants.
  5. Theorem 5.1: Exact R-ary composition AC circuit evaluation and exact
     integer parameter bounds up to n = 10^30.
  6. AST Purity Audit: Zero float/complex/Div/Pow/pow()/random/3rd-party.
"""

import ast
import itertools
import pathlib
import sys
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Pure-integer helpers (zero float, zero /, zero **, zero pow())
# ---------------------------------------------------------------------------

def ceil_log2(x: int) -> int:
    """Exact ceil(log2(x)) for integer x >= 1."""
    assert x >= 1
    return (x - 1).bit_length()


def floor_log2(x: int) -> int:
    """Exact floor(log2(x)) for integer x >= 1."""
    assert x >= 1
    return x.bit_length() - 1


def ceil_div(a: int, b: int) -> int:
    """Exact ceil(a / b) for a >= 0, b >= 1."""
    assert a >= 0 and b >= 1
    return (a + b - 1) // b


def int_pow(base: int, exp: int) -> int:
    """Exact integer exponentiation without ast.Pow or pow()."""
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res *= cur
        cur *= cur
        e >>= 1
    return res


def lcg_next(state: int) -> int:
    """Deterministic integer LCG (no random module)."""
    return (state * 1103515245 + 12345) & 0x7FFFFFFF


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2.1 & Theorem 2.2 (Exact Bit-Field & Bit-Slicing 2DFA -> BP)
# ---------------------------------------------------------------------------

@dataclass
class TwoDFA:
    """
    Deterministic 2DFA over input bits {0, 1} with endmarkers L_END=2, R_END=3.
    States in [w], start state q0.
    delta[(q, sym)] -> ('ACC',) | ('REJ',) | ('MOVE', q_next, dir in {-1,0,+1}).
    """
    w: int
    delta: dict
    q0: int = 0

    def exit_outcome(self, tape: list, lo: int, hi: int, p_start: int, q_start: int) -> tuple:
        """Exact Exit_{[lo, hi]}(p_start, q_start) from Section 2.1."""
        n_tape = len(tape)
        if p_start >= n_tape or q_start >= self.w:
            return ('REJ',)
        pos = p_start
        q = q_start
        seen = set()
        while True:
            if (pos, q) in seen:
                return ('REJ',)
            seen.add((pos, q))
            act = self.delta[(q, tape[pos])]
            if act[0] == 'ACC':
                return ('ACC',)
            if act[0] == 'REJ':
                return ('REJ',)
            _, q2, mv = act
            pos2 = pos + mv
            if pos2 < 0 or pos2 >= n_tape:
                return ('REJ',)
            if pos2 < lo:
                return ('L_OUT', q2)
            if pos2 > hi:
                return ('R_OUT', q2)
            pos, q = pos2, q2

    def accepts(self, x: list) -> bool:
        tape = [2] + x + [3]
        return self.exit_outcome(tape, 0, len(tape) - 1, 0, self.q0) == ('ACC',)


@dataclass
class BitSlicedBPParams:
    n: int
    b: int
    w: int
    r: int
    H: int
    h_bits: int
    B_blk: int
    B_leaf: int
    B_tot: int
    T_H: int
    W_bf: int
    acc_code: int
    rej_code: int
    b_mask: int
    h_mask: int
    blk_mask: int
    leaf_mask: int
    four_M_minus_1: int

    @staticmethod
    def build(n: int, b: int) -> "BitSlicedBPParams":
        assert n >= 1 and b >= 1
        w = 1 << b
        r = w
        m = ceil_log2(n + 2)
        H = ceil_div(m, b)
        if H < 1:
            H = 1
        h_bits = ceil_log2(H + 1)
        B_blk = 3 * b + 3
        B_leaf = b + 1
        B_tot = B_blk * H + B_leaf
        T_H = 1 << B_tot
        W_bf = 1 << (2 * b + h_bits + 4)
        acc_code = 0
        rej_code = 1 << (h_bits + 2 * b + 1)
        return BitSlicedBPParams(
            n, b, w, r, H, h_bits, B_blk, B_leaf, B_tot, T_H, W_bf,
            acc_code, rej_code, w - 1, (1 << h_bits) - 1,
            (1 << B_blk) - 1, (1 << B_leaf) - 1, (1 << B_blk) - 1,
        )

    def encode_state(self, kind: int, d: int, slot: int, side: int, q: int) -> int:
        """Pure fixed-width bit-field encoding (kind:3, d:h_bits, slot:b, side:1, q:b)."""
        return ((((kind << self.h_bits) | d) << self.b | slot) << 1 | side) << self.b | q

    def decode_state(self, v: int) -> tuple:
        b = self.b
        bm = self.b_mask
        q = v & bm
        v >>= b
        side = v & 1
        v >>= 1
        slot = v & bm
        v >>= b
        d = v & self.h_mask
        v >>= self.h_bits
        return (v, d, slot, side, q)


def bp_column_info(params: BitSlicedBPParams, t: int) -> tuple:
    """Pure bit-slicing column decoder from Section 2.2."""
    b = params.b
    H = params.H
    B_blk = params.B_blk
    B_leaf = params.B_leaf
    blk_mask = params.blk_mask
    r_mask = params.b_mask

    t_leaf = t & params.leaf_mask
    leaf_pos = 0
    shift = B_leaf + (H - 1) * B_blk
    for d in range(H):
        a_d = (t >> shift) & blk_mask
        if (a_d & 3) != 2:
            low = t & ((1 << shift) - 1)
            low_flag = 0 if low == 0 else (1 if low == 1 else 2)
            return (False, d, a_d, low_flag)
        leaf_pos = (leaf_pos << b) | ((a_d >> 2) & r_mask)
        shift -= B_blk
    return (True, leaf_pos, t_leaf, 0)


def bp_query_var(params: BitSlicedBPParams, t: int) -> int:
    """Unique input variable index in {1..n} queried by ALL vertices in column t."""
    is_leaf, p, t_leaf, _ = bp_column_info(params, t)
    if is_leaf and 1 <= t_leaf <= params.w and 1 <= p <= params.n:
        return p
    return 1


def bp_edge(
    dfa: TwoDFA,
    params: BitSlicedBPParams,
    t: int,
    v: int,
    bit: int,
    col_info: tuple = (),
) -> int:
    """Exact transition delta_bit(t, v) in [W_bf] for column t and bit in {0, 1}."""
    if col_info:
        is_leaf, p_or_d, tl_or_a, low_flag = col_info
    else:
        is_leaf, p_or_d, tl_or_a, low_flag = bp_column_info(params, t)

    if is_leaf:
        p = p_or_d
        t_leaf = tl_or_a
        if t_leaf > params.w + 1:
            return v
        kind, d, slot, side, q = params.decode_state(v)
        if t_leaf == 0:
            if kind == 3 and d == params.H and slot == 0:
                return params.encode_state(2, 0, 0, 0, q)
            return v
        if t_leaf <= params.w:
            if kind == 2 and d == 0 and slot == 0 and side == 0:
                if p > params.n + 1 or q >= dfa.w:
                    return params.rej_code
                sym = 2 if p == 0 else (3 if p == params.n + 1 else bit)
                act = dfa.delta[(q, sym)]
                if act[0] == 'ACC':
                    return params.acc_code
                if act[0] == 'REJ':
                    return params.rej_code
                _, q2, mv = act
                if mv == 0:
                    return params.encode_state(2, 0, 0, 0, q2)
                if mv == -1:
                    return params.rej_code if p == 0 else params.encode_state(4, params.H, 0, 0, q2)
                return params.rej_code if p == params.n + 1 else params.encode_state(4, params.H, 0, 1, q2)
            return v
        if kind == 2 and d == 0 and slot == 0 and side == 0:
            return params.rej_code
        return v

    # Internal boundary column (unconditional: independent of `bit`)
    if low_flag == 2:
        return v
    d_star = p_or_d
    a_star = tl_or_a
    if low_flag == 1:
        if a_star == params.four_M_minus_1:
            kind, d, slot, side, q = params.decode_state(v)
            if kind == 5 and d == d_star:
                return params.rej_code
        return v

    # low_flag == 0
    mod4 = a_star & 3
    if mod4 == 0:
        if a_star == 0:
            kind, d, slot, side, q = params.decode_state(v)
            if kind == 3 and d == d_star and slot == 0:
                return params.encode_state(5, d_star, 0 if side == 0 else params.r - 1, side, q)
        return v
    if mod4 == 1:
        j = (a_star >> 2) & params.b_mask
        kind, d, slot, side, q = params.decode_state(v)
        if kind == 5 and d == d_star and slot == j:
            return params.encode_state(3, d_star + 1, 0, side, q)
        return v
    # mod4 == 3
    j = (a_star >> 2) & params.b_mask
    kind, d, slot, side, q = params.decode_state(v)
    if kind == 4 and d == d_star + 1 and slot == 0:
        if side == 0:
            if j == 0:
                return params.encode_state(4, d_star, 0, 0, q)
            return params.encode_state(5, d_star, j - 1, 1, q)
        if j == params.r - 1:
            return params.encode_state(4, d_star, 0, 1, q)
        return params.encode_state(5, d_star, j + 1, 0, q)
    return v


def run_bit_sliced_bp(dfa: TwoDFA, x: list, b: int) -> tuple:
    """Runs the exact bit-sliced BP from t = 0 .. T_H - 1."""
    params = BitSlicedBPParams.build(len(x), b)
    v = params.encode_state(3, 0, 0, 0, dfa.q0)
    w = params.w
    n = params.n
    for t in range(params.T_H):
        info = bp_column_info(params, t)
        is_leaf, p, tl, _ = info
        bit = x[p - 1] if (is_leaf and 1 <= tl <= w and 1 <= p <= n) else x[0]
        v = bp_edge(dfa, params, t, v, bit, info)
    assert v in (params.acc_code, params.rej_code)
    return (v == params.acc_code), params


def embed_outcome(params: BitSlicedBPParams, d: int, out: tuple) -> int:
    if out[0] == 'ACC':
        return params.acc_code
    if out[0] == 'REJ':
        return params.rej_code
    if out[0] == 'L_OUT':
        return params.encode_state(4, d, 0, 0, out[1])
    assert out[0] == 'R_OUT'
    return params.encode_state(4, d, 0, 1, out[1])


def verify_suite_1() -> None:
    print("[Suite 1] Lemma 2.1 & Theorem 2.2: Exact bit-field bit-slicing 2DFA -> BP")

    delta_non_trivial = {
        (0, 2): ('MOVE', 0, 1),
        (1, 2): ('ACC',),
        (0, 0): ('MOVE', 0, 1),
        (1, 0): ('MOVE', 1, -1),
        (0, 1): ('MOVE', 1, -1),
        (1, 1): ('MOVE', 0, 1),
        (0, 3): ('MOVE', 1, -1),
        (1, 3): ('REJ',),
    }
    dfa1 = TwoDFA(2, delta_non_trivial)
    params = BitSlicedBPParams.build(2, 1)
    T_1 = 1 << (params.B_blk + params.B_leaf)

    # 1a. Verify unconditional columns satisfy delta_0 == delta_1 across ALL vertices
    rep_uncond_cols = [
        0, 1, T_1, 2 * T_1, 2 * T_1 + 4, 2 * T_1 + 8,
        2 * T_1 + 9, 2 * T_1 + 11, 2 * T_1 + 12, 3 * T_1, params.T_H - T_1 + 1,
    ]
    for t in rep_uncond_cols:
        info = bp_column_info(params, t)
        assert bp_query_var(params, t) == 1
        for v in range(params.W_bf):
            assert bp_edge(dfa1, params, t, v, 0, info) == bp_edge(dfa1, params, t, v, 1, info)

    # Verify Lemma 2.1 Part (1) & Part (2) on every depth-1 subinterval
    x_test = [0, 1]
    tape = [2] + x_test + [3]
    for j0 in range(params.r):
        t_start = (4 * j0 + 2) * T_1
        lo = j0 * params.r
        hi = (j0 + 1) * params.r - 1
        outer_states = [
            params.acc_code,
            params.rej_code,
            params.encode_state(3, 0, 0, 0, 1),
            params.encode_state(4, 0, 0, 1, 0),
            params.encode_state(5, 0, 1, 1, 1),
        ]
        for s0 in outer_states:
            cur = s0
            for off in range(T_1):
                t = t_start + off
                info = bp_column_info(params, t)
                p = bp_query_var(params, t)
                cur = bp_edge(dfa1, params, t, cur, x_test[p - 1], info)
                assert cur == s0
        for side, p_entry in ((0, lo), (1, hi)):
            for q in range(params.w):
                cur = params.encode_state(3, 1, 0, side, q)
                for off in range(T_1):
                    t = t_start + off
                    info = bp_column_info(params, t)
                    p = bp_query_var(params, t)
                    cur = bp_edge(dfa1, params, t, cur, x_test[p - 1], info)
                expected = embed_outcome(params, 1, dfa1.exit_outcome(tape, lo, hi, p_entry, q))
                assert cur == expected

    # 1b. Exhaustive tests on 8 deterministic pseudo-random 2-state 2DFAs (b=1, H=2, all x in {0,1}^{1,2})
    seed = 20261211
    checks = 0
    for _ in range(8):
        delta = {}
        for q in range(2):
            for sym in (0, 1, 2, 3):
                seed = lcg_next(seed)
                u = seed % 100
                if u < 12:
                    delta[(q, sym)] = ('ACC',)
                elif u < 24:
                    delta[(q, sym)] = ('REJ',)
                else:
                    seed = lcg_next(seed)
                    q2 = seed & 1
                    seed = lcg_next(seed)
                    if sym == 2:
                        mv = seed & 1
                    elif sym == 3:
                        mv = -(seed & 1)
                    else:
                        mv = (seed % 3) - 1
                    delta[(q, sym)] = ('MOVE', q2, mv)
        dfa = TwoDFA(2, delta)
        for n in (1, 2):
            for bits in itertools.product((0, 1), repeat=n):
                x = list(bits)
                ans_bp, _ = run_bit_sliced_bp(dfa, x, b=1)
                assert ans_bp == dfa.accepts(x)
                checks += 1

    # 1c. Exact stationary chain (length w-1=3) & stationary loop (length w=4) at b=2, H=1 (T_1=4096)
    delta_stat = {(q, sym): ('REJ',) for q in range(4) for sym in (0, 1, 2, 3)}
    delta_stat[(0, 2)] = ('MOVE', 0, 1)
    delta_stat[(0, 0)] = ('MOVE', 1, 0)
    delta_stat[(1, 0)] = ('MOVE', 2, 0)
    delta_stat[(2, 0)] = ('MOVE', 3, 0)
    delta_stat[(3, 0)] = ('MOVE', 0, 1)
    delta_stat[(0, 1)] = ('MOVE', 1, 0)
    delta_stat[(1, 1)] = ('MOVE', 2, 0)
    delta_stat[(2, 1)] = ('MOVE', 3, 0)
    delta_stat[(3, 1)] = ('MOVE', 0, 0)
    delta_stat[(0, 3)] = ('ACC',)
    dfa_stat = TwoDFA(4, delta_stat)
    for n in (1, 2):
        for bits in itertools.product((0, 1), repeat=n):
            x = list(bits)
            ans_bp, _ = run_bit_sliced_bp(dfa_stat, x, b=2)
            assert ans_bp == dfa_stat.accepts(x) == (1 not in x)
            checks += 1

    # 1d. Full 1,048,576-layer H=3 multi-bounce test (b=1, n=5)
    delta_bounce = {
        (0, 2): ('MOVE', 0, 1),
        (1, 2): ('MOVE', 1, 1),
        (0, 0): ('MOVE', 0, 1),
        (1, 0): ('MOVE', 1, 1),
        (0, 1): ('MOVE', 1, -1),
        (1, 1): ('MOVE', 1, 1),
        (0, 3): ('REJ',),
        (1, 3): ('ACC',),
    }
    dfa_b = TwoDFA(2, delta_bounce)
    for x in ([0, 0, 0, 0, 0], [0, 0, 1, 0, 0]):
        ans_bp, p_h3 = run_bit_sliced_bp(dfa_b, x, b=1)
        assert p_h3.H == 3 and p_h3.T_H == (1 << 20)
        assert ans_bp == dfa_b.accepts(x)
        checks += 1

    # 1e. Exact integer inequality checks for Theorem 2.2 up to n = 10^18
    for exp10 in (1, 2, 4, 8, 12, 18):
        n_big = int_pow(10, exp10)
        for b_big in (3, 4, 6, 10, 16, 25):
            pb = BitSlicedBPParams.build(n_big, b_big)
            assert int_pow(pb.w, pb.H) >= n_big + 2
            assert int_pow(pb.w, pb.H) < pb.w * (n_big + 2)
            assert pb.W_bf <= 32 * (pb.H + 1) * pb.w * pb.w
            assert pb.T_H < 2 * int_pow(pb.w, 5) * int_pow(n_big + 2, 4)

    print(f"  PASS ({checks} exact 2DFA-vs-BP simulations + interval contract + asymptotic bounds)")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 3.1 (Endmarker-Delimited Non-Oblivious TM -> Bit-Sliced BP)
# ---------------------------------------------------------------------------

def verify_suite_2() -> None:
    print("[Suite 2] Theorem 3.1: Non-oblivious endmarker-delimited TM -> bit-sliced BP")
    delta_tm = {(q, sym): ('REJ',) for q in range(4) for sym in (0, 1, 2, 3)}

    def cfg(ctrl: int, cell: int) -> int:
        return (ctrl << 1) | cell

    delta_tm[(cfg(0, 0), 2)] = ('MOVE', cfg(0, 0), 1)
    delta_tm[(cfg(0, 0), 0)] = ('MOVE', cfg(0, 0), 1)
    delta_tm[(cfg(0, 0), 1)] = ('MOVE', cfg(1, 1), -1)  # non-oblivious reversal
    delta_tm[(cfg(0, 0), 3)] = ('REJ',)
    delta_tm[(cfg(1, 1), 0)] = ('MOVE', cfg(1, 1), -1)
    delta_tm[(cfg(1, 1), 1)] = ('MOVE', cfg(1, 1), -1)
    delta_tm[(cfg(1, 1), 2)] = ('MOVE', cfg(1, 0), 1)
    delta_tm[(cfg(1, 0), 0)] = ('MOVE', cfg(1, 0), 1)
    delta_tm[(cfg(1, 0), 1)] = ('MOVE', cfg(0, 1), 1)
    delta_tm[(cfg(1, 0), 3)] = ('ACC',)
    delta_tm[(cfg(0, 1), 0)] = ('MOVE', cfg(0, 1), 1)
    delta_tm[(cfg(0, 1), 1)] = ('MOVE', cfg(1, 0), 1)
    delta_tm[(cfg(0, 1), 3)] = ('REJ',)

    tm_dfa = TwoDFA(4, delta_tm, q0=cfg(0, 0))
    checks = 0
    for n in (1, 2):
        for bits in itertools.product((0, 1), repeat=n):
            x = list(bits)
            ones = sum(x)
            expected = (ones >= 2) and ((ones & 1) == 0)
            assert tm_dfa.accepts(x) == expected
            ans_bp, p_tm = run_bit_sliced_bp(tm_dfa, x, b=2)
            assert ans_bp == expected and p_tm.H == 1 and p_tm.T_H == 4096
            checks += 1
    print(f"  PASS ({checks} exhaustive non-oblivious TM vs bit-sliced BP checks)")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 4.1 & Theorem 4.2 (P_mac, Horner EQ_IDX_k, FO-Turing Closure)
# ---------------------------------------------------------------------------

def run_p_mac(A: int, B: int, C: int, D: int, k: int, ell: int) -> int:
    """Exact leveled BP P_mac(A, B, C, D) from Lemma 4.1."""
    L_bit = (k + 1) * ell
    ell_1 = ceil_log2(L_bit + 1)
    M_1 = 1 << ell_1
    W = 4 * M_1
    assert M_1 >= L_bit + 1
    assert 0 <= A < (1 << (k * ell)) and 0 <= D < (1 << (k * ell))
    assert 0 <= B < (1 << ell) and 0 <= C < (1 << ell)

    v = 0
    for u in range(M_1):
        for r in range(M_1):
            bad = v // (2 * M_1)
            acc = v % (2 * M_1)
            if u < L_bit:
                if r == 0:
                    c_u = (C >> u) & 1 if u < ell else 0
                    ab = ((A >> u) & 1) * (B & 1) if u < k * ell else 0
                    acc = acc + c_u + ab
                    assert acc <= 2 * ell + 1 <= M_1 < 2 * M_1
                elif 1 <= r < ell:
                    idx = u - r
                    if 0 <= idx < k * ell:
                        acc = acc + ((A >> idx) & 1) * ((B >> r) & 1)
                    assert acc <= 2 * ell + 1 <= M_1 < 2 * M_1
                elif r == ell:
                    d_u = (D >> u) & 1 if u < k * ell else 0
                    if (acc & 1) != d_u:
                        bad = 1
                    acc = acc >> 1
                    assert acc <= ell
                v = bad * (2 * M_1) + acc
            elif u == M_1 - 1 and r == M_1 - 1:
                v = 1 if (bad == 0 and acc == 0) else 0
            assert 0 <= v < W
    return v


@dataclass
class LayerObliviousBP:
    """Exact layer-oblivious leveled Boolean BP with power-of-2 length L and width W."""
    L: int
    W: int
    query_fn: object
    edge_fn: object

    def eval(self, x: list) -> int:
        v = 0
        qf = self.query_fn
        ef = self.edge_fn
        for t in range(self.L):
            p = qf(t)
            v = ef(t, v, x[p - 1])
        assert v in (0, 1)
        return v


def bp_pad(bp: LayerObliviousBP, L_new: int, W_new: int) -> LayerObliviousBP:
    assert L_new >= bp.L and W_new >= bp.W
    if L_new == bp.L and W_new == bp.W:
        return bp
    L0, W0, q0, e0 = bp.L, bp.W, bp.query_fn, bp.edge_fn
    return LayerObliviousBP(
        L_new, W_new,
        lambda t: q0(t) if t < L0 else 1,
        lambda t, v, b: (e0(t, v, b) if v < W0 else 0) if t < L0 else v,
    )


def bp_not(bp: LayerObliviousBP) -> LayerObliviousBP:
    Lm1 = bp.L - 1
    e0 = bp.edge_fn
    return LayerObliviousBP(
        bp.L, bp.W, bp.query_fn,
        lambda t, v, b: (1 - e0(t, v, b)) if t == Lm1 else e0(t, v, b),
    )


def bp_or(bp1: LayerObliviousBP, bp2: LayerObliviousBP) -> LayerObliviousBP:
    L = max(bp1.L, bp2.L)
    W = max(bp1.W, bp2.W)
    p1 = bp_pad(bp1, L, W)
    p2 = bp_pad(bp2, L, W)
    q1, e1, q2, e2 = p1.query_fn, p1.edge_fn, p2.query_fn, p2.edge_fn
    Lm1, twoLm1 = L - 1, 2 * L - 1

    def qf(t: int) -> int:
        return q1(t) if t < L else q2(t - L)

    def ef(t: int, state: int, b: int) -> int:
        if t < Lm1:
            return e1(t, state, b) if state < W else state
        if t == Lm1:
            return (e1(Lm1, state, b) * W) if state < W else state
        if t < twoLm1:
            return W if state >= W else e2(t - L, state, b)
        return 1 if state >= W else e2(Lm1, state, b)

    return LayerObliviousBP(2 * L, 2 * W, qf, ef)


def bp_and(bp1: LayerObliviousBP, bp2: LayerObliviousBP) -> LayerObliviousBP:
    return bp_not(bp_or(bp_not(bp1), bp_not(bp2)))


def bp_exists(n_bound: int, n_pow2: int, make_child) -> LayerObliviousBP:
    """Exact existential quantifier combinator (Theorem 4.2 Case 4) with child caching."""
    children = [make_child(y) for y in range(n_bound)]
    L1, W1 = children[0].L, children[0].W
    for ch in children:
        assert ch.L == L1 and ch.W == W1
    L1m1 = L1 - 1
    last_y = n_pow2 - 1

    def qf(t: int) -> int:
        y = t // L1
        return children[y].query_fn(t - y * L1) if y < n_bound else 1

    def ef(t: int, state: int, b: int) -> int:
        y = t // L1
        tau = t - y * L1
        if y < n_bound:
            if state >= W1:
                return 1 if (y == last_y and tau == L1m1) else W1
            if tau < L1m1:
                return children[y].edge_fn(tau, state, b)
            rb = children[y].edge_fn(L1m1, state, b)
            return (rb * W1) if y < last_y else rb
        if y == last_y and tau == L1m1:
            return 1 if state >= W1 else 0
        return state

    return LayerObliviousBP(n_pow2 * L1, 2 * W1, qf, ef)


def bp_p_mac_obj(A: int, B: int, C: int, D: int, k: int, ell: int) -> LayerObliviousBP:
    """Wraps Lemma 4.1 P_mac as a LayerObliviousBP."""
    L_bit = (k + 1) * ell
    ell_1 = ceil_log2(L_bit + 1)
    M_1 = 1 << ell_1
    twoM1 = 2 * M_1
    L = M_1 * M_1
    W = 4 * M_1
    kell = k * ell
    last_t = L - 1

    def ef(t: int, v: int, _b: int) -> int:
        if t == last_t:
            return 1 if v == 0 else 0
        u = t // M_1
        if u >= L_bit:
            return v
        r = t - u * M_1
        if r > ell:
            return v
        bad = 1 if v >= twoM1 else 0
        acc = v - twoM1 if bad else v
        if r == 0:
            c_u = (C >> u) & 1 if u < ell else 0
            ab = ((A >> u) & 1) * (B & 1) if u < kell else 0
            acc += c_u + ab
        elif r < ell:
            idx = u - r
            if 0 <= idx < kell:
                acc += ((A >> idx) & 1) * ((B >> r) & 1)
        else:
            d_u = (D >> u) & 1 if u < kell else 0
            if (acc & 1) != d_u:
                bad = 1
            acc >>= 1
        return (twoM1 + acc) if bad else acc

    return LayerObliviousBP(L, W, lambda t: 1, ef)


def bp_eq_idx(n: int, y_tuple: tuple, q: int) -> LayerObliviousBP:
    """Horner base-n equality check val_n(y_tuple) == q (Theorem 4.2 Case 5, ell = floor(log2 n) + 1)."""
    k = len(y_tuple)
    ell = floor_log2(n) + 1  # strictly n < 2^ell even when n is a power of 2!
    if k == 1:
        ok = 1 if (y_tuple[0] == q) else 0
        return LayerObliviousBP(1, 2, lambda t: 1, lambda t, v, b: ok if v == 0 else 0)
    if k == 2:
        return bp_p_mac_obj(y_tuple[0], n, y_tuple[1], q, 2, ell)
    raise NotImplementedError("k<=2 used in test")


def bp_oracle_quantifier(
    n: int,
    k: int,
    z_tuple: tuple,
    c_eps: int,
    make_oracle_bp,
    L_pad: int,
    W_pad: int,
    make_psi,
) -> LayerObliviousBP:
    """Exact Theorem 4.2 Case 6 oracle quantifier [B](z; lambda y. psi(y))."""
    ell = floor_log2(n) + 1  # strictly n < 2^ell!
    n_pow2 = 1 << ell
    M_max = int_pow(n_pow2, k)

    theta_cache = {}

    def get_theta(p_1based: int) -> LayerObliviousBP:
        if p_1based not in theta_cache:
            if k == 1:
                theta_cache[p_1based] = bp_exists(
                    n, n_pow2,
                    lambda y0: bp_and(bp_eq_idx(n, (y0,), p_1based - 1), make_psi((y0,)))
                )
            else:
                assert k == 2
                theta_cache[p_1based] = bp_exists(
                    n, n_pow2,
                    lambda y0: bp_exists(
                        n, n_pow2,
                        lambda y1: bp_and(bp_eq_idx(n, (y0, y1), p_1based - 1), make_psi((y0, y1)))
                    )
                )
        return theta_cache[p_1based]

    sample_theta = get_theta(1)
    L_th, W_th = sample_theta.L, sample_theta.W
    L_thm1 = L_th - 1
    L_padm1 = L_pad - 1

    def make_eval_for_m(m_hat: int) -> LayerObliviousBP:
        L_tot = L_pad * L_th
        W_tot = W_pad * W_th
        if m_hat == 0:
            last_t = L_tot - 1
            return LayerObliviousBP(L_tot, W_tot, lambda t: 1, lambda t, s, _b: c_eps if t == last_t else s)

        obp = make_oracle_bp(m_hat)
        assert obp.L <= L_pad and obp.W <= W_pad
        step_thetas = [get_theta(obp.query_fn(tau)) for tau in range(obp.L)]
        obp_L, obp_W, obp_ef = obp.L, obp.W, obp.edge_fn

        def qf(t: int) -> int:
            tau = t // L_th
            return step_thetas[tau].query_fn(t - tau * L_th) if tau < obp_L else 1

        def ef(t: int, state: int, b: int) -> int:
            tau = t // L_th
            sig = t - tau * L_th
            u = state // W_th
            v = state - u * W_th
            if tau < obp_L:
                th = step_thetas[tau]
                if sig < L_thm1:
                    return u * W_th + th.edge_fn(sig, v, b)
                rb = th.edge_fn(L_thm1, v, b)
                ub = obp_ef(tau, u, rb) if u < obp_W else 0
                if tau < L_padm1:
                    return ub * W_th
                return 1 if ub == 1 else 0
            if tau == L_padm1 and sig == L_thm1:
                return 1 if u == 1 else 0
            return state

        return LayerObliviousBP(L_tot, W_tot, qf, ef)

    return bp_exists(
        M_max, M_max,
        lambda m_hat: bp_and(bp_eq_idx(n, z_tuple, m_hat), make_eval_for_m(m_hat))
    )


def verify_suite_3() -> None:
    print("[Suite 3] Lemma 4.1 & Theorem 4.2: P_mac, Horner EQ_IDX_k, FO-Turing oracle BP")

    # 3a. Exhaustive & boundary-carry checks for P_mac (Lemma 4.1)
    mac_checks = 0
    for k, ell in ((1, 1), (1, 2), (1, 3), (2, 2)):
        max_A = (1 << (k * ell)) - 1
        max_B = (1 << ell) - 1
        for A in (0, 1, max_A // 2, max_A):
            for B in (0, 1, max_B // 2, max_B):
                for C in (0, 1, max_B):
                    exact_val = A * B + C
                    cand_D = {exact_val & max_A, (exact_val + 1) & max_A, 0, max_A}
                    if exact_val <= max_A:
                        cand_D.add(exact_val)
                    for D in cand_D:
                        assert run_p_mac(A, B, C, D, k, ell) == (1 if exact_val == D else 0)
                        mac_checks += 1

    # 3b. Exhaustive Horner EQ_IDX_2 verification for BOTH power-of-2 n=2 and non-power-of-2 n=3
    eq_checks = 0
    for n in (2, 3):
        ell = floor_log2(n) + 1
        M_max = 1 << (2 * ell)
        for y0 in range(n):
            for y1 in range(n):
                for q in range(M_max):
                    bp_eq = bp_eq_idx(n, (y0, y1), q)
                    assert bp_eq.eval([0] * n) == (1 if (y0 * n + y1 == q) else 0)
                    eq_checks += 1

    # 3c. Full FO-Turing oracle tests (Oracle B = PARITY, c_eps = 0)
    def make_parity_bp(m: int) -> LayerObliviousBP:
        Lm = 1 << ceil_log2(m)
        return LayerObliviousBP(
            Lm, 2,
            lambda t: (t + 1) if t < m else 1,
            lambda t, v, b: (v ^ b) if t < m else v,
        )

    oracle_checks = 0
    # Case A: non-power-of-2 n=3, k=1, ALL z in {0, 1, 2}, ALL 8 inputs x in {0,1}^3
    for z0 in (0, 1, 2):
        bp_n3k1 = bp_oracle_quantifier(
            3, 1, (z0,), 0, make_parity_bp, 4, 2,
            lambda y: bp_not(LayerObliviousBP(1, 2, lambda t, i=y[0]: i + 1, lambda t, v, b: b if v == 0 else 0))
        )
        for bits in itertools.product((0, 1), repeat=3):
            x = list(bits)
            par = 0
            for idx in range(z0):
                par ^= (1 - x[idx])
            assert bp_n3k1.eval(x) == par
            oracle_checks += 1

    # Case B: power-of-2 n=2, k=1, ALL z in {0, 1}, ALL 4 inputs
    for z0 in (0, 1):
        bp_n2k1 = bp_oracle_quantifier(
            2, 1, (z0,), 0, make_parity_bp, 4, 2,
            lambda y: LayerObliviousBP(1, 2, lambda t, i=y[0]: i + 1, lambda t, v, b: b if v == 0 else 0)
        )
        for bits in itertools.product((0, 1), repeat=2):
            x = list(bits)
            par = 0
            for idx in range(z0):
                par ^= x[idx]
            assert bp_n2k1.eval(x) == par
            oracle_checks += 1

    # Case C: k=2 with Horner base-n conversion active!
    # Power-of-2 n=2 (m=0, m=3) and non-power-of-2 n=3 (m=5), testing exact eval through
    # full 2-variable oracle quantifier with L_pad=16 (covering all m_hat < 16)!
    def make_psi_xor(y_tup: tuple) -> LayerObliviousBP:
        y0, y1 = y_tup
        a = LayerObliviousBP(1, 2, lambda t, i=y0: i + 1, lambda t, v, b: b if v == 0 else 0)
        c = LayerObliviousBP(1, 2, lambda t, i=y1: i + 1, lambda t, v, b: b if v == 0 else 0)
        return bp_or(bp_and(a, bp_not(c)), bp_and(bp_not(a), c))

    for z_tup in ((0, 0), (1, 1)):
        m_true = z_tup[0] * 2 + z_tup[1]
        bp_n2k2 = bp_oracle_quantifier(2, 2, z_tup, 0, make_parity_bp, 16, 2, make_psi_xor)
        for x in ([0, 1], [1, 1]):
            par = 0
            for idx in range(m_true):
                par ^= (x[idx // 2] ^ x[idx % 2])
            assert bp_n2k2.eval(x) == par
            oracle_checks += 1

    bp_n3k2 = bp_oracle_quantifier(
        3, 2, (1, 2), 0, make_parity_bp, 16, 2,
        lambda y: LayerObliviousBP(1, 2, lambda t, i=y[0]: i + 1, lambda t, v, b: b if v == 0 else 0)
    )
    for x in ([0, 1, 0], [1, 1, 0]):
        par = 0
        for idx in range(5):
            par ^= x[idx // 3]
        assert bp_n3k2.eval(x) == par
        oracle_checks += 1

    print(f"  PASS ({mac_checks} P_mac + {eq_checks} EQ_IDX_2 + {oracle_checks} FO(B) oracle checks)")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 4.3 (Exact Sub-Cell 8-Sweep Oblivious M_comp & Padding)
# ---------------------------------------------------------------------------

def s_comp_space(N: int) -> int:
    """Guarded space bound s_comp(N) = max(1, ceil(log2(max(1, ceil(log2 N))))) for all N >= 1."""
    assert N >= 1
    l1 = ceil_log2(N)
    if l1 < 1:
        l1 = 1
    l2 = ceil_log2(l1)
    return l2 if l2 >= 1 else 1


def m_comp_closed_form_params(N: int, c1: int, m0: int) -> tuple:
    """
    Exact closed-form DLOGTIME/FO parameters (m, k_m, b_m, T_init, T_step, T_total)
    for M_comp on inputs of length N >= 1.
    """
    assert N >= 1 and c1 >= 1 and m0 >= 2
    m = s_comp_space(N)
    if m < m0:
        return (m, 0, 0, 0, 1, m + N + 3)
    k_m = ceil_log2(c1 * m)
    b_m = 1 << k_m
    t_init = 8 * c1 * c1 * m * m + 2 * m0
    t_step = 8 * b_m
    assert t_step == (1 << (k_m + 3))
    t_total = t_init + (N << (k_m + 3)) + b_m
    return (m, k_m, b_m, t_init, t_step, t_total)


def m_comp_pos_closed_form(N: int, tau: int, c1: int, m0: int) -> int:
    """Exact closed-form DLOGTIME- and FO-computable input-head clock pos(N, tau)."""
    m, k_m, _b_m, t_init, _t_step, t_total = m_comp_closed_form_params(N, c1, m0)
    assert 0 <= tau <= t_total
    if m < m0:
        if tau <= m + 1:
            return 0
        if tau <= m + N + 2:
            return tau - (m + 1)
        return N + 1
    if tau < t_init:
        return 0
    active_end = t_init + (N << (k_m + 3))
    if tau < active_end:
        return 1 + ((tau - t_init) >> (k_m + 3))
    return N + 1


def run_m_comp_exact(y: list, c1: int, m0: int) -> tuple:
    """
    Exact step-by-step single-worktape TM simulation of M_comp from Theorem 4.3
    on binary string y in {0,1}^N (N >= 1), using m = s_comp(N) physical worktape
    cells packing C = 2*c1 sub-cells per cell (10 binary tracks per sub-cell).
    Discovers b(m) solely via worktape endmarkers and unary doubling (no cheating).
    Returns (accepted, traj, stats_dict).
    """
    N = len(y)
    assert N >= 1 and c1 >= 1 and m0 >= 2
    m = s_comp_space(N)
    C = 2 * c1

    # Track indices inside each sub-cell (all initialized to 0 = blank)
    TR_START = 0
    TR_END = 1
    TR_LAST = 2
    TR_A = 3
    TR_C = 4
    TR_T = 5
    TR_CUR = 6
    TR_NEXT = 7
    TR_J = 8
    TR_POS = 9

    in_tape = [2] + y + [3]  # 0: |-, 1..N: y_1..y_N, N+1: -|
    # Physical worktape: index 0 = W_L, indices 1..m = data cells, index m+1 = W_R
    work = [None] + [[[0] * 10 for _ in range(C)] for _ in range(m)] + [None]

    in_pos = 0
    w_pos = 0  # starts on |-_w
    o = 0      # sub-cell offset in 0..C-1 stored in finite control

    phase = 'P0_RIGHT'
    cnt = 0
    first_bit = 0
    first_p1a = 1
    mark_last = 0
    mode = 'FIND_SRC'
    is_last = 0
    overflow = 0
    placed_end = 0
    eq = 1
    place_next = 0
    wrap_u = 0
    carry = 0
    wrap_j = 0
    ok = 0

    init_steps = 0
    active_steps = 0
    term_steps = 0
    step_count = 0
    traj = [in_pos]

    while phase not in ('ACC', 'REJ'):
        assert 0 <= in_pos <= N + 1
        assert 0 <= w_pos <= m + 1
        assert 0 <= o < C
        in_sym = in_tape[in_pos]

        if phase == 'P0_RIGHT':
            if w_pos == 0:
                w_pos = 1
                cnt = 1
                o = 0
            elif w_pos == m + 1:
                # Hit -|_w before m0 data cells => m < m0
                in_pos += 1
                phase = 'SMALL_CELL1'
            elif cnt < m0:
                w_pos += 1
                cnt += 1
            else:
                # Cell m0 is a data cell => m >= m0
                w_pos -= 1
                cnt -= 1
                if cnt == 1:
                    first_p1a = 1
                    phase = 'P1A_RIGHT'
                else:
                    phase = 'P0_LEFT'
        elif phase == 'P0_LEFT':
            assert 1 <= w_pos <= m
            w_pos -= 1
            cnt -= 1
            if cnt == 1:
                first_p1a = 1
                phase = 'P1A_RIGHT'
        elif phase == 'SMALL_CELL1':
            assert in_sym in (0, 1)
            first_bit = in_sym
            in_pos += 1
            phase = 'SMALL_CELL2'
        elif phase == 'SMALL_CELL2':
            if in_sym == 3:
                phase = 'ACC' if first_bit == 1 else 'REJ'
            else:
                in_pos += 1
                phase = 'SMALL_REST'
        elif phase == 'SMALL_REST':
            if in_sym == 3:
                phase = 'REJ'
            else:
                in_pos += 1
        elif phase == 'P1A_RIGHT':
            if w_pos == m + 1:
                w_pos = m
                o = C - 1
                mark_last = 1
                phase = 'P1A_LEFT'
            else:
                assert 1 <= w_pos <= m
                if first_p1a == 1:
                    sc = work[w_pos][o]
                    sc[TR_START] = 1
                    sc[TR_END] = 1
                    sc[TR_A] = 1
                    sc[TR_POS] = 1
                    first_p1a = 0
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        elif phase == 'P1A_LEFT':
            assert 1 <= w_pos <= m
            sc = work[w_pos][o]
            if mark_last == 1:
                sc[TR_LAST] = 1
                mark_last = 0
            if sc[TR_START] == 1:
                mode = 'FIND_SRC'
                is_last = 0
                overflow = 0
                phase = 'P1B_LR'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'P1B_LR':
            assert 1 <= w_pos <= m
            sc = work[w_pos][o]
            if mode == 'FIND_SRC':
                if sc[TR_A] == 1 and sc[TR_C] == 0:
                    sc[TR_C] = 1
                    is_last = sc[TR_END]
                    mode = 'FIND_DST'
            elif mode == 'FIND_DST':
                if sc[TR_A] == 0 and sc[TR_T] == 0:
                    if sc[TR_LAST] == 1:
                        overflow = 1
                        mode = 'DONE'
                    else:
                        sc[TR_T] = 1
                        mode = 'DONE'
            if sc[TR_LAST] == 1:
                placed_end = 0
                phase = 'P1B_RL'
            else:
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        elif phase == 'P1B_RL':
            assert 1 <= w_pos <= m
            sc = work[w_pos][o]
            if overflow == 1:
                sc[TR_C] = 0
                sc[TR_T] = 0
            elif is_last == 1:
                sc[TR_END] = 0
                sc[TR_C] = 0
                if sc[TR_T] == 1:
                    sc[TR_A] = 1
                    sc[TR_T] = 0
                    if placed_end == 0:
                        sc[TR_END] = 1
                        placed_end = 1
            if sc[TR_START] == 1:
                if overflow == 1:
                    init_steps = step_count + 1
                    in_pos += 1
                    eq = 1
                    phase = 'SWEEP1'
                else:
                    mode = 'FIND_SRC'
                    is_last = 0
                    overflow = 0
                    phase = 'P1B_LR'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'SWEEP1':
            # Strict zero-overshoot invariant: never touch |-_w or -|_w
            assert 1 <= w_pos <= m
            sc = work[w_pos][o]
            if in_sym == 3:
                # Reached -|: begin uniform b-step termination scan
                term_steps += 1
                ok = 1 if sc[TR_CUR] == 1 else 0
                assert sc[TR_END] == 0
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
                phase = 'TERM'
            else:
                assert in_sym in (0, 1)
                active_steps += 1
                if sc[TR_J] != sc[TR_CUR]:
                    eq = 0
                if sc[TR_END] == 1:
                    phase = 'SWEEP2'
                else:
                    if o < C - 1:
                        o += 1
                    else:
                        w_pos += 1
                        o = 0
        elif phase == 'SWEEP2':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if sc[TR_POS] == 1 and eq == 1:
                sc[TR_NEXT] = in_sym
            if sc[TR_START] == 1:
                place_next = 0
                wrap_u = 0
                phase = 'SWEEP3'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'SWEEP3':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if place_next == 1:
                sc[TR_POS] = 1
                place_next = 0
            elif sc[TR_POS] == 1:
                sc[TR_POS] = 0
                if sc[TR_END] == 0:
                    place_next = 1
                else:
                    wrap_u = 1
            if sc[TR_END] == 1:
                phase = 'SWEEP4'
            else:
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        elif phase == 'SWEEP4':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if sc[TR_START] == 1:
                if wrap_u == 1:
                    sc[TR_POS] = 1
                carry = wrap_u
                phase = 'SWEEP5'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'SWEEP5':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            s_val = sc[TR_J] + carry
            sc[TR_J] = s_val & 1
            carry = s_val >> 1
            if sc[TR_END] == 1:
                wrap_j = carry
                phase = 'SWEEP6'
            else:
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        elif phase == 'SWEEP6':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if wrap_j == 1:
                sc[TR_CUR] = sc[TR_NEXT]
                sc[TR_NEXT] = 0
            if sc[TR_START] == 1:
                phase = 'SWEEP7'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'SWEEP7':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if sc[TR_END] == 1:
                phase = 'SWEEP8'
            else:
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        elif phase == 'SWEEP8':
            assert 1 <= w_pos <= m and in_sym in (0, 1)
            active_steps += 1
            sc = work[w_pos][o]
            if sc[TR_START] == 1:
                in_pos += 1
                eq = 1
                phase = 'SWEEP1'
            else:
                if o > 0:
                    o -= 1
                else:
                    w_pos -= 1
                    o = C - 1
        elif phase == 'TERM':
            assert 1 <= w_pos <= m and in_sym == 3
            term_steps += 1
            sc = work[w_pos][o]
            if sc[TR_CUR] != 0:
                ok = 0
            if sc[TR_END] == 1:
                phase = 'ACC' if ok == 1 else 'REJ'
            else:
                if o < C - 1:
                    o += 1
                else:
                    w_pos += 1
                    o = 0
        else:
            raise AssertionError(f"Unknown phase {phase}")

        step_count += 1
        traj.append(in_pos)

    # Locate the sub-cell marked end_mark=1 (if m >= m0) to verify unary doubling found exact b(m)
    end_positions = []
    if m >= m0:
        for cell_idx in range(1, m + 1):
            for off in range(C):
                if work[cell_idx][off][TR_END] == 1:
                    end_positions.append((cell_idx - 1) * C + off)

    stats = {
        'm': m,
        'init_steps': init_steps,
        'active_steps': active_steps,
        'term_steps': term_steps,
        'total_steps': step_count,
        'end_positions': end_positions,
    }
    return (phase == 'ACC'), tuple(traj), stats


def check_m_comp_clock(y: list, c1: int, m0: int) -> tuple:
    """Runs run_m_comp_exact and checks exact T_init, T_step, T(N), and step-for-step pos(N, tau)."""
    N = len(y)
    ans, traj, stats = run_m_comp_exact(y, c1, m0)
    m, _k_m, b_m, t_init, t_step, t_total = m_comp_closed_form_params(N, c1, m0)
    assert stats['m'] == m
    assert stats['total_steps'] == t_total
    assert len(traj) == t_total + 1
    if m >= m0:
        assert stats['init_steps'] == t_init
        assert stats['active_steps'] == t_step * N
        assert stats['term_steps'] == b_m
        assert stats['end_positions'] == [b_m - 1]
    for tau in range(t_total + 1):
        assert traj[tau] == m_comp_pos_closed_form(N, tau, c1, m0)
        if tau > 0:
            assert traj[tau - 1] <= traj[tau]
    return ans, traj


def verify_suite_4() -> None:
    print("[Suite 4] Theorem 4.3: Exact sub-cell 8-sweep M_comp, bit-shift clock & DLOGTIME m(n)")

    # 4a. Boundary guard s_comp(1) = 1 and small-m branch (m < m0, including N = 1)
    assert s_comp_space(1) == 1
    assert s_comp_space(2) == 1
    assert s_comp_space(4) == 1
    assert s_comp_space(16) == 2
    assert s_comp_space(256) == 3
    assert s_comp_space(65536) == 4

    ans0, traj0 = check_m_comp_clock([0], c1=1, m0=4)
    ans1, traj1 = check_m_comp_clock([1], c1=1, m0=4)
    assert (ans0 is False) and (ans1 is True) and (traj0 == traj1)
    for y_small in ([0, 0], [1, 1], [1, 0, 1, 0], [1] * 16):
        ans_s, _ = check_m_comp_clock(y_small, c1=1, m0=4)
        assert ans_s is False

    def run_bp_family(n: int, m_target: int, L: int, c1: int, m0: int, inputs: list, malformed_count: int, seed: int) -> int:
        b = 1 << ceil_log2(c1 * m_target)
        w = 1 << b
        N = L * w * b
        assert s_comp_space(N) == m_target and m_target >= m0

        def p_var(t: int, j: int) -> int:
            return ((t + j) % n) + 1

        def delta_non_obliv(t: int, j: int, bit: int) -> int:
            return ((j + 1 + 2 * bit + t) % w) if t < L - 1 else ((j ^ bit) & 1)

        def eval_bp_direct(x: list) -> bool:
            j = 0
            for t in range(L):
                j = delta_non_obliv(t, j, x[p_var(t, j) - 1])
            return j == 1

        def fo_encode_bp(x: list) -> list:
            out = []
            for t in range(L):
                for j in range(w):
                    val = delta_non_obliv(t, j, x[p_var(t, j) - 1])
                    for u in range(b):
                        out.append((val >> u) & 1)
            return out

        ref_traj = None
        count = 0
        for x in inputs:
            y = fo_encode_bp(x)
            assert len(y) == N
            ans, traj = check_m_comp_clock(y, c1, m0)
            assert ans == eval_bp_direct(x)
            if ref_traj is None:
                ref_traj = traj
            else:
                assert traj == ref_traj
            count += 1

        for _ in range(malformed_count):
            y_bad = []
            for _i in range(N):
                seed = lcg_next(seed)
                y_bad.append(seed & 1)
            _, traj_bad = check_m_comp_clock(y_bad, c1, m0)
            assert traj_bad == ref_traj
            count += 1
        return count

    tm_checks = 0
    # 4b. Exhaustive non-layer-oblivious BP (n=4, m=2, b=2, w=4, L=2, N=16=2^(2^2)) + 16 malformed
    all_n4 = [list(bits) for bits in itertools.product((0, 1), repeat=4)]
    tm_checks += run_bp_family(4, 2, 2, c1=1, m0=2, inputs=all_n4, malformed_count=16, seed=987654321)

    # 4c. Exact BP at m=3 (n=5, b=4, w=16, L=4, N=256=2^(2^3)) + 4 malformed
    sample_n5 = [[0, 0, 0, 0, 0], [1, 0, 1, 0, 1], [0, 1, 1, 0, 1], [1, 1, 1, 1, 1]]
    tm_checks += run_bp_family(5, 3, 4, c1=1, m0=2, inputs=sample_n5, malformed_count=4, seed=135792468)

    # 4d. Exact BP with true theorem threshold m0(1)=4 (n=5, m=4, b=4, w=16, L=8, N=512) + 2 malformed
    assert 2 * 1 * 4 + ceil_log2(2 * 1 * 4) <= (1 << 4)
    tm_checks += run_bp_family(5, 4, 8, c1=1, m0=4, inputs=[[0, 1, 0, 1, 0], [1, 1, 0, 0, 1]], malformed_count=2, seed=246813579)

    # 4e. Multi-sub-cell packing checks including non-divisor case c1=3 (C=6 does NOT divide b=16!)
    # c1=2, m=3 (C=4, b=8, N=64) and c1=3, m=3 (C=6, b=16, N=32: end_mark at cell 3 offset 3)
    for c1_pack, N_pack in ((2, 64), (3, 32)):
        for pat in ([0] * N_pack, [1] * N_pack, [(i * 7 + 3) & 1 for i in range(N_pack)]):
            check_m_comp_clock(pat, c1=c1_pack, m0=2)
            tm_checks += 1

    # 4f. Genuine DLOGTIME-computable m(n) := ceil(log2(c3 * ceil(log2 n))) padding bounds
    # Explicitly test c3=3 at n=1625, 1626 (both have ceil(log2 n)=11 => same m(n)=6, no exact n^3)
    for c3_t in (1, 2, 3, 5, 7):
        for n_t in (2, 3, 16, 1024, 1025, 1625, 1626, 2048, 2049, int_pow(10, 6)):
            m_t = ceil_log2(c3_t * ceil_log2(n_t))
            two_m_t = 1 << m_t
            assert c3_t * ceil_log2(n_t) <= two_m_t < 2 * c3_t * ceil_log2(n_t)
            N_t = 1 << two_m_t
            assert int_pow(n_t, c3_t) <= N_t < int_pow(2 * n_t, 2 * c3_t)
            if m_t >= 1:
                assert s_comp_space(N_t) == m_t

    assert ceil_log2(3 * ceil_log2(1625)) == ceil_log2(3 * ceil_log2(1626)) == 6

    c1, c2 = 2, 3
    c3 = c2 + 2
    for exp10 in (6, 9, 12):
        n_big = int_pow(10, exp10)
        m_val = ceil_log2(c3 * ceil_log2(n_big))
        two_m = 1 << m_val
        k_val = ceil_log2(c1 * m_val)
        b_val = 1 << k_val
        assert int_pow(n_big, c3) <= (1 << two_m) < int_pow(2 * n_big, 2 * c3)
        assert (1 << two_m) <= int_pow(n_big, 2 * c3 + 1)
        assert s_comp_space(1 << two_m) == m_val
        wb_exp = b_val + k_val
        assert wb_exp <= two_m and (1 << wb_exp) <= n_big * n_big
        assert b_val >= c1 * ceil_log2(ceil_log2(n_big))

    print(
        f"  PASS ({tm_checks} exact step-by-step sub-cell 8-sweep TM + bit-shift clock checks"
        " + N=1 guard + DLOGTIME m(n) bounds)"
    )


# ---------------------------------------------------------------------------
# Suite 5: Theorem 5.1 (R-ary Composition AC[O(log n / log log n)] Circuit)
# ---------------------------------------------------------------------------

def eval_r_ary_ac_circuit(bp: LayerObliviousBP, x: list, R: int) -> int:
    """Exact balanced R-ary depth-(2D+3) composition circuit from Theorem 5.1."""
    assert R >= 2
    D = 0
    cap = 1
    while cap < bp.L:
        cap *= R
        D += 1
    if D == 0:
        D = 1
        cap = R
    padded = bp_pad(bp, cap, bp.W)
    W = padded.W

    tables = []
    for t in range(cap):
        bit = x[padded.query_fn(t) - 1]
        mat = [[0] * W for _ in range(W)]
        for u in range(W):
            mat[u][padded.edge_fn(t, u, bit)] = 1
        tables.append(mat)

    for _level in range(D):
        new_tables = []
        for grp in range(0, len(tables), R):
            children = tables[grp : grp + R]
            mat = [[0] * W for _ in range(W)]
            for u in range(W):
                for v in range(W):
                    val = 0
                    for mid in itertools.product(range(W), repeat=R - 1):
                        seq = (u,) + mid + (v,)
                        ok = 1
                        for i in range(R):
                            if children[i][seq[i]][seq[i + 1]] == 0:
                                ok = 0
                                break
                        if ok == 1:
                            val = 1
                            break
                    mat[u][v] = val
            new_tables.append(mat)
        tables = new_tables
    assert len(tables) == 1
    return tables[0][0][1]


def verify_suite_5() -> None:
    print("[Suite 5] Theorem 5.1: R-ary AC[O(log n / log log n)] composition circuit & bounds")
    n, W, L = 5, 4, 9
    bp = LayerObliviousBP(
        L, W,
        lambda t: (t % n) + 1,
        lambda t, u, b: ((u * 3 + t + b + 1) % W) if t < L - 1 else (1 if ((u + b) & 1) else 0),
    )
    checks = 0
    for bits in itertools.product((0, 1), repeat=n):
        x = list(bits)
        assert eval_r_ary_ac_circuit(bp, x, R=3) == bp.eval(x)
        checks += 1

    for exp10 in (4, 8, 15, 30):
        n_big = int_pow(10, exp10)
        ln = ceil_log2(n_big)
        for k in (1, 2, 3):
            b = k * ceil_log2(ln)
            if ln // b < 2:
                continue
            q = ln // b
            a = floor_log2(q)
            R = 1 << a
            assert a >= 1 and R >= 2 and R * b <= ln
            assert 4 * b * R > floor_log2(n_big)
            assert (1 << (b * (R - 1))) < 2 * n_big

    print(f"  PASS ({checks} exhaustive R-ary AC circuit checks + exact parameter bounds up to 10^30)")


# ---------------------------------------------------------------------------
# Suite 6: AST Purity Audit
# ---------------------------------------------------------------------------

def verify_suite_6() -> None:
    print("[Suite 6] AST purity audit on verify.py")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "pathlib", "sys", "dataclasses"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            violations.append(f"ast.Div at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Pow):
            violations.append(f"ast.Pow at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            violations.append(f"float/complex literal at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in {"float", "complex", "pow", "random"}:
            violations.append(f"banned identifier {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    violations.append(f"disallowed import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                violations.append(f"disallowed from-import {node.module}")
    assert not violations, f"AST purity violations: {violations}"
    print("  PASS (0 AST purity violations)")


def main() -> int:
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suite_4()
    verify_suite_5()
    verify_suite_6()
    print("ALL 6 SUITES PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
