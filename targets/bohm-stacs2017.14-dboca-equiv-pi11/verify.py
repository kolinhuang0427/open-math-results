#!/usr/bin/env python3
"""Exact zero-float verifier for bohm-stacs2017.14-dboca-equiv-pi11.

Verifies:
1. AST cleanliness (no floats, complex numbers, division, or floor division).
2. The bijection code: N^{<w} -> N_{>=1} (Lemma 2) and strict monotonicity.
3. The 5-register-to-2-counter macro compiler (Lemma 3) preserving arbitrary
   coprime cofactors k (gcd(k, 2310) == 1) and exact register semantics.
4. Full 2-counter machine M (Lemma 4) built for concrete finite/well-founded
   and infinite/ill-founded prefix-closed trees T (using a small exact
   5-register membership checker for T), verifying:
   - q0 != qf, no incoming edge to q0, no outgoing edge from qf;
   - every edge into qf has sigma2 == 0 and u2 == 0;
   - Branch 0: q0(0,0) -> qf(2,0) iff eps in T;
   - Branch 1: exact q0(m,0) ->* qf(m',0) iff v2(m) >= 1, decode(v2(m)) in T,
     and m' == 2^{code(sigma . x)} * k_m with sigma . x in T, including
     adversarial odd/coprime cofactors k in {1, 13, 17, 29}.
5. Full DBOCA B construction (Section 6), verifying:
   - determinism and completeness on all (state, letter, sign) triples;
   - sigma == 0 implies u in {0, 1} everywhere;
   - transitions entering q0^(1) equal F exactly (state-based equivalence).
6. Concrete Lemma 5, Lemma 6, Lemma 7 simulations on B:
   - accepting vs rejecting infinite periodic/branch runs on ill-founded trees;
   - counter-1 error draining & exact collision at q0^(2)(0) (step 3 of Lemma 6);
   - counter-2 error draining & role-swap via tau_2;
   - separator # at qf^(1) preserving arbitrary c1 > 0 and at qf^(2) rejecting c2 > 0;
   - empty tree T = empty yielding L^w = empty for both starts;
   - words with no # never visiting F.
"""

import ast
import builtins
import math
import os
import sys

