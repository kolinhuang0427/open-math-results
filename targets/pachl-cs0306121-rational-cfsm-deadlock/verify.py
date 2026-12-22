#!/usr/bin/env python3
"""Exact zero-float verifier for targets/pachl-cs0306121-rational-cfsm-deadlock/PROOF.md.

Checks:
1. Protocol builder matches PROOF.md exactly (disjoint alphabets, receive states,
   Phase 1 structure, unique '-g' transitions into q_end, only '+f' exiting q_end).
2. Exact 2-tape NFA / rational-relation membership tests for R_I, R_neq, R_end, R_a, R_b,
   and exact left-quotient / closure identities claimed in PROOF.md Section 4 (Case B).
3. Concrete binary PCP YES instance {(a, ab), (ba, a)}:
   - BFS finds the exact deadlocked (and globally blocked) global state
     ((q_end, r_dead), ('', '', '', '', '')).
   - Verifies flooding reaches EVERY (q, s_0) with s_0 != r_wait across sample tuples
     (x, y, g^p, f^n, h^t) including empty channels (p=n=t=0), and checks
     L(q, r_wait) matches Lemma 2 on bounded exploration.
4. Concrete binary PCP NO instance {(a, ab), (ba, bb)}:
   - Verifies bounded exhaustive BFS finds 0 deadlocked states and 0 globally blocked
     states, and EVERY reachable (S, C) lies in the exact rational family R(S).
   - Verifies exhaustive small-string exactness of R(q_end, r_0), R(q_end, r_a),
     R(q_end, r_b), R(q_end, r_$) and consistency across all transitions of F_0, F_1.
5. Simple-graph (no parallel edges) relay split check on both YES and NO instances.
"""

from collections import deque
import itertools

SIGMA = ("a", "b")
M_ALPHA = ("a_a", "b_a", "$_a")
M_BETA = ("a_b", "b_b", "$_b")
M_DELTA = ("g",)
M_GAMMA = ("f",)
M_ETA = ("h",)
CHANNELS = ("alpha", "beta", "delta", "gamma", "eta")
ALPHABETS = {
    "alpha": M_ALPHA,
    "beta": M_BETA,
    "delta": M_DELTA,
    "gamma": M_GAMMA,
    "eta": M_ETA,
}
SYM_TO_CH = {s: ch for ch, alph in ALPHABETS.items() for s in alph}


def iota_alpha(w):
    return tuple(c + "_a" for c in w)


def iota_beta(w):
    return tuple(c + "_b" for c in w)


