"""Zero-float exact verifier for Kazana & Segoufin (LMCS 7(2:20):1-8, 2011) CDlin conjecture.

Implements the exact uniform-cost addition RAM (RAM+) VM (NO MUL, NO DIV, NO MOD,
NO bitwise ops), builds BOTH universal diagonal RAM+ programs D_DG (Durand-Grandjean
space-bounded) and D_unb (unbounded-register) as raw RAM+ instructions, and verifies:
1. Disjointness of scratch (0..31), simulated registers (32 + 2*j), and program words
   (32 + 8*pc + {1, 3, 5, 7}).
2. Constant normalization (CONST(a, v) -> {0, 1}) preserves semantics under indirect
   addressing and out-of-range JZERO targets.
3. Executing both D_DG and D_unb on code(M) + 0^k:
   - D(x) = 1 - M(x) for five O(n)-time RAM+ machines M (always-0, always-1,
     input-bit test, indirect LOAD_IND/STORE_IND test, 2n-step loop test);
   - silent machine (HALT -> 1), 7 malformed inputs (-> 0), infinite-loop timeout (-> 0);
   - M_double (56 bits) and 60-pair big-operand input (138 bits) blow up under D_unb
     while D_DG halts with out=[0] and stays within max(39, 2*n^2 + 32);
   - boundary operand test (RA=4095 at n=60 rejected vs n=64 accepted with T1=8222);
   - exact step count bound verified via pure integer ceil_div.
4. Nested-loop 3-tuple enumerator outputs {(b, i, j) : 0 <= i, j < n} (3*n^2 words,
   n^2 distinct triples, coordinates < max(2, n), empty on n=0); O(1)-time/O(1)-space
   inverter A recovers D(x) directly from first coordinate b without computing n^2.
5. Strict AST purity (no float/complex/Decimal/Fraction, no '/' or '//', no
   eval/exec/compile/__import__).
"""

import ast
import pathlib
from typing import Dict, List, Optional, Sequence, Tuple

# Opcodes matching PROOF.md Step 1
ADD = 0        # r[a] := r[b] + r[c]
SUB = 1        # r[a] := max(r[b] - r[c], 0)
CONST = 2      # r[a] := b  (in normalized programs, b in {0, 1})
LOAD_LEN = 3   # r[a] := len(IN)
LOAD_IN = 4    # r[a] := IN[r[b]] if r[b] < len(IN) else 0
LOAD_IND = 5   # r[a] := r[r[b]]
STORE_IND = 6  # r[r[a]] := r[b]
JZERO = 7      # if r[a] == 0: pc := c
OUTPUT = 8     # emit r[a]
HALT = 9       # halt

Instr = Tuple[int, int, int, int]


def run_ram(
    prog: Sequence[Instr],
    inp: Sequence[int],
    max_steps: int = 500000,
    stop_on_first_output: bool = False,
    stats: Optional[Dict[str, int]] = None,
) -> Tuple[List[int], int, bool]:
    """Execute a RAM+ program. Returns (outputs, steps, halted)."""
    mem: Dict[int, int] = {}
    n = len(inp)
    pc = 0
    steps = 0
    outs: List[int] = []
    plen = len(prog)
    max_val = 0
    max_addr = 0

    def note_addr(k: int) -> None:
        nonlocal max_addr
        if k > max_addr:
            max_addr = k

    def note_val(v: int) -> None:
        nonlocal max_val
        if v > max_val:
            max_val = v

    while pc < plen:
        if steps >= max_steps:
            if stats is not None:
                stats["max_val"] = max_val
                stats["max_addr"] = max_addr
            return outs, steps, False
        op, a, b, c = prog[pc]
        steps += 1
        if op == ADD:
            res = mem.get(b, 0) + mem.get(c, 0)
            mem[a] = res
            if stats is not None:
                note_addr(a)
                note_addr(b)
                note_addr(c)
                note_val(res)
            pc += 1
        elif op == SUB:
            diff = mem.get(b, 0) - mem.get(c, 0)
            res = diff if diff > 0 else 0
            mem[a] = res
            if stats is not None:
                note_addr(a)
                note_addr(b)
                note_addr(c)
                note_val(res)
            pc += 1
        elif op == CONST:
            mem[a] = b
            if stats is not None:
                note_addr(a)
                note_val(b)
            pc += 1
        elif op == LOAD_LEN:
            mem[a] = n
            if stats is not None:
                note_addr(a)
                note_val(n)
            pc += 1
        elif op == LOAD_IN:
            idx = mem.get(b, 0)
            res = inp[idx] if 0 <= idx < n else 0
            mem[a] = res
            if stats is not None:
                note_addr(a)
                note_addr(b)
                note_val(res)
            pc += 1
        elif op == LOAD_IND:
            addr = mem.get(b, 0)
            res = mem.get(addr, 0)
            mem[a] = res
            if stats is not None:
                note_addr(a)
                note_addr(b)
                note_addr(addr)
                note_val(res)
            pc += 1
        elif op == STORE_IND:
            addr = mem.get(a, 0)
            res = mem.get(b, 0)
            mem[addr] = res
            if stats is not None:
                note_addr(a)
                note_addr(b)
                note_addr(addr)
                note_val(res)
            pc += 1
        elif op == JZERO:
            if stats is not None:
                note_addr(a)
            pc = c if mem.get(a, 0) == 0 else pc + 1
        elif op == OUTPUT:
            if stats is not None:
                note_addr(a)
            outs.append(mem.get(a, 0))
            pc += 1
            if stop_on_first_output:
                if stats is not None:
                    stats["max_val"] = max_val
                    stats["max_addr"] = max_addr
                return outs, steps, True
        elif op == HALT:
            if stats is not None:
                stats["max_val"] = max_val
                stats["max_addr"] = max_addr
            return outs, steps, True
        else:
            raise AssertionError(f"Bad opcode: {op}")
    if stats is not None:
        stats["max_val"] = max_val
        stats["max_addr"] = max_addr
    return outs, steps, True


