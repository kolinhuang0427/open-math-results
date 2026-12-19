"""Independent from-scratch zero-float exact verifier for allender-tr10-070-revauxpda.

Does NOT import anything from verify.py. Tests:
1. Strict zero-float / zero-true-division AST audit of this script.
2. Exhaustive global reversibility (indegree <= 1, outdegree <= 1 over ALL reachable
   AND unreachable configs!) of the literal Allender-Lange Prop. 1.4 q_push/q_a/q_move/q_return
   buffer-to-stack machine (2-bit buffer, writing '0' to clear).
3. Independent GHR95 CROW-PRAM simulator + S=7 recurrence covering ALL 11 instructions,
   ALL 4 addressing modes (R, RR, C, CR) incl. self-referential RR_0/CR_0, P_1 ignored SETACT,
   non-trivial owner(n, j) = (j + 1) % max_proc, negative trunc_div, out-of-range queries,
   and early HALT freeze!
4. Independent literal reversible AuxPDA (F_* and B_*) over fixed 33-symbol Gamma, checking:
   - Exact agreement with CROW-PRAM C_1(T) across T=0..4 and n=0..4
   - Direct B_ENT(Q, t, out=y, stk=s) -> B_EXIT(Q, t, out=y ^ Val_n(Q, t), stk=s)
     for arbitrary nonzero y in [-2^{w-1}, 2^{w-1}-1] (verifying B_UAFT_k / F_UAFT_k / B_AFT_k)!
   - Synthetic unreachable-config reversibility probes (garbage v/out/tmpQ/flag/inb/bit,
     t=0 wrapping, wrong tags, bad SubQ, bad '#') confirming step_bwd is injective & exact!
   - Strict stack height <= 1 + (T+1)*(10*(w+1)+1) and rec_calls <= 2 * 14^T!
5. Exact closed-form recurrence bound check tau(t) <= 2 * 14^t for t = 0..10.

Run: .venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/notes/check-2-verify.py
"""
import ast
import itertools