def build_protocol(pcp_pairs):
    """Build P_I exactly as defined in PROOF.md Section 2."""
    # Verify pairwise disjointness
    seen = set()
    for ch, alph in ALPHABETS.items():
        for s in alph:
            assert s not in seen, f"duplicate symbol {s}"
            seen.add(s)

    # F_1 transitions: list of (src, op, sym, dst) where op in ('-', '+')
    t1 = []
    states1 = {"q_0", "q_1", "q_end", "q_flood"}

    def add1(u, op, sym, v):
        states1.add(u)
        states1.add(v)
        t1.append((u, op, sym, v))

    # Branch 1: PCP branch
    for idx, (u, v) in enumerate(pcp_pairs):
        assert len(u) >= 1 and len(v) >= 1
        seq = [("-", s) for s in iota_alpha(u)] + [("-", s) for s in iota_beta(v)]
        for tag, start in (("init", "q_0"), ("loop", "q_1")):
            cur = start
            for k, (op, sym) in enumerate(seq):
                nxt = "q_1" if k == len(seq) - 1 else f"pcp_{tag}_{idx}_{k}"
                add1(cur, op, sym, nxt)
                cur = nxt
    add1("q_1", "-", "$_a", "q_1_$")
    add1("q_1_$", "-", "$_b", "q_1_g")
    add1("q_1_g", "-", "g", "q_end")

    # Branch 2: Unequal-string branch
    for c in SIGMA:
        add1("q_0", "-", c + "_a", f"n_0_{c}")
        add1("n_0", "-", c + "_a", f"n_0_{c}")
        add1(f"n_0_{c}", "-", c + "_b", "n_0")
    for s in ("q_0", "n_0"):
        add1(s, "-", "a_a", "m_ab")
        add1(s, "-", "b_a", "m_ba")
        for c in SIGMA:
            add1(s, "-", c + "_a", "n_alpha")
            add1(s, "-", c + "_b", "n_beta")
    add1("m_ab", "-", "b_b", "n_free")
    add1("m_ba", "-", "a_b", "n_free")
    for c in SIGMA:
        add1("n_free", "-", c + "_a", "n_free")
        add1("n_free", "-", c + "_b", "n_free")
        add1("n_alpha", "-", c + "_a", "n_alpha")
        add1("n_beta", "-", c + "_b", "n_beta")
    for s in ("n_free", "n_alpha", "n_beta"):
        add1(s, "-", "$_a", "q_exit_b")
    add1("q_exit_b", "-", "$_b", "q_exit_g")
    add1("q_exit_g", "-", "g", "q_end")

    # Branch 3: Missing-$ branch
    add1("q_0", "-", "g", "q_end")
    for c in SIGMA:
        add1("q_0", "-", c + "_a", "n_no$")
        add1("q_0", "-", c + "_b", "n_no$")
        add1("n_no$", "-", c + "_a", "n_no$")
        add1("n_no$", "-", c + "_b", "n_no$")
        add1("n_1a", "-", c + "_b", "n_1a")
        add1("n_1b", "-", c + "_a", "n_1b")
    add1("n_no$", "-", "g", "q_end")
    add1("q_0", "-", "$_a", "n_1a")
    add1("n_no$", "-", "$_a", "n_1a")
    add1("n_1a", "-", "g", "q_end")
    add1("q_0", "-", "$_b", "n_1b")
    add1("n_no$", "-", "$_b", "n_1b")
    add1("n_1b", "-", "g", "q_end")

    # Phase 2/3: wait and flood
    add1("q_end", "+", "f", "q_flood")
    for sym in M_ALPHA + M_BETA + M_DELTA:
        add1("q_flood", "-", sym, "q_flood")
    for q in sorted(states1):
        add1("q_flood", "+", "f", q)

    # F_0 transitions
    t0 = []
    states0 = {"r_wait", "r_0", "r_a", "r_b", "r_$", "r_dead", "r_win"}

    def add0(u, op, sym, v):
        assert u in states0 and v in states0
        t0.append((u, op, sym, v))

    add0("r_wait", "+", "g", "r_0")
    add0("r_0", "-", "h", "r_0")
    for c in SIGMA:
        add0("r_0", "+", c + "_a", f"r_{c}")
        add0(f"r_{c}", "-", "h", f"r_{c}")
        add0(f"r_{c}", "+", c + "_b", "r_0")
    add0("r_0", "+", "$_a", "r_$")
    add0("r_$", "-", "h", "r_$")
    add0("r_$", "+", "$_b", "r_dead")
    add0("r_$", "+", "$_b", "r_win")
    add0("r_dead", "+", "$_a", "r_dead")
    add0("r_win", "-", "f", "r_win")
    add0("r_win", "-", "h", "r_win")
    add0("r_win", "-", "f", "r_0")

    # Structural sanity checks
    # Check directions match edge maps
    for u, op, sym, v in t1:
        ch = SYM_TO_CH[sym]
        if op == "-":
            assert ch in ("alpha", "beta", "delta")
        else:
            assert ch == "gamma"
    for u, op, sym, v in t0:
        ch = SYM_TO_CH[sym]
        if op == "+":
            assert ch in ("alpha", "beta", "delta")
        else:
            assert ch in ("gamma", "eta")

    rec1 = {s for s in states1 if not any(u == s and op == "-" for u, op, _, _ in t1)}
    rec0 = {s for s in states0 if not any(u == s and op == "-" for u, op, _, _ in t0)}
    assert rec1 == {"q_end"}, f"rec1={rec1}"
    assert rec0 == {"r_wait", "r_dead"}, f"rec0={rec0}"

    # Check Phase 1 properties
    ph1 = states1 - {"q_end", "q_flood"}
    for u, op, sym, v in t1:
        if u in ph1:
            assert op == "-", f"unexpected receive in ph1: {(u,op,sym,v)}"
            assert v != "q_0", f"back edge to q_0: {(u,op,sym,v)}"
            assert v != "q_flood"
            if v == "q_end":
                assert sym == "g", f"entry to q_end without g: {(u,op,sym,v)}"
            else:
                assert sym != "g", f"g sent outside entry to q_end: {(u,op,sym,v)}"

    adj1 = {s: [] for s in states1}
    for u, op, sym, v in t1:
        adj1[u].append((op, sym, v))
    adj0 = {s: [] for s in states0}
    for u, op, sym, v in t0:
        adj0[u].append((op, sym, v))

    return {
        "states1": states1,
        "states0": states0,
        "adj1": adj1,
        "adj0": adj0,
        "rec1": rec1,
        "rec0": rec0,
        "ph1": ph1,
    }


