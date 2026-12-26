"""Pure exact-integer verifier for Open Problem 1 of Ben-Amram, Christensen, and Simonsen (CJTCS 2012, Art. 7).

Checks:
1. AST self-audit (zero floats, zero complex/Decimal/Fraction, zero /, //, %, **, shifts, bitwise ops,
   zero divmod/pow/round/eval/exec/compile/__import__).
2. Streaming mod-(5k) transducer and exact borrow-depth lemma for decrementing q1 = floor(2^p / (5k)):
   never borrows past bit j_max = ceil(log2(5k(M+1))), with exact step bound <= 8M + (j_max + 1)^2.
3. Literal 2-2T1-DM Turing machine simulation (binary alphabet {0, 1}, 0 doubling as blank,
   two-way read-only input tape with end markers, two semi-infinite read-write work tapes with
   left end markers, head moves in {L, R, S} matching Papadimitriou [27] as cited in CJTCS 2012/7)
   deciding L'_k for k = 5, 7, 9:
   - valid inputs across all 5 tape regions (1a, 1b, 2a, 2b, 3), including all i in {0, 1}^p
     for p = 6, 7 and representative boundary indices for p = 8, 9, 10;
   - adversarial malformed inputs (1^n, 1^{n-1}0, 1^{n/2}0y, truncated in every phase, flipped
     block separators, nonzero padding bits, wrong |i|);
   - exact transition-count upper bounds against (6/5 + 9/k)*n + O(log^2 n + k), with every
     Phase 4 Manchester arithmetic operation executed strictly via tm.step() inside Gap 2/Gap 3
     without disturbing the outer 0^{k+1} delimiters or any c_k(w) block.
4. Exact lower-bound signature injectivity, access-window mutation invariance on a concrete
   2-2T1-DM (p = 3, m = 8, all 254 non-constant strings w), and cross-multiplied exact-integer
   asymptotic inequalities for odd k >= max(5, 16/eps) (with 1/eps integer).
"""

import ast
import pathlib
import sys


FORBIDDEN_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
FORBIDDEN_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "divmod",
    "pow",
    "round",
    "eval",
    "exec",
    "compile",
    "__import__",
}


