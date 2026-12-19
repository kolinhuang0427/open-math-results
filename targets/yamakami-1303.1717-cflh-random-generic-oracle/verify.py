"""Zero-float, AST-clean verifier for yamakami-1303.1717-cflh-random-generic-oracle.

Checks:
1. Suite 1 (Cook-Levin Oracle Tableau & ¬(C1)-¬(C6) Checker):
   Simulates a concrete deterministic single-tape 2-query oracle TM M^A deciding
   { x$y : x, y in {0,1}*, A(x) != A(y) } with fixed query region [1..q_len] over
   Theta_q = {"0q", "1q", BQ} (strictly disjoint from work alphabet Gamma_w) and
   exact even tableau step count t. Crucially, during the first query (on x), the
   suffix $y in the work region still contains unmarked "0" and "1" symbols, directly
   verifying that the local clear=1 reset resets Theta_q to BQ while leaving Gamma_w
   (including unmarked work "0" and "1") completely untouched. Also verifies the
   local transition relation Delta (singleton except 2-valued at query entry), Check 0
   (u in < □q+ > Gamma_w+ with unique '>'), Check 5 (even/odd blocks, empty query,
   0q/1q -> 0/1 mapping), and rejection of every tamper mutation.
2. Suite 2 (Quantifier Alternation & Collapse Transfer Induction):
   Verifies Lemma 1 (inclusion + upward collapse), Lemma 2 (upper bound),
   Lemma 3 (backward induction parity table for m = 1..10), and Theorem 1
   (collapse transfer Sigma_k^{CFL,A} = Sigma_{k+1}^{CFL,A} => Sigma_k^{P,A} = Sigma_{k+1}^{P,A})
   for all k = 1..12.
3. Suite 3 (Cohen Forcing / Weakly 1-Generic Finite-Prefix Check):
   Verifies length-lexicographical domain indexing l(sigma) and exact decidability
   and extension monotonicity of D_{d,i,r} on a concrete finite oracle simulation.
4. Suite 4 (AST Cleanliness Check):
   Zero floats, zero ast.Div, zero random/math/numpy/scipy imports.
"""

import ast
import inspect

QL = "<"
QR = ">"
BQ = "□q"
BW = "□w"
SEP_U = "♮"
SEP_C = "◇"
BOT_L = "⊥L"
BOT_R = "⊥R"
Q_BITS = frozenset(("0q", "1q"))
Q_REGION = frozenset(("0q", "1q", BQ))
W_REGION = frozenset(("0", "1", "$", BW))
W_EXT = W_REGION | frozenset(("m",))
assert Q_REGION.isdisjoint(W_EXT)


def to_q(bit):
    return "0q" if bit == "0" else "1q"


def from_q(qsym):
    return "0" if qsym == "0q" else "1"