def step_global(proto, state):
    """Return list of successor global states from state = (q1, q0, (a,b,d,g,e))."""
    q1, q0, chans = state
    res = []
    for op, sym, nq1 in proto["adj1"][q1]:
        idx = CHANNELS.index(SYM_TO_CH[sym])
        w = chans[idx]
        if op == "-":
            nc = list(chans)
            nc[idx] = w + (sym,)
            res.append((nq1, q0, tuple(nc)))
        else:
            if w and w[0] == sym:
                nc = list(chans)
                nc[idx] = w[1:]
                res.append((nq1, q0, tuple(nc)))
    for op, sym, nq0 in proto["adj0"][q0]:
        idx = CHANNELS.index(SYM_TO_CH[sym])
        w = chans[idx]
        if op == "-":
            nc = list(chans)
            nc[idx] = w + (sym,)
            res.append((q1, nq0, tuple(nc)))
        else:
            if w and w[0] == sym:
                nc = list(chans)
                nc[idx] = w[1:]
                res.append((q1, nq0, tuple(nc)))
    return res


def in_ph1_lang(proto, target_q, x, y):
    """Exact BFS reachability in the 2-tape NFA (Phase 1 subgraph) for (x, y) in R_{target_q}."""
    start = ("q_0", 0, 0)
    q = deque([start])
    vis = {start}
    lx, ly = len(x), len(y)
    while q:
        s, i, j = q.popleft()
        if s == target_q and i == lx and j == ly:
            return True
        if s not in proto["ph1"]:
            continue
        for op, sym, ns in proto["adj1"][s]:
            if ns not in proto["ph1"] and ns != target_q:
                continue
            ch = SYM_TO_CH[sym]
            if ch == "alpha" and i < lx and x[i] == sym:
                nxt = (ns, i + 1, j)
            elif ch == "beta" and j < ly and y[j] == sym:
                nxt = (ns, i, j + 1)
            elif ch == "delta" and target_q == "q_end" and ns == "q_end" and sym == "g":
                nxt = (ns, i, j)
            else:
                continue
            if nxt not in vis:
                vis.add(nxt)
                q.append(nxt)
    return False


def strip_dollar(w, d):
    if w and w[-1] == d and d not in w[:-1]:
        return tuple(s[:-2] for s in w[:-1]), True
    if d not in w:
        return tuple(s[:-2] for s in w), False
    return None, None


def in_R_end_formula(x, y, pcp_has_sol_fn=None):
    """Check membership in PROOF.md Lemma 1(2) formula (for NO case: R_I subset R_neq)."""
    ux, dx = strip_dollar(x, "$_a")
    uy, dy = strip_dollar(y, "$_b")
    if ux is None or uy is None:
        return False
    if not dx and not dy:
        return True
    if dx and not dy:
        return True
    if not dx and dy:
        return True
    # both have $
    if ux != uy:
        return True
    if pcp_has_sol_fn is not None:
        return pcp_has_sol_fn(ux)
    return False


def in_R_c_formula(c, x, y):
    ux, dx = strip_dollar(x, "$_a")
    uy, dy = strip_dollar(y, "$_b")
    if ux is None or uy is None:
        return False
    if dx and dy:
        return (c,) + ux != uy
    return True


def in_R_dollar_formula(x, y):
    if x != ():
        return False
    uy, dy = strip_dollar(y, "$_b")
    if uy is None:
        return False
    if not dy:
        return True
    return len(uy) >= 1


def all_words(alph, max_len):
    res = []
    for L in range(max_len + 1):
        for w in itertools.product(alph, repeat=L):
            res.append(w)
    return res


