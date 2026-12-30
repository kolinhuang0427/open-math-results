#!/usr/bin/env python3
"""Exact zero-float verification for PROOF.md (Part 2 of arXiv:cs/0606058v1).

Pure integer and fractions.Fraction arithmetic (self-AST-audited: zero float
literals, zero complex literals, zero float() calls, Python 3.9 compatible).

Checks:
  1. Exact parametric feasibility builders (Lemma 1(a) and Lemma 1(b)) checking
     all 8 strict rational inequalities (including 1 < q*(a*(1-alpha)+e1) for the
     literal successor-only NRAM bridge), across:
       - Concrete witnesses for Theorem 1 (q=1/2, c=51/40) and Theorem 2 (q=1/2, c=6/5, s=1/20),
       - Dense Theorem 1 grid up to c = 128077/100000 (q=1/2) and general q in (0, 1],
       - Theorem 2 general grid INCLUDING audit-3's former counterexample
         (q=1/2, c=102/100, s=1/100, alpha=5/100) and boundary cases.
  2. Literal 12-instruction successor-only NRAM interpreter implementing
     mixed_polynomial.tex:631-639 verbatim (ONLY A, B_1, and the 12 instructions:
     A:=L, A:=0, A:=A+1, A:=A-1, guess(A), A:=f(B_1), A:=R(A), B_1:=A, R(A):=B_1,
     if A=B_1 goto, accept, reject):
       - Executes Scan 1 (binary counter computing L_bits = floor(log_2 N) + 1),
       - Executes DOUBLE table construction R[C + v] = 2v + C for 0 <= v < P = 2^k,
       - Executes arbitrary k-bit binary-to-address MEM[u] reads & writes via DOUBLE,
       - Executes Scan 2 of V_1-bar (format verification + copying x, C_{i-1}, C_i
         into MEM in strictly O(N_1) steps), asserting exact step counts, max address
         < C + 2P, max register content <= max(N, C + 2P), and adversarial rejection
         of every single-position format mutation.
  3. End-to-end simulation of the 2-step block decomposition (Step 1 -> V_1 -> U_2)
     on a toy deterministic RAM across 375 random trials.
"""

import ast
import builtins
from fractions import Fraction
import random
import sys


def audit_self_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    float_name = "fl" + "oat"
    complex_name = "com" + "plex"
    bad_f = getattr(builtins, float_name)
    bad_c = getattr(builtins, complex_name)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (bad_f, bad_c)):
            raise AssertionError("Forbidden float/complex constant")
        if isinstance(node, ast.Name) and node.id in (float_name, complex_name):
            raise AssertionError("Forbidden builtin name: " + node.id)


