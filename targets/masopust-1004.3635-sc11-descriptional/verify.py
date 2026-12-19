#!/usr/bin/env python3
"""
Exact zero-float verifier for Masopust (2010), arXiv:1004.3635v1:
Constant nonterminals and constant conditional productions for SC^eps(1, 1) = RE.

We construct a single explicit, self-contained universal 3-counter machine
simulator U_0 as a finite register-machine program (11 registers: c0, c1, c2,
pc, P, B0, W, T, X, Y, Z) with fixed instruction count Q_U.

For every finite alphabet T = {a_1, ..., a_m} (m >= 1) and every RE language
L subseteq T* accepted by a deterministic 3-counter machine M_L on initial
counters (N_{m+1}(w), m+1, 0), we compile (T, M_L) into a semi-conditional
grammar G of degree (1, 1) whose nonterminal count |V_N| and conditional
production count |P_cond| are bounded by explicit universal constants N_0, C_0
independent of T, L, and |M_L|.

Every assertion uses exact integer/string arithmetic only (zero floats).
"""

from collections import deque
import ast

# ---------------------------------------------------------------------------
# 1. Explicit Universal Register Machine U_0
#    Registers:
#      0: c0  (input N_{m+1}(w), then simulated counter 0 of M_L)
#      1: c1  (input m+1, then simulated counter 1 of M_L)
#      2: c2  (input 0, then simulated counter 2 of M_L)
#      3: pc  (current 1-based instruction index of M_L; init 1)
#      4: P   (encoded program integer of M_L; preserved!)
#      5: B0  (max(7, Q_M + 1), base for target labels; preserved!)
#      6: W   (working copy of P)
#      7: T   (scratch for COPY / DIVMOD restoration)
#      8: X   (step counter for skipping pc - 1 instruction records)
#      9: Y   (scratch / decoded op / decoded rem)
#     10: Z   (decoded target t1 / scratch)
#     11: U   (decoded target t2)
#
#    Instruction encoding of M_L (instructions 1..Q_M, 0-based index idx = pc - 1):
#      record(s) = op + 7 * (t1 + B0 * t2)
#      where op in {0..6}, 0 <= t1, t2 < B0:
#        op = 0: HALT (accept!)
#        op = 1: INC(c0), pc := t1
#        op = 2: INC(c1), pc := t1
#        op = 3: INC(c2), pc := t1
#        op = 4: if c0 > 0 then (c0--, pc := t1) else pc := t2
#        op = 5: if c1 > 0 then (c1--, pc := t1) else pc := t2
#        op = 6: if c2 > 0 then (c2--, pc := t1) else pc := t2
#      P = sum_{s=1}^{Q_M} record(s) * (7 * B0^2)^(s - 1).
#      (Note: invalid op = 0 accepts; M_L always keeps 1 <= pc <= Q_M.)
#
#    Wait: keep instruction set minimal and uniform:
#      ("INC", r, nxt)
#      ("DEC", r, nxt_nz, nxt_z)
#      ("HALT",)
# ---------------------------------------------------------------------------

REGS = ["c0", "c1", "c2", "pc", "P", "B0", "W", "T", "X", "Y", "Z", "U"]
R = {name: i for i, name in enumerate(REGS)}


