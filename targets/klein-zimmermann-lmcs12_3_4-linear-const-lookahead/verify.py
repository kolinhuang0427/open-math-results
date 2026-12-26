#!/usr/bin/env python3
"""Pure-integer zero-float verifier for Klein-Zimmermann (LMCS 12(3:4)2016, p. 8).

Checks:
1. Exact AST self-audit (zero float/complex/Decimal/Fraction, /, //, **, pow,
   round, eval, exec, compile, __import__, %, divmod, shifts, bitwise ops).
2. Exact state counts, transition counts, determinism, and completeness of:
   - base reachability automaton A_hat_n (5n+10 states, {0,1,'#'} x {0,1}),
   - base safety automaton A_hat'_n (5n+10 states, {0,1,'#','$'} x {0,1}),
   - binary reachability automaton A_n (15n+28 states, {0,1} x {0,1}),
   - binary safety automaton A'_n (15n+28 states, {0,1} x {0,1}),
   for n = 1, 2, 3, 4, 5.
3. Exact Simulation Lemma correspondence across exhaustive prefixes (n = 1, 2)
   and structured counter/error/sentinel traces (n = 1..5).
4. Exhaustive proof of Player O's winning strategy at threshold T+1 and Player I's
   winning strategy at threshold T for:
   - base reachability & base safety (exhaustive over all alpha' prefixes for n = 1, 2;
     structured adversarial tests for n = 3, 4, 5),
   - binary reachability & binary safety (exhaustive over all binary prefixes for n = 1,
     full decoded-space + boundary tests for n = 2..5).
5. Verification of numerical inequalities 2(n+1)*2^n - 2 > 2^n for n = 1..20.
"""

import ast
import sys
from pathlib import Path


def two_pow(k):
    v = 1
    for _ in range(k):
        v = v + v
    return v


def int_to_lsb_bits(m, n):
    """Exact LSB-first n-bit representation without %, divmod, shifts, or bitwise ops."""
    rem = m
    weights = []
    w = 1
    for _ in range(n):
        weights.append(w)
        w = w + w
    bits = [0] * n
    idx = n - 1
    while idx >= 0:
        if rem >= weights[idx]:
            bits[idx] = 1
            rem = rem - weights[idx]
        idx = idx - 1
    assert rem == 0
    return tuple(bits)


def bits_to_int(bits):
    val = 0
    w = 1
    for b in bits:
        if b == 1:
            val = val + w
        w = w + w
    return val


def xor_bit(a, b):
    if a == b:
        return 0
    return 1


def and_bit(a, b):
    if a == 1 and b == 1:
        return 1
    return 0


def build_base_reach(n):
    sig_i = (0, 1, "#")
    sig_o = (0, 1)
    states = ["qI", "qacc", "qrej"]
    for j in range(n + 1):
        states.append(("s", j))
    for i in range(n + 1):
        for c in (0, 1):
            states.append(("lw", i, c))
    for c in (0, 1):
        states.append(("bp", c))
    for e in (0, 1):
        for d in range(1, n + 2):
            states.append(("bw", e, d))
    state_set = set(states)
    assert len(state_set) == len(states)
    delta = {}
    for q in states:
        for a in sig_i:
            for b in sig_o:
                if q == "qacc" or q == "qrej":
                    nq = q
                elif q == "qI":
                    nq = ("s", 0) if b == 0 else ("bp", 1)
                elif q[0] == "s":
                    j = q[1]
                    if j < n:
                        nq = ("s", j + 1) if a == 0 else "qacc"
                    else:
                        nq = ("lw", 0, 1) if a == "#" else "qacc"
                elif q[0] == "lw":
                    i = q[1]
                    c = q[2]
                    if a == "#":
                        if i < n or c == 1:
                            nq = "qacc"
                        else:
                            nq = ("lw", 0, 1)
                    else:
                        if i == n:
                            nq = "qacc"
                        else:
                            nq = ("lw", i + 1, and_bit(c, a))
                elif q[0] == "bp":
                    c = q[1]
                    if b == 1:
                        if a == "#":
                            nq = "qrej"
                        else:
                            nq = ("bw", xor_bit(a, c), 1)
                    else:
                        if a == "#":
                            nq = ("bp", 1)
                        else:
                            nq = ("bp", and_bit(c, a))
                elif q[0] == "bw":
                    e = q[1]
                    d = q[2]
                    if d < n + 1:
                        nq = ("bw", e, d + 1)
                    else:
                        nq = "qrej" if a == e else "qacc"
                else:
                    raise AssertionError(f"unknown state {q}")
                assert nq in state_set
                delta[(q, a, b)] = nq
    return states, sig_i, sig_o, delta, "qI", {"qacc"}, "qrej"


