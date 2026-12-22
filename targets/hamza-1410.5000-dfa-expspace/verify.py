#!/usr/bin/env python3
"""Exact zero-float verifier for targets/hamza-1410.5000-dfa-expspace.

Verifies the EXPSPACE-completeness reduction from exponentially bounded
deterministic Turing machine reachability to Linearizability with a
complete deterministic finite automaton (DFA) specification, using:
  - pure read/write operations only (no CAS / atomic RMW),
  - a single shared variable of domain size K + 3 = O(|delta| + ell),
  - deterministic, loop-free methods of length <= 3 (no return values/params),
  - T = K + 2 threads (unary),
  - a total polynomial-size DFA S.

Suites:
  suite_0_ast_audit          Zero banned float/complex/div/pow/mod/eval AST nodes.
  suite_1_inc_and_library    Exhaustive LSB-first increment check for ell in {1,2,3}
                             and structural invariants of the concurrent library L.
  suite_2_dfa_accepting_runs Exact exhaustive (pos, state, used_mask) BFS proving
                             NO linearization of r(w*) is accepted by DFA S for
                             accepting runs (incl. m=0, m=2, m=4, L/R/S, q_0=q_acc).
  suite_3_dfa_corruptions    Exhaustive 1-edit and semantic corruptions of w*
                             (syntax, 0/2 states, bad addr, bad init/final,
                             inc errors, write/head/frame/edge/dead-state errors)
                             plus stop-count/prefix rules, checking constructive
                             linearizations are ALWAYS accepted by S.
  suite_4_concurrency_model  Exact reachable state-space BFS of mostgc(L, K+2) for K=1,2
                             (all 4 parts of Lemma 1 incl. E_Gamma != empty => E_extra = empty),
                             plus adversarial traces (K=2,3,5) and 2,000 LCG-sampled traces (K=2,3).
"""

import ast
import os
import sys


# ---------------------------------------------------------------------------
# TM representation and exact simulation
# ---------------------------------------------------------------------------

class DetTM:
    """Single-tape deterministic TM over tape alphabet {0, 1}.

    Cells are 0 .. (2**ell - 1), indexed in LSB-first binary of length ell.
    delta maps (q, a) -> (q_next, a_next, dir) with dir in {'L', 'R', 'S'}.
    """

    def __init__(self, states, q0, qacc, delta, ell):
        self.states = tuple(states)
        self.q0 = q0
        self.qacc = qacc
        self.delta = dict(delta)
        self.ell = ell
        self.ncells = 1 << ell

    def encode_addr(self, idx):
        bits = []
        v = idx
        for _ in range(self.ell):
            bits.append("1" if (v & 1) else "0")
            v >>= 1
        return tuple(bits)

    def encode_config(self, q, head, tape):
        out = ["CC"]
        for i in range(self.ncells):
            if i > 0:
                out.append(";")
            out.extend(self.encode_addr(i))
            out.append("#")
            if i == head:
                out.append(q)
            out.append(tape[i])
        out.append("RC")
        return tuple(out)

    def accepting_run_word(self, inp, max_steps=64):
        """Return encoded accepting run word w*, or None if rejected/stuck."""
        assert len(inp) <= self.ncells
        tape = list(inp) + ["0"] * (self.ncells - len(inp))
        q = self.q0
        head = 0
        cfgs = [self.encode_config(q, head, tape)]
        for _ in range(max_steps):
            if q == self.qacc:
                word = ["CR"]
                for c in cfgs:
                    word.extend(c)
                word.append("RR")
                return tuple(word)
            key = (q, tape[head])
            if key not in self.delta:
                return None
            q2, a2, d = self.delta[key]
            tape[head] = a2
            if d == "R":
                if head + 1 >= self.ncells:
                    return None
                head += 1
            elif d == "L":
                if head == 0:
                    return None
                head -= 1
            elif d == "S":
                pass
            else:
                raise AssertionError("bad dir")
            q = q2
            cfgs.append(self.encode_config(q, head, tape))
        return None


# ---------------------------------------------------------------------------
# Complete total DFA construction
# ---------------------------------------------------------------------------

class TotalDFA:
    def __init__(self, alphabet):
        self.alphabet = tuple(alphabet)
        self.alpha_set = set(alphabet)
        self.states = set()
        self.accept = set()
        self.trans = {}
        self.start = None

    def add_state(self, s, accepting=False):
        self.states.add(s)
        if accepting:
            self.accept.add(s)

    def set_trans(self, s, a, t):
        assert s in self.states and t in self.states
        assert a in self.alpha_set
        self.trans[(s, a)] = t

    def finalize_check(self):
        assert self.start in self.states
        assert self.accept.issubset(self.states)
        expected = len(self.states) * len(self.alphabet)
        assert len(self.trans) == expected, (
            f"DFA not total: {len(self.trans)} != {expected}"
        )
        for s in self.states:
            for a in self.alphabet:
                t = self.trans[(s, a)]
                assert t in self.states

    def accepts(self, word):
        s = self.start
        for a in word:
            s = self.trans[(s, a)]
        return s in self.accept


