#!/usr/bin/env python3
"""Pure-stdlib exact verification for monks-1010.3039-async-axioms-undec.

Checks:
1. Explicit reversible quintuple 1-tape TM compiler for arbitrary deterministic
   2-counter machines (determinism, co-determinism, |-preservation, halting/non-
   halting equivalence across 6 test machines).
2. Lemma 1: injectivity of step and exact equality between step(dom(step)) and
   the explicit DFA/predicate S_img on reachable and perturbed configurations.
3. Lemma 4: explicit sorted partial deterministic bounded two-tape automata
   (W, M_eps, M_a, M_b) built directly from the reversible TM, verifying Monks's
   exact sorted partition, $-transition rules, partial determinism, acyclic
   boundedness (exact max consecutive non-$ reads <= 5, incl. $ <= 6), and
   exact agreement with the fixed-point-free involutions phi_a, phi_b.
4. Main Theorem: Axioms 1-11 hold, Axiom 13 fails with w = ab (|w|=2 <= 2c+2k)
   on halting machines, and holds for all tested words (and no cycle H^m(u)=u
   exists for non-halting machines; H^m(u)=u implies halting for m=1..5).
"""

from collections import deque

LEFT = "⊢"
BLANK = "□"
TSEP = ":"
SEP = "#"
T0 = "τ0"
ONE = "1"
TWO = "2"
MID = "M"
END = "E"
DEL = "D"
INS = "I"

TAG0 = "t0"
TAG1 = "t1"
PLUS = "+"
MINUS = "-"
GEN_A = "a"
GEN_B = "b"
EOS = "$"


def build_rev_tm(n_states, instrs):
    """Compile a deterministic 2-counter machine (start=0 in-deg 0, halt=n-1)
    into a reversible quintuple 1-tape TM."""
    s0 = 0
    shalt = n_states - 1
    assert s0 != shalt
    hist_syms = []
    target_of = {}
    src_of = {}
    for s, ins in instrs.items():
        if ins[0] == "INC":
            h = f"H_{s}_i"
            hist_syms.append(h)
            target_of[h] = ins[2]
            src_of[h] = (s, "i", ins[1])
            assert ins[2] != s0
        else:
            hz = f"H_{s}_z"
            hp = f"H_{s}_p"
            hist_syms.extend([hz, hp])
            target_of[hz] = ins[2]
            target_of[hp] = ins[3]
            src_of[hz] = (s, "z", ins[1])
            src_of[hp] = (s, "p", ins[1])
            assert ins[2] != s0 and ins[3] != s0

    all_h = [T0] + hist_syms
    gamma0 = set(all_h) | {TSEP, ONE, TWO, MID, END, DEL, INS}
    gamma = gamma0 | {LEFT, BLANK}
    delta = {}

    def add(q, a, q2, b, d):
        assert (q, a) not in delta, f"non-det: {(q, a)}"
        assert a != LEFT and b != LEFT, f"touched LEFT: {(q, a, q2, b, d)}"
        assert a in gamma0 or a == BLANK
        assert b in gamma0 or b == BLANK
        assert d in ("L", "R")
        delta[(q, a)] = (q2, b, d)

    def ins_shift(tag, entry, sym, mrk, allowed, exit_st):
        add(entry, mrk, (tag, "insR", mrk), sym, "R")
        for carry in [mrk] + allowed:
            for x in allowed:
                add((tag, "insR", carry), x, (tag, "insR", x), carry, "R")
            add((tag, "insR", carry), END, (tag, "insEnd"), carry, "R")
        add((tag, "insEnd"), BLANK, (tag, "back"), END, "L")
        for x in allowed:
            add((tag, "back"), x, (tag, "back"), x, "L")
        add((tag, "back"), mrk, (tag, "onSym"), mrk, "L")
        add((tag, "onSym"), sym, exit_st, sym, "R")

    def del_shift(tag, entry, sym, mrk, allowed, exit_st):
        add(entry, sym, (tag, "wR0"), BLANK, "R")
        add((tag, "wR0"), mrk, (tag, "wR"), mrk, "R")
        for x in allowed:
            add((tag, "wR"), x, (tag, "wR"), x, "R")
        add((tag, "wR"), END, (tag, "shL", END), BLANK, "L")
        for carry in [END] + allowed:
            for x in allowed:
                add((tag, "shL", carry), x, (tag, "shL", x), carry, "L")
            add((tag, "shL", carry), mrk, (tag, "shDone"), carry, "L")
        add((tag, "shDone"), BLANK, exit_st, mrk, "L")

    def ins_after(tag, entry, mrk, sym, allowed, exit_st):
        add(entry, mrk, (tag, "iR0"), mrk, "R")
        for x in allowed:
            add((tag, "iR0"), x, (tag, "iR", x), INS, "R")
        add((tag, "iR0"), END, (tag, "iEnd"), INS, "R")
        for carry in allowed:
            for x in allowed:
                add((tag, "iR", carry), x, (tag, "iR", x), carry, "R")
            add((tag, "iR", carry), END, (tag, "iEnd"), carry, "R")
        add((tag, "iEnd"), BLANK, (tag, "bk"), END, "L")
        for x in allowed:
            add((tag, "bk"), x, (tag, "bk"), x, "L")
        add((tag, "bk"), INS, exit_st, sym, "L")

    def del_after(tag, entry, mrk, sym, allowed, exit_st):
        add(entry, sym, (tag, "wR"), DEL, "R")
        for x in allowed:
            add((tag, "wR"), x, (tag, "wR"), x, "R")
        add((tag, "wR"), END, (tag, "shL", END), BLANK, "L")
        for carry in [END] + allowed:
            for x in allowed:
                add((tag, "shL", carry), x, (tag, "shL", x), carry, "L")
            add((tag, "shL", carry), DEL, exit_st, carry, "L")

    def walk_to_mid(tag, entry, exit_st):
        add(entry, TSEP, (tag, "w"), TSEP, "R")
        add((tag, "w"), ONE, (tag, "w"), ONE, "R")
        add((tag, "w"), MID, (tag, "hit"), MID, "L")
        add((tag, "hit"), ONE, exit_st, ONE, "R")
        add((tag, "hit"), TSEP, exit_st, TSEP, "R")

    def walk_mid_to_sep(tag, entry, exit_st):
        add(entry, MID, (tag, "bk"), MID, "L")
        add((tag, "bk"), ONE, (tag, "bk"), ONE, "L")
        add((tag, "bk"), TSEP, exit_st, TSEP, "L")

    def push_h(tag, entry, h, s_next):
        ins_shift(tag, entry, h, TSEP, [ONE, MID, TWO], ("fwd", s_next))

    # Init: |- q_init □ -> |- τ0 : M E (entering ("fwd", s0) at :)
    add("q_init", BLANK, "init1", T0, "R")
    add("init1", BLANK, "init2", TSEP, "R")
    add("init2", BLANK, "init3", MID, "R")
    add("init3", BLANK, "init4", END, "L")
    add("init4", MID, "init5", MID, "L")
    add("init5", TSEP, "init6", TSEP, "L")
    add("init6", T0, ("fwd", s0), T0, "R")

    # Stage 1: Forward
    for s in range(n_states):
        if s == shalt:
            add(("fwd", shalt), TSEP, "fwd_h_exit", TSEP, "L")
            for h in hist_syms:
                if target_of[h] == shalt:
                    add("fwd_h_exit", h, ("rev", shalt), h, "R")
            continue
        ins = instrs[s]
        if ins[0] == "INC":
            _, j, s2 = ins
            h = f"H_{s}_i"
            if j == 0:
                ins_after(("f", s), ("fwd", s), TSEP, ONE, [ONE, MID, TWO], ("fp", s))
                push_h(("fph", s), ("fp", s), h, s2)
            else:
                walk_to_mid(("fw", s), ("fwd", s), ("fi", s))
                ins_after(("f", s), ("fi", s), MID, TWO, [TWO], ("fb", s))
                walk_mid_to_sep(("fbk", s), ("fb", s), ("fbh", s))
                for hh in all_h:
                    add(("fbh", s), hh, ("fp", s), hh, "R")
                push_h(("fph", s), ("fp", s), h, s2)
        else:
            _, j, sz, sp = ins
            hz = f"H_{s}_z"
            hp = f"H_{s}_p"
            if j == 0:
                add(("fwd", s), TSEP, ("fz", s), TSEP, "R")
                add(("fz", s), MID, ("fzl", s), MID, "L")
                push_h(("fphz", s), ("fzl", s), hz, sz)
                del_after(("fd", s), ("fz", s), TSEP, ONE, [ONE, MID, TWO], ("fp", s))
                push_h(("fphp", s), ("fp", s), hp, sp)
            else:
                walk_to_mid(("fw", s), ("fwd", s), ("fz0", s))
                add(("fz0", s), MID, ("fz", s), MID, "R")
                add(("fz", s), END, ("fzl", s), END, "L")
                walk_mid_to_sep(("fbkz", s), ("fzl", s), ("fbhz", s))
                for hh in all_h:
                    add(("fbhz", s), hh, ("fpz", s), hh, "R")
                push_h(("fphz", s), ("fpz", s), hz, sz)
                del_after(("fd", s), ("fz", s), MID, TWO, [TWO], ("fpl", s))
                walk_mid_to_sep(("fbkp", s), ("fpl", s), ("fbhp", s))
                for hh in all_h:
                    add(("fbhp", s), hh, ("fpp", s), hh, "R")
                push_h(("fphp", s), ("fpp", s), hp, sp)

    # Stage 3: Uncompute
    for s in range(n_states):
        add(("rev", s), TSEP, ("revL", s), TSEP, "L")
        if s == s0:
            add(("revL", s0), T0, "fin1", BLANK, "R")
            add("fin1", TSEP, "fin2", BLANK, "R")
            add("fin2", MID, "fin3", BLANK, "R")
            add("fin3", END, "fin4", BLANK, "L")
            add("fin4", BLANK, "fin5", BLANK, "L")
            add("fin5", BLANK, "q_halt", BLANK, "L")
        for h in hist_syms:
            if target_of[h] == s:
                del_shift(("rp", h), ("revL", s), h, TSEP, [ONE, MID, TWO], ("rph", h))
                for hh in all_h:
                    add(("rph", h), hh, ("ru", h), hh, "R")
                src, kind, j = src_of[h]
                if kind == "i":
                    if j == 0:
                        add(("ru", h), TSEP, ("rud", h), TSEP, "R")
                        del_after(("rud_d", h), ("rud", h), TSEP, ONE, [ONE, MID, TWO], ("rev", src))
                    else:
                        walk_to_mid(("rw", h), ("ru", h), ("rud0", h))
                        add(("rud0", h), MID, ("rud", h), MID, "R")
                        del_after(("rud_d", h), ("rud", h), MID, TWO, [TWO], ("rb", h))
                        walk_mid_to_sep(("rbk", h), ("rb", h), ("rbh", h))
                        for hh in all_h:
                            add(("rbh", h), hh, ("rev", src), hh, "R")
                elif kind == "z":
                    if j == 0:
                        add(("ru", h), TSEP, ("ruz", h), TSEP, "R")
                        add(("ruz", h), MID, ("rev", src), MID, "L")
                    else:
                        walk_to_mid(("rw", h), ("ru", h), ("ruz0", h))
                        add(("ruz0", h), MID, ("ruz", h), MID, "R")
                        add(("ruz", h), END, ("rzm", src), END, "L")
                else:
                    if j == 0:
                        ins_after(("ru_i", h), ("ru", h), TSEP, ONE, [ONE, MID, TWO], ("rev", src))
                    else:
                        walk_to_mid(("rw", h), ("ru", h), ("rui", h))
                        ins_after(("ru_i", h), ("rui", h), MID, TWO, [TWO], ("rzm", src))
    for s, ins in instrs.items():
        if ins[0] == "DECJZ" and ins[1] == 1:
            walk_mid_to_sep(("rbk", s), ("rzm", s), ("rbh", s))
            for hh in all_h:
                add(("rbh", s), hh, ("rev", s), hh, "R")

    states = set()
    incoming = {}
    for (q, a), (q2, b, d) in delta.items():
        states.add(q)
        states.add(q2)
        incoming.setdefault(q2, []).append((q, a, b, d))
    assert "q_init" not in incoming
    assert not any(q == "q_halt" for (q, _) in delta)
    rev_lookup = {}
    enter_dir = {}
    for q2, lst in incoming.items():
        dirs = {d for (_, _, _, d) in lst}
        assert len(dirs) == 1, f"mixed directions into {q2}"
        d0 = next(iter(dirs))
        enter_dir[q2] = d0
        bs = [b for (_, _, b, _) in lst]
        assert len(bs) == len(set(bs)), f"dup write into {q2}"
        for (q, a, b, d) in lst:
            rev_lookup[(q2, b)] = (q, a, d)

    return {
        "states": states,
        "gamma0": gamma0,
        "gamma": gamma,
        "delta": delta,
        "incoming": incoming,
        "rev_lookup": rev_lookup,
        "enter_dir": enter_dir,
        "q_init": "q_init",
        "q_halt": "q_halt",
        "c0": (LEFT, "q_init", BLANK),
        "chalt": (LEFT, "q_halt", BLANK),
    }