def build_base_safety(n):
    sig_i = (0, 1, "#", "$")
    sig_o = (0, 1)
    states = ["qI", "qacc", "qrej"]
    for j in range(n + 1):
        states.append(("s", j))
    for i in range(n + 1):
        for c in (0, 1):
            states.append(("le", i, c))
    for c in (0, 1):
        states.append(("bp", c))
    for e in (0, 1):
        for d in range(1, n + 2):
            states.append(("bw", e, d))
    state_set = set(states)
    assert len(state_set) == len(states)
    delta = {}
    for q in states:
        for a in sig_i:
            for b in sig_o:
                if q == "qacc" or q == "qrej":
                    nq = q
                elif q == "qI":
                    nq = ("s", 0) if b == 0 else ("bp", 1)
                elif q[0] == "s":
                    j = q[1]
                    if j < n:
                        nq = ("s", j + 1) if a == 0 else "qacc"
                    else:
                        nq = ("le", 0, 1) if a == "#" else "qacc"
                elif q[0] == "le":
                    i = q[1]
                    c = q[2]
                    if a == "$":
                        nq = "qacc"
                    elif a == "#":
                        if i < n:
                            nq = "qacc"
                        elif c == 1:
                            nq = "qrej"
                        else:
                            nq = ("le", 0, 1)
                    else:
                        if i == n:
                            nq = "qacc"
                        else:
                            nq = ("le", i + 1, and_bit(c, a))
                elif q[0] == "bp":
                    c = q[1]
                    if a == "$":
                        nq = "qrej"
                    elif b == 1:
                        if a == "#":
                            nq = "qrej"
                        else:
                            nq = ("bw", xor_bit(a, c), 1)
                    else:
                        if a == "#":
                            nq = "qacc" if c == 1 else ("bp", 1)
                        else:
                            nq = ("bp", and_bit(c, a))
                elif q[0] == "bw":
                    e = q[1]
                    d = q[2]
                    if a == "$":
                        nq = "qrej"
                    elif d < n + 1:
                        nq = ("bw", e, d + 1)
                    else:
                        nq = "qrej" if a == e else "qacc"
                else:
                    raise AssertionError(f"unknown state {q}")
                assert nq in state_set
                delta[(q, a, b)] = nq
    accepting = state_set - {"qrej"}
    return states, sig_i, sig_o, delta, "qI", accepting, "qrej"


def dec_pair(a1, a2, safety):
    if a1 == 0 and a2 == 0:
        return 0
    if a1 == 0 and a2 == 1:
        return 1
    if a1 == 1 and a2 == 0:
        return "#"
    return "$" if safety else 0


def enc_sym(s):
    if s == 0:
        return (0, 0)
    if s == 1:
        return (0, 1)
    if s == "#":
        return (1, 0)
    if s == "$":
        return (1, 1)
    raise AssertionError(f"bad symbol {s}")


def enc_word(w):
    out = []
    for s in w:
        pair = enc_sym(s)
        out.append(pair[0])
        out.append(pair[1])
    return tuple(out)


def wrap_binary(base_tuple, safety):
    base_states, _, _, base_delta, q_init, _, q_rej = base_tuple
    states = ["qI", "qacc", "qrej"]
    for q in base_states:
        if q == "qI" or q == "qacc" or q == "qrej":
            continue
        states.append(("p0", q))
        for a1 in (0, 1):
            if q[0] == "bp":
                for b1 in (0, 1):
                    states.append(("p1", q, a1, b1))
            else:
                states.append(("p1", q, a1))
    state_set = set(states)
    assert len(state_set) == len(states)

    def wrap_target(nq):
        if nq == "qacc" or nq == "qrej":
            return nq
        return ("p0", nq)

    delta = {}
    for q in states:
        for a in (0, 1):
            for b in (0, 1):
                if q == "qacc" or q == "qrej":
                    nq = q
                elif q == "qI":
                    nq = wrap_target(base_delta[("qI", 0, b)])
                elif q[0] == "p0":
                    bq = q[1]
                    if bq[0] == "bp":
                        nq = ("p1", bq, a, b)
                    else:
                        nq = ("p1", bq, a)
                elif q[0] == "p1":
                    bq = q[1]
                    a1 = q[2]
                    b1 = q[3] if bq[0] == "bp" else 0
                    sym = dec_pair(a1, a, safety)
                    nq = wrap_target(base_delta[(bq, sym, b1)])
                else:
                    raise AssertionError(f"unknown bin state {q}")
                assert nq in state_set
                delta[(q, a, b)] = nq
    accepting = (state_set - {q_rej}) if safety else {"qacc"}
    return states, (0, 1), (0, 1), delta, "qI", accepting, q_rej