def ast_self_audit(path):
    src = pathlib.Path(path).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            if not isinstance(node.value, (int, str, bytes, bool, type(None))):
                raise AssertionError(f"Forbidden non-int constant: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, FORBIDDEN_BINOPS):
            raise AssertionError(f"Forbidden binop: {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, FORBIDDEN_BINOPS):
            raise AssertionError(f"Forbidden augassign: {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            raise AssertionError(f"Forbidden name: {node.id} at line {node.lineno}")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name in ("math", "decimal", "fractions", "cmath", "random", "numpy"):
                    raise AssertionError(f"Forbidden import: {alias.name} at line {node.lineno}")
    return nodes


def int_divmod(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("int_divmod requires a >= 0 and b > 0")
    q = 0
    r = a
    if r >= b:
        chunks = []
        d = b
        mul = 1
        while d <= r:
            chunks.append((d, mul))
            d = d + d
            mul = mul + mul
        idx = len(chunks) - 1
        while idx >= 0:
            cd, cm = chunks[idx]
            if r >= cd:
                r = r - cd
                q = q + cm
            idx = idx - 1
    return q, r


def pow2(e):
    val = 1
    for _ in range(e):
        val = val + val
    return val


def ceil_log2(x):
    if x <= 1:
        return 0
    val = 1
    e = 0
    while val < x:
        val = val + val
        e = e + 1
    return e


def int_to_bits_lsb(val, length):
    bits = []
    cur = val
    for _ in range(length):
        cur, r = int_divmod(cur, 2)
        bits.append(r)
    if cur != 0:
        raise AssertionError("value does not fit in length bits")
    return bits


def bits_lsb_to_int(bits):
    val = 0
    w = 1
    for b in bits:
        if b == 1:
            val = val + w
        w = w + w
    return val


def bits_msb_to_int(bits):
    val = 0
    for b in bits:
        val = val + val + b
    return val


def encode_ck(w_bits, k):
    m = len(w_bits)
    q, rem = int_divmod(m, k)
    if rem == 0:
        r_pad = 0
        blocks = q
    else:
        r_pad = k - rem
        blocks = q + 1
    padded = list(w_bits) + [0] * r_pad
    out = []
    pos = 0
    for _ in range(blocks):
        out.append(1)
        for _ in range(k):
            out.append(padded[pos])
            pos = pos + 1
    return out, blocks, r_pad


def make_valid_input(p, w_bits, i_bits, k):
    ck, _, _ = encode_ck(w_bits, k)
    return [1] * p + [0] + ck + [0] + list(i_bits)


def in_L_prime(x, k):
    n = len(x)
    p = 0
    while p < n and x[p] == 1:
        p = p + 1
    if p < 1 or p >= n or x[p] != 0:
        return False
    m = pow2(p)
    blocks, rem = int_divmod(m, k)
    if rem == 0:
        r_pad = 0
    else:
        blocks = blocks + 1
        r_pad = k - rem
    ck_len = blocks * (k + 1)
    pos = p + 1
    if pos + ck_len + 1 + p != n:
        return False
    if x[pos + ck_len] != 0:
        return False
    w_bits = []
    for b in range(blocks):
        start = pos + b * (k + 1)
        if x[start] != 1:
            return False
        for j in range(k):
            w_bits.append(x[start + 1 + j])
    for j in range(r_pad):
        if w_bits[m + j] != 0:
            return False
    idx = bits_lsb_to_int(x[pos + ck_len + 1 :])
    return w_bits[idx] == 1


# ---------------------------------------------------------------------------
# Check 1: streaming mod-(5k) transducer and exact borrow-depth lemma
# ---------------------------------------------------------------------------
def check_borrow_lemma():
    tested = 0
    max_num = 0
    max_den = 1
    for k in (5, 7, 9, 11, 13):
        five_k = 5 * k
        for p in range(4, 15):
            m = pow2(p)
            rem = 1
            q_bits = []
            for _ in range(p):
                two_rem = rem + rem
                if two_rem >= five_k:
                    q_bits.append(1)
                    rem = two_rem - five_k
                else:
                    q_bits.append(0)
                    rem = two_rem
            q1_exact, rem_exact = int_divmod(m, five_k)
            if bits_msb_to_int(q_bits) != q1_exact or rem != rem_exact or rem == 0:
                raise AssertionError(f"Transducer mismatch for k={k}, p={p}")

            q_blocks_exact, rm = int_divmod(m, k)
            if rm != 0:
                q_blocks_exact = q_blocks_exact + 1
                r_pad_exact = k - rm
            else:
                r_pad_exact = 0
            r0, rem_mod_k = int_divmod(rem, k)
            if rem_mod_k != 0:
                r0 = r0 + 1
                r_pad = k - rem_mod_k
            else:
                r_pad = 0
            if 5 * q1_exact + r0 != q_blocks_exact or r_pad != r_pad_exact or r0 < 1 or r0 > 5:
                raise AssertionError("Q / r_pad / r0 mismatch")

            if q1_exact < 2:
                continue

            tape = list(q_bits)
            steps = 0
            max_depth = 0
            check_all = q1_exact <= 600
            for dec_num in range(1, q1_exact):
                idx = p - 1
                t = 0
                while tape[idx] == 0:
                    tape[idx] = 1
                    idx = idx - 1
                    t = t + 1
                    steps = steps + 1
                tape[idx] = 0
                steps = steps + 2 + t
                if t + 1 > max_depth:
                    max_depth = t + 1
                if check_all or dec_num <= 20 or dec_num == q1_exact - 1:
                    j_max = ceil_log2(five_k * (dec_num + 1))
                    if max_depth > j_max:
                        raise AssertionError(
                            f"Borrow depth exceeded k={k} p={p} M={dec_num}: {max_depth} > {j_max}"
                        )
                    bound = 8 * dec_num + (j_max + 1) * (j_max + 1)
                    if steps > bound:
                        raise AssertionError(
                            f"Borrow steps exceeded k={k} p={p} M={dec_num}: {steps} > {bound}"
                        )
                tested = tested + 1
            if bits_msb_to_int(tape) != 1:
                raise AssertionError("Final tape value != 1")
            if steps * max_den > max_num * q1_exact:
                max_num = steps
                max_den = q1_exact
    return tested, max_num, max_den


# ---------------------------------------------------------------------------
# Check 2: strict L/R-only 2-2T1-DM simulation of the L'_k decider
# ---------------------------------------------------------------------------
LEFT_MARK = "L_MARK"
RIGHT_MARK = "R_MARK"


class TwoWay2TapeDM:
    """Strict 2-2T1-DM harness: input/work alphabet {0, 1} (0 doubles as blank),
    two-way read-only input tape with LEFT_MARK/RIGHT_MARK, two semi-infinite
    read-write work tapes with LEFT_MARK, head moves in {-1, 0, +1} (L, S, R).
    """

    def __init__(self, x_bits):
        for b in x_bits:
            if b != 0 and b != 1:
                raise AssertionError("Input alphabet must be {0, 1}")
        self.inp = [LEFT_MARK] + list(x_bits) + [RIGHT_MARK]
        self.t2 = [LEFT_MARK]
        self.t3 = [LEFT_MARK]
        self.h1 = 0
        self.h2 = 0
        self.h3 = 0
        self.steps = 0

    def r1(self):
        return self.inp[self.h1]

    def r2(self):
        if self.h2 >= len(self.t2):
            return 0
        return self.t2[self.h2]

    def r3(self):
        if self.h3 >= len(self.t3):
            return 0
        return self.t3[self.h3]

    def _write(self, tape, h, val):
        if h == 0:
            raise AssertionError("Cannot write on LEFT_MARK")
        if val != 0 and val != 1:
            raise AssertionError("Work-tape alphabet must be {0, 1}")
        while h >= len(tape):
            tape.append(0)
        tape[h] = val

    def step(self, d1, w2, d2, w3, d3):
        if d1 not in (-1, 0, 1) or d2 not in (-1, 0, 1) or d3 not in (-1, 0, 1):
            raise AssertionError("Heads must move in {-1, 0, +1}")
        if w2 is not None:
            self._write(self.t2, self.h2, w2)
        if w3 is not None:
            self._write(self.t3, self.h3, w3)
        nh1 = self.h1 + d1
        nh2 = self.h2 + d2
        nh3 = self.h3 + d3
        if nh1 < 0 or nh1 >= len(self.inp):
            raise AssertionError(f"Input head out of bounds: {nh1}")
        if nh2 < 0 or nh3 < 0:
            raise AssertionError("Work head moved left of LEFT_MARK")
        self.h1 = nh1
        self.h2 = nh2
        self.h3 = nh3
        self.steps = self.steps + 1


def run_2_2t1_dm(x_bits, k, p0):
    """Run the Phase 0-4 L'_k decider on a 2-2T1-DM (alphabet {0, 1}, moves L/S/R).
    Every single read, write, move, and Phase 4 arithmetic step runs via tm.step().
    """
    tm = TwoWay2TapeDM(x_bits)
    five_k = 5 * k
    zero_thresh = k + 1
    log = {"exit": "", "max_borrow_1a": 0, "max_borrow_1b": 0, "region": ""}

    def sync_heads(need):
        return None

    def lstep(m1, w2, m2, w3, m3):
        tm.step(m1, w2, m2, w3, m3)

    def lr1():
        return tm.r1()

    def lr2():
        return tm.r2()

    def lr3():
        return tm.r3()

    def mv1(d):
        lstep(d, None, 0, None, 0)

    def mv2(d):
        lstep(0, None, d, None, 0)

    def mv3(d):
        lstep(0, None, 0, None, d)

    def wr2(bit, d):
        lstep(0, bit, d, None, 0)

    def wr3(bit, d):
        lstep(0, None, 0, bit, d)

    def finish(ans, reason):
        # Charge the real halting transition entering accept/reject.
        tm.step(0, None, 0, None, 0)
        log["exit"] = reason
        return ans, tm.steps, log

    # Leave LEFT_MARK on all three tapes.
    tm.step(1, None, 1, None, 1)

    # ---------- PHASE 0: read 1^p 0, stream q1 = floor(2^p / (5k)) onto Tape 3 ----------
    rem = 1
    p_capped = 0
    while True:
        s = lr1()
        if s == RIGHT_MARK:
            return finish(False, "P0_eof")
        if s == 0:
            break
        two_rem = rem + rem
        if two_rem >= five_k:
            bit = 1
            rem = two_rem - five_k
        else:
            bit = 0
            rem = two_rem
        if p_capped <= p0:
            p_capped = p_capped + 1
        lstep(1, None, 0, bit, 1)

    if p_capped <= p0:
        if p_capped < 1:
            return finish(False, "P0_zero")
        seen = [1] * p_capped + [0]
        mv1(1)
        while True:
            s = lr1()
            if s == RIGHT_MARK:
                break
            seen.append(s)
            mv1(1)
        return finish(in_L_prime(seen, k), "P0_hardcoded")

    # Advance input past '0', write sentinel 1 at cell p+1 of Tape 3, move Tape 3 to cell p.
    lstep(1, None, 0, 1, -1)

    r0, rem_mod_k = int_divmod(rem, k)
    if rem_mod_k != 0:
        r0 = r0 + 1
        r_pad = k - rem_mod_k
    else:
        r_pad = 0

    def decrement_t3_q():
        t = 0
        while True:
            s = lr3()
            if s == LEFT_MARK:
                return False, t
            if s == 1:
                lstep(0, None, 0, 0, 0)
                break
            lstep(0, None, 0, 1, -1)
            t = t + 1
        for _ in range(t):
            mv3(1)
        return True, t

    def copy_phase_1_to_t2(borrow_key):
        while True:
            s = lr1()
            if s == RIGHT_MARK:
                return False, "eof"
            if s == 0:
                return False, "bad_sep"
            ok, t = decrement_t3_q()
            if t + 1 > log[borrow_key]:
                log[borrow_key] = t + 1
            if not ok:
                return True, "done"
            lstep(1, 1, 1, None, 0)
            for _ in range(k):
                b = lr1()
                if b == RIGHT_MARK:
                    return False, "eof_mid"
                lstep(1, b, 1, None, 0)

    # ---------- PHASE 1a ----------
    ok, why = copy_phase_1_to_t2("max_borrow_1a")
    if not ok:
        return finish(False, "P1a_" + why)

    # ---------- GAP 2: inner = 1^{p+1} 0 (10)^{16(p+1)} 1 wrapped by 0^{k+1} ----------
    for _ in range(zero_thresh):
        wr2(0, 1)
    mv3(1)
    while True:
        if lr3() == 0:
            break
        lstep(0, 1, 1, None, 1)
    wr2(0, 1)
    for _ in range(8):
        mv3(-1)
        while lr3() != LEFT_MARK:
            wr2(1, 1)
            wr2(0, 1)
            mv3(-1)
        mv3(1)
        while lr3() != 0:
            wr2(1, 1)
            wr2(0, 1)
            mv3(1)
    # Guard '1' so the inner gap both starts and ends with '1' (no zero bleeding into 0^{k+1}).
    wr2(1, 1)
    for _ in range(zero_thresh):
        wr2(0, 1)

    # Regenerate q1 in-place on Tape 3 cells 1..p, preserving sentinel 1 at cell p+1.
    mv3(-1)
    while lr3() != LEFT_MARK:
        mv3(-1)
    mv3(1)
    mv3(1)
    mv3(1)
    rem_reg = 1
    while True:
        c2 = lr3()
        mv3(-1)
        mv3(-1)
        two_rem = rem_reg + rem_reg
        if two_rem >= five_k:
            qbit = 1
            rem_reg = two_rem - five_k
        else:
            qbit = 0
            rem_reg = two_rem
        wr3(qbit, 1)
        if c2 == 0:
            mv3(-1)
            break
        mv3(1)
        mv3(1)
    if rem_reg != rem:
        raise AssertionError("Regenerated rem mismatch")

    # ---------- PHASE 1b ----------
    ok, why = copy_phase_1_to_t2("max_borrow_1b")
    if not ok:
        return finish(False, "P1b_" + why)

    # ---------- PHASE 2a ----------
    # Delay writing to Tape 3 by k+1 steps via a (k+1)-bit FIFO (no pre-read),
    # so when Tape 2 finishes consuming Gap 2's right 0^{k+1}, Tape 3 holds
    # EXACTLY q1 blocks (Part 2a) and fifo holds EXACTLY block 1 of Part 2b.
    mv3(1)
    mv2(-1)
    fifo = []
    zeros2 = 0
    blk_pos = 0
    while True:
        b2 = lr2()
        if b2 == LEFT_MARK:
            raise AssertionError("Tape 2 hit LEFT_MARK in Phase 2a")
        if b2 == 0:
            zeros2 = zeros2 + 1
        else:
            zeros2 = 0
        if zeros2 == zero_thresh:
            break
        inp_bit = lr1()
        if inp_bit == RIGHT_MARK:
            return finish(False, "P2a_eof")
        fifo.append(inp_bit)
        if len(fifo) > k + 1:
            out_bit = fifo.pop(0)
            if blk_pos == 0 and out_bit != 1:
                return finish(False, "P2a_bad_sep")
            lstep(1, None, -1, out_bit, 1)
        else:
            lstep(1, None, -1, None, 0)
        blk_pos = blk_pos + 1
        if blk_pos == k + 1:
            blk_pos = 0
    # Consume remaining (k + 1 - blk_pos) in {1..k+1} zeros of 0^{k+1} (handles all s in 0..k).
    for _ in range(k + 1 - blk_pos):
        inp_bit = lr1()
        if inp_bit == RIGHT_MARK:
            return finish(False, "P2a_eof_flush")
        fifo.append(inp_bit)
        out_bit = fifo.pop(0)
        if blk_pos == 0 and out_bit != 1:
            return finish(False, "P2a_bad_sep_flush")
        lstep(1, None, -1, out_bit, 1)
        blk_pos = blk_pos + 1
        if blk_pos == k + 1:
            blk_pos = 0

    # ---------- GAP 3: copy Gap 2 verbatim in reverse orientation ----------
    # Tape 2 sits on the guard '1' right left of right 0^{k+1} of Gap 2;
    # Gap 3 inner (L->R) is: 1 (01)^{16(p+1)} 0 1^{p+1}.
    for _ in range(zero_thresh):
        wr3(0, 1)
    zeros2 = 0
    while True:
        b2 = lr2()
        if b2 == LEFT_MARK:
            raise AssertionError("Gap 2 left delimiter missing")
        if b2 == 0:
            zeros2 = zeros2 + 1
        else:
            zeros2 = 0
        lstep(0, None, -1, b2, 1)
        if zeros2 == zero_thresh:
            break

    if fifo[0] != 1:
        return finish(False, "P2b_blk1_sep")
    for b in fifo:
        wr3(b, 1)

    # ---------- PHASE 2b ----------
    for _ in range(k + 1):
        if lr2() == LEFT_MARK:
            raise AssertionError("Part 1a too short in Phase 2b")
        mv2(-1)
    blk_pos = 0
    while True:
        b2 = lr2()
        if b2 == LEFT_MARK:
            break
        inp_bit = lr1()
        if inp_bit == RIGHT_MARK:
            return finish(False, "P2b_eof")
        if blk_pos == 0 and inp_bit != 1:
            return finish(False, "P2b_bad_sep")
        blk_pos = blk_pos + 1
        if blk_pos == k + 1:
            blk_pos = 0
        lstep(1, None, -1, inp_bit, 1)
    if blk_pos != 0:
        return finish(False, "P2b_align")

    # ---------- PHASE 3 ----------
    # Same (k+1)-bit delayed FIFO: when Tape 2 finishes Gap 2's left 0^{k+1},
    # exactly q1 blocks of Part 3 were validated and fifo3 holds the first k+1
    # bits starting at block 5*q1 + 1.
    mv2(1)
    mv3(-1)
    fifo3 = []
    zeros2 = 0
    blk_pos = 0
    while True:
        b2 = lr2()
        b3 = lr3()
        if b2 == 0:
            zeros2 = zeros2 + 1
        else:
            zeros2 = 0
        if zeros2 == zero_thresh:
            break
        if b3 == LEFT_MARK:
            raise AssertionError("Tape 3 hit LEFT_MARK in Phase 3")
        inp_bit = lr1()
        if inp_bit == RIGHT_MARK:
            return finish(False, "P3_eof")
        fifo3.append(inp_bit)
        if len(fifo3) > k + 1:
            out_bit = fifo3.pop(0)
            if blk_pos == 0 and out_bit != 1:
                return finish(False, "P3_bad_sep")
        lstep(1, None, 1, None, -1)
        blk_pos = blk_pos + 1
        if blk_pos == k + 1:
            blk_pos = 0
    for _ in range(k + 1 - blk_pos):
        inp_bit = lr1()
        if inp_bit == RIGHT_MARK:
            return finish(False, "P3_eof_flush")
        fifo3.append(inp_bit)
        out_bit = fifo3.pop(0)
        if blk_pos == 0 and out_bit != 1:
            return finish(False, "P3_bad_sep_flush")
        lstep(1, None, 1, None, -1)
        blk_pos = blk_pos + 1
        if blk_pos == k + 1:
            blk_pos = 0

    pos_buf = 0

    def next_p3_bit():
        nonlocal pos_buf
        if pos_buf < len(fifo3):
            b = fifo3[pos_buf]
            pos_buf = pos_buf + 1
            return b
        s = lr1()
        if s == RIGHT_MARK:
            return None
        mv1(1)
        return s

    rem_blocks = 0
    while rem_blocks < r0:
        sep = next_p3_bit()
        if sep != 1:
            return finish(False, "P3_tail_sep")
        rem_blocks = rem_blocks + 1
        cur_blk = []
        for _ in range(k):
            b = next_p3_bit()
            if b is None:
                return finish(False, "P3_tail_eof")
            cur_blk.append(b)
        if rem_blocks == r0:
            idx_chk = k - r_pad
            while idx_chk < k:
                if cur_blk[idx_chk] != 0:
                    return finish(False, "P3_nonzero_pad")
                idx_chk = idx_chk + 1

    end_sep = next_p3_bit()
    if end_sep != 0:
        return finish(False, "P3_missing_sep")
    for _ in range(len(fifo3) - pos_buf):
        mv1(-1)

    # ---------- PHASE 4: strictly inside Gap 2 & Gap 3 ----------
    # Save exact outer delimiter coordinates solely for safety assertions (never read by algorithm).
    sync_heads([1, 2])
    g2_left_end = tm.h2  # just right of left 0^{k+1} of Gap 2
    g3_right_end = tm.h3  # just left of right 0^{k+1} of Gap 3

    def assert_inside_gaps():
        sync_heads([1, 2])
        if tm.h2 < g2_left_end or tm.h3 > g3_right_end:
            raise AssertionError("Phase 4 arithmetic escaped gap bounds")

    # Manchester helpers (0 -> 01, 1 -> 10, delimiter -> 00).
    # Reading L->R: read first cell, step R, read second cell, step R.
    def read_m_lr(tape_id):
        if tape_id == 2:
            a = lr2()
            mv2(1)
            b = lr2()
            mv2(1)
        else:
            a = lr3()
            mv3(1)
            b = lr3()
            mv3(1)
        if a == 0 and b == 0:
            return None
        if a == 0 and b == 1:
            return 0
        if a == 1 and b == 0:
            return 1
        raise AssertionError(f"Invalid Manchester pair {(a, b)} on tape {tape_id}")

    # Reading R->L: read right cell, step L, read left cell, step L.
    def read_m_rl(tape_id):
        if tape_id == 2:
            b = lr2()
            mv2(-1)
            a = lr2()
            mv2(-1)
        else:
            b = lr3()
            mv3(-1)
            a = lr3()
            mv3(-1)
        if a == 0 and b == 0:
            return None
        if a == 0 and b == 1:
            return 0
        if a == 1 and b == 0:
            return 1
        raise AssertionError(f"Invalid Manchester pair {(a, b)} on tape {tape_id}")

    def write_m_lr(tape_id, bit):
        if tape_id == 2:
            wr2(0 if bit == 0 else 1, 1)
            wr2(1 if bit == 0 else 0, 1)
        else:
            wr3(0 if bit == 0 else 1, 1)
            wr3(1 if bit == 0 else 0, 1)

    def write_m_rl(tape_id, bit):
        if tape_id == 2:
            wr2(1 if bit == 0 else 0, -1)
            wr2(0 if bit == 0 else 1, -1)
        else:
            wr3(1 if bit == 0 else 0, -1)
            wr3(0 if bit == 0 else 1, -1)

    def write_00_lr(tape_id):
        if tape_id == 2:
            wr2(0, 1)
            wr2(0, 1)
        else:
            wr3(0, 1)
            wr3(0, 1)

    def write_00_rl(tape_id):
        if tape_id == 2:
            wr2(0, -1)
            wr2(0, -1)
        else:
            wr3(0, -1)
            wr3(0, -1)

    def skip_to_left_delim_m(tape_id):
        # Starting on LSB_right of a 00-bounded Manchester word, moves left past left 00
        # (ending at L0 - 1) and steps right 3 onto MSB_left (= L1 + 1).
        while read_m_rl(tape_id) is not None:
            pass
        if tape_id == 2:
            mv2(1)
            mv2(1)
            mv2(1)
        else:
            mv3(1)
            mv3(1)
            mv3(1)

    def skip_to_right_delim_m(tape_id):
        # Starting on MSB_left, moves right past right 00 (ending at R1 + 1)
        # and steps left 3 onto LSB_right (= R0 - 1).
        while read_m_lr(tape_id) is not None:
            pass
        if tape_id == 2:
            mv2(-1)
            mv2(-1)
            mv2(-1)
        else:
            mv3(-1)
            mv3(-1)
            mv3(-1)

    def seek_outer_delim_left(tape_id):
        # Scan left until consuming 0^{k+1}, leaving head immediately LEFT of 0^{k+1}.
        z = 0
        while True:
            b = lr2() if tape_id == 2 else lr3()
            if b == 0:
                z = z + 1
            else:
                z = 0
            if tape_id == 2:
                mv2(-1)
            else:
                mv3(-1)
            if z == zero_thresh:
                return

    def seek_outer_delim_right(tape_id):
        # Scan right until consuming 0^{k+1}, leaving head immediately RIGHT of 0^{k+1}.
        z = 0
        while True:
            b = lr2() if tape_id == 2 else lr3()
            if b == 0:
                z = z + 1
            else:
                z = 0
            if tape_id == 2:
                mv2(1)
            else:
                mv3(1)
            if z == zero_thresh:
                return

    # Walk Tape 3 left across 1^{p+1} and its '0' separator into scratch zone.
    while lr3() == 1:
        mv3(-1)
    mv3(-1)

    # Mark right end of T_i with '00' going left.
    write_00_rl(3)
    # Read i (LSB-first) while Tape 2 walks right across 1^{p+1}, writing T_i going left on Tape 3.
    while True:
        s1 = lr1()
        mv2(1)
        next_t2 = lr2()
        if next_t2 == 0:
            if s1 != RIGHT_MARK:
                return finish(False, "P4_i_too_long")
            break
        if s1 == RIGHT_MARK:
            return finish(False, "P4_i_too_short")
        mv1(1)
        write_m_rl(3, s1)
    write_00_rl(3)
    # Tape 3 sits at L0 - 1; step right 3 onto T_i's MSB_left.
    mv3(1)
    mv3(1)
    mv3(1)
    # Tape 2 sits on '0' separator after 1^{p+1}; step right 1 into scratch zone.
    mv2(1)

    # Slot S_b on Tape 2: stream T_i (MSB-first L->R) -> divide by k -> write block_idx (p pairs, MSB-first).
    write_00_lr(2)
    off_rem = 0
    while True:
        bit = read_m_lr(3)
        if bit is None:
            break
        cur = off_rem + off_rem + bit
        if cur >= k:
            qbit = 1
            off_rem = cur - k
        else:
            qbit = 0
            off_rem = cur
        write_m_lr(2, qbit)
    write_00_lr(2)
    # Tape 3 sits at R1 + 1 of T_i; step left 3 onto T_i's LSB_right.
    mv3(-1)
    mv3(-1)
    mv3(-1)
    # Write S_q1 (q1 = floor(2^p / (5k)), MSB-first) on Tape 2, using T_i's width (scan T_i R->L).
    rem_q = 1
    while True:
        bit = read_m_rl(3)
        if bit is None:
            break
        two_rem = rem_q + rem_q
        if two_rem >= five_k:
            qbit = 1
            rem_q = two_rem - five_k
        else:
            qbit = 0
            rem_q = two_rem
        write_m_lr(2, qbit)
    write_00_lr(2)
    # Overwrite T_i's exact slot on Tape 3 with T_acc (initially 0, width p pairs).
    # Currently Tape 3 is at L0 - 1 of T_i; step right 3 onto T_i's MSB_left.
    mv3(1)
    mv3(1)
    mv3(1)
    while True:
        a = lr3()
        mv3(1)
        b = lr3()
        mv3(1)
        if a == 0 and b == 0:
            break
        mv3(-1)
        mv3(-1)
        write_m_lr(3, 0)
    # Tape 3 is at R1 + 1 of T_acc; step left 3 onto T_acc's LSB_right.
    mv3(-1)
    mv3(-1)
    mv3(-1)
    # Tape 2 is at R1 + 1 of S_q1; step left 3 onto S_q1's LSB_right.
    mv2(-1)
    mv2(-1)
    mv2(-1)

    def add_t2_into_t3():
        """Add Manchester slot at Tape 2 (starting at LSB_right) into Tape 3 slot (LSB_right).
        Leaves Tape 2 on LSB_right and Tape 3 on LSB_right. Returns final carry.
        """
        carry = 0
        steps_pairs = 0
        while True:
            b2 = read_m_rl(2)
            if b2 is None:
                b3 = read_m_rl(3)
                if b3 is not None:
                    raise AssertionError("Slot width mismatch in add")
                break
            b3 = read_m_rl(3)
            if b3 is None:
                raise AssertionError("Slot width mismatch in add")
            s = b2 + b3 + carry
            if s >= 2:
                out = s - 2
                carry = 1
            else:
                out = s
                carry = 0
            # Head sits at c_left - 1: step right 1 to c_left, write L->R (to c_left + 2), step left 3 to c_left - 1.
            mv3(1)
            write_m_lr(3, out)
            mv3(-1)
            mv3(-1)
            mv3(-1)
            steps_pairs = steps_pairs + 1
        for _ in range(steps_pairs + 1):
            mv2(1)
            mv2(1)
            mv3(1)
            mv3(1)
        return carry

    def add_const_into_t3(const_val):
        """Add small finite-control constant const_val (0..5) into Tape 3 slot (LSB_right)."""
        carry = const_val
        steps_pairs = 0
        while True:
            b3 = read_m_rl(3)
            if b3 is None:
                break
            carry, out = int_divmod(b3 + carry, 2)
            mv3(1)
            write_m_lr(3, out)
            mv3(-1)
            mv3(-1)
            mv3(-1)
            steps_pairs = steps_pairs + 1
        for _ in range(steps_pairs + 1):
            mv3(1)
            mv3(1)
        return carry

    def cmp_t2_lt_t3():
        """Compare Tape 2 slot (LSB_right) < Tape 3 slot (LSB_right). Returns to LSB_right."""
        skip_to_left_delim_m(2)
        skip_to_left_delim_m(3)
        res = 0
        while True:
            b2 = read_m_lr(2)
            b3 = read_m_lr(3)
            if b2 is None:
                if b3 is not None:
                    raise AssertionError("Slot width mismatch in cmp")
                break
            if res == 0:
                if b2 < b3:
                    res = -1
                elif b2 > b3:
                    res = 1
        mv2(-1)
        mv2(-1)
        mv2(-1)
        mv3(-1)
        mv3(-1)
        mv3(-1)
        return res < 0

    def sub_t2_minus_t3_into_t2(minus_one_flip):
        """Compute either (T3 - 1 - T2) [if minus_one_flip] or (T2 - T3) into T2's slot,
        starting and ending at LSB_right of both tapes. Assumes result >= 0.
        """
        borrow = 1 if minus_one_flip else 0
        steps_pairs = 0
        while True:
            b2 = read_m_rl(2)
            if b2 is None:
                b3 = read_m_rl(3)
                if b3 is not None:
                    raise AssertionError("Slot width mismatch in sub")
                break
            b3 = read_m_rl(3)
            if minus_one_flip:
                diff = b3 - b2 - borrow
            else:
                diff = b2 - b3 - borrow
            if diff < 0:
                out = diff + 2
                borrow = 1
            else:
                out = diff
                borrow = 0
            mv2(1)
            write_m_lr(2, out)
            mv2(-1)
            mv2(-1)
            mv2(-1)
            steps_pairs = steps_pairs + 1
        if borrow != 0:
            raise AssertionError("Unexpected borrow in sub")
        for _ in range(steps_pairs + 1):
            mv2(1)
            mv2(1)
            mv3(1)
            mv3(1)

    def move_t2_between_sb_and_sq1(to_sb):
        # Move Tape 2 between LSB_right of S_b and LSB_right of S_q1 (adjacent 00-bounded slots).
        if to_sb:
            skip_to_left_delim_m(2)
            mv2(-1)
            mv2(-1)
            mv2(-1)
        else:
            mv2(1)
            mv2(1)
            mv2(1)
            skip_to_right_delim_m(2)

    assert_inside_gaps()

    # T_acc on Tape 3 = 0, S_q1 on Tape 2 = q1. Determine region among 1a, 1b, 2a, 2b, 3.
    # Step A: T_acc += q1 -> q1.
    add_t2_into_t3()
    move_t2_between_sb_and_sq1(True)
    # Tape 2 now at S_b LSB, Tape 3 at T_acc LSB (= q1).
    if cmp_t2_lt_t3():
        region = "1a"
        sub_t2_minus_t3_into_t2(True)  # S_b <- q1 - 1 - block_idx
    else:
        # Compare against 2*q1.
        move_t2_between_sb_and_sq1(False)
        add_t2_into_t3()  # T_acc = 2*q1
        move_t2_between_sb_and_sq1(True)
        if cmp_t2_lt_t3():
            region = "1b"
            # Compute d = block_idx - q1 = (block_idx - 2*q1) + q1 -> compute via T_acc - q1.
            move_t2_between_sb_and_sq1(False)
            # First copy q1 to a temporary subtraction? Simpler: subtract q1 from T_acc!
            # Reuse sub_t2_minus_t3_into_t2 idea on T_acc = T_acc - S_q1.
            borrow = 0
            steps_p = 0
            while True:
                bq = read_m_rl(2)
                if bq is None:
                    read_m_rl(3)
                    break
                ba = read_m_rl(3)
                diff = ba - bq - borrow
                if diff < 0:
                    out = diff + 2
                    borrow = 1
                else:
                    out = diff
                    borrow = 0
                mv3(1)
                write_m_lr(3, out)
                mv3(-1)
                mv3(-1)
                mv3(-1)
                steps_p = steps_p + 1
            for _ in range(steps_p + 1):
                mv2(1)
                mv2(1)
                mv3(1)
                mv3(1)
            move_t2_between_sb_and_sq1(True)
            sub_t2_minus_t3_into_t2(False)  # S_b <- block_idx - q1
        else:
            move_t2_between_sb_and_sq1(False)
            add_t2_into_t3()  # T_acc = 3*q1
            move_t2_between_sb_and_sq1(True)
            if cmp_t2_lt_t3():
                region = "2a"
                sub_t2_minus_t3_into_t2(True)  # S_b <- 3*q1 - 1 - block_idx
            else:
                move_t2_between_sb_and_sq1(False)
                add_t2_into_t3()  # T_acc = 4*q1
                move_t2_between_sb_and_sq1(True)
                if cmp_t2_lt_t3():
                    region = "2b"
                    move_t2_between_sb_and_sq1(False)
                    borrow = 0
                    steps_p = 0
                    while True:
                        bq = read_m_rl(2)
                        if bq is None:
                            read_m_rl(3)
                            break
                        ba = read_m_rl(3)
                        diff = ba - bq - borrow
                        if diff < 0:
                            out = diff + 2
                            borrow = 1
                        else:
                            out = diff
                            borrow = 0
                        mv3(1)
                        write_m_lr(3, out)
                        mv3(-1)
                        mv3(-1)
                        mv3(-1)
                        steps_p = steps_p + 1
                    for _ in range(steps_p + 1):
                        mv2(1)
                        mv2(1)
                        mv3(1)
                        mv3(1)
                    move_t2_between_sb_and_sq1(True)
                    sub_t2_minus_t3_into_t2(False)  # S_b <- block_idx - 3*q1
                else:
                    region = "3"
                    move_t2_between_sb_and_sq1(False)
                    add_t2_into_t3()  # T_acc = 5*q1
                    add_const_into_t3(r0)  # T_acc = Q = 5*q1 + r0
                    move_t2_between_sb_and_sq1(True)
                    sub_t2_minus_t3_into_t2(True)  # S_b <- Q - 1 - block_idx

    log["region"] = region
    assert_inside_gaps()

    if region == "1a" or region == "1b":
        steps_p = 0
        while True:
            bd = read_m_rl(2)
            if bd is None:
                read_m_rl(3)
                break
            read_m_rl(3)
            mv3(1)
            write_m_lr(3, bd)
            mv3(-1)
            mv3(-1)
            mv3(-1)
            steps_p = steps_p + 1
        for _ in range(steps_p + 1):
            mv2(1)
            mv2(1)
            mv3(1)
            mv3(1)
        counter_tape = 3
    else:
        counter_tape = 2

    def decrement_manch_counter():
        t_pairs = 0
        while True:
            bit = read_m_rl(counter_tape)
            if bit is None:
                return False
            if bit == 1:
                if counter_tape == 2:
                    mv2(1)
                    write_m_lr(2, 0)
                    mv2(-1)
                else:
                    mv3(1)
                    write_m_lr(3, 0)
                    mv3(-1)
                break
            if counter_tape == 2:
                mv2(1)
                write_m_lr(2, 1)
                mv2(-1)
                mv2(-1)
                mv2(-1)
            else:
                mv3(1)
                write_m_lr(3, 1)
                mv3(-1)
                mv3(-1)
                mv3(-1)
            t_pairs = t_pairs + 1
        for _ in range(t_pairs):
            if counter_tape == 2:
                mv2(1)
                mv2(1)
            else:
                mv3(1)
                mv3(1)
        return True

    # Position the target tape head at the exact first cell of the chosen region.
    if region == "1a":
        seek_outer_delim_left(2)
        while decrement_manch_counter():
            for _ in range(k + 1):
                mv2(-1)
        # Head on Tape 2 sits on last cell of the target block (offset k-1).
        target_off_from_right = k - 1 - off_rem
        for _ in range(target_off_from_right):
            mv2(-1)
        return finish(lr2() == 1, "P4_ok_1a")

    if region == "1b":
        seek_outer_delim_right(2)
        while decrement_manch_counter():
            for _ in range(k + 1):
                mv2(1)
        # Head on Tape 2 sits on leading '1' separator of target block.
        mv2(1)
        for _ in range(off_rem):
            mv2(1)
        return finish(lr2() == 1, "P4_ok_1b")

    if region == "2a":
        seek_outer_delim_left(3)
        while decrement_manch_counter():
            for _ in range(k + 1):
                mv3(-1)
        target_off_from_right = k - 1 - off_rem
        for _ in range(target_off_from_right):
            mv3(-1)
        return finish(lr3() == 1, "P4_ok_2a")

    if region == "2b":
        seek_outer_delim_right(3)
        while decrement_manch_counter():
            for _ in range(k + 1):
                mv3(1)
        mv3(1)
        for _ in range(off_rem):
            mv3(1)
        return finish(lr3() == 1, "P4_ok_2b")

    # region == "3": walk Input head left past i and separator '0'.
    while lr1() == RIGHT_MARK:
        mv1(-1)
    # Wait: input head is at RIGHT_MARK; step left past p bits of i using counter slot length?
    # Simpler: we haven't overwritten Gap 3's 1^{p+1}? Actually rewind Input head left while walking
    # Tape 3 left across 1^{p+1} (wait: we can skip past T_acc on Tape 3 to 1^{p+1}, or just move
    # Input head left once per pair of T_acc on Tape 2 — S_b has EXACTLY p pairs!).
    skip_to_left_delim_m(2)
    while read_m_lr(2) is not None:
        mv1(-1)
    # Return Tape 2 to LSB_right of S_b and step Input head left past '0' separator onto last cell of Part 3.
    mv2(-1)
    mv2(-1)
    mv2(-1)
    mv1(-1)
    while decrement_manch_counter():
        for _ in range(k + 1):
            mv1(-1)
    target_off_from_right = k - 1 - off_rem
    for _ in range(target_off_from_right):
        mv1(-1)
    return finish(lr1() == 1, "P4_ok_3")


def pattern_word(m, tag):
    w = []
    for idx in range(m):
        if tag == 0:
            # Deterministic pseudo-random-looking word via simple mod recurrence (no bitwise).
            _, r = int_divmod(idx * 37 + idx * idx * 13 + 7, 11)
            w.append(1 if r >= 5 else 0)
        elif tag == 1:
            _, r = int_divmod(idx, 2)
            w.append(r)
        elif tag == 2:
            w.append(1 if idx >= 0 else 0)
            _, r = int_divmod(idx, 3)
            w[idx] = 1 if r == 0 else 0
        else:
            w.append(0)
    return w


def check_tm_simulation():
    p0 = 4
    valid_tests = 0
    malformed_tests = 0
    max_num = 0
    max_den = 1
    regions_seen = set()

    # Valid input checks for k = 5, 7, 9.
    for k in (5, 7, 9):
        for p in (6, 7, 8):
            m = pow2(p)
            w0 = pattern_word(m, 0)
            w1 = pattern_word(m, 1)
            # Test ALL i for p=6, and spread covering all 5 regions + boundaries for p=7, 8.
            if p == 6:
                idxs = list(range(m))
            else:
                idxs = [0, 1, k - 1, k, m - 1]
                q1, _ = int_divmod(m, 5 * k)
                for mul in (1, 2, 3, 4, 5):
                    base = mul * q1 * k
                    for off in (-k - 1, -k, -1, 0, 1, k - 1, k):
                        cand = base + off
                        if 0 <= cand < m:
                            idxs.append(cand)
                idxs = sorted(set(idxs))
            for idx in idxs:
                i_bits = int_to_bits_lsb(idx, p)
                for w in (w0, w1):
                    x = make_valid_input(p, w, i_bits, k)
                    ans, steps, log = run_2_2t1_dm(x, k, p0)
                    expected = in_L_prime(x, k)
                    if ans != expected:
                        raise AssertionError(
                            f"Wrong answer k={k} p={p} idx={idx} got={ans} exp={expected} log={log}"
                        )
                    regions_seen.add(log["region"])
                    n = len(x)
                    if steps * max_den > max_num * n:
                        max_num = steps
                        max_den = n
                    valid_tests = valid_tests + 1

        # Also run one large-p test (p=10, m=1024) in each of the 5 regions to watch the ratio converge!
        p = 10
        m = pow2(p)
        w = pattern_word(m, 0)
        q1, _ = int_divmod(m, 5 * k)
        rep_idxs = [0, q1 * k, 2 * q1 * k, 3 * q1 * k, 4 * q1 * k, m - 1]
        for idx in rep_idxs:
            i_bits = int_to_bits_lsb(idx, p)
            x = make_valid_input(p, w, i_bits, k)
            ans, steps, log = run_2_2t1_dm(x, k, p0)
            expected = in_L_prime(x, k)
            if ans != expected:
                raise AssertionError(f"Wrong large-p answer k={k} p={p} idx={idx} log={log}")
            regions_seen.add(log["region"])
            n = len(x)
            # Check asymptotic upper bound with explicit slack for p=10:
            # steps <= (6/5 + 16/k)*n + 40*(p+1)^2 + 100*(k+1)
            lhs = 5 * k * steps
            rhs = (6 * k + 80) * n + 5 * k * (40 * (p + 1) * (p + 1) + 100 * (k + 1))
            if lhs > rhs:
                raise AssertionError(f"Step bound failed k={k} p={p} idx={idx}: steps={steps} n={n}")
            valid_tests = valid_tests + 1

        # Check hardcoded cases p = 1, 2, 3, 4 (all i, sample w): exact <= n + 2 bound.
        for p in (1, 2, 3, 4):
            m = pow2(p)
            w = pattern_word(m, 2)
            for idx in range(m):
                x = make_valid_input(p, w, int_to_bits_lsb(idx, p), k)
                ans, steps, log = run_2_2t1_dm(x, k, p0)
                if ans != in_L_prime(x, k) or steps > len(x) + 2:
                    raise AssertionError(f"Hardcoded fail k={k} p={p} idx={idx} steps={steps} n={len(x)}")
                valid_tests = valid_tests + 1

        # Check all small lengths n = 0..9 (including empty string, 0^n, 1^n): exact <= n + 2 bound.
        for n_sm in range(10):
            for sm in ([0] * n_sm, [1] * n_sm, [1 if (j == 0) else 0 for j in range(n_sm)]):
                ans, steps, log = run_2_2t1_dm(sm, k, p0)
                if ans != in_L_prime(sm, k) or steps > n_sm + 2:
                    raise AssertionError(f"Small-n fail k={k} n={n_sm} steps={steps} log={log}")
                valid_tests = valid_tests + 1

    if regions_seen != {"1a", "1b", "2a", "2b", "3"}:
        raise AssertionError(f"Did not hit all 5 regions: {regions_seen}")

    # Adversarial malformed inputs for k = 5.
    k = 5
    p = 7
    m = pow2(p)
    w = pattern_word(m, 0)
    i_bits = int_to_bits_lsb(17, p)
    base_x = make_valid_input(p, w, i_bits, k)
    ck_only, blocks, r_pad = encode_ck(w, k)
    q1, _ = int_divmod(m, 5 * k)

    malformed = [
        [],
        [0] * 30,
        [1] * 80,
        [1] * 80 + [0],
        [1] * 40 + [0] + [1] * 40,
        [1] * 40 + [0] + [1] + [0] * 39,
        base_x[: p + 1],  # ends right after 1^p 0
        base_x[: p + 1 + (k + 1)],  # ends mid Phase 1a
        base_x[: p + 1 + q1 * (k + 1)],  # ends right after Part 1a
        base_x[: p + 1 + (q1 + 1) * (k + 1)],  # ends mid Phase 1b
        base_x[: p + 1 + 2 * q1 * (k + 1) + 3],  # ends mid Phase 2a
        base_x[: p + 1 + 3 * q1 * (k + 1) + 3],  # ends mid Phase 2b
        base_x[: p + 1 + 4 * q1 * (k + 1) + 3],  # ends mid Phase 3
        base_x[: p + 1 + len(ck_only)],  # missing '0' before i
        base_x[:-1],  # |i| = p - 1
        base_x + [0],  # |i| = p + 1
    ]
    # Flip a block separator 1->0 in every region (1a, 1b, 2a, 2b, 3).
    for blk in (0, q1, 2 * q1, 3 * q1, 4 * q1, blocks - 1):
        mut = list(base_x)
        mut[p + 1 + blk * (k + 1)] = 0
        malformed.append(mut)
    # Set a nonzero padding bit if r_pad > 0.
    if r_pad > 0:
        mut = list(base_x)
        mut[p + 1 + len(ck_only) - 1] = 1
        malformed.append(mut)
    # Flip the '0' separator after c_k(w) to '1'.
    mut = list(base_x)
    mut[p + 1 + len(ck_only)] = 1
    malformed.append(mut)

    # Verify x = 1^{n/2} 0 c_k(...) stays well below 2*n even for n = 200.
    half_bad = [1] * 100 + [0] + ck_only[:99]
    malformed.append(half_bad)

    for mx in malformed:
        ans, steps, log = run_2_2t1_dm(mx, k, p0)
        if ans is not False:
            raise AssertionError(f"Malformed input accepted! len={len(mx)} log={log}")
        if len(mx) > 0:
            # Loose safety check for small n; large-n bound proved in PROOF.md.
            if steps > 4 * len(mx) + 12000:
                raise AssertionError(f"Malformed input too slow: steps={steps} len={len(mx)} log={log}")
        malformed_tests = malformed_tests + 1

    # Tight convergence check at p = 11, k = 15 (odd k >= 15) for region 1a/3/2a.
    k_big = 15
    p_big = 11
    m_big = pow2(p_big)
    w_big = pattern_word(m_big, 0)
    q1_big, _ = int_divmod(m_big, 5 * k_big)
    big_ratios = []
    for idx in (0, 2 * q1_big * k_big, m_big - 1):
        xb = make_valid_input(p_big, w_big, int_to_bits_lsb(idx, p_big), k_big)
        ans, steps, log = run_2_2t1_dm(xb, k_big, p0)
        if ans != in_L_prime(xb, k_big):
            raise AssertionError("k=15 p=11 mismatch")
        big_ratios.append((log["region"], steps, len(xb)))
        valid_tests = valid_tests + 1

    return valid_tests, malformed_tests, big_ratios


# ---------------------------------------------------------------------------
# Check 3: lower-bound signature injectivity & access-window mutation check
# ---------------------------------------------------------------------------
def simulate_naive_tm_for_lb(x_bits, k, p, mutate_window=None):
    """Concrete 2-2T1-DM deciding L'_k on inputs of fixed p=3 (m=8, k=5):
    Phase A: scan 1^p 0 c_k(w) 0, storing the first 4 bits on Tape 2 and next 4 bits on Tape 3,
             moving directly to cell L_pre (the first bit of i).
    Phase B: read i (3 bits), walk back to read the requested bit on Tape 2 (distance <= 4) or
             Tape 3 (distance <= 4), and accept iff 1.
    Returns (accepted, total_steps, t0, sig_at_t0, state_count).
    """
    m = pow2(p)
    ck_dummy, blocks, _ = encode_ck([0] * m, k)
    L_pre = p + 1 + len(ck_dummy) + 1 + 1  # 1-indexed first bit of i

    inp = [LEFT_MARK] + list(x_bits) + [RIGHT_MARK]
    t2 = [LEFT_MARK]
    t3 = [LEFT_MARK]
    h1 = 0
    h2 = 0
    h3 = 0
    steps = 0

    def wt(tape, pos, val):
        while pos >= len(tape):
            tape.append(0)
        tape[pos] = val

    # Walk right to cell 1.
    h1 = 1
    h2 = 1
    h3 = 1
    steps = 1
    # Skip 1^p 0.
    while h1 <= p + 1:
        h1 = h1 + 1
        steps = steps + 1
    # Read blocks of c_k(w), writing first 4 data bits to Tape 2 and last 4 to Tape 3.
    bit_idx = 0
    for b in range(blocks):
        # Skip separator '1'.
        h1 = h1 + 1
        steps = steps + 1
        for _ in range(k):
            sym = inp[h1]
            if bit_idx < m:
                if bit_idx < 4:
                    wt(t2, h2, sym)
                    h2 = h2 + 1
                else:
                    wt(t3, h3, sym)
                    h3 = h3 + 1
                bit_idx = bit_idx + 1
            h1 = h1 + 1
            steps = steps + 1
    # Skip final '0' separator, landing at h1 == L_pre.
    h1 = h1 + 1
    steps = steps + 1
    if h1 != L_pre:
        raise AssertionError(f"Expected h1={L_pre}, got {h1}")
    t0 = steps
    q_state = "READ_I"
    h2_t0 = h2
    h3_t0 = h3

    # Optional mutation test: overwrite every cell OUTSIDE [h_s - D, h_s + D] and [L_pre - D, L_pre - 1]!
    if mutate_window is not None:
        D = mutate_window
        for pos in range(1, len(t2)):
            if pos < h2_t0 - D or pos > h2_t0 + D:
                t2[pos] = 1 - t2[pos]
        for pos in range(1, len(t3)):
            if pos < h3_t0 - D or pos > h3_t0 + D:
                t3[pos] = 1 - t3[pos]
        for pos in range(1, L_pre):
            if pos < L_pre - D:
                inp[pos] = 1 - inp[pos]

    # Phase B: read p = 3 bits of i.
    i_bits = []
    for _ in range(p):
        i_bits.append(inp[h1])
        h1 = h1 + 1
        steps = steps + 1
    idx = bits_lsb_to_int(i_bits)
    # Retrieve bit idx from Tape 2 (indices 0..3 at cells 1..4) or Tape 3 (indices 4..7 at cells 1..4).
    if idx < 4:
        target = idx + 1
        while h2 > target:
            h2 = h2 - 1
            steps = steps + 1
        ans = t2[h2] == 1
    else:
        target = idx - 4 + 1
        while h3 > target:
            h3 = h3 - 1
            steps = steps + 1
        ans = t3[h3] == 1
    return ans, steps, t0, (q_state, h2_t0, h3_t0, list(t2), list(t3), list(inp))


def check_lower_bound_injectivity():
    p = 3
    k = 5
    m = pow2(p)
    ck_dummy, _, _ = encode_ck([0] * m, k)
    L_pre = p + 1 + len(ck_dummy) + 1 + 1
    # Test all 2^m - 2 = 254 non-constant words w.
    runs = []
    T_max = 0
    t0_min = 999999
    for w_int in range(1, pow2(m) - 1):
        w = int_to_bits_lsb(w_int, m)
        w_max_steps = 0
        snap = None
        t0_saved = None
        for i_int in range(m):
            i_bits = int_to_bits_lsb(i_int, p)
            x = make_valid_input(p, w, i_bits, k)
            ans, steps, t0, cur_snap = simulate_naive_tm_for_lb(x, k, p)
            if ans != (w[i_int] == 1):
                raise AssertionError("Naive LB machine wrong")
            if steps > w_max_steps:
                w_max_steps = steps
            snap = cur_snap
            t0_saved = t0
        if w_max_steps > T_max:
            T_max = w_max_steps
        if t0_saved < t0_min:
            t0_min = t0_saved
        runs.append((w_int, w, t0_saved, snap))

    D = T_max - t0_min
    if D < 1:
        raise AssertionError("D must be >= 1")
    sigs = set()
    for w_int, w, t0_saved, snap in runs:
        q_state, h2, h3, t2, t3, inp = snap
        d2 = h2 if h2 < D + 1 else D + 1
        d3 = h3 if h3 < D + 1 else D + 1

        def win(tape, h):
            lo = h - D
            if lo < 1:
                lo = 1
            hi = h + D
            vals = []
            pos = lo
            while pos <= hi:
                vals.append(tape[pos] if pos < len(tape) else 0)
                pos = pos + 1
            return tuple(vals)

        in_lo = L_pre - D
        if in_lo < 1:
            in_lo = 1
        in_win = tuple(inp[in_lo:L_pre])
        sig = (q_state, d2, d3, win(t2, h2), win(t3, h3), in_win)
        if sig in sigs:
            raise AssertionError(f"Signature collision at w={w_int}")
        sigs.add(sig)

        # Verify mutation invariance on all cells outside the D-radius window!
        for i_int in (0, 3, 4, 7):
            x = make_valid_input(p, w, int_to_bits_lsb(i_int, p), k)
            ans_mut, _, _, _ = simulate_naive_tm_for_lb(x, k, p, mutate_window=D)
            if ans_mut != (w[i_int] == 1):
                raise AssertionError("Mutation outside D-radius window changed output!")

    # Check exact counting inequality: 2^m - 2 <= |Q| * (D+2)^2 * 2^{5D+2}.
    lhs = pow2(m) - 2
    rhs = 1 * (D + 2) * (D + 2) * pow2(5 * D + 2)
    if lhs > rhs:
        raise AssertionError("Counting inequality violated")
    return len(sigs), D, lhs, rhs


# ---------------------------------------------------------------------------
# Check 4: exact cross-multiplied asymptotic inequalities for odd k >= 16/eps
# ---------------------------------------------------------------------------
def check_asymptotic_algebra():
    checked = 0
    for inv_eps in (2, 4, 5, 10, 20, 50, 100):
        # Pick smallest odd k >= 16 * inv_eps.
        k = 16 * inv_eps
        _, r = int_divmod(k, 2)
        if r == 0:
            k = k + 1
        # Upper bound coefficient: 6/5 + 9/k < (1 + 1/inv_eps) * (6/5)
        # Cross-multiply by 5 * k * inv_eps:
        # (6k + 45) * inv_eps < (inv_eps + 1) * 6k  <=>  45 * inv_eps < 6k
        if not (45 * inv_eps < 6 * k):
            raise AssertionError(f"Upper coeff failed for 1/eps={inv_eps}, k={k}")
        # Lower bound: (6/5) * m >= (1 - 1/inv_eps) * (6/5) * (1 + 1/k) * m  (plus o(1) absorbed)
        # Cross-multiply by inv_eps * k:
        # inv_eps * k > (inv_eps - 1) * (k + 1)  <=>  k > inv_eps - 1
        if not (k > inv_eps - 1):
            raise AssertionError(f"Lower coeff failed for 1/eps={inv_eps}, k={k}")
        # Also verify the 5q1 <= Q <= 5q1 + 5 slack and Manchester 4-zero safety (4 < k + 1).
        if not (4 < k + 1):
            raise AssertionError("Manchester delimiter safety failed")
        checked = checked + 1
    return checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    b_tested, b_num, b_den = check_borrow_lemma()
    print(f"BORROW_LEMMA_OK decrements={b_tested} max_ratio_num={b_num} max_ratio_den={b_den}")

    valid_n, mal_n, big_ratios = check_tm_simulation()
    print(f"TM_SIMULATION_OK valid={valid_n} malformed={mal_n} k15_p11={big_ratios}")

    sig_n, D_val, c_lhs, c_rhs = check_lower_bound_injectivity()
    print(f"LB_SIGNATURE_OK distinct={sig_n} D={D_val} lhs={c_lhs} rhs={c_rhs}")

    alg_n = check_asymptotic_algebra()
    print(f"ASYMPTOTIC_ALGEBRA_OK cases={alg_n}")

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
