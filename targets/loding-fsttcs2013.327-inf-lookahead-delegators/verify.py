"""Zero-float, zero-division verifier for loding-fsttcs2013.327-inf-lookahead-delegators.

Constructs the exact deterministic 1-counter automata D_even, D_odd, D_odd^c and
the realtime total ambiguity-<=2 nondeterministic 1-counter automaton A_M for
concrete 2-counter Minsky machines (both halting and non-halting, including
H=0, H=1, H=2, and multi-step inc/decjz=0/decjz>0 runs), and checks:
  1. D_even accepts iff syntax is valid, c_0 = q_0 1, and every even step is valid.
  2. D_odd  accepts iff syntax is valid, c_0 = q_0 1, and every odd step is valid.
  3. D_even & D_odd agree with exact VALC(M) on all valid and corrupted encodings.
  4. D_odd^c accepts the exact complement of L(D_odd).
  5. A_M is total, all-reachable, deterministic everywhere except (q_init, diamond)
     with counter update 0, and has the exact delegator equivalence:
     - non-halting M: 0-delegator (hence k-delegator for all k) accepts all of L(A_M);
     - halting M: both choices p1 and p2 at lookahead diamond a^k fail on explicit
       witnesses (diamond a^k $ d v and diamond a^k $ c, resp.) for k = 0, 1, 2, 5.
"""

from collections import deque

DIAMOND = "DIAMOND"
A_SYM = "A"
DOLLAR = "DOLLAR"
C_SYM = "C"
D_SYM = "D"
ONE = "1"
HASH = "#"
Z = "Z"
P = "P"


def run_minsky(machine, max_steps):
    states, q0, qhalt, delta = machine
    q, c1, c2 = q0, 0, 0
    hist = [(q, c1, c2)]
    for _ in range(max_steps):
        if q == qhalt:
            return True, hist
        op = delta[q]
        if op[0] == "inc":
            _, idx, qn = op
            if idx == 1:
                c1 += 1
            else:
                c2 += 1
            q = qn
        else:
            _, idx, qz, qp = op
            val = c1 if idx == 1 else c2
            if val == 0:
                q = qz
            else:
                if idx == 1:
                    c1 -= 1
                else:
                    c2 -= 1
                q = qp
        hist.append((q, c1, c2))
    return (q == qhalt), hist


def enc_config(q, c1, c2):
    n = (2 ** c1) * (3 ** c2)
    return (q,) + (ONE,) * n


def enc_run(hist):
    out = ()
    for cfg in hist:
        out = out + enc_config(*cfg) + (HASH,)
    return out