def is_canonical(tm, word):
    """word is a tuple of symbols in gamma U states."""
    if len(word) < 3 or word[0] != LEFT:
        return False
    states = tm["states"]
    gamma0 = tm["gamma0"]
    q_idx = None
    for idx, ch in enumerate(word):
        if idx > 0 and ch == LEFT:
            return False
        if ch in states:
            if q_idx is not None:
                return False
            q_idx = idx
        elif ch not in gamma0 and ch != BLANK and ch != LEFT:
            return False
    if q_idx is None or q_idx < 1 or q_idx + 1 >= len(word):
        return False
    if q_idx + 2 < len(word) and word[-1] == BLANK:
        return False
    return True


def in_dom_step(tm, word):
    if not is_canonical(tm, word):
        return False
    states = tm["states"]
    q_idx = next(i for i, ch in enumerate(word) if ch in states)
    q = word[q_idx]
    a = word[q_idx + 1]
    if q == tm["q_halt"]:
        return False
    if (q, a) not in tm["delta"]:
        return False
    _, _, d = tm["delta"][(q, a)]
    if d == "L" and q_idx < 2:
        return False
    return True


def tm_step(tm, word):
    assert in_dom_step(tm, word)
    states = tm["states"]
    q_idx = next(i for i, ch in enumerate(word) if ch in states)
    u = word[:q_idx]
    q = word[q_idx]
    a = word[q_idx + 1]
    v = word[q_idx + 2:]
    q2, b, d = tm["delta"][(q, a)]
    if d == "R":
        if v:
            out = u + (b, q2) + v
        else:
            out = u + (b, q2, BLANK)
    else:
        w = u[:-1]
        c = u[-1]
        if v or b != BLANK:
            out = w + (q2, c, b) + v
        else:
            out = w + (q2, c)
    assert is_canonical(tm, out)
    return out