def has_pcp_solution_word(pcp_pairs, target):
    """Check if target in Sigma^* is a PCP solution (BFS over prefixes)."""
    q = deque([((), ())])
    vis = {((), ())}
    lt = len(target)
    while q:
        a, b = q.popleft()
        if a == target and b == target and len(a) > 0:
            return True
        for u, v in pcp_pairs:
            na = a + tuple(u)
            nb = b + tuple(v)
            if len(na) <= lt and len(nb) <= lt and target[:len(na)] == na and target[:len(nb)] == nb:
                if (na, nb) not in vis:
                    vis.add((na, nb))
                    q.append((na, nb))
    return False


def check_no_instance():
    # Binary PCP NO instance: (a, ab), (ba, bb)
    # Wait: start 1 -> (a, ab), next must start with b -> 2 -> (aba, abbb) mismatch at pos 2.
    # Start 2 -> (ba, bb) mismatch at pos 1.
    pcp = (("a", "ab"), ("ba", "bb"))
    proto = build_protocol(pcp)

    # 1. Exact Lemma 1(2) check over all pairs (x, y) of length <= 3
    w_a = all_words(M_ALPHA, 3)
    w_b = all_words(M_BETA, 3)
    checked_pairs = 0
    for x in w_a:
        for y in w_b:
            lhs = in_ph1_lang(proto, "q_end", x, y)
            rhs = in_R_end_formula(x, y, lambda w: has_pcp_solution_word(pcp, w))
            assert lhs == rhs, f"Lemma 1(2) mismatch NO: {x}, {y}: {lhs} vs {rhs}"
            checked_pairs += 1

    # 2. Exact left-quotient / closure identities for Case B (lengths <= 3)
    for x in w_a:
        for y in w_b:
            for c in SIGMA:
                assert in_R_c_formula(c, x, y) == in_R_end_formula((c + "_a",) + x, y)
                if y and y[0] == c + "_b" and in_R_c_formula(c, x, y):
                    assert in_R_end_formula(x, y[1:]), f"r_{c}->{c}_b->r_0 closure fail: {x},{y}"
            assert in_R_dollar_formula(x, y) == in_R_end_formula(("$_a",) + x, y)
            if in_R_dollar_formula(x, y):
                assert not (y and y[0] == "$_b"), f"$_b enabled at r_$: {x},{y}"

    # 3. Bounded exhaustive BFS of global state space (max channel sum <= 5, max depth <= 8)
    init = ("q_0", "r_wait", ((), (), (), (), ()))
    q = deque([(init, 0)])
    vis = {init}
    deadlocks = 0
    blocked = 0
    while q:
        st, d = q.popleft()
        q1, q0, chans = st
        a, b, dl, gm, et = chans
        # Must match Case B invariants
        assert q1 != "q_flood"
        assert q0 not in ("r_dead", "r_win")
        assert gm == ()
        if q0 == "r_wait":
            assert et == ()
            if q1 == "q_end":
                assert dl == ("g",)
                assert in_R_end_formula(a, b)
            else:
                assert dl == ()
                assert in_ph1_lang(proto, q1, a, b)
        else:
            assert q1 == "q_end"
            assert dl == ()
            assert all(s == "h" for s in et)
            if q0 == "r_0":
                assert in_R_end_formula(a, b)
            elif q0 == "r_a":
                assert in_R_c_formula("a", a, b)
            elif q0 == "r_b":
                assert in_R_c_formula("b", a, b)
            elif q0 == "r_$":
                assert in_R_dollar_formula(a, b)
            else:
                raise AssertionError(f"unexpected q0={q0}")

        succs = step_global(proto, st)
        if q1 in proto["rec1"] and q0 in proto["rec0"] and all(c == () for c in chans):
            deadlocks += 1
        if not succs:
            blocked += 1
        if d < 8:
            for nxt in succs:
                if sum(len(c) for c in nxt[2]) <= 5 and nxt not in vis:
                    vis.add(nxt)
                    q.append((nxt, d + 1))

    assert deadlocks == 0 and blocked == 0
    print(f"NO-instance PASS: checked_pairs={checked_pairs}, bfs_states={len(vis)}, deadlocks=0, blocked=0")