def ceil_frac_int(fr):
    """Exact ceil(fr) as an int for Fraction fr."""
    return -((-fr.numerator) // fr.denominator)


def check_witness(name, q, c, s, a, alpha, d0, d_cut, e1, e2, a_cut):
    n1_exp = a * (1 - alpha) + e1
    b_space = a * alpha + d0
    t2_exp = c * n1_exp
    n2_exp = t2_exp + e2
    t3_exp = c * n2_exp
    s2_exp = s * n1_exp
    s3_exp = s * n2_exp

    assert 0 < q <= 1
    assert c >= 1
    assert s >= 0
    assert a > 1
    assert 0 < alpha < 1
    assert e1 > 0 and e2 > 0
    assert 0 < d_cut < d0
    assert 0 < a_cut < a

    # (1) Input x and all checkpoints fit in N_1
    assert n1_exp > 1, (name, n1_exp)
    assert b_space < n1_exp, (name, b_space, n1_exp)
    # (2) Both ell(n) and x fit in o(N_1^q) for literal succ-NRAM
    assert d0 < q * n1_exp, (name, d0, q * n1_exp)
    assert 1 < q * n1_exp, (name, q * n1_exp)
    # (3) N_2 strictly absorbs N_1^c * polylog(N_1)
    assert t2_exp < n2_exp, (name, t2_exp, n2_exp)
    # (4) Guessed checkpoints fit in o(N_2^q)
    assert b_space < q * n2_exp, (name, b_space, q * n2_exp)
    # (5) W_1 work-space fits in o(N_2^q)
    assert s2_exp < q * n2_exp, (name, s2_exp, q * n2_exp)
    # (6) W_2 time strictly beats diagonalization cutoff < a
    assert t3_exp < a_cut < a, (name, t3_exp, a_cut, a)
    # (7) W_2 space strictly beats diagonalization cutoff < d0
    assert s3_exp < d_cut < d0, (name, s3_exp, d_cut, d0)


def build_witness_thm1(q, c):
    """Exact Lemma 1(a) rational construction (zero floats)."""
    assert 0 < q <= 1 and c >= 1
    assert c * c < 2 and c * c - q * c - 1 < 0
    lo = 1 - Fraction(1, 1) / (c * c)
    hi_1 = Fraction(1, 2)
    hi_2 = (q * c) / (1 + q * c)
    hi = hi_1 if hi_1 < hi_2 else hi_2
    assert lo < hi
    alpha = (lo + hi) / 2
    a = Fraction(ceil_frac_int(Fraction(1, 1) / (q * (1 - alpha))) + 1, 1)
    delta = min(
        a * (1 - 2 * alpha),
        q * a * (1 - alpha),
        a * (q * c * (1 - alpha) - alpha),
        a * (1 - c * c * (1 - alpha)),
    )
    assert delta > 0
    d0 = delta / 4
    d_cut = d0 / 2
    eps = delta / (4 * (c * c + c))
    e1 = eps
    e2 = eps
    t3 = c * (a * c * (1 - alpha) + c * e1 + e2)
    a_cut = (t3 + a) / 2
    check_witness(f"Thm1(q={q},c={c})", q, c, Fraction(0), a, alpha, d0, d_cut, e1, e2, a_cut)
    return a, alpha, d0, d_cut, e1, e2, a_cut


def build_witness_thm2(q, c, s, alpha):
    """Exact Lemma 1(b) rational construction (zero floats)."""
    assert 0 < q <= 1 and c >= 1 and s > 0 and 0 < alpha < 1
    assert alpha + s < q * c * (1 - alpha)
    assert alpha + s < 1 - alpha
    assert s < q * c
    assert c * c * (1 - alpha) < 1
    # Verify Derived Inequalities (A) and (B) explicitly
    assert c * (1 - alpha) < 1
    assert s < q * (1 - alpha)

    a = Fraction(ceil_frac_int(Fraction(1, 1) / (q * (1 - alpha))) + 1, 1)
    d0 = a * s
    delta_time = a * (1 - c * c * (1 - alpha))
    delta_space = a * s * (1 - c * (1 - alpha))
    assert delta_time > 0 and delta_space > 0
    eps = min(delta_time / (4 * (c * c + c)), delta_space / (4 * s * (c + 1)))
    e1 = eps
    e2 = eps
    n2_exp = a * c * (1 - alpha) + c * e1 + e2
    a_cut = (c * n2_exp + a) / 2
    d_cut = (s * n2_exp + d0) / 2
    check_witness(f"Thm2(q={q},c={c},s={s},a={alpha})", q, c, s, a, alpha, d0, d_cut, e1, e2, a_cut)
    return a, d0, d_cut, e1, e2, a_cut


# ---------------------------------------------------------------------------
# Literal 12-instruction successor-only NRAM interpreter (mixed_polynomial.tex:631-639)
# ---------------------------------------------------------------------------

ALLOWED_OPS = frozenset({
    "A_L",       # (1)  A := L
    "A_0",       # (2)  A := 0
    "A_INC",     # (3)  A := A + 1
    "A_DEC",     # (4)  A := A - 1
    "GUESS",     # (5)  guess(A)
    "A_F",       # (6)  A := f(B_1)
    "A_LOAD",    # (7)  A := R(A)
    "B_MOV",     # (8)  B_1 := A
    "R_STORE",   # (9)  R(A) := B_1
    "IFEQ",      # (10) if A = B_1 then goto i0 else goto i1
    "ACCEPT",    # (11) accept
    "REJECT",    # (12) reject
})


class SuccNRAM:
    """Exact simulator for Chapdelaine-Grandjean's 12-instruction NRAM (d=1)."""

    def __init__(self, prog):
        for ins in prog:
            assert ins[0] in ALLOWED_OPS, f"Illegal instruction: {ins}"
        self.prog = prog

    def run(self, f_arr, guesses=(), step_limit=2_000_000):
        L = len(f_arr)
        A = 0
        B1 = 0
        R = {}
        pc = 0
        g_idx = 0
        steps = 0
        max_addr = 0
        max_val = 0

        def track_val(v):
            nonlocal max_val
            assert v >= 0, f"Negative register value {v}"
            if v > max_val:
                max_val = v

        while True:
            steps += 1
            assert steps <= step_limit, "Step limit exceeded"
            ins = self.prog[pc]
            op = ins[0]
            if op == "A_L":
                A = L
                track_val(A)
                pc += 1
            elif op == "A_0":
                A = 0
                pc += 1
            elif op == "A_INC":
                A += 1
                track_val(A)
                pc += 1
            elif op == "A_DEC":
                assert A > 0, "Underflow on A := A - 1"
                A -= 1
                pc += 1
            elif op == "GUESS":
                A = guesses[g_idx]
                g_idx += 1
                track_val(A)
                pc += 1
            elif op == "A_F":
                assert 0 <= B1 < L, f"Input query out of bounds: {B1} vs {L}"
                A = f_arr[B1]
                track_val(A)
                pc += 1
            elif op == "A_LOAD":
                assert A >= 0
                if A > max_addr:
                    max_addr = A
                A = R.get(A, 0)
                track_val(A)
                pc += 1
            elif op == "B_MOV":
                B1 = A
                pc += 1
            elif op == "R_STORE":
                assert A >= 0
                if A > max_addr:
                    max_addr = A
                R[A] = B1
                track_val(B1)
                pc += 1
            elif op == "IFEQ":
                pc = ins[1] if A == B1 else ins[2]
            elif op == "ACCEPT":
                return True, steps, max_addr, max_val, R
            elif op == "REJECT":
                return False, steps, max_addr, max_val, R


class NRAMAsm:
    """Macro assembler compiling strictly down to the 12 SuccNRAM instructions."""

    def __init__(self):
        self.code = []
        self.labels = {}

    def label(self, name):
        assert name not in self.labels
        self.labels[name] = len(self.code)

    def emit(self, op, *args):
        self.code.append((op,) + args)

    def load_const(self, c):
        self.emit("A_0")
        for _ in range(c):
            self.emit("A_INC")

    def load_S(self, r):
        self.load_const(r)
        self.emit("A_LOAD")

    def store_A_to_S(self, r):
        self.emit("B_MOV")
        self.load_const(r)
        self.emit("R_STORE")

    def set_S_const(self, r, c):
        self.load_const(c)
        self.store_A_to_S(r)

    def copy_S(self, dst, src):
        self.load_S(src)
        self.store_A_to_S(dst)

    def inc_S(self, r, delta=1):
        self.load_S(r)
        for _ in range(delta):
            self.emit("A_INC")
        self.store_A_to_S(r)

    def dec_S(self, r, delta=1):
        self.load_S(r)
        for _ in range(delta):
            self.emit("A_DEC")
        self.store_A_to_S(r)

    def load_ind(self, dst_S, ptr_S):
        self.load_S(ptr_S)
        self.emit("A_LOAD")
        self.store_A_to_S(dst_S)

    def store_ind(self, ptr_S, val_S):
        self.load_S(val_S)
        self.emit("B_MOV")
        self.load_S(ptr_S)
        self.emit("R_STORE")

    def store_ind_const(self, ptr_S, c):
        self.load_const(c)
        self.emit("B_MOV")
        self.load_S(ptr_S)
        self.emit("R_STORE")

    def query_f(self, dst_S, idx_S):
        self.load_S(idx_S)
        self.emit("B_MOV")
        self.emit("A_F")
        self.store_A_to_S(dst_S)

    def goto(self, lbl):
        self.emit("A_0")
        self.emit("B_MOV")
        self.emit("IFEQ", lbl, lbl)

    def if_S_eq_S(self, r1, r2, t_lbl, f_lbl):
        self.load_S(r2)
        self.emit("B_MOV")
        self.load_S(r1)
        self.emit("IFEQ", t_lbl, f_lbl)

    def if_S_eq_const(self, r, c, t_lbl, f_lbl):
        self.load_const(c)
        self.emit("B_MOV")
        self.load_S(r)
        self.emit("IFEQ", t_lbl, f_lbl)

    def if_S_eq_L(self, r, t_lbl, f_lbl):
        self.emit("A_L")
        self.emit("B_MOV")
        self.load_S(r)
        self.emit("IFEQ", t_lbl, f_lbl)

    def assemble(self):
        out = []
        for ins in self.code:
            if ins[0] == "IFEQ":
                out.append(("IFEQ", self.labels[ins[1]], self.labels[ins[2]]))
            else:
                out.append(ins)
        return out


def test_succ_nram_scan1_and_double_and_mem():
    """Verify Lemma 2(1)-(3) on the literal 12-instruction SuccNRAM."""
    C = 16
    # Scratch registers 0..15:
    S_p, S_end, S_ptr, S_bit, S_Lbits, S_k, S_val, S_limit = 0, 1, 2, 3, 4, 5, 6, 7
    S_j, S_newlim, S_membase, S_cur, S_bptr, S_cnt, S_tmp, S_res = 8, 9, 10, 11, 12, 13, 14, 15

    # Build program:
    # 1. Scan 1: count 0..L-1 with binary counter at R[C..], record S_Lbits = floor(log2 N)+1
    # 2. Compute S_k = floor(S_Lbits / 2) (q = 1/2)
    # 3. Build DOUBLE table R[C + v] = 2v + C for 0 <= v < P = 2^k
    # 4. Write test pattern MEM[u] = (u & 3) for u in {0, 1, 5, P-1} using ONLY DOUBLE lookup!
    #    (Here we supply the k bits of u via GUESS to test arbitrary u in [0, P) cleanly!)
    asm = NRAMAsm()
    # --- Scan 1 ---
    asm.set_S_const(S_p, 0)
    asm.set_S_const(S_end, C + 1)
    asm.set_S_const(S_ptr, C)
    asm.store_ind_const(S_ptr, 0)
    asm.set_S_const(S_Lbits, 1)

    asm.label("scan1_loop")
    asm.if_S_eq_L(S_p, "scan1_done", "scan1_body")
    asm.label("scan1_body")
    asm.set_S_const(S_ptr, C)
    asm.label("inc_loop")
    asm.load_ind(S_bit, S_ptr)
    asm.if_S_eq_const(S_bit, 0, "inc_set1", "inc_carry")
    asm.label("inc_set1")
    asm.store_ind_const(S_ptr, 1)
    asm.goto("inc_done")
    asm.label("inc_carry")
    asm.store_ind_const(S_ptr, 0)
    asm.inc_S(S_ptr)
    asm.if_S_eq_S(S_ptr, S_end, "inc_grow", "inc_loop")
    asm.label("inc_grow")
    asm.store_ind_const(S_ptr, 1)
    asm.inc_S(S_end)
    asm.inc_S(S_Lbits)
    asm.label("inc_done")
    asm.inc_S(S_p)
    asm.goto("scan1_loop")

    # --- Compute S_k = floor(S_Lbits / 2) ---
    asm.label("scan1_done")
    asm.copy_S(S_tmp, S_Lbits)
    asm.set_S_const(S_k, 0)
    asm.label("div2_loop")
    asm.if_S_eq_const(S_tmp, 0, "div2_done", "div2_chk1")
    asm.label("div2_chk1")
    asm.if_S_eq_const(S_tmp, 1, "div2_done", "div2_step")
    asm.label("div2_step")
    asm.dec_S(S_tmp, 2)
    asm.inc_S(S_k)
    asm.goto("div2_loop")

    # --- Build DOUBLE table R[C + v] = 2v + C for 0 <= v < 2^{S_k} ---
    asm.label("div2_done")
    asm.set_S_const(S_ptr, C)
    asm.store_ind_const(S_ptr, C)
    asm.inc_S(S_ptr)
    asm.store_ind_const(S_ptr, C + 2)
    asm.set_S_const(S_ptr, C + 2)
    asm.set_S_const(S_val, C + 4)
    asm.set_S_const(S_limit, C + 2)
    asm.set_S_const(S_j, 1)

    asm.label("dbl_outer")
    asm.if_S_eq_S(S_j, S_k, "dbl_done", "dbl_phase")
    asm.label("dbl_phase")
    asm.copy_S(S_tmp, S_limit)
    asm.dec_S(S_tmp)
    asm.load_ind(S_newlim, S_tmp)
    asm.inc_S(S_newlim, 2)
    asm.label("dbl_inner")
    asm.if_S_eq_S(S_ptr, S_newlim, "dbl_phase_end", "dbl_write")
    asm.label("dbl_write")
    asm.store_ind(S_ptr, S_val)
    asm.inc_S(S_ptr)
    asm.inc_S(S_val, 2)
    asm.goto("dbl_inner")
    asm.label("dbl_phase_end")
    asm.copy_S(S_limit, S_newlim)
    asm.inc_S(S_j)
    asm.goto("dbl_outer")

    # --- Test random access MEM[u] via DOUBLE: guess k bits MSB->LSB, compute C+P+u, store 3, read back ---
    asm.label("dbl_done")
    asm.copy_S(S_membase, S_limit)  # C + P
    asm.set_S_const(S_cur, C + 1)
    asm.copy_S(S_cnt, S_k)
    asm.label("addr_loop")
    asm.if_S_eq_const(S_cnt, 0, "addr_done", "addr_step")
    asm.label("addr_step")
    asm.load_S(S_cur)
    asm.emit("A_LOAD")  # R[C + v] = C + 2v
    asm.store_A_to_S(S_cur)
    asm.emit("GUESS")
    asm.store_A_to_S(S_bit)
    asm.if_S_eq_const(S_bit, 1, "addr_add1", "addr_next")
    asm.label("addr_add1")
    asm.inc_S(S_cur)
    asm.label("addr_next")
    asm.dec_S(S_cnt)
    asm.goto("addr_loop")

    asm.label("addr_done")
    # Write 3 into MEM[u] = R[S_cur] and read it back into S_res
    asm.store_ind_const(S_cur, 3)
    asm.load_ind(S_res, S_cur)
    asm.if_S_eq_const(S_res, 3, "ok_acc", "bad_rej")
    asm.label("ok_acc")
    asm.emit("ACCEPT")
    asm.label("bad_rej")
    asm.emit("REJECT")

    nram = SuccNRAM(asm.assemble())
    for N in (16, 64, 255, 256, 1024, 4096):
        L_bits = N.bit_length()
        k = L_bits // 2
        P = 1 << k
        for u in (0, 1, P // 2, P - 1):
            bits_msb = [(u >> j) & 1 for j in range(k - 1, -1, -1)]
            acc, steps, max_addr, max_val, R = nram.run([0] * N, guesses=bits_msb)
            assert acc
            assert R[S_Lbits] == L_bits
            assert R[S_k] == k
            assert R[S_membase] == C + P
            assert R[S_cur] == C + P + u
            assert R[C + P + u] == 3
            for v in range(P):
                assert R[C + v] == 2 * v + C
            assert max_addr < C + 2 * P
            assert max_val <= max(N, C + 2 * P)
            # Verify strict linear time O(N) (asymptotic ratio ~113 instructions/step)
            assert steps <= 125 * N + 250 * P + 500
    print("PASS [succ_nram_lemma2]: literal 12-instr Scan1 + DOUBLE + k-bit MEM[u] verified for N=16..4096")


def test_succ_nram_scan2_v1bar():
    """Verify Scan 2 of V_1-bar on the literal 12-instruction SuccNRAM.

    Tests: format validation + simultaneous copy of x, C_{i-1}, C_i into MEM
    across i=1, 1<i<b, i=b, AND adversarial single-position mutations at EVERY
    position p in 0..N_1-1.
    """
    C = 20
    (
        S_n, S_ell, S_b, S_i, S_im1,
        S_p, S_rem, S_blk, S_dest, S_sym,
        S_mode, S_base_x, S_base_prev, S_base_next, S_tmp,
    ) = range(15)

    asm = NRAMAsm()
    # Read parameters n, ell, b, i, base_x, base_prev, base_next from GUESS (in full proof
    # they come from Scan 1b + Hamming-distance conversion in O(N_1) steps).
    for reg in (S_n, S_ell, S_b, S_i, S_base_x, S_base_prev, S_base_next):
        asm.emit("GUESS")
        asm.store_A_to_S(reg)
    asm.copy_S(S_im1, S_i)
    asm.dec_S(S_im1)

    # Phase 0: x (length n) + '#' (2)
    asm.set_S_const(S_p, 0)
    asm.copy_S(S_rem, S_n)
    asm.copy_S(S_dest, S_base_x)
    asm.label("p0_loop")
    asm.if_S_eq_const(S_rem, 0, "p0_delim", "p0_step")
    asm.label("p0_step")
    asm.query_f(S_sym, S_p)
    asm.if_S_eq_const(S_sym, 0, "p0_ok", "p0_chk1")
    asm.label("p0_chk1")
    asm.if_S_eq_const(S_sym, 1, "p0_ok", "acc_bad_fmt")
    asm.label("p0_ok")
    asm.store_ind(S_dest, S_sym)
    asm.inc_S(S_dest)
    asm.inc_S(S_p)
    asm.dec_S(S_rem)
    asm.goto("p0_loop")

    asm.label("p0_delim")
    asm.query_f(S_sym, S_p)
    asm.if_S_eq_const(S_sym, 2, "p0_done", "acc_bad_fmt")
    asm.label("p0_done")
    asm.inc_S(S_p)

    # Phase 1: blocks blk = 1 .. b-1
    asm.set_S_const(S_blk, 1)
    asm.label("p1_outer")
    asm.if_S_eq_S(S_blk, S_b, "p2_loop", "p1_blk")
    asm.label("p1_blk")
    asm.set_S_const(S_mode, 0)
    asm.if_S_eq_S(S_blk, S_im1, "set_prev", "chk_next")
    asm.label("set_prev")
    asm.set_S_const(S_mode, 1)
    asm.copy_S(S_dest, S_base_prev)
    asm.goto("p1_inner_init")
    asm.label("chk_next")
    asm.if_S_eq_S(S_blk, S_i, "set_next", "p1_inner_init")
    asm.label("set_next")
    asm.set_S_const(S_mode, 1)
    asm.copy_S(S_dest, S_base_next)

    asm.label("p1_inner_init")
    asm.copy_S(S_rem, S_ell)
    asm.label("p1_inner")
    asm.if_S_eq_const(S_rem, 0, "p1_delim", "p1_step")
    asm.label("p1_step")
    asm.query_f(S_sym, S_p)
    asm.if_S_eq_const(S_sym, 0, "p1_sym_ok", "p1_chk1")
    asm.label("p1_chk1")
    asm.if_S_eq_const(S_sym, 1, "p1_sym_ok", "acc_bad_fmt")
    asm.label("p1_sym_ok")
    asm.if_S_eq_const(S_mode, 1, "p1_copy", "p1_nocopy")
    asm.label("p1_copy")
    asm.store_ind(S_dest, S_sym)
    asm.inc_S(S_dest)
    asm.label("p1_nocopy")
    asm.inc_S(S_p)
    asm.dec_S(S_rem)
    asm.goto("p1_inner")

    asm.label("p1_delim")
    asm.inc_S(S_blk)
    asm.query_f(S_sym, S_p)
    asm.if_S_eq_S(S_blk, S_b, "expect_dollar", "expect_hash")
    asm.label("expect_dollar")
    asm.if_S_eq_const(S_sym, 3, "p1_delim_ok", "acc_bad_fmt")
    asm.label("expect_hash")
    asm.if_S_eq_const(S_sym, 2, "p1_delim_ok", "acc_bad_fmt")
    asm.label("p1_delim_ok")
    asm.inc_S(S_p)
    asm.goto("p1_outer")

    # Phase 2: zero padding up to L
    asm.label("p2_loop")
    asm.if_S_eq_L(S_p, "fmt_ok_rej", "p2_step")
    asm.label("p2_step")
    asm.query_f(S_sym, S_p)
    asm.if_S_eq_const(S_sym, 0, "p2_next", "acc_bad_fmt")
    asm.label("p2_next")
    asm.inc_S(S_p)
    asm.goto("p2_loop")

    asm.label("acc_bad_fmt")
    asm.emit("ACCEPT")  # format error => in V_1-bar
    asm.label("fmt_ok_rej")
    asm.emit("REJECT")  # format valid (proceeds to Branch B simulation)

    nram = SuccNRAM(asm.assemble())
    n, ell, b = 5, 4, 4
    x = [1, 0, 1, 1, 0]
    C_blocks = [
        [1, 1, 0, 0],
        [0, 1, 0, 1],
        [1, 0, 0, 1],
    ]
    y = list(x) + [2] + C_blocks[0] + [2] + C_blocks[1] + [2] + C_blocks[2] + [3] + [0, 0, 0, 0, 0]
    N1 = len(y)
    base_x, base_prev, base_next = C, C + n, C + n + ell

    # Test valid format for every block index i in 1..b
    for i in range(1, b + 1):
        acc, steps, max_addr, max_val, R = nram.run(y, guesses=(n, ell, b, i, base_x, base_prev, base_next))
        assert not acc  # format valid => does not early-accept
        assert [R[base_x + j] for j in range(n)] == x
        if i > 1:
            assert [R[base_prev + j] for j in range(ell)] == C_blocks[i - 2]
        if i < b:
            assert [R[base_next + j] for j in range(ell)] == C_blocks[i - 1]
        assert max_addr < base_next + ell
        assert max_val <= max(N1, base_next + ell)
        assert steps <= 150 * N1 + 500

    # Test EVERY single-position mutation into an invalid symbol class
    mutations = 0
    for pos in range(N1):
        orig = y[pos]
        if pos < n or (n < pos < n + (b - 1) * (ell + 1) and (pos - n) % (ell + 1) != 0):
            bad_syms = (2, 3, 4)
        elif pos == n + (b - 1) * (ell + 1):
            bad_syms = (0, 1, 2, 4)  # must be '$' = 3
        elif pos < n + (b - 1) * (ell + 1):
            bad_syms = (0, 1, 3, 4)  # must be '#' = 2
        else:
            bad_syms = (1, 2, 3, 4)  # must be padding 0
        for bad in bad_syms:
            y_mut = list(y)
            y_mut[pos] = bad
            acc, _, _, _, _ = nram.run(y_mut, guesses=(n, ell, b, 2, base_x, base_prev, base_next))
            assert acc, f"Missed format error at pos={pos}, orig={orig}, bad={bad}"
            mutations += 1
    print(f"PASS [succ_nram_scan2]: literal 12-instr Scan2 (i=1..{b}) + {mutations} format mutations verified")


def test_block_decomposition_end_to_end():
    def step(x, cfg):
        pos, par, rsum = cfg
        if pos >= len(x):
            return cfg
        bit = x[pos]
        return (pos + 1, par ^ bit, rsum + (pos + 1) * bit)

    def run_M(x, cfg, steps):
        for _ in range(steps):
            cfg = step(x, cfg)
        return cfg

    def is_accept(x, cfg):
        pos, par, rsum = cfg
        return pos == len(x) and par == 1 and (rsum % 3 == 0)

    def V1(x, checkpoints, b, t1):
        if len(checkpoints) != b - 1:
            return False
        prev = (0, 0, 0)
        for i in range(1, b + 1):
            nxt = run_M(x, prev, t1)
            if i == b:
                if not is_accept(x, nxt):
                    return False
            else:
                if nxt != checkpoints[i - 1]:
                    return False
                prev = nxt
        return True

    rng = random.Random(20261230)
    trials = 0
    for n in (1, 2, 5, 8, 12):
        for b in (2, 3, 4):
            t1 = (n + b - 1) // b
            for _ in range(25):
                x = [rng.getrandbits(1) for _ in range(n)]
                want = is_accept(x, run_M(x, (0, 0, 0), n))
                honest = [run_M(x, (0, 0, 0), i * t1) for i in range(1, b)]
                assert V1(x, honest, b, t1) == want
                bad = list(honest)
                j = rng.randrange(len(bad))
                p, pa, rs = bad[j]
                bad[j] = (p, pa ^ 1, rs)
                assert not V1(x, bad, b, t1)
                assert not V1(x, honest[:-1], b, t1)
                trials += 1
    print(f"PASS [block_decomp_e2e]: {trials} random trials verified")


def main():
    audit_self_ast()
    print("PASS [ast_audit]: zero float/complex constants and names")

    # 1. Concrete exact rational witnesses in PROOF.md (both satisfy 1 < q*(a*(1-alpha)+e1))
    check_witness(
        "Theorem1_concrete",
        q=Fraction(1, 2),
        c=Fraction(51, 40),
        s=Fraction(0),
        a=Fraction(5),
        alpha=Fraction(389, 1000),
        d0=Fraction(1, 1000),
        d_cut=Fraction(1, 2000),
        e1=Fraction(1, 1000),
        e2=Fraction(1, 1000),
        a_cut=Fraction(498, 100),
    )
    check_witness(
        "Theorem2_concrete",
        q=Fraction(1, 2),
        c=Fraction(6, 5),
        s=Fraction(1, 20),
        a=Fraction(5),
        alpha=Fraction(8, 25),
        d0=Fraction(1, 4),
        d_cut=Fraction(9, 40),
        e1=Fraction(1, 1000),
        e2=Fraction(1, 1000),
        a_cut=Fraction(495, 100),
    )
    print("PASS [concrete_witnesses]: Theorem 1 (q=1/2, c=51/40) and Theorem 2 (q=1/2, c=6/5, s=1/20)")

    # 2. General Lemma 1(a) parametric builder across q and near-boundary c
    thm1_cases = [
        (Fraction(1, 2), Fraction(1, 1)),
        (Fraction(1, 2), Fraction(51, 40)),
        (Fraction(1, 2), Fraction(128077, 100000)),
        (Fraction(1, 4), Fraction(1132, 1000)),
        (Fraction(1, 10), Fraction(1051, 1000)),
        (Fraction(3, 4), Fraction(1414, 1000)),
        (Fraction(1, 1), Fraction(1414, 1000)),
    ]
    for q, c in thm1_cases:
        build_witness_thm1(q, c)
    print(f"PASS [lemma1a_parametric]: {len(thm1_cases)} Theorem 1 cases verified")

    # 3. General Lemma 1(b) parametric builder (INCLUDING audit-3's former counterexample!)
    thm2_cases = [
        (Fraction(1, 2), Fraction(6, 5), Fraction(1, 20), Fraction(8, 25)),
        (Fraction(1, 2), Fraction(102, 100), Fraction(1, 100), Fraction(5, 100)),  # audit-3 CEX!
        (Fraction(1, 2), Fraction(1, 1), Fraction(1, 10), Fraction(1, 5)),         # c = 1 boundary!
        (Fraction(1, 2), Fraction(125, 100), Fraction(1, 100), Fraction(37, 100)),
        (Fraction(1, 4), Fraction(11, 10), Fraction(1, 100), Fraction(19, 100)),
        (Fraction(1, 1), Fraction(135, 100), Fraction(1, 20), Fraction(46, 100)),
    ]
    for q, c, s, alpha in thm2_cases:
        build_witness_thm2(q, c, s, alpha)
    print(f"PASS [lemma1b_parametric]: {len(thm2_cases)} Theorem 2 cases (incl. c=1.02,s=0.01,alpha=0.05) verified")

    # 4. Literal 12-instruction successor-only NRAM checks
    test_succ_nram_scan1_and_double_and_mem()
    test_succ_nram_scan2_v1bar()

    # 5. End-to-end block decomposition
    test_block_decomposition_end_to_end()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main())