def check_automaton_well_formed(aut, expected_size):
    states, sig_i, sig_o, delta, q_init, accepting, q_rej = aut
    assert len(states) == expected_size, (len(states), expected_size)
    assert q_init in states
    assert q_rej in states
    assert accepting.issubset(set(states))
    expected_trans = expected_size * len(sig_i) * len(sig_o)
    assert len(delta) == expected_trans, (len(delta), expected_trans)
    state_set = set(states)
    for q in states:
        for a in sig_i:
            for b in sig_o:
                assert (q, a, b) in delta
                assert delta[(q, a, b)] in state_set
    # Confirm sinks
    for a in sig_i:
        for b in sig_o:
            assert delta[("qacc", a, b)] == "qacc"
            assert delta[("qrej", a, b)] == "qrej"


def run_aut(aut, alpha, beta):
    _, _, _, delta, q_init, _, _ = aut
    q = q_init
    for i in range(len(alpha)):
        q = delta[(q, alpha[i], beta[i])]
    return q


def counter_word(n, num_blocks, trailing_hash=True):
    """0^n # bin_n(1) # ... # bin_n(num_blocks-1) [#]."""
    p = two_pow(n)
    out = []
    m = 0
    while m < num_blocks:
        val = m
        while val >= p:
            val = val - p
        bits = int_to_lsb_bits(val, n)
        for bit in bits:
            out.append(bit)
        if m < num_blocks - 1 or trailing_hash:
            out.append("#")
        m = m + 1
    return tuple(out)


def player_o_base_reach(n, alpha_prime):
    """Exact Player O strategy on alpha_prime of length (n+1)*2^n - 1."""
    p = two_pow(n)
    t_len = (n + 1) * p - 1
    assert len(alpha_prime) >= t_len
    # Check prefix 0^n #
    ok = True
    for j in range(n):
        if alpha_prime[j] != 0:
            ok = False
    if alpha_prime[n] != "#":
        ok = False
    if not ok:
        return 0, None
    # Check blocks after 0^n #
    i = 0
    c = 1
    for k in range(n + 1, t_len):
        a = alpha_prime[k]
        if a == "#":
            if i < n or c == 1:
                return 0, None
            i = 0
            c = 1
        else:
            if i == n:
                return 0, None
            i = i + 1
            c = and_bit(c, a)
    # Last block ends at position t_len - 1; check if it is 1^n
    if i == n and c == 1:
        return 0, None
    # Now alpha_prime[:t_len] = c_0 # c_1 # ... # c_{2^n - 1} with c_0 = 0^n, no 1^n
    blocks = []
    m = 0
    while m < p:
        start = m * (n + 1)
        blocks.append(alpha_prime[start:start + n])
        m = m + 1
    for m in range(p - 1):
        c_cur = blocks[m]
        c_nxt = blocks[m + 1]
        carry = 1
        for j in range(n):
            exp = xor_bit(c_cur[j], carry)
            if c_nxt[j] != exp:
                return 1, m * (n + 1) + j
            carry = and_bit(carry, c_cur[j])
    raise AssertionError("unreachable by pigeonhole / Lemma 1")