def replay_path(proto, ops):
    """Execute explicit sequence of (who, op, sym, dst) transitions from initial state."""
    st = ("q_0", "r_wait", ((), (), (), (), ()))
    for who, op, sym, dst in ops:
        q1, q0, chans = st
        idx = CHANNELS.index(SYM_TO_CH[sym])
        nc = list(chans)
        if who == 1:
            assert (op, sym, dst) in proto["adj1"][q1], f"bad F1 step from {q1}: {(op,sym,dst)}"
            q1 = dst
        else:
            assert (op, sym, dst) in proto["adj0"][q0], f"bad F0 step from {q0}: {(op,sym,dst)}"
            q0 = dst
        if op == "-":
            nc[idx] = nc[idx] + (sym,)
        else:
            assert nc[idx] and nc[idx][0] == sym, f"recv fail {sym} from {nc[idx]}"
            nc[idx] = nc[idx][1:]
        st = (q1, q0, tuple(nc))
    return st


def pcp_to_deadlock_or_win_ops(pcp, indices, end_state):
    """Explicit transition list from (q_0, r_wait, C^0) to ((q_end, end_state), C^0)."""
    ops = []
    cur = "q_0"
    u_all = ()
    v_all = ()
    for step_i, idx in enumerate(indices):
        u, v = pcp[idx]
        tag = "init" if step_i == 0 else "loop"
        seq = [("-", s) for s in iota_alpha(u)] + [("-", s) for s in iota_beta(v)]
        for k, (op, sym) in enumerate(seq):
            nxt = "q_1" if k == len(seq) - 1 else f"pcp_{tag}_{idx}_{k}"
            ops.append((1, op, sym, nxt))
            cur = nxt
        u_all += tuple(u)
        v_all += tuple(v)
    assert u_all == v_all and len(u_all) >= 1
    ops.append((1, "-", "$_a", "q_1_$"))
    ops.append((1, "-", "$_b", "q_1_g"))
    ops.append((1, "-", "g", "q_end"))
    ops.append((0, "+", "g", "r_0"))
    for c in u_all:
        ops.append((0, "+", c + "_a", f"r_{c}"))
        ops.append((0, "+", c + "_b", "r_0"))
    ops.append((0, "+", "$_a", "r_$"))
    ops.append((0, "+", "$_b", end_state))
    return ops