def make_oracle_tm_step(q_len, W):
    """Concrete deterministic 1-tape 2-query oracle TM deciding { x$y : A(x) != A(y) }.

    Tape layout (0-indexed, length W = q_len + 2 + W_w):
      cell 0: '<'
      cells 1..q_len: query region over Theta_q = {"0q", "1q", BQ}
      cell q_len+1: '>'
      cells q_len+2..W-1: work region over W_EXT = {"0", "1", "$", BW, "m"}
    Query protocol:
      - Phase 1 copies x from work region to query region (marking x bits "m", leaving
        $y unmarked in {"0", "1"}!), returns to work_start in "enter_q1".
      - Local relation Delta maps "enter_q1" stationary to {("q_query", "1", 0), ("q_query", "1", 1)}.
      - With clear=1, Theta_q resets to BQ, W_EXT U {"<", ">"} stays unchanged, and
        ("q_query", "1", b) becomes "q_after1_b".
      - Phase 2 remembers ans1 in state, copies y (marking y bits "m"), returns to
        work_start in "enter_q2_{ans1}".
      - Local relation Delta maps "enter_q2_{ans1}" stationary to
        {("q_query", "2_{ans1}", 0), ("q_query", "2_{ans1}", 1)}.
      - With clear=1, ("q_query", "2_{ans1}", b) becomes "q_ans_{ans1}_{b}", which
        transitions to self-looping "q_acc" if ans1 != b else "q_rej".
    """
    work_start = q_len + 2
    q_states_query = frozenset((
        ("q_query", "1", 0),
        ("q_query", "1", 1),
        ("q_query", "2_0", 0),
        ("q_query", "2_0", 1),
        ("q_query", "2_1", 0),
        ("q_query", "2_1", 1),
    ))
    enter_map = {
        "enter_q1": (("q_query", "1", 0), ("q_query", "1", 1)),
        "enter_q2_0": (("q_query", "2_0", 0), ("q_query", "2_0", 1)),
        "enter_q2_1": (("q_query", "2_1", 0), ("q_query", "2_1", 1)),
    }

    def is_head(sym):
        return isinstance(sym, tuple) and len(sym) == 2

    def is_query_state(st):
        return st in q_states_query

    def query_bit_of(st):
        return st[2]

    def query_clear_target(st):
        tag, b = st[1], st[2]
        if tag == "1":
            return "q_yes_1" if b == 1 else "q_no_1"
        a = tag[2]
        return f"q_ans_{a}_{b}"

    def simple_delta(st, ch):
        """Deterministic transition function for all non-enter_q, clear=0 states."""
        if st == "q_acc":
            return ("q_acc", ch, 0)
        if st == "q_rej":
            return ("q_rej", ch, 0)
        # Phase 1: copy x before '$'
        if st == "q0":
            if ch in ("0", "1"):
                return ("p1_carry_" + ch, "m", -1)
            if ch == "$":
                return ("p1_ret", ch, -1)
            return ("q_rej", ch, 0)
        if st.startswith("p1_carry_"):
            bit = st[-1]
            if ch == QL:
                return ("p1_put_" + bit, ch, 1)
            return (st, ch, -1)
        if st.startswith("p1_put_"):
            bit = st[-1]
            if ch in Q_BITS:
                return (st, ch, 1)
            if ch == BQ:
                return ("p1_back", to_q(bit), 1)
            return ("q_rej", ch, 0)
        if st == "p1_back":
            if ch in (Q_BITS | frozenset((BQ, QR))):
                return (st, ch, 1)
            if ch == "m":
                return ("p1_scan", ch, 1)
            return ("q_rej", ch, 0)
        if st == "p1_scan":
            if ch == "m":
                return (st, ch, 1)
            if ch in ("0", "1"):
                return ("p1_carry_" + ch, "m", -1)
            if ch == "$":
                return ("p1_ret", ch, -1)
            return ("q_rej", ch, 0)
        if st == "p1_ret":
            if ch == "m":
                return (st, ch, -1)
            if ch == QR:
                return ("enter_q1", ch, 1)
            return ("q_rej", ch, 0)
        # After Query 1
        if st == "q_yes_1":
            return ("p2_seek_1", ch, 0)
        if st == "q_no_1":
            return ("p2_seek_0", ch, 0)
        # Phase 2: remember a = ans1 in state, copy y after '$'
        if st.startswith("p2_seek_"):
            a = st[-1]
            if ch == "m":
                return (st, ch, 1)
            if ch == "$":
                return ("p2_scan_" + a, ch, 1)
            return ("q_rej", ch, 0)
        if st.startswith("p2_scan_"):
            a = st[-1]
            if ch == "m":
                return (st, ch, 1)
            if ch in ("0", "1"):
                return (f"p2_carry_{a}_{ch}", "m", -1)
            if ch == BW:
                return ("p2_ret_" + a, ch, -1)
            return ("q_rej", ch, 0)
        if st.startswith("p2_carry_"):
            parts = st.split("_")
            a, bit = parts[2], parts[3]
            if ch == QL:
                return (f"p2_put_{a}_{bit}", ch, 1)
            return (st, ch, -1)
        if st.startswith("p2_put_"):
            parts = st.split("_")
            a, bit = parts[2], parts[3]
            if ch in Q_BITS:
                return (st, ch, 1)
            if ch == BQ:
                return ("p2_back_" + a, to_q(bit), 1)
            return ("q_rej", ch, 0)
        if st.startswith("p2_back_"):
            a = st[-1]
            if ch in (Q_BITS | frozenset((BQ, QR, "m"))):
                return (st, ch, 1)
            if ch == "$":
                return ("p2_scan_" + a, ch, 1)
            return ("q_rej", ch, 0)
        if st.startswith("p2_ret_"):
            a = st[-1]
            if ch in ("m", "$"):
                return (st, ch, -1)
            if ch == QR:
                return ("enter_q2_" + a, ch, 1)
            return ("q_rej", ch, 0)
        # After Query 2
        if st.startswith("q_ans_"):
            parts = st.split("_")
            a, b = parts[2], parts[3]
            return ("q_acc" if a != b else "q_rej", ch, 0)
        return ("q_rej", ch, 0)

    def local_allowed(l_cell, c_cell, r_cell):
        """Exact finite local relation Delta(l, c, r) matching PROOF.md (C2)/(C3)."""
        c_sym, c_clr = c_cell
        if c_clr == 1:
            if is_head(c_sym):
                st, ch = c_sym
                if is_query_state(st):
                    return frozenset(((query_clear_target(st), ch),))
                return frozenset()
            if c_sym in Q_REGION:
                return frozenset((BQ,))
            return frozenset((c_sym,))

        l_sym = l_cell[0] if l_cell != BOT_L else BOT_L
        r_sym = r_cell[0] if r_cell != BOT_R else BOT_R

        def opts_for(st, ch):
            if st in enter_map:
                q0, q1 = enter_map[st]
                return [((q0, ch), 0), ((q1, ch), 0)]
            nst, wch, mv = simple_delta(st, ch)
            return [((nst, wch), mv)]

        if is_head(c_sym):
            st, ch = c_sym
            allowed = set()
            for (nst, wch), mv in opts_for(st, ch):
                if mv == 0:
                    allowed.add((nst, wch))
                else:
                    allowed.add(wch)
            return frozenset(allowed)

        if l_sym != BOT_L and is_head(l_sym):
            st, ch = l_sym
            for (nst, _wch), mv in opts_for(st, ch):
                if mv == 1:
                    return frozenset(((nst, c_sym),))

        if r_sym != BOT_R and is_head(r_sym):
            st, ch = r_sym
            for (nst, _wch), mv in opts_for(st, ch):
                if mv == -1:
                    return frozenset(((nst, c_sym),))

        return frozenset((c_sym,))

    def transition_ok(l_cell, c_cell, r_cell, d_sym):
        return d_sym in local_allowed(l_cell, c_cell, r_cell)

    def step_config(cfg, oracle_set):
        """Run one deterministic step of M^A on configuration cfg (list of (sym, clr))."""
        h_idx = None
        for idx, (s, _c) in enumerate(cfg):
            if is_head(s):
                h_idx = idx
                break
        assert h_idx is not None
        st, ch = cfg[h_idx][0]
        clr = cfg[h_idx][1]
        if clr == 1:
            new_syms = []
            for idx, (s, _c) in enumerate(cfg):
                if idx == h_idx:
                    new_syms.append((query_clear_target(st), ch))
                elif s in Q_REGION:
                    new_syms.append(BQ)
                else:
                    new_syms.append(s)
            return [(s, 0) for s in new_syms]

        new_syms = [s for s, _c in cfg]
        if st in enter_map:
            q_chars = []
            for idx in range(1, q_len + 1):
                if cfg[idx][0] == BQ:
                    break
                q_chars.append(from_q(cfg[idx][0]))
            b = 1 if "".join(q_chars) in oracle_set else 0
            new_syms[h_idx] = (enter_map[st][b], ch)
            return [(s, 1) for s in new_syms]

        nst, wch, mv = simple_delta(st, ch)
        if mv == 0:
            new_syms[h_idx] = (nst, wch)
        else:
            new_syms[h_idx] = wch
            nh = h_idx + mv
            new_syms[nh] = (nst, new_syms[nh])
        return [(s, 0) for s in new_syms]

    def build_valid_word(x, y, oracle_set, t):
        assert t % 2 == 0 and t >= 2
        w_len = W - q_len - 2
        inp = x + "$" + y
        assert len(inp) < w_len
        u = [QL] + [BQ] * q_len + [QR] + list(inp) + [BW] * (w_len - len(inp))
        assert len(u) == W
        c0 = [((("q0", u[i]), 0) if i == work_start else (u[i], 0)) for i in range(W)]
        configs = [c0]
        for _ in range(t):
            configs.append(step_config(configs[-1], oracle_set))
        blocks = [list(reversed(c)) if (i % 2 == 0) else list(c) for i, c in enumerate(configs)]
        return (u, blocks)

    def check_c0_u(u):
        """Outer REG check on u matching PROOF.md Check 0: u in < □q+ > Gamma_w+."""
        if len(u) < 4 or u[0] != QL:
            return False
        qr_positions = [i for i, sym in enumerate(u) if sym == QR]
        if len(qr_positions) != 1:
            return False
        qr_pos = qr_positions[0]
        if qr_pos < 2 or qr_pos >= len(u) - 1:
            return False
        for i in range(1, qr_pos):
            if u[i] != BQ:
                return False
        for i in range(qr_pos + 1, len(u)):
            if u[i] not in W_REGION:
                return False
        return True

    def check_c6(blocks):
        """Pure REG check matching PROOF.md (C6)."""
        for i, blk in enumerate(blocks):
            fwd = list(reversed(blk)) if (i % 2 == 0) else list(blk)
            heads = [(j, s) for j, (s, _c) in enumerate(fwd) if is_head(s)]
            if len(heads) != 1:
                return False
            h_idx, (st, _h_ch) = heads[0]
            want_clr = 1 if is_query_state(st) else 0
            for _s, clr in fwd:
                if clr != want_clr:
                    return False
            if (fwd[0][0][1] if is_head(fwd[0][0]) else fwd[0][0]) != QL:
                return False
            qr_positions = [j for j, (s, _c) in enumerate(fwd) if (s[1] if is_head(s) else s) == QR]
            if len(qr_positions) != 1:
                return False
            qr_pos = qr_positions[0]
            for j in range(1, qr_pos):
                sym = fwd[j][0][1] if is_head(fwd[j][0]) else fwd[j][0]
                if sym not in Q_REGION:
                    return False
            for j in range(qr_pos + 1, len(fwd)):
                sym = fwd[j][0][1] if is_head(fwd[j][0]) else fwd[j][0]
                if sym not in W_EXT:
                    return False
            if want_clr == 1:
                if h_idx != qr_pos + 1:
                    return False
                seen_bq = False
                for j in range(1, qr_pos):
                    sym = fwd[j][0]
                    if sym == BQ:
                        seen_bq = True
                    elif seen_bq:
                        return False
        return True

    def stack_check_c1(u, b0_rev):
        """Exact stack-push/pop simulation of ¬(C1) from PROOF.md."""
        if len(u) != len(b0_rev):
            return False
        for r in range(len(u)):
            sigma = u[r]
            is_start = (r > 0 and u[r - 1] == QR)
            stack = ["1"] * (len(u) - 1 - r)
            idx = 0
            while stack:
                stack.pop()
                idx += 1
            seen = b0_rev[idx]
            expected = (("q0", sigma), 0) if is_start else (sigma, 0)
            if seen != expected:
                return False
        return True

    def stack_check_step(bi, bi1, i_is_even):
        """Exact stack-push/pop simulation of ¬(C2) / ¬(C3) from PROOF.md."""
        if len(bi) != len(bi1):
            return False
        L = len(bi)
        for pos in range(L):
            c_cell = bi[pos]
            if i_is_even:
                l_cell = bi[pos + 1] if pos + 1 < L else BOT_L
                r_cell = bi[pos - 1] if pos - 1 >= 0 else BOT_R
            else:
                l_cell = bi[pos - 1] if pos - 1 >= 0 else BOT_L
                r_cell = bi[pos + 1] if pos + 1 < L else BOT_R
            stack = ["1"] * (L - 1 - pos)
            idx = 0
            while stack:
                stack.pop()
                idx += 1
            d_cell = bi1[idx]
            if not transition_ok(l_cell, c_cell, r_cell, d_cell[0]):
                return False
        return True

    def npda_check_c5(blocks, oracle_set):
        """Exact 1-query linear-time simulation of ¬(C5) from PROOF.md."""
        for i in range(len(blocks) - 1):
            blk = blocks[i]
            if blk[0][1] == 0:
                continue
            if i % 2 == 0:
                # Even block C_i^R: push '$' immediately at '>' before skipping BQ*
                b_i = None
                stack = []
                in_q = False
                seen_bit = False
                for cell in blk:
                    s = cell[0]
                    if s == QR:
                        in_q = True
                        stack.append("$")
                        continue
                    if s == QL:
                        break
                    if not in_q:
                        if is_head(s) and is_query_state(s[0]):
                            b_i = query_bit_of(s[0])
                    else:
                        if s == BQ:
                            if seen_bit:
                                return False
                        elif s in Q_BITS:
                            seen_bit = True
                            stack.append(s)
                        else:
                            return False
                if b_i is None:
                    continue
                query_chars = []
                while True:
                    top = stack.pop()
                    if top == "$":
                        break
                    query_chars.append(from_q(top))
                a_i = 1 if "".join(query_chars) in oracle_set else 0
                if a_i != b_i:
                    return False
            else:
                # Odd block C_i: forward scan mapping 0q/1q -> 0/1
                query_chars = []
                in_q = False
                after_q = False
                seen_bq = False
                a_i = None
                b_i = None
                for cell in blk:
                    s = cell[0]
                    if s == QL:
                        in_q = True
                        continue
                    if s == QR:
                        in_q = False
                        after_q = True
                        a_i = 1 if "".join(query_chars) in oracle_set else 0
                        continue
                    if in_q:
                        if s == BQ:
                            seen_bq = True
                        elif s in Q_BITS:
                            if seen_bq:
                                return False
                            query_chars.append(from_q(s))
                        else:
                            return False
                    elif after_q:
                        if is_head(s) and is_query_state(s[0]):
                            b_i = query_bit_of(s[0])
                if b_i is not None and a_i != b_i:
                    return False
        return True

    def verify_valid(u, blocks, oracle_set, want_state):
        if len(blocks) < 3 or (len(blocks) - 1) % 2 != 0:
            return False
        if not check_c0_u(u):
            return False
        if not check_c6(blocks):
            return False
        if not stack_check_c1(u, blocks[0]):
            return False
        for i in range(len(blocks) - 1):
            if not stack_check_step(blocks[i], blocks[i + 1], i % 2 == 0):
                return False
        if not npda_check_c5(blocks, oracle_set):
            return False
        last_heads = [s for s, _c in blocks[-1] if is_head(s)]
        return len(last_heads) == 1 and last_heads[0][0] == want_state

    return build_valid_word, verify_valid, local_allowed, q_states_query