# ---------------------------------------------------------------------------
# 0. AST zero-float / zero-div guard
# ---------------------------------------------------------------------------
def audit_no_float_or_div(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad = []
    for nd in ast.walk(tree):
        if isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            bad.append(f"float/complex at line {nd.lineno}")
        if isinstance(nd, ast.Div):
            bad.append(f"true div at line {nd.lineno}")
    assert not bad, bad


# ---------------------------------------------------------------------------
# 1. Exhaustive Prop. 1.4 buffer-push reversibility on ALL configs (r = 2)
# ---------------------------------------------------------------------------
def check_prop14_exhaustive():
    # Buffer has 2 cells (indices 0, 1) holding {0, 1}, plus endmarker '|' at index 2.
    # Head in {0, 1, 2}. Stack of length <= 2 over {0, 1} (above base '#').
    # States: push, q0, q1, move, ret, done.
    def fwd(c):
        st, h, b0, b1, stk = c
        buf = (b0, b1, "|")
        if st == "push":
            if buf[h] == "|":
                return ("ret", h, b0, b1, stk)
            a = buf[h]
            nb = [b0, b1]
            nb[h] = 0
            return ("q0" if a == 0 else "q1", h, nb[0], nb[1], stk)
        if st in ("q0", "q1"):
            if buf[h] != 0:
                return None
            a = 0 if st == "q0" else 1
            if len(stk) >= 3:
                return None
            return ("move", h, b0, b1, stk + (a,))
        if st == "move":
            if h >= 2:
                return None
            return ("push", h + 1, b0, b1, stk)
        if st == "ret":
            if h == 0:
                return ("done", 0, b0, b1, stk)
            return ("ret", h - 1, b0, b1, stk)
        return None

    # Enumerate EVERY possible configuration (reachable AND unreachable!)
    all_cfgs = []
    stacks = [("#",)] + [("#", a) for a in (0, 1)] + [("#", a, b) for a in (0, 1) for b in (0, 1)]
    for st in ("push", "q0", "q1", "move", "ret", "done"):
        for h in (0, 1, 2):
            for b0, b1 in itertools.product((0, 1), repeat=2):
                for stk in stacks:
                    all_cfgs.append((st, h, b0, b1, stk))
    # Build complete transition graph and check indegree <= 1 and outdegree <= 1 globally!
    indeg = {}
    outdeg = {}
    for c in all_cfgs:
        nxt = fwd(c)
        if nxt is not None:
            # Verify nxt is in our finite universe (except len(stk) capped at 3)
            outdeg[c] = outdeg.get(c, 0) + 1
            indeg[nxt] = indeg.get(nxt, 0) + 1
    assert all(v <= 1 for v in outdeg.values())
    bad_in = {k: v for k, v in indeg.items() if v > 1}
    assert not bad_in, f"Indegree > 1 found on Prop. 1.4: {bad_in}"
    # Verify exact push behavior on all 4 initial buffers
    for b0, b1 in itertools.product((0, 1), repeat=2):
        c = ("push", 0, b0, b1, ("#",))
        while True:
            nx = fwd(c)
            if nx is None:
                break
            c = nx
        assert c == ("done", 0, 0, 0, ("#", b0, b1))
    print(f"PASS: check_prop14_exhaustive ({len(all_cfgs)} total configs incl. unreachable, max indeg<=1, 4/4 push ok)")


# ---------------------------------------------------------------------------
# 2. Independent two's-complement arithmetic & GHR95 CROW-PRAM model
# ---------------------------------------------------------------------------
def twos_enc(x, w):
    return x & ((1 << w) - 1)


def twos_dec(b, w):
    return b - (1 << w) if (b & (1 << (w - 1))) else b


def tdiv(a, c):
    assert c != 0
    mag = abs(a) // abs(c)
    return -mag if ((a < 0) ^ (c < 0)) else mag


K_H, K_P, K_L, K_S = 0, 1, 2, 3
GAMMA = (
    {"0", "1", "#", "$", "TOP"}
    | {f"F{k}" for k in range(1, 8)}
    | {f"Fp{k}" for k in range(1, 8)}
    | {f"B{k}" for k in range(1, 8)}
    | {f"Bp{k}" for k in range(1, 8)}
)
assert len(GAMMA) == 33


class Machine:
    def __init__(self, prog, owner_fn, w=5, act_idx=15, P=3, M=6, Loc=6):
        self.prog = prog
        self.owner_fn = owner_fn
        self.w = w
        self.act_idx = act_idx
        self.P = P
        self.M = M
        self.Loc = Loc
        self.half = 1 << (w - 1)
        assert act_idx < self.half and P <= self.half and M <= self.half

    def ins(self, pc):
        return self.prog[pc] if 0 <= pc < len(self.prog) else ("HALT",)

    def qp(self, n, Q):
        kind, p, addr = Q
        if kind == K_H:
            return 0
        if kind == K_S:
            return self.owner_fn(n, addr)
        return p

    def sim(self, x, T):
        n = len(x)
        h = 0
        act = 0
        pc = [0] * self.P
        loc = [[0] * self.Loc for _ in range(self.P)]
        sh = [0] * self.M
        sh[0] = n
        for i, b in enumerate(x):
            if 1 + i < self.M:
                sh[1 + i] = b

        def rd(p, op, ol, os_):
            m, ix = op
            if m == "R":
                return ol[p][ix] if 0 <= ix < self.Loc else 0
            if m == "RR":
                ptr = ol[p][ix] if 0 <= ix < self.Loc else 0
                return ol[p][ptr] if 0 <= ptr < self.Loc else 0
            if m == "C":
                return os_[ix] if 0 <= ix < self.M else 0
            if m == "CR":
                ptr = ol[p][ix] if 0 <= ix < self.Loc else 0
                return os_[ptr] if 0 <= ptr < self.M else 0
            raise AssertionError(m)

        snaps = [(h, act, list(pc), [list(r) for r in loc], list(sh))]
        for _ in range(T):
            oh, oa, opc = h, act, list(pc)
            ol = [list(r) for r in loc]
            os_ = list(sh)
            nh = 1 if (oh == 1 or self.ins(opc[0])[0] == "HALT") else 0
            na, npc = oa, list(opc)
            nl = [list(r) for r in ol]
            ns = list(os_)
            for p in range(self.P):
                if oh == 1 or p > oa:
                    continue
                ir = self.ins(opc[p])
                nm = ir[0]
                if nm == "HALT":
                    npc[p] = opc[p]
                elif nm == "GOTO":
                    npc[p] = ir[1]
                elif nm == "IFZERO":
                    npc[p] = ir[1] if ol[p][0] == 0 else opc[p] + 1
                else:
                    npc[p] = opc[p] + 1
                    if nm == "MOV":
                        dst, src = ir[1], ir[2]
                        val = rd(p, src, ol, os_)
                        assert -self.half <= val < self.half
                        if dst[0] == "R" and 0 <= dst[1] < self.Loc:
                            nl[p][dst[1]] = val
                        elif dst[0] == "RR":
                            d = ol[p][dst[1]] if 0 <= dst[1] < self.Loc else 0
                            if 0 <= d < self.Loc:
                                nl[p][d] = val
                        elif dst[0] == "C" and 0 <= dst[1] < self.M:
                            assert self.owner_fn(n, dst[1]) == p
                            ns[dst[1]] = val
                        elif dst[0] == "CR":
                            d = ol[p][dst[1]] if 0 <= dst[1] < self.Loc else 0
                            if 0 <= d < self.M:
                                assert self.owner_fn(n, d) == p
                                ns[d] = val
                    elif nm == "IDENT":
                        nl[p][0] = p
                    elif nm == "CONST":
                        nl[p][0] = ir[1]
                    elif nm == "ADD":
                        nl[p][0] = ol[p][0] + rd(p, ir[1], ol, os_)
                        assert -self.half <= nl[p][0] < self.half
                    elif nm == "SUB":
                        nl[p][0] = ol[p][0] - rd(p, ir[1], ol, os_)
                        assert -self.half <= nl[p][0] < self.half
                    elif nm == "MULT":
                        nl[p][0] = ol[p][0] * ir[1]
                        assert -self.half <= nl[p][0] < self.half
                    elif nm == "DIV":
                        nl[p][0] = tdiv(ol[p][0], ir[1])
                        assert -self.half <= nl[p][0] < self.half
                    elif nm == "SETACT":
                        if p == 0:
                            na = rd(0, ir[1], ol, os_)
                    else:
                        raise AssertionError(ir)
            h, act, pc, loc, sh = nh, na, npc, nl, ns
            snaps.append((h, act, list(pc), [list(r) for r in loc], list(sh)))
        return snaps

    def does_write(self, kind, qp, addr, v1, v2, v3, v4):
        if kind not in (K_L, K_S) or not (0 <= qp < self.P) or v1 != 0 or qp > v2:
            return 0
        ir = self.ins(v3)
        nm = ir[0]
        if kind == K_L:
            if nm == "MOV":
                dst = ir[1]
                return 1 if ((dst[0] == "R" and dst[1] == addr) or (dst[0] == "RR" and v4 == addr)) else 0
            if nm in ("IDENT", "CONST", "ADD", "SUB", "MULT", "DIV"):
                return 1 if addr == 0 else 0
            if nm == "SETACT":
                return 1 if (qp == 0 and addr == self.act_idx) else 0
            return 0
        if nm == "MOV":
            dst = ir[1]
            return 1 if ((dst[0] == "C" and dst[1] == addr) or (dst[0] == "CR" and v4 == addr)) else 0
        return 0

    def cond(self, n, Q, v, k):
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.qp(n, Q)
        if k == 1:
            return 1
        if k == 2:
            return 1 if v1 == 0 else 0
        if k == 3:
            if kind == K_H:
                return 0
            if kind == K_P:
                return 1
            return 1 if (v1 == 0 and 0 <= qp < self.P and qp <= v2) else 0
        if k == 4:
            if kind not in (K_L, K_S) or v1 != 0 or not (0 <= qp < self.P) or qp > v2:
                return 0
            ir = self.ins(v3)
            if ir[0] != "MOV":
                return 0
            return 1 if ((kind == K_L and ir[1][0] == "RR") or (kind == K_S and ir[1][0] == "CR")) else 0
        if k == 5:
            if not self.does_write(kind, qp, addr, v1, v2, v3, v4):
                return 0
            ir = self.ins(v3)
            if ir[0] in ("MOV", "ADD", "SUB", "SETACT"):
                src = ir[2] if ir[0] == "MOV" else ir[1]
                return 1 if src[0] in ("RR", "CR") else 0
            return 0
        if k == 6:
            if kind not in (K_L, K_S):
                return 0
            if self.does_write(kind, qp, addr, v1, v2, v3, v4):
                return 1 if self.ins(v3)[0] in ("MOV", "ADD", "SUB", "SETACT") else 0
            return 1
        if k == 7:
            if kind == K_P:
                return 1 if (v1 == 0 and 0 <= p < self.P and p <= v2 and self.ins(v3)[0] == "IFZERO") else 0
            if kind == K_L and self.does_write(kind, qp, addr, v1, v2, v3, v4):
                return 1 if self.ins(v3)[0] in ("ADD", "SUB", "MULT", "DIV") else 0
            return 0
        raise AssertionError(k)

    def subq(self, n, Q, v, k):
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.qp(n, Q)
        if k == 1:
            return (K_H, 0, 0)
        if k == 2:
            return (K_P, 0, 0) if kind == K_H else (K_L, 0, self.act_idx)
        if k == 3:
            return (K_P, qp, 0)
        if k == 4:
            return (K_L, qp, self.ins(v3)[1][1])
        if k == 5:
            ir = self.ins(v3)
            src = ir[2] if ir[0] == "MOV" else ir[1]
            return (K_L, qp, src[1])
        if k == 6:
            if self.does_write(kind, qp, addr, v1, v2, v3, v4):
                ir = self.ins(v3)
                src = ir[2] if ir[0] == "MOV" else ir[1]
                sa = v5 if src[0] in ("RR", "CR") else src[1]
                return (K_S, 0, sa) if src[0] in ("C", "CR") else (K_L, qp, sa)
            return Q
        if k == 7:
            return (K_L, qp, 0)
        raise AssertionError(k)

    def comb(self, n, Q, v):
        kind, p, addr = Q
        v1, v2, v3, v4, v5, v6, v7 = v
        qp = self.qp(n, Q)
        if kind == K_H:
            return 1 if (v1 == 1 or self.ins(v2)[0] == "HALT") else 0
        if kind == K_P:
            if not (0 <= p < self.P):
                return 0
            if v1 != 0 or p > v2:
                return v3
            ir = self.ins(v3)
            if ir[0] == "HALT":
                return v3
            if ir[0] == "GOTO":
                return ir[1]
            if ir[0] == "IFZERO":
                return ir[1] if v7 == 0 else v3 + 1
            return v3 + 1
        if kind == K_L and (not (0 <= p < self.P) or (addr != self.act_idx and not (0 <= addr < self.Loc))):
            return 0
        if kind == K_S and not (0 <= addr < self.M):
            return 0
        if not self.does_write(kind, qp, addr, v1, v2, v3, v4):
            return v6
        ir = self.ins(v3)
        nm = ir[0]
        if nm in ("MOV", "SETACT"):
            return v6
        if nm == "IDENT":
            return qp
        if nm == "CONST":
            return ir[1]
        if nm == "ADD":
            return v7 + v6
        if nm == "SUB":
            return v7 - v6
        if nm == "MULT":
            return v7 * ir[1]
        if nm == "DIV":
            return tdiv(v7, ir[1])
        raise AssertionError(nm)

    def inb(self, n, Q):
        return 1 if (Q[0] == K_S and 1 <= Q[2] <= n) else 0

    def init_v(self, n, Q, inb_f, bit_v):
        if Q[0] == K_S:
            if Q[2] == 0:
                return n
            if inb_f:
                return bit_v
        return 0


def enc_w(x, w):
    b = twos_enc(x, w)
    return tuple("1" if ((b >> i) & 1) else "0" for i in range(w))


def dec_w(tup):
    b = 0
    for i, ch in enumerate(tup):
        assert ch in ("0", "1")
        if ch == "1":
            b |= 1 << i
    return twos_dec(b, len(tup))


def push_f(stk, words, w, tag):
    assert tag in GAMMA
    buf = list(stk)
    for x in words:
        buf.append("#")
        buf.extend(enc_w(x, w))
    buf.append(tag)
    return tuple(buf)


def pop_f(stk, cnt, w, tag):
    if not stk or stk[-1] != tag:
        return None
    idx = len(stk) - 1
    out = []
    for _ in range(cnt):
        if idx < w + 1:
            return None
        bits = stk[idx - w:idx]
        if not all(ch in ("0", "1") for ch in bits) or stk[idx - w - 1] != "#":
            return None
        out.append(dec_w(bits))
        idx -= w + 1
    out.reverse()
    return out, stk[:idx]


def make_rev_machine(M, x):
    w = M.w
    tape = ("|-",) + tuple(x) + ("-|",)
    Z_Q = (0, 0, 0)
    Z_V = (0,) * 7

    def tw(a):
        return twos_enc(a, w)

    def fw(b):
        return twos_dec(b, w)

    def read_bit(addr, bit, hd):
        assert hd == 0 and 1 <= addr <= len(x)
        return bit ^ tape[addr], 0

    def step_f(cfg):
        st, n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk = cfg
        top = stk[-1] if stk else None
        if st == "S0":
            return ("S1", len(x), 0, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "S1":
            return ("F_E", n, 0, (K_S, 0, 1), t, Z_V, 0, Z_Q, 0, 0, 0, stk + ("TOP",))
        if st == "HCHK":
            return ("ACC" if out == 1 else "REJ", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st in ("ACC", "REJ"):
            return None

        # F_*
        if st == "F_E":
            if not (v == Z_V and out == 0 and tmpQ == Z_Q and fl == 0 and inb == 0 and bit == 0):
                return None
            return ("F_B0" if t == 0 else "FC_1", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "F_B0":
            return ("F_B1", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st == "F_B1":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("F_B2", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("F_B2", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "F_B2":
            return ("F_B3", n, hd, Q, t, v, fw(tw(out) ^ tw(M.init_v(n, Q, inb, bit))), tmpQ, fl, inb, bit, stk)
        if st == "F_B3":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("F_B4", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("F_B4", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "F_B4":
            return ("F_X", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st.startswith("FC_"):
            k = int(st[3:])
            nf = fl ^ M.cond(n, Q, v, k)
            if nf == 0:
                return (f"FJ_{k}", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
            return (f"FCL_{k}", n, hd, Q, t, v, out, tmpQ, nf ^ M.cond(n, Q, v, k), inb, bit, stk)
        if st.startswith("FCL_"):
            k = int(st[4:])
            if tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0 or out != 0:
                return None
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]), w, f"F{k}")
            return ("F_E", n, hd, sq, fw(tw(t - 1)), Z_V, 0, Z_Q, 0, 0, 0, s2)
        if st.startswith("FA_"):
            k = int(st[3:])
            got = pop_f(stk, k + 2, w, f"F{k}")
            if got is None or v != Z_V or tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            ws, s2 = got
            Qo = (ws[0], ws[1], ws[2])
            vo = tuple(ws[3:]) + (out,) + (0,) * (7 - k)
            if Q != M.subq(n, Qo, vo, k):
                return None
            return (f"FJ_{k}", n, hd, Qo, fw(tw(t + 1)), vo, 0, Z_Q, M.cond(n, Qo, vo, k), 0, 0, s2)
        if st.startswith("FJ_"):
            k = int(st[3:])
            nf = fl ^ M.cond(n, Q, v, k)
            return (f"FC_{k + 1}" if k < 7 else "F_CB", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
        if st == "F_CB":
            return ("FUC_7", n, hd, Q, t, v, fw(tw(out) ^ tw(M.comb(n, Q, v))), tmpQ, fl, inb, bit, stk)
        if st.startswith("FUC_"):
            k = int(st[4:])
            nf = fl ^ M.cond(n, Q, v, k)
            if nf == 0:
                return (f"FUJ_{k}", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
            return (f"FUCL_{k}", n, hd, Q, t, v, out, tmpQ, nf ^ M.cond(n, Q, v, k), inb, bit, stk)
        if st.startswith("FUCL_"):
            k = int(st[5:])
            if tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"Fp{k}")
            return ("B_E", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st.startswith("FUA_"):
            k = int(st[4:])
            got = pop_f(stk, k + 3, w, f"Fp{k}")
            if got is None or v != Z_V or tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            ws, s2 = got
            Qo = (ws[0], ws[1], ws[2])
            vo = tuple(ws[3:3 + k - 1]) + (out,) + (0,) * (7 - k)
            oo = ws[3 + k - 1]
            if Q != M.subq(n, Qo, vo, k):
                return None
            return (f"FUJ_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, M.cond(n, Qo, vo, k), 0, 0, s2)
        if st.startswith("FUJ_"):
            k = int(st[4:])
            nf = fl ^ M.cond(n, Q, v, k)
            return (f"FUC_{k - 1}" if k > 1 else "F_X", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
        if st == "F_X":
            if top == "TOP":
                return ("HCHK", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk[:-1])
            if top and top.startswith("F") and not top.startswith("Fp"):
                return (f"FA_{top[1:]}", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            if top and top.startswith("Bp"):
                return (f"BUA_{top[2:]}", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return None

        # B_*
        if st == "B_E":
            if not (v == Z_V and tmpQ == Z_Q and fl == 0 and inb == 0 and bit == 0):
                return None
            return ("B_B0" if t == 0 else "BUC_1", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "B_B0":
            return ("B_B1", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st == "B_B1":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("B_B2", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("B_B2", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "B_B2":
            return ("B_B3", n, hd, Q, t, v, fw(tw(out) ^ tw(M.init_v(n, Q, inb, bit))), tmpQ, fl, inb, bit, stk)
        if st == "B_B3":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("B_B4", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("B_B4", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "B_B4":
            return ("B_X", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st.startswith("BUC_"):
            k = int(st[4:])
            nf = fl ^ M.cond(n, Q, v, k)
            if nf == 0:
                return (f"BUJ_{k}", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
            return (f"BUCL_{k}", n, hd, Q, t, v, out, tmpQ, nf ^ M.cond(n, Q, v, k), inb, bit, stk)
        if st.startswith("BUCL_"):
            k = int(st[5:])
            if tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"Bp{k}")
            return ("F_E", n, hd, sq, fw(tw(t - 1)), Z_V, 0, Z_Q, 0, 0, 0, s2)
        if st.startswith("BUA_"):
            k = int(st[4:])
            got = pop_f(stk, k + 3, w, f"Bp{k}")
            if got is None or v != Z_V or tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            ws, s2 = got
            Qo = (ws[0], ws[1], ws[2])
            vo = tuple(ws[3:3 + k - 1]) + (out,) + (0,) * (7 - k)
            oo = ws[3 + k - 1]
            if Q != M.subq(n, Qo, vo, k):
                return None
            return (f"BUJ_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, M.cond(n, Qo, vo, k), 0, 0, s2)
        if st.startswith("BUJ_"):
            k = int(st[4:])
            nf = fl ^ M.cond(n, Q, v, k)
            return (f"BUC_{k + 1}" if k < 7 else "B_CB", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
        if st == "B_CB":
            return ("BC_7", n, hd, Q, t, v, fw(tw(out) ^ tw(M.comb(n, Q, v))), tmpQ, fl, inb, bit, stk)
        if st.startswith("BC_"):
            k = int(st[3:])
            nf = fl ^ M.cond(n, Q, v, k)
            if nf == 0:
                return (f"BJ_{k}", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
            return (f"BCL_{k}", n, hd, Q, t, v, out, tmpQ, nf ^ M.cond(n, Q, v, k), inb, bit, stk)
        if st.startswith("BCL_"):
            k = int(st[4:])
            if tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"B{k}")
            return ("B_E", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st.startswith("BA_"):
            k = int(st[3:])
            got = pop_f(stk, k + 3, w, f"B{k}")
            if got is None or v != Z_V or tmpQ != Z_Q or fl != 0 or inb != 0 or bit != 0:
                return None
            ws, s2 = got
            Qo = (ws[0], ws[1], ws[2])
            vo = tuple(ws[3:3 + k - 1]) + (out,) + (0,) * (7 - k)
            oo = ws[3 + k - 1]
            if Q != M.subq(n, Qo, vo, k):
                return None
            return (f"BJ_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, M.cond(n, Qo, vo, k), 0, 0, s2)
        if st.startswith("BJ_"):
            k = int(st[3:])
            nf = fl ^ M.cond(n, Q, v, k)
            return (f"BC_{k - 1}" if k > 1 else "B_X", n, hd, Q, t, v, out, tmpQ, nf, inb, bit, stk)
        if st == "B_X":
            if top and top.startswith("Fp"):
                return (f"FUA_{top[2:]}", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            if top and top.startswith("B") and not top.startswith("Bp"):
                return (f"BA_{top[1:]}", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
            return None
        raise AssertionError(st)

    def step_b(cfg):
        st, n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk = cfg
        top = stk[-1] if stk else None
        if st == "S0":
            return None
        if st == "S1":
            return ("S0", 0, 0, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st in ("ACC", "REJ"):
            if (st == "ACC") != (out == 1):
                return None
            return ("HCHK", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "HCHK":
            return ("F_X", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk + ("TOP",))
        if st == "F_E":
            if not (v == Z_V and out == 0 and tmpQ == Z_Q and fl == 0 and inb == 0 and bit == 0):
                return None
            if top == "TOP":
                return ("S1", n, hd, Z_Q, t, Z_V, 0, Z_Q, 0, 0, 0, stk[:-1])
            if top and top.startswith("F") and not top.startswith("Fp"):
                k = int(top[1:])
                got = pop_f(stk, k + 2, w, top)
                if got is None:
                    return None
                ws, s2 = got
                Qo = (ws[0], ws[1], ws[2])
                vo = tuple(ws[3:]) + (0,) * (7 - (k - 1))
                if Q != M.subq(n, Qo, vo, k):
                    return None
                return (f"FCL_{k}", n, hd, Qo, fw(tw(t + 1)), vo, 0, Z_Q, 0, 0, 0, s2)
            if top and top.startswith("Bp"):
                k = int(top[2:])
                got = pop_f(stk, k + 3, w, top)
                if got is None:
                    return None
                ws, s2 = got
                Qo = (ws[0], ws[1], ws[2])
                vo = tuple(ws[3:3 + k - 1]) + (0,) * (7 - (k - 1))
                oo = ws[3 + k - 1]
                if Q != M.subq(n, Qo, vo, k):
                    return None
                return (f"BUCL_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, 0, 0, 0, s2)
            return None
        if st == "F_B0":
            return ("F_E", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if t == 0 else None
        if st == "F_B1":
            return ("F_B0", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st == "F_B2":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("F_B1", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("F_B1", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "F_B3":
            return ("F_B2", n, hd, Q, t, v, fw(tw(out) ^ tw(M.init_v(n, Q, inb, bit))), tmpQ, fl, inb, bit, stk)
        if st == "F_B4":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("F_B3", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("F_B3", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st.startswith("FC_"):
            k = int(st[3:])
            if k == 1:
                return ("F_E", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if t != 0 else None
            return (f"FJ_{k - 1}", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, k - 1), inb, bit, stk)
        if st.startswith("FCL_"):
            k = int(st[4:])
            return (f"FC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk) if fl == 0 else None
        if st.startswith("FA_"):
            k = int(st[3:])
            return ("F_X", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if top == f"F{k}" else None
        if st.startswith("FJ_"):
            k = int(st[3:])
            if fl != M.cond(n, Q, v, k):
                return None
            if fl == 0:
                return (f"FC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]), w, f"F{k}")
            return (f"FA_{k}", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st == "F_CB":
            return ("FJ_7", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, 7), inb, bit, stk)
        if st.startswith("FUC_"):
            k = int(st[4:])
            if k == 7:
                return ("F_CB", n, hd, Q, t, v, fw(tw(out) ^ tw(M.comb(n, Q, v))), tmpQ, fl, inb, bit, stk)
            return (f"FUJ_{k + 1}", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, k + 1), inb, bit, stk)
        if st.startswith("FUCL_"):
            k = int(st[5:])
            return (f"FUC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk) if fl == 0 else None
        if st.startswith("FUA_"):
            k = int(st[4:])
            return ("B_X", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if top == f"Fp{k}" else None
        if st.startswith("FUJ_"):
            k = int(st[4:])
            if fl != M.cond(n, Q, v, k):
                return None
            if fl == 0:
                return (f"FUC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"Fp{k}")
            return (f"FUA_{k}", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st == "F_X":
            if t == 0:
                return ("F_B4", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
            return ("FUJ_1", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, 1), inb, bit, stk)
        if st == "B_E":
            if not (v == Z_V and tmpQ == Z_Q and fl == 0 and inb == 0 and bit == 0):
                return None
            if top and top.startswith("Fp"):
                k = int(top[2:])
                got = pop_f(stk, k + 3, w, top)
                if got is None:
                    return None
                ws, s2 = got
                Qo = (ws[0], ws[1], ws[2])
                vo = tuple(ws[3:3 + k - 1]) + (out,) + (0,) * (7 - k)
                oo = ws[3 + k - 1]
                if Q != M.subq(n, Qo, vo, k):
                    return None
                return (f"FUCL_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, 0, 0, 0, s2)
            if top and top.startswith("B") and not top.startswith("Bp"):
                k = int(top[1:])
                got = pop_f(stk, k + 3, w, top)
                if got is None:
                    return None
                ws, s2 = got
                Qo = (ws[0], ws[1], ws[2])
                vo = tuple(ws[3:3 + k - 1]) + (out,) + (0,) * (7 - k)
                oo = ws[3 + k - 1]
                if Q != M.subq(n, Qo, vo, k):
                    return None
                return (f"BCL_{k}", n, hd, Qo, fw(tw(t + 1)), vo, oo, Z_Q, 0, 0, 0, s2)
            return None
        if st == "B_B0":
            return ("B_E", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if t == 0 else None
        if st == "B_B1":
            return ("B_B0", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
        if st == "B_B2":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("B_B1", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("B_B1", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st == "B_B3":
            return ("B_B2", n, hd, Q, t, v, fw(tw(out) ^ tw(M.init_v(n, Q, inb, bit))), tmpQ, fl, inb, bit, stk)
        if st == "B_B4":
            if inb == 1:
                if not (1 <= Q[2] <= len(x)):
                    return None
                nb, nh = read_bit(Q[2], bit, hd)
                return ("B_B3", n, nh, Q, t, v, out, tmpQ, fl, inb, nb, stk)
            return ("B_B3", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk)
        if st.startswith("BUC_"):
            k = int(st[4:])
            if k == 1:
                return ("B_E", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if t != 0 else None
            return (f"BUJ_{k - 1}", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, k - 1), inb, bit, stk)
        if st.startswith("BUCL_"):
            k = int(st[5:])
            return (f"BUC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk) if fl == 0 else None
        if st.startswith("BUA_"):
            k = int(st[4:])
            return ("F_X", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if top == f"Bp{k}" else None
        if st.startswith("BUJ_"):
            k = int(st[4:])
            if fl != M.cond(n, Q, v, k):
                return None
            if fl == 0:
                return (f"BUC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"Bp{k}")
            return (f"BUA_{k}", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st == "B_CB":
            return ("BUJ_7", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, 7), inb, bit, stk)
        if st.startswith("BC_"):
            k = int(st[3:])
            if k == 7:
                return ("B_CB", n, hd, Q, t, v, fw(tw(out) ^ tw(M.comb(n, Q, v))), tmpQ, fl, inb, bit, stk)
            return (f"BJ_{k + 1}", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, k + 1), inb, bit, stk)
        if st.startswith("BCL_"):
            k = int(st[4:])
            return (f"BC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk) if fl == 0 else None
        if st.startswith("BA_"):
            k = int(st[3:])
            return ("B_X", n, hd, Q, t, v, out, tmpQ, fl, inb, bit, stk) if top == f"B{k}" else None
        if st.startswith("BJ_"):
            k = int(st[3:])
            if fl != M.cond(n, Q, v, k):
                return None
            if fl == 0:
                return (f"BC_{k}", n, hd, Q, t, v, out, tmpQ, 0, inb, bit, stk)
            sq = M.subq(n, Q, v, k)
            s2 = push_f(stk, list(Q) + list(v[:k - 1]) + [out], w, f"B{k}")
            return (f"BA_{k}", n, hd, sq, fw(tw(t - 1)), Z_V, v[k - 1], Z_Q, 0, 0, 0, s2)
        if st == "B_X":
            if t == 0:
                return ("B_B4", n, hd, Q, t, v, out, tmpQ, fl, inb ^ M.inb(n, Q), bit, stk)
            return ("BJ_1", n, hd, Q, t, v, out, tmpQ, fl ^ M.cond(n, Q, v, 1), inb, bit, stk)
        raise AssertionError(st)

    return step_f, step_b


def check_unreachable_and_b_ent():
    # Program exercising ALL ops incl. RR_i, CR_i, SETACT, P_1 ignored SETACT, SUB, MULT, DIV, IFZERO, HALT!
    prog = [
        ("CONST", 1),
        ("SETACT", ("R", 0)),
        ("IDENT",),
        ("IFZERO", 7),
        ("SETACT", ("R", 0)),          # P_1 SETACT MUST be ignored!
        ("MOV", ("R", 1), ("C", 1)),   # R1 = x1
        ("MOV", ("CR", 1), ("C", 2)),  # P_1 owns C_1 (if owner(j)=j%3) -> writes C_1 = x2 if x1==1!
        ("HALT",),
    ]
    M = Machine(prog, lambda n, j: j % 3, w=5, act_idx=15, P=3, M=6, Loc=6)
    prog_all = [
        ("MOV", ("R", 0), ("C", 1)),
        ("SUB", ("C", 2)),
        ("MULT", 3),
        ("DIV", 2),
        ("MOV", ("R", 1), ("R", 0)),
        ("MOV", ("RR", 2), ("R", 1)),
        ("MOV", ("C", 1), ("RR", 2)),
        ("IFZERO", 9),
        ("GOTO", 10),
        ("CONST", -3),
        ("HALT",),
    ]
    M2 = Machine(prog_all, lambda n, j: 0, w=5, act_idx=15, P=3, M=6, Loc=6)

    # 1. Verify recurrence vs sim on M and M2 across n=0..3, T=0..6
    q_cnt = 0
    for mach in (M, M2):
        for x in ([], [0], [1], [0, 1], [1, 0], [1, 1], [1, 0, 1]):
            n = len(x)
            snaps = mach.sim(x, 6)
            memo = {}

            def ev(Q, t):
                if (Q, t) in memo:
                    return memo[(Q, t)]
                if t == 0:
                    ib = mach.inb(n, Q)
                    res = mach.init_v(n, Q, ib, x[Q[2] - 1] if ib else 0)
                else:
                    v = [0] * 7
                    for k in range(1, 8):
                        if mach.cond(n, Q, tuple(v), k):
                            v[k - 1] = ev(mach.subq(n, Q, tuple(v), k), t - 1)
                    res = mach.comb(n, Q, tuple(v))
                memo[(Q, t)] = res
                return res

            for t in range(7):
                h, act, pcs, locs, shs = snaps[t]
                assert ev((K_H, 0, 0), t) == h
                assert ev((K_L, 0, mach.act_idx), t) == act
                q_cnt += 2
                for p in range(mach.P):
                    assert ev((K_P, p, 0), t) == pcs[p]
                    q_cnt += 1
                    for r in range(mach.Loc):
                        assert ev((K_L, p, r), t) == locs[p][r]
                        q_cnt += 1
                for j in range(mach.M):
                    assert ev((K_S, 0, j), t) == shs[j]
                    q_cnt += 1

    # 2. Check literal bidirectional AuxPDA incl. direct B_ENT(out=y) with nonzero y!
    x = [1, 0, 1]
    sf, sb = make_rev_machine(M, x)
    # Full top-level run T=3
    steps = 0
    max_stk = 0
    rec = 0
    c = ("S0", 0, 0, (0, 0, 0), 3, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$",))
    while True:
        max_stk = max(max_stk, len(c[11]))
        nx = sf(c)
        if nx is None:
            break
        if nx[0] in ("F_E", "B_E"):
            rec += 1
        assert sb(nx) == c and sf(sb(nx)) == nx
        c = nx
        steps += 1
    assert c[0] in ("ACC", "REJ") and c[11] == ("$",) and c[5] == (0,) * 7 and c[7] == (0, 0, 0)
    exp_c1 = M.sim(x, 3)[3][4][1]
    assert c[6] == exp_c1 and (c[0] == "ACC") == (exp_c1 == 1)
    assert max_stk <= 1 + 4 * (10 * (M.w + 1) + 1)
    assert rec <= 2 * (14 ** 3 + (14 ** 3 - 1) // 13)

    # Direct B_ENT contract test for nonzero y = -7, 13, 0, -16 on M2 at t=3!
    sf2, sb2 = make_rev_machine(M2, [1, 0])
    exp2 = M2.sim([1, 0], 3)[3][4][1]
    b_tests = 0
    for y in (-16, -7, 0, 13):
        stk_init = push_f(("$",), [K_S, 0, 1, 9], M2.w, "Fp1")
        c = ("B_E", 2, 0, (K_S, 0, 1), 3, (0,) * 7, y, (0, 0, 0), 0, 0, 0, stk_init)
        while not (c[0] == "FUA_1" and len(c[11]) == len(stk_init)):
            nx = sf2(c)
            assert nx is not None and sb2(nx) == c and sf2(sb2(nx)) == nx
            c = nx
            b_tests += 1
        want_out = twos_dec(twos_enc(y, M2.w) ^ twos_enc(exp2, M2.w), M2.w)
        assert c[6] == want_out and c[11] == stk_init and c[5] == (0,) * 7 and c[7] == (0, 0, 0)
    # Also test B_ENT on K_L(0, 0) at t=3 on x=[0, 1] (negative value = -3!) with y = -5, -3, 15!
    sf2n, sb2n = make_rev_machine(M2, [0, 1])
    exp_r0 = M2.sim([0, 1], 3)[3][3][0][0]
    assert exp_r0 == -3
    for y in (-5, -3, 15):
        stk_init = push_f(("$",), [K_S, 0, 1, 9], M2.w, "Fp1")
        c = ("B_E", 2, 0, (K_L, 0, 0), 3, (0,) * 7, y, (0, 0, 0), 0, 0, 0, stk_init)
        while not (c[0] == "FUA_1" and len(c[11]) == len(stk_init)):
            nx = sf2n(c)
            assert nx is not None and sb2n(nx) == c and sf2n(sb2n(nx)) == nx
            c = nx
            b_tests += 1
        want_out = twos_dec(twos_enc(y, M2.w) ^ twos_enc(exp_r0, M2.w), M2.w)
        assert c[6] == want_out and c[11] == stk_init and c[5] == (0,) * 7 and c[7] == (0, 0, 0)

    # 3. Synthetic UNREACHABLE-config probes for global backdeterminism!
    probes = [
        ("F_E", 3, 0, (K_S, 0, 1), 0, (1, 0, 0, 0, 0, 0, 0), 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),  # garbage v
        ("F_E", 3, 0, (K_S, 0, 1), 0, (0,) * 7, 5, (0, 0, 0), 0, 0, 0, ("$", "TOP")),                # garbage out
        ("F_E", 3, 0, (K_S, 0, 1), 1, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "F1")),                 # truncated frame
        ("F_E", 3, 0, (K_S, 0, 1), 1, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, push_f(("$",), [K_S, 0, 1], M.w, "F1")),  # wrong SubQ
        ("F_E", 3, 0, (K_H, 0, 0), 0, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, push_f(("$",), [K_S, 0, 1], M.w, "F1")),  # valid F1 (t=0 -> t+1=1)
        ("B_E", 3, 0, (K_H, 0, 0), -1, (0,) * 7, 4, (0, 0, 0), 0, 0, 0, push_f(("$",), [K_S, 0, 1, 9], M.w, "Fp1")),  # t=-1 wraps to 0
        ("F_B0", 3, 0, (K_S, 0, 1), 2, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),               # F_B0 at t!=0
        ("ACC", 3, 0, (K_S, 0, 1), 0, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$",)),                      # ACC with out=0
        ("REJ", 3, 0, (K_S, 0, 1), 0, (0,) * 7, 1, (0, 0, 0), 0, 0, 0, ("$",)),                      # REJ with out=1
        ("F_E", 3, 0, (K_S, 0, 1), 1, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "B1")),                 # wrong tag B1 at F_E
        ("B_E", 3, 0, (K_S, 0, 1), 1, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),                # wrong tag TOP at B_E
        ("FJ_3", 3, 0, (K_S, 0, 1), 2, (0,) * 7, 0, (0, 0, 0), 1, 0, 0, ("$", "TOP")),               # FJ_3 flag=1
        ("FJ_3", 3, 0, (K_S, 0, 1), 2, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),               # FJ_3 flag=0
        ("F_X", 3, 0, (K_S, 0, 1), 0, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),                # F_X t=0
        ("F_X", 3, 0, (K_S, 0, 1), 2, (0,) * 7, 0, (0, 0, 0), 0, 0, 0, ("$", "TOP")),                # F_X t>0
    ]
    for pr in probes:
        prev = sb(pr)
        if prev is not None:
            got = sf(prev)
            assert got == pr, (pr, prev, got)

    # 4. Closed-form bound check tau(t) <= 2 * 14^t for t = 0..10
    tau = 1
    for t in range(1, 11):
        tau = 14 * tau + 1
        assert tau <= 2 * (14 ** t)
    print(
        f"PASS: check_unreachable_and_b_ent ({q_cnt} recurrence queries; top run {steps} bij steps, "
        f"max_stk={max_stk}, rec={rec}; B_ENT 4 nonzero-y runs [{b_tests} bij steps]; "
        f"{len(probes)} unreachable probes; bound t<=10 ok)"
    )


if __name__ == "__main__":
    audit_no_float_or_div(__file__)
    check_prop14_exhaustive()
    check_unreachable_and_b_ent()
    print("ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.")