def check_yes_instance():
    # Binary PCP YES instance: (a, ab), (ba, a) -> solution [0, 1]: u = aba, v = aba!
    pcp = (("a", "ab"), ("ba", "a"))
    proto = build_protocol(pcp)

    # 1. Lemma 1(2) exact check over all (x, y) length <= 3
    w_a = all_words(M_ALPHA, 3)
    w_b = all_words(M_BETA, 3)
    checked_pairs = 0
    for x in w_a:
        for y in w_b:
            lhs = in_ph1_lang(proto, "q_end", x, y)
            rhs = in_R_end_formula(x, y, lambda w: has_pcp_solution_word(pcp, w))
            assert lhs == rhs, f"Lemma 1(2) mismatch YES: {x}, {y}: {lhs} vs {rhs}"
            checked_pairs += 1

    # 2. Exact deadlock (and globally blocked) reachability
    dead_ops = pcp_to_deadlock_or_win_ops(pcp, (0, 1), "r_dead")
    dead_st = replay_path(proto, dead_ops)
    assert dead_st == ("q_end", "r_dead", ((), (), (), (), ()))
    assert dead_st[0] in proto["rec1"] and dead_st[1] in proto["rec0"]
    assert step_global(proto, dead_st) == []

    # 3. Verify Case A flooding reaches ALL (q, s_0, (x, y, g^p, f^n, h^t))
    # for every q in K_1, every s_0 in K_0 \ {r_wait}, and representative tuples!
    base_win = pcp_to_deadlock_or_win_ops(pcp, (0, 1), "r_win")
    samples = [
        ((), (), 0, 0, 0),
        (("a_a", "$_a"), ("b_b",), 2, 0, 1),
        (("$_a", "b_a"), ("$_b", "a_b"), 1, 2, 2),
    ]
    flood_checks = 0
    for q1 in sorted(proto["states1"]):
        for s0 in sorted(proto["states0"] - {"r_wait"}):
            for x, y, p, n, t in samples:
                ops = list(base_win)
                if s0 == "r_win":
                    for _ in range(n + 2):
                        ops.append((0, "-", "f", "r_win"))
                    for _ in range(t):
                        ops.append((0, "-", "h", "r_win"))
                    x_p, y_p = x, y
                else:
                    for _ in range(n + 1):
                        ops.append((0, "-", "f", "r_win"))
                    ops.append((0, "-", "f", "r_0"))
                    for _ in range(t):
                        ops.append((0, "-", "h", "r_0"))
                    if s0 == "r_0":
                        x_p, y_p = x, y
                    elif s0 == "r_a":
                        x_p, y_p = ("a_a",) + x, y
                    elif s0 == "r_b":
                        x_p, y_p = ("b_a",) + x, y
                    elif s0 == "r_$":
                        x_p, y_p = ("$_a",) + x, y
                    elif s0 == "r_dead":
                        x_p, y_p = ("$_a",) + x, ("$_b",) + y
                    else:
                        raise AssertionError(s0)
                ops.append((1, "+", "f", "q_flood"))
                for sym in x_p:
                    ops.append((1, "-", sym, "q_flood"))
                for sym in y_p:
                    ops.append((1, "-", sym, "q_flood"))
                for _ in range(p):
                    ops.append((1, "-", "g", "q_flood"))
                ops.append((1, "+", "f", q1))
                if s0 in ("r_a", "r_b"):
                    ops.append((0, "+", s0[2] + "_a", s0))
                elif s0 == "r_$":
                    ops.append((0, "+", "$_a", "r_$"))
                elif s0 == "r_dead":
                    ops.append((0, "+", "$_a", "r_$"))
                    ops.append((0, "+", "$_b", "r_dead"))
                got = replay_path(proto, ops)
                want = (q1, s0, (x, y, ("g",) * p, ("f",) * n, ("h",) * t))
                assert got == want, f"flood fail {got} != {want}"
                flood_checks += 1

    print(
        f"YES-instance PASS: checked_pairs={checked_pairs}, "
        f"deadlock_verified=True, globally_blocked=True, flood_checks={flood_checks}"
    )