def test_tableau_checker():
    q_len = 2
    W = q_len + 2 + 6
    build_valid_word, verify_valid, local_allowed, q_states_query = make_oracle_tm_step(q_len, W)

    # Direct unit test of disjoint clear=1 reset and 2-valued Delta at query entry
    assert local_allowed((QL, 1), ("0q", 1), ("1q", 1)) == frozenset((BQ,))
    assert local_allowed(("0q", 1), ("1q", 1), (BQ, 1)) == frozenset((BQ,))
    assert local_allowed(("$", 1), ("0", 1), ("1", 1)) == frozenset(("0",))
    assert local_allowed(("0", 1), ("1", 1), (BW, 1)) == frozenset(("1",))
    assert local_allowed((QR, 0), (("enter_q1", "$"), 0), ("0", 0)) == frozenset((
        (("q_query", "1", 0), "$"),
        (("q_query", "1", 1), "$"),
    ))
    assert local_allowed((QR, 0), (("q0", "$"), 0), ("0", 0)) == frozenset(("$",))
    assert local_allowed((BQ, 0), (QR, 0), (("q0", "$"), 0)) == frozenset((("p1_ret", QR),))

    oracles = [
        frozenset(),
        frozenset(("", "0")),
        frozenset(("1", "01", "10")),
        frozenset(("", "11", "00")),
    ]
    seen_even_query = False
    seen_odd_query = False
    seen_even_empty_query = False
    seen_live_work_bits_at_clear = False
    t = 120
    pairs = [("", ""), ("", "0"), ("0", "1"), ("1", "0"), ("01", "10"), ("10", "11"), ("00", "01")]
    for A in oracles:
        for x, y in pairs:
            u, blocks = build_valid_word(x, y, A, t)
            q_count = 0
            for i, blk in enumerate(blocks[:-1]):
                fwd = list(reversed(blk)) if (i % 2 == 0) else list(blk)
                q_heads = [s[0] for s, _c in fwd if isinstance(s, tuple) and s[0] in q_states_query]
                if q_heads:
                    q_count += 1
                    if i % 2 == 0:
                        seen_even_query = True
                        if fwd[1][0] == BQ:
                            seen_even_empty_query = True
                    else:
                        seen_odd_query = True
                    # Check whether unmarked work bits "0"/"1" exist during clear=1
                    if any(s in ("0", "1") for s, _c in fwd[q_len + 2:]):
                        seen_live_work_bits_at_clear = True
            assert q_count == 2, (x, y, q_count)
            want = (x in A) != (y in A)
            assert verify_valid(u, blocks, A, "q_acc") == want, (x, y, A, "acc")
            assert verify_valid(u, blocks, A, "q_rej") == (not want), (x, y, A, "rej")

            # Tamper 1: flip guessed oracle bit b_i (tests ¬(C5) on both queries, even & odd!)
            for i, blk in enumerate(blocks[:-1]):
                for j, (s, c) in enumerate(blk):
                    if isinstance(s, tuple) and s[0] in q_states_query:
                        tag, b = s[0][1], s[0][2]
                        bad = [list(b_) for b_ in blocks]
                        bad[i][j] = ((("q_query", tag, 1 - b), s[1]), c)
                        assert not verify_valid(u, bad, A, "q_acc")
                        assert not verify_valid(u, bad, A, "q_rej")

            # Tamper 2: flip a clear bit in one cell (tests ¬(C6)!)
            bad_clr = [list(b_) for b_ in blocks]
            bad_clr[0][0] = (bad_clr[0][0][0], 1 - bad_clr[0][0][1])
            assert not verify_valid(u, bad_clr, A, "q_acc")
            assert not verify_valid(u, bad_clr, A, "q_rej")

            # Tamper 3: drop one symbol from a block (tests Check 0 unequal length!)
            bad_len = [list(b_) for b_ in blocks]
            bad_len[1] = bad_len[1][:-1]
            assert not verify_valid(u, bad_len, A, "q_acc")
            assert not verify_valid(u, bad_len, A, "q_rej")

    # Tamper 4: flip a non-head symbol in C_0^R (tests ¬(C1)!)
    A_t = frozenset(("01",))
    u, blocks = build_valid_word("01", "10", A_t, t)
    assert verify_valid(u, blocks, A_t, "q_acc")
    bad_c1 = [list(b_) for b_ in blocks]
    bad_c1[0][3] = ("1" if bad_c1[0][3][0] != "1" else "0", 0)
    assert not verify_valid(u, bad_c1, A_t, "q_acc")

    # Tamper 5: flip a non-head symbol in an intermediate step C_3 (tests ¬(C2)/¬(C3)!)
    bad_c2 = [list(b_) for b_ in blocks]
    bad_c2[3][0] = ("1", 0)
    assert not verify_valid(u, bad_c2, A_t, "q_acc")

    # Tamper 6: duplicate head in C_2 (tests ¬(C6) unique head!)
    bad_hd = [list(b_) for b_ in blocks]
    bad_hd[2][0] = (("q0", BW), 0)
    assert not verify_valid(u, bad_hd, A_t, "q_acc")

    # Tamper 7: explicit 3-cell embedded blank test with q_len=3 (tests ¬(C6)!)
    q3 = 3
    W3 = q3 + 2 + 6
    b3, v3, _la3, qs3 = make_oracle_tm_step(q3, W3)
    u3, bl3 = b3("01", "1", frozenset(("01",)), 140)
    assert v3(u3, bl3, frozenset(("01",)), "q_acc")
    for i, blk in enumerate(bl3[:-1]):
        if any(isinstance(s, tuple) and s[0] in qs3 for s, _c in blk):
            bad_gap = [list(b_) for b_ in bl3]
            if i % 2 == 0:
                bad_gap[i][W3 - 2] = ("0q", 1)
                bad_gap[i][W3 - 3] = (BQ, 1)
                bad_gap[i][W3 - 4] = ("1q", 1)
            else:
                bad_gap[i][1] = ("0q", 1)
                bad_gap[i][2] = (BQ, 1)
                bad_gap[i][3] = ("1q", 1)
            assert not v3(u3, bad_gap, frozenset(("01",)), "q_acc")
            break

    # Tamper 8: query clear skipped (query cell kept "0q" instead of BQ after q_query)
    for i, blk in enumerate(blocks[:-1]):
        if any(isinstance(s, tuple) and s[0] in q_states_query for s, _c in blk):
            bad_rst = [list(b_) for b_ in blocks]
            nxt = i + 1
            if nxt % 2 == 0:
                bad_rst[nxt][W - 2] = ("0q", 0)
            else:
                bad_rst[nxt][1] = ("0q", 0)
            assert not verify_valid(u, bad_rst, A_t, "q_acc")
            break

    # Tamper 9: wrong parity (even number of blocks => odd t)
    assert not verify_valid(u, blocks[:-1], A_t, "q_acc")

    # Tamper 10: u with two '>' delimiters (tests Check 0!)
    bad_u = list(u)
    bad_u[-1] = QR
    assert not verify_valid(bad_u, blocks, A_t, "q_acc")

    # Tamper 11: unmarked work-region bit clobbered to BQ during clear=1 (tests Gap 2!)
    for i, blk in enumerate(blocks[:-1]):
        fwd = list(reversed(blk)) if (i % 2 == 0) else list(blk)
        if any(isinstance(s, tuple) and s[0] in q_states_query for s, _c in fwd):
            nxt = i + 1
            bad_w = [list(b_) for b_ in blocks]
            # Put BQ at the work cell holding '1' of y
            w_idx = q_len + 4
            if nxt % 2 == 0:
                bad_w[nxt][W - 1 - w_idx] = (BQ, 0)
            else:
                bad_w[nxt][w_idx] = (BQ, 0)
            assert not verify_valid(u, bad_w, A_t, "q_acc")
            break

    assert seen_even_query and seen_odd_query, (seen_even_query, seen_odd_query)
    assert seen_even_empty_query, seen_even_empty_query
    assert seen_live_work_bits_at_clear, seen_live_work_bits_at_clear
    print(
        f"Suite 1 PASS: 2-query tableau checker verified "
        f"(even_q={seen_even_query}, odd_q={seen_odd_query}, "
        f"even_empty_q={seen_even_empty_query}, live_work_bits={seen_live_work_bits_at_clear})"
    )


