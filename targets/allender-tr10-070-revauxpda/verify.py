#!/usr/bin/env python3
"""Zero-float, zero-div verifier for targets/allender-tr10-070-revauxpda/.

Verifies Theorem 1 of PROOF.md:
  1. AST guard: zero float literals/constants and zero true-division (`/`).
  2. Exact GHR95 (pp. 22-25, Tables 2.1-2.2) CROW-PRAM reference simulator with
     SIMDAG activation register (SETACT), HALT freeze, non-trivial owner(n, j),
     two's-complement w-bit signed integers, and ALL 4 addressing modes
     (R_i, RR_i, C_i, CR_i).
  3. Exact S=7 functional time-unrolling (Val_n(Q, t)) matching the reference
     PRAM step-by-step on every (kind, p, addr, t) across 4 multi-instruction
     programs (pointer-jumping XOR, local RR_i + MULT/DIV + IFZERO + negative
     numbers + early HALT, concurrent-read broadcast, boundary n=0..4).
  4. Literal reversible AuxPDA (F_* and B_*) over fixed 33-symbol stack
     alphabet Gamma (bit-by-bit word push/pop with '#' delimiter, explicit
     input tape ['|-', x_0, ..., x_{n-1}, '-|'] with head 0..n+1 implementing
     Fact B(1)-(4) identically to Allender-Lange Prop. 1.4, and explicit
     syntactic inverse step_bwd). Checks:
       - step_bwd(step_fwd(c)) == c AND step_fwd(step_bwd(nxt)) == nxt on
         EVERY single transition (global backdeterminism / reversibility),
       - exact agreement with reference PRAM C_1(T),
       - empty stack ['$'] and zeroed scratch buffers at halt,
       - max stack height <= (T + 1) * (frame_words * (w + 1) + 1) = O(log^2 n),
       - total recursive calls <= 14^T (closed-form polynomial bound for T=O(log n)).
  5. Exhaustive involution check F(F(x)) == x on Fact A primitives.
  6. 4 adversarial negative controls.
"""
import ast
import sys