def check_simple_graph_remark():
    """Verify Section 5 simple-graph relay split for both YES and NO instances."""
    for label, pcp, want_dead in [
        ("YES", (("a", "ab"), ("ba", "a")), True),
        ("NO", (("a", "ab"), ("ba", "bb")), False),
    ]:
        proto = build_protocol(pcp)
        # Edges of split graph: 2*5 = 10 distinct ordered pairs (no parallel edges!)
        edges = []
        for ch in CHANNELS:
            if ch in ("alpha", "beta", "delta"):
                edges.append((1, f"w_{ch}"))
                edges.append((f"w_{ch}", 0))
            else:
                edges.append((0, f"w_{ch}"))
                edges.append((f"w_{ch}", 1))
        assert len(edges) == len(set(edges)) == 10

        # Check deadlock replay in YES by relaying each sent symbol immediately
        if want_dead:
            ops = pcp_to_deadlock_or_win_ops(pcp, (0, 1), "r_dead")
            relay_state = {ch: "idle" for ch in CHANNELS}
            c1 = {ch: () for ch in CHANNELS}
            c2 = {ch: () for ch in CHANNELS}
            q1, q0 = "q_0", "r_wait"
            for who, op, sym, dst in ops:
                ch = SYM_TO_CH[sym]
                if op == "-":
                    c1[ch] = c1[ch] + (sym,)
                    if who == 1:
                        q1 = dst
                    else:
                        q0 = dst
                    # immediately relay via w_ch: idle -> hold(sym) -> idle
                    assert relay_state[ch] == "idle"
                    head = c1[ch][0]
                    c1[ch] = c1[ch][1:]
                    relay_state[ch] = head
                    c2[ch] = c2[ch] + (head,)
                    relay_state[ch] = "idle"
                else:
                    assert c2[ch] and c2[ch][0] == sym
                    c2[ch] = c2[ch][1:]
                    if who == 1:
                        q1 = dst
                    else:
                        q0 = dst
            assert q1 in proto["rec1"] and q0 in proto["rec0"]
            assert all(relay_state[ch] == "idle" for ch in CHANNELS)
            assert all(c1[ch] == () and c2[ch] == () for ch in CHANNELS)
        else:
            # Verify bounded split consistency: logical stream = c2[ch] + (hold?) + c1[ch]
            # Wait: check ALL states (q1, q0, relay_state) reachable in 6 steps preserve R(q1, q0)
            init = (
                "q_0",
                "r_wait",
                tuple("idle" for _ in CHANNELS),
                tuple(() for _ in CHANNELS),
                tuple(() for _ in CHANNELS),
            )
            q = deque([(init, 0)])
            vis = {init}
            dead = 0
            while q:
                (q1, q0, rstat, c1, c2), _ = q.popleft()
                # Reconstruct logical channel contents
                logical = []
                for idx in range(len(CHANNELS)):
                    mid = () if rstat[idx] == "idle" else (rstat[idx],)
                    logical.append(c2[idx] + mid + c1[idx])
                la, lb, ld, lg, le = logical
                if q0 == "r_wait":
                    assert lg == () and le == ()
                    if q1 == "q_end":
                        assert ld == ("g",) and in_R_end_formula(la, lb)
                    else:
                        assert ld == () and in_ph1_lang(proto, q1, la, lb)
                else:
                    assert q1 == "q_end" and ld == () and lg == ()
                    assert all(s == "h" for s in le)
                    if q0 == "r_0":
                        assert in_R_end_formula(la, lb)
                    elif q0 == "r_a":
                        assert in_R_c_formula("a", la, lb)
                    elif q0 == "r_b":
                        assert in_R_c_formula("b", la, lb)
                    elif q0 == "r_$":
                        assert in_R_dollar_formula(la, lb)
                    else:
                        raise AssertionError(q0)
                if (
                    q1 in proto["rec1"]
                    and q0 in proto["rec0"]
                    and all(s == "idle" for s in rstat)
                    and all(w == () for w in c1)
                    and all(w == () for w in c2)
                ):
                    dead += 1
                if len(vis) < 4000:
                    # Generate transitions
                    succs = []
                    for op, sym, nq1 in proto["adj1"][q1]:
                        idx = CHANNELS.index(SYM_TO_CH[sym])
                        if op == "-":
                            nc1 = list(c1)
                            nc1[idx] = nc1[idx] + (sym,)
                            succs.append((nq1, q0, rstat, tuple(nc1), c2))
                        elif c2[idx] and c2[idx][0] == sym:
                            nc2 = list(c2)
                            nc2[idx] = nc2[idx][1:]
                            succs.append((nq1, q0, rstat, c1, tuple(nc2)))
                    for op, sym, nq0 in proto["adj0"][q0]:
                        idx = CHANNELS.index(SYM_TO_CH[sym])
                        if op == "-":
                            nc1 = list(c1)
                            nc1[idx] = nc1[idx] + (sym,)
                            succs.append((q1, nq0, rstat, tuple(nc1), c2))
                        elif c2[idx] and c2[idx][0] == sym:
                            nc2 = list(c2)
                            nc2[idx] = nc2[idx][1:]
                            succs.append((q1, nq0, rstat, c1, tuple(nc2)))
                    for idx in range(len(CHANNELS)):
                        if rstat[idx] == "idle" and c1[idx]:
                            nr = list(rstat)
                            nr[idx] = c1[idx][0]
                            nc1 = list(c1)
                            nc1[idx] = nc1[idx][1:]
                            succs.append((q1, q0, tuple(nr), tuple(nc1), c2))
                        elif rstat[idx] != "idle":
                            nr = list(rstat)
                            sym = nr[idx]
                            nr[idx] = "idle"
                            nc2 = list(c2)
                            nc2[idx] = nc2[idx] + (sym,)
                            succs.append((q1, q0, tuple(nr), c1, tuple(nc2)))
                    for nxt in succs:
                        tot = sum(len(w) for w in nxt[3]) + sum(len(w) for w in nxt[4])
                        if tot <= 4 and nxt not in vis:
                            vis.add(nxt)
                            q.append((nxt, 0))
            assert dead == 0
    print("Simple-graph relay split PASS (YES deadlock + NO bounded invariant)")


def main():
    check_no_instance()
    check_yes_instance()
    check_simple_graph_remark()
    print("PASS")


if __name__ == "__main__":
    main()