def build_reduction(tm, inp):
    """Build (library, num_threads, domain, dfa, helpers, modes, gamma)."""
    ell = tm.ell
    m = len(inp)
    assert m <= tm.ncells
    q_list = tm.states
    q_set = set(q_list)
    bits = ("0", "1")
    gamma = tuple(
        ["CR", "RR", "CC", "RC", ";", "#", "0", "1"] + list(q_list)
    )
    gamma_set = set(gamma)

    p_syms = tuple(f"P{k}" for k in range(1, ell + 1))
    m_syms = tuple(f"M{k}" for k in range(1, ell + 1))
    sm1 = "SM1"
    sm2 = "SM2"
    stop_sym = "STOP"

    # Mode names
    modes = [
        "notwf_syntax",
        "bad_first",
        "bad_last",
        "not_last_1l_mid",
        "bad_init",
        "bad_final",
        "dead_state",
        "frame_0",
        "frame_1",
    ]
    for c in range(1, ell + 1):
        modes.append(f"bad_inc_low_{c}")
    for k in range(2, ell + 1):
        modes.append(f"bad_inc_high_{k}_0")
        modes.append(f"bad_inc_high_{k}_1")
    trans_items = sorted(tm.delta.items())
    for (q, a), (q2, a2, d) in trans_items:
        modes.append(f"nd_write_{q}_{a}")
        if d in ("L", "R"):
            modes.append(f"nd_head_{q}_{a}")
        if (d == "R") or (d == "L"):
            modes.append(f"bad_edge_{q}_{a}")

    mode_syms = tuple(f"MODE:{name}" for name in modes)
    mode_sym_to_name = {f"MODE:{name}": name for name in modes}
    helpers = list(p_syms) + list(m_syms) + [sm1, sm2] + list(mode_syms)
    helper_set = set(helpers)
    K = len(helpers)
    num_threads = K + 2
    domain = tuple(list(range(K + 1)) + ["go", "last"])

    # Library: straight-line deterministic read/write methods
    library = {}
    for idx, h in enumerate(helpers, start=1):
        library[h] = (("read", idx - 1), ("write", idx), ("read", "last"))
    library[stop_sym] = (("read", K), ("write", "go"), ("write", "last"))
    for g in gamma:
        library[g] = (("read", "go"),)

    alphabet = gamma + tuple(helpers) + (stop_sym,)
    dfa = TotalDFA(alphabet)

    q_init = ("TOP", "init")
    q_init_g = ("TOP", "init_g")
    q_choose = ("TOP", "choose")
    q_rej_1s = ("TOP", "rej_1stop")
    q_dead_1s = ("TOP", "dead_1stop")
    q_acc_1s = ("TOP", "acc_1stop")
    q_acc_2s = ("TOP", "acc_2stop")

    dfa.start = q_init
    dfa.add_state(q_init, accepting=True)
    dfa.add_state(q_init_g, accepting=True)
    dfa.add_state(q_choose, accepting=False)
    dfa.add_state(q_rej_1s, accepting=False)
    dfa.add_state(q_dead_1s, accepting=False)
    dfa.add_state(q_acc_1s, accepting=True)
    dfa.add_state(q_acc_2s, accepting=True)

    # Top-level transitions
    for a in alphabet:
        if a == stop_sym:
            dfa.set_trans(q_init, a, q_choose)
            dfa.set_trans(q_init_g, a, q_rej_1s)
            dfa.set_trans(q_choose, a, q_acc_2s)
            dfa.set_trans(q_rej_1s, a, q_acc_2s)
            dfa.set_trans(q_dead_1s, a, q_acc_2s)
            dfa.set_trans(q_acc_1s, a, q_acc_2s)
            dfa.set_trans(q_acc_2s, a, q_acc_2s)
        else:
            dfa.set_trans(q_init, a, q_init_g if a in gamma_set else q_init)
            dfa.set_trans(q_init_g, a, q_init_g)
            dfa.set_trans(q_rej_1s, a, q_rej_1s)
            dfa.set_trans(q_dead_1s, a, q_dead_1s)
            dfa.set_trans(q_acc_1s, a, q_acc_1s)
            dfa.set_trans(q_acc_2s, a, q_acc_2s)

    def add_mode_state(mode_name, tag, accepting=False):
        s = (mode_name, tag)
        dfa.add_state(s, accepting=accepting)
        dfa.set_trans(s, stop_sym, q_acc_2s)
        return s

    def default_fill(mode_name, s, fn):
        for a in alphabet:
            if a == stop_sym:
                continue
            dfa.set_trans(s, a, fn(a))

    def finish_mode(mode_name, entry):
        sym = f"MODE:{mode_name}"
        dfa.set_trans(q_choose, sym, entry)

    for a in alphabet:
        if a != stop_sym and a not in mode_sym_to_name:
            dfa.set_trans(q_choose, a, q_dead_1s)

    # 1. notwf_syntax (ignores helper_set)
    mn = "notwf_syntax"
    s_cr = add_mode_state(mn, "cr", accepting=True)
    s_first_cc = add_mode_state(mn, "first_cc", accepting=True)
    s_after_cfg = add_mode_state(mn, "after_cfg", accepting=True)
    s_after_rr = add_mode_state(mn, "after_rr", accepting=False)
    addr_s = {}
    for hs in (0, 1):
        for bc in range(ell + 1):
            addr_s[(hs, bc)] = add_mode_state(mn, ("addr", hs, bc), accepting=True)
    ds_s = {hs: add_mode_state(mn, ("ds", hs), accepting=True) for hs in (0, 1)}
    db_s = add_mode_state(mn, "db", accepting=True)
    da_s = {hs: add_mode_state(mn, ("da", hs), accepting=True) for hs in (0, 1)}

    default_fill(mn, s_cr, lambda a: s_cr if a in helper_set else (s_first_cc if a == "CR" else q_acc_1s))
    default_fill(mn, s_first_cc, lambda a: s_first_cc if a in helper_set else (addr_s[(0, 0)] if a == "CC" else q_acc_1s))
    default_fill(mn, s_after_cfg, lambda a: s_after_cfg if a in helper_set else (addr_s[(0, 0)] if a == "CC" else (s_after_rr if a == "RR" else q_acc_1s)))
    default_fill(mn, s_after_rr, lambda a: s_after_rr if a in helper_set else q_acc_1s)
    for hs in (0, 1):
        for bc in range(ell + 1):
            def _fn(a, hs=hs, bc=bc):
                if a in helper_set:
                    return addr_s[(hs, bc)]
                if a in bits and bc < ell:
                    return addr_s[(hs, bc + 1)]
                if a == "#" and bc == ell:
                    return ds_s[hs]
                return q_acc_1s
            default_fill(mn, addr_s[(hs, bc)], _fn)
        def _fn_ds(a, hs=hs):
            if a in helper_set:
                return ds_s[hs]
            if a in q_set:
                return q_acc_1s if hs == 1 else db_s
            if a in bits:
                return da_s[hs]
            return q_acc_1s
        default_fill(mn, ds_s[hs], _fn_ds)
        def _fn_da(a, hs=hs):
            if a in helper_set:
                return da_s[hs]
            if a == ";":
                return addr_s[(hs, 0)]
            if a == "RC":
                return s_after_cfg if hs == 1 else q_acc_1s
            return q_acc_1s
        default_fill(mn, da_s[hs], _fn_da)
    default_fill(mn, db_s, lambda a: db_s if a in helper_set else (da_s[1] if a in bits else q_acc_1s))
    finish_mode(mn, s_cr)

    # 2. bad_first (ignores helper_set; checks CC followed by (0+1)^ell with a 1)
    mn = "bad_first"
    bf_wait = add_mode_state(mn, "wait")
    bf_addr = {(bc, s1): add_mode_state(mn, ("addr", bc, s1)) for bc in range(ell + 1) for s1 in (0, 1)}
    default_fill(mn, bf_wait, lambda a: bf_addr[(0, 0)] if a == "CC" else bf_wait)
    for bc in range(ell + 1):
        for s1 in (0, 1):
            def _bf(a, bc=bc, s1=s1):
                if a in helper_set:
                    return bf_addr[(bc, s1)]
                if a == "CC":
                    return bf_addr[(0, 0)]
                if a in bits and bc < ell:
                    return bf_addr[(bc + 1, 1 if (s1 or a == "1") else 0)]
                if a == "#" and bc == ell and s1 == 1:
                    return q_acc_1s
                return bf_wait
            default_fill(mn, bf_addr[(bc, s1)], _bf)
    finish_mode(mn, bf_wait)

    # 3. bad_last (uses SM1; exact after SM1)
    mn = "bad_last"
    bl_wait = add_mode_state(mn, "wait")
    bl_addr = {(bc, s0): add_mode_state(mn, ("addr", bc, s0)) for bc in range(ell + 1) for s0 in (0, 1)}
    bl_hash = add_mode_state(mn, "hash")
    bl_after_q = add_mode_state(mn, "after_q")
    bl_end = add_mode_state(mn, "end")
    default_fill(mn, bl_wait, lambda a: bl_addr[(0, 0)] if a == sm1 else bl_wait)
    for bc in range(ell + 1):
        for s0 in (0, 1):
            def _bl(a, bc=bc, s0=s0):
                if a in bits and bc < ell:
                    return bl_addr[(bc + 1, 1 if (s0 or a == "0") else 0)]
                if a == "#" and bc == ell and s0 == 1:
                    return bl_hash
                return q_dead_1s
            default_fill(mn, bl_addr[(bc, s0)], _bl)
    default_fill(mn, bl_hash, lambda a: bl_after_q if a in q_set else (bl_end if a in bits else q_dead_1s))
    default_fill(mn, bl_after_q, lambda a: bl_end if a in bits else q_dead_1s)
    default_fill(mn, bl_end, lambda a: q_acc_1s if a == "RC" else q_dead_1s)
    finish_mode(mn, bl_wait)

    # 4. not_last_1l_mid (uses SM1; exact after SM1)
    mn = "not_last_1l_mid"
    nl_wait = add_mode_state(mn, "wait")
    nl_addr = [add_mode_state(mn, ("addr", bc)) for bc in range(ell + 1)]
    nl_hash = add_mode_state(mn, "hash")
    nl_after_q = add_mode_state(mn, "after_q")
    nl_end = add_mode_state(mn, "end")
    default_fill(mn, nl_wait, lambda a: nl_addr[0] if a == sm1 else nl_wait)
    for bc in range(ell):
        default_fill(mn, nl_addr[bc], lambda a, bc=bc: nl_addr[bc + 1] if a == "1" else q_dead_1s)
    default_fill(mn, nl_addr[ell], lambda a: nl_hash if a == "#" else q_dead_1s)
    default_fill(mn, nl_hash, lambda a: nl_after_q if a in q_set else (nl_end if a in bits else q_dead_1s))
    default_fill(mn, nl_after_q, lambda a: nl_end if a in bits else q_dead_1s)
    default_fill(mn, nl_end, lambda a: q_acc_1s if a == ";" else q_dead_1s)
    finish_mode(mn, nl_wait)

    # 5. bad_inc_low_c (c = 1..ell; uses SM1; exact after SM1)
    for c in range(1, ell + 1):
        mn = f"bad_inc_low_{c}"
        st_wait = add_mode_state(mn, "wait")
        st_a1 = [add_mode_state(mn, ("a1", i)) for i in range(ell + 1)]
        st_h1 = add_mode_state(mn, "h1")
        st_q1 = add_mode_state(mn, "q1")
        st_e1 = add_mode_state(mn, "e1")
        st_a2 = {(i, ok): add_mode_state(mn, ("a2", i, ok)) for i in range(c + 1) for ok in (0, 1)}
        default_fill(mn, st_wait, lambda a: st_a1[0] if a == sm1 else st_wait)
        for i in range(ell):
            def _f1(a, i=i):
                if i < c - 1:
                    return st_a1[i + 1] if a == "1" else q_dead_1s
                if i == c - 1:
                    return st_a1[i + 1] if a == "0" else q_dead_1s
                return st_a1[i + 1] if a in bits else q_dead_1s
            default_fill(mn, st_a1[i], _f1)
        default_fill(mn, st_a1[ell], lambda a: st_h1 if a == "#" else q_dead_1s)
        default_fill(mn, st_h1, lambda a: st_q1 if a in q_set else (st_e1 if a in bits else q_dead_1s))
        default_fill(mn, st_q1, lambda a: st_e1 if a in bits else q_dead_1s)
        default_fill(mn, st_e1, lambda a: st_a2[(0, 1)] if a == ";" else q_dead_1s)
        for i in range(c):
            for ok in (0, 1):
                exp = "0" if i < c - 1 else "1"
                def _f2(a, i=i, ok=ok, exp=exp):
                    if a not in bits:
                        return q_dead_1s
                    nok = 1 if (ok == 1 and a == exp) else 0
                    return st_a2[(i + 1, nok)]
                default_fill(mn, st_a2[(i, ok)], _f2)
        default_fill(mn, st_a2[(c, 0)], lambda a: q_acc_1s)
        default_fill(mn, st_a2[(c, 1)], lambda a: q_dead_1s)
        # Note: if c == ell, we immediately accept on st_a2[(c, 0)] once next char arrives
        # (there is always '#' after ell bits in any well-formed word, or any symbol in S).
        # Wait: what if word ends right after the c-th bit? Still not well-formed (caught by notwf_syntax).
        # Better: make st_a2[(c, 0)] itself accepting!
        dfa.accept.add(st_a2[(c, 0)])
        finish_mode(mn, st_wait)

    # 6. bad_inc_high_{k, bit} (k = 2..ell, bit in {0, 1}; uses SM1; exact after SM1)
    for k in range(2, ell + 1):
        for bit in bits:
            mn = f"bad_inc_high_{k}_{bit}"
            opp = "1" if bit == "0" else "0"
            st_wait = add_mode_state(mn, "wait")
            st_a1 = {(i, z): add_mode_state(mn, ("a1", i, z)) for i in range(ell + 1) for z in (0, 1)}
            st_h1 = add_mode_state(mn, "h1")
            st_q1 = add_mode_state(mn, "q1")
            st_e1 = add_mode_state(mn, "e1")
            st_a2 = [add_mode_state(mn, ("a2", i)) for i in range(k)]
            default_fill(mn, st_wait, lambda a: st_a1[(0, 0)] if a == sm1 else st_wait)
            for i in range(ell):
                for z in (0, 1):
                    def _fh1(a, i=i, z=z, k=k, bit=bit):
                        if a not in bits:
                            return q_dead_1s
                        if i < k - 1:
                            return st_a1[(i + 1, 1 if (z or a == "0") else 0)]
                        if i == k - 1:
                            if z == 1 and a == bit:
                                return st_a1[(i + 1, 1)]
                            return q_dead_1s
                        return st_a1[(i + 1, z)]
                    default_fill(mn, st_a1[(i, z)], _fh1)
            default_fill(mn, st_a1[(ell, 0)], lambda a: q_dead_1s)
            default_fill(mn, st_a1[(ell, 1)], lambda a: st_h1 if a == "#" else q_dead_1s)
            default_fill(mn, st_h1, lambda a: st_q1 if a in q_set else (st_e1 if a in bits else q_dead_1s))
            default_fill(mn, st_q1, lambda a: st_e1 if a in bits else q_dead_1s)
            default_fill(mn, st_e1, lambda a: st_a2[0] if a == ";" else q_dead_1s)
            for i in range(k - 1):
                default_fill(mn, st_a2[i], lambda a, i=i: st_a2[i + 1] if a in bits else q_dead_1s)
            default_fill(mn, st_a2[k - 1], lambda a, opp=opp: q_acc_1s if a == opp else q_dead_1s)
            finish_mode(mn, st_wait)

    # 7. bad_init (ignores helper_set)
    mn = "bad_init"
    init_lim = m if m >= 1 else 1
    bi_cr = add_mode_state(mn, "cr")
    bi_cc = add_mode_state(mn, "cc")
    bi_addr = {(j, bc): add_mode_state(mn, ("addr", j, bc)) for j in range(init_lim + 1) for bc in range(ell + 1)}
    bi_data = {j: add_mode_state(mn, ("data", j)) for j in range(init_lim + 1)}
    bi_b0 = add_mode_state(mn, "b0")
    bi_sep = {j: add_mode_state(mn, ("sep", j)) for j in range(init_lim + 1)}

    def _target(j):
        if j == 0:
            return (tm.q0, inp[0] if m > 0 else "0")
        if j < m:
            return (None, inp[j])
        return (None, "0")

    default_fill(mn, bi_cr, lambda a: bi_cr if a in helper_set else (bi_cc if a == "CR" else q_dead_1s))
    default_fill(mn, bi_cc, lambda a: bi_cc if a in helper_set else (bi_addr[(0, 0)] if a == "CC" else q_dead_1s))
    for j in range(init_lim + 1):
        for bc in range(ell + 1):
            def _bia(a, j=j, bc=bc):
                if a in helper_set:
                    return bi_addr[(j, bc)]
                if a in bits and bc < ell:
                    return bi_addr[(j, bc + 1)]
                if a == "#" and bc == ell:
                    return bi_data[j]
                return q_dead_1s
            default_fill(mn, bi_addr[(j, bc)], _bia)
        eq, eb = _target(j)
        def _bid(a, j=j, eq=eq, eb=eb):
            if a in helper_set:
                return bi_data[j]
            if eq is not None:
                if a == eq:
                    return bi_b0
                return q_acc_1s
            else:
                if a == eb:
                    return bi_sep[j]
                return q_acc_1s
        default_fill(mn, bi_data[j], _bid)
        def _bis(a, j=j):
            if a in helper_set:
                return bi_sep[j]
            if a == ";":
                nj = j + 1 if j < init_lim else init_lim
                return bi_addr[(nj, 0)]
            if a == "RC":
                return q_dead_1s
            return q_acc_1s
        default_fill(mn, bi_sep[j], _bis)
    eb0 = inp[0] if m > 0 else "0"
    default_fill(mn, bi_b0, lambda a, eb0=eb0: bi_b0 if a in helper_set else (bi_sep[0] if a == eb0 else q_acc_1s))
    finish_mode(mn, bi_cr)

    # 8. bad_final (ignores helper_set)
    mn = "bad_final"
    bf0 = add_mode_state(mn, "no_acc")
    bf1 = add_mode_state(mn, "has_acc")
    def _bfin(a, has):
        if a in helper_set:
            return bf1 if has else bf0
        if a == "CC":
            return bf0
        if a == tm.qacc:
            return bf1
        if a == "RR":
            return q_dead_1s if has else q_acc_1s
        return bf1 if has else bf0
    default_fill(mn, bf0, lambda a: _bfin(a, False))
    default_fill(mn, bf1, lambda a: _bfin(a, True))
    finish_mode(mn, bf0)

    # 9. dead_state (uses SM1; exact after SM1)
    mn = "dead_state"
    ds_wait = add_mode_state(mn, "wait")
    ds_exp_hash = add_mode_state(mn, "exp_hash")
    ds_hash = add_mode_state(mn, "hash")
    ds_q = {q: add_mode_state(mn, ("q", q)) for q in q_list}
    ds_wcc = add_mode_state(mn, "wcc")
    default_fill(mn, ds_wait, lambda a: ds_exp_hash if a == sm1 else ds_wait)
    default_fill(mn, ds_exp_hash, lambda a: ds_hash if a == "#" else q_dead_1s)
    default_fill(mn, ds_hash, lambda a: ds_q[a] if a in q_set else q_dead_1s)
    for q in q_list:
        default_fill(mn, ds_q[q], lambda a, q=q: ds_wcc if (a in bits and (q, a) not in tm.delta) else q_dead_1s)
    default_fill(mn, ds_wcc, lambda a: q_acc_1s if a == "CC" else (q_dead_1s if (a in helper_set or a == "RR" or a == "CR") else ds_wcc))
    finish_mode(mn, ds_wait)

    # Helper to build match1 (P for 1, M for 0) -> between (exactly 1 CC) -> match2 (M for 1, P for 0)
    def build_m1_prefix(mn, start_tag, next_state):
        w = add_mode_state(mn, (start_tag, "w"))
        m_wait = [add_mode_state(mn, (start_tag, "mw", k)) for k in range(ell)]
        m_z = [add_mode_state(mn, (start_tag, "mz", k)) for k in range(ell)]
        m_o = [add_mode_state(mn, (start_tag, "mo", k)) for k in range(ell)]
        mh = add_mode_state(mn, (start_tag, "mh"))
        default_fill(mn, w, lambda a: m_wait[0] if a == sm1 else (q_dead_1s if a == sm2 else w))
        for k in range(ell):
            default_fill(mn, m_wait[k], lambda a, k=k: m_z[k] if a == m_syms[k] else (m_o[k] if a == p_syms[k] else q_dead_1s))
            nxt = m_wait[k + 1] if k + 1 < ell else mh
            default_fill(mn, m_z[k], lambda a, nxt=nxt: nxt if a == "0" else q_dead_1s)
            default_fill(mn, m_o[k], lambda a, nxt=nxt: nxt if a == "1" else q_dead_1s)
        default_fill(mn, mh, lambda a: next_state if a == "#" else q_dead_1s)
        return w

    def build_between(mn, tag, m2_entry):
        b0 = add_mode_state(mn, (tag, "b0"))
        b1 = add_mode_state(mn, (tag, "b1"))
        def _b0(a):
            if a == "CC":
                return b1
            if a in ("CR", "RR") or a in helper_set:
                return q_dead_1s
            return b0
        def _b1(a):
            if a == sm2:
                return m2_entry
            if a in ("CC", "CR", "RR") or a in helper_set:
                return q_dead_1s
            return b1
        default_fill(mn, b0, _b0)
        default_fill(mn, b1, _b1)
        return b0

    def build_m2_addr(mn, tag, after_hash_state):
        m_wait = [add_mode_state(mn, (tag, "mw", k)) for k in range(ell)]
        m_z = [add_mode_state(mn, (tag, "mz", k)) for k in range(ell)]
        m_o = [add_mode_state(mn, (tag, "mo", k)) for k in range(ell)]
        mh = add_mode_state(mn, (tag, "mh"))
        for k in range(ell):
            default_fill(mn, m_wait[k], lambda a, k=k: m_z[k] if a == p_syms[k] else (m_o[k] if a == m_syms[k] else q_dead_1s))
            nxt = m_wait[k + 1] if k + 1 < ell else mh
            default_fill(mn, m_z[k], lambda a, nxt=nxt: nxt if a == "0" else q_dead_1s)
            default_fill(mn, m_o[k], lambda a, nxt=nxt: nxt if a == "1" else q_dead_1s)
        default_fill(mn, mh, lambda a: after_hash_state if a == "#" else q_dead_1s)
        return m_wait[0]

    # 10. frame_0, frame_1
    for b in bits:
        mn = f"frame_{b}"
        opp = "1" if b == "0" else "0"
        d2 = add_mode_state(mn, "d2")
        d2_q = add_mode_state(mn, "d2_q")
        default_fill(mn, d2, lambda a, opp=opp: q_acc_1s if a == opp else (d2_q if a in q_set else q_dead_1s))
        default_fill(mn, d2_q, lambda a, opp=opp: q_acc_1s if a == opp else q_dead_1s)
        m2_entry = build_m2_addr(mn, "m2", d2)
        b0 = build_between(mn, "bet", m2_entry)
        d1 = add_mode_state(mn, "d1")
        default_fill(mn, d1, lambda a, b=b: b0 if a == b else q_dead_1s)
        entry = build_m1_prefix(mn, "m1", d1)
        finish_mode(mn, entry)

    # 11. nd_write, nd_head, bad_edge for each transition t
    for (q, a), (q2, a2, d) in trans_items:
        # 11a. nd_write_{q}_{a}
        mn = f"nd_write_{q}_{a}"
        d2 = add_mode_state(mn, "d2")
        if d == "S":
            d2_goodq = add_mode_state(mn, "d2_goodq")
            d2_badq = add_mode_state(mn, "d2_badq")
            default_fill(mn, d2, lambda x, q2=q2: d2_goodq if x == q2 else (d2_badq if x in q_set else (q_acc_1s if x in bits else q_dead_1s)))
            default_fill(mn, d2_goodq, lambda x, a2=a2: q_acc_1s if (x in bits and x != a2) else q_dead_1s)
            default_fill(mn, d2_badq, lambda x: q_acc_1s if x in bits else q_dead_1s)
        else:
            default_fill(mn, d2, lambda x, a2=a2: q_acc_1s if (x in q_set or (x in bits and x != a2)) else q_dead_1s)
        m2_entry = build_m2_addr(mn, "m2", d2)
        b0 = build_between(mn, "bet", m2_entry)
        d1_q = add_mode_state(mn, "d1_q")
        d1_a = add_mode_state(mn, "d1_a")
        default_fill(mn, d1_q, lambda x, q=q: d1_a if x == q else q_dead_1s)
        default_fill(mn, d1_a, lambda x, a=a: b0 if x == a else q_dead_1s)
        entry = build_m1_prefix(mn, "m1", d1_q)
        finish_mode(mn, entry)

        # 11b. nd_head_{q}_{a} (for L and R)
        if d == "R":
            mn = f"nd_head_{q}_{a}"
            c_bit = add_mode_state(mn, "c_bit")
            c_sep = add_mode_state(mn, "c_sep")
            c_addr = [add_mode_state(mn, ("ca", i)) for i in range(ell + 1)]
            c_data = add_mode_state(mn, "c_data")
            default_fill(mn, c_bit, lambda x: c_sep if x in bits else q_dead_1s)
            default_fill(mn, c_sep, lambda x: c_addr[0] if x == ";" else q_dead_1s)
            for i in range(ell):
                default_fill(mn, c_addr[i], lambda x, i=i: c_addr[i + 1] if x in bits else q_dead_1s)
            default_fill(mn, c_addr[ell], lambda x: c_data if x == "#" else q_dead_1s)
            default_fill(mn, c_data, lambda x, q2=q2: q_dead_1s if x == q2 else (q_acc_1s if (x in q_set or x in bits) else q_dead_1s))
            m2_entry = build_m2_addr(mn, "m2", c_bit)
            b0 = build_between(mn, "bet", m2_entry)
            d1_q = add_mode_state(mn, "d1_q")
            d1_a = add_mode_state(mn, "d1_a")
            default_fill(mn, d1_q, lambda x, q=q: d1_a if x == q else q_dead_1s)
            default_fill(mn, d1_a, lambda x, a=a: b0 if x == a else q_dead_1s)
            entry = build_m1_prefix(mn, "m1", d1_q)
            finish_mode(mn, entry)
        elif d == "L":
            mn = f"nd_head_{q}_{a}"
            # m2 reads: SM2 (0+1)^ell # (not q2 (0+1)) ; (P_1 0|M_1 1)...(P_ell 0|M_ell 1) #
            c_addr = [add_mode_state(mn, ("ca", i)) for i in range(ell + 1)]
            c_data = add_mode_state(mn, "c_data")
            c_afterq = add_mode_state(mn, "c_afterq")
            c_sep = add_mode_state(mn, "c_sep")
            m2_entry_tail = build_m2_addr(mn, "m2", q_acc_1s)
            for i in range(ell):
                default_fill(mn, c_addr[i], lambda x, i=i: c_addr[i + 1] if x in bits else q_dead_1s)
            default_fill(mn, c_addr[ell], lambda x: c_data if x == "#" else q_dead_1s)
            default_fill(mn, c_data, lambda x, q2=q2: c_afterq if (x in q_set and x != q2) else (c_sep if x in bits else q_dead_1s))
            default_fill(mn, c_afterq, lambda x: c_sep if x in bits else q_dead_1s)
            default_fill(mn, c_sep, lambda x: m2_entry_tail if x == ";" else q_dead_1s)
            b0 = build_between(mn, "bet", c_addr[0])
            d1_q = add_mode_state(mn, "d1_q")
            d1_a = add_mode_state(mn, "d1_a")
            default_fill(mn, d1_q, lambda x, q=q: d1_a if x == q else q_dead_1s)
            default_fill(mn, d1_a, lambda x, a=a: b0 if x == a else q_dead_1s)
            entry = build_m1_prefix(mn, "m1", d1_q)
            finish_mode(mn, entry)

        # 11c. bad_edge_{q}_{a}
        if d in ("L", "R"):
            mn = f"bad_edge_{q}_{a}"
            edge_bit = "1" if d == "R" else "0"
            ew = add_mode_state(mn, "ew")
            ea = [add_mode_state(mn, ("ea", i)) for i in range(ell + 1)]
            eh = add_mode_state(mn, "eh")
            eq = add_mode_state(mn, "eq")
            ewcc = add_mode_state(mn, "ewcc")
            default_fill(mn, ew, lambda x: ea[0] if x == sm1 else ew)
            for i in range(ell):
                default_fill(mn, ea[i], lambda x, i=i, eb=edge_bit: ea[i + 1] if x == eb else q_dead_1s)
            default_fill(mn, ea[ell], lambda x: eh if x == "#" else q_dead_1s)
            default_fill(mn, eh, lambda x, q=q: eq if x == q else q_dead_1s)
            default_fill(mn, eq, lambda x, a=a: ewcc if x == a else q_dead_1s)
            default_fill(mn, ewcc, lambda x: q_acc_1s if x == "CC" else (q_dead_1s if (x in helper_set or x in ("RR", "CR")) else ewcc))
            finish_mode(mn, ew)

    dfa.finalize_check()
    info = {
        "p_syms": p_syms,
        "m_syms": m_syms,
        "sm1": sm1,
        "sm2": sm2,
        "stop_sym": stop_sym,
        "modes": modes,
        "mode_syms": mode_syms,
        "helpers": helpers,
        "gamma": gamma,
        "K": K,
    }
    return library, num_threads, domain, dfa, info