def build_d1ca(machine, check_even, gamma, tag):
    """Build exact total realtime D1CA for L_even (check_even=True) or L_odd (False)."""
    states, q0, qhalt, delta = machine
    dead = (tag, "DEAD")
    acc = (tag, "ACC")
    start = (tag, "START")
    init_1 = (tag, "INIT_1")
    init_hash = (tag, "INIT_HASH")
    push_q = (tag, "PUSH_Q")
    halt_w1 = (tag, "HALT_W1")
    halt_wh = (tag, "HALT_WH")

    def m_of(idx):
        return 2 if idx == 1 else 3

    trans = {}

    def set_tr(st, sym, flag, nxt, upd):
        assert upd in (-1, 0, 1)
        assert not (flag == Z and upd == -1)
        key = (st, sym, flag)
        assert key not in trans
        trans[key] = (nxt, upd)

    def ensure_all_states():
        # BFS collecting all states referenced from start
        seen = set()
        queue = deque([start])
        seen.add(start)
        while queue:
            st = queue.popleft()
            kind = st[1]
            for sym in gamma:
                for flag in (Z, P):
                    nxt, upd = dead, 0
                    if kind == "START":
                        if sym == q0:
                            nxt, upd = init_1, 0
                    elif kind == "INIT_1":
                        if sym == ONE:
                            nxt, upd = init_hash, 0
                    elif kind == "INIT_HASH":
                        if sym == HASH:
                            if q0 == qhalt:
                                nxt, upd = acc, 0
                            elif not check_even:
                                nxt, upd = push_q, 0
                            else:
                                op = delta[q0]
                                if op[0] == "inc":
                                    _, idx, qn = op
                                    nxt, upd = (tag, "CHK_Q", qn, 0, m_of(idx)), 1
                                else:
                                    _, idx, qz, _ = op
                                    nxt, upd = (tag, "CHK_Q", qz, 1, m_of(idx)), 0
                    elif kind == "PUSH_Q":
                        if sym == qhalt:
                            nxt, upd = halt_w1, 0
                        elif sym in delta:
                            op = delta[sym]
                            if op[0] == "inc":
                                _, idx, qn = op
                                nxt, upd = (tag, "PUSH_INC", idx, qn, 0), 0
                            else:
                                _, idx, qz, qp = op
                                nxt, upd = (tag, "PUSH_DEC", idx, qz, qp, 0, 0), 0
                    elif kind == "HALT_W1":
                        if sym == ONE:
                            nxt, upd = halt_wh, 0
                    elif kind == "HALT_WH":
                        if sym == ONE:
                            nxt, upd = halt_wh, 0
                        elif sym == HASH:
                            nxt, upd = acc, 0
                    elif kind == "PUSH_INC":
                        _, _, idx, qn, has1 = st
                        if sym == ONE:
                            nxt, upd = (tag, "PUSH_INC", idx, qn, 1), 1
                        elif sym == HASH and has1 == 1:
                            nxt, upd = (tag, "CHK_Q", qn, 0, m_of(idx)), 0
                    elif kind == "PUSH_DEC":
                        _, _, idx, qz, qp, rem, has1 = st
                        m = m_of(idx)
                        if sym == ONE:
                            rem2 = (rem + 1) % m
                            if rem2 == 0:
                                nxt, upd = (tag, "PUSH_DEC", idx, qz, qp, 0, 1), 1
                            else:
                                nxt, upd = (tag, "PUSH_DEC", idx, qz, qp, rem2, 1), 0
                        elif sym == HASH and has1 == 1:
                            if rem == 0:
                                nxt, upd = (tag, "CHK_Q", qp, 0, 1), 0
                            else:
                                nxt, upd = (tag, "CHK_Q", qz, rem, m), 0
                    elif kind == "CHK_Q":
                        _, _, qexp, skip, step = st
                        if sym == qexp:
                            nxt, upd = (tag, "CHK", qexp, skip, 0, step, 0), 0
                    elif kind == "CHK":
                        _, _, qexp, skip, phase, step, has1 = st
                        if sym == ONE:
                            if skip > 0:
                                nxt, upd = (tag, "CHK", qexp, skip - 1, 0, step, 1), 0
                            elif phase + 1 < step:
                                nxt, upd = (tag, "CHK", qexp, 0, phase + 1, step, 1), 0
                            else:
                                if flag == P:
                                    nxt, upd = (tag, "CHK", qexp, 0, 0, step, 1), -1
                                else:
                                    nxt, upd = dead, 0
                        elif sym == HASH:
                            if has1 == 1 and skip == 0 and phase == 0 and flag == Z:
                                if qexp == qhalt:
                                    nxt, upd = acc, 0
                                else:
                                    nxt, upd = push_q, 0
                    elif kind == "ACC":
                        nxt, upd = dead, 0
                    elif kind == "DEAD":
                        nxt, upd = dead, 0
                    set_tr(st, sym, flag, nxt, upd)
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
        return seen

    all_states = ensure_all_states()
    accept_states = frozenset([acc])
    return all_states, start, accept_states, trans