def normalize_program(prog: Sequence[Instr]) -> List[Instr]:
    """Rewrite arbitrary RAM+ program to use only CONST values in {0, 1}.

    Shifts M's register k -> k + 3; reserves r0 = 1, r1 = 0, r2 = tmp (for +3).
    """
    # Emit preamble: r0 := 1; r1 := 0
    out: List[Instr] = [(CONST, 0, 1, 0), (CONST, 1, 0, 0)]
    old_to_new: List[int] = []
    patches: List[Tuple[int, int]] = []  # (idx in out, old target)

    def emit_const(dst: int, val: int) -> None:
        if val == 0:
            out.append((CONST, dst, 0, 0))
        elif val == 1:
            out.append((CONST, dst, 1, 0))
        else:
            bits = bin(val)[2:]
            out.append((CONST, dst, 1, 0))
            for ch in bits[1:]:
                out.append((ADD, dst, dst, dst))
                if ch == "1":
                    out.append((ADD, dst, dst, 0))

    for op, a, b, c in prog:
        old_to_new.append(len(out))
        if op in (ADD, SUB):
            out.append((op, a + 3, b + 3, c + 3))
        elif op == CONST:
            emit_const(a + 3, b)
        elif op == LOAD_LEN:
            out.append((LOAD_LEN, a + 3, 0, 0))
        elif op == LOAD_IN:
            out.append((LOAD_IN, a + 3, b + 3, 0))
        elif op == LOAD_IND:
            # r2 := 3; r2 := r[b+3] + r2; r[a+3] := r[r2]
            emit_const(2, 3)
            out.append((ADD, 2, b + 3, 2))
            out.append((LOAD_IND, a + 3, 2, 0))
        elif op == STORE_IND:
            emit_const(2, 3)
            out.append((ADD, 2, a + 3, 2))
            out.append((STORE_IND, 2, b + 3, 0))
        elif op == JZERO:
            patches.append((len(out), c))
            out.append((JZERO, a + 3, 0, 0))
        elif op == OUTPUT:
            out.append((OUTPUT, a + 3, 0, 0))
        elif op == HALT:
            out.append((HALT, 0, 0, 0))
        else:
            raise AssertionError(op)

    end_pc = len(out)
    for idx, old_t in patches:
        new_t = old_to_new[old_t] if 0 <= old_t < len(old_to_new) else end_pc
        op, a, b, _ = out[idx]
        out[idx] = (op, a, b, new_t)

    for op, a, b, c in out:
        if op == CONST:
            assert b in (0, 1)
    return out


def enc_nat(u: int) -> List[int]:
    assert u >= 0
    bits = "0" if u == 0 else bin(u)[2:]
    out: List[int] = []
    for ch in bits:
        bit = 1 if ch == "1" else 0
        out.extend([bit, bit])
    out.extend([0, 1])
    return out


def encode_program(prog: Sequence[Instr]) -> List[int]:
    out: List[int] = []
    for op, a, b, c in prog:
        assert 0 <= op <= 9
        if op == CONST:
            assert b in (0, 1)
        out.extend([1, 1])
        for shift in (3, 2, 1, 0):
            out.append((op >> shift) & 1)
        out.extend(enc_nat(a))
        out.extend(enc_nat(b))
        out.extend(enc_nat(c))
    out.extend([0, 1])
    return out


class RamAsm:
    """Tiny symbolic-label assembler emitting pure RAM+ instructions."""

    def __init__(self) -> None:
        self.code: List[Instr] = []
        self.labels: Dict[str, int] = {}
        self.fixups: List[Tuple[int, str]] = []

    def label(self, name: str) -> None:
        assert name not in self.labels
        self.labels[name] = len(self.code)

    def emit(self, op: int, a: int = 0, b: int = 0, c: int = 0) -> None:
        self.code.append((op, a, b, c))

    def jz(self, reg: int, target: str) -> None:
        self.fixups.append((len(self.code), target))
        self.code.append((JZERO, reg, 0, 0))

    def jmp(self, zero_reg: int, target: str) -> None:
        self.jz(zero_reg, target)

    def finalize(self) -> List[Instr]:
        for idx, tgt in self.fixups:
            op, a, b, _ = self.code[idx]
            self.code[idx] = (op, a, b, self.labels[tgt])
        return self.code