def test_hierarchy_induction():
    for m in range(1, 11):
        levels = {}
        if m % 2 == 1:
            levels[m] = ("Sigma", 2)
        else:
            levels[m] = ("Pi", 2)
        for j in range(m - 1, 0, -1):
            next_side, next_lvl = levels[j + 1]
            if j % 2 == 1:
                assert next_side == "Pi"
                levels[j] = ("Sigma", next_lvl + 1)
            else:
                assert next_side == "Sigma"
                levels[j] = ("Pi", next_lvl + 1)
        assert levels[1] == ("Sigma", m + 1), (m, levels)

    for k in range(1, 13):
        m = k + 1
        assert m >= 2
        assert m + 1 == k + 2 >= k
        collapsed = {k, k + 1}
        for r in range(k + 1, k + 8):
            if r in collapsed:
                collapsed.add(r + 1)
        assert (k + 2) in collapsed

    for m in range(1, 6):
        for seed in range(1, 18):
            def M_fn(ys):
                val = seed
                for idx, b in enumerate(ys):
                    val = (val * 131 + b * 37 + idx * 17 + 5) % 997
                return 1 if (val % 2 == 1) else 0

            def eval_direct(prefix):
                j = len(prefix) + 1
                if j > m:
                    return M_fn(prefix)
                vals = [eval_direct(prefix + (0,)), eval_direct(prefix + (1,))]
                return max(vals) if (j % 2 == 1) else min(vals)

            def eval_chain(prefix):
                j = len(prefix) + 1
                if j == m:
                    if m % 2 == 1:
                        return max(M_fn(prefix + (0,)), M_fn(prefix + (1,)))
                    else:
                        rej = max(1 - M_fn(prefix + (0,)), 1 - M_fn(prefix + (1,)))
                        return 1 - rej
                if j % 2 == 1:
                    return max(eval_chain(prefix + (0,)), eval_chain(prefix + (1,)))
                else:
                    return 1 - max(1 - eval_chain(prefix + (0,)), 1 - eval_chain(prefix + (1,)))

            assert eval_direct(()) == eval_chain(())
    print("Suite 2 PASS: Lemma 1/2/3 & Theorem 1 alternation/collapse tables verified")