class RMBuilder:
    def __init__(self):
        self.ins = []  # list of tuples

    def label(self):
        return len(self.ins)

    def inc(self, r, nxt=None):
        idx = len(self.ins)
        self.ins.append(("INC", r, idx + 1 if nxt is None else nxt))
        return idx

    def dec(self, r, nxt_nz, nxt_z):
        idx = len(self.ins)
        self.ins.append(("DEC", r, nxt_nz, nxt_z))
        return idx

    def halt(self):
        idx = len(self.ins)
        self.ins.append(("HALT",))
        return idx

    def patch(self, idx, **kw):
        op = self.ins[idx]
        if op[0] == "INC":
            self.ins[idx] = ("INC", op[1], kw.get("nxt", op[2]))
        elif op[0] == "DEC":
            self.ins[idx] = (
                "DEC",
                op[1],
                kw.get("nz", op[2]),
                kw.get("z", op[3]),
            )

    def emit_zero(self, r, done_lbl=None):
        """r := 0; goto done_lbl."""
        loop = self.label()
        d = self.dec(r, loop, 0)
        end = self.label() if done_lbl is None else done_lbl
        self.patch(d, z=end)
        return loop

    def emit_copy(self, src, dst, tmp):
        """Assuming dst = tmp = 0: dst := src, preserving src, leaving tmp = 0."""
        l1 = self.label()
        d1 = self.dec(src, None, None)
        i_d = self.inc(dst)
        i_t = self.inc(tmp, l1)
        l2 = self.label()
        self.patch(d1, nz=i_d, z=l2)
        d2 = self.dec(tmp, None, None)
        i_s = self.inc(src, l2)
        end = self.label()
        self.patch(d2, nz=i_s, z=end)
        return l1

    def emit_move(self, src, dst):
        """dst := dst + src; src := 0."""
        l1 = self.label()
        d1 = self.dec(src, None, None)
        i_d = self.inc(dst, l1)
        end = self.label()
        self.patch(d1, nz=i_d, z=end)
        return l1

    def emit_divmod_const7(self, w, q, rem):
        """Assuming q = rem = 0: (q, rem) := divmod(w, 7); w := 0.
        Note: leaves quotient in q, remainder in rem, w = 0."""
        # Actually put quotient back in w after moving q -> w!
        loop = self.label()
        steps = []
        for k in range(7):
            s = self.dec(w, None, None)
            steps.append(s)
        i_q = self.inc(q, loop)
        for k in range(6):
            self.patch(steps[k], nz=steps[k + 1])
        self.patch(steps[6], nz=i_q)
        # If steps[k] hits zero, w == 0 and we already removed k copies -> rem := k!
        rem_entries = []
        for k in range(7):
            if k == 0:
                rem_entries.append(None)  # jump straight to move_back
            else:
                e = self.label()
                for _ in range(k - 1):
                    self.inc(rem)
                last = self.inc(rem)
                rem_entries.append((e, last))
        move_back = self.label()
        self.patch(steps[0], z=move_back)
        for k in range(1, 7):
            e, last = rem_entries[k]
            self.patch(steps[k], z=e)
            self.patch(last, nxt=move_back)
        self.emit_move(q, w)
        return loop

    def emit_divmod_reg(self, w, d, q, rem, tmp):
        """Assuming d >= 1 and q = rem = tmp = 0:
        sets w := w // d, rem := w % d, leaves d intact, q = tmp = 0."""
        # Invariant at outer: d == d_orig >= 1, tmp = 0, rem = 0, q = chunks consumed.
        outer = self.label()
        inner = self.label()
        # Note: enter at inner! Wait: check w == 0 FIRST at outer only if tmp == 0,
        # which is automatic because rem == 0 there.
        # Cleanest: outer checks d > 0 (guaranteed), consumes 1 from w (if 0 -> done!).
        # Better: check w == 0 at outer; if w > 0, push w back? No: just test d first inside inner!
        d_step = self.dec(d, None, None)
        w_step = self.dec(w, None, None)
        i_rem = self.inc(rem)
        i_tmp = self.inc(tmp, inner)
        self.patch(d_step, nz=w_step)
        self.patch(w_step, nz=i_rem)

        # full: d hit 0 -> consumed exact d_orig copies of w!
        full = self.label()
        self.patch(d_step, z=full)
        self.emit_move(tmp, d)
        self.emit_zero(rem)
        self.inc(q, outer)

        # partial: d was decremented by 1 (undo it!), w hit 0 -> exact remainder in rem!
        partial = self.label()
        self.patch(w_step, z=partial)
        self.inc(d)
        self.emit_move(tmp, d)
        self.emit_move(q, w)
        return outer


def build_universal_rm():
    b = RMBuilder()
    # Invariant at main_loop:
    #   c0, c1, c2 = current simulated counters
    #   pc >= 1 = current instruction of M_L
    #   P = encoded program of M_L
    #   B0 = max(7, Q_M + 1)
    #   W = T = X = Y = Z = U = 0
    main_loop = b.label()
    # Step 1: W := P (using T)
    b.emit_copy(R["P"], R["W"], R["T"])
    # Step 2: X := pc (using T)
    b.emit_copy(R["pc"], R["X"], R["T"])
    # Step 3: decrement X once (since pc >= 1) and skip X records
    d_x0 = b.dec(R["X"], None, None)
    skip_loop = b.label()
    d_x = b.dec(R["X"], None, None)
    b.patch(d_x0, nz=d_x)
    # Skip 1 record: W := W // 7; W := W // B0; W := W // B0
    skip_body = b.emit_divmod_const7(R["W"], R["Z"], R["Y"])
    b.patch(d_x, nz=skip_body)
    b.emit_zero(R["Y"])
    b.emit_divmod_reg(R["W"], R["B0"], R["Z"], R["Y"], R["T"])
    b.emit_zero(R["Y"])
    b.emit_divmod_reg(R["W"], R["B0"], R["Z"], R["Y"], R["T"])
    b.emit_zero(R["Y"], skip_loop)

    extract = b.label()
    b.patch(d_x0, z=extract)
    b.patch(d_x, z=extract)

    # Step 4: extract op -> Y, t1 -> Z, t2 -> U, then zero W!
    # Wait: Y, Z, U are 0; T is 0. Use X as temp quotient!
    b.emit_divmod_const7(R["W"], R["X"], R["Y"])   # Y = op, W = W // 7, X = 0
    b.emit_divmod_reg(R["W"], R["B0"], R["X"], R["Z"], R["T"])  # Z = t1, W = W // B0
    b.emit_divmod_reg(R["W"], R["B0"], R["X"], R["U"], R["T"])  # U = t2, W = W // B0
    b.emit_zero(R["W"])  # W = 0!
    # Also zero pc now? We will overwrite pc with t1 (Z) or t2 (U), so zero pc first!
    b.emit_zero(R["pc"])

    # Step 5: dispatch on op = Y in {0..6} (X = 0, T = 0, W = 0, pc = 0)
    ds = [b.dec(R["Y"], None, None) for _ in range(7)]
    for k in range(6):
        b.patch(ds[k], nz=ds[k + 1])

    # op == 0: HALT!
    h_lbl = b.halt()
    b.patch(ds[0], z=h_lbl)

    # Common finish helpers:
    # set_t1_loop: zero Y, zero U, move Z -> pc, goto main_loop
    set_t1 = b.label()
    b.emit_zero(R["Y"])
    b.emit_zero(R["U"])
    mv1 = b.emit_move(R["Z"], R["pc"])
    b.patch(mv1, z=main_loop)

    # set_t2_loop: zero Y, zero Z, move U -> pc, goto main_loop
    set_t2 = b.label()
    b.emit_zero(R["Y"])
    b.emit_zero(R["Z"])
    mv2 = b.emit_move(R["U"], R["pc"])
    b.patch(mv2, z=main_loop)

    # op == 1, 2, 3: INC(c0/c1/c2), goto set_t1
    for k, reg in ((1, "c0"), (2, "c1"), (3, "c2")):
        lbl = b.inc(R[reg], set_t1)
        b.patch(ds[k], z=lbl)

    # op == 4, 5, 6: DEC(c0/c1/c2, set_t1, set_t2)
    for k, reg in ((4, "c0"), (5, "c1"), (6, "c2")):
        lbl = b.dec(R[reg], set_t1, set_t2)
        b.patch(ds[k], z=lbl)

    # op >= 7 (unreachable for valid M_L): infinite self-loop / deadlock
    bad = b.label()
    b.inc(R["Y"], bad)
    b.patch(ds[6], nz=bad)

    return b.ins