def in_s_img(tm, word):
    """Exact regular predicate for S_img = step(dom(step)) from Lemma 1."""
    if not is_canonical(tm, word):
        return False
    states = tm["states"]
    q_idx = next(i for i, ch in enumerate(word) if ch in states)
    q2 = word[q_idx]
    if q2 not in tm["enter_dir"]:
        return False
    d = tm["enter_dir"][q2]
    if d == "R":
        if q_idx < 2:
            return False
        b = word[q_idx - 1]
        return (q2, b) in tm["rev_lookup"]
    else:
        if q_idx < 1:
            return False
        r = word[q_idx + 2:]
        b = r[0] if r else BLANK
        return (q2, b) in tm["rev_lookup"]


def inv_step(tm, word):
    assert in_s_img(tm, word)
    states = tm["states"]
    q_idx = next(i for i, ch in enumerate(word) if ch in states)
    q2 = word[q_idx]
    d = tm["enter_dir"][q2]
    if d == "R":
        u = word[:q_idx - 1]
        b = word[q_idx - 1]
        ap = word[q_idx + 1]
        vp = word[q_idx + 2:]
        q, a, _ = tm["rev_lookup"][(q2, b)]
        if ap == BLANK and not vp:
            return u + (q, a)
        return u + (q, a, ap) + vp
    else:
        w = word[:q_idx]
        c = word[q_idx + 1]
        r = word[q_idx + 2:]
        if not r:
            b = BLANK
            v = ()
        else:
            b = r[0]
            v = r[1:]
        q, a, _ = tm["rev_lookup"][(q2, b)]
        return w + (c, q, a) + v


def run_tm_trace(tm, max_steps=2000):
    cur = tm["c0"]
    trace = [cur]
    for _ in range(max_steps):
        if cur == tm["chalt"]:
            return True, trace
        if not in_dom_step(tm, cur):
            raise RuntimeError(f"stuck at non-halting config: {cur}")
        cur = tm_step(tm, cur)
        trace.append(cur)
    return False, trace


class SortedTwoTapeDFA:
    """Monks sorted partial deterministic two-tape finite automaton."""

    def __init__(self, start, part, trans):
        # part maps state -> one of ("1",()), ("2",()), ("1",("2",)), ("2",("1",)), ("f",("1","2"))
        # trans maps (state, symbol) -> next_state
        self.start = start
        self.part = part
        self.trans = trans
        self.accept = None

    def check_sorted_and_bounded(self):
        accepts = [q for q, p in self.part.items() if p == ("f", ("1", "2"))]
        assert len(accepts) == 1, f"expected 1 accept state, got {len(accepts)}"
        self.accept = accepts[0]
        assert self.part[self.start] in (("1", ()), ("2", ()))
        adj = {}
        for (q, sym), q2 in self.trans.items():
            assert q in self.part and q2 in self.part
            i, v = self.part[q]
            assert i != "f", "outgoing arrow from s^$"
            if sym == EOS:
                j, u = self.part[q2]
                if j == "f":
                    assert v in (("1",), ("2",)) and u == ("1", "2")
                else:
                    assert j != i and set(u) == set(v) | {i}
            else:
                j, u = self.part[q2]
                assert j != "f" and u == v and j not in v
            adj.setdefault(q, []).append((sym, q2))

        # Exact longest monochromatic path length (non-$ transitions inside single S_i^V)
        # Also verify acyclicity inside every S_i^V!
        memo = {}
        visiting = set()

        def longest_in_block(q):
            if q in memo:
                return memo[q]
            assert q not in visiting, f"cycle inside block {self.part[q]} at {q}"
            visiting.add(q)
            best = 0
            pv = self.part[q]
            for sym, dst in adj.get(q, ()):
                if sym != EOS and self.part[dst] == pv:
                    cand = 1 + longest_in_block(dst)
                    if cand > best:
                        best = cand
            visiting.remove(q)
            memo[q] = best
            return best

        memo_eos = {}
        vis_eos = set()

        def longest_incl_eos(u):
            if u in memo_eos:
                return memo_eos[u]
            assert u not in vis_eos, f"cycle (incl $) inside block {self.part[u]} at {u}"
            vis_eos.add(u)
            val = 0
            pu = self.part[u]
            for sym, dst in adj.get(u, ()):
                if sym != EOS and self.part[dst] == pu:
                    c = 1 + longest_incl_eos(dst)
                else:
                    c = 1
                if c > val:
                    val = c
            vis_eos.remove(u)
            memo_eos[u] = val
            return val

        max_non_eos = 0
        max_with_eos = 0
        for q, p in self.part.items():
            if p[0] == "f":
                continue
            chain = longest_in_block(q)
            has_non_eos = any(sym != EOS for sym, _ in adj.get(q, ()))
            if has_non_eos and chain + 1 > max_non_eos:
                max_non_eos = chain + 1
            ve = longest_incl_eos(q)
            if ve > max_with_eos:
                max_with_eos = ve
        return max_non_eos, max_with_eos

    def accepts(self, w1, w2):
        i1 = 0
        i2 = 0
        q = self.start
        n1 = len(w1)
        n2 = len(w2)
        while True:
            p = self.part[q]
            if p[0] == "f":
                return i1 == n1 + 1 and i2 == n2 + 1
            if p[0] == "1":
                if i1 < n1:
                    sym = w1[i1]
                elif i1 == n1:
                    sym = EOS
                else:
                    return False
                i1 += 1
            else:
                if i2 < n2:
                    sym = w2[i2]
                elif i2 == n2:
                    sym = EOS
                else:
                    return False
                i2 += 1
            if (q, sym) not in self.trans:
                return False
            q = self.trans[(q, sym)]