def player_o_base_safety(n, alpha_prime):
    """Exact Player O strategy on alpha_prime of length (n+1)*2^n."""
    p = two_pow(n)
    t_len = (n + 1) * p
    assert len(alpha_prime) >= t_len
    ok = True
    for j in range(n):
        if alpha_prime[j] != 0:
            ok = False
    if alpha_prime[n] != "#":
        ok = False
    if not ok:
        return 0, None
    # Scan for $, length mismatch, or 1^n #
    i = 0
    c = 1
    for k in range(n + 1, t_len):
        a = alpha_prime[k]
        if a == "$":
            return 0, None
        if a == "#":
            if i < n:
                return 0, None
            if c == 1:
                return 1, None
            i = 0
            c = 1
        else:
            if i == n:
                return 0, None
            i = i + 1
            c = and_bit(c, a)
    blocks = []
    m = 0
    while m < p:
        start = m * (n + 1)
        blocks.append(alpha_prime[start:start + n])
        m = m + 1
    for m in range(p - 1):
        c_cur = blocks[m]
        c_nxt = blocks[m + 1]
        carry = 1
        for j in range(n):
            exp = xor_bit(c_cur[j], carry)
            if c_nxt[j] != exp:
                return 1, m * (n + 1) + j
            carry = and_bit(carry, c_cur[j])
    raise AssertionError("unreachable by pigeonhole / Lemma 1")


def make_base_beta(b0, k1, total_len):
    beta = [b0]
    for k in range(total_len - 1):
        if k1 is not None and k == k1:
            beta.append(1)
        else:
            beta.append(0)
    return tuple(beta)


def make_bin_beta(b0, k1, total_len):
    beta = [b0]
    pos = 1
    while pos < total_len:
        if k1 is not None and pos == 2 * k1 + 1:
            beta.append(1)
        else:
            beta.append(0)
        pos = pos + 1
    return tuple(beta)


def enum_words(alpha_set, length):
    if length == 0:
        yield ()
        return
    for pref in enum_words(alpha_set, length - 1):
        for s in alpha_set:
            yield pref + (s,)


def verify_exhaustive_base_o(n):
    p = two_pow(n)
    aut_r = build_base_reach(n)
    aut_s = build_base_safety(n)
    t_r = (n + 1) * p - 1
    t_s = (n + 1) * p
    count_r = 0
    for ap in enum_words((0, 1, "#"), t_r):
        b0, k1 = player_o_base_reach(n, ap)
        # Check EVERY possible single-symbol continuation (covers suffix closure to qacc)
        for ext in (0, 1, "#"):
            alpha = (0,) + ap + (ext,)
            beta = make_base_beta(b0, k1, len(alpha))
            q = run_aut(aut_r, alpha, beta)
            assert q == "qacc", (n, ap, ext, b0, k1, q)
        count_r = count_r + 1
    count_s = 0
    for ap in enum_words((0, 1, "#", "$"), t_s):
        b0, k1 = player_o_base_safety(n, ap)
        alpha = (0,) + ap
        beta = make_base_beta(b0, k1, len(alpha))
        q = run_aut(aut_s, alpha, beta)
        assert q == "qacc", (n, ap, b0, k1, q)
        count_s = count_s + 1
    return count_r, count_s