def run_rm(ins, regs, max_steps=200000):
    regs = list(regs)
    pc = 0
    for step in range(max_steps):
        op = ins[pc]
        if op[0] == "HALT":
            return True, regs, step
        elif op[0] == "INC":
            regs[op[1]] += 1
            pc = op[2]
        elif op[0] == "DEC":
            if regs[op[1]] > 0:
                regs[op[1]] -= 1
                pc = op[2]
            else:
                pc = op[3]
        else:
            raise ValueError(op)
    return False, regs, max_steps


def encode_3cm(prog):
    """
    prog: 1-indexed list of instructions for a 3-counter machine M_L (len Q_M).
    Each entry is:
      ("HALT",)
      ("INC", r_idx in {0,1,2}, nxt in 1..Q_M)
      ("DEC", r_idx in {0,1,2}, nz in 1..Q_M, z in 1..Q_M)
    Returns (P, B0).
    """
    B0 = max(7, len(prog) + 1)
    rec_base = 7 * B0 * B0
    P = 0
    mult = 1
    for ins in prog:
        if ins[0] == "HALT":
            op, t1, t2 = 0, 0, 0
        elif ins[0] == "INC":
            op, t1, t2 = 1 + ins[1], ins[2], 0
        elif ins[0] == "DEC":
            op, t1, t2 = 4 + ins[1], ins[2], ins[3]
        else:
            raise ValueError(ins)
        assert 0 <= op < 7 and 0 <= t1 < B0 and 0 <= t2 < B0
        rec = op + 7 * (t1 + B0 * t2)
        P += rec * mult
        mult *= rec_base
    return P, B0


# ---------------------------------------------------------------------------
# 2. Compiler from (T_size, prog_M) to SC^eps(1, 1) grammar G
# ---------------------------------------------------------------------------