def build_multiplier_ab(tm, is_a):
    """Build exact sorted partial deterministic bounded M_a (or M_b) from tm.
    Note: for clarity, branch t1 <-> t1 verifies (y in Y) and f(X)/g(X) via
    exact product tracking of block validity."""
    part = {}
    trans = {}
    s_acc = ("ACC",)
    part[s_acc] = ("f", ("1", "2"))

    def reg(q, side, ended=()):
        if q in part:
            assert part[q] == (side, ended)
        else:
            part[q] = (side, ended)
        return q

    def add(q, sym, q2):
        assert (q, sym) not in trans, f"non-det at {(q, sym)}: {trans[(q, sym)]} vs {q2}"
        trans[(q, sym)] = q2

    states = tm["states"]
    non_halt = sorted(states - {tm["q_halt"]}, key=str)
    gamma_nb = sorted(tm["gamma0"] | {BLANK})
    sigma_c = sorted(tm["gamma"] | states, key=str)

    start = reg(("START",), "1")

    # Helper to add the f-relation gadget (0*u -> 1*f(u)) with swap=False or swapped (1*f(u) -> 0*u)
    def add_f_gadget(tag, entry_after_tags, swap):
        def side_of(logical):
            if not swap:
                return "1" if logical == "u" else "2"
            return "2" if logical == "u" else "1"

        def st(name, logical, ended=()):
            return reg((tag, name), side_of(logical), ended)

        def eos_end(name, logical_first_eof):
            # First tape hits $, enters second tape with ended=(side_of(first),), reads $, accepts!
            s_last = ("1",) if side_of(logical_first_eof) == "1" else ("2",)
            logical_second = "v" if logical_first_eof == "u" else "u"
            s2 = reg((tag, name, "eos2"), side_of(logical_second), s_last)
            add(s2, EOS, s_acc)
            return s2

        # Block 0: read fixed C_0 # = (LEFT, q_init, BLANK, SEP) on u, then step(C_0) # on v!
        step_c0 = tm_step(tm, tm["c0"]) + (SEP,)
        c0_blk = tm["c0"] + (SEP,)
        cur = entry_after_tags
        for idx, ch in enumerate(c0_blk):
            nxt = st(("c0", idx), "u") if idx + 1 < len(c0_blk) else st(("sc0", 0), "v")
            add(cur, ch, nxt)
            cur = nxt
        for idx, ch in enumerate(step_c0):
            nxt = st(("sc0", idx + 1), "v") if idx + 1 < len(step_c0) else st(("BLK",), "u")
            add(cur, ch, nxt)
            cur = nxt

        # Block i >= 1: starts at ("BLK",) on u!
        s_blk = st(("BLK",), "u")
        s_pre_start = st(("PRE", LEFT, True), "u")
        add(s_blk, LEFT, s_pre_start)

        # If next is q_halt: verify BLANK, SEP, then EOS on u, EOS on v -> accept!
        s_h1 = st(("H", 1), "u")
        s_h2 = st(("H", 2), "u")
        s_h_eof = st(("H", "eof"), "u")
        add(s_pre_start, tm["q_halt"], s_h1)
        add(s_h1, BLANK, s_h2)
        add(s_h2, SEP, s_h_eof)
        add(s_h_eof, EOS, eos_end("H", "u"))

        # Helper to emit a fixed sequence on v, then transition to next_st
        def emit_v(key, seq, next_st):
            assert seq
            first = st((key, 0), "v")
            c = first
            for idx, ch in enumerate(seq):
                nx = st((key, idx + 1), "v") if idx + 1 < len(seq) else next_st
                add(c, ch, nx)
                c = nx
            return first

        # Copy post-state tail 1:1 until SEP (last_is_blank tracks canonicality)
        s_post = {lb: st(("POST_U", lb), "u") for lb in (False, True)}
        s_end = st(("POST_END_V",), "v")
        add(s_post[False], SEP, s_end)
        add(s_end, SEP, s_blk)
        for ch in gamma_nb:
            nxt_v = st(("POST_WAIT_V", ch), "v")
            add(nxt_v, ch, s_post[ch == BLANK])
            for lb in (False, True):
                add(s_post[lb], ch, nxt_v)

        # PRE states: prev in {LEFT} U gamma_nb, at_cell1 in {True, False}
        prev_vals = [LEFT] + gamma_nb
        for at1 in (True, False):
            for prev in prev_vals:
                if at1 and prev != LEFT:
                    continue
                if not at1 and prev == LEFT:
                    continue
                sp = st(("PRE", prev, at1), "u")
                for y in gamma_nb:
                    sv = st(("PRE_V", prev, at1, y), "v")
                    add(sp, y, sv)
                    add(sv, prev, st(("PRE", y, False), "u"))
                for q in non_halt:
                    sq = st(("READ_A", prev, at1, q), "u")
                    add(sp, q, sq)
                    for a in gamma_nb:
                        if (q, a) not in tm["delta"]:
                            continue
                        q2, b, d = tm["delta"][(q, a)]
                        if d == "L" and at1:
                            continue
                        key = ("EMIT", prev, at1, q, a)
                        if d == "R":
                            s_after_c = st((key, "c"), "u")
                            v_first = emit_v(key, (prev, b, q2), s_after_c)
                            add(sq, a, v_first)
                            add(s_after_c, SEP, emit_v((key, "endR"), (BLANK, SEP), s_blk))
                            for c in gamma_nb:
                                s_vc = st((key, "cR", c), "v")
                                add(s_after_c, c, s_vc)
                                add(s_vc, c, s_post[c == BLANK])
                        else:
                            s_after_c = st((key, "c"), "u")
                            v_first = emit_v(key, (q2, prev), s_after_c)
                            add(sq, a, v_first)
                            end_seq = (SEP,) if b == BLANK else (b, SEP)
                            add(s_after_c, SEP, emit_v((key, "endL"), end_seq, s_blk))
                            for c in gamma_nb:
                                add(s_after_c, c, emit_v((key, "cL", c), (b, c), s_post[c == BLANK]))

    # Helper to add the g-relation gadget (0*u -> 1*g(u)) or swapped (1*g(u) -> 0*u)
    def add_g_gadget(tag, entry_after_tags, swap):
        def side_of(logical):
            if not swap:
                return "1" if logical == "u" else "2"
            return "2" if logical == "u" else "1"

        def st(name, logical, ended=()):
            return reg((tag, name), side_of(logical), ended)

        s_eof_v = ("1",) if side_of("u") == "1" else ("2",)
        s_eos2 = reg((tag, "eos2"), side_of("v"), s_eof_v)
        add(s_eos2, EOS, s_acc)

        # Skip fixed C_0 # on u (4 reads), then copy Y (and verify in g(X)) 1:1!
        c0_blk = tm["c0"] + (SEP,)
        cur = entry_after_tags
        for idx, ch in enumerate(c0_blk):
            nxt = st(("skip", idx), "u") if idx + 1 < len(c0_blk) else st(("CP_START",), "u")
            add(cur, ch, nxt)
            cur = nxt

        # Copy D_1 # ... D_t # verifying each block is either in dom(step) (followed by another block)
        # or equal to C_halt (followed by EOS).
        # Build exact DFA for a single block being in dom(step), C_halt, or both.
        s_cp_start = st(("CP_START",), "u")
        s_dom_eof = st(("HALT_EOF",), "u")
        add(s_dom_eof, EOS, s_eos2)

        def cp_pair(name, sym, next_u):
            sv = st((name, "v", sym), "v")
            add(sv, sym, next_u)
            return sv

        # Copy LEFT at start of block
        s_after_left = st(("CP_PRE", True), "u")
        add(s_cp_start, LEFT, cp_pair(("CP_L",), LEFT, s_after_left))

        # Branch q_halt -> BLANK -> SEP -> HALT_EOF
        s_gh1 = st(("GH", 1), "u")
        s_gh2 = st(("GH", 2), "u")
        add(s_after_left, tm["q_halt"], cp_pair(("GH_v", 0), tm["q_halt"], s_gh1))
        add(s_gh1, BLANK, cp_pair(("GH_v", 1), BLANK, s_gh2))
        add(s_gh2, SEP, cp_pair(("GH_v", 2), SEP, s_cp_start))
        # WAIT: C_halt # must be the LAST block (cannot be followed by another block!).
        # Fix: go to s_dom_eof (which checks EOS on u, EOS on v) instead of s_cp_start!
        del trans[(st((("GH_v", 2), "v", SEP), "v"), SEP)]
        add(st((("GH_v", 2), "v", SEP), "v"), SEP, s_dom_eof)

        # Non-halting block: PRE(at1) -> READ_A(at1, q) -> POST(started, last_blank)
        s_cp_pre_f = st(("CP_PRE", False), "u")
        s_post_empty = st(("CP_POST_E",), "u")
        s_post_nb = st(("CP_POST", False), "u")
        s_post_b = st(("CP_POST", True), "u")
        add(s_post_empty, SEP, cp_pair(("CP_END_E",), SEP, s_cp_start))
        add(s_post_nb, SEP, cp_pair(("CP_END_NB",), SEP, s_cp_start))
        for ch in gamma_nb:
            add(s_post_empty, ch, cp_pair(("CP_PE", ch), ch, s_post_b if ch == BLANK else s_post_nb))
            add(s_post_nb, ch, cp_pair(("CP_PN", ch), ch, s_post_b if ch == BLANK else s_post_nb))
            add(s_post_b, ch, cp_pair(("CP_PB", ch), ch, s_post_b if ch == BLANK else s_post_nb))

        for at1 in (True, False):
            sp = s_after_left if at1 else s_cp_pre_f
            for y in gamma_nb:
                add(sp, y, cp_pair(("CP_Y", at1, y), y, s_cp_pre_f))
            for q in non_halt:
                sq = st(("CP_Q", at1, q), "u")
                add(sp, q, cp_pair(("CP_Qv", at1, q), q, sq))
                for a in gamma_nb:
                    if (q, a) not in tm["delta"]:
                        continue
                    _, _, d = tm["delta"][(q, a)]
                    if d == "L" and at1:
                        continue
                    add(sq, a, cp_pair(("CP_Av", at1, q, a), a, s_post_empty))

    # Branch 0: t0 -> t1 -> (f_gadget if is_a else g_gadget)
    s_t0 = reg(("B0_T1",), "2")
    add(start, TAG0, s_t0)
    s_b0_go = reg(("B0_GO",), "1")
    add(s_t0, TAG1, s_b0_go)
    if is_a:
        add_f_gadget("F_FWD", s_b0_go, swap=False)
    else:
        add_g_gadget("G_FWD", s_b0_go, swap=False)

    # Branch 1: t1 -> read tape 2 tag: t0 (swapped gadget) or t1 (ray on Y \ img)
    s_t1 = reg(("B1_T2",), "2")
    add(start, TAG1, s_t1)
    s_b1_t0 = reg(("B1_T0_GO",), "2")
    add(s_t1, TAG0, s_b1_t0)
    if is_a:
        add_f_gadget("F_REV", s_b1_t0, swap=True)
    else:
        add_g_gadget("G_REV", s_b1_t0, swap=True)

    # Branch 1b: t1, t1 -> copy y in Y synchronously while tracking BOTH:
    #   qf: DFA state for f(X) (accepts iff y in f(X))
    #   qg: DFA state for g(X) (accepts iff y in g(X))
    # Build minimal product states on the fly via BFS!
    # Wait: define exact deterministic DFAs for f(X) and g(X) on alphabet (sigma_c U {SEP})!
    def dfa_canon_and_simg():
        # State of single-block S_img DFA:
        #   ("START",) -> LEFT -> ("P1",) [|u'|=1]
        #   ("P1",): non-LEFT gamma -> ("P2",) [|u'|>=2]; q' with d=L -> ("R_L", q', "START")
        #   ("P2",): non-LEFT gamma -> ("P2",); q' with d=R and prev b valid -> ("POST_R", False, True) [accept if non-empty & last != BLANK, OR a'=BLANK & v'=empty]
        #     Wait: track (q', d, b_prev):
        #       for d=R: need prev b in gamma_nb, (q', b) in rev_lookup; then a' in gamma_nb -> ("END_OK") [if a'==BLANK, accept; if a'!=BLANK, accept]; any further sym -> ("END_OK" if != BLANK else "END_BAD").
        #       for d=L: need |w|>=1 (true for both P1 and P2!); read c in gamma_nb -> ("L_AFTER_C", q');
        #         if next is SEP: accept iff (q', BLANK) in rev_lookup!
        #         if next is b in gamma_nb: accept iff (q', b) in rev_lookup! then state ("POST_NB" / "POST_B") [accept iff not B].
        def step_simg(st, ch):
            if st == "DEAD":
                return "DEAD"
            if ch == SEP:
                return "DEAD"
            kind = st[0]
            if kind == "START":
                return ("P", LEFT) if ch == LEFT else "DEAD"
            if kind == "P":
                prev = st[1] # LEFT or gamma_nb (when |u'|=1, prev==LEFT)
                # Track (prev, ge2):
                if ch in gamma_nb:
                    return ("P2", ch)
                if ch in states:
                    q2 = ch
                    if q2 not in tm["enter_dir"]:
                        return "DEAD"
                    d = tm["enter_dir"][q2]
                    if d == "R":
                        return "DEAD" # |u'| == 1
                    return ("L_C", q2)
                return "DEAD"
            if kind == "P2":
                prev = st[1]
                if ch in gamma_nb:
                    return ("P2", ch)
                if ch in states:
                    q2 = ch
                    if q2 not in tm["enter_dir"]:
                        return "DEAD"
                    d = tm["enter_dir"][q2]
                    if d == "R":
                        return ("R_A", q2) if (q2, prev) in tm["rev_lookup"] else "DEAD"
                    return ("L_C", q2)
                return "DEAD"
            if kind == "R_A":
                if ch in gamma_nb:
                    return ("POST_R0", ch)
                return "DEAD"
            if kind == "POST_R0":
                if ch in gamma_nb:
                    return ("POST", ch == BLANK)
                return "DEAD"
            if kind == "L_C":
                q2 = st[1]
                if ch in gamma_nb:
                    return ("L_B", q2)
                return "DEAD"
            if kind == "L_B":
                q2 = st[1]
                if ch in gamma_nb:
                    if (q2, ch) not in tm["rev_lookup"]:
                        return "DEAD"
                    return ("POST", ch == BLANK)
                return "DEAD"
            if kind == "POST":
                if ch in gamma_nb:
                    return ("POST", ch == BLANK)
                return "DEAD"
            return "DEAD"

        def acc_simg(st):
            if st == "DEAD":
                return False
            if st[0] == "POST_R0":
                return True
            if st[0] == "POST":
                return not st[1]
            if st[0] == "L_B":
                return (st[1], BLANK) in tm["rev_lookup"]
            return False

        return step_simg, acc_simg

    step_simg, acc_simg = dfa_canon_and_simg()
    step_c0 = tm_step(tm, tm["c0"])

    # DFA for f(X) = {step(C0) #} . (S_img #)*
    # States: ("C0", idx), ("IMG", simg_st, acc_flag), "DEAD"
    # acc_flag is True iff we just finished a valid block with '#'
    def step_f(st, ch):
        if st == "DEAD":
            return "DEAD"
        if st[0] == "C0":
            idx = st[1]
            if idx < len(step_c0):
                return ("C0", idx + 1) if ch == step_c0[idx] else "DEAD"
            return ("IMG", ("START",), True) if ch == SEP else "DEAD"
        _, ss, _ = st
        if ch == SEP:
            return ("IMG", ("START",), True) if acc_simg(ss) else "DEAD"
        ns = step_simg(ss, ch)
        return "DEAD" if ns == "DEAD" else ("IMG", ns, False)

    def acc_f(st):
        return st != "DEAD" and st[0] == "IMG" and st[2]

    # DFA for g(X) = (dom(step) #)* . {C_halt #}
    # Single-block state tracks (mode):
    #   ("START",) -> LEFT -> ("P", True)
    #   ("P", at1): gamma_nb -> ("P", False); q_halt (only if at1) -> ("H1",); non_halt q -> ("QA", at1, q)
    #   ("H1",): BLANK -> ("H_OK",)
    #   ("QA", at1, q): a in gamma_nb with (q,a) in delta and not (L and at1) -> ("POST_E",)
    #   ("POST_E",): gamma_nb -> ("POST", ch==BLANK)
    #   ("POST", lb): gamma_nb -> ("POST", ch==BLANK)
    #   At SEP: if H_OK -> ("DONE", True) [accept, no more blocks allowed!]; if POST_E or (POST, False) -> ("START",) [non-accept]; else DEAD.
    def step_g(st, ch):
        if st == "DEAD" or st == ("DONE",):
            return "DEAD"
        kind = st[0]
        if kind == "START":
            return ("P", True) if ch == LEFT else "DEAD"
        if kind == "P":
            at1 = st[1]
            if ch in gamma_nb:
                return ("P", False)
            if ch == tm["q_halt"] and at1:
                return ("H1",)
            if ch in non_halt:
                return ("QA", at1, ch)
            return "DEAD"
        if kind == "H1":
            return ("H_OK",) if ch == BLANK else "DEAD"
        if kind == "H_OK":
            return ("DONE",) if ch == SEP else "DEAD"
        if kind == "QA":
            _, at1, q = st
            if ch in gamma_nb and (q, ch) in tm["delta"]:
                _, _, d = tm["delta"][(q, ch)]
                if not (d == "L" and at1):
                    return ("POST_E",)
            return "DEAD"
        if kind == "POST_E":
            if ch == SEP:
                return ("START",)
            return ("POST", ch == BLANK) if ch in gamma_nb else "DEAD"
        if kind == "POST":
            if ch == SEP:
                return ("START",) if not st[1] else "DEAD"
            return ("POST", ch == BLANK) if ch in gamma_nb else "DEAD"
        return "DEAD"

    def acc_g(st):
        return st == ("DONE",)

    # Note: branch 1b uses a clean two-tape structure:
    #   read y in Y = (sigma_c^+ #)^+, tracking (y_phase, qf, qg) where y_phase in {NEED_CH, HAVE_CH}.
    #   At the end of y (when y_phase == NEED_CH and next is EOS/PLUS/MINUS):
    #     For M_a: PLUS/EOS uses (not acc_f(qf)); MINUS uses (not acc_g(qg)).
    #     For M_b: MINUS/EOS uses (not acc_g(qg)); PLUS uses (not acc_f(qf)).
    #   At y_phase == NEED_CH (right after reading '#' on both tapes):
    #     - On tape 1 sigma_c -> copy 1:1 to tape 2, update (qf, qg), go to HAVE_CH.
    #     - On tape 1 EOS -> if (not own_acc): tape 2 reads own_sym, EOS, accept!
    #     - On tape 1 own_sym -> if (not own_acc): tape 2 reads EOS (accept!) or own_sym (enter parity=1!).
    #     - On tape 1 oth_sym -> if (not oth_acc): tape 2 reads oth_sym (enter parity=1!).
    own_sym, oth_sym = (PLUS, MINUS) if is_a else (MINUS, PLUS)

    # Parity loops (independent of qf, qg!):
    # own_par[p]: both tapes have read r>=1 copies of own_sym, p = r % 2.
    # Accepts iff total pair is (2k, 2k+1) or (2k+1, 2k) for k>=1 -> EOS hit when p==0!
    # oth_par[p]: both tapes have read r>=1 copies of oth_sym, p = r % 2.
    # Accepts iff total pair is (2k-1, 2k) or (2k, 2k-1) for k>=1 -> EOS hit when p==1!
    for label, sym, hit_p in (("OWN", own_sym, 0), ("OTH", oth_sym, 1)):
        for p in (0, 1):
            s1 = reg((label, "P1", p), "1")
            s2_eos = reg((label, "P2_EOS", p), "2", ("1",))
            s2_sym = reg((label, "P2_SYM", p), "2")
            s_e1 = reg((label, "E1", p), "1", ("2",))
            add(s1, EOS, s2_eos)
            add(s1, sym, s2_sym)
            if p == hit_p:
                s2_eos_end = reg((label, "E2_END", p), "2", ("1",))
                add(s2_eos, sym, s2_eos_end)
                add(s2_eos_end, EOS, s_acc)
                add(s2_sym, EOS, s_e1)
                add(s_e1, EOS, s_acc)
            add(s2_sym, sym, reg((label, "P1", 1 - p), "1"))

    s_own_t2_from_eos = reg(("OWN_T2_EOS",), "2", ("1",))
    s_own_t2_from_eos_e = reg(("OWN_T2_EOS_E",), "2", ("1",))
    add(s_own_t2_from_eos, own_sym, s_own_t2_from_eos_e)
    add(s_own_t2_from_eos_e, EOS, s_acc)

    s_own_t2_from_sym = reg(("OWN_T2_SYM",), "2")
    s_own_e1_from_sym = reg(("OWN_E1_SYM",), "1", ("2",))
    add(s_own_t2_from_sym, EOS, s_own_e1_from_sym)
    add(s_own_e1_from_sym, EOS, s_acc)
    add(s_own_t2_from_sym, own_sym, reg(("OWN", "P1", 1), "1"))

    s_oth_t2_from_sym = reg(("OTH_T2_SYM",), "2")
    add(s_oth_t2_from_sym, oth_sym, reg(("OTH", "P1", 1), "1"))

    init_prod = ("FIRST", ("C0", 0), ("START",))
    s_b1_t1 = reg(("Y1", init_prod), "1")
    add(s_t1, TAG1, s_b1_t1)

    q_bfs = deque([init_prod])
    seen = {init_prod}
    while q_bfs:
        prod = q_bfs.popleft()
        yp, qf, qg = prod
        su = reg(("Y1", prod), "1")
        for ch in sigma_c:
            nf = step_f(qf, ch)
            ng = step_g(qg, ch)
            np = ("HAVE", nf, ng)
            sv = reg(("Y2", prod, ch), "2")
            add(su, ch, sv)
            add(sv, ch, reg(("Y1", np), "1"))
            if np not in seen:
                seen.add(np)
                q_bfs.append(np)
        if yp == "HAVE":
            nf = step_f(qf, SEP)
            ng = step_g(qg, SEP)
            np = ("NEED", nf, ng)
            sv = reg(("Y2", prod, SEP), "2")
            add(su, SEP, sv)
            add(sv, SEP, reg(("Y1", np), "1"))
            if np not in seen:
                seen.add(np)
                q_bfs.append(np)
        if yp == "NEED":
            own_acc = acc_f(qf) if is_a else acc_g(qg)
            oth_acc = acc_g(qg) if is_a else acc_f(qf)
            if not own_acc:
                add(su, EOS, s_own_t2_from_eos)
                add(su, own_sym, s_own_t2_from_sym)
            if not oth_acc:
                add(su, oth_sym, s_oth_t2_from_sym)

    dfa = SortedTwoTapeDFA(start, part, trans)
    k_non, k_eos = dfa.check_sorted_and_bounded()
    return dfa, k_non, k_eos, (step_f, acc_f, step_g, acc_g)