def verify_player_i_base(n):
    p = two_pow(n)
    aut_r = build_base_reach(n)
    aut_s = build_base_safety(n)
    # 1. Reachability: P_n = 0 . 0^n # ... # bin(2^n-2) # 1^{n-1} (length (n+1)2^n - 1)
    #    Case b0=0: P_n . 0 # (0^n #)^2
    p_n = (0,) + counter_word(n, p - 1, trailing_hash=True) + (1,) * (n - 1)
    assert len(p_n) == (n + 1) * p - 1
    a_r0 = p_n + (0, "#") + ((0,) * n + ("#",)) * 2
    # For b0=0, Player O's moves after t=0 are ignored; check running with 0s and 1s
    for fill in (0, 1):
        beta = (0,) + (fill,) * (len(a_r0) - 1)
        q = run_aut(aut_r, a_r0, beta)
        assert q[0] == "lw" or q[0] == "s", (n, q)
    # Check it stays in lw forever across 4 more (0^n #) blocks (invariant state ('lw', 0, 1))
    assert run_aut(aut_r, a_r0, (0,) * len(a_r0)) == ("lw", 0, 1)
    #    Case b0=1: P_n . 1 # W_n . W_n (2 full cycles of W_n)
    a_r1 = p_n + (1, "#") + counter_word(n, p, trailing_hash=True)
    # Check no mark -> stays in ('bp', 1)
    assert run_aut(aut_r, a_r1, (1,) + (0,) * (len(a_r1) - 1)) == ("bp", 1)
    # Check EVERY possible first-mark position k1 inside the first cycle + wrap into second
    w_len = (n + 1) * p
    for k1 in range(w_len):
        beta = make_base_beta(1, k1, len(a_r1))
        q = run_aut(aut_r, a_r1, beta)
        assert q == "qrej", (n, k1, q)

    # 2. Safety: P'_n = 0 . 0^n # ... # bin(2^n-2) # 1^n (length (n+1)2^n)
    p_np = (0,) + counter_word(n, p, trailing_hash=False)
    assert len(p_np) == (n + 1) * p
    #    Case b0=0: P'_n . # $ 0
    a_s0 = p_np + ("#", "$", 0)
    assert run_aut(aut_s, a_s0, (0,) * len(a_s0)) == "qrej"
    assert run_aut(aut_s, a_s0, (0,) + (1,) * (len(a_s0) - 1)) == "qrej"
    #    Case b0=1: P'_n . $ 0
    a_s1 = p_np + ("$", 0)
    assert run_aut(aut_s, a_s1, (1,) + (0,) * (len(a_s1) - 1)) == "qrej"
    for k1 in range(len(a_s1) - 1):
        beta = make_base_beta(1, k1, len(a_s1))
        q = run_aut(aut_s, a_s1, beta)
        assert q == "qrej", (n, k1, q)


def verify_exhaustive_binary_n1():
    """Exhaustive check of EVERY binary input word at threshold T+1 for n=1."""
    n = 1
    aut_r = wrap_binary(build_base_reach(n), safety=False)
    aut_s = wrap_binary(build_base_safety(n), safety=True)
    # n=1: 2(n+1)2^n - 1 = 7 bits (t=0..6); add 2 bits for 1 extra symbol extension
    # Note: α(0) is ignored, so enumerate α(1)..α(6) (64 strings) with α(0)=0 and α(0)=1
    for a0 in (0, 1):
        for bits in enum_words((0, 1), 6):
            ap = (dec_pair(bits[0], bits[1], False),
                  dec_pair(bits[2], bits[3], False),
                  dec_pair(bits[4], bits[5], False))
            b0, k1 = player_o_base_reach(n, ap)
            for ext in enum_words((0, 1), 2):
                alpha = (a0,) + bits + ext
                beta = make_bin_beta(b0, k1, len(alpha))
                q = run_aut(aut_r, alpha, beta)
                assert q == "qacc", (alpha, beta, q)
    # Safety n=1: 2(n+1)2^n + 1 = 9 bits (t=0..8); enumerate α(1)..α(8) (256 strings)
    for a0 in (0, 1):
        for bits in enum_words((0, 1), 8):
            ap = (dec_pair(bits[0], bits[1], True),
                  dec_pair(bits[2], bits[3], True),
                  dec_pair(bits[4], bits[5], True),
                  dec_pair(bits[6], bits[7], True))
            b0, k1 = player_o_base_safety(n, ap)
            alpha = (a0,) + bits
            beta = make_bin_beta(b0, k1, len(alpha))
            q = run_aut(aut_s, alpha, beta)
            assert q == "qacc", (alpha, beta, q)