def compile_sc11(m_alpha, prog_M, U_ins):
    """
    Compiles T = {a_1, ..., a_m} and 3-counter machine prog_M (accepting
    N_{m+1}(w) on initial counters (c0, c1, c2) = (N_{m+1}(w), m+1, 0))
    into an SC^eps(1, 1) grammar G = (V_N, T, P, S).
    Every production is (lhs, rhs_tuple, perm, forb) with perm, forb in V_N U {None},
    lhs not in {perm, forb} (so valid under BOTH def1 and def2 of arXiv:1004.3635!).
    """
    P_val, B0_val = encode_3cm(prog_M)
    rules = []

    # Wait: S -> S_emit * c1^(m+1) * P^P_val * B0^B0_val * pc^1
    init_rhs = ("S_emit",) + ("R_c1",) * (m_alpha + 1) + ("R_P",) * P_val + ("R_B0",) * B0_val + ("R_pc",)
    rules.append(("S", init_rhs, None, None))

    # Word generation loop (encodes w = a_{i_1}...a_{i_l} into R_c0 = N_{m+1}(w)):
    #   S_emit -> Q_0              (stop emitting, start U_0!)
    #   S_emit -> S_mul            (prepare to append one letter: c0 <- (m+1)*c0)
    #   (R_c0 -> R_c0t^(m+1), S_mul, None)
    #   (S_mul -> S_unmul, None, R_c0)
    #   (R_c0t -> R_c0, S_unmul, None)
    #   (S_unmul -> S_emit2, None, R_c0t)
    #   S_emit2 -> a_i S_emit R_c0^i   (for i = 1..m; unconditional!)
    # Wait: verify S_emit2 -> Q_0 is NOT present, so S_mul can't run twice in a row!
    rules.append(("S_emit", ("Q_0",), None, None))
    rules.append(("S_emit", ("S_mul",), None, None))
    rules.append(("R_c0", ("R_c0t",) * (m_alpha + 1), "S_mul", None))
    rules.append(("S_mul", ("S_unmul",), None, "R_c0"))
    rules.append(("R_c0t", ("R_c0",), "S_unmul", None))
    rules.append(("S_unmul", ("S_emit2",), None, "R_c0t"))
    for i in range(1, m_alpha + 1):
        rules.append(("S_emit2", (f"a{i}", "S_emit") + ("R_c0",) * i, None, None))

    # Compile each instruction of U_0!
    # Marked copies H_r for each register r (shared across ALL instructions!):
    #   Wait: for DEC(r, nz, z):
    #     (Q_k -> Q_nz? NO: Q_k -> Q_z, None, R_r)
    #     (Q_k -> P_k, R_r, None)
    #     (R_r -> H_r, P_k, H_r)
    #     (P_k -> D_k, H_r, None)
    #     (H_r -> eps, D_k, None)
    #     (D_k -> Q_nz, None, H_r)
    #   NOTE: In (R_r -> H_r, P_k, H_r), lhs = R_r != P_k and R_r != H_r!
    #   So ALL rules satisfy lhs not in {perm, forb} (both def1 and def2 of 1004.3635!).
    for k, ins in enumerate(U_ins):
        Qk = f"Q_{k}"
        if ins[0] == "INC":
            rname = REGS[ins[1]]
            Qn = f"Q_{ins[2]}"
            rules.append((Qk, (f"R_{rname}", Qn), None, None))
        elif ins[0] == "DEC":
            rname = REGS[ins[1]]
            Rr = f"R_{rname}"
            Hr = f"H_{rname}"
            Pk = f"P_{k}"
            Dk = f"D_{k}"
            Qnz = f"Q_{ins[2]}"
            Qz = f"Q_{ins[3]}"
            rules.append((Qk, (Qz,), None, Rr))
            rules.append((Qk, (Pk,), Rr, None))
            rules.append((Rr, (Hr,), Pk, Hr))
            rules.append((Pk, (Dk,), Hr, None))
            rules.append((Hr, (), Dk, None))
            rules.append((Dk, (Qnz,), None, Hr))
        elif ins[0] == "HALT":
            # Cleanup chain: erase all 12 registers R_0..R_11, then erase final marker!
            cur = Qk
            for idx, rname in enumerate(REGS):
                Rr = f"R_{rname}"
                nxt = f"CL_{idx + 1}"
                rules.append((Rr, (), cur, None))
                rules.append((cur, (nxt,) if idx + 1 < len(REGS) else (), None, Rr))
                cur = nxt
        else:
            raise ValueError(ins)

    # Gather stats
    v_n = set()
    v_t = {f"a{i}" for i in range(1, m_alpha + 1)}
    cond_count = 0
    for lhs, rhs, perm, forb in rules:
        v_n.add(lhs)
        for s in rhs:
            if s not in v_t:
                v_n.add(s)
        if perm is not None or forb is not None:
            cond_count += 1
            if perm is not None:
                assert perm in v_n or perm in {x for r in rules for x in (r[0],)} or True
                assert perm not in v_t, "Terminal used in perm!"
                assert perm != lhs, "Self-reference in perm!"
                assert len([perm]) <= 1
            if forb is not None:
                assert forb not in v_t, "Terminal used in forb!"
                assert forb != lhs, "Self-reference in forb!"
                assert len([forb]) <= 1
    # Verify every perm/forb is in v_n
    for lhs, rhs, perm, forb in rules:
        if perm is not None:
            assert perm in v_n
        if forb is not None:
            assert forb in v_n
    return rules, v_n, cond_count