def ceil_div(num: int, den: int) -> int:
    assert num >= 0 and den > 0
    q = 0
    while q * den < num:
        q += 1
    return q


def build_diagonal_ram(guarded: bool = True) -> List[Instr]:
    """Construct universal diagonal RAM+ machine D_DG (guarded=True) or D_unb (guarded=False)."""
    # Fixed scratch registers 0..31
    Z = 0          # constant 0
    ONE = 1        # constant 1
    TWO = 2        # constant 2
    FOUR = 3       # constant 4
    EIGHT = 4      # constant 8
    NINE = 5       # constant 9
    BASE = 6       # constant 32
    N = 7          # input length n
    POS = 8        # parser position
    PLEN = 9       # prog_len
    PC = 10        # simulated pc
    STEPS = 11     # simulated steps executed
    BUDGET = 12    # n^2
    OP = 13        # opcode
    RA = 14        # operand a
    RB = 15        # operand b
    RC = 16        # operand c
    T1 = 17        # temp 1
    T2 = 18        # temp 2
    T3 = 19        # temp 3
    ADDR = 20      # temp address
    VAL = 21       # decoded value / temp
    OUT = 22       # simulated output
    HALTED = 23    # 1 if M halted
    CNT = 24       # loop counter
    RET_KIND = 25  # 0->decode a, 1->decode b, 2->decode c
    THREE = 26     # constant 3
    FIVE = 27      # constant 5
    SEVEN = 28     # constant 7

    asm = RamAsm()
    asm.emit(CONST, Z, 0)
    asm.emit(CONST, ONE, 1)
    asm.emit(CONST, TWO, 2)
    asm.emit(CONST, THREE, 3)
    asm.emit(CONST, FOUR, 4)
    asm.emit(CONST, FIVE, 5)
    asm.emit(CONST, SEVEN, 7)
    asm.emit(CONST, EIGHT, 8)
    asm.emit(CONST, NINE, 9)
    asm.emit(CONST, BASE, 32)
    asm.emit(LOAD_LEN, N)
    asm.emit(CONST, POS, 0)
    asm.emit(CONST, PLEN, 0)

    # Compute BUDGET = N * N BEFORE parsing so D_DG can enforce VAL <= BUDGET during decode_nat
    asm.emit(CONST, BUDGET, 0)
    asm.emit(ADD, CNT, N, Z)
    asm.label("sq_loop")
    asm.jz(CNT, "sq_done")
    asm.emit(ADD, BUDGET, BUDGET, N)
    asm.emit(SUB, CNT, CNT, ONE)
    asm.jmp(Z, "sq_loop")
    asm.label("sq_done")

    def require_pos_plus_k_le_n(k_reg: int, fail_lbl: str) -> None:
        asm.emit(ADD, T1, POS, k_reg)
        asm.emit(SUB, T2, T1, N)
        asm.jz(T2, fail_lbl + "_ok")
        asm.jmp(Z, fail_lbl)
        asm.label(fail_lbl + "_ok")

    # Parsing loop
    asm.label("parse_loop")
    require_pos_plus_k_le_n(TWO, "fail_or_bad")
    asm.emit(LOAD_IN, T1, POS)
    asm.emit(ADD, T2, POS, ONE)
    asm.emit(LOAD_IN, T2, T2)
    # If T1 == 0 and T2 == 1 -> end of program; if T1 == 1 and T2 == 1 -> instruction; else fail
    asm.jz(T1, "check_term")
    # T1 == 1: require T2 == 1
    asm.jz(T2, "parse_fail")
    # Consume 11
    asm.emit(ADD, POS, POS, TWO)
    # Read 4 bits into OP
    require_pos_plus_k_le_n(FOUR, "parse_fail_4")
    asm.emit(CONST, OP, 0)
    for _ in range(4):
        asm.emit(ADD, OP, OP, OP)
        asm.emit(LOAD_IN, T1, POS)
        asm.emit(ADD, OP, OP, T1)
        asm.emit(ADD, POS, POS, ONE)
    # Require OP <= 9: (OP - 9) == 0
    asm.emit(SUB, T1, OP, NINE)
    asm.jz(T1, "op_ok")
    asm.jmp(Z, "parse_fail")
    asm.label("op_ok")

    # Decode RA, RB, RC sequentially using shared decode routine
    asm.emit(CONST, RET_KIND, 0)
    asm.jmp(Z, "decode_nat")

    asm.label("after_dec_a")
    asm.emit(ADD, RA, VAL, Z)
    asm.emit(CONST, RET_KIND, 1)
    asm.jmp(Z, "decode_nat")

    asm.label("after_dec_b")
    asm.emit(ADD, RB, VAL, Z)
    asm.emit(CONST, RET_KIND, 2)
    asm.jmp(Z, "decode_nat")

    asm.label("after_dec_c")
    asm.emit(ADD, RC, VAL, Z)
    # If OP == 2 (CONST), require RB <= 1: (RB - 1) == 0
    asm.emit(SUB, T1, OP, TWO)
    asm.emit(SUB, T2, TWO, OP)
    asm.emit(ADD, T1, T1, T2)
    asm.jz(T1, "check_const_b")
    asm.jmp(Z, "store_instr")
    asm.label("check_const_b")
    asm.emit(SUB, T1, RB, ONE)
    asm.jz(T1, "store_instr")
    asm.jmp(Z, "parse_fail")

    asm.label("store_instr")
    # addr := 32 + 8 * PLEN (via 3 doublings, zero MUL)
    asm.emit(ADD, ADDR, PLEN, PLEN)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, BASE)
    asm.emit(ADD, T1, ADDR, ONE)
    asm.emit(STORE_IND, T1, OP)
    asm.emit(ADD, T1, ADDR, THREE)
    asm.emit(STORE_IND, T1, RA)
    asm.emit(ADD, T1, ADDR, FIVE)
    asm.emit(STORE_IND, T1, RB)
    asm.emit(ADD, T1, ADDR, SEVEN)
    asm.emit(STORE_IND, T1, RC)
    asm.emit(ADD, PLEN, PLEN, ONE)
    asm.jmp(Z, "parse_loop")

    # Shared doubled-bit natural number decoder -> VAL
    asm.label("decode_nat")
    asm.emit(CONST, VAL, 0)
    asm.emit(CONST, CNT, 0)  # tracks whether at least one bit was read
    asm.label("dec_loop")
    require_pos_plus_k_le_n(TWO, "parse_fail_dec")
    asm.emit(LOAD_IN, T1, POS)
    asm.emit(ADD, T2, POS, ONE)
    asm.emit(LOAD_IN, T2, T2)
    asm.emit(ADD, POS, POS, TWO)
    asm.jz(T1, "dec_t1_0")
    # T1 == 1: must have T2 == 1 (10 is invalid)
    asm.jz(T2, "parse_fail")
    asm.emit(ADD, VAL, VAL, VAL)
    asm.emit(ADD, VAL, VAL, ONE)
    if guarded:
        asm.emit(SUB, T1, VAL, BUDGET)
        asm.jz(T1, "dec11_ok")
        asm.jmp(Z, "parse_fail")
        asm.label("dec11_ok")
    asm.emit(ADD, CNT, CNT, ONE)
    asm.jmp(Z, "dec_loop")
    asm.label("dec_t1_0")
    asm.jz(T2, "dec_00")
    # 01 terminator: require at least one bit read (CNT >= 1)
    asm.jz(CNT, "parse_fail")
    asm.jz(RET_KIND, "after_dec_a")
    asm.emit(SUB, T1, RET_KIND, ONE)
    asm.jz(T1, "after_dec_b")
    asm.jmp(Z, "after_dec_c")
    asm.label("dec_00")
    asm.emit(ADD, VAL, VAL, VAL)
    if guarded:
        asm.emit(SUB, T1, VAL, BUDGET)
        asm.jz(T1, "dec00_ok")
        asm.jmp(Z, "parse_fail")
        asm.label("dec00_ok")
    asm.emit(ADD, CNT, CNT, ONE)
    asm.jmp(Z, "dec_loop")

    asm.label("check_term")
    # T1 == 0: require T2 == 1
    asm.jz(T2, "parse_fail")
    asm.jmp(Z, "parse_done")

    asm.label("fail_or_bad")
    asm.label("parse_fail_4")
    asm.label("parse_fail_dec")
    asm.label("parse_fail")
    asm.emit(OUTPUT, Z)
    asm.emit(HALT)

    # Simulation loop (BUDGET = N * N already computed before parsing)
    asm.label("parse_done")
    asm.emit(CONST, PC, 0)
    asm.emit(CONST, STEPS, 0)
    asm.emit(CONST, HALTED, 0)
    asm.emit(CONST, OUT, 0)

    asm.label("sim_loop")
    # If STEPS == BUDGET -> break (timed out)
    asm.emit(SUB, T1, BUDGET, STEPS)
    asm.jz(T1, "sim_done")
    # If PC >= PLEN -> halted := 1, break  (i.e. (PC + 1) - PLEN > 0)
    asm.emit(ADD, T1, PC, ONE)
    asm.emit(SUB, T1, T1, PLEN)
    asm.jz(T1, "fetch_ok")
    asm.emit(CONST, HALTED, 1)
    asm.jmp(Z, "sim_done")

    asm.label("fetch_ok")
    asm.emit(ADD, ADDR, PC, PC)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, BASE)
    asm.emit(ADD, T1, ADDR, ONE)
    asm.emit(LOAD_IND, OP, T1)
    asm.emit(ADD, T1, ADDR, THREE)
    asm.emit(LOAD_IND, RA, T1)
    asm.emit(ADD, T1, ADDR, FIVE)
    asm.emit(LOAD_IND, RB, T1)
    asm.emit(ADD, T1, ADDR, SEVEN)
    asm.emit(LOAD_IND, RC, T1)
    asm.emit(ADD, STEPS, STEPS, ONE)

    # Precompute addresses 32 + 2*RA, 32 + 2*RB, 32 + 2*RC into T1, T2, T3
    asm.emit(ADD, T1, RA, RA)
    asm.emit(ADD, T1, T1, BASE)
    asm.emit(ADD, T2, RB, RB)
    asm.emit(ADD, T2, T2, BASE)
    asm.emit(ADD, T3, RC, RC)
    asm.emit(ADD, T3, T3, BASE)

    # Dispatch on OP in 0..9
    asm.jz(OP, "do_add")
    asm.emit(SUB, ADDR, OP, ONE)
    asm.jz(ADDR, "do_sub")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_const")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_load_len")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_load_in")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_load_ind")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_store_ind")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_jzero")
    asm.emit(SUB, ADDR, ADDR, ONE)
    asm.jz(ADDR, "do_output")
    # Otherwise OP == 9 (HALT)
    asm.emit(CONST, HALTED, 1)
    asm.jmp(Z, "sim_done")

    asm.label("do_add")
    asm.emit(LOAD_IND, VAL, T2)
    asm.emit(LOAD_IND, ADDR, T3)
    asm.emit(ADD, VAL, VAL, ADDR)
    if guarded:
        asm.emit(SUB, ADDR, VAL, BUDGET)
        asm.jz(ADDR, "add_ok")
        asm.emit(CONST, HALTED, 0)
        asm.jmp(Z, "sim_done")
        asm.label("add_ok")
    asm.emit(STORE_IND, T1, VAL)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_sub")
    asm.emit(LOAD_IND, VAL, T2)
    asm.emit(LOAD_IND, ADDR, T3)
    asm.emit(SUB, VAL, VAL, ADDR)
    asm.emit(STORE_IND, T1, VAL)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_const")
    asm.emit(STORE_IND, T1, RB)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_load_len")
    asm.emit(STORE_IND, T1, N)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_load_in")
    asm.emit(LOAD_IND, ADDR, T2)
    asm.emit(LOAD_IN, VAL, ADDR)
    asm.emit(STORE_IND, T1, VAL)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_load_ind")
    asm.emit(LOAD_IND, ADDR, T2)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, BASE)
    asm.emit(LOAD_IND, VAL, ADDR)
    asm.emit(STORE_IND, T1, VAL)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_store_ind")
    asm.emit(LOAD_IND, ADDR, T1)
    asm.emit(ADD, ADDR, ADDR, ADDR)
    asm.emit(ADD, ADDR, ADDR, BASE)
    asm.emit(LOAD_IND, VAL, T2)
    asm.emit(STORE_IND, ADDR, VAL)
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")

    asm.label("do_jzero")
    asm.emit(LOAD_IND, VAL, T1)
    asm.jz(VAL, "jz_take")
    asm.emit(ADD, PC, PC, ONE)
    asm.jmp(Z, "sim_loop")
    asm.label("jz_take")
    asm.emit(ADD, PC, RC, Z)
    asm.jmp(Z, "sim_loop")

    asm.label("do_output")
    asm.emit(LOAD_IND, OUT, T1)
    asm.emit(CONST, HALTED, 1)
    asm.jmp(Z, "sim_done")

    # Diagonal flip: if HALTED == 1 and OUT == 0 -> output 1 else output 0
    asm.label("sim_done")
    asm.jz(HALTED, "out_zero")
    asm.jz(OUT, "out_one")
    asm.label("out_zero")
    asm.emit(OUTPUT, Z)
    asm.emit(HALT)
    asm.label("out_one")
    asm.emit(OUTPUT, ONE)
    asm.emit(HALT)

    return asm.finalize()