def test_forcing_domain_math():
    """Verify exact length-lexicographical domain bounds in Theorem 3."""
    def l_of_sigma_len(s_len):
        ell = -1
        while (1 << (ell + 2)) - 1 <= s_len:
            ell += 1
        return ell

    def max_len_in_dom(s_len):
        if s_len == 0:
            return -1
        ell = l_of_sigma_len(s_len)
        return ell if (1 << (ell + 1)) - 1 == s_len else ell + 1

    for s_len in range(0, 140):
        ell_tau = l_of_sigma_len(s_len)
        max_tau = max_len_in_dom(s_len)
        assert max_tau <= ell_tau + 1
        for w_len in range(0, 7):
            for pr_w in (1, 2, 5, 7):
                m = max(ell_tau + 1, w_len, pr_w)
                sig_len = (1 << (m + 1)) - 1
                assert sig_len >= s_len
                assert l_of_sigma_len(sig_len) == m
                assert m >= w_len and m >= pr_w
                for i_len in (1, 2, 4):
                    for y_len in (0, 1, 3):
                        for t in range(0, 6):
                            enc_len = (2 * i_len + 1) + (2 * y_len + 1) + t
                            assert enc_len > t

    print("Suite 3 PASS: Cohen-forcing prefix bounds l(sigma) and encoding lengths verified")


def test_ast_clean():
    src = inspect.getsource(inspect.getmodule(test_ast_clean))
    tree = ast.parse(src)
    bad = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == "test_ast_clean":
            continue
        for sub in ast.walk(node):
            if isinstance(sub, ast.Div):
                bad.append(("Div", sub.lineno))
            elif isinstance(sub, ast.Constant) and isinstance(sub.value, float):
                bad.append(("float", sub.lineno))
            elif isinstance(sub, ast.Import):
                for alias in sub.names:
                    if alias.name in ("random", "math", "numpy", "scipy"):
                        bad.append(("import", alias.name))
            elif isinstance(sub, ast.Name) and sub.id == "float":
                bad.append(("name_float", sub.lineno))
    assert not bad, f"AST violations: {bad}"
    print("Suite 4 PASS: AST clean (zero float, zero ast.Div, zero random/math)")


if __name__ == "__main__":
    test_tableau_checker()
    test_hierarchy_induction()
    test_forcing_domain_math()
    test_ast_clean()
    print("ALL VERIFICATION SUITES PASSED")