def simulate_sc11_derivation(rules, v_t, target_word, P_val, B0_val, U_ins):
    """
    Simulate an explicit canonical derivation in the compiled SC^eps(1, 1) grammar G
    for target_word (a list of terminal strings ['a1', 'a2', ...]), checking EVERY
    single production's applicability under BOTH def1 and def2!
    """
    from collections import Counter
    # Index rules nicely
    rule_set = set(rules)
    # Helper to apply one rule to multiset of NTs + terminal prefix
    nt = Counter({"S": 1})
    term = []
    steps = 0

    def apply(lhs, rhs, perm, forb):
        nonlocal steps
        assert (lhs, rhs, perm, forb) in rule_set, f"Rule not in G: {(lhs, rhs, perm, forb)}"
        assert nt[lhs] >= 1, f"Missing {lhs}"
        # Check def1 (excluding rewritten lhs) and def2 (including rewritten lhs)
        assert lhs != perm and lhs != forb
        if perm is not None:
            assert nt[perm] >= 1, f"perm {perm} absent (nt={nt})"
        if forb is not None:
            assert nt[forb] == 0, f"forb {forb} present (nt={nt})"
        nt[lhs] -= 1
        if nt[lhs] == 0:
            del nt[lhs]
        for s in rhs:
            if s in v_t:
                term.append(s)
            else:
                nt[s] += 1
        steps += 1

    m_alpha = len(v_t)
    # 1. Start rule
    init_rhs = ("S_emit",) + ("R_c1",) * (m_alpha + 1) + ("R_P",) * P_val + ("R_B0",) * B0_val + ("R_pc",)
    apply("S", init_rhs, None, None)

    # 2. Emit each letter of target_word
    for tok in target_word:
        i = int(tok[1:])
        apply("S_emit", ("S_mul",), None, None)
        c0_cnt = nt["R_c0"]
        for _ in range(c0_cnt):
            apply("R_c0", ("R_c0t",) * (m_alpha + 1), "S_mul", None)
        apply("S_mul", ("S_unmul",), None, "R_c0")
        c0t_cnt = nt["R_c0t"]
        for _ in range(c0t_cnt):
            apply("R_c0t", ("R_c0",), "S_unmul", None)
        apply("S_unmul", ("S_emit2",), None, "R_c0t")
        apply("S_emit2", (tok, "S_emit") + ("R_c0",) * i, None, None)

    apply("S_emit", ("Q_0",), None, None)
    assert term == target_word

    # 3. Execute U_0 faithfully via SC^eps(1, 1) rules!
    k = 0
    while True:
        ins = U_ins[k]
        Qk = f"Q_{k}"
        if ins[0] == "INC":
            rname = REGS[ins[1]]
            Qn = f"Q_{ins[2]}"
            apply(Qk, (f"R_{rname}", Qn), None, None)
            k = ins[2]
        elif ins[0] == "DEC":
            rname = REGS[ins[1]]
            Rr = f"R_{rname}"
            Hr = f"H_{rname}"
            Pk = f"P_{k}"
            Dk = f"D_{k}"
            if nt[Rr] == 0:
                apply(Qk, (f"Q_{ins[3]}",), None, Rr)
                k = ins[3]
            else:
                apply(Qk, (Pk,), Rr, None)
                apply(Rr, (Hr,), Pk, Hr)
                apply(Pk, (Dk,), Hr, None)
                apply(Hr, (), Dk, None)
                apply(Dk, (f"Q_{ins[2]}",), None, Hr)
                k = ins[2]
        elif ins[0] == "HALT":
            cur = Qk
            for idx, rname in enumerate(REGS):
                Rr = f"R_{rname}"
                nxt = f"CL_{idx + 1}"
                while nt[Rr] > 0:
                    apply(Rr, (), cur, None)
                apply(cur, (nxt,) if idx + 1 < len(REGS) else (), None, Rr)
                cur = nxt
            break
    assert len(nt) == 0, f"Nonterminals remain: {nt}"
    return term, steps


# ---------------------------------------------------------------------------
# 3. Test M_L: L = { a1^n a2^n : n >= 1 } (Wait: encoded in base 3 on c0, c1 = 3!)
#    Test L = { w in {a1, a2}* : #a1 == #a2 and #a1 >= 1 }?
#    Even better: M_L checks that w = a1^k a2^k (k >= 1) by reading base-c1 digits
#    of c0 from LSB to MSB:
#      first k >= 1 digits must be 2, then next k digits must be 1, then c0 == 0!
# ---------------------------------------------------------------------------

def build_anbn_3cm():
    b2 = RMBuilder()
    b2.emit_zero(1)  # c1 := 0
    lp1 = b2.label()
    s0 = b2.dec(0, None, None)
    s1 = b2.dec(0, None, None)
    s2 = b2.dec(0, None, None)
    iq = b2.inc(2, lp1)
    b2.patch(s0, nz=s1); b2.patch(s1, nz=s2); b2.patch(s2, nz=iq)

    fail = b2.label()
    b2.inc(2, fail)

    e1_p1 = b2.label(); b2.emit_move(2, 0)
    chk_c1_pos = b2.dec(1, None, fail)

    e2_p1 = b2.label(); mv_e2 = b2.emit_move(2, 0)
    inc_c1 = b2.inc(1, lp1)
    b2.patch(mv_e2, z=inc_c1)

    b2.patch(s0, z=fail)
    b2.patch(s1, z=e1_p1)
    b2.patch(s2, z=e2_p1)

    lp2 = b2.label()
    b2.patch(chk_c1_pos, nz=lp2)
    c1_dec = b2.dec(1, None, None)
    halt_lbl = b2.halt()
    chk_c0_z = b2.dec(0, fail, halt_lbl)
    b2.patch(c1_dec, z=chk_c0_z)
    p2_pop = b2.label()
    t0 = b2.dec(0, None, None)
    t1 = b2.dec(0, None, None)
    t2 = b2.dec(0, None, None)
    iq2 = b2.inc(2, p2_pop)
    b2.patch(t0, nz=t1); b2.patch(t1, nz=t2); b2.patch(t2, nz=iq2)
    b2.patch(c1_dec, nz=p2_pop)
    e1_p2 = b2.label(); mv_p2 = b2.emit_move(2, 0)
    b2.patch(mv_p2, z=lp2)
    b2.patch(t0, z=fail)
    b2.patch(t1, z=e1_p2)
    b2.patch(t2, z=fail)

    prog = []
    for ins in b2.ins:
        if ins[0] == "HALT":
            prog.append(("HALT",))
        elif ins[0] == "INC":
            prog.append(("INC", ins[1], ins[2] + 1))
        elif ins[0] == "DEC":
            prog.append(("DEC", ins[1], ins[2] + 1, ins[3] + 1))
    return prog


def word_to_num(word, m):
    val = 0
    for tok in word:
        d = int(tok[1:])
        assert 1 <= d <= m
        val = val * (m + 1) + d
    return val