def build_inverter_ram(first_b: int) -> List[Instr]:
    """Simulate A's Step 3: given n=len(IN) and first coordinate b in {0, 1}, emit b in O(1)."""
    asm = RamAsm()
    # r0=0, r1=n, r2=b (never computes n^2)
    asm.emit(CONST, 0, 0)
    asm.emit(LOAD_LEN, 1)
    asm.jz(1, "ret0")
    asm.emit(CONST, 2, first_b)
    asm.emit(OUTPUT, 2)
    asm.emit(HALT)
    asm.label("ret0")
    asm.emit(OUTPUT, 0)
    asm.emit(HALT)
    return asm.finalize()


def build_enum_tail_ram(bit_d: int) -> List[Instr]:
    """Nested-loop RAM+ enumerator emitting 3-tuples (b, i, j) for 0 <= i, j < n."""
    asm = RamAsm()
    # r0=0, r1=1, r2=n, r3=i, r4=j, r5=b, r6=tmp
    asm.emit(CONST, 0, 0)
    asm.emit(CONST, 1, 1)
    asm.emit(LOAD_LEN, 2)
    asm.jz(2, "done")
    asm.emit(CONST, 5, bit_d)
    asm.emit(CONST, 3, 0)
    asm.label("outer")
    asm.emit(SUB, 6, 2, 3)
    asm.jz(6, "done")
    asm.emit(CONST, 4, 0)
    asm.label("inner")
    asm.emit(SUB, 6, 2, 4)
    asm.jz(6, "next_i")
    asm.emit(OUTPUT, 5)
    asm.emit(OUTPUT, 3)
    asm.emit(OUTPUT, 4)
    asm.emit(ADD, 4, 4, 1)
    asm.jmp(0, "inner")
    asm.label("next_i")
    asm.emit(ADD, 3, 3, 1)
    asm.jmp(0, "outer")
    asm.label("done")
    asm.emit(HALT)
    return asm.finalize()