def build_a_m(machine):
    states, q0, qhalt, delta = machine
    sigma = tuple(states) + (ONE, HASH)
    gamma = sigma + (DIAMOND, A_SYM, DOLLAR, C_SYM, D_SYM)
    assert len(set(gamma)) == len(gamma)

    odd_st, odd_start, odd_acc, odd_tr = build_d1ca(machine, False, gamma, "ODD")
    even_st, even_start, even_acc, even_tr = build_d1ca(machine, True, gamma, "EVEN")
    oddc_acc = odd_st - odd_acc

    q_init = ("TOP", "INIT")
    p1 = ("TOP", "P1")
    p1p = ("TOP", "P1P")
    p2 = ("TOP", "P2")
    p2p = ("TOP", "P2P")
    p_acc = ("TOP", "PACC")
    q_dead = ("TOP", "DEAD")

    # Map (state, sym, flag) -> list of (nxt, upd)
    ntrans = {}

    def add_t(st, sym, flag, nxt, upd):
        ntrans.setdefault((st, sym, flag), []).append((nxt, upd))

    for sym in gamma:
        for flag in (Z, P):
            if sym == DIAMOND:
                add_t(q_init, sym, flag, p1, 0)
                add_t(q_init, sym, flag, p2, 0)
            else:
                add_t(q_init, sym, flag, q_dead, 0)
            if sym == A_SYM:
                add_t(p1, sym, flag, p1, 0)
                add_t(p2, sym, flag, p2, 0)
            elif sym == DOLLAR:
                add_t(p1, sym, flag, p1p, 0)
                add_t(p2, sym, flag, p2p, 0)
            else:
                add_t(p1, sym, flag, q_dead, 0)
                add_t(p2, sym, flag, q_dead, 0)
            if sym == C_SYM:
                add_t(p1p, sym, flag, p_acc, 0)
                add_t(p2p, sym, flag, q_dead, 0)
            elif sym == D_SYM:
                add_t(p1p, sym, flag, odd_start, 0)
                add_t(p2p, sym, flag, even_start, 0)
            else:
                add_t(p1p, sym, flag, q_dead, 0)
                add_t(p2p, sym, flag, q_dead, 0)
            add_t(p_acc, sym, flag, p_acc, 0)
            add_t(q_dead, sym, flag, q_dead, 0)

    for (st, sym, flag), (nxt, upd) in odd_tr.items():
        add_t(st, sym, flag, nxt, upd)
    for (st, sym, flag), (nxt, upd) in even_tr.items():
        add_t(st, sym, flag, nxt, upd)

    all_st = set([q_init, p1, p1p, p2, p2p, p_acc, q_dead]) | odd_st | even_st
    acc_st = set([p_acc]) | oddc_acc | even_acc

    # Audit structural properties
    for st in all_st:
        for sym in gamma:
            for flag in (Z, P):
                opts = ntrans[(st, sym, flag)]
                if st == q_init and sym == DIAMOND:
                    assert len(opts) == 2
                    assert opts == [(p1, 0), (p2, 0)]
                else:
                    assert len(opts) == 1
                for nxt, upd in opts:
                    assert nxt in all_st
                    assert upd in (-1, 0, 1)
                    assert not (flag == Z and upd == -1)

    # Check reachability of all states from q_init (control graph)
    seen = set([q_init])
    queue = deque([q_init])
    while queue:
        st = queue.popleft()
        for sym in gamma:
            for flag in (Z, P):
                for nxt, _ in ntrans[(st, sym, flag)]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
    assert seen == all_st

    return {
        "gamma": gamma,
        "sigma": sigma,
        "states": all_st,
        "init": q_init,
        "acc": acc_st,
        "ntrans": ntrans,
        "p1": p1,
        "p2": p2,
        "odd": (odd_st, odd_start, odd_acc, odd_tr),
        "oddc_acc": oddc_acc,
        "even": (even_st, even_start, even_acc, even_tr),
    }


def run_d1ca(start, acc, trans, word):
    st, cnt = start, 0
    for sym in word:
        flag = Z if cnt == 0 else P
        nxt, upd = trans[(st, sym, flag)]
        cnt += upd
        assert cnt >= 0
        st = nxt
    return (st in acc), st, cnt


def run_a_m_with_choice(aut, word, k, choice_at_init):
    """Run A_M under the delegator choosing choice_at_init in {p1, p2} on (q_init, DIAMOND)."""
    st, cnt = aut["init"], 0
    n = len(word)
    for i, sym in enumerate(word):
        # Compute lookahead window word[i : min(n, i + k + 1)]
        end = i + k + 1
        if end > n:
            end = n
        win = word[i:end]
        flag = Z if cnt == 0 else P
        opts = aut["ntrans"][(st, sym, flag)]
        if st == aut["init"] and sym == DIAMOND:
            assert win[0] == DIAMOND
            nxt = choice_at_init
            matched = [u for (t, u) in opts if t == nxt]
            assert len(matched) == 1
            upd = matched[0]
        else:
            assert len(opts) == 1
            nxt, upd = opts[0]
        cnt += upd
        assert cnt >= 0
        st = nxt
    return (st in aut["acc"]), st, cnt