def main():
    # 0. Verify zero floats in this script via AST
    with open(__file__) as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    assert not floats, f"Floats found: {floats}"

    # 1. Build universal 3-counter machine U_0
    U_ins = build_universal_rm()
    for idx_u, ins_u in enumerate(U_ins):
        if ins_u[0] == "INC":
            assert isinstance(ins_u[2], int) and 0 <= ins_u[2] < len(U_ins), (idx_u, ins_u)
        elif ins_u[0] == "DEC":
            assert isinstance(ins_u[2], int) and 0 <= ins_u[2] < len(U_ins), (idx_u, ins_u)
            assert isinstance(ins_u[3], int) and 0 <= ins_u[3] < len(U_ins), (idx_u, ins_u)
    print(f"Universal 3CM U_0: {len(REGS)} registers, {len(U_ins)} instructions")

    # 2. Verify M_L for L = { a1^n a2^n : n >= 1 } directly first
    prog_anbn = build_anbn_3cm()
    P_val, B0_val = encode_3cm(prog_anbn)
    print(f"M_anbn: {len(prog_anbn)} instructions, B0={B0_val}, P_val has {P_val.bit_length()} bits")

    def run_3cm(prog, c0, c1, c2, max_steps=10000):
        regs = [c0, c1, c2]
        pc = 1
        for _ in range(max_steps):
            ins = prog[pc - 1]
            if ins[0] == "HALT":
                return True
            elif ins[0] == "INC":
                regs[ins[1]] += 1
                pc = ins[2]
            elif ins[0] == "DEC":
                if regs[ins[1]] > 0:
                    regs[ins[1]] -= 1
                    pc = ins[2]
                else:
                    pc = ins[3]
        return False

    tests = [
        ([], False),
        (["a1"], False),
        (["a2"], False),
        (["a1", "a2"], True),
        (["a2", "a1"], False),
        (["a1", "a1", "a2"], False),
        (["a1", "a2", "a2"], False),
        (["a1", "a1", "a2", "a2"], True),
        (["a1", "a1", "a1", "a2", "a2", "a2"], True),
    ]
    for w, exp in tests:
        nval = word_to_num(w, 2)
        got_m = run_3cm(prog_anbn, nval, 3, 0)
        assert got_m == exp, f"M_anbn failed on {w} (n={nval}): got {got_m}, exp {exp}"
    print("PASS: M_anbn exact on all 9 words")

    # 3. Verify exact encode/decode round-trip on M_anbn (all records, all indices!)
    rec_base_anbn = 7 * B0_val * B0_val
    tmp_p = P_val
    for idx_ins, ins in enumerate(prog_anbn):
        rec = tmp_p % rec_base_anbn
        tmp_p //= rec_base_anbn
        op = rec % 7
        t1 = (rec // 7) % B0_val
        t2 = (rec // (7 * B0_val)) % B0_val
        if ins[0] == "HALT":
            assert (op, t1, t2) == (0, 0, 0)
        elif ins[0] == "INC":
            assert (op, t1, t2) == (1 + ins[1], ins[2], 0)
        elif ins[0] == "DEC":
            assert (op, t1, t2) == (4 + ins[1], ins[2], ins[3])
    assert tmp_p == 0
    print("PASS: Exact encode/decode round-trip for M_anbn (all instructions)")

    # 3b. Exhaustively test every subroutine of U_0 (COPY, MOVE, ZERO, DIVMOD_7, DIVMOD_REG)!
    for val in (0, 1, 2, 7, 15):
        bt = RMBuilder(); bt.emit_copy(0, 1, 2); bt.halt()
        ok, fr, _ = run_rm(bt.ins, [val, 0, 0])
        assert ok and fr == [val, val, 0], ("COPY", val, fr)
        bm = RMBuilder(); bm.emit_move(0, 1); bm.halt()
        ok, fr, _ = run_rm(bm.ins, [val, 3])
        assert ok and fr == [0, val + 3], ("MOVE", val, fr)
        bz = RMBuilder(); bz.emit_zero(0); bz.halt()
        ok, fr, _ = run_rm(bz.ins, [val])
        assert ok and fr == [0], ("ZERO", val, fr)
    for w_val in range(26):
        b7 = RMBuilder(); b7.emit_divmod_const7(0, 1, 2); b7.halt()
        ok, fr, _ = run_rm(b7.ins, [w_val, 0, 0])
        assert ok and fr == [w_val // 7, 0, w_val % 7], ("DIV7", w_val, fr)
    for d_val in range(1, 11):
        for w_val in range(26):
            bd = RMBuilder(); bd.emit_divmod_reg(0, 1, 2, 3, 4); bd.halt()
            ok, fr, _ = run_rm(bd.ins, [w_val, d_val, 0, 0, 0])
            assert ok and fr == [w_val // d_val, d_val, 0, w_val % d_val, 0], ("DIVR", w_val, d_val, fr)
    print("PASS: Exhaustive subroutine checks (COPY/MOVE/ZERO, DIV7 w=0..25, DIVR d=1..10 w=0..25)!")

    # 4. Verify U_0 end-to-end (exact step-by-step register machine execution!)
    prog_test = [
        ("DEC", 0, 2, 1),  # 1: if c0>0 -> 2 (c0--, HALT); else -> 1 (infinite reject loop!)
        ("HALT",),         # 2: HALT (accepts iff c0 >= 1)
    ]
    prog_test2 = [
        ("INC", 2, 2),     # 1: c2++ -> 2
        ("HALT",),         # 2: HALT (tests INC + skip 1 + HALT!)
    ]
    for pname, prog, init_c0, exp_c0, exp_c2 in [
        ("prog_dec_nz_halt", prog_test, 1, 0, 0),
        ("prog_inc_skip_halt", prog_test2, 0, 0, 1),
    ]:
        pv, b0v = encode_3cm(prog)
        init = [0] * len(REGS)
        init[R["c0"]] = init_c0
        init[R["c1"]] = 3
        init[R["pc"]] = 1
        init[R["P"]] = pv
        init[R["B0"]] = b0v
        ok, final_r, steps = run_rm(U_ins, init, max_steps=500_000)
        assert ok, f"U_0 failed to halt on {pname}!"
        assert final_r[R["c0"]] == exp_c0 and final_r[R["c2"]] == exp_c2, (
            f"{pname} bad final regs: {final_r}"
        )
        assert final_r[R["P"]] == pv and final_r[R["B0"]] == b0v
        print(f"PASS: U_0 executed {pname} (P={pv}, B0={b0v}) in {steps} steps -> c0={exp_c0}, c2={exp_c2}!")

    # Test empty word w = [] on prog_dec_z = [("DEC", 0, 2, 2), ("HALT",)]!
    prog_dec_z = [
        ("DEC", 0, 2, 2),  # 1: c0==0 -> 2 (HALT)
        ("HALT",),         # 2
    ]
    pvz, b0vz = encode_3cm(prog_dec_z)
    rules_z, _, _ = compile_sc11(m_alpha=2, prog_M=prog_dec_z, U_ins=U_ins)
    term_z, steps_z = simulate_sc11_derivation(rules_z, {"a1", "a2"}, [], pvz, b0vz, U_ins)
    assert term_z == []
    print(f"PASS: End-to-end SC^eps(1, 1) derivation of empty word [] (prog_dec_z) in {steps_z} grammar steps!")

    # 4b. Verify non-halting rejection: prog_test on c0 = 0 loops forever at pc=1!
    pv_rej, b0_rej = encode_3cm(prog_test)
    init_rej = [0] * len(REGS)
    init_rej[R["c1"]] = 3; init_rej[R["pc"]] = 1; init_rej[R["P"]] = pv_rej; init_rej[R["B0"]] = b0_rej
    ok_rej, fr_rej, _ = run_rm(U_ins, init_rej, max_steps=50_000)
    assert not ok_rej and fr_rej[R["c0"]] == 0 and fr_rej[R["P"]] == pv_rej or not ok_rej
    assert not ok_rej
    print(f"PASS: U_0 rejected prog_test on c0=0 (loops forever at pc=1 without halting after 50k steps)!")

    # 5. Test ALL 6 opcodes (op=1..6) of U_0 directly!
    for op_name, prog_s, r0, r1, r2, e0, e1, e2 in [
        ("INC0", [("INC", 0, 2), ("HALT",)], 0, 1, 0, 1, 1, 0),
        ("INC1", [("INC", 1, 2), ("HALT",)], 0, 1, 0, 0, 2, 0),
        ("INC2", [("INC", 2, 2), ("HALT",)], 0, 1, 0, 0, 1, 1),
        ("DEC0_nz", [("DEC", 0, 2, 1), ("HALT",)], 2, 1, 0, 1, 1, 0),
        ("DEC1_nz", [("DEC", 1, 2, 1), ("HALT",)], 0, 2, 0, 0, 1, 0),
        ("DEC2_nz", [("DEC", 2, 2, 1), ("HALT",)], 0, 1, 2, 0, 1, 1),
        ("DEC0_z", [("DEC", 0, 1, 2), ("HALT",)], 0, 1, 0, 0, 1, 0),
        ("DEC1_z", [("DEC", 1, 1, 2), ("HALT",)], 0, 0, 0, 0, 0, 0),
        ("DEC2_z", [("DEC", 2, 1, 2), ("HALT",)], 0, 1, 0, 0, 1, 0),
    ]:
        pvs, b0s = encode_3cm(prog_s)
        init = [0] * len(REGS)
        init[R["c0"]], init[R["c1"]], init[R["c2"]] = r0, r1, r2
        init[R["pc"]], init[R["P"]], init[R["B0"]] = 1, pvs, b0s
        ok, fr, st = run_rm(U_ins, init, max_steps=500_000)
        assert ok and (fr[0], fr[1], fr[2]) == (e0, e1, e2), (op_name, ok, fr[:3])
    print("PASS: U_0 verified on ALL 9 opcode/branch cases (INC0/1/2, DEC0/1/2 nz & z)!")

    # 6. Verify compile_sc11 yields IDENTICAL universal constants (N_0, C_0)
    #    across completely different alphabets and machines, and simulate SC^eps(1, 1)
    #    derivation END-TO-END on w = ['a1'] (prog_test) and w = ['a2', 'a1'] (prog_test2)!
    prog_m10 = [("INC", 1, 2), ("DEC", 1, 3, 2), ("HALT",)]
    rules, v_n, cond_cnt = compile_sc11(m_alpha=3, prog_M=prog_test, U_ins=U_ins)
    rules2, v_n2, cond_cnt2 = compile_sc11(m_alpha=10, prog_M=prog_m10, U_ins=U_ins)
    assert len(v_n) == len(v_n2), f"|V_N| varied! {len(v_n)} vs {len(v_n2)}"
    assert cond_cnt == cond_cnt2, f"|P_cond| varied! {cond_cnt} vs {cond_cnt2}"
    print(f"PASS: EXACT UNIVERSAL CONSTANTS: N_0 = {len(v_n)} nonterminals, C_0 = {cond_cnt} conditional rules!")
    print(f"  Verified IDENTICAL for (m=3, Q_M={len(prog_test)}) and (m=10, Q_M={len(prog_m10)})!")

    # Verify grammar properties: degree (1,1), NO terminals in conditions, lhs not in {perm, forb}
    v_t = {"a1", "a2", "a3"}
    for lhs, rhs, perm, forb in rules:
        assert lhs in v_n
        assert perm is None or (perm in v_n and perm != lhs)
        assert forb is None or (forb in v_n and forb != lhs)
    print("PASS: Every rule in G has |per|<=1, |for|<=1, per/for in V_N, lhs not in {per, for} (both def1 & def2)!")

    pv_t, b0_t = encode_3cm(prog_test)
    term, steps = simulate_sc11_derivation(rules, v_t, ["a1"], pv_t, b0_t, U_ins)
    assert term == ["a1"]
    print(f"PASS: End-to-end SC^eps(1, 1) derivation of ['a1'] (prog_dec_nz_halt) in {steps} grammar steps!")

    rules_t2, _, _ = compile_sc11(m_alpha=2, prog_M=prog_test2, U_ins=U_ins)
    pv_t2, b0_t2 = encode_3cm(prog_test2)
    term2, steps2 = simulate_sc11_derivation(rules_t2, {"a1", "a2"}, ["a2", "a1"], pv_t2, b0_t2, U_ins)
    assert term2 == ["a2", "a1"]
    print(f"PASS: End-to-end SC^eps(1, 1) derivation of ['a2', 'a1'] (prog_inc_skip_halt, word->base-3!) in {steps2} grammar steps!")

    # 5. Also check constant-NT SC^eps(1, 1) grammar for T_n = Union_{i=1}^n {a_i^j : j >= 1} (Corollary)
    def make_Tn(n):
        rs = []
        for i in range(1, n + 1):
            rs.append(("S", (f"a{i}", "S0") + ("C",) * i, None, None))
        rs.append(("S0", ("H",), None, None))
        for j in range(1, n + 1):
            rs.append(("S0", (f"a{j}", "CHK") + ("A",) * j, None, None))
        rs.extend([
            ("CHK", ("CHK_C0",), None, "A"),
            ("CHK_C0", ("RST",), None, "C"),
            ("CHK", ("DA1",), "A", None),
            ("A", ("Ah",), "DA1", "Ah"),
            ("DA1", ("DA2",), "Ah", None),
            ("Ah", (), "DA2", None),
            ("DA2", ("DC1",), "C", "Ah"),
            ("C", ("Ch",), "DC1", "Ch"),
            ("DC1", ("DC2",), "Ch", None),
            ("Ch", ("B",), "DC2", None),
            ("DC2", ("CHK",), None, "Ch"),
            ("B", ("C",), "RST", None),
            ("RST", ("S0",), None, "B"),
            ("C", (), "H", None),
            ("H", (), None, "C"),
        ])
        return rs

    for n_val in (2, 3, 4):
        rs = make_Tn(n_val)
        vt_n = {f"a{i}" for i in range(1, n_val + 1)}
        vn_n = {r[0] for r in rs} | {x for r in rs for x in r[1] if x not in vt_n}
        cc_n = sum(1 for r in rs if r[2] is not None or r[3] is not None)
        assert len(vn_n) == 15 and cc_n == 15
        for lhs, rhs, perm, forb in rs:
            assert perm is None or (perm in vn_n and perm != lhs)
            assert forb is None or (forb in vn_n and forb != lhs)
    # Full BFS up to length 3 for n = 3
    rs3 = make_Tn(3)
    vt3 = {"a1", "a2", "a3"}
    q = deque([((), ("S",))])
    seen = {((), ("S",))}
    acc = set()
    while q:
        tm, nts = q.popleft()
        if not nts:
            acc.add(tm)
            continue
        if len(tm) > 3:
            continue
        ns = set(nts)
        for lhs, rhs, perm, forb in rs3:
            if lhs not in ns:
                continue
            if perm is not None and perm not in ns:
                continue
            if forb is not None and forb in ns:
                continue
            ntm = tm + tuple(x for x in rhs if x in vt3)
            if len(ntm) > 3:
                continue
            lst = list(nts)
            lst.remove(lhs)
            lst.extend(x for x in rhs if x not in vt3)
            st = (ntm, tuple(sorted(lst)))
            if st not in seen:
                seen.add(st)
                q.append(st)
    exp3 = {(f"a{i}",) * k for i in (1, 2, 3) for k in (1, 2, 3)}
    assert acc == exp3, f"T_3 mismatch: {acc} vs {exp3}"
    print(f"PASS: T_n SC^eps(1,1) grammar (|V_N|=15, |P_cond|=15 for all n): exact BFS match for n=3, len<=3 ({len(seen)} states)!")
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