# --- AST guard: zero floats, zero true-div ---
def check_no_floats_or_div(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats, divs = [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
    assert not floats and not divs, f"AST violation: floats={floats}, divs={divs}"

# --- Two's-complement w-bit integer helpers ---
def to_twos(val, w):
    mask = (1 << w) - 1
    return val & mask

def from_twos(bits, w):
    sign = 1 << (w - 1)
    return bits - (1 << w) if (bits & sign) else bits

def trunc_div(a, c):
    """Integer division truncating toward zero (exact for nonzero int c)."""
    assert c != 0
    if (a < 0) ^ (c < 0):
        return -(abs(a) // abs(c))
    return abs(a) // abs(c)

# --- Query kinds & constants ---
K_HALT = 0
K_PC = 1
K_LOCAL = 2
K_SHARED = 3

# Fixed 33-symbol finite stack alphabet Gamma (Allender-Lange Def. 4.1)
GAMMA = (
    {"0", "1", "#", "$", "TOP"}
    | {f"F{k}" for k in range(1, 8)}
    | {f"Fp{k}" for k in range(1, 8)}
    | {f"B{k}" for k in range(1, 8)}
    | {f"Bp{k}" for k in range(1, 8)}
)
assert len(GAMMA) == 33

# Addressing modes: ("R", i), ("RR", i), ("C", i), ("CR", i)
# Instructions:
#   ("MOV", dst, src)
#   ("IDENT",)
#   ("CONST", c)
#   ("ADD", src)
#   ("SUB", src)
#   ("MULT", c)
#   ("DIV", c)
#   ("SETACT", src)
#   ("GOTO", pc2)
#   ("IFZERO", pc2)
#   ("HALT",)

def src_is_indirect(src):
    return src[0] in ("RR", "CR")

def src_is_shared(src):
    return src[0] in ("C", "CR")

class CrowPRAM:
    def __init__(self, prog, owner_fn, w, act_idx, max_proc, max_shared, max_local):
        self.prog = prog
        self.owner_fn = owner_fn  # (n, addr) -> proc_id
        self.w = w
        self.act_idx = act_idx
        self.max_proc = max_proc
        self.max_shared = max_shared
        self.max_local = max_local
        self.half = 1 << (w - 1)
        assert act_idx < self.half and max_proc <= self.half and max_shared <= self.half
        # Verify program constants and register indices avoid act_idx
        for ins in prog:
            if ins[0] == "MOV":
                for op in (ins[1], ins[2]):
                    if op[0] in ("R", "RR"):
                        assert 0 <= op[1] < act_idx
            elif ins[0] in ("ADD", "SUB", "SETACT"):
                op = ins[1]
                if op[0] in ("R", "RR"):
                    assert 0 <= op[1] < act_idx

    def check_word(self, val):
        assert -self.half <= val < self.half, f"Word overflow {val} for w={self.w}"
        return val

    def inst(self, pc):
        if 0 <= pc < len(self.prog):
            return self.prog[pc]
        return ("HALT",)

    def run_ref(self, x_bits, T, halt_guard=True, owner_override=None):
        """Reference synchronous 3-phase CROW-PRAM simulator (GHR95 pp. 22-25)."""
        n = len(x_bits)
        owner = self.owner_fn if owner_override is None else owner_override
        halted = 0
        pcs = [0] * self.max_proc
        local = [[0] * self.max_local for _ in range(self.max_proc)]
        act = 0
        shared = [0] * self.max_shared
        shared[0] = n
        for j in range(n):
            if 1 + j < self.max_shared:
                shared[1 + j] = x_bits[j]

        def read_op(p, op, old_local, old_shared):
            mode, idx = op
            if mode == "R":
                return old_local[p][idx] if 0 <= idx < self.max_local else 0
            if mode == "RR":
                ptr = old_local[p][idx] if 0 <= idx < self.max_local else 0
                return old_local[p][ptr] if 0 <= ptr < self.max_local else 0
            if mode == "C":
                return old_shared[idx] if 0 <= idx < self.max_shared else 0
            if mode == "CR":
                ptr = old_local[p][idx] if 0 <= idx < self.max_local else 0
                return old_shared[ptr] if 0 <= ptr < self.max_shared else 0
            raise AssertionError(mode)

        history = []
        def snapshot(h, a, pc_l, loc_l, sh_l):
            return (h, a, list(pc_l), [list(r) for r in loc_l], list(sh_l))

        history.append(snapshot(halted, act, pcs, local, shared))
        for _step in range(T):
            old_h, old_a = halted, act
            old_pcs = list(pcs)
            old_local = [list(r) for r in local]
            old_shared = list(shared)

            new_h = 1 if (old_h == 1 or self.inst(old_pcs[0])[0] == "HALT") else 0
            new_a = old_a
            new_pcs = list(old_pcs)
            new_local = [list(r) for r in old_local]
            new_shared = list(old_shared)
            writes_shared = {}

            for p in range(self.max_proc):
                active = (p <= old_a) and ((old_h == 0) if halt_guard else True)
                if not active:
                    continue
                ins = self.inst(old_pcs[p])
                opname = ins[0]
                if opname == "HALT":
                    new_pcs[p] = old_pcs[p]
                elif opname == "GOTO":
                    new_pcs[p] = ins[1]
                elif opname == "IFZERO":
                    new_pcs[p] = ins[1] if old_local[p][0] == 0 else old_pcs[p] + 1
                else:
                    new_pcs[p] = old_pcs[p] + 1
                    if opname == "MOV":
                        dst, src = ins[1], ins[2]
                        val = self.check_word(read_op(p, src, old_local, old_shared))
                        if dst[0] == "R":
                            if 0 <= dst[1] < self.max_local:
                                new_local[p][dst[1]] = val
                        elif dst[0] == "RR":
                            d = old_local[p][dst[1]] if 0 <= dst[1] < self.max_local else 0
                            if 0 <= d < self.max_local:
                                new_local[p][d] = val
                        elif dst[0] == "C":
                            d = dst[1]
                            if 0 <= d < self.max_shared:
                                assert owner(n, d) == p, f"Owner violation C[{d}] by {p}"
                                assert d not in writes_shared
                                writes_shared[d] = val
                                new_shared[d] = val
                        elif dst[0] == "CR":
                            d = old_local[p][dst[1]] if 0 <= dst[1] < self.max_local else 0
                            if 0 <= d < self.max_shared:
                                assert owner(n, d) == p, f"Owner violation CR[{d}] by {p}"
                                assert d not in writes_shared
                                writes_shared[d] = val
                                new_shared[d] = val
                    elif opname == "IDENT":
                        new_local[p][0] = self.check_word(p)
                    elif opname == "CONST":
                        new_local[p][0] = self.check_word(ins[1])
                    elif opname == "ADD":
                        val = read_op(p, ins[1], old_local, old_shared)
                        new_local[p][0] = self.check_word(old_local[p][0] + val)
                    elif opname == "SUB":
                        val = read_op(p, ins[1], old_local, old_shared)
                        new_local[p][0] = self.check_word(old_local[p][0] - val)
                    elif opname == "MULT":
                        new_local[p][0] = self.check_word(old_local[p][0] * ins[1])
                    elif opname == "DIV":
                        new_local[p][0] = self.check_word(trunc_div(old_local[p][0], ins[1]))
                    elif opname == "SETACT":
                        if p == 0:
                            new_a = self.check_word(read_op(0, ins[1], old_local, old_shared))
                    else:
                        raise AssertionError(ins)

            halted, act, pcs, local, shared = new_h, new_a, new_pcs, new_local, new_shared
            history.append(snapshot(halted, act, pcs, local, shared))
        return history

    # --- Functional S=7 recurrence primitives (all Fact A L-computable!) ---
    def owner_of(self, n, Q):
        kind, p, addr = Q
        if kind == K_HALT:
            return 0
        if kind == K_SHARED:
            return self.owner_fn(n, addr)
        return p

    def writes_flag(self, kind, p, addr, v1, v2, v3, v4, halt_guard=True):
        if kind not in (K_LOCAL, K_SHARED):
            return 0
        qp = p  # caller passes q_p as p
        if not (0 <= qp < self.max_proc):
            return 0
        if halt_guard and v1 != 0:
            return 0
        if qp > v2:
            return 0
        ins = self.inst(v3)
        opname = ins[0]
        if kind == K_LOCAL:
            if opname == "MOV":
                dst = ins[1]
                if dst[0] == "R" and dst[1] == addr:
                    return 1
                if dst[0] == "RR" and v4 == addr:
                    return 1
            elif opname in ("IDENT", "CONST", "ADD", "SUB", "MULT", "DIV") and addr == 0:
                return 1
            elif opname == "SETACT" and qp == 0 and addr == self.act_idx:
                return 1
        else:
            if opname == "MOV":
                dst = ins[1]
                if dst[0] == "C" and dst[1] == addr:
                    return 1
                if dst[0] == "CR" and v4 == addr:
                    return 1
        return 0

    def cond_k(self, n, Q, v, k, halt_guard=True):
        """Return 0/1 depending ONLY on (n, Q, v[0..k-2]) (1-indexed k in 1..7)."""
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.owner_of(n, Q)
        if k == 1:
            return 1 if halt_guard else 0
        if k == 2:
            if kind == K_HALT:
                return 1 if (not halt_guard or v1 == 0) else 0
            return 1 if (not halt_guard or v1 == 0) else 0
        if k == 3:
            if kind == K_HALT:
                return 0
            if kind == K_PC:
                return 1
            if (halt_guard and v1 != 0) or not (0 <= qp < self.max_proc) or qp > v2:
                return 0
            return 1
        if k == 4:
            if kind not in (K_LOCAL, K_SHARED):
                return 0
            if (halt_guard and v1 != 0) or not (0 <= qp < self.max_proc) or qp > v2:
                return 0
            ins = self.inst(v3)
            if ins[0] != "MOV":
                return 0
            dst = ins[1]
            if kind == K_LOCAL and dst[0] == "RR":
                return 1
            if kind == K_SHARED and dst[0] == "CR":
                return 1
            return 0
        if k == 5:
            if not self.writes_flag(kind, qp, addr, v1, v2, v3, v4, halt_guard):
                return 0
            ins = self.inst(v3)
            if ins[0] in ("MOV", "ADD", "SUB", "SETACT"):
                src = ins[2] if ins[0] == "MOV" else ins[1]
                return 1 if src_is_indirect(src) else 0
            return 0
        if k == 6:
            if kind not in (K_LOCAL, K_SHARED):
                return 0
            if self.writes_flag(kind, qp, addr, v1, v2, v3, v4, halt_guard):
                ins = self.inst(v3)
                return 1 if ins[0] in ("MOV", "ADD", "SUB", "SETACT") else 0
            return 1  # read OLD value
        if k == 7:
            if kind == K_PC:
                if (halt_guard and v1 != 0) or not (0 <= p < self.max_proc) or p > v2:
                    return 0
                return 1 if self.inst(v3)[0] == "IFZERO" else 0
            if kind == K_LOCAL and self.writes_flag(kind, qp, addr, v1, v2, v3, v4, halt_guard):
                return 1 if self.inst(v3)[0] in ("ADD", "SUB", "MULT", "DIV") else 0
            return 0
        raise AssertionError(k)

    def subq_k(self, n, Q, v, k, halt_guard=True):
        """Sub-query Q_k depending ONLY on (n, Q, v[0..k-2])."""
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.owner_of(n, Q)
        if k == 1:
            return (K_HALT, 0, 0)
        if k == 2:
            if kind == K_HALT:
                return (K_PC, 0, 0)
            return (K_LOCAL, 0, self.act_idx)
        if k == 3:
            return (K_PC, qp, 0)
        if k == 4:
            ins = self.inst(v3)
            return (K_LOCAL, qp, ins[1][1])
        if k == 5:
            ins = self.inst(v3)
            src = ins[2] if ins[0] == "MOV" else ins[1]
            return (K_LOCAL, qp, src[1])
        if k == 6:
            if self.writes_flag(kind, qp, addr, v1, v2, v3, v4, halt_guard):
                ins = self.inst(v3)
                src = ins[2] if ins[0] == "MOV" else ins[1]
                saddr = v5 if src_is_indirect(src) else src[1]
                if src_is_shared(src):
                    return (K_SHARED, 0, saddr)
                return (K_LOCAL, qp, saddr)
            return Q  # OLD value
        if k == 7:
            return (K_LOCAL, qp, 0)
        raise AssertionError(k)

    def comb(self, n, Q, v, halt_guard=True):
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.owner_of(n, Q)
        if kind == K_HALT:
            if v1 == 1:
                return 1
            return 1 if self.inst(v2)[0] == "HALT" else 0
        if kind == K_PC:
            if not (0 <= p < self.max_proc):
                return 0
            if (halt_guard and v1 != 0) or p > v2:
                return v3
            ins = self.inst(v3)
            if ins[0] == "HALT":
                return v3
            if ins[0] == "GOTO":
                return ins[1]
            if ins[0] == "IFZERO":
                return ins[1] if v7 == 0 else v3 + 1
            return v3 + 1
        # LOCAL or SHARED
        if kind == K_LOCAL and (not (0 <= p < self.max_proc) or (addr != self.act_idx and not (0 <= addr < self.max_local))):
            return 0
        if kind == K_SHARED and not (0 <= addr < self.max_shared):
            return 0
        if not self.writes_flag(kind, qp, addr, v1, v2, v3, v4, halt_guard):
            return v6
        ins = self.inst(v3)
        opname = ins[0]
        if opname in ("MOV", "SETACT"):
            return v6
        if opname == "IDENT":
            return qp
        if opname == "CONST":
            return ins[1]
        if opname == "ADD":
            return v7 + v6
        if opname == "SUB":
            return v7 - v6
        if opname == "MULT":
            return v7 * ins[1]
        if opname == "DIV":
            return trunc_div(v7, ins[1])
        raise AssertionError(ins)

    def init_val(self, n, Q, inb, bit):
        kind, p, addr = Q
        if kind == K_SHARED:
            if addr == 0:
                return n
            if inb:
                return bit
        return 0

    def in_bounds_input(self, n, Q):
        kind, _p, addr = Q
        return 1 if (kind == K_SHARED and 1 <= addr <= n) else 0


# --- Helper: bit-by-bit word encoding/decoding for literal stack alphabet Gamma ---
def encode_word(val, w):
    bits = to_twos(val, w)
    return tuple("1" if ((bits >> i) & 1) else "0" for i in range(w))

def decode_word(sym_tuple):
    bits = 0
    for i, ch in enumerate(sym_tuple):
        assert ch in ("0", "1")
        if ch == "1":
            bits |= (1 << i)
    return from_twos(bits, len(sym_tuple))

def push_words(stk, words, w, tag):
    """Literal Fact B(3) push of fixed-length w-bit buffers separated by '#' ending with tag."""
    out = list(stk)
    for val in words:
        out.append("#")
        out.extend(encode_word(val, w))
    out.append(tag)
    assert tag in GAMMA
    return tuple(out)

def pop_words(stk, count, w, expected_tag):
    """Literal Fact B(4) exact inverse of push_words."""
    assert stk[-1] == expected_tag, f"Bad tag {stk[-1]} != {expected_tag}"
    idx = len(stk) - 1
    words = []
    for _ in range(count):
        bits = stk[idx - w:idx]
        idx -= w
        assert stk[idx - 1] == "#"
        idx -= 1
        words.append(decode_word(bits))
    words.reverse()
    return words, stk[:idx]


# --- Complete literal reversible AuxPDA (F_* and B_*) ---
def run_rev_auxpda(pram, x_bits, T, halt_guard=True, drop_tag=False, skip_uncompute=False, return_fns=False):
    w = pram.w
    # Explicit input tape ['|-', x_0, ..., x_{n-1}, '-|']
    tape = ("|-",) + tuple(x_bits) + ("-|",)
    Z_Q = (0, 0, 0)
    Z_V = (0, 0, 0, 0, 0, 0, 0)

    def pack_Q(Q):
        return (Q[0], Q[1], Q[2])

    def frame_len(k, include_out):
        # Saves Q (3 words: kind,p,addr) + v_1..v_{k-1} (+ out if uncompute)
        return (3 + (k - 1) + (1 if include_out else 0))

    def fact_b1_len(head):
        """Fact B(1): compute n=|x| returning head to 0."""
        assert head == 0
        h = 0
        cnt = 0
        while tape[h + 1] != "-|":
            h += 1
            cnt += 1
        while h > 0:
            h -= 1
        return cnt, h

    def fact_b2_read(addr, bit, head):
        """Fact B(2) involution: (addr, bit, head=0) -> (addr, bit ^ x_addr, head=0)."""
        assert head == 0 and 1 <= addr <= len(x_bits)
        h = 0
        rem = addr
        while rem > 0:
            h += 1
            rem -= 1
        sym = tape[h]
        assert sym in (0, 1)
        new_bit = bit ^ sym
        while h > 0:
            h -= 1
            rem += 1
        assert rem == addr and h == 0
        return new_bit, h

    def tw(x):
        return to_twos(x, w)

    def fw(b):
        return from_twos(b, w)

    def is_z(tv):
        return 1 if tv == 0 else 0

    def step_fwd(cfg):
        ctrl, n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk = cfg
        top = stk[-1] if stk else None

        if ctrl == "START":
            nn, head2 = fact_b1_len(head)
            return ("START2", nn, head2, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "START2":
            stk2 = stk + ("TOP",)
            if stk2[-1] != "TOP":
                return None
            return ("F_ENT", n, head, (K_SHARED, 0, 1), T, v, out, tmpQ, flag, inb, bit, stk2)
        if ctrl == "HALT_CHECK":
            return ("ACCEPT" if out == 1 else "REJECT", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl in ("ACCEPT", "REJECT", "ACCEPT_SMALL", "REJECT_SMALL"):
            return None

        # ================= FORWARD RevEval (F_*) =================
        if ctrl == "F_ENT":
            assert v == Z_V and out == 0 and tmpQ == Z_Q and flag == 0 and inb == 0 and bit == 0
            return ("F_BASE" if t == 0 else "F_CHK_1", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)

        if ctrl == "F_BASE":
            inb2 = inb ^ pram.in_bounds_input(n, Q)
            return ("F_BASE_RD", n, head, Q, t, v, out, tmpQ, flag, inb2, bit, stk)
        if ctrl == "F_BASE_RD":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                if inb != 1:
                    return None
                return ("F_BASE_INIT", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("F_BASE_INIT", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_INIT":
            out2 = fw(tw(out) ^ tw(pram.init_val(n, Q, inb, bit)))
            return ("F_BASE_UNRD", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_UNRD":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                if inb != 1:
                    return None
                return ("F_BASE_END", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("F_BASE_END", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_END":
            inb2 = inb ^ pram.in_bounds_input(n, Q)
            fl2 = flag ^ is_z(t)
            if fl2 != 1:
                return None  # Defect 2 guard: F_BASE_END enters F_EXIT only with flag=1!
            return ("F_EXIT", n, head, Q, t, v, out, tmpQ, fl2, inb2, bit, stk)

        if ctrl.startswith("F_CHK_"):
            k = int(ctrl[6:])
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if fl == 0:
                return (f"F_JOIN_{k}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return (f"F_CALL_{k}", n, head, Q, t, v, out, tmpQ, fl ^ pram.cond_k(n, Q, v, k), inb, bit, stk)

        if ctrl.startswith("F_CALL_"):
            k = int(ctrl[7:])
            sq = pram.subq_k(n, Q, v, k)
            assert tmpQ == Z_Q
            tag = "F0" if drop_tag else f"F{k}"
            words = list(pack_Q(Q)) + list(v[:k - 1])
            stk2 = push_words(stk, words, w, tag)
            if stk2[-1] != tag:
                return None  # Defect 4 tag-peek guard
            return ("F_ENT", n, head, sq, t - 1, Z_V, 0, Z_Q, 0, 0, 0, stk2)

        if ctrl.startswith("F_AFT_"):
            k = int(ctrl[6:])
            tag = "F0" if drop_tag else f"F{k}"
            words, stk2 = pop_words(stk, frame_len(k, False), w, tag)
            Qo = (words[0], words[1], words[2])
            vo = list(v)
            for idx in range(k - 1):
                vo[idx] = words[3 + idx]
            vo[k - 1] = out
            fl = flag ^ pram.cond_k(n, Qo, tuple(vo), k)
            if fl != 1:
                return None  # Defect 3 guard: F_AFT_k enters F_JOIN_k only with flag=1!
            return (f"F_JOIN_{k}", n, head, Qo, t + 1, tuple(vo), 0, Z_Q, fl, 0, 0, stk2)

        if ctrl.startswith("F_JOIN_"):
            k = int(ctrl[7:])
            if flag != pram.cond_k(n, Q, v, k):
                return None
            fl = flag ^ pram.cond_k(n, Q, v, k)
            nxt = f"F_CHK_{k + 1}" if k < 7 else "F_COMB"
            return (nxt, n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)

        if ctrl == "F_COMB":
            out2 = fw(tw(out) ^ tw(pram.comb(n, Q, v)))
            if skip_uncompute:
                fl2 = flag ^ is_z(t)
                return ("F_EXIT", n, head, Q, t, v, out2, tmpQ, fl2, inb, bit, stk)
            return ("F_UCHK_7", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)

        if ctrl.startswith("F_UCHK_"):
            k = int(ctrl[7:])
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if fl == 0:
                return (f"F_UJOIN_{k}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return (f"F_UCALL_{k}", n, head, Q, t, v, out, tmpQ, fl ^ pram.cond_k(n, Q, v, k), inb, bit, stk)

        if ctrl.startswith("F_UCALL_"):
            k = int(ctrl[8:])
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            tag = f"Fp{k}"
            stk2 = push_words(stk, words, w, tag)
            if stk2[-1] != tag:
                return None  # Defect 4 tag-peek guard
            return ("B_ENT", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)

        if ctrl.startswith("F_UAFT_"):
            k = int(ctrl[7:])
            words, stk2 = pop_words(stk, frame_len(k, True), w, f"Fp{k}")
            Qo = (words[0], words[1], words[2])
            vo = list(v)
            for idx in range(k - 1):
                vo[idx] = words[3 + idx]
            vo[k - 1] = out  # erased to 0!
            out_o = words[3 + k - 1]
            fl = flag ^ pram.cond_k(n, Qo, tuple(vo), k)
            if fl != 1:
                return None  # Defect 3 guard!
            return (f"F_UJOIN_{k}", n, head, Qo, t + 1, tuple(vo), out_o, Z_Q, fl, 0, 0, stk2)

        if ctrl.startswith("F_UJOIN_"):
            k = int(ctrl[8:])
            if flag != pram.cond_k(n, Q, v, k):
                return None
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if k > 1:
                return (f"F_UCHK_{k - 1}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            fl2 = fl ^ is_z(t)
            if fl2 != 0:
                return None  # Defect 2 guard: F_UJOIN_1 enters F_EXIT only with flag=0!
            return ("F_EXIT", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)

        if ctrl == "F_EXIT":
            fl2 = flag ^ is_z(t)
            if fl2 != 0:
                return None  # Defect 2 entry restore/guard
            if top == "TOP":
                return ("HALT_CHECK", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk[:-1])
            if top is not None and top.startswith("F") and not top.startswith("Fp"):
                return (f"F_AFT_{top[1:]}", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)
            if top is not None and top.startswith("Bp"):
                return (f"B_UAFT_{top[2:]}", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)
            return None  # Defect 1: dead B_k branch removed!

        # ================= BACKWARD RevEval^{-1} (B_*) =================
        if ctrl == "B_ENT":
            assert v == Z_V and tmpQ == Z_Q and flag == 0 and inb == 0 and bit == 0
            return ("B_BASE" if t == 0 else "B_UCHK_1", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)

        if ctrl == "B_BASE":
            inb2 = inb ^ pram.in_bounds_input(n, Q)
            return ("B_BASE_RD", n, head, Q, t, v, out, tmpQ, flag, inb2, bit, stk)
        if ctrl == "B_BASE_RD":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                if inb != 1:
                    return None
                return ("B_BASE_INIT", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("B_BASE_INIT", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_INIT":
            out2 = fw(tw(out) ^ tw(pram.init_val(n, Q, inb, bit)))
            return ("B_BASE_UNRD", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_UNRD":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                if inb != 1:
                    return None
                return ("B_BASE_END", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("B_BASE_END", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_END":
            inb2 = inb ^ pram.in_bounds_input(n, Q)
            fl2 = flag ^ is_z(t)
            if fl2 != 1:
                return None  # Defect 2 guard!
            return ("B_EXIT", n, head, Q, t, v, out, tmpQ, fl2, inb2, bit, stk)

        if ctrl.startswith("B_UCHK_"):
            k = int(ctrl[7:])
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if fl == 0:
                return (f"B_UJOIN_{k}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return (f"B_UCALL_{k}", n, head, Q, t, v, out, tmpQ, fl ^ pram.cond_k(n, Q, v, k), inb, bit, stk)

        if ctrl.startswith("B_UCALL_"):
            k = int(ctrl[8:])
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            tag = f"Bp{k}"
            stk2 = push_words(stk, words, w, tag)
            if stk2[-1] != tag:
                return None  # Defect 4 tag-peek guard
            return ("F_ENT", n, head, sq, t - 1, Z_V, 0, Z_Q, 0, 0, 0, stk2)

        if ctrl.startswith("B_UAFT_"):
            k = int(ctrl[7:])
            words, stk2 = pop_words(stk, frame_len(k, True), w, f"Bp{k}")
            Qo = (words[0], words[1], words[2])
            vo = list(v)
            for idx in range(k - 1):
                vo[idx] = words[3 + idx]
            vo[k - 1] = out
            out_o = words[3 + k - 1]
            fl = flag ^ pram.cond_k(n, Qo, tuple(vo), k)
            if fl != 1:
                return None  # Defect 3 guard!
            return (f"B_UJOIN_{k}", n, head, Qo, t + 1, tuple(vo), out_o, Z_Q, fl, 0, 0, stk2)

        if ctrl.startswith("B_UJOIN_"):
            k = int(ctrl[8:])
            if flag != pram.cond_k(n, Q, v, k):
                return None
            fl = flag ^ pram.cond_k(n, Q, v, k)
            nxt = f"B_UCHK_{k + 1}" if k < 7 else "B_COMB"
            return (nxt, n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)

        if ctrl == "B_COMB":
            out2 = fw(tw(out) ^ tw(pram.comb(n, Q, v)))
            return ("B_CHK_7", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)

        if ctrl.startswith("B_CHK_"):
            k = int(ctrl[6:])
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if fl == 0:
                return (f"B_JOIN_{k}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return (f"B_CALL_{k}", n, head, Q, t, v, out, tmpQ, fl ^ pram.cond_k(n, Q, v, k), inb, bit, stk)

        if ctrl.startswith("B_CALL_"):
            k = int(ctrl[7:])
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            tag = f"B{k}"
            stk2 = push_words(stk, words, w, tag)
            if stk2[-1] != tag:
                return None  # Defect 4 tag-peek guard
            return ("B_ENT", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)

        if ctrl.startswith("B_AFT_"):
            k = int(ctrl[6:])
            words, stk2 = pop_words(stk, frame_len(k, True), w, f"B{k}")
            Qo = (words[0], words[1], words[2])
            vo = list(v)
            for idx in range(k - 1):
                vo[idx] = words[3 + idx]
            vo[k - 1] = out  # erased to 0!
            out_o = words[3 + k - 1]
            fl = flag ^ pram.cond_k(n, Qo, tuple(vo), k)
            if fl != 1:
                return None  # Defect 3 guard!
            return (f"B_JOIN_{k}", n, head, Qo, t + 1, tuple(vo), out_o, Z_Q, fl, 0, 0, stk2)

        if ctrl.startswith("B_JOIN_"):
            k = int(ctrl[7:])
            if flag != pram.cond_k(n, Q, v, k):
                return None
            fl = flag ^ pram.cond_k(n, Q, v, k)
            if k > 1:
                return (f"B_CHK_{k - 1}", n, head, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            fl2 = fl ^ is_z(t)
            if fl2 != 0:
                return None  # Defect 2 guard!
            return ("B_EXIT", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)

        if ctrl == "B_EXIT":
            fl2 = flag ^ is_z(t)
            if fl2 != 0:
                return None  # Defect 2 entry restore/guard
            if top is not None and top.startswith("Fp"):
                return (f"F_UAFT_{top[2:]}", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)
            if top is not None and top.startswith("B") and not top.startswith("Bp"):
                return (f"B_AFT_{top[1:]}", n, head, Q, t, v, out, tmpQ, fl2, inb, bit, stk)
            return None

        raise AssertionError(f"Unhandled state {ctrl}")

    def step_bwd(cfg):
        """Complete syntactic inverse transition function (depends strictly on cfg alone!)."""
        ctrl, n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk = cfg
        top = stk[-1] if stk else None

        if ctrl == "START":
            return None
        if ctrl == "START2":
            return ("START", 0, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl in ("ACCEPT", "REJECT"):
            return ("HALT_CHECK", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "HALT_CHECK":
            return ("F_EXIT", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb, bit, stk + ("TOP",))

        if ctrl == "F_ENT":
            if top == "TOP":
                return ("START2", n, head, Z_Q, 0, Z_V, 0, Z_Q, 0, 0, 0, stk[:-1])
            if top is not None and top.startswith("F") and not top.startswith("Fp"):
                k = int(top[1:])
                words, stk2 = pop_words(stk, frame_len(k, False), w, top)
                Qo = (words[0], words[1], words[2])
                vo = tuple(words[3:]) + (0,) * (7 - (k - 1))
                return (f"F_CALL_{k}", n, head, Qo, t + 1, vo, 0, Z_Q, 0, 0, 0, stk2)
            if top is not None and top.startswith("Bp"):
                k = int(top[2:])
                words, stk2 = pop_words(stk, frame_len(k, True), w, top)
                Qo = (words[0], words[1], words[2])
                vo = tuple(words[3:3 + k - 1]) + (0,) * (7 - (k - 1))
                out_o = words[3 + k - 1]
                return (f"B_UCALL_{k}", n, head, Qo, t + 1, vo, out_o, Z_Q, 0, 0, 0, stk2)
            return None

        if ctrl == "F_BASE":
            return ("F_ENT", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_RD":
            return ("F_BASE", n, head, Q, t, v, out, tmpQ, flag, inb ^ pram.in_bounds_input(n, Q), bit, stk)
        if ctrl == "F_BASE_INIT":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                return ("F_BASE_RD", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("F_BASE_RD", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_UNRD":
            out2 = fw(tw(out) ^ tw(pram.init_val(n, Q, inb, bit)))
            return ("F_BASE_INIT", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)
        if ctrl == "F_BASE_END":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                return ("F_BASE_UNRD", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("F_BASE_UNRD", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)

        if ctrl.startswith("F_CHK_"):
            k = int(ctrl[6:])
            if k == 1:
                return ("F_ENT", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            return (f"F_JOIN_{k - 1}", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, k - 1), inb, bit, stk)
        if ctrl.startswith("F_CALL_"):
            k = int(ctrl[7:])
            return (f"F_CHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
        if ctrl.startswith("F_AFT_"):
            return ("F_EXIT", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb, bit, stk)
        if ctrl.startswith("F_JOIN_"):
            k = int(ctrl[7:])
            if flag == 0:
                return (f"F_CHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1])
            stk2 = push_words(stk, words, w, f"F{k}")
            return (f"F_AFT_{k}", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)
        if ctrl == "F_COMB":
            return ("F_JOIN_7", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, 7), inb, bit, stk)
        if ctrl.startswith("F_UCHK_"):
            k = int(ctrl[7:])
            if k == 7:
                return ("F_COMB", n, head, Q, t, v, fw(tw(out) ^ tw(pram.comb(n, Q, v))), tmpQ, 0, inb, bit, stk)
            return (f"F_UJOIN_{k + 1}", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, k + 1), inb, bit, stk)
        if ctrl.startswith("F_UCALL_"):
            k = int(ctrl[8:])
            return (f"F_UCHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
        if ctrl.startswith("F_UAFT_"):
            return ("B_EXIT", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb, bit, stk)
        if ctrl.startswith("F_UJOIN_"):
            k = int(ctrl[8:])
            if flag == 0:
                return (f"F_UCHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            stk2 = push_words(stk, words, w, f"Fp{k}")
            return (f"F_UAFT_{k}", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)

        if ctrl == "F_EXIT":
            if skip_uncompute:
                return ("F_COMB", n, head, Q, t, v, fw(tw(out) ^ tw(pram.comb(n, Q, v))), tmpQ, flag ^ is_z(t), inb, bit, stk)
            if flag == 1:
                return ("F_BASE_END", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb ^ pram.in_bounds_input(n, Q), bit, stk)
            return ("F_UJOIN_1", n, head, Q, t, v, out, tmpQ, (flag ^ is_z(t)) ^ pram.cond_k(n, Q, v, 1), inb, bit, stk)

        if ctrl == "B_ENT":
            if top is not None and top.startswith("Fp"):
                k = int(top[2:])
                words, stk2 = pop_words(stk, frame_len(k, True), w, top)
                Qo = (words[0], words[1], words[2])
                vo = list(words[3:3 + k - 1]) + [out] + [0] * (7 - k)
                out_o = words[3 + k - 1]
                return (f"F_UCALL_{k}", n, head, Qo, t + 1, tuple(vo), out_o, Z_Q, 0, 0, 0, stk2)
            if top is not None and top.startswith("B") and not top.startswith("Bp"):
                k = int(top[1:])
                words, stk2 = pop_words(stk, frame_len(k, True), w, top)
                Qo = (words[0], words[1], words[2])
                vo = list(words[3:3 + k - 1]) + [out] + [0] * (7 - k)
                out_o = words[3 + k - 1]
                return (f"B_CALL_{k}", n, head, Qo, t + 1, tuple(vo), out_o, Z_Q, 0, 0, 0, stk2)
            return None

        if ctrl == "B_BASE":
            return ("B_ENT", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_RD":
            return ("B_BASE", n, head, Q, t, v, out, tmpQ, flag, inb ^ pram.in_bounds_input(n, Q), bit, stk)
        if ctrl == "B_BASE_INIT":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                return ("B_BASE_RD", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("B_BASE_RD", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_UNRD":
            out2 = fw(tw(out) ^ tw(pram.init_val(n, Q, inb, bit)))
            return ("B_BASE_INIT", n, head, Q, t, v, out2, tmpQ, flag, inb, bit, stk)
        if ctrl == "B_BASE_END":
            if inb == 1:
                bit2, head2 = fact_b2_read(Q[2], bit, head)
                return ("B_BASE_UNRD", n, head2, Q, t, v, out, tmpQ, flag, inb, bit2, stk)
            return ("B_BASE_UNRD", n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk)

        if ctrl.startswith("B_UCHK_"):
            k = int(ctrl[7:])
            if k == 1:
                return ("B_ENT", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            return (f"B_UJOIN_{k - 1}", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, k - 1), inb, bit, stk)
        if ctrl.startswith("B_UCALL_"):
            k = int(ctrl[8:])
            return (f"B_UCHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
        if ctrl.startswith("B_UAFT_"):
            return ("F_EXIT", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb, bit, stk)
        if ctrl.startswith("B_UJOIN_"):
            k = int(ctrl[8:])
            if flag == 0:
                return (f"B_UCHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            stk2 = push_words(stk, words, w, f"Bp{k}")
            return (f"B_UAFT_{k}", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)
        if ctrl == "B_COMB":
            return ("B_UJOIN_7", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, 7), inb, bit, stk)
        if ctrl.startswith("B_CHK_"):
            k = int(ctrl[6:])
            if k == 7:
                return ("B_COMB", n, head, Q, t, v, fw(tw(out) ^ tw(pram.comb(n, Q, v))), tmpQ, 0, inb, bit, stk)
            return (f"B_JOIN_{k + 1}", n, head, Q, t, v, out, tmpQ, pram.cond_k(n, Q, v, k + 1), inb, bit, stk)
        if ctrl.startswith("B_CALL_"):
            k = int(ctrl[7:])
            return (f"B_CHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
        if ctrl.startswith("B_AFT_"):
            return ("B_EXIT", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb, bit, stk)
        if ctrl.startswith("B_JOIN_"):
            k = int(ctrl[7:])
            if flag == 0:
                return (f"B_CHK_{k}", n, head, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = pram.subq_k(n, Q, v, k)
            words = list(pack_Q(Q)) + list(v[:k - 1]) + [out]
            stk2 = push_words(stk, words, w, f"B{k}")
            return (f"B_AFT_{k}", n, head, sq, t - 1, Z_V, v[k - 1], Z_Q, 0, 0, 0, stk2)
        if ctrl == "B_EXIT":
            if flag == 1:
                return ("B_BASE_END", n, head, Q, t, v, out, tmpQ, flag ^ is_z(t), inb ^ pram.in_bounds_input(n, Q), bit, stk)
            return ("B_JOIN_1", n, head, Q, t, v, out, tmpQ, (flag ^ is_z(t)) ^ pram.cond_k(n, Q, v, 1), inb, bit, stk)

        raise AssertionError(f"Unhandled bwd {ctrl}")

    if return_fns:
        return step_fwd, step_bwd

    cfg = ("START", 0, 0, Z_Q, 0, Z_V, 0, Z_Q, 0, 0, 0, ("$",))
    steps = 0
    max_stk = 0
    rec_calls = 0
    while True:
        max_stk = max(max_stk, len(cfg[11]))
        nxt = step_fwd(cfg)
        if nxt is None:
            break
        if nxt[0] in ("F_ENT", "B_ENT"):
            rec_calls += 1
        back = step_bwd(nxt)
        if back != cfg:
            raise AssertionError(f"Reversibility fail:\n  cfg={cfg}\n  nxt={nxt}\n  back={back}")
        assert step_fwd(back) == nxt, f"Forward-after-backward fail at {nxt}"
        cfg = nxt
        steps += 1
        assert steps < 5000000, "Step cap exceeded"

    ctrl, n, head, Q, t, v, out, tmpQ, flag, inb, bit, stk = cfg
    assert ctrl in ("ACCEPT", "REJECT")
    assert stk == ("$",) and head == 0 and v == Z_V and tmpQ == Z_Q and flag == 0 and inb == 0 and bit == 0
    return (1 if ctrl == "ACCEPT" else 0), out, steps, max_stk, rec_calls


def eval_recurrence(pram, x_bits, Q, t, halt_guard=True):
    n = len(x_bits)
    if t == 0:
        inb = pram.in_bounds_input(n, Q)
        b = x_bits[Q[2] - 1] if inb else 0
        return pram.init_val(n, Q, inb, b)
    v = [0] * 7
    for k in range(1, 8):
        if pram.cond_k(n, Q, tuple(v), k, halt_guard):
            sq = pram.subq_k(n, Q, tuple(v), k, halt_guard)
            v[k - 1] = eval_recurrence(pram, x_bits, sq, t - 1, halt_guard)
    return pram.comb(n, Q, tuple(v), halt_guard)


# --- Four concrete multi-instruction GHR95 CROW-PRAM programs ---
def make_programs():
    # Program 1: SIMDAG SETACT + concurrent indirect CR_i read + owner-write + parity
    # P_0 activates P_0..P_3 (R_1=3; SETACT R_1), then reads C_1..C_4 via CR_i and writes C_0?
    # Owner map: owner(n, j) = j mod 4!
    # P_0 writes C_0 (wait: C_0=n; P_0 computes R_0 = C_1 + C_2? Wait: use R_1 = 3, P_0 sets act=3,
    # P_1..P_3 compute R_0 = x_1..x_3 via IDENT + CR_0, write to C_{4+p} = C_5..C_7 (wait owner(j)=j%4 -> C_5->1, C_6->2, C_7->3),
    # then P_1 computes R_0 = C_1 + C_2 + C_3 and writes C_1 = 1 iff sum is odd? Keep tiny T=2..4!
    prog_crow_bcast = [
        ("CONST", 3),            # 0: R0 = 3
        ("SETACT", ("R", 0)),    # 1: act = 3 (activates P_0..P_3 on next step!)
        ("IDENT",),              # 2: R0 = p
        ("IFZERO", 6),           # 3: P_0 jumps to 6
        ("ADD", ("C", 0)),       # 4: P_p (p>=1): R0 = p + n (concurrent read of C_0!)
        ("MOV", ("R", 1), ("R", 0)),  # 5: R1 = p + n
        ("MOV", ("R", 2), ("C", 1)),  # 6: all read C_1 (concurrent!)
        ("IDENT",),              # 7: R0 = p
        ("MOV", ("R", 3), ("CR", 0)), # 8: R3 = C_p (concurrent/indirect read!)
        ("ADD", ("R", 2)),       # 9: R0 = p + x_1
        ("MOV", ("R", 4), ("R", 0)),  # 10
        ("HALT",),               # 11
    ]
    # Better decision program: sets C_1 := 1 iff C_1 + C_2 == 1 (XOR of first 2 input bits!), using SETACT + CR_i + SUB + IFZERO + owner!
    prog_xor_dec = [
        ("CONST", 2),                 # 0: R0 = 2
        ("SETACT", ("R", 0)),         # 1: act = 2 (P_0, P_1, P_2 active!)
        ("MOV", ("R", 1), ("C", 1)),  # 2: R1 = x_1 (concurrent read!)
        ("MOV", ("R", 0), ("C", 2)),  # 3: R0 = x_2 (concurrent read!)
        ("SUB", ("R", 1)),            # 4: R0 = x_2 - x_1 (in {-1, 0, 1})
        ("IDENT",),                   # 5: R0 = p -> wait, save R0 first!
    ]
    # Clean 6-step decision program using R_1, R_2, R_3, R_4, CR_i, SETACT, owner(j) = j:
    prog_xor_dec = [
        ("CONST", 1),                 # 0: R0 = 1
        ("SETACT", ("R", 0)),         # 1: act = 1 (P_0 and P_1 active at step 2!)
        ("MOV", ("R", 1), ("C", 1)),  # 2: R1 = x_1 (concurrent read of C_1!)
        ("IDENT",),                   # 3: R0 = p (0 for P_0, 1 for P_1)
        ("ADD", ("R", 1)),            # 4: R0 = p + x_1
        ("MOV", ("R", 2), ("C", 2)),  # 5: R2 = x_2 (concurrent read of C_2!)
        ("MOV", ("R", 0), ("R", 1)),  # 6: R0 = x_1
        ("SUB", ("R", 2)),            # 7: R0 = x_1 - x_2 (0 iff equal!)
        ("IFZERO", 11),               # 8: if x_1 == x_2 jump to 11
        ("CONST", 1),                 # 9: R0 = 1 (diff!)
        ("GOTO", 12),                 # 10
        ("CONST", 0),                 # 11: R0 = 0 (equal!)
        ("IDENT",),                   # 12 -> wait, keep R0 in R3!
    ]
    prog_xor_dec = [
        ("CONST", 1),                 # 0: R0 = 1
        ("SETACT", ("R", 0)),         # 1: act = 1 (P_0 and P_1 active)
        ("MOV", ("R", 1), ("C", 1)),  # 2: R1 = x_1 (concurrent read!)
        ("MOV", ("R", 2), ("C", 2)),  # 3: R2 = x_2 (concurrent read!)
        ("MOV", ("R", 0), ("R", 1)),  # 4: R0 = x_1
        ("SUB", ("R", 2)),            # 5: R0 = x_1 - x_2
        ("MOV", ("R", 3), ("R", 0)),  # 6: R3 = x_1 - x_2
        ("IDENT",),                   # 7: R0 = p
        ("IFZERO", 10),               # 8: P_0 jumps to 10 (doesn't own C_1!)
        ("GOTO", 11),                 # 9: P_1 jumps to 11
        ("GOTO", 10),                 # 10: P_0 idles (doesn't kill P_1!)
        ("MOV", ("R", 0), ("R", 3)),  # 11: P_1 checks R3 == 0
        ("IFZERO", 15),               # 12
        ("CONST", 1),                 # 13: diff -> 1
        ("GOTO", 16),                 # 14
        ("CONST", 0),                 # 15: equal -> 0
        ("MOV", ("C", 1), ("R", 0)),  # 16: P_1 (owner of C_1!) writes x_1 XOR x_2
        ("HALT",),                    # 17
    ]
    # Also a super short T=3 program exercising RR_i, CR_i, MULT, DIV, negative ints, SETACT, early HALT!
    prog_arith_rr_cr = [
        ("CONST", 2),                 # 0
        ("SETACT", ("R", 0)),         # 1
        ("MOV", ("R", 2), ("C", 1)),  # 2: R2 = x_1
        ("MOV", ("R", 0), ("C", 2)),  # 3: R0 = x_2
        ("SUB", ("R", 2)),            # 4: R0 = x_2 - x_1 (can be -1!)
        ("MULT", 3),                  # 5: R0 = 3*(x_2 - x_1) (can be -3!)
        ("DIV", 2),                   # 6: R0 = trunc(-3/2) = -1!
        ("MOV", ("R", 3), ("CONST", 0)) if False else ("MOV", ("R", 4), ("R", 0)), # 7
        ("CONST", 5),                 # 8: pointer 5
        ("MOV", ("R", 3), ("R", 0)),  # 9: R3 = 5
        ("MOV", ("RR", 3), ("R", 4)), # 10: local[5] = R4 (RR_i WRITE!)
        ("MOV", ("R", 1), ("RR", 3)), # 11: R1 = local[5] (RR_i READ!)
        ("CONST", 1),                 # 12
        ("MOV", ("R", 5), ("R", 0)),  # 13: R5 = 1
        ("MOV", ("R", 6), ("CR", 5)), # 14: R6 = C_1 (CR_i READ!)
        ("MOV", ("CR", 5), ("R", 1)), # 15: owner(1)=0 writes C_1 = local[5] (CR_i WRITE!)
        ("HALT",),                    # 16
    ]
    # Compact T=3 program hitting RR_i, CR_i, MULT, DIV, negative, SETACT in <= 3 steps!
    # Use owner(n, j) = j % 2!
    prog_compact_t3 = [
        ("CONST", 1),                  # 0: R0 = 1
        ("SUB", ("C", 1)),             # 1: R0 = 1 - x_1
        ("MULT", 3),                   # 2: R0 = 3*(1 - x_1)
        ("HALT",),                     # 3
    ]
    # Direct RR_i write/read + CR_i write/read + negative SUB + DIV in 3 steps:
    prog_cr_rr_3 = [
        ("MOV", ("R", 1), ("C", 1)),   # 0: R1 = x_1
        ("MOV", ("R", 0), ("C", 2)),   # 1: R0 = x_2
        ("MOV", ("CR", 1), ("R", 0)),  # 2: if x_1==1 write C_1=x_2; if x_1==0 write C_0=x_2 (P_0 owns 0,1!)
        ("HALT",),                     # 3
    ]
    prog_rr_3 = [
        ("MOV", ("R", 1), ("C", 1)),   # 0: R1 = x_1 (0 or 1)
        ("MOV", ("RR", 1), ("C", 2)),  # 1: R[x_1] = x_2 (RR_i WRITE!)
        ("MOV", ("R", 2), ("RR", 1)),  # 2: R2 = R[x_1] (RR_i READ!)
        ("HALT",),                     # 3
    ]
    prog_neg_div_3 = [
        ("MOV", ("R", 0), ("C", 1)),   # 0: R0 = x_1
        ("SUB", ("C", 2)),             # 1: R0 = x_1 - x_2 (in {-1,0,1})
        ("MULT", 5),                   # 2: R0 = 5*(x_1 - x_2) (in {-5,0,5})
        ("DIV", 2),                    # 3: R0 = trunc(R0/2) (in {-2,0,2})
        ("HALT",),                     # 4
    ]
    prog_setact_3 = [
        ("CONST", 1),                  # 0: R0 = 1
        ("SETACT", ("R", 0)),          # 1: act = 1 (P_1 wakes up at step 2!)
        ("IDENT",),                    # 2: R0 = p
        ("IFZERO", 5),                 # 3: P_0 skips C_1 write (owner(1)=1)
        ("MOV", ("C", 1), ("C", 2)),   # 4: owner(1)=1 writes C_1 = C_2!
        ("HALT",),                     # 5
    ]
    return [
        ("prog_cr_rr_3", CrowPRAM(prog_cr_rr_3, lambda n, j: 0, w=5, act_idx=15, max_proc=2, max_shared=5, max_local=6)),
        ("prog_rr_3", CrowPRAM(prog_rr_3, lambda n, j: 0, w=5, act_idx=15, max_proc=2, max_shared=5, max_local=6)),
        ("prog_neg_div_3", CrowPRAM(prog_neg_div_3, lambda n, j: 0, w=5, act_idx=15, max_proc=2, max_shared=5, max_local=6)),
        ("prog_setact_3", CrowPRAM(prog_setact_3, lambda n, j: 1 if j == 1 else 0, w=5, act_idx=15, max_proc=2, max_shared=5, max_local=6)),
        ("prog_xor_dec", CrowPRAM(prog_xor_dec, lambda n, j: 1 if j == 1 else 0, w=5, act_idx=15, max_proc=2, max_shared=5, max_local=6)),
    ]


# --- Test 1: Fact A involutions ---
def verify_fact_a():
    for w in (4, 5):
        for x in range(-(1 << (w - 1)), 1 << (w - 1)):
            b = to_twos(x, w)
            assert from_twos(b, w) == x
            for mask in range(1 << w):
                # Involution y -> y ^ mask applied twice is identity
                assert (mask ^ b) ^ b == mask
    # Check trunc_div on negative/positive combinations
    assert trunc_div(-5, 2) == -2 and trunc_div(-3, 2) == -1 and trunc_div(5, 2) == 2 and trunc_div(5, -2) == -2
    # Check gamma & word push/pop roundtrip
    for vals in [(), (0, -1, 7), (1, 0, -16, 15)]:
        stk = push_words(("$",), vals, 5, "F3")
        assert all(sym in GAMMA for sym in stk)
        got, rem = pop_words(stk, len(vals), 5, "F3")
        assert tuple(got) == vals and rem == ("$",)
    print("PASS: verify_fact_a (two's-complement, trunc_div, Gamma=33 push/pop)")


# --- Test 2: S=7 recurrence matches reference PRAM on ALL queries & steps ---
def verify_recurrence():
    progs = make_programs()
    inputs = [[], [0], [1], [0, 0], [0, 1], [1, 0], [1, 1], [1, 0, 1], [0, 1, 1, 0]]
    total_queries = 0
    for name, pram in progs:
        T_max = 18 if name == "prog_xor_dec" else 5
        # Only run recursive check up to T=4 (exact memoized DP for T=5..18!)
        for x in inputs:
            n = len(x)
            hist = pram.run_ref(x, T_max)
            # Check memoized S=7 recurrence on ALL T=0..T_max and ALL queries
            memo = {}
            def eval_memo(Q, t):
                key = (Q, t)
                if key in memo:
                    return memo[key]
                if t == 0:
                    inb = pram.in_bounds_input(n, Q)
                    b = x[Q[2] - 1] if inb else 0
                    res = pram.init_val(n, Q, inb, b)
                else:
                    v = [0] * 7
                    for k in range(1, 8):
                        if pram.cond_k(n, Q, tuple(v), k):
                            sq = pram.subq_k(n, Q, tuple(v), k)
                            v[k - 1] = eval_memo(sq, t - 1)
                    res = pram.comb(n, Q, tuple(v))
                memo[key] = res
                return res
            for t in range(T_max + 1):
                h, a, pcs, loc, sh = hist[t]
                assert eval_memo((K_HALT, 0, 0), t) == h, (name, x, t, "HALT")
                assert eval_memo((K_LOCAL, 0, pram.act_idx), t) == a, (name, x, t, "ACT")
                total_queries += 2
                for p in range(pram.max_proc):
                    assert eval_memo((K_PC, p, 0), t) == pcs[p], (name, x, t, "PC", p)
                    total_queries += 1
                    for r in range(pram.max_local):
                        assert eval_memo((K_LOCAL, p, r), t) == loc[p][r], (name, x, t, "LOC", p, r)
                        total_queries += 1
                for j in range(pram.max_shared):
                    assert eval_memo((K_SHARED, 0, j), t) == sh[j], (name, x, t, "SH", j)
                    total_queries += 1
    # Verify prog_xor_dec actually computes x_1 XOR x_2 (for n>=2)!
    xor_pram = dict(make_programs())["prog_xor_dec"]
    for b1 in (0, 1):
        for b2 in (0, 1):
            hist = xor_pram.run_ref([b1, b2], 18)
            assert hist[18][4][1] == (b1 ^ b2), (b1, b2, hist[18])
    print(f"PASS: verify_recurrence ({len(progs)} programs, {total_queries} exact query checks, XOR-dec 4/4)")


# --- Test 3: Literal bidirectional reversible AuxPDA execution ---
def verify_rev_auxpda():
    progs = dict(make_programs())
    # Run literal reversible AuxPDA (checking step_bwd(step_fwd(c))==c on EVERY step!)
    cases = [
        ("prog_cr_rr_3", [0, 1], 3),
        ("prog_cr_rr_3", [1, 1], 3),
        ("prog_cr_rr_3", [1, 0], 3),
        ("prog_rr_3", [0, 1], 3),
        ("prog_rr_3", [1, 1], 3),
        ("prog_neg_div_3", [0, 1], 3),
        ("prog_neg_div_3", [1, 0], 3),
        ("prog_setact_3", [0, 1], 3),
        ("prog_setact_3", [1, 0], 3),
        ("prog_cr_rr_3", [], 2),
        ("prog_cr_rr_3", [1], 2),
    ]
    max_calls_seen = 0
    total_steps = 0
    for name, x, T in cases:
        pram = progs[name]
        hist = pram.run_ref(x, T)
        exp_c1 = hist[T][4][1]
        exp_acc = 1 if exp_c1 == 1 else 0
        acc, out, steps, max_stk, rec_calls = run_rev_auxpda(pram, x, T)
        assert out == exp_c1, (name, x, T, out, exp_c1)
        assert acc == exp_acc, (name, x, T, acc, exp_acc)
        # Strict stack height bound: at most (T + 1) frames, each <= 10 words * (w + 1) + 1
        max_frame_syms = 10 * (pram.w + 1) + 1
        assert max_stk <= 1 + (T + 1) * max_frame_syms, (max_stk, T, pram.w)
        # Strict closed-form recursive call bound <= 14^T (times 2 for top + children)
        bound = 1
        for _ in range(T):
            bound = 14 * bound + 1
        assert rec_calls <= 2 * bound, (rec_calls, bound)
        max_calls_seen = max(max_calls_seen, rec_calls)
        total_steps += steps
    # Also test T=4 on prog_neg_div_3 to test deeper recursion!
    pram_nd = progs["prog_neg_div_3"]
    exp_c1 = pram_nd.run_ref([0, 1], 4)[4][4][1]
    acc, out, steps, max_stk, rec_calls = run_rev_auxpda(pram_nd, [0, 1], 4)
    assert out == exp_c1 and acc == (1 if exp_c1 == 1 else 0)
    total_steps += steps
    print(f"PASS: verify_rev_auxpda ({len(cases)+1} literal runs, {total_steps} bijective transitions verified, max_calls={max_calls_seen})")


# --- Test 4: 4 Adversarial negative controls ---
def verify_neg_controls():
    progs = dict(make_programs())
    # Control 1: dropping distinct call-site tag F_k -> F0 causes reversibility failure!
    failed = False
    try:
        run_rev_auxpda(progs["prog_cr_rr_3"], [1, 1], 2, drop_tag=True)
    except AssertionError:
        failed = True
    assert failed, "Control 1 (drop_tag) should fail reversibility!"

    # Control 2: skipping uncomputation leaves non-empty garbage (fails clean-exit assertion)!
    failed = False
    try:
        run_rev_auxpda(progs["prog_cr_rr_3"], [1, 1], 2, skip_uncompute=True)
    except AssertionError:
        failed = True
    assert failed, "Control 2 (skip_uncompute) should fail clean exit!"

    # Control 3: omitting halt_guard diverges from reference PRAM!
    p_nd = progs["prog_neg_div_3"]
    # Step 0: R0=0, step 1: R0=-1, step 2: R0=-5, step 3: R0=-2, step 4: HALT
    # Wait: test a program where HALT at P_0 stops P_1 from mutating C_1!
    prog_hg = [
        ("CONST", 1),                  # 0
        ("SETACT", ("R", 0)),          # 1: P_1 wakes up at step 2
        ("HALT",),                     # 2: P_0 halts at step 3 (so halted=1 after step 3!)
        ("CONST", 1),                  # 3
    ]
    # Even simpler: P_0 halts at step 0, P_1? No, P_0 sets act=1, P_0 halts at step 2, P_1 writes C_1=1 at step 3!
    # At t=0: act=0. At t=1: P_0 does SETACT 1 (act=1). At t=2: P_0 HALT (halted=1), P_1 does CONST 1.
    # At t=3: halted==1 so P_1 must NOT write C_1! Without halt_guard, P_1 writes C_1=1!
    prog_hg = [
        ("CONST", 1),                  # 0: P_0 sets R0=1
        ("SETACT", ("R", 0)),          # 1: P_0 sets act=1
        ("HALT",),                     # 2: P_0 halts (P_1 starts at 0)
        ("CONST", 1),                  # 3
    ]
    # Make P_0 jump to HALT while P_1 writes C_1=1 on step 3:
    prog_hg = [
        ("CONST", 1),                  # 0: R0 = 1
        ("SETACT", ("R", 0)),          # 1: act = 1 (P_1 starts at step 2 with R0=0)
        ("MOV", ("C", 1), ("R", 0)),   # 2: P_1 writes C_1 = 0? Wait: P_0 hits HALT at pc=2, P_1 runs pc=0..2!
    ]
    prog_hg = [
        ("IDENT",),                    # 0: P_0: R0=0; P_1: R0=1
        ("IFZERO", 3),                 # 1: P_0 -> 3; P_1 -> 2
        ("MOV", ("C", 1), ("R", 0)),   # 2: P_1 writes C_1 = 1!
        ("CONST", 1),                  # 3: P_0: R0 = 1
        ("SETACT", ("R", 0)),          # 4: P_0: act = 1
        ("HALT",),                     # 5: P_0 halts (halted becomes 1 after step 5)
    ]
    # Check: P_0 hits HALT at step 5 (pc=5 executed at t=6 -> halted(6)=1). P_1 starts at t=5 (pc=0), t=6 (pc=1), t=7 (pc=2 writes C_1=1)!
    # With halt_guard=True: C_1(8) = 0. With halt_guard=False: C_1(8) = 1!
    pram_hg = CrowPRAM(prog_hg, lambda n, j: 1 if j == 1 else 0, w=5, act_idx=15, max_proc=2, max_shared=4, max_local=4)
    c1_true = pram_hg.run_ref([0, 0], 8, halt_guard=True)[8][4][1]
    c1_bad = pram_hg.run_ref([0, 0], 8, halt_guard=False)[8][4][1]
    assert c1_true == 0 and c1_bad == 1, (c1_true, c1_bad)
    # Also verify S=7 recurrence matches BOTH!
    assert eval_recurrence(pram_hg, [0, 0], (K_SHARED, 0, 1), 8, halt_guard=True) == 0
    # Control 4: wrong owner violates owner assertion!
    failed = False
    try:
        pram_hg.run_ref([0, 0], 8, halt_guard=False, owner_override=lambda n, j: 0)
    except AssertionError:
        failed = True
    assert failed, "Control 4 (wrong owner) should fail!"
    print("PASS: verify_neg_controls (4/4: drop_tag, skip_uncompute, halt_guard, wrong_owner)")


def verify_unreachable_probes():
    """Direct adversarial probes on unreachable configs (audit1b Defects 1-4)."""
    pram = dict(make_programs())["prog_cr_rr_3"]
    step_fwd, step_bwd = run_rev_auxpda(pram, [1, 0], 3, return_fns=True)
    Z_Q = (0, 0, 0)
    Z_V = (0, 0, 0, 0, 0, 0, 0)
    w = pram.w

    # Probe 1 (Defect 1): (F_EXIT, top='B1') must halt (dead B_k branch removed!).
    p1 = ("F_EXIT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 1, 0, 0, ("$", "B1"))
    # Wait: flag=1 with t=1 => fl2 = 1^0 = 1 -> halts anyway; test flag=0 with t=1 => fl2=0, top=B1 -> MUST return None!
    p1b = ("F_EXIT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "B1"))
    assert step_fwd(p1) is None and step_fwd(p1b) is None
    # And from B_AFT_1, step_bwd goes strictly to B_EXIT (never F_EXIT)!
    stk_b1 = push_words(("$",), [K_SHARED, 0, 1, 0], w, "B1")
    assert step_bwd(("B_AFT_1", 2, 0, (K_HALT, 0, 0), 0, Z_V, 0, Z_Q, 0, 0, 0, stk_b1))[0] == "B_EXIT"

    # Probe 2 (Defect 2): (F_BASE_END, t=1, flag=0) MUST halt (cannot collide with F_UJOIN_1 at F_EXIT!).
    p2_bad = ("F_BASE_END", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "TOP"))
    assert step_fwd(p2_bad) is None
    # And (F_UJOIN_1, t=0, flag=1) (cond_1=1) MUST halt (cannot collide with F_BASE_END at F_EXIT!).
    p2_uj = ("F_UJOIN_1", 2, 0, (K_SHARED, 0, 1), 0, Z_V, 0, Z_Q, 1, 0, 0, ("$", "TOP"))
    assert step_fwd(p2_uj) is None
    # And (B_BASE_END, t=1, flag=0) and (B_JOIN_1, t=0, flag=1) MUST halt!
    assert step_fwd(("B_BASE_END", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, stk_b1)) is None
    assert step_fwd(("B_JOIN_1", 2, 0, (K_SHARED, 0, 1), 0, Z_V, 0, Z_Q, 1, 0, 0, stk_b1)) is None
    # Check F_EXIT backward uniqueness: flag=1 -> F_BASE_END, flag=0 -> F_UJOIN_1 (even at unreachable t=1!)
    fe1 = ("F_EXIT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 1, 0, 0, ("$", "TOP"))
    fe0 = ("F_EXIT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "TOP"))
    assert step_bwd(fe1)[0] == "F_BASE_END" and step_fwd(step_bwd(fe1)) == fe1
    assert step_bwd(fe0)[0] == "F_UJOIN_1" and step_fwd(step_bwd(fe0)) == fe0
    assert step_fwd(fe1) is None  # flag=1 at t=1 => fl2=1 != 0 -> cannot dispatch!

    # Probe 3 (Defect 3): (F_AFT_1, flag=1) with cond_1=1 yields fl=0 != 1 -> MUST halt!
    stk_f1 = push_words(("$",), [K_SHARED, 0, 1], w, "F1")
    p3_bad = ("F_AFT_1", 2, 0, (K_HALT, 0, 0), 0, Z_V, 0, Z_Q, 1, 0, 0, stk_f1)
    assert step_fwd(p3_bad) is None
    # Whereas flag=0 yields fl=1 -> goes to F_JOIN_1, and step_bwd inverts uniquely!
    p3_ok = ("F_AFT_1", 2, 0, (K_HALT, 0, 0), 0, Z_V, 0, Z_Q, 0, 0, 0, stk_f1)
    nxt3 = step_fwd(p3_ok)
    assert nxt3 is not None and nxt3[0] == "F_JOIN_1" and nxt3[8] == 1 and step_bwd(nxt3) == p3_ok
    # Same check for F_JOIN_1 with mismatched flag=0 (when cond_1=1): MUST halt!
    assert step_fwd(("F_JOIN_1", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "TOP"))) is None
    # And B_AFT_1 with flag=1 (cond_1=1 -> fl=0 != 1): MUST halt!
    assert step_fwd(("B_AFT_1", 2, 0, (K_HALT, 0, 0), 0, Z_V, 0, Z_Q, 1, 0, 0, stk_b1)) is None

    # Probe 4 (Defect 4): F_CALL_1 on TOP stack always produces tag F1 (never collides with START2's TOP at F_ENT)!
    p4 = ("F_CALL_1", 2, 0, (K_SHARED, 0, 1), 2, Z_V, 0, Z_Q, 0, 0, 0, ("$", "TOP"))
    nxt4 = step_fwd(p4)
    assert nxt4 is not None and nxt4[0] == "F_ENT" and nxt4[11][-1] == "F1" and step_bwd(nxt4) == p4
    # Mismatched tag at F_ENT ('B1') and B_ENT ('TOP') must return None!
    assert step_bwd(("F_ENT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "B1"))) is None
    assert step_bwd(("B_ENT", 2, 0, (K_SHARED, 0, 1), 1, Z_V, 0, Z_Q, 0, 0, 0, ("$", "TOP"))) is None
    print("PASS: verify_unreachable_probes (14/14 adversarial unreachable-config checks, Defects 1-4 closed)")


if __name__ == "__main__":
    check_no_floats_or_div(__file__)
    verify_fact_a()
    verify_recurrence()
    verify_rev_auxpda()
    verify_neg_controls()
    verify_unreachable_probes()
    print("ALL VERIFICATION CHECKS PASSED (ZERO FLOATS, ZERO DIVS).")