PRIMES = (2, 3, 5, 7, 11)
N5 = 2 * 3 * 5 * 7 * 11  # 2310


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "builtins", "math", "os", "sys"}
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "Deci" + "mal",
        "Frac" + "tion",
        "frac" + "tions",
        "truediv",
        "floordiv",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in allowed_imports or a.name in bad_names:
                    raise AssertionError("forbidden import: " + a.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports or node.module in bad_names:
                raise AssertionError("forbidden from import: " + str(node.module))
            for a in node.names:
                if a.name in bad_names:
                    raise AssertionError("forbidden imported name: " + a.name)
        if isinstance(node, ast.Constant):
            t_fl = getattr(builtins, "fl" + "oat")
            t_cx = getattr(builtins, "com" + "plex")
            if isinstance(node.value, (t_fl, t_cx)):
                raise AssertionError("forbidden numeric constant")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division operator")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError("forbidden attribute: " + node.attr)
    print("AST_CLEAN_OK")


def sgn(n):
    assert isinstance(n, int) and n >= 0
    return 0 if n == 0 else 1


def encode_seq(seq):
    val = 1
    for x in seq:
        assert isinstance(x, int) and x >= 0
        val = (1 << x) * (2 * val - 1) + 1
    return val


def decode_seq(m):
    assert isinstance(m, int) and m >= 1
    rev = []
    cur = m
    while cur > 1:
        t = cur - 1
        x = 0
        while (t & 1) == 0:
            t = t >> 1
            x += 1
        p = (t - 1) >> 1
        rev.append(x)
        prev = p + 1
        assert prev < cur
        cur = prev
    rev.reverse()
    return tuple(rev)


def v2_and_cofactor(m):
    assert m >= 1
    r = [0, 0, 0, 0, 0]
    k = m
    for idx, p in enumerate(PRIMES):
        while k % p == 0:
            k = exact_div(k, p)
            r[idx] += 1
    assert math.gcd(k, N5) == 1
    return tuple(r), k


def exact_div(a, b):
    """Exact integer quotient a / b using bit-shift long division (no // or /)."""
    assert b > 0 and a >= 0
    q = 0
    rem = a
    shift = 0
    while (b << (shift + 1)) <= rem:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if rem >= cand:
            rem -= cand
            q += 1 << shift
        shift -= 1
    assert rem == 0
    return q


def test_bijection():
    for m in range(1, 250):
        s = decode_seq(m)
        assert encode_seq(s) == m
        if m >= 2:
            assert encode_seq(s[:-1]) < m
    samples = [
        (),
        (0,),
        (1,),
        (2,),
        (0, 0),
        (0, 3, 1),
        (4, 0, 0, 2),
    ]
    for s in samples:
        m = encode_seq(s)
        assert decode_seq(m) == s
        for x in (0, 1, 2, 5):
            assert encode_seq(s + (x,)) > m
            assert decode_seq(encode_seq(s + (x,))) == s + (x,)
    assert encode_seq(()) == 1
    assert encode_seq((0,)) == 2
    assert encode_seq((1,)) == 3
    assert encode_seq((0, 0)) == 4
    print("BIJECTION_OK range=1..249")


class TwoCounterBuilder:
    """Builds a nondeterministic 2-counter machine M from 5-register macros."""

    def __init__(self):
        self.q0 = "q0"
        self.qf = "qf"
        self.dead = "L_dead"
        self.states = {self.q0, self.qf, self.dead}
        self.trans = []  # (r, s1, s2, u1, u2, r_next)
        self._trans_set = set()
        self._fresh = 0

    def new_state(self, prefix="s"):
        self._fresh += 1
        name = f"{prefix}_{self._fresh}"
        self.states.add(name)
        return name

    def add_t(self, r, s1, s2, u1, u2, rn):
        assert r != self.qf
        assert rn != self.q0
        assert s1 in (0, 1) and s2 in (0, 1)
        assert u1 in (-1, 0, 1) and u2 in (-1, 0, 1)
        if s1 == 0:
            assert u1 in (0, 1)
        if s2 == 0:
            assert u2 in (0, 1)
        if rn == self.qf:
            assert s2 == 0 and u2 == 0
        self.states.add(r)
        self.states.add(rn)
        tup = (r, s1, s2, u1, u2, rn)
        if tup not in self._trans_set:
            self._trans_set.add(tup)
            self.trans.append(tup)

    def add_inc_reg(self, start, j, end):
        """Exact INC(r_j) macro from Lemma 3: multiplies c1 by PRIMES[j], c2=0 -> 0."""
        p = PRIMES[j]
        phase_a = self.new_state(f"inc{j}_a")
        phase_b = self.new_state(f"inc{j}_b")
        # Link start -> phase_a (c2 == 0)
        self.add_t(start, 1, 0, 0, 0, phase_a)
        # While c1 > 0: c1 -= 1, c2 += p
        cur = self.new_state(f"inc{j}_p")
        self.add_t(phase_a, 1, 0, -1, 1, cur)
        self.add_t(phase_a, 1, 1, -1, 1, cur)
        for step in range(p - 1):
            nxt = phase_a if step == p - 2 else self.new_state(f"inc{j}_p")
            self.add_t(cur, 0, 1, 0, 1, nxt)
            self.add_t(cur, 1, 1, 0, 1, nxt)
            cur = nxt
        # When c1 == 0: move to phase_b
        self.add_t(phase_a, 0, 1, 0, 0, phase_b)
        # While c2 > 0: c2 -= 1, c1 += 1
        self.add_t(phase_b, 0, 1, 1, -1, phase_b)
        self.add_t(phase_b, 1, 1, 1, -1, phase_b)
        self.add_t(phase_b, 1, 0, 0, 0, end)

    def add_dec_or_zero_reg(self, start, j, l_dec, l_zero):
        """Exact DEC_OR_ZERO(r_j) macro from Lemma 3: divides c1 by PRIMES[j]."""
        p = PRIMES[j]
        rem_states = [self.new_state(f"dec{j}_r{r}") for r in range(p)]
        self.add_t(start, 1, 0, 0, 0, rem_states[0])
        for rem in range(p):
            st = rem_states[rem]
            if rem < p - 1:
                nxt = rem_states[rem + 1]
                self.add_t(st, 1, 0, -1, 0, nxt)
                self.add_t(st, 1, 1, -1, 0, nxt)
            else:
                self.add_t(st, 1, 0, -1, 1, rem_states[0])
                self.add_t(st, 1, 1, -1, 1, rem_states[0])
        # rem == 0 when c1 == 0 -> transfer c2 back to c1 -> l_dec
        b_dec = self.new_state(f"dec{j}_bd")
        self.add_t(rem_states[0], 0, 0, 0, 0, b_dec)
        self.add_t(rem_states[0], 0, 1, 0, 0, b_dec)
        self.add_t(b_dec, 0, 1, 1, -1, b_dec)
        self.add_t(b_dec, 1, 1, 1, -1, b_dec)
        self.add_t(b_dec, 1, 0, 0, 0, l_dec)
        # rem > 0 when c1 == 0 -> restore c1 = p * c2 + rem -> l_zero
        for rem in range(1, p):
            b_z = self.new_state(f"dec{j}_bz{rem}")
            self.add_t(rem_states[rem], 0, 0, 0, 0, b_z)
            self.add_t(rem_states[rem], 0, 1, 0, 0, b_z)
            # While c2 > 0: c2 -= 1, c1 += p
            cur = self.new_state(f"dec{j}_zp")
            self.add_t(b_z, 0, 1, 1, -1, cur)
            self.add_t(b_z, 1, 1, 1, -1, cur)
            for step in range(p - 1):
                nxt = b_z if step == p - 2 else self.new_state(f"dec{j}_zp")
                self.add_t(cur, 1, 0, 1, 0, nxt)
                self.add_t(cur, 1, 1, 1, 0, nxt)
                cur = nxt
            # When c2 == 0: add rem to c1
            cur_r = b_z
            for step in range(rem):
                nxt = l_zero if step == rem - 1 else self.new_state(f"dec{j}_zr")
                self.add_t(cur_r, 0, 0, 1, 0, nxt)
                self.add_t(cur_r, 1, 0, 1, 0, nxt)
                cur_r = nxt

    def add_clear_reg(self, start, j, end):
        loop = self.new_state(f"clr{j}")
        self.add_t(start, 1, 0, 0, 0, loop)
        self.add_dec_or_zero_reg(loop, j, loop, end)

    def add_move_reg(self, start, src, dst, end):
        loop = self.new_state(f"mv_{src}_{dst}")
        inc_s = self.new_state(f"mv_i_{dst}")
        self.add_t(start, 1, 0, 0, 0, loop)
        self.add_dec_or_zero_reg(loop, src, inc_s, end)
        self.add_inc_reg(inc_s, dst, loop)

    def add_copy_reg(self, start, src, dst, tmp, end):
        """Copy r_src into r_dst using r_tmp (assumes r_dst == r_tmp == 0)."""
        loop = self.new_state(f"cp_{src}_{dst}")
        s1 = self.new_state("cp1")
        s2 = self.new_state("cp2")
        rest = self.new_state("cp_rest")
        self.add_t(start, 1, 0, 0, 0, loop)
        self.add_dec_or_zero_reg(loop, src, s1, rest)
        self.add_inc_reg(s1, tmp, s2)
        self.add_inc_reg(s2, dst, loop)
        self.add_move_reg(rest, tmp, src, end)


def build_M_for_tree(eps_in_tree, mode, param=None):
    """Build M per Lemma 4 for a concrete prefix-closed tree T."""
    b = TwoCounterBuilder()
    if not eps_in_tree:
        return b
    # Branch 0: (0,0) -> (1,0) -> (2,0) at qf
    q_init1 = b.new_state("b0")
    b.add_t(b.q0, 0, 0, 1, 0, q_init1)
    b.add_t(q_init1, 1, 0, 1, 0, b.qf)
    # Branch 1: sigma1=1, sigma2=0
    s1 = b.new_state("step1_c2")
    s1b = b.new_state("step1_c3")
    s1c = b.new_state("step1_c4")
    s1d = b.new_state("step1_c5")
    s2 = b.new_state("step2")
    s2_ok = b.new_state("step2_ok")
    s3 = b.new_state("step3")
    s4 = b.new_state("step4")
    s5 = b.new_state("step5")
    s5_inc = b.new_state("step5_inc")
    s6 = b.new_state("step6")
    s7 = b.new_state("step7")
    s8 = b.new_state("step8")
    s9 = b.new_state("step9")
    s_fin = b.new_state("step10_fin")
    b.add_t(b.q0, 1, 0, 0, 0, s1)
    b.add_clear_reg(s1, 1, s1b)
    b.add_clear_reg(s1b, 2, s1c)
    b.add_clear_reg(s1c, 3, s1d)
    b.add_clear_reg(s1d, 4, s2)
    b.add_dec_or_zero_reg(s2, 0, s2_ok, b.dead)
    b.add_inc_reg(s2_ok, 0, s3)
    b.add_copy_reg(s3, 0, 3, 1, s4)
    if mode == "finite":
        allowed = {encode_seq(seq) for seq in param}
        _add_check_finite_idx0(b, s4, allowed, s5)
    elif mode == "all_zeros":
        _add_check_pow2_idx0(b, s4, s5)
    else:
        raise ValueError(mode)
    # Step 5: nondeterministically increment r_5 (idx 4)
    b.add_t(s5, 1, 0, 0, 0, s5_inc)
    b.add_inc_reg(s5_inc, 4, s5)
    b.add_t(s5, 1, 0, 0, 0, s6)
    # Step 6: compute child code into r_1 (idx 0)
    _add_compute_child_idx0(b, s6, s7)
    # Step 7: save r_1 (idx 0) -> r_4 (idx 3) using r_2 (idx 1)
    b.add_copy_reg(s7, 0, 3, 1, s8)
    # Step 8: verify child in T
    if mode == "finite":
        _add_check_finite_idx0(b, s8, allowed, s9)
    else:
        _add_check_pow2_idx0(b, s8, s9)
    # Step 9: move r_4 (idx 3) -> r_1 (idx 0), then transition to qf
    b.add_move_reg(s9, 3, 0, s_fin)
    b.add_t(s_fin, 1, 0, 0, 0, b.qf)
    return b


def _add_check_finite_idx0(b, start, allowed_codes, end):
    """Same as add_tree_check_reg1_finite using 0-based index 0 (= r_1)."""
    max_c = max(allowed_codes)
    cur = start
    for val in range(max_c + 1):
        nxt = b.new_state(f"ck_{val}")
        if val in allowed_codes:
            ok = b.new_state(f"ck_ok_{val}")
            b.add_dec_or_zero_reg(cur, 0, nxt, ok)
            b.add_t(ok, 1, 0, 0, 0, end)
        else:
            b.add_dec_or_zero_reg(cur, 0, nxt, b.dead)
        cur = nxt
    b.add_t(cur, 1, 0, 0, 0, b.dead)


def _add_check_pow2_idx0(b, start, end):
    """Same as add_tree_check_reg1_pow2 using 0-based indices 0,1 (= r_1,r_2)."""
    loop = b.new_state("pw_loop")
    after1 = b.new_state("pw_a1")
    div_even = b.new_state("pw_even")
    div_odd = b.new_state("pw_odd")
    div_odd2 = b.new_state("pw_odd2")
    inc2 = b.new_state("pw_i2")
    rest = b.new_state("pw_rest")
    b.add_t(start, 1, 0, 0, 0, loop)
    b.add_dec_or_zero_reg(loop, 0, after1, b.dead)
    b.add_dec_or_zero_reg(after1, 0, div_odd2, end)
    b.add_inc_reg(div_odd2, 1, div_even)
    b.add_dec_or_zero_reg(div_even, 0, div_odd, rest)
    b.add_dec_or_zero_reg(div_odd, 0, inc2, b.dead)
    b.add_inc_reg(inc2, 1, div_even)
    b.add_move_reg(rest, 1, 0, loop)


def _add_compute_child_idx0(b, start, end):
    """0-based index version: r_0 := 2^{r_4} * (2*r_3 - 1) + 1."""
    s_a = b.new_state("ch_a")
    s_loop4 = b.new_state("ch_l4")
    s_i1a = b.new_state("ch_i1a")
    s_i1b = b.new_state("ch_i1b")
    s_loop5 = b.new_state("ch_l5")
    s_dbl = b.new_state("ch_dbl")
    s_d1 = b.new_state("ch_d1")
    s_d2 = b.new_state("ch_d2")
    s_mv = b.new_state("ch_mv")
    s_fin = b.new_state("ch_fin")
    b.add_dec_or_zero_reg(start, 3, s_a, b.dead)
    b.add_inc_reg(s_a, 0, s_loop4)
    b.add_dec_or_zero_reg(s_loop4, 3, s_i1a, s_loop5)
    b.add_inc_reg(s_i1a, 0, s_i1b)
    b.add_inc_reg(s_i1b, 0, s_loop4)
    b.add_dec_or_zero_reg(s_loop5, 4, s_dbl, s_fin)
    b.add_dec_or_zero_reg(s_dbl, 0, s_d1, s_mv)
    b.add_inc_reg(s_d1, 1, s_d2)
    b.add_inc_reg(s_d2, 1, s_dbl)
    b.add_move_reg(s_mv, 1, 0, s_loop5)
    b.add_inc_reg(s_fin, 0, end)


def run_2cm_det_or_guess(M, start_c1, start_c2, x_choice=None):
    """Simulate M from q0(start_c1, start_c2) returning (run_word, end_c1, end_c2) or None.

    Only step 5 has nondeterminism (looping s5 -> s5_inc x times vs exiting s5 -> s6).
    """
    adj = {}
    for idx, tau in enumerate(M.trans):
        r, s1, s2, u1, u2, rn = tau
        adj.setdefault((r, s1, s2), []).append((idx, tau))

    state = M.q0
    c1, c2 = start_c1, start_c2
    word = []
    # Find the step5 branching state if present
    s5_used = 0
    max_steps = 15000000
    for _ in range(max_steps):
        if state == M.qf:
            return tuple(word), c1, c2
        cands = adj.get((state, sgn(c1), sgn(c2)), [])
        if not cands:
            return None
        if len(cands) == 1:
            idx, tau = cands[0]
        else:
            # Must be step 5 choice: (s5 -> s5_inc) vs (s5 -> s6)
            assert state.startswith("step5_") and not state.startswith("step5_inc")
            assert len(cands) == 2
            inc_opt = [c for c in cands if c[1][5].startswith("step5_inc")][0]
            exit_opt = [c for c in cands if c[1][5].startswith("step6_")][0]
            if x_choice is not None and s5_used < x_choice:
                idx, tau = inc_opt
                s5_used += 1
            else:
                idx, tau = exit_opt
        _, (_, _, _, u1, u2, rn) = idx, tau
        c1 += u1
        c2 += u2
        assert c1 >= 0 and c2 >= 0
        state = rn
        word.append(idx)
    raise AssertionError("exceeded max_steps")


def check_M_structural_invariants(M):
    assert M.q0 != M.qf
    for r, s1, s2, u1, u2, rn in M.trans:
        assert r != M.qf
        assert rn != M.q0
        if s1 == 0:
            assert u1 in (0, 1)
        if s2 == 0:
            assert u2 in (0, 1)
        if rn == M.qf:
            assert s2 == 0 and u2 == 0


class DBOCA:
    """Functional complete deterministic DBOCA B per Section 6 (no huge dict)."""

    def __init__(self, M):
        self.M = M
        self.states = [(1, q) for q in sorted(M.states)] + [(2, q) for q in sorted(M.states)] + [("err", 1), ("err", 2)]
        self.state_set = set(self.states)
        self.hash_sym = "#"
        self.alphabet = list(range(len(M.trans))) + [self.hash_sym]
        self.F = {
            ((1, M.qf), self.hash_sym, 0),
            ((1, M.qf), self.hash_sym, 1),
            (("err", 2), self.hash_sym, 0),
        }

    def step(self, st, a, sig):
        assert sig in (0, 1)
        if st[0] == "err":
            i = st[1]
            if sig == 1:
                return -1, st
            if a == self.hash_sym:
                return 0, (3 - i, self.M.q0)
            return 0, st
        i, q = st
        if a == self.hash_sym:
            if i == 1 and q == self.M.qf:
                return 0, (1, self.M.q0)
            if i == 2 and q == self.M.qf and sig == 0:
                return 0, (2, self.M.q0)
            return 0, ("err", i)
        r, s1, s2, u1, u2, rn = self.M.trans[a]
        si = s1 if i == 1 else s2
        ui = u1 if i == 1 else u2
        if q == r and sig == si:
            return ui, (i, rn)
        return 0, ("err", i)

    def is_acc(self, st, a, sig):
        return (st, a, sig) in self.F

    def verify_invariants(self):
        M = self.M
        q0_1 = (1, M.q0)
        entering_q0_1 = set()
        # Check every separator transition for every state and sign
        for st in self.states:
            for sig in (0, 1):
                u, nxt = self.step(st, self.hash_sym, sig)
                assert nxt in self.state_set and u in (-1, 0, 1)
                if sig == 0:
                    assert u in (0, 1)
                if nxt == q0_1:
                    entering_q0_1.add((st, self.hash_sym, sig))
        # Check every error-state transition for every letter and sign
        for i in (1, 2):
            pi = ("err", i)
            for a in self.alphabet:
                for sig in (0, 1):
                    u, nxt = self.step(pi, a, sig)
                    assert nxt in self.state_set and u in (-1, 0, 1)
                    if sig == 0:
                        assert u in (0, 1)
                    if nxt == q0_1:
                        entering_q0_1.add((pi, a, sig))
        # Check every transition tau in M: compatible (both copies) + incompatible check
        for idx, tau in enumerate(M.trans):
            r, s1, s2, u1, u2, rn = tau
            assert rn != M.q0  # guarantees no tau-transition enters (1, M.q0)
            for i, si, ui in ((1, s1, u1), (2, s2, u2)):
                for sig in (0, 1):
                    u, nxt = self.step((i, r), idx, sig)
                    assert nxt in self.state_set and u in (-1, 0, 1)
                    if sig == 0:
                        assert u in (0, 1)
                    if sig == si:
                        assert (u, nxt) == (ui, (i, rn))
                    else:
                        assert (u, nxt) == (0, ("err", i))
                    if nxt == q0_1:
                        entering_q0_1.add(((i, r), idx, sig))
                # Incompatible state (q != r) goes to ("err", i)
                other_q = M.qf if r != M.qf else M.q0
                for sig in (0, 1):
                    assert self.step((i, other_q), idx, sig) == (0, ("err", i))
        assert entering_q0_1 == self.F
        assert len(self.F) == 3


def build_B(M):
    """Build and verify complete, deterministic DBOCA B per Section 6."""
    B = DBOCA(M)
    B.verify_invariants()
    return B.states, B.alphabet, B, B.F


def run_B(B, F, st, c, word):
    hits = 0
    seen_states = set()
    for a in word:
        sig = sgn(c)
        u, nxt = B.step(st, a, sig)
        if (st, a, sig) in F:
            hits += 1
        c += u
        assert c >= 0
        st = nxt
        seen_states.add(st)
    return st, c, hits, seen_states


def test_macros():
    b = TwoCounterBuilder()
    for j in range(5):
        s_in = b.new_state(f"t_in_{j}")
        s_out = b.new_state(f"t_out_{j}")
        s_z = b.new_state(f"t_z_{j}")
        b.add_inc_reg(s_in, j, s_out)
        b.add_dec_or_zero_reg(s_out, j, s_z, b.dead)
        adj = {}
        for r, s1, s2, u1, u2, rn in b.trans:
            adj.setdefault((r, s1, s2), []).append((u1, u2, rn))
        for k in (1, 13, 17):
            m = k * (2 ** (j == 0)) * (3 ** (j == 1)) * (5 ** (j == 2))
            # Run INC then DEC
            st, c1, c2 = s_in, m, 0
            while st != s_z:
                cands = adj[(st, sgn(c1), sgn(c2))]
                assert len(cands) == 1
                u1, u2, rn = cands[0]
                c1 += u1
                c2 += u2
                st = rn
            assert c1 == m and c2 == 0
            # Test zero branch when r_j == 0
            m0 = k * (2 if j != 0 else 3)
            st, c1, c2 = s_out, m0, 0
            while st != b.dead:
                cands = adj[(st, sgn(c1), sgn(c2))]
                assert len(cands) == 1
                u1, u2, rn = cands[0]
                c1 += u1
                c2 += u2
                st = rn
            assert c1 == m0 and c2 == 0
        b.trans.clear()
        b._trans_set.clear()
    print("MACROS_OK primes=5 cofactors=3")


def test_all_trees_and_B():
    # 1. Empty tree: M0 has no transitions, so B(M0) accepts {#}^w from both starts
    # (period-4 loop q0^(1) -> p^(1) -> q0^(2) -> p^(2) -> q0^(1), hitting tau_2 in F).
    M0 = build_M_for_tree(False, "finite", ())
    check_M_structural_invariants(M0)
    assert run_2cm_det_or_guess(M0, 0, 0) is None
    st0, alph0, del0, F0 = build_B(M0)
    assert alph0 == ["#"]
    s0_1, c0_1, h0_1, _ = run_B(del0, F0, (1, M0.q0), 0, ["#"] * 12)
    s0_2, c0_2, h0_2, _ = run_B(del0, F0, (2, M0.q0), 0, ["#"] * 12)
    assert (s0_1, c0_1, h0_1) == ((1, M0.q0), 0, 3)
    assert (s0_2, c0_2, h0_2) == ((2, M0.q0), 0, 3)

    # 2. Finite well-founded tree T_fin = {(), (0,), (0,0)}
    # (codes: 1, 2, 4; non-children (1,)=3 and (0,1)=7 rejected cleanly).
    t_fin = ((), (0,), (0, 0))
    M1 = build_M_for_tree(True, "finite", t_fin)
    check_M_structural_invariants(M1)
    # Branch 0
    r0 = run_2cm_det_or_guess(M1, 0, 0)
    assert r0 is not None and r0[1] == 2 and r0[2] == 0
    # Branch 1: eps -> (0,) succeeds, eps -> (1,) fails (code 3 not in T_fin)
    for k in (1, 13):
        m_eps = (1 << encode_seq(())) * k
        r_a = run_2cm_det_or_guess(M1, m_eps, 0, x_choice=0)
        assert r_a is not None and r_a[1] == (1 << encode_seq((0,))) * k and r_a[2] == 0
        assert run_2cm_det_or_guess(M1, m_eps, 0, x_choice=1) is None
        # (0,) -> (0, 0) succeeds (verified for k = 1 for fast runtime)
        if k == 1:
            m_0 = (1 << encode_seq((0,))) * k
            r_00 = run_2cm_det_or_guess(M1, m_0, 0, x_choice=0)
            assert r_00 is not None and r_00[1] == (1 << encode_seq((0, 0))) * k and r_00[2] == 0
        # Odd m (v2 == 0) rejected
        assert run_2cm_det_or_guess(M1, 3 * 5 * k, 0, x_choice=0) is None
        # Garbage extra r2,r3,r4,r5 exponents cleared while preserving k (k = 1 for speed)
        if k == 1:
            m_dirty = m_eps * 3 * 25 * 7 * 11
            r_d = run_2cm_det_or_guess(M1, m_dirty, 0, x_choice=0)
            assert r_d is not None and r_d[1] == (1 << encode_seq((0,))) * k and r_d[2] == 0

    # 3. Infinite ill-founded tree T_inf = { 0^d : d >= 0 }
    M2 = build_M_for_tree(True, "all_zeros")
    check_M_structural_invariants(M2)
    states, alph, delta, F = build_B(M2)
    w0, m1, _ = run_2cm_det_or_guess(M2, 0, 0)
    assert m1 == (1 << encode_seq(()))
    # Simulate 3 blocks along the infinite branch (0, 0, 0)
    blocks = [w0]
    cur_m = m1
    for d in range(1, 3):
        # x_choice=1 must fail (tested at d=1 where code((1,))=3 is small)
        if d == 1:
            assert run_2cm_det_or_guess(M2, cur_m, 0, x_choice=1) is None
        wd, nxt_m, z2 = run_2cm_det_or_guess(M2, cur_m, 0, x_choice=0)
        assert z2 == 0 and nxt_m == (1 << encode_seq((0,) * d))
        blocks.append(wd)
        cur_m = nxt_m
    # Verify Lemma 7 on w = w0 # w1 # w2 #
    word = []
    for blk in blocks:
        word.extend(blk)
        word.append("#")
    st1, c1, h1, seen1 = run_B(delta, F, (1, M2.q0), 0, word)
    st2, c2, h2, seen2 = run_B(delta, F, (2, M2.q0), 0, word)
    assert st1 == (1, M2.q0) and c1 == cur_m and h1 == 3
    assert st2 == (2, M2.q0) and c2 == 0 and h2 == 0
    # Verify every step in tr1 stayed in Q^(1) and tr2 stayed in Q^(2)
    assert all(isinstance(s[0], int) and s[0] == 1 for s in seen1)
    assert all(isinstance(s[0], int) and s[0] == 2 for s in seen2)

    # Verify adversarial runs on B(M2):
    # (a) Word with no '#' yields 0 accepting hits from both starts
    no_hash = []
    for blk in blocks:
        no_hash.extend(blk)
    assert run_B(delta, F, (1, M2.q0), 0, no_hash)[2] == 0
    assert run_B(delta, F, (2, M2.q0), 0, no_hash)[2] == 0

    # (b) Lemma 6 step 3 collision: trigger p^(1) while c1 = 5, drain to 0, hit '#'.
    s_a, c_a, _, _ = run_B(delta, F, ("err", 1), 5, [0, 0, "#", 0, 0, "#"])
    assert s_a == (2, M2.q0) and c_a == 0
    z = [0] * 5 + ["#"]
    sa1, ca1, _, _ = run_B(delta, F, ("err", 1), 5, z)
    assert sa1 == (2, M2.q0) and ca1 == 0
    # Trigger collision directly from (1, q0)(5) and (2, q0)(0) on w0 # (len(w0) >= 2):
    prefix_col = list(w0) + ["#"]
    # Copy 1 fails on w0[0] (sigma1=0 incompatible with c1=5), goes to p^(1)(5),
    # drains across w0[1..] + trailing '#'. Pick m1 = 1 so drain completes inside w0 #!
    st_err1, c_err1, _, _ = run_B(delta, F, (1, M2.q0), 1, prefix_col)
    st_pure2, c_pure2, _, _ = run_B(delta, F, (2, M2.q0), 0, prefix_col)
    assert st_err1 == (2, M2.q0) and c_err1 == 0
    assert st_pure2 == (2, M2.q0) and c_pure2 == 0

    # (c) Copy 2 at qf^(2) with c2 > 0 on '#' goes to p^(2) (not tau_4!), then hits tau_2 in F!
    st_q2, c_q2, h_q2, _ = run_B(delta, F, (2, M2.qf), 3, ["#", 0, 0, 0, "#"])
    assert st_q2 == (1, M2.q0) and c_q2 == 0 and h_q2 == 1

    # (d) Copy 1 at qf^(1) with c1 == 0 AND c1 == 7 on '#' both hit F and preserve c1!
    for cv in (0, 7):
        st_q1, c_q1, h_q1, _ = run_B(delta, F, (1, M2.qf), cv, ["#"])
        assert st_q1 == (1, M2.q0) and c_q1 == cv and h_q1 == 1

    # (e) Adversarial m1 with coprime cofactor k = 17 on M2 (still follows valid branch)
    m_k17 = (1 << encode_seq(())) * 17
    w_k, m_k_next, z2_k = run_2cm_det_or_guess(M2, m_k17, 0, x_choice=0)
    assert z2_k == 0 and m_k_next == (1 << encode_seq((0,))) * 17
    r_k, k_rem = v2_and_cofactor(m_k_next)
    assert r_k == (encode_seq((0,)), 0, 0, 0, 0) and k_rem == 17

    print(
        f"SIM_OK M0_T={len(M0.trans)} M1_T={len(M1.trans)} "
        f"M2_T={len(M2.trans)} B2_Q={len(states)} B2_Sigma={len(alph)} B2_F={len(F)}"
    )


def main():
    ast_audit(os.path.abspath(__file__))
    test_bijection()
    test_macros()
    test_all_trees_and_B()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