def build_insertion_word(info, mode_name, word, insertions):
    """Build (unused helpers) . STOP . MODE:mode_name . word_with_insertions.

    insertions is a dict mapping index i in 0..len(word) to list of symbols
    inserted right before word[i] (or at end for i == len(word)).
    """
    used = set()
    for lst in insertions.values():
        for x in lst:
            assert x not in used, f"duplicate insertion {x}"
            used.add(x)
    mode_sym = f"MODE:{mode_name}"
    assert mode_sym in info["helpers"]
    assert mode_sym not in used
    used.add(mode_sym)
    prefix = [h for h in info["helpers"] if h not in used]
    out = list(prefix) + [info["stop_sym"], mode_sym]
    for i in range(len(word) + 1):
        if i in insertions:
            out.extend(insertions[i])
        if i < len(word):
            out.append(word[i])
    return tuple(out)


def find_cell_positions(word):
    """Return list of configs; each config is list of (start_idx, addr_bits, q_or_none, bit, hash_idx, end_idx)."""
    cfgs = []
    i = 0
    while i < len(word):
        if word[i] == "CC":
            i += 1
            cells = []
            while i < len(word) and word[i] != "RC":
                start = i
                addr = []
                while word[i] != "#":
                    addr.append(word[i])
                    i += 1
                hidx = i
                i += 1
                if word[i] not in ("0", "1"):
                    q = word[i]
                    i += 1
                else:
                    q = None
                bit = word[i]
                i += 1
                end = i
                cells.append((start, tuple(addr), q, bit, hidx, end))
                if word[i] == ";":
                    i += 1
            cfgs.append(cells)
        i += 1
    return cfgs