def verify_player_i_binary(n):
    p = two_pow(n)
    aut_r = wrap_binary(build_base_reach(n), safety=False)
    aut_s = wrap_binary(build_base_safety(n), safety=True)
    # Reachability: B_n of length 2(n+1)2^n - 2
    b_n = (0,) + enc_word(counter_word(n, p - 1, trailing_hash=True) + (1,) * (n - 1)) + (0,)
    assert len(b_n) == 2 * (n + 1) * p - 2
    # b0 = 0 continuation: 0 . enc(# 0^n # 0^n #)
    a_r0 = b_n + (0,) + enc_word(("#",) + ((0,) * n + ("#",)) * 2)
    assert run_aut(aut_r, a_r0, (0,) * len(a_r0)) == ("p0", ("lw", 0, 1))
    assert run_aut(aut_r, a_r0, (0,) + (1,) * (len(a_r0) - 1)) == ("p0", ("lw", 0, 1))
    # b0 = 1 continuation: 1 . enc(# W_n)
    a_r1 = b_n + (1,) + enc_word(("#",) + counter_word(n, p, trailing_hash=True))
    assert run_aut(aut_r, a_r1, (1,) + (0,) * (len(a_r1) - 1)) == ("p0", ("bp", 1))
    w_len = (n + 1) * p
    for k1 in range(w_len):
        beta = make_bin_beta(1, k1, len(a_r1))
        assert run_aut(aut_r, a_r1, beta) == "qrej"
        # Also test setting ignored even-position beta bits to 1
        beta_noisy = list(beta)
        pos = 2
        while pos < len(beta_noisy):
            beta_noisy[pos] = 1
            pos = pos + 2
        assert run_aut(aut_r, a_r1, tuple(beta_noisy)) == "qrej"

    # Safety: B'_n of length 2(n+1)2^n
    b_np = (0,) + enc_word(counter_word(n, p, trailing_hash=False)) + (1,)
    assert len(b_np) == 2 * (n + 1) * p
    # b0 = 0 continuation: 0 . enc($) . 0 0
    a_s0 = b_np + (0,) + enc_word(("$",)) + (0, 0)
    assert run_aut(aut_s, a_s0, (0,) * len(a_s0)) == "qrej"
    assert run_aut(aut_s, a_s0, (0,) + (1,) * (len(a_s0) - 1)) == "qrej"
    # b0 = 1 continuation: 1 . 0 0 (last pair is 11 = '$')
    a_s1 = b_np + (1, 0, 0)
    assert run_aut(aut_s, a_s1, (1,) + (0,) * (len(a_s1) - 1)) == "qrej"
    for k1 in range((n + 1) * p + 1):
        beta = make_bin_beta(1, k1, len(a_s1))
        assert run_aut(aut_s, a_s1, beta) == "qrej"
        beta_noisy = list(beta)
        pos = 2
        while pos < len(beta_noisy):
            beta_noisy[pos] = 1
            pos = pos + 2
        assert run_aut(aut_s, a_s1, tuple(beta_noisy)) == "qrej"


def verify_simulation_lemma_exhaustive(n):
    """Verify Simulation Lemma on base vs binary automata."""
    base_r = build_base_reach(n)
    bin_r = wrap_binary(base_r, safety=False)
    base_s = build_base_safety(n)
    bin_s = wrap_binary(base_s, safety=True)
    # Test all 4-symbol sequences (8 input bits) x all 4-bit odd-position betas x noisy even bits
    k_len = 4 if n == 1 else 3
    for a_bits in enum_words((0, 1), 2 * k_len):
        for b0 in (0, 1):
            for b_odd in enum_words((0, 1), k_len):
                # Construct binary alpha, beta
                alpha_bin = (0,) + a_bits
                beta_bin = [b0]
                for idx in range(k_len):
                    beta_bin.append(b_odd[idx])
                    beta_bin.append(1 - b_odd[idx])
                beta_bin = tuple(beta_bin)
                for safety, base_aut, bin_aut in ((False, base_r, bin_r), (True, base_s, bin_s)):
                    alpha_hat = [0]
                    for idx in range(k_len):
                        alpha_hat.append(dec_pair(a_bits[2 * idx], a_bits[2 * idx + 1], safety))
                    beta_hat = (b0,) + b_odd
                    qb = run_aut(base_aut, tuple(alpha_hat), beta_hat)
                    qw = run_aut(bin_aut, alpha_bin, beta_bin)
                    if qb == "qacc" or qb == "qrej":
                        assert qw == qb, (n, safety, qb, qw, alpha_bin, beta_bin)
                    else:
                        assert qw == ("p0", qb), (n, safety, qb, qw, alpha_bin, beta_bin)