def accepts_a_m(aut, word):
    a1, _, _ = run_a_m_with_choice(aut, word, 0, aut["p1"])
    a2, _, _ = run_a_m_with_choice(aut, word, 0, aut["p2"])
    return a1 or a2


def check_valc_semantics(machine, good_word, corruptions, name):
    aut = build_a_m(machine)
    odd_st, odd_start, odd_acc, odd_tr = aut["odd"]
    even_st, even_start, even_acc, even_tr = aut["even"]

    if good_word is not None:
        ok_e, _, ce = run_d1ca(even_start, even_acc, even_tr, good_word)
        ok_o, _, co = run_d1ca(odd_start, odd_acc, odd_tr, good_word)
        ok_oc, _, _ = run_d1ca(odd_start, aut["oddc_acc"], odd_tr, good_word)
        assert ok_e and ce == 0, f"{name}: D_even rejected valid run"
        assert ok_o and co == 0, f"{name}: D_odd rejected valid run"
        assert not ok_oc, f"{name}: D_odd^c accepted valid run"
        # Check delegator refutation for k = 0, 1, 2, 5
        for k in (0, 1, 2, 5):
            wc = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, C_SYM)
            wv = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, D_SYM) + good_word
            assert accepts_a_m(aut, wc)
            assert accepts_a_m(aut, wv)
            # p2 fails on wc; p1 fails on wv
            r_p2, _, _ = run_a_m_with_choice(aut, wc, k, aut["p2"])
            r_p1, _, _ = run_a_m_with_choice(aut, wv, k, aut["p1"])
            assert not r_p2, f"{name}: p2 unexpectedly accepted wc at k={k}"
            assert not r_p1, f"{name}: p1 unexpectedly accepted wv at k={k}"

    for desc, bad_w, expect_even, expect_odd in corruptions:
        ok_e, _, _ = run_d1ca(even_start, even_acc, even_tr, bad_w)
        ok_o, _, _ = run_d1ca(odd_start, odd_acc, odd_tr, bad_w)
        ok_oc, _, _ = run_d1ca(odd_start, aut["oddc_acc"], odd_tr, bad_w)
        assert ok_e == expect_even, f"{name}/{desc}: D_even got {ok_e}, expected {expect_even}"
        assert ok_o == expect_odd, f"{name}/{desc}: D_odd got {ok_o}, expected {expect_odd}"
        assert ok_oc == (not ok_o), f"{name}/{desc}: D_odd^c mismatch"
        assert not (ok_e and ok_o), f"{name}/{desc}: corrupt word in VALC"
        # Under 0-delegator choosing p1, every word in d * (L_even \ L_odd) is accepted
        for k in (0, 2):
            wv = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, D_SYM) + bad_w
            if expect_even and not expect_odd:
                assert accepts_a_m(aut, wv)
                r_p1, _, _ = run_a_m_with_choice(aut, wv, k, aut["p1"])
                assert r_p1, f"{name}/{desc}: p1 failed to accept valid d*bad_w"

    return aut