def make_pm_insertions(info, addr1, pos1, addr2, pos2, shift_m2=0):
    """Construct P_k/M_k + SM1/SM2 insertion map for matching addr1 (pos1) with addr2 (pos2)."""
    ins = {}
    ins[pos1] = [info["sm1"]]
    for k, b in enumerate(addr1):
        sym = info["m_syms"][k] if b == "0" else info["p_syms"][k]
        ins.setdefault(pos1 + k, []).append(sym)
    ins.setdefault(pos2 + shift_m2, []).append(info["sm2"])
    for k, b in enumerate(addr2):
        sym = info["p_syms"][k] if b == "0" else info["m_syms"][k]
        ins.setdefault(pos2 + k, []).append(sym)
    return ins


def exhaustive_linearization_can_accept(dfa, info, word):
    """Exact BFS proving whether ANY linearization of r(word) is accepted by dfa.

    In r(word):
      - each h in helpers occurs exactly once (unconstrained wrt everything),
      - STOP occurs exactly once (unconstrained wrt everything),
      - word[0..len(word)-1] occur in exact happens-before order.

    State: (word_pos, dfa_state, used_tuple_key) using bitmask int for helpers + STOP.
    Note: for a fixed mode_sym once entered, ONLY helpers relevant to that mode matter;
    even better, we track exact bitmask over the 2*ell + 2 matching helpers (SM1, SM2, P, M)
    because mode symbols are ignored inside every mode (and only the first after STOP matters)!
    """
    match_syms = list(info["p_syms"]) + list(info["m_syms"]) + [info["sm1"], info["sm2"]]
    match_idx = {s: i for i, s in enumerate(match_syms)}
    mode_set = set(info["mode_syms"])
    stop_sym = info["stop_sym"]
    n = len(word)
    full_match = (1 << len(match_syms)) - 1

    # In q_init / q_init_g, inserting mode symbols or match symbols doesn't affect state;
    # wait — we must be exact! We can safely test ALL interleavings of STOP, mode_j (picking
    # 1 mode_j to appear first after STOP, and ignoring other mode_{j'} since mode_{j'} never
    # help any mode D_j — every transition on a mode symbol inside D_j either self-loops or goes to q_dead_1s!).
    # Verify that invariant explicitly!
    for s in dfa.states:
        if s[0] == "TOP":
            continue
        for ms in mode_set:
            t = dfa.trans[(s, ms)]
            assert (
                t == s
                or t == ("TOP", "dead_1stop")
                or (s in dfa.accept and t == ("TOP", "acc_1stop"))
            ), f"mode sym non-monotone at {s}, {ms} -> {t}"

    # Also verify match symbols never help in TOP states except being skipped.
    # Actually we handle TOP directly: before STOP, word_pos can be 0 (or >0 -> q_rej_1stop -> never accepts since only 1 STOP).
    # So to accept with 1 STOP, we MUST take STOP at word_pos=0, then immediately a mode_sym (else q_dead_1stop),
    # then run D_j on word[0..n] interleaved with any subset (each at most once) of match_syms!
    # Also verify match_syms only self-loop or go to dead in modes that ignore them; our bitmask handles ALL match_syms exactly.
    # And check: in q_acc_1s, all remaining letters are accepted, so reaching q_acc_1s means YES immediately.
    # Note: after STOP is used, STOP cannot be used again, so q_acc_2s is unreachable.
    for ms in info["mode_syms"]:
        entry = dfa.trans[(("TOP", "choose"), ms)]
        # BFS over (pos, dfa_state, used_mask)
        # Note: unused match_syms can always be dumped before STOP (in q_init), so any subset <= full_match is legal!
        start = (0, entry, 0)
        visited = {start}
        stack = [start]
        while stack:
            pos, st, mask = stack.pop()
            if st == ("TOP", "dead_1stop"):
                continue
            if st == ("TOP", "acc_1stop"):
                return True, (ms, pos, mask)
            if pos == n and st in dfa.accept:
                return True, (ms, pos, mask)
            # Option 1: advance word[pos]
            if pos < n:
                nxt = dfa.trans[(st, word[pos])]
                key = (pos + 1, nxt, mask)
                if key not in visited:
                    visited.add(key)
                    stack.append(key)
            # Option 2: insert an unused match symbol (note: we prune pure self-loops!)
            rem = full_match ^ mask
            while rem:
                lsb = rem & -rem
                idx = lsb.bit_length() - 1
                rem ^= lsb
                nxt = dfa.trans[(st, match_syms[idx])]
                if nxt != st:
                    key = (pos, nxt, mask | lsb)
                    if key not in visited:
                        visited.add(key)
                        stack.append(key)
    return False, None