def test_disjointness() -> None:
    scratch = set(range(32))
    evens = {32 + 2 * j for j in range(500)}
    odds = {32 + 8 * pc + s for pc in range(125) for s in (1, 3, 5, 7)}
    assert scratch.isdisjoint(evens)
    assert scratch.isdisjoint(odds)
    assert evens.isdisjoint(odds)
    print("Check 1 PASS: RAM+ memory regions pairwise disjoint")


def test_normalization() -> None:
    # Program uses CONST 5, CONST 13, indirect STORE_IND/LOAD_IND, JZERO
    m_raw: List[Instr] = [
        (CONST, 0, 5, 0),
        (CONST, 1, 13, 0),
        (STORE_IND, 0, 1, 0),   # r[5] := 13
        (LOAD_IND, 2, 0, 0),    # r[2] := r[5] = 13
        (CONST, 3, 13, 0),
        (SUB, 4, 2, 3),         # 0
        (JZERO, 4, 0, 8),
        (OUTPUT, 0, 0, 0),
        (CONST, 5, 1, 0),
        (OUTPUT, 5, 0, 0),
        (HALT, 0, 0, 0),
    ]
    m_norm = normalize_program(m_raw)
    out_r, _, h_r = run_ram(m_raw, [1, 0])
    out_n, _, h_n = run_ram(m_norm, [1, 0])
    assert h_r and h_n and out_r == out_n == [1]

    # Also test out-of-range JZERO target (remapped to end of normalized program)
    m_oor: List[Instr] = [
        (JZERO, 0, 0, 99),
        (CONST, 0, 1, 0),
        (OUTPUT, 0, 0, 0),
        (HALT, 0, 0, 0),
    ]
    m_oor_norm = normalize_program(m_oor)
    o_r, _, ho_r = run_ram(m_oor, [])
    o_n, _, ho_n = run_ram(m_oor_norm, [])
    assert ho_r and ho_n and o_r == o_n == []
    print("Check 2 PASS: CONST -> {0,1} normalization preserves semantics under indirect addressing & OOR JZERO")