def main():
    # Machine 0: H = 0 (q0 == qhalt)
    m0 = (("q0",), "q0", "q0", {})
    halted0, h0 = run_minsky(m0, 5)
    assert halted0 and len(h0) == 1
    w0 = enc_run(h0)
    cor0 = [
        ("two_ones", ("q0", ONE, ONE, HASH), False, False),
        ("no_hash", ("q0", ONE), False, False),
        ("extra_hash", ("q0", ONE, HASH, HASH), False, False),
        ("wrong_symbol", ("q0", ONE, C_SYM, HASH), False, False),
        ("empty", (), False, False),
    ]
    check_valc_semantics(m0, w0, cor0, "M0_H0")

    # Machine 1: H = 1 (q0: inc(1, qh))
    m1 = (("q0", "qh"), "q0", "qh", {"q0": ("inc", 1, "qh")})
    halted1, h1 = run_minsky(m1, 5)
    assert halted1 and len(h1) == 2
    w1 = enc_run(h1)
    assert w1 == ("q0", ONE, HASH, "qh", ONE, ONE, HASH)
    cor1 = [
        ("bad_inc_1", ("q0", ONE, HASH, "qh", ONE, HASH), False, True),
        ("bad_inc_3", ("q0", ONE, HASH, "qh", ONE, ONE, ONE, HASH), False, True),
        ("early_halt", ("q0", ONE, HASH), False, False),
        ("extra_step", ("q0", ONE, HASH, "qh", ONE, ONE, HASH, "qh", ONE, HASH), False, False),
        ("wrong_start_2", ("q0", ONE, ONE, HASH, "qh", ONE, ONE, HASH), False, False),
        ("no_ones_c1", ("q0", ONE, HASH, "qh", HASH), False, False),
    ]
    check_valc_semantics(m1, w1, cor1, "M1_H1")

    # Machine 2: H = 2 (q0: inc(2, q1), q1: decjz(2, q0, qh))
    m2 = (
        ("q0", "q1", "qh"),
        "q0",
        "qh",
        {
            "q0": ("inc", 2, "q1"),
            "q1": ("decjz", 2, "q0", "qh"),
        },
    )
    halted2, h2 = run_minsky(m2, 10)
    assert halted2 and h2 == [("q0", 0, 0), ("q1", 0, 1), ("qh", 0, 0)]
    w2 = enc_run(h2)
    cor2 = [
        ("even_step_bad", enc_config("q0", 0, 0) + (HASH,) + enc_config("q1", 0, 0) + (HASH,) + enc_config("qh", 0, 0) + (HASH,), False, False),
        ("odd_step_bad", enc_config("q0", 0, 0) + (HASH,) + enc_config("q1", 0, 1) + (HASH,) + enc_config("qh", 1, 0) + (HASH,), True, False),
        ("odd_step_bad_big", enc_config("q0", 0, 0) + (HASH,) + enc_config("q1", 0, 1) + (HASH,) + enc_config("qh", 0, 1) + (HASH,), True, False),
        ("bad_state_q1", enc_config("q0", 0, 0) + (HASH,) + enc_config("qh", 0, 1) + (HASH,), False, True),
    ]
    check_valc_semantics(m2, w2, cor2, "M2_H2")

    # Machine 3: exercises ALL 6 instruction branches (inc1, inc2, decjz1=0, decjz1>0, decjz2=0, decjz2>0)
    # q0: decjz(1, q1, q0) -> (q1,0,0)
    # q1: decjz(2, q2, q1) -> (q2,0,0)
    # q2: inc(1, q3)       -> (q3,1,0)   n=2
    # q3: inc(2, q4)       -> (q4,1,1)   n=6
    # q4: decjz(1, q0, q5) -> (q5,0,1)   n=3
    # q5: inc(1, q6)       -> (q6,1,1)   n=6
    # q6: decjz(2, q0, q7) -> (q7,1,0)   n=2
    # q7: decjz(2, q8, q0) -> (q8,1,0)   n=2  (tests decjz2=0 with n=2, rem=2!)
    # q8: decjz(1, q0, qh) -> (qh,0,0)   n=1
    m3 = (
        ("q0", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "qh"),
        "q0",
        "qh",
        {
            "q0": ("decjz", 1, "q1", "q0"),
            "q1": ("decjz", 2, "q2", "q1"),
            "q2": ("inc", 1, "q3"),
            "q3": ("inc", 2, "q4"),
            "q4": ("decjz", 1, "q0", "q5"),
            "q5": ("inc", 1, "q6"),
            "q6": ("decjz", 2, "q0", "q7"),
            "q7": ("decjz", 2, "q8", "q0"),
            "q8": ("decjz", 1, "q0", "qh"),
        },
    )
    halted3, h3 = run_minsky(m3, 20)
    assert halted3 and len(h3) == 10
    w3 = enc_run(h3)
    # Corruptions on M3:
    # - step 0 (even): (q0,0,0)->(q1,0,0) changed to (q1,1,0)
    h3_bad_e0 = list(h3)
    h3_bad_e0[1] = ("q1", 1, 0)
    # - step 3 (odd): (q3,1,0)->(q4,1,1) changed to n=5 (not even 2^a 3^b!)
    w3_bad_o3 = (
        enc_run(h3[:4])
        + ("q4",) + (ONE,) * 5 + (HASH,)
        + enc_run(h3[5:])
    )
    # - step 4 (even): (q4,1,1)->(q5,0,1) changed to n=4
    w3_bad_e4 = (
        enc_run(h3[:5])
        + ("q5",) + (ONE,) * 4 + (HASH,)
        + enc_run(h3[6:])
    )
    # - step 7 (odd): (q7,1,0)->(q8,1,0) with rem=2, changed to n=5
    w3_bad_o7 = (
        enc_run(h3[:8])
        + ("q8",) + (ONE,) * 5 + (HASH,)
        + enc_run(h3[9:])
    )
    # - step 7 (odd): (q7,1,0)->(q8,1,0) with rem=2, changed to n=1
    w3_bad_o7b = (
        enc_run(h3[:8])
        + ("q8",) + (ONE,) * 1 + (HASH,)
        + enc_run(h3[9:])
    )
    # - decjz(1, q1, q0) zero-branch at step 0 changed to q0 (wrong target state)
    h3_bad_st = list(h3)
    h3_bad_st[1] = ("q0", 0, 0)
    # - step 8 (even, final): (q8,1,0)->(qh,0,0) changed to (qh,1,0) -- breaks ONLY D_even!
    h3_bad_e8 = list(h3)
    h3_bad_e8[9] = ("qh", 1, 0)
    cor3 = [
        ("bad_e0_decjz1_zero", enc_run(h3_bad_e0), False, False),
        ("bad_o3_inc2_n5", w3_bad_o3, False, False),
        ("bad_e4_decjz1_pos", w3_bad_e4, False, False),
        ("bad_o7_decjz2_rem2_n5", w3_bad_o7, False, False),
        ("bad_o7_decjz2_rem2_n1", w3_bad_o7b, False, False),
        ("bad_e8_final_n2", enc_run(h3_bad_e8), False, True),
        ("bad_target_state", enc_run(h3_bad_st), False, False),
        ("trailing_junk", w3 + (ONE,), False, False),
        ("foreign_sym", w3 + (C_SYM,), False, False),
    ]
    check_valc_semantics(m3, w3, cor3, "M3_ALL_OPS")

    # Machine 4: non-halting loop (q0: inc(1, q1), q1: decjz(1, qh, q0))
    m4 = (
        ("q0", "q1", "qh"),
        "q0",
        "qh",
        {
            "q0": ("inc", 1, "q1"),
            "q1": ("decjz", 1, "qh", "q0"),
        },
    )
    halted4, h4 = run_minsky(m4, 20)
    assert not halted4
    # A bogus transcript trying to take the zero-branch of q1 when c1=1 is rejected by D_odd
    bogus4_a = enc_config("q0", 0, 0) + (HASH,) + enc_config("q1", 1, 0) + (HASH,) + enc_config("qh", 1, 0) + (HASH,)
    # A bogus transcript lying at even step 0 (claiming c1=0 at q1) is rejected by D_even
    bogus4_b = enc_config("q0", 0, 0) + (HASH,) + enc_config("q1", 0, 0) + (HASH,) + enc_config("qh", 0, 0) + (HASH,)
    aut4 = check_valc_semantics(
        m4,
        None,
        [
            ("bogus_odd", bogus4_a, True, False),
            ("bogus_even", bogus4_b, False, True),
        ],
        "M4_NONHALT",
    )
    # Verify 0-delegator p1 accepts c-branch and valid d*(L_odd^c) words
    for k in (0, 3):
        wc = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, C_SYM, D_SYM)
        wd = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, D_SYM) + bogus4_a
        wd2 = (DIAMOND,) + (A_SYM,) * k + (DOLLAR, D_SYM) + (C_SYM,)
        assert run_a_m_with_choice(aut4, wc, k, aut4["p1"])[0]
        assert run_a_m_with_choice(aut4, wd, k, aut4["p1"])[0]
        assert run_a_m_with_choice(aut4, wd2, k, aut4["p1"])[0]

    print(
        "OK: D_even/D_odd/D_odd^c/A_M verified on 5 Minsky machines "
        "(H=0, H=1, H=2, H=9 all 6 branches, non-halting loop), "
        "26 corruptions, totality, reachability, and delegator witnesses at k=0,1,2,3,5."
    )


if __name__ == "__main__":
    main()