# ---------------------------------------------------------------------------
# Suites
# ---------------------------------------------------------------------------

def suite_0_ast_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("const", node.lineno, node.value))
        elif isinstance(node, ast.BinOp) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
        ):
            bad.append(("binop", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
        ):
            bad.append(("augassign", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in (
            "float", "complex", "eval", "exec", "compile"
        ):
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = (
                [a.name for a in node.names]
                if isinstance(node, ast.Import)
                else [node.module or ""]
            )
            for mod in mods:
                if mod in ("math", "cmath", "decimal", "fractions", "numpy", "scipy", "random"):
                    bad.append(("import", node.lineno, mod))
    print("AST_BAD:", bad)
    assert not bad, f"AST audit failed: {bad}"
    print("PASS suite_0_ast_audit")


def suite_1_inc_and_library():
    # Check LSB-first increment mode DFAs exhaustively for ell in {1, 2, 3}
    for ell in (1, 2, 3):
        tm = DetTM(("q0", "qa"), "q0", "qa", {("q0", "0"): ("qa", "0", "S")}, ell)
        lib, T, dom, dfa, info = build_reduction(tm, ("0",))
        assert T == info["K"] + 2
        assert len(dom) == info["K"] + 3
        assert len(lib) == len(dfa.alphabet)
        for name, ops in lib.items():
            assert 1 <= len(ops) <= 3
            for op, val in ops:
                assert op in ("read", "write")
                assert val in dom
        # Exhaustive pairs (i, j) in [0, 2^ell)^2
        nc = 1 << ell
        for i in range(nc):
            ai = tm.encode_addr(i)
            for j in range(nc):
                aj = tm.encode_addr(j)
                w = ("CR", "CC") + ai + ("#", "q0", "0", ";") + aj + ("#", "0", "RC", "RR")
                # Check if any inc/not_last_1l_mid mode accepts
                acc_modes = []
                for mn in info["modes"]:
                    if mn == "not_last_1l_mid" or mn.startswith("bad_inc_"):
                        lw = build_insertion_word(info, mn, w, {2: [info["sm1"]]})
                        if dfa.accepts(lw):
                            acc_modes.append(mn)
                if i == nc - 1:
                    assert acc_modes == ["not_last_1l_mid"], (ell, i, j, acc_modes)
                elif j == i + 1:
                    assert acc_modes == [], (ell, i, j, acc_modes)
                else:
                    assert len(acc_modes) >= 1 and "not_last_1l_mid" not in acc_modes, (ell, i, j, acc_modes)
        print(f"  STATS ell={ell}: K={info['K']} T={T} |D|={len(dom)} |Q_S|={len(dfa.states)} |Sigma|={len(dfa.alphabet)}")
    print("PASS suite_1_inc_and_library")


def make_test_tms():
    # TM1 (ell=2): writes 1, moves R twice, flips, moves L, stays S at qa (with S self-loop).
    delta1 = {
        ("q0", "0"): ("q1", "1", "R"),
        ("q0", "1"): ("q1", "0", "R"),
        ("q1", "0"): ("q2", "1", "R"),
        ("q1", "1"): ("q2", "0", "R"),
        ("q2", "0"): ("q3", "1", "L"),
        ("q2", "1"): ("q3", "0", "L"),
        ("q3", "0"): ("qa", "0", "S"),
        ("q3", "1"): ("qa", "1", "S"),
        ("qa", "0"): ("qa", "0", "S"),
        ("qa", "1"): ("qa", "1", "S"),
    }
    tm1 = DetTM(("q0", "q1", "q2", "q3", "qa"), "q0", "qa", delta1, ell=2)

    # TM2 (ell=2): q_acc has NO outgoing transitions (tests dead_state when q_acc appears early)
    delta2 = {
        ("q0", "1"): ("q1", "0", "R"),
        ("q1", "0"): ("qa", "1", "S"),
    }
    tm2 = DetTM(("q0", "q1", "qa"), "q0", "qa", delta2, ell=2)

    # TM3 (ell=1): 2 cells, includes moving R to cell 1, writing, moving L to cell 0
    delta3 = {
        ("q0", "0"): ("q1", "1", "R"),
        ("q1", "0"): ("qa", "1", "L"),
        ("qa", "1"): ("qa", "1", "S"),
    }
    tm3 = DetTM(("q0", "q1", "qa"), "q0", "qa", delta3, ell=1)

    # TM4 (ell=2): q0 == qacc (0-step accepting run)
    tm4 = DetTM(("qa",), "qa", "qa", {}, ell=2)

    return [
        ("tm1_m0", tm1, ()),
        ("tm1_m2", tm1, ("1", "0")),
        ("tm1_m4", tm1, ("0", "1", "0", "1")),
        ("tm2_m2", tm2, ("1", "0")),
        ("tm3_m0", tm3, ()),
        ("tm4_m1", tm4, ("1",)),
    ]


def suite_2_dfa_accepting_runs():
    for label, tm, inp in make_test_tms():
        w = tm.accepting_run_word(inp)
        assert w is not None, f"{label} should accept"
        lib, T, dom, dfa, info = build_reduction(tm, inp)
        can_acc, wit = exhaustive_linearization_can_accept(dfa, info, w)
        assert not can_acc, f"BUG: {label} accepted by {wit}!"
        print(f"  STATS {label}: |w|={len(w)} |Q_S|={len(dfa.states)} |modes|={len(info['modes'])} -> REJECTED ALL")
    print("PASS suite_2_dfa_accepting_runs")


def find_corrupt_witness(tm, inp, info, dfa, w):
    """Constructive witness proving a word w NOT encoding an accepting TM run is accepted by S."""
    # Check syntax via notwf_syntax
    lw = build_insertion_word(info, "notwf_syntax", w, {})
    if dfa.accepts(lw):
        return "notwf_syntax", lw

    # Parse syntactically valid run (guaranteed by notwf_syntax rejection)
    cfgs = find_cell_positions(w)
    ell = tm.ell
    nc = tm.ncells
    zero_addr = tuple("0" for _ in range(ell))
    one_addr = tuple("1" for _ in range(ell))

    # bad_first
    for cfg in cfgs:
        if cfg[0][1] != zero_addr:
            lw = build_insertion_word(info, "bad_first", w, {})
            assert dfa.accepts(lw)
            return "bad_first", lw

    # bad_last
    for cfg in cfgs:
        last = cfg[-1]
        if last[1] != one_addr:
            lw = build_insertion_word(info, "bad_last", w, {last[0]: [info["sm1"]]})
            assert dfa.accepts(lw)
            return "bad_last", lw

    # not_last_1l_mid and bad_inc
    for cfg in cfgs:
        for u in range(len(cfg) - 1):
            c1 = cfg[u]
            c2 = cfg[u + 1]
            if c1[1] == one_addr:
                lw = build_insertion_word(info, "not_last_1l_mid", w, {c1[0]: [info["sm1"]]})
                assert dfa.accepts(lw)
                return "not_last_1l_mid", lw
            # Find least 0 bit c (1-indexed)
            c = None
            for idx in range(ell):
                if c1[1][idx] == "0":
                    c = idx + 1
                    break
            assert c is not None
            exp_prefix = tuple("0" for _ in range(c - 1)) + ("1",)
            if c2[1][:c] != exp_prefix:
                mn = f"bad_inc_low_{c}"
                lw = build_insertion_word(info, mn, w, {c1[0]: [info["sm1"]]})
                assert dfa.accepts(lw)
                return mn, lw
            for k in range(c + 1, ell + 1):
                if c2[1][k - 1] != c1[1][k - 1]:
                    mn = f"bad_inc_high_{k}_{c1[1][k - 1]}"
                    lw = build_insertion_word(info, mn, w, {c1[0]: [info["sm1"]]})
                    assert dfa.accepts(lw)
                    return mn, lw

    # Now every cfg has exact length 2**ell and addresses 0..2**ell-1
    for cfg in cfgs:
        assert len(cfg) == nc

    # bad_init
    c0 = cfgs[0]
    m = len(inp)
    for j in range(nc):
        eq = tm.q0 if j == 0 else None
        eb = (inp[j] if j < m else "0")
        if c0[j][2] != eq or c0[j][3] != eb:
            lw = build_insertion_word(info, "bad_init", w, {})
            assert dfa.accepts(lw)
            return "bad_init", lw

    # bad_final
    if all(cell[2] != tm.qacc for cell in cfgs[-1]):
        lw = build_insertion_word(info, "bad_final", w, {})
        assert dfa.accepts(lw)
        return "bad_final", lw

    # Transition checks
    for r in range(len(cfgs) - 1):
        cr = cfgs[r]
        cr1 = cfgs[r + 1]
        for i in range(nc):
            _, addr, q, b, hidx, _ = cr[i]
            _, addr2, q2_obs, b2_obs, _, _ = cr1[i]
            assert addr == addr2
            if q is None:
                if b2_obs != b:
                    mn = f"frame_{b}"
                    ins = make_pm_insertions(info, addr, cr[i][0], addr2, cr1[i][0])
                    lw = build_insertion_word(info, mn, w, ins)
                    assert dfa.accepts(lw), (mn, lw)
                    return mn, lw
            else:
                if (q, b) not in tm.delta:
                    lw = build_insertion_word(info, "dead_state", w, {hidx: [info["sm1"]]})
                    assert dfa.accepts(lw)
                    return "dead_state", lw
                qn, an, d = tm.delta[(q, b)]
                if d == "R" and i == nc - 1:
                    mn = f"bad_edge_{q}_{b}"
                    lw = build_insertion_word(info, mn, w, {cr[i][0]: [info["sm1"]]})
                    assert dfa.accepts(lw)
                    return mn, lw
                if d == "L" and i == 0:
                    mn = f"bad_edge_{q}_{b}"
                    lw = build_insertion_word(info, mn, w, {cr[i][0]: [info["sm1"]]})
                    assert dfa.accepts(lw)
                    return mn, lw
                if d == "S":
                    if q2_obs != qn or b2_obs != an:
                        mn = f"nd_write_{q}_{b}"
                        ins = make_pm_insertions(info, addr, cr[i][0], addr2, cr1[i][0])
                        lw = build_insertion_word(info, mn, w, ins)
                        assert dfa.accepts(lw), (mn, lw)
                        return mn, lw
                else:
                    if q2_obs is not None or b2_obs != an:
                        mn = f"nd_write_{q}_{b}"
                        ins = make_pm_insertions(info, addr, cr[i][0], addr2, cr1[i][0])
                        lw = build_insertion_word(info, mn, w, ins)
                        assert dfa.accepts(lw), (mn, lw)
                        return mn, lw
                    if d == "R" and cr1[i + 1][2] != qn:
                        mn = f"nd_head_{q}_{b}"
                        ins = make_pm_insertions(info, addr, cr[i][0], addr2, cr1[i][0])
                        lw = build_insertion_word(info, mn, w, ins)
                        assert dfa.accepts(lw), (mn, lw)
                        return mn, lw
                    if d == "L" and cr1[i - 1][2] != qn:
                        mn = f"nd_head_{q}_{b}"
                        ins = {}
                        ins[cr[i][0]] = [info["sm1"]]
                        for k, bb in enumerate(addr):
                            ins.setdefault(cr[i][0] + k, []).append(info["m_syms"][k] if bb == "0" else info["p_syms"][k])
                        ins[cr1[i - 1][0]] = [info["sm2"]]
                        for k, bb in enumerate(addr2):
                            ins.setdefault(cr1[i][0] + k, []).append(info["p_syms"][k] if bb == "0" else info["m_syms"][k])
                        lw = build_insertion_word(info, mn, w, ins)
                        assert dfa.accepts(lw), (mn, lw)
                        return mn, lw
    return None, None


def suite_3_dfa_corruptions():
    checked = 0
    seen_modes = set()
    for label, tm, inp in make_test_tms()[:4]:
        w = tm.accepting_run_word(inp)
        assert w is not None
        lib, T, dom, dfa, info = build_reduction(tm, inp)
        # 0-stop and 2-stop checks
        assert dfa.accepts(w)
        assert dfa.accepts(tuple(info["helpers"]) + w)
        assert dfa.accepts((info["stop_sym"],) + w + (info["stop_sym"],))
        assert dfa.accepts(w + (info["stop_sym"], info["stop_sym"]))
        # Sanity: uncorrupted word returns None
        assert find_corrupt_witness(tm, inp, info, dfa, w) == (None, None)

        # Empty word and junk
        for bad in ((), ("CR",), ("CR", "RR"), ("CR", "CC", "RC", "RR"), w + ("0",)):
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, bad)
            assert mn is not None
            seen_modes.add(mn)
            checked += 1

        # Every single-symbol deletion and substitution across w
        for idx in range(len(w)):
            # Delete
            bw = w[:idx] + w[idx + 1:]
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, bw)
            assert mn is not None, f"{label}: del at {idx} missed"
            seen_modes.add(mn)
            checked += 1
            # Substitute with every distinct gamma symbol
            for g in info["gamma"]:
                if g == w[idx]:
                    continue
                bw2 = w[:idx] + (g,) + w[idx + 1:]
                # Only assert if bw2 is not itself a valid accepting run (e.g. changing tape symbol in q_acc?)
                mn2, _ = find_corrupt_witness(tm, inp, info, dfa, bw2)
                assert mn2 is not None, f"{label}: sub {w[idx]}->{g} at {idx} missed"
                seen_modes.add(mn2)
                checked += 1

        # Targeted semantic corruptions: bad_edge R & L, dead_state, wrong cell order, extra/missing state
        cfgs = find_cell_positions(w)
        # 1. Duplicate head in cfg 0
        c0_dup = list(w)
        c0_dup.insert(cfgs[0][2][5] - 1, tm.q0)
        mn, _ = find_corrupt_witness(tm, inp, info, dfa, tuple(c0_dup))
        assert mn == "notwf_syntax"
        seen_modes.add(mn)
        checked += 1
        # 2. Drop a non-head middle cell in cfg 1 (if >=2 cfgs and >=4 cells)
        if len(cfgs) >= 2 and len(cfgs[1]) >= 4:
            c1 = cfgs[1]
            # Pick a cell != 0, != last with no head
            drop_idx = None
            for u in range(1, len(c1) - 1):
                if c1[u][2] is None:
                    drop_idx = u
                    break
            if drop_idx is not None:
                bw = w[:c1[drop_idx][0]] + w[c1[drop_idx + 1][0]:]
                mn, _ = find_corrupt_witness(tm, inp, info, dfa, bw)
                assert mn is not None and mn.startswith("bad_inc_"), mn
                seen_modes.add(mn)
                checked += 1
            # Swap cells 1 and 2 in cfg 1
            if len(c1) >= 4:
                seg1 = w[c1[1][0]:c1[1][5]]
                seg2 = w[c1[2][0]:c1[2][5]]
                bw2 = w[:c1[1][0]] + seg2 + (";",) + seg1 + w[c1[2][5]:]
                mn, _ = find_corrupt_witness(tm, inp, info, dfa, bw2)
                assert mn is not None and mn.startswith("bad_inc_")
                seen_modes.add(mn)
                checked += 1

        # 3. Direct targeted test for bad_edge L and R, frame, nd_head L and R, nd_write S/L/R, dead_state
        if label == "tm1_m2":
            # Corrupt cell 2 in cfg 1 (head moved R from 0 to 1, cell 2 has no head) -> frame_0
            bw = list(w)
            bw[cfgs[1][2][4] + 1] = "1"
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, tuple(bw))
            assert mn == "frame_0", mn
            seen_modes.add(mn)
            checked += 1
            # Move head L wrong state: cfg 2 has head at 2 in q2 -> cfg 3 has head at 1 in q3
            bw = list(w)
            bw[cfgs[3][1][4] + 1] = "q1"
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, tuple(bw))
            assert mn == "nd_head_q2_0", mn
            seen_modes.add(mn)
            checked += 1
            # Move head R wrong state: cfg 0 (q0,1) -> cfg 1 head at 1 in q1
            bw = list(w)
            bw[cfgs[1][1][4] + 1] = "q2"
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, tuple(bw))
            assert mn == "nd_head_q0_1", mn
            seen_modes.add(mn)
            checked += 1
            # Wrong write on R move: cfg 1 cell 0 should be 0
            bw = list(w)
            bw[cfgs[1][0][4] + 1] = "1"
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, tuple(bw))
            assert mn == "nd_write_q0_1", mn
            seen_modes.add(mn)
            checked += 1
            # Wrong write on R move leaving stale state on cell 0 (plus deleting state on cell 1)
            c1 = cfgs[1]
            bw_t = w[:c1[0][4] + 1] + ("q1", "0", ";") + w[c1[1][0]:c1[1][4] + 1] + (c1[1][3],) + w[c1[1][5]:]
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, bw_t)
            assert mn == "nd_write_q0_1", mn
            seen_modes.add(mn)
            checked += 1
            # bad_edge R: construct a 2-cfg word where cfg 0 has q0 at cell 3 ('11') with dir R
            edge_r = (
                "CR", "CC",
                "0", "0", "#", "0", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "q0", "0", "RC",
                "CC",
                "0", "0", "#", "0", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "qa", "1", "RC", "RR",
            )
            lw = build_insertion_word(info, "bad_edge_q0_0", edge_r, {find_cell_positions(edge_r)[0][3][0]: [info["sm1"]]})
            assert dfa.accepts(lw)
            seen_modes.add("bad_edge_q0_0")
            checked += 1
            # bad_edge L: cfg 0 has q2 at cell 0 ('00') with dir L
            edge_l = (
                "CR", "CC",
                "0", "0", "#", "q2", "0", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC",
                "CC",
                "0", "0", "#", "qa", "1", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC", "RR",
            )
            lw = build_insertion_word(info, "bad_edge_q2_0", edge_l, {find_cell_positions(edge_l)[0][0][0]: [info["sm1"]]})
            assert dfa.accepts(lw)
            seen_modes.add("bad_edge_q2_0")
            checked += 1
        if label == "tm2_m2":
            # dead_state: q_acc followed by another config
            dead_w = (
                "CR", "CC",
                "0", "0", "#", "qa", "1", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC",
                "CC",
                "0", "0", "#", "qa", "1", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC", "RR",
            )
            lw = build_insertion_word(info, "dead_state", dead_w, {find_cell_positions(dead_w)[0][0][4]: [info["sm1"]]})
            assert dfa.accepts(lw)
            seen_modes.add("dead_state")
            checked += 1
            # Test dead_state via find_corrupt_witness (qa followed by another config)
            dead_w3 = (
                "CR", "CC",
                "0", "0", "#", "q0", "1", ";",
                "1", "0", "#", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC",
                "CC",
                "0", "0", "#", "0", ";",
                "1", "0", "#", "q1", "0", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC",
                "CC",
                "0", "0", "#", "0", ";",
                "1", "0", "#", "qa", "1", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC",
                "CC",
                "0", "0", "#", "0", ";",
                "1", "0", "#", "qa", "1", ";",
                "0", "1", "#", "0", ";",
                "1", "1", "#", "0", "RC", "RR",
            )
            mn, _ = find_corrupt_witness(tm, inp, info, dfa, dead_w3)
            assert mn == "dead_state", mn

    # Also test a rejecting TM (hits undefined transition)
    tm_rej = DetTM(("q0", "q1", "qa"), "q0", "qa", {("q0", "0"): ("q1", "1", "R")}, ell=1)
    lib, T, dom, dfa, info = build_reduction(tm_rej, ("0",))
    # Any candidate word of length <= 4 configs is rejected
    sample_words = [
        ("CR", "CC", "0", "#", "q0", "0", ";", "1", "#", "0", "RC", "RR"),
        ("CR", "CC", "0", "#", "q0", "0", ";", "1", "#", "0", "RC",
         "CC", "0", "#", "1", ";", "1", "#", "q1", "0", "RC", "RR"),
        ("CR", "CC", "0", "#", "q0", "0", ";", "1", "#", "0", "RC",
         "CC", "0", "#", "1", ";", "1", "#", "q1", "0", "RC",
         "CC", "0", "#", "1", ";", "1", "#", "qa", "0", "RC", "RR"),
    ]
    for sw in sample_words:
        mn, _ = find_corrupt_witness(tm_rej, ("0",), info, dfa, sw)
        assert mn is not None, f"rejecting TM missed {sw}"
        checked += 1

    print(f"  STATS suite_3: checked={checked} distinct_modes_hit={len(seen_modes)}")
    print("PASS suite_3_dfa_corruptions")