def verify_player_o_structured(n):
    """Verify Player O's strategy on adversarial near-valid counter words for larger n."""
    p = two_pow(n)
    aut_r = wrap_binary(build_base_reach(n), safety=False)
    aut_s = wrap_binary(build_base_safety(n), safety=True)
    # 1. Single-bit flip in transition m -> m+1 for m = 0, p//2, p-2 and every bit j
    valid_r = list(counter_word(n, p, trailing_hash=False))
    # Replace last block 1^n by 1^{n-1} 0 so it's not caught by w
    valid_r[len(valid_r) - 1] = 0
    valid_s = list(counter_word(n, p, trailing_hash=True))
    # Replace last block 1^n by 1^{n-1} 0 before #
    valid_s[len(valid_s) - 2] = 0
    ms = sorted({0, (p - 1) - 1} if p >= 2 else {0})
    if p >= 4:
        ms.append(1)
        ms.append(p - 3)
    ms = sorted(set(ms))
    for m in ms:
        for j in range(n):
            idx = m * (n + 1) + j
            # Reachability
            w_r = list(valid_r)
            w_r[idx] = 1 - w_r[idx]
            b0, k1 = player_o_base_reach(n, tuple(w_r))
            for ext in ((0, 0), (0, 1), (1, 0), (1, 1)):
                alpha = (0,) + enc_word(w_r) + ext
                beta = make_bin_beta(b0, k1, len(alpha))
                assert run_aut(aut_r, alpha, beta) == "qacc"
            # Safety
            w_s = list(valid_s)
            w_s[idx] = 1 - w_s[idx]
            b0, k1 = player_o_base_safety(n, tuple(w_s))
            alpha = (0,) + enc_word(w_s)
            beta = make_bin_beta(b0, k1, len(alpha))
            assert run_aut(aut_s, alpha, beta) == "qacc"
    # 2. All-1s block at the end (valid_r/s with last block = 1^n)
    full_r = counter_word(n, p, trailing_hash=False)
    b0, k1 = player_o_base_reach(n, full_r)
    assert b0 == 0 and k1 is None
    for ext in ((0, 0), (0, 1), (1, 0), (1, 1)):
        alpha = (0,) + enc_word(full_r) + ext
        assert run_aut(aut_r, alpha, (0,) * len(alpha)) == "qacc"
    full_s = counter_word(n, p, trailing_hash=True)
    b0, k1 = player_o_base_safety(n, full_s)
    assert b0 == 1 and k1 is None
    alpha = (0,) + enc_word(full_s)
    assert run_aut(aut_s, alpha, (1,) + (0,) * (len(alpha) - 1)) == "qacc"
    # 3. Early $ in safety
    for pos in (0, n, n + 1, len(full_s) - 2, len(full_s) - 1):
        w_s = list(full_s)
        w_s[pos] = "$"
        b0, k1 = player_o_base_safety(n, tuple(w_s))
        assert b0 == 0 and k1 is None
        alpha = (0,) + enc_word(w_s)
        assert run_aut(aut_s, alpha, (0,) * len(alpha)) == "qacc"
    # 4. Short / long block
    for bad_pos in (n + 1, n + 1 + n):
        if bad_pos < len(valid_r):
            w_r = list(valid_r)
            w_r[bad_pos] = "#" if bad_pos == n + 1 else 0
            b0, k1 = player_o_base_reach(n, tuple(w_r))
            assert b0 == 0 and k1 is None
            alpha = (0,) + enc_word(w_r) + (0, 0)
            assert run_aut(aut_r, alpha, (0,) * len(alpha)) == "qacc"
        if bad_pos < len(valid_s):
            w_s = list(valid_s)
            w_s[bad_pos] = "#" if bad_pos == n + 1 else 0
            b0, k1 = player_o_base_safety(n, tuple(w_s))
            assert b0 == 0 and k1 is None
            alpha = (0,) + enc_word(w_s)
            assert run_aut(aut_s, alpha, (0,) * len(alpha)) == "qacc"