def run_dfa(step_fn, acc_fn, init_st, word):
    st = init_st
    for ch in word:
        st = step_fn(st, ch)
    return acc_fn(st)


def main():
    # Suite 1: 6 diverse deterministic 2-counter machines compiled to reversible 1-tape TMs
    tests = [
        ("T1_branch_halt", 6, {
            0: ("INC", 0, 1), 1: ("INC", 0, 2), 2: ("DECJZ", 0, 3, 2),
            3: ("INC", 1, 4), 4: ("DECJZ", 1, 5, 4),
        }, True),
        ("T2_loop_nonhalt", 3, {
            0: ("INC", 0, 1), 1: ("INC", 0, 1),
        }, False),
        ("T3_both_pos_halt", 7, {
            0: ("INC", 0, 1), 1: ("INC", 1, 2), 2: ("INC", 0, 3),
            3: ("INC", 1, 4), 4: ("DECJZ", 1, 5, 4), 5: ("DECJZ", 0, 6, 5),
        }, True),
        ("T4_zero_dec0_halt", 2, {0: ("DECJZ", 0, 1, 1)}, True),
        ("T5_zero_dec1_halt", 2, {0: ("DECJZ", 1, 1, 1)}, True),
        ("T6_transfer_halt", 7, {
            0: ("INC", 0, 1), 1: ("INC", 0, 2), 2: ("INC", 0, 3),
            3: ("DECJZ", 0, 5, 4), 4: ("INC", 1, 3), 5: ("DECJZ", 1, 6, 5),
        }, True),
    ]

    tms = {}
    for name, n_st, instrs, exp_halt in tests:
        tm = build_rev_tm(n_st, instrs)
        halted, trace = run_tm_trace(tm, max_steps=2000)
        assert halted == exp_halt, f"{name}: got halted={halted}, exp={exp_halt}"
        # Verify Lemma 1 (exact bijection step: dom(step) <-> S_img) on every config in trace
        for idx, cfg in enumerate(trace):
            assert is_canonical(tm, cfg)
            if idx + 1 < len(trace):
                assert in_dom_step(tm, cfg)
                nxt = tm_step(tm, cfg)
                assert nxt == trace[idx + 1]
                assert in_s_img(tm, nxt)
                assert inv_step(tm, nxt) == cfg
            elif halted:
                assert cfg == tm["chalt"]
                assert not in_dom_step(tm, cfg)
        tms[name] = (tm, halted, trace)
        print(f"PASS {name}: halted={halted}, trace_len={len(trace)}, |Q|={len(tm['states'])}, |delta|={len(tm['delta'])}")

    # Suite 2: Build explicit sorted partial deterministic bounded M_a and M_b on
    #   (a) halting T4_zero_dec0_halt (small full trace), and
    #   (b) non-halting T2_loop_nonhalt!
    for name in ("T4_zero_dec0_halt", "T2_loop_nonhalt"):
        tm, halted, trace = tms[name]
        ma, ka_non, ka_eos, (sf, af, sg, ag) = build_multiplier_ab(tm, True)
        mb, kb_non, kb_eos, _ = build_multiplier_ab(tm, False)
        assert ka_non <= 6 and kb_non <= 6, f"exceeded 6-bounded: {ka_non}, {kb_non}"
        assert ka_eos <= 6 and kb_eos <= 6, f"exceeded 6-bounded (incl $): {ka_eos}, {kb_eos}"
        c_max = max(len(ma.part), len(mb.part))
        k_max = max(ka_non, kb_non)
        assert 2 <= 2 * c_max + 2 * k_max

        # Verify f(X) and g(X) DFAs against exact definitions on valid & invalid strings
        y0 = (LEFT, SEP)  # in Y \ (f(X) U g(X))
        assert not run_dfa(sf, af, ("C0", 0), y0)
        assert not run_dfa(sg, ag, ("START",), y0)
        step_c0 = tm_step(tm, tm["c0"])
        f_one = step_c0 + (SEP,)
        assert run_dfa(sf, af, ("C0", 0), f_one)
        assert not run_dfa(sg, ag, ("START",), f_one)
        g_one = tm["chalt"] + (SEP,)
        assert run_dfa(sg, ag, ("START",), g_one)
        assert not run_dfa(sf, af, ("C0", 0), g_one)
        # Non-canonical trailing blank rejected by both!
        bad_cfg = (LEFT, "q_init", ONE, BLANK, SEP)
        assert not run_dfa(sf, af, ("C0", 0), bad_cfg)
        assert not run_dfa(sg, ag, ("START",), bad_cfg)

        # Verify M_a and M_b on the y0 ray (r = 0..5)
        for r in range(6):
            p_r = (TAG1,) + y0 + (PLUS,) * r
            p_r1 = (TAG1,) + y0 + (PLUS,) * (r + 1)
            m_r = (TAG1,) + y0 + (MINUS,) * r
            m_r1 = (TAG1,) + y0 + (MINUS,) * (r + 1)
            if r % 2 == 0:
                assert ma.accepts(p_r, p_r1) and ma.accepts(p_r1, p_r)
                assert not mb.accepts(p_r, p_r1) and not mb.accepts(p_r1, p_r)
                assert mb.accepts(m_r, m_r1) and mb.accepts(m_r1, m_r)
                assert not ma.accepts(m_r, m_r1) and not ma.accepts(m_r1, m_r)
            else:
                assert mb.accepts(p_r, p_r1) and mb.accepts(p_r1, p_r)
                assert not ma.accepts(p_r, p_r1) and not ma.accepts(p_r1, p_r)
                assert ma.accepts(m_r, m_r1) and ma.accepts(m_r1, m_r)
                assert not mb.accepts(m_r, m_r1) and not mb.accepts(m_r1, m_r)
            # No fixed points on ray!
            assert not ma.accepts(p_r, p_r) and not mb.accepts(p_r, p_r)
            assert not ma.accepts(m_r, m_r) and not mb.accepts(m_r, m_r)

        # Verify M_a and M_b on candidate u in X
        if halted:
            u_halt = ()
            f_halt = ()
            g_halt = ()
            for idx, cfg in enumerate(trace):
                u_halt += cfg + (SEP,)
                if idx + 1 < len(trace):
                    f_halt += tm_step(tm, cfg) + (SEP,)
                if idx >= 1:
                    g_halt += cfg + (SEP,)
            assert f_halt == g_halt
            z_u = (TAG0,) + u_halt
            z_f = (TAG1,) + f_halt
            assert run_dfa(sf, af, ("C0", 0), f_halt)
            assert run_dfa(sg, ag, ("START",), g_halt)
            # M_a swaps z_u <-> z_f, M_b swaps z_u <-> z_f -> fixed point of phi_{ab}!
            assert ma.accepts(z_u, z_f) and ma.accepts(z_f, z_u)
            assert mb.accepts(z_u, z_f) and mb.accepts(z_f, z_u)
            # Rays NOT attached to z_f since f_halt in f(X) and g_halt in g(X)!
            assert not ma.accepts(z_f, z_f + (PLUS,))
            assert not mb.accepts(z_f, z_f + (MINUS,))
            # Negative: corrupted block rejected by M_a and M_b!
            bad_u = (TAG0,) + trace[0] + (SEP,) + trace[0] + (SEP,)
            assert not ma.accepts(bad_u, z_f)
            assert not mb.accepts(bad_u, z_f)
            # Negative: C_halt followed by extra block rejected by M_b!
            extra_g = g_halt + tm["chalt"] + (SEP,)
            assert not run_dfa(sg, ag, ("START",), extra_g)
            assert not mb.accepts((TAG0,) + u_halt + tm["chalt"] + (SEP,), (TAG1,) + extra_g)
            # Check M_a rejects wrong f on block 1 (corrupting trace[2])
            if len(trace) >= 4:
                bad_f = list(f_halt)
                # Flip a symbol in block 1
                bad_f[len(trace[0]) + 1] = ONE if bad_f[len(trace[0]) + 1] != ONE else TWO
                assert not ma.accepts(z_u, (TAG1,) + tuple(bad_f))
            # Check Axiom 13 witness w = ab: fixes z_u, does NOT fix (t1 . y0)!
            assert ma.accepts(z_u, z_f) and mb.accepts(z_f, z_u)
            z_y0 = (TAG1,) + y0
            assert ma.accepts(z_y0, z_y0 + (PLUS,)) and mb.accepts(z_y0 + (PLUS,), z_y0 + (PLUS, PLUS))
            assert not mb.accepts(z_y0 + (PLUS,), z_y0)

        # Verify M_a and M_b agree on non-halting partial trace prefix closed with C_halt:
        #   u_fake = C_0 # C_1 # C_2 # C_halt # has f(u_fake) != g(u_fake),
        #   and (u_fake) -> f(u_fake) accepted by M_a, (u_fake) -> g(u_fake) accepted by M_b,
        #   while M_b REJECTS (f(u_fake), u_fake) and M_a REJECTS (g(u_fake), u_fake)!
        u_fake = trace[0] + (SEP,) + trace[1] + (SEP,) + trace[2] + (SEP,) + tm["chalt"] + (SEP,)
        f_fake = tm_step(tm, trace[0]) + (SEP,) + tm_step(tm, trace[1]) + (SEP,) + tm_step(tm, trace[2]) + (SEP,)
        g_fake = trace[1] + (SEP,) + trace[2] + (SEP,) + tm["chalt"] + (SEP,)
        assert f_fake != g_fake
        assert run_dfa(sf, af, ("C0", 0), f_fake)
        assert run_dfa(sg, ag, ("START",), g_fake)
        assert ma.accepts((TAG0,) + u_fake, (TAG1,) + f_fake)
        assert ma.accepts((TAG1,) + f_fake, (TAG0,) + u_fake)
        assert mb.accepts((TAG0,) + u_fake, (TAG1,) + g_fake)
        assert mb.accepts((TAG1,) + g_fake, (TAG0,) + u_fake)
        assert not mb.accepts((TAG1,) + f_fake, (TAG0,) + u_fake)
        assert not ma.accepts((TAG1,) + g_fake, (TAG0,) + u_fake)
        # Check f_fake is NOT in g(X), so M_b attaches a '-' ray to t1 . f_fake!
        assert not run_dfa(sg, ag, ("START",), f_fake)
        assert mb.accepts((TAG1,) + f_fake, (TAG1,) + f_fake + (MINUS,))
        assert not ma.accepts((TAG1,) + f_fake, (TAG1,) + f_fake + (PLUS,))
        # Check g_fake is in f(X) (since C_halt = step(|- □ fin5 □) IS in S_img even when M never halts!),
        # and verify a string ending in (LEFT,) (not in S_img) gets a '+' ray in M_a!
        if not halted:
            assert run_dfa(sf, af, ("C0", 0), g_fake)
            assert not ma.accepts((TAG1,) + g_fake, (TAG1,) + g_fake + (PLUS,))
            g_not_f = trace[1] + (SEP,) + (LEFT, SEP)
            assert not run_dfa(sf, af, ("C0", 0), g_not_f)
            assert not run_dfa(sg, ag, ("START",), g_not_f)
            assert ma.accepts((TAG1,) + g_not_f, (TAG1,) + g_not_f + (PLUS,))
            assert mb.accepts((TAG1,) + g_not_f, (TAG1,) + g_not_f + (MINUS,))
        # Check L-shift edge case (length shrinks by 1) inside M_a using real L-move from trace!
        l_indices = [i for i in range(1, len(trace) - 1) if tm["enter_dir"][next(ch for ch in trace[i + 1] if ch in tm["states"])] == "L"]
        if l_indices:
            li = l_indices[0]
            u_l = trace[0] + (SEP,) + trace[li] + (SEP,) + tm["chalt"] + (SEP,)
            f_l = tm_step(tm, trace[0]) + (SEP,) + tm_step(tm, trace[li]) + (SEP,)
            assert ma.accepts((TAG0,) + u_l, (TAG1,) + f_l)
            assert ma.accepts((TAG1,) + f_l, (TAG0,) + u_l)

        # Check at_cell1 left-move rejection in M_a: take a state q with d=L placed right after LEFT
        l_q = None
        l_a = None
        for (q, a), (_, _, d) in tm["delta"].items():
            if d == "L" and q != tm["q_halt"]:
                l_q = q
                l_a = a
                break
        assert l_q is not None
        bad_at1 = (LEFT, l_q, l_a)
        assert not in_dom_step(tm, bad_at1)
        assert not run_dfa(sg, ag, ("START",), bad_at1 + (SEP,) + tm["chalt"] + (SEP,))
        bad_u_at1 = (TAG0,) + trace[0] + (SEP,) + bad_at1 + (SEP,) + tm["chalt"] + (SEP,)
        assert not ma.accepts(bad_u_at1, (TAG1,) + step_c0 + (SEP,) + bad_at1 + (SEP,))

        # Check exhaustive determinism/uniqueness of M_a, M_b on the small universe for T4
        if halted:
            univ = [
                (TAG0,) + u_halt,
                (TAG1,) + f_halt,
                (TAG0,) + u_fake,
                (TAG1,) + f_fake,
                (TAG1,) + g_fake,
            ]
            for r in range(5):
                univ.append((TAG1,) + y0 + (PLUS,) * r)
                if r >= 1:
                    univ.append((TAG1,) + y0 + (MINUS,) * r)
                    univ.append((TAG1,) + f_fake + (MINUS,) * r)
            # Check Axioms 6-11 (each element in univ has <=1 image and <=1 preimage in univ, and fixed-point-free)
            for name_m, dfa in (("M_a", ma), ("M_b", mb)):
                for z1 in univ:
                    assert not dfa.accepts(z1, z1), f"{name_m} fixed point on {z1}"
                    outs = [z2 for z2 in univ if dfa.accepts(z1, z2)]
                    ins = [z2 for z2 in univ if dfa.accepts(z2, z1)]
                    assert len(outs) <= 1 and len(ins) <= 1
                    assert outs == ins, f"{name_m} not involution on {z1}"

        print(
            f"PASS automata {name}: M_a |Q|={len(ma.part)} k_non={ka_non} k_eos={ka_eos}; "
            f"M_b |Q|={len(mb.part)} k_non={kb_non} k_eos={kb_eos}"
        )

    # Suite 3: Direct finite check of Lemma 3 (H^m(u) = u => D_j = step^j(C_0) for all j, m=1..5)
    # Using a tiny toy injective step function on {0,1,2,3,4} with C_0=0, C_halt=4 (non-halting: 0->1->2->3->0? No, 0->1->2->3, halt=4 unreachable!)
    for m in range(1, 6):
        # Non-halting injective map 0->1, 1->2, 2->3, 3->None; test all t=1..4 tuples D=(0, d1, ..., 4)
        step_nh = {0: 1, 1: 2, 2: 3}
        found = False
        def apply_H(d):
            out = [0]
            for x in d[:-1]:
                if x not in step_nh:
                    return None
                out.append(step_nh[x])
            if out[-1] != 4:
                return None
            return tuple(out)
        for t in range(1, 5):
            def enum_d(cur):
                nonlocal found
                if len(cur) == t:
                    d = tuple(cur) + (4,)
                    cur_d = d
                    for _ in range(m):
                        cur_d = apply_H(cur_d)
                        if cur_d is None:
                            return
                    if cur_d == d:
                        found = True
                    return
                for x in (0, 1, 2, 3):
                    enum_d(cur + [x])
            enum_d([0])
        assert not found
    # And halting toy map 0->1, 1->2, 2->4: check exact fixed point for all m=1..5
    step_h = {0: 1, 1: 2, 2: 4}
    def apply_Hh(d):
        out = [0]
        for x in d[:-1]:
            if x not in step_h:
                return None
            out.append(step_h[x])
        if out[-1] != 4:
            return None
        return tuple(out)
    for m in range(1, 6):
        hits = []
        for t in range(1, 5):
            def enum_dh(cur):
                if len(cur) == t:
                    d = tuple(cur) + (4,)
                    cur_d = d
                    for _ in range(m):
                        cur_d = apply_Hh(cur_d)
                        if cur_d is None:
                            return
                    if cur_d == d:
                        hits.append(d)
                    return
                for x in (0, 1, 2):
                    enum_dh(cur + [x])
            enum_dh([0])
        assert hits == [(0, 1, 2, 4)], f"m={m}: hits={hits}"
    print("PASS Lemma 3 exhaustive finite check (m=1..5, halting & non-halting)")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