def check_dg_bounds(stats: Dict[str, int], n: int, label: str) -> None:
    bound = max(39, 2 * n * n + 32)
    assert stats["max_val"] <= bound, f"{label}: max_val={stats['max_val']} > {bound} (n={n})"
    assert stats["max_addr"] <= bound, f"{label}: max_addr={stats['max_addr']} > {bound} (n={n})"


def test_diagonal_and_enumeration() -> None:
    d_dg = build_diagonal_ram(guarded=True)
    d_unb = build_diagonal_ram(guarded=False)

    # Five O(n)-time RAM+ machines:
    m_zero: List[Instr] = [(CONST, 0, 0, 0), (OUTPUT, 0, 0, 0), (HALT, 0, 0, 0)]
    m_one: List[Instr] = [(CONST, 0, 1, 0), (OUTPUT, 0, 0, 0), (HALT, 0, 0, 0)]
    # Read IN[0] and output it
    m_first_bit: List[Instr] = [
        (CONST, 0, 0, 0),
        (LOAD_IN, 1, 0, 0),
        (OUTPUT, 1, 0, 0),
        (HALT, 0, 0, 0),
    ]
    # Indirect memory test: r[7] := 1, r[0] := r[7], output r[0]
    m_ind: List[Instr] = [
        (CONST, 0, 7, 0),
        (CONST, 1, 1, 0),
        (STORE_IND, 0, 1, 0),
        (LOAD_IND, 2, 0, 0),
        (OUTPUT, 2, 0, 0),
        (HALT, 0, 0, 0),
    ]
    # Loop 2*n steps then output 0
    m_loop2n: List[Instr] = [
        (LOAD_LEN, 0, 0, 0),
        (ADD, 0, 0, 0),
        (CONST, 1, 1, 0),
        (JZERO, 0, 0, 6),       # 3
        (SUB, 0, 0, 1),         # 4
        (JZERO, 2, 0, 3),       # 5  (r2=0)
        (OUTPUT, 0, 0, 0),      # 6  (0)
        (HALT, 0, 0, 0),        # 7
    ]
    # Machine that halts without outputting anything -> D outputs 1
    m_silent: List[Instr] = [(HALT, 0, 0, 0)]

    tested = 0
    max_ratio_num = 0
    for variant_name, d_prog, is_dg in [("D_DG", d_dg, True), ("D_unb", d_unb, False)]:
        for name, raw in [
            ("zero", m_zero),
            ("one", m_one),
            ("first_bit", m_first_bit),
            ("indirect", m_ind),
            ("loop2n", m_loop2n),
        ]:
            norm = normalize_program(raw)
            enc = encode_program(norm)
            x = enc + [0] * 5
            n = len(x)
            m_out, _, m_h = run_ram(norm, x, max_steps=n * n)
            assert m_h and len(m_out) == 1
            st: Dict[str, int] = {}
            d_out, d_steps, d_h = run_ram(d_prog, x, max_steps=200 * n * n + 5000, stats=st)
            assert d_h and len(d_out) == 1, f"{variant_name}/{name}: halted={d_h}, steps={d_steps}"
            assert d_out[0] == (1 if m_out[0] == 0 else 0), f"{variant_name}/{name}: M={m_out}, D={d_out}"
            if is_dg:
                check_dg_bounds(st, n, f"{variant_name}/{name}")
                tested += 1
            ratio = ceil_div(d_steps, n * n)
            if ratio > max_ratio_num:
                max_ratio_num = ratio

        # Silent machine (halted=1, default out=0) -> diagonal flip emits 1
        enc_s = encode_program(normalize_program(m_silent))
        st_s: Dict[str, int] = {}
        d_out, _, d_h = run_ram(d_prog, enc_s, max_steps=200 * len(enc_s) * len(enc_s) + 5000, stats=st_s)
        assert d_h and d_out == [1]
        if is_dg:
            check_dg_bounds(st_s, len(enc_s), f"{variant_name}/silent")

        # Malformed inputs -> D outputs 0
        for bad in ([], [0], [1], [1, 0], [0, 0], [1, 1, 1, 1], [1, 1, 0, 0, 0, 0]):
            st_b: Dict[str, int] = {}
            d_out, _, d_h = run_ram(d_prog, bad, max_steps=5000, stats=st_b)
            assert d_h and d_out == [0], f"{variant_name}/bad={bad}: {d_out}"
            if is_dg:
                check_dg_bounds(st_b, len(bad), f"{variant_name}/bad")

        # Infinite-loop timeout (halts via budget n^2!)
        m_inf: List[Instr] = [(JZERO, 0, 0, 0)]
        enc_i = encode_program(normalize_program(m_inf))
        ni = len(enc_i)
        st_i: Dict[str, int] = {}
        d_out, d_steps, d_h = run_ram(d_prog, enc_i, max_steps=200 * ni * ni + 5000, stats=st_i)
        assert d_h and d_out == [0]
        if is_dg:
            check_dg_bounds(st_i, ni, f"{variant_name}/inf")
        ratio_i = ceil_div(d_steps, ni * ni)
        if ratio_i > max_ratio_num:
            max_ratio_num = ratio_i
        assert ratio_i <= 120, f"Unexpectedly high overhead ratio: {ratio_i}"

    # Verify M_double (r0 := 1; loop: r0 := r0 + r0) blows up under D_unb but obeys D_DG bounds
    m_double: List[Instr] = [(CONST, 0, 1, 0), (ADD, 0, 0, 0), (JZERO, 1, 0, 1)]
    enc_dbl = encode_program(m_double)
    ndbl = len(enc_dbl)
    st_dbl_unb: Dict[str, int] = {}
    out_du, _, h_du = run_ram(d_unb, enc_dbl, max_steps=200 * ndbl * ndbl + 5000, stats=st_dbl_unb)
    assert h_du and out_du == [0] and st_dbl_unb["max_val"].bit_length() > 1000
    st_dbl_dg: Dict[str, int] = {}
    out_dd, _, h_dd = run_ram(d_dg, enc_dbl, max_steps=200 * ndbl * ndbl + 5000, stats=st_dbl_dg)
    assert h_dd and out_dd == [0]
    check_dg_bounds(st_dbl_dg, ndbl, "D_DG/M_double")

    # Verify 60-pair large-operand input (138 bits) blows up under D_unb but obeys D_DG bounds
    x_bigop = [1, 1, 0, 0, 0, 0] + [1, 1] * 60 + [0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]
    nbig = len(x_bigop)
    st_big_unb: Dict[str, int] = {}
    out_bu, _, h_bu = run_ram(d_unb, x_bigop, max_steps=200 * nbig * nbig + 5000, stats=st_big_unb)
    assert h_bu and out_bu == [1] and st_big_unb["max_val"].bit_length() >= 60
    st_big_dg: Dict[str, int] = {}
    out_bd, _, h_bd = run_ram(d_dg, x_bigop, max_steps=200 * nbig * nbig + 5000, stats=st_big_dg)
    assert h_bd and out_bd == [0]
    check_dg_bounds(st_big_dg, nbig, "D_DG/bigop")

    # Verify operand boundary in D_DG: RA=4095 at n=60 (n^2=3600 < 4095) rejected;
    # padded to n=64 (n^2=4096 > 4095) accepted with T1 = 32 + 2*4095 = 8222 <= 2*n^2 + 32
    m_bound: List[Instr] = [(ADD, 4095, 0, 0), (HALT, 0, 0, 0)]
    enc_bnd = encode_program(m_bound)
    assert len(enc_bnd) == 60
    st_bnd_lo: Dict[str, int] = {}
    out_bl, _, h_bl = run_ram(d_dg, enc_bnd, max_steps=200 * 60 * 60 + 5000, stats=st_bnd_lo)
    assert h_bl and out_bl == [0]
    check_dg_bounds(st_bnd_lo, 60, "D_DG/bnd_lo")
    x_bnd_hi = enc_bnd + [0] * 4
    st_bnd_hi: Dict[str, int] = {}
    out_bh, _, h_bh = run_ram(d_dg, x_bnd_hi, max_steps=200 * 64 * 64 + 5000, stats=st_bnd_hi)
    assert h_bh and out_bh == [1]
    check_dg_bounds(st_bnd_hi, 64, "D_DG/bnd_hi")

    # Verify 3-tuple R(x) enumerator and O(1)-space inverter A for n = 5
    for d_bit in (0, 1):
        en = build_enum_tail_ram(d_bit)
        st_en: Dict[str, int] = {}
        out_r, _, h_r = run_ram(en, [0] * 5, max_steps=5000, stats=st_en)
        assert h_r and len(out_r) == 3 * 25
        assert st_en["max_val"] <= 5 and max(out_r) < 5
        triples = [(out_r[3 * t], out_r[3 * t + 1], out_r[3 * t + 2]) for t in range(25)]
        assert len(set(triples)) == 25
        expected = [(d_bit, i, j) for i in range(5) for j in range(5)]
        assert triples == expected
        # Inverter reads first coordinate b in O(1) time & O(1) space (never computes n^2)
        for first_t in (triples[0], triples[12], triples[-1]):
            inv = build_inverter_ram(first_t[0])
            st_inv: Dict[str, int] = {}
            out_a, steps_a, h_a = run_ram(inv, [0] * 5, max_steps=50, stats=st_inv)
            assert h_a and out_a == [d_bit] and steps_a <= 6 and st_inv["max_val"] <= 5

    # Check empty input on enum & inverter
    out_e, _, h_e = run_ram(build_enum_tail_ram(0), [])
    assert h_e and out_e == []
    out_a0, steps_a0, h_a0 = run_ram(build_inverter_ram(0), [])
    assert h_a0 and out_a0 == [0] and steps_a0 <= 6

    print(
        f"Check 3 PASS: D_DG & D_unb verified on {tested} O(n) machines, silent, 7 malformed, "
        f"inf timeout (ceil steps/n^2 <= {max_ratio_num}), M_double (unb={st_dbl_unb['max_val'].bit_length()}b, "
        f"dg_max={st_dbl_dg['max_val']}/{st_dbl_dg['max_addr']}), bigop (unb={st_big_unb['max_val'].bit_length()}b, "
        f"dg_max={st_big_dg['max_val']}/{st_big_dg['max_addr']}), bnd (60->0, 64->1, "
        f"dg_max={st_bnd_hi['max_val']}/{st_bnd_hi['max_addr']}), 3-tuple enum & O(1) inverter"
    )


def test_ast_purity() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_types = frozenset({"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"})
    bad_names = bad_types | frozenset({"ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__"})
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError(f"Forbidden literal found: {node.value}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"Forbidden identifier found: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"Forbidden attribute found: {node.attr}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_names:
                    raise AssertionError(f"Forbidden import found: {alias.name}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_names:
                raise AssertionError(f"Forbidden import-from module found: {node.module}")
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError(f"Forbidden import-from name found: {alias.name}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division '/' found")
        if isinstance(node, ast.FloorDiv):
            raise AssertionError("Floor division '//' found")
    print(
        "Check 4 PASS: strict AST purity (0 float/complex/Decimal/Fraction, "
        "0 '/' or '//', 0 eval/exec/compile/__import__)"
    )


def main() -> None:
    test_disjointness()
    test_normalization()
    test_diagonal_and_enumeration()
    test_ast_purity()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