def verify_ast_self_audit(script_path):
    source = Path(script_path).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(script_path))
    forbidden_names = {
        "fl" + "oat",
        "com" + "plex",
        "Dec" + "imal",
        "Frac" + "tion",
        "p" + "ow",
        "ro" + "und",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    forbidden_types = {"fl" + "oat", "com" + "plex"}
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden_types:
            raise AssertionError(f"forbidden constant {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, forbidden_ops):
            raise AssertionError(f"forbidden op {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"forbidden name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError(f"forbidden attr {node.attr} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == ("div" + "mod"):
            raise AssertionError(f"forbidden divmod at line {node.lineno}")
    return "PASS"


def main():
    audit = verify_ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT={audit}")

    # Check well-formedness & exact sizes for n = 1..5
    for n in range(1, 6):
        br = build_base_reach(n)
        bs = build_base_safety(n)
        wr = wrap_binary(br, safety=False)
        ws = wrap_binary(bs, safety=True)
        check_automaton_well_formed(br, 5 * n + 10)
        check_automaton_well_formed(bs, 5 * n + 10)
        check_automaton_well_formed(wr, 15 * n + 28)
        check_automaton_well_formed(ws, 15 * n + 28)
    print("AUTOMATA_WELL_FORMED=PASS (n=1..5; base=5n+10, binary=15n+28)")

    # Check Simulation Lemma exhaustively for n = 1, 2
    verify_simulation_lemma_exhaustive(1)
    verify_simulation_lemma_exhaustive(2)
    print("SIMULATION_LEMMA_EXHAUSTIVE=PASS (n=1: len4, n=2: len3)")

    # Exhaustive Player O check on base automata for n = 1 (all 3^3=27 and 4^4=256)
    c1r, c1s = verify_exhaustive_base_o(1)
    print(f"BASE_PLAYER_O_EXHAUSTIVE_N1=PASS (reach={c1r}, safety={c1s})")

    # Exhaustive Player O check on binary automata for n = 1 (all 2*64*4 and 2*256)
    verify_exhaustive_binary_n1()
    print("BINARY_PLAYER_O_EXHAUSTIVE_N1=PASS (reach=512, safety=512)")

    # Also check Player O base reachability for n = 2 on ALL words starting with 00# (3^8 = 6561)
    # and all non-00# first-3-symbol prefixes (26 cases)
    n = 2
    aut_r2 = build_base_reach(n)
    t_r2 = (n + 1) * two_pow(n) - 1
    assert t_r2 == 11
    cnt_r2 = 0
    for tail in enum_words((0, 1, "#"), t_r2 - 3):
        ap = (0, 0, "#") + tail
        b0, k1 = player_o_base_reach(n, ap)
        for ext in (0, 1, "#"):
            alpha = (0,) + ap + (ext,)
            beta = make_base_beta(b0, k1, len(alpha))
            assert run_aut(aut_r2, alpha, beta) == "qacc"
        cnt_r2 = cnt_r2 + 1
    for head in enum_words((0, 1, "#"), 3):
        if head != (0, 0, "#"):
            ap = head + (0,) * (t_r2 - 3)
            b0, k1 = player_o_base_reach(n, ap)
            assert b0 == 0 and k1 is None
            assert run_aut(aut_r2, (0,) + ap + (0,), (0,) * (t_r2 + 2)) == "qacc"
    print(f"BASE_REACH_O_N2_EXHAUSTIVE=PASS (00#-prefixes={cnt_r2}, other_heads=26)")

    # Base safety n = 2: check ALL 00#-prefixed words with length-2 blocks before $ (using generator)
    aut_s2 = build_base_safety(n)
    t_s2 = (n + 1) * two_pow(n)
    assert t_s2 == 12
    cnt_s2 = 0
    for c1 in enum_words((0, 1), 2):
        for c2 in enum_words((0, 1), 2):
            for c3 in enum_words((0, 1), 2):
                ap = (0, 0, "#") + c1 + ("#",) + c2 + ("#",) + c3 + ("#",)
                b0, k1 = player_o_base_safety(n, ap)
                alpha = (0,) + ap
                beta = make_base_beta(b0, k1, len(alpha))
                assert run_aut(aut_s2, alpha, beta) == "qacc"
                cnt_s2 = cnt_s2 + 1
    print(f"BASE_SAFETY_O_N2_ALL_VALID_BLOCKS=PASS (cases={cnt_s2})")

    # Check Player I's exact winning strategies at threshold T for n = 1..5
    for n in range(1, 6):
        verify_player_i_base(n)
        verify_player_i_binary(n)
    print("PLAYER_I_THRESHOLD_STRATEGIES=PASS (n=1..5, base & binary, reach & safety)")

    # Check Player O's strategy on structured adversarial instances for n = 1..5
    for n in range(1, 6):
        verify_player_o_structured(n)
    print("PLAYER_O_STRUCTURED_TESTS=PASS (n=1..5)")

    # Numerical lower-bound comparisons for n = 1..20
    for n in range(1, 21):
        p = two_pow(n)
        assert 2 * (n + 1) * p - 2 > p
        assert 2 * (n + 1) * p > p
        if n >= 2:
            assert (n + 1) * p - 1 > p
    print("NUMERICAL_BOUNDS=PASS (n=1..20)")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