def suite_4_concurrency_model():
    """Exact reachable state-space BFS (K=1,2) + adversarial traces (K=2,3,5) + 2,000 LCG traces (K=2,3).

    Verifies all 4 parts of Lemma 1:
      1. Whenever an execution has exactly 1 STOP (completed or open) and the single STOP
         is completed, there exist calls h_1^(1), ..., h_K^(1) (completed or open) that ALL
         write(i) before STOP's read(K) and cannot return before STOP's write(last);
      2. Every h_i^(1) and STOP pairwise overlap, and overlap every completed m_gamma;
      3. All completed m_gamma occur sequentially on a single thread (forming a chain in <_hb);
      4. Whenever E_Gamma != empty, E_extra == empty; whenever E_Gamma == empty, every completed
         helper event satisfies call(e') < t_last < ret(e').
    """
    stop_sym = "STOP"

    # 0. Exact symmetry-reduced reachable state-space BFS of MGC(L, K+2) with <= 1 STOP
    #    (collapsing identical Gamma symbols to a single representative 'g').
    bfs_stats = []
    for K in (1, 2):
        T = K + 2
        all_h_mask = (1 << K) - 1
        # Thread state encoding (canonicalized via tuple(sorted(threads))):
        #   ("I", 0, 0, 0)         : idle
        #   ("H", i, pc, is_first) : helper h_i at pc in {0,1,2,3}, is_first in {0,1} (1 iff first write(i))
        #   ("S", 0, pc, 0)        : STOP at pc in {0,1,2,3}
        #   ("G", 0, pc, 0)        : tape symbol g at pc in {0,1}
        # Global state: (val, threads_sorted, stop_phase, first_mask, first_ret_mask, g_read, ex_done)
        #   stop_phase: 0=no stop, 1=stop called before write(go), 2=in [t_go, t_last), 3=after write(last), 4=stop returned
        #   val: 0..K, -1=go, -2=last
        idle = ("I", 0, 0, 0)
        init = (0, (idle,) * T, 0, 0, 0, 0, 0)
        visited = {init}
        queue = [init]
        head = 0
        s_done_cnt = 0
        with_g_cnt = 0
        with_ex_cnt = 0
        while head < len(queue):
            st = queue[head]
            head += 1
            val, threads, sp, fmask, frmask, g_read, ex_done = st
            # Lemma 1 assertions on every reachable <=1-stop state
            if sp == 4:
                s_done_cnt += 1
                assert fmask == all_h_mask, f"Lemma 1(1) missing h_i^(1): {st}"
            if g_read:
                with_g_cnt += 1
                assert not ex_done, f"Lemma 1(4) E_Gamma != empty and E_extra != empty: {st}"
            if ex_done:
                with_ex_cnt += 1
            # During [t_go, t_last) all h_i^(1) and STOP stay active, leaving 1 free thread
            if sp == 2:
                assert fmask == all_h_mask and frmask == 0, f"Lemma 1(2) h_i^(1) returned early: {st}"
                g_at_1 = sum(1 for th in threads if th[0] == "G" and th[2] == 1)
                assert g_at_1 <= 1, f"Lemma 1(3) concurrent G events: {st}"

            # Generate all enabled transitions
            for idx in range(T):
                th = threads[idx]
                kind, arg, pc, is_first = th
                # Skip duplicate thread states to reduce branching
                if idx > 0 and threads[idx] == threads[idx - 1]:
                    continue
                if kind == "I":
                    # Call any helper h_i
                    for i in range(1, K + 1):
                        nt = tuple(sorted(threads[:idx] + (("H", i, 0, 0),) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    # Call STOP (only if no STOP yet)
                    if sp == 0:
                        nt = tuple(sorted(threads[:idx] + (("S", 0, 0, 0),) + threads[idx + 1:]))
                        ns = (val, nt, 1, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    # Call G
                    nt = tuple(sorted(threads[:idx] + (("G", 0, 0, 0),) + threads[idx + 1:]))
                    ns = (val, nt, sp, fmask, frmask, g_read, ex_done)
                    if ns not in visited:
                        visited.add(ns)
                        queue.append(ns)
                elif kind == "H":
                    i = arg
                    if pc == 0 and val == i - 1:
                        nt = tuple(sorted(threads[:idx] + (("H", i, 1, 0),) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 1:
                        # write(i): must occur strictly before t_last if STOP returns (checked by sp >= 3 => extra can't read(last))
                        bit = 1 << (i - 1)
                        if not (fmask & bit):
                            assert sp <= 1, f"Lemma 1(1) first write({i}) after t_go: {st}"
                            nf = fmask | bit
                            nif = 1
                        else:
                            nf = fmask
                            nif = 0
                        # Check sp >= 3 cannot later complete this extra helper (tracked by nif=2 sentinel)
                        if nif == 0 and sp >= 3:
                            nif = 2  # wrote i at/after t_last
                        nt = tuple(sorted(threads[:idx] + (("H", i, 2, nif),) + threads[idx + 1:]))
                        ns = (i, nt, sp, nf, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 2 and val == -2:
                        # read(last): requires t_last already happened (sp >= 3) and no extra wrote after t_last
                        assert sp >= 3, f"read(last) before t_last: {st}"
                        assert is_first != 2, f"Lemma 1(4) extra helper wrote after t_last yet read(last): {st}"
                        nt = tuple(sorted(threads[:idx] + (("H", i, 3, is_first),) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 3:
                        # return helper
                        assert sp >= 3, f"Lemma 1(1/4) helper returned before t_last: {st}"
                        if is_first == 1:
                            nfrm = frmask | (1 << (i - 1))
                            nex = ex_done
                        else:
                            nfrm = frmask
                            nex = 1
                            assert not g_read, f"Lemma 1(4) extra returned with E_Gamma != empty: {st}"
                        nt = tuple(sorted(threads[:idx] + (idle,) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, nfrm, g_read, nex)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                elif kind == "S":
                    if pc == 0 and val == K:
                        assert fmask == all_h_mask, f"Lemma 1(1) STOP passed read(K) without all h_i^(1): {st}"
                        nt = tuple(sorted(threads[:idx] + (("S", 0, 1, 0),) + threads[idx + 1:]))
                        ns = (val, nt, 1, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 1:
                        # write(go)
                        assert fmask == all_h_mask and frmask == 0
                        nt = tuple(sorted(threads[:idx] + (("S", 0, 2, 0),) + threads[idx + 1:]))
                        ns = (-1, nt, 2, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 2:
                        # write(last)
                        nt = tuple(sorted(threads[:idx] + (("S", 0, 3, 0),) + threads[idx + 1:]))
                        ns = (-2, nt, 3, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 3:
                        # return STOP
                        nt = tuple(sorted(threads[:idx] + (idle,) + threads[idx + 1:]))
                        ns = (val, nt, 4, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                elif kind == "G":
                    if pc == 0 and val == -1:
                        # read(go): proves (2) & (3) — only possible during sp==2 with all h_i^(1) & STOP active!
                        assert sp == 2, f"G read(go) outside [t_go, t_last): {st}"
                        assert fmask == all_h_mask and frmask == 0
                        h_first_active = sum(1 for t2 in threads if t2[0] == "H" and t2[2] >= 2 and t2[3] == 1)
                        assert h_first_active == K, f"Lemma 1(2) not all K h_i^(1) active at G read(go): {st}"
                        assert not ex_done, f"Lemma 1(4) extra already returned before G read(go): {st}"
                        nt = tuple(sorted(threads[:idx] + (("G", 0, 1, 0),) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, frmask, 1, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
                    elif pc == 1:
                        nt = tuple(sorted(threads[:idx] + (idle,) + threads[idx + 1:]))
                        ns = (val, nt, sp, fmask, frmask, g_read, ex_done)
                        if ns not in visited:
                            visited.add(ns)
                            queue.append(ns)
        assert s_done_cnt > 0 and with_g_cnt > 0 and with_ex_cnt > 0, (K, s_done_cnt, with_g_cnt, with_ex_cnt)
        bfs_stats.append((K, len(visited), s_done_cnt, with_g_cnt, with_ex_cnt))

    # 1. Exact adversarial trace scenarios for K=2, 3, 5
    for Ktest in (2, 3, 5):
        Ttest = Ktest + 2
        hs_t = tuple(f"h{i}" for i in range(1, Ktest + 1))
        lib_t = {h: (("read", i - 1), ("write", i), ("read", "last")) for i, h in enumerate(hs_t, start=1)}
        lib_t[stop_sym] = (("read", Ktest), ("write", "go"), ("write", "last"))
        lib_t["a"] = (("read", "go"),)
        lib_t["b"] = (("read", "go"),)

        def run_trace(actions):
            val = 0
            threads = [None] * Ttest
            events = []
            for step, act in enumerate(actions):
                kind, t = act[0], act[1]
                if kind == "call":
                    mname = act[2]
                    assert threads[t] is None
                    eid = len(events)
                    events.append([mname, t, step, None, False, False])
                    threads[t] = (mname, 0, eid)
                elif kind == "step":
                    mname, pc, eid = threads[t]
                    op, arg = lib_t[mname][pc]
                    if op == "read":
                        assert val == arg, (step, val, arg)
                        if mname in ("a", "b") and arg == "go":
                            events[eid][5] = True
                    else:
                        val = arg
                        if mname in hs_t and isinstance(arg, int):
                            events[eid][4] = True
                    threads[t] = (mname, pc + 1, eid)
                elif kind == "ret":
                    mname, pc, eid = threads[t]
                    assert pc == len(lib_t[mname])
                    events[eid][3] = step
                    threads[t] = None
                else:
                    raise AssertionError(kind)
            # Verify invariant (all 4 parts of Lemma 1)
            stops = [e for e in events if e[0] == stop_sym]
            if len(stops) == 1 and stops[0][3] is not None:
                st = stops[0]
                s_inv, s_ret = st[2], st[3]
                gammas = [e for e in events if e[0] in ("a", "b") and e[3] is not None]
                for i in range(len(gammas)):
                    for j in range(i + 1, len(gammas)):
                        assert gammas[i][1] == gammas[j][1]
                        assert gammas[i][3] < gammas[j][2] or gammas[j][3] < gammas[i][2]
                for g in gammas:
                    assert s_inv < g[3] and g[2] < s_ret
                first_ids = set()
                for h in hs_t:
                    w_hs = [e for e in events if e[0] == h and e[4]]
                    assert len(w_hs) >= 1
                    h1 = w_hs[0]
                    first_ids.add(id(h1))
                    h1_ret = h1[3] if h1[3] is not None else len(actions) + 1
                    assert h1[2] < s_ret and s_inv < h1_ret
                    for g in gammas:
                        assert h1[2] < g[3] and g[2] < h1_ret
                if gammas:
                    for e in events:
                        if e[0] in hs_t and e[3] is not None:
                            assert id(e) in first_ids, "Lemma 1(4): E_extra must be empty when E_Gamma != empty"
            return events

        # Scenario A: Early gamma invoke, sequential h_1..h_K, stop, gammas, stop writes last, helpers return
        acts = [("call", Ttest - 1, "a")]
        for i in range(Ktest):
            acts += [("call", i, hs_t[i]), ("step", i), ("step", i)]
        acts += [("call", Ktest, stop_sym), ("step", Ktest), ("step", Ktest)]
        acts += [("step", Ttest - 1), ("ret", Ttest - 1)]
        acts += [("call", Ttest - 1, "b"), ("step", Ttest - 1), ("ret", Ttest - 1)]
        acts += [("step", Ktest), ("ret", Ktest)]
        for i in range(Ktest):
            acts += [("step", i), ("ret", i)]
        run_trace(acts)

        # Scenario B: Retry h_K on free thread BEFORE write(go) (occupies free thread, 0 gammas)
        acts = []
        for i in range(Ktest - 1):
            acts += [("call", i, hs_t[i]), ("step", i), ("step", i)]
        acts += [("call", Ktest - 1, hs_t[Ktest - 1]), ("step", Ktest - 1)]
        acts += [("call", Ttest - 1, hs_t[Ktest - 1]), ("step", Ttest - 1)]
        acts += [("step", Ktest - 1)]  # writes K
        acts += [("call", Ktest, stop_sym), ("step", Ktest), ("step", Ktest)]  # writes go
        acts += [("step", Ttest - 1)]  # overwrites go with K!
        acts += [("step", Ktest), ("ret", Ktest)]  # stop writes last directly
        acts += [("step", Ttest - 1), ("ret", Ttest - 1)]
        for i in range(Ktest):
            acts += [("step", i), ("ret", i)]
        evs = run_trace(acts)
        assert all(e[0] not in ("a", "b") for e in evs)

        # Scenario C: Gamma reads go, STOP writes last & returns, helpers return, THEN gamma returns
        acts = []
        for i in range(Ktest):
            acts += [("call", i, hs_t[i]), ("step", i), ("step", i)]
        acts += [("call", Ktest, stop_sym), ("step", Ktest), ("step", Ktest)]
        acts += [("call", Ttest - 1, "a"), ("step", Ttest - 1)]
        acts += [("step", Ktest), ("ret", Ktest)]
        for i in range(Ktest):
            acts += [("step", i), ("ret", i)]
        acts += [("ret", Ttest - 1)]
        run_trace(acts)

        # Scenario D: Post-last retry h_1 stays open (cannot pass read(0)), helpers still open
        acts = []
        for i in range(Ktest):
            acts += [("call", i, hs_t[i]), ("step", i), ("step", i)]
        acts += [("call", Ktest, stop_sym), ("step", Ktest), ("step", Ktest)]
        acts += [("call", Ttest - 1, "a"), ("step", Ttest - 1), ("ret", Ttest - 1)]
        acts += [("step", Ktest), ("ret", Ktest)]
        acts += [("call", Ttest - 1, hs_t[0])]  # stuck at read(0)
        run_trace(acts)

    # 2. Deterministic LCG sampling of 2000 valid traces of MGC(L, K+2) for K in {2, 3}
    # (pure integer LCG, zero floats, zero random module!)
    seed = 20261222
    def next_int(mod):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        x = seed
        shift = 0
        while (mod << shift) <= x:
            shift += 1
        while shift > 0:
            shift -= 1
            sub = mod << shift
            if x >= sub:
                x -= sub
        return x

    fuzz_one_stop = 0
    fuzz_with_gamma = 0
    for Ktest in (2, 3):
        Ttest = Ktest + 2
        hs_t = tuple(f"h{i}" for i in range(1, Ktest + 1))
        lib_t = {h: (("read", i - 1), ("write", i), ("read", "last")) for i, h in enumerate(hs_t, start=1)}
        lib_t[stop_sym] = (("read", Ktest), ("write", "go"), ("write", "last"))
        lib_t["a"] = (("read", "go"),)
        lib_t["b"] = (("read", "go"),)
        mnames = list(hs_t) + [stop_sym, "a", "b"]

        for _ in range(1000):
            val = 0
            threads = [None] * Ttest
            events = []
            for step in range(40):
                enabled = []
                for t in range(Ttest):
                    if threads[t] is None:
                        for mn in mnames:
                            enabled.append(("call", t, mn))
                    else:
                        mn, pc, eid = threads[t]
                        if pc == len(lib_t[mn]):
                            enabled.append(("ret", t))
                        else:
                            op, arg = lib_t[mn][pc]
                            if op == "write" or val == arg:
                                enabled.append(("step", t))
                if not enabled:
                    break
                # Bias slightly toward advancing running threads so we hit completed stops often
                adv = [a for a in enabled if a[0] != "call"]
                if adv and (next_int(4) < 3):
                    act = adv[next_int(len(adv))]
                else:
                    act = enabled[next_int(len(enabled))]
                if act[0] == "call":
                    _, t, mn = act
                    eid = len(events)
                    events.append([mn, t, step, None, False, False])
                    threads[t] = (mn, 0, eid)
                elif act[0] == "step":
                    t = act[1]
                    mn, pc, eid = threads[t]
                    op, arg = lib_t[mn][pc]
                    if op == "write":
                        val = arg
                        if mn in hs_t and isinstance(arg, int):
                            events[eid][4] = True
                    elif mn in ("a", "b") and arg == "go":
                        events[eid][5] = True
                    threads[t] = (mn, pc + 1, eid)
                else:
                    t = act[1]
                    mn, pc, eid = threads[t]
                    events[eid][3] = step
                    threads[t] = None

                # Check invariant whenever exactly 1 STOP exists and is completed
                stops = [e for e in events if e[0] == stop_sym]
                if len(stops) == 1 and stops[0][3] is not None:
                    fuzz_one_stop += 1
                    st = stops[0]
                    s_inv, s_ret = st[2], st[3]
                    gammas = [e for e in events if e[0] in ("a", "b") and e[3] is not None]
                    if gammas:
                        fuzz_with_gamma += 1
                    for i in range(len(gammas)):
                        for j in range(i + 1, len(gammas)):
                            assert gammas[i][1] == gammas[j][1]
                            assert gammas[i][3] < gammas[j][2] or gammas[j][3] < gammas[i][2]
                    for g in gammas:
                        assert s_inv < g[3] and g[2] < s_ret
                    first_ids = set()
                    for h in hs_t:
                        w_hs = [e for e in events if e[0] == h and e[4]]
                        assert len(w_hs) >= 1
                        h1 = w_hs[0]
                        first_ids.add(id(h1))
                        h1_ret = h1[3] if h1[3] is not None else step + 1
                        assert h1[2] < s_ret and s_inv < h1_ret
                        for g in gammas:
                            assert h1[2] < g[3] and g[2] < h1_ret
                    if gammas:
                        for e in events:
                            if e[0] in hs_t and e[3] is not None:
                                assert id(e) in first_ids, "Lemma 1(4): E_extra must be empty when E_Gamma != empty"

    print(f"  STATS suite_4: bfs={bfs_stats} fuzz_one_stop={fuzz_one_stop} fuzz_with_gamma={fuzz_with_gamma}")
    print("PASS suite_4_concurrency_model")


def main():
    suite_0_ast_audit()
    suite_1_inc_and_library()
    suite_2_dfa_accepting_runs()
    suite_3_dfa_corruptions()
    suite_4_concurrency_model()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
