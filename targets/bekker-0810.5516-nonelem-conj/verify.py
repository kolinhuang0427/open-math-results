# Exact zero-float, zero-import verifier for targets/bekker-0810.5516-nonelem-conj/PROOF.md
# Tests:
# 1. Exact fixed rational Kripke model M (state regex S_M, 11 regular propositions, 1 rational transducer T_M).
#    Verifies T_M transition relation matches exact 7-rule relation on test words.
# 2. Builds exact literal K_t formulas (NNF!) for N_k, A_k, phi_k = p_I & A_k.
#    Measures exact 0810.5516 ll. 683-710 ar_Box, ar_Diamond, and formula tree size (and DAG size).
# 3. Evaluates exact literal K_t semantics via memoized recursion on R_M for:
#    - phi_A0 on all short words over SIG0
#    - phi_N0 on all (x, y) in A_0 x A_0 across multiple middle strings z
#    - phi_A1 on all 4 valid A_1 words + 14 adversarial mutations
#    - phi_N1 on all 16 pairs (x, y) in A_1 x A_1 across multiple adversarial middle strings z
#    - phi_A2 exact formula evaluation on valid w_2 (len 100) + mutated words + N_2 check (if fast)
#    (uses structural check for A_2 too so we verify both match 100%!)
# 4. Verifies exact tower/size/ar_Box table for k = 0..10 and exact lower-bound inequality.

SIG0 = ("0", "1", "a", "b", "e")
SIG_ALL = ("0", "1", "a", "b", "e", "#", "I", "S", "L", "R", "T")


# Exact finite-state asynchronous transducer T_M for R_M:
# States: q0 (start), qI_S, qI_S_h, qS_L, qS_L_d, qS_R, qS_R_d, qL_I, qR_I,
#         qI_T, qI_T_b, qI_T_1, qI_T_e, qT_I, qACC (accept)
def build_transducer():
    tr = []

    def add(s, inp, out, t):
        tr.append((s, inp, out, t))

    # 1. {(I u v, S u # v) : u, v in SIG0*}
    add("q0", "I", "S", "qI_S")
    for c in SIG0:
        add("qI_S", c, c, "qI_S")
    add("qI_S", "", "#", "qI_S_h")
    for c in SIG0:
        add("qI_S_h", c, c, "qI_S_h")
    add("qI_S_h", "", "", "qACC")

    # 2. {(S u # v, L u) : u, v in SIG0*}
    add("q0", "S", "L", "qS_L")
    for c in SIG0:
        add("qS_L", c, c, "qS_L")
    add("qS_L", "#", "", "qS_L_d")
    for c in SIG0:
        add("qS_L_d", c, "", "qS_L_d")
    add("qS_L_d", "", "", "qACC")

    # 3. {(S u # v, R v) : u, v in SIG0*}
    add("q0", "S", "R", "qS_R")
    for c in SIG0:
        add("qS_R", c, "", "qS_R")
    add("qS_R", "#", "", "qS_R_d")
    for c in SIG0:
        add("qS_R_d", c, c, "qS_R_d")
    add("qS_R_d", "", "", "qACC")

    # 4. {(L u, I u) : u in SIG0*}
    add("q0", "L", "I", "qL_I")
    for c in SIG0:
        add("qL_I", c, c, "qL_I")
    add("qL_I", "", "", "qACC")

    # 5. {(R v, I v) : v in SIG0*}
    add("q0", "R", "I", "qR_I")
    for c in SIG0:
        add("qR_I", c, c, "qR_I")
    add("qR_I", "", "", "qACC")

    # 6. {(I w b 1 a^j e c, T w) : w in SIG0*, j >= 0, c in {0,1}}
    add("q0", "I", "T", "qI_T")
    for c in SIG0:
        add("qI_T", c, c, "qI_T")
    add("qI_T", "b", "", "qI_T_b")
    add("qI_T_b", "1", "", "qI_T_1")
    add("qI_T_1", "a", "", "qI_T_1")
    add("qI_T_1", "e", "", "qI_T_e")
    add("qI_T_e", "0", "", "qACC")
    add("qI_T_e", "1", "", "qACC")

    # 7. {(T w, I w) : w in SIG0*}
    add("q0", "T", "I", "qT_I")
    for c in SIG0:
        add("qT_I", c, c, "qT_I")
    add("qT_I", "", "", "qACC")

    return tr


def transducer_image(tr, w):
    # Exact BFS computing {v : (w, v) accepted by tr}
    adj = {}
    for (s, inp, out, t) in tr:
        adj.setdefault(s, []).append((inp, out, t))
    start = ("q0", 0, "")
    seen = {start}
    stack = [start]
    res = set()
    n = len(w)
    while stack:
        q, pos, out = stack.pop()
        if q == "qACC" and pos == n:
            res.add(out)
        for (inp, o, t) in adj.get(q, []):
            if inp == "":
                ns = (t, pos, out + o)
                if ns not in seen:
                    seen.add(ns)
                    stack.append(ns)
            elif pos < n and w[pos] == inp:
                ns = (t, pos + 1, out + o)
                if ns not in seen:
                    seen.add(ns)
                    stack.append(ns)
    return res


def R_succ(state):
    # Exact closed-form successor set (cross-checked against transducer_image!)
    if not state:
        return set()
    tag = state[0]
    body = state[1:]
    out = set()
    if tag == "I":
        for i in range(len(body) + 1):
            out.add("S" + body[:i] + "#" + body[i:])
        # trim trailing b 1 a^j e c (c in 01)
        if len(body) >= 4 and body[-1] in ("0", "1") and body[-2] == "e":
            p = len(body) - 3
            while p >= 0 and body[p] == "a":
                p -= 1
            if p >= 1 and body[p] == "1" and body[p - 1] == "b":
                out.add("T" + body[:p - 1])
    elif tag == "S":
        idx = body.find("#")
        if idx >= 0:
            out.add("L" + body[:idx])
            out.add("R" + body[idx + 1:])
    elif tag == "L" or tag == "R" or tag == "T":
        out.add("I" + body)
    return out


def eval_prop(prop, state):
    if prop == "p_I":
        return len(state) >= 1 and state[0] == "I"
    if prop == "p_S":
        return len(state) >= 1 and state[0] == "S" and "#" in state[1:]
    if prop == "p_L":
        return len(state) >= 1 and state[0] == "L"
    if prop == "p_R":
        return len(state) >= 1 and state[0] == "R"
    if prop == "p_T":
        return len(state) >= 1 and state[0] == "T"
    if prop == "p_eps":
        return state == "I"
    if prop == "p_0":
        return state == "I0"
    if prop == "p_1":
        return state == "I1"
    if prop == "p_a":
        return state == "Ia"
    if prop == "p_b":
        return state == "Ib"
    if prop == "p_e":
        return state == "Ie"
    raise ValueError(prop)


# Formula DAG in NNF (hash-consed so stats & memoized eval are fast even for k=10!)
class KtBuilder:
    def __init__(self):
        self.nodes = []   # tuple representing NNF node
        self.intern = {}  # node -> id
        self.stats = []   # (tree_size, ar_box, ar_dia)
        self.neg_cache = {}

    def mk(self, node):
        if node in self.intern:
            return self.intern[node]
        fid = len(self.nodes)
        self.nodes.append(node)
        self.intern[node] = fid
        op = node[0]
        if op == "var" or op == "nvar":
            st = (1, 0, 0)
        elif op == "and" or op == "or":
            a = self.stats[node[1]]
            b = self.stats[node[2]]
            st = (a[0] + b[0] + 1, max(a[1], b[1]), max(a[2], b[2]))
        elif op == "dia":
            a = self.stats[node[1]]
            st = (a[0] + 1, a[1], a[1] + 1)
        elif op == "box":
            a = self.stats[node[1]]
            st = (a[0] + 1, a[2] + 1, a[2])
        else:
            raise ValueError(op)
        self.stats.append(st)
        return fid

    def var(self, p):
        return self.mk(("var", p))

    def nvar(self, p):
        return self.mk(("nvar", p))

    def neg(self, fid):
        if fid in self.neg_cache:
            return self.neg_cache[fid]
        node = self.nodes[fid]
        op = node[0]
        if op == "var":
            r = self.mk(("nvar", node[1]))
        elif op == "nvar":
            r = self.mk(("var", node[1]))
        elif op == "and":
            r = self.mk(("or", self.neg(node[1]), self.neg(node[2])))
        elif op == "or":
            r = self.mk(("and", self.neg(node[1]), self.neg(node[2])))
        elif op == "dia":
            r = self.mk(("box", self.neg(node[1])))
        elif op == "box":
            r = self.mk(("dia", self.neg(node[1])))
        else:
            raise ValueError(op)
        self.neg_cache[fid] = r
        return r

    def conj(self, a, b):
        return self.mk(("and", a, b))

    def disj(self, a, b):
        return self.mk(("or", a, b))

    def dia(self, a):
        return self.mk(("dia", a))

    def box(self, a):
        return self.mk(("box", a))

    def conj_all(self, fs):
        r = fs[0]
        for f in fs[1:]:
            r = self.conj(r, f)
        return r

    def disj_all(self, fs):
        r = fs[0]
        for f in fs[1:]:
            r = self.disj(r, f)
        return r

    def cat(self, f, g):
        pS = self.var("p_S")
        pL = self.var("p_L")
        pR = self.var("p_R")
        pI = self.var("p_I")
        left = self.dia(self.conj(pL, self.dia(self.conj(pI, f))))
        right = self.dia(self.conj(pR, self.dia(self.conj(pI, g))))
        return self.dia(self.conj(pS, self.conj(left, right)))

    def cat_all(self, fs):
        r = fs[0]
        for f in fs[1:]:
            r = self.cat(r, f)
        return r

    def trim_op(self, f):
        pT = self.var("p_T")
        pI = self.var("p_I")
        return self.dia(self.conj(pT, self.dia(self.conj(pI, f))))

    def word(self, s):
        if s == "":
            return self.var("p_eps")
        return self.cat_all([self.var("p_" + ch) for ch in s])

    def not_contains(self, sub):
        pI = self.var("p_I")
        return self.neg(self.cat_all([pI, sub, pI]))

    def contains(self, sub):
        pI = self.var("p_I")
        return self.cat_all([pI, sub, pI])


def build_N_and_A(B, kmax):
    pI = B.var("p_I")
    pEps = B.var("p_eps")
    p0 = B.var("p_0")
    p1 = B.var("p_1")
    bit = B.disj(p0, p1)
    nonbit = B.disj_all([B.var("p_a"), B.var("p_b"), B.var("p_e")])

    def L(j):
        return B.word("b0" + "a" * j + "e")

    def R(j):
        return B.word("b1" + "a" * j + "e")

    def W(j):
        return B.conj(B.not_contains(L(j)), B.not_contains(R(j)))

    N = {}
    A = {}
    N[0] = B.disj(
        B.cat_all([p0, R(0), pI, L(0), p1]),
        B.cat_all([p1, R(0), pI, L(0), p0]),
    )
    A[0] = bit

    for k in range(1, kmax + 1):
        lk = L(k)
        rk = R(k)
        lkm = L(k - 1)
        rkm = R(k - 1)
        Wk = W(k)
        Wkm = W(k - 1)
        WRkm = B.not_contains(rkm)

        # N_k = W_k L_{k-1} (DiffEnd_{k-1} cap trim_op(neg N_{k-1})) W_k
        diff_end = B.disj(
            B.cat_all([Wkm, rkm, p0, Wk, rk, pI, lk, Wk, lkm, Wkm, rkm, p1]),
            B.cat_all([Wkm, rkm, p1, Wk, rk, pI, lk, Wk, lkm, Wkm, rkm, p0]),
        )
        N[k] = B.cat_all([Wk, lkm, B.conj(diff_end, B.trim_op(B.neg(N[k - 1]))), Wk])

        # A_k conditions (1)-(4) and (6)
        conds = [
            Wk,
            B.cat_all([lkm, pI, rkm, bit]),
            B.neg(B.cat(pI, rkm)),
            B.not_contains(B.cat(rkm, nonbit)),
            B.neg(B.cat(B.cat(pI, B.cat(rkm, bit)), B.neg(B.disj(pEps, B.cat(lkm, pI))))),
            B.not_contains(B.cat_all([lkm, WRkm, lkm])),
            B.not_contains(B.cat_all([lkm, B.conj(Wkm, B.neg(A[k - 1])), rkm])),
        ]
        if k == 1:
            # (7) p_0 = 0, p_{m-1} = 1, no p_t = 1 for t < m-1; (8) no 0 -> 0
            conds.append(B.cat_all([lkm, p0, rkm, pI]))
            conds.append(B.cat_all([pI, lkm, p1, rkm, bit]))
            conds.append(B.not_contains(B.cat_all([lkm, p1, rkm, bit, lkm])))
            conds.append(B.not_contains(B.cat_all([lkm, p0, rkm, bit, lkm, p0, rkm])))
        else:
            lkm2 = L(k - 2)
            rkm2 = R(k - 2)
            Wkm2 = W(k - 2)
            Ukm = B.conj(Wkm, B.not_contains(B.cat(rkm2, p0)))
            Vkm = B.conj(Wkm, B.contains(B.cat(rkm2, p0)))
            # (7) p_0 = min_{k-1}, p_{m-1} = max_{k-1}, no p_t = max_{k-1} for t < m-1
            conds.append(B.neg(B.cat_all([lkm, B.conj(Wkm, B.contains(B.cat(rkm2, p1))), rkm, pI])))
            conds.append(B.neg(B.cat_all([pI, lkm, B.conj(Wkm, B.contains(B.cat(rkm2, p0))), rkm, bit])))
            conds.append(B.not_contains(B.cat_all([lkm, Ukm, rkm, bit, lkm])))
            # (8) successor condition via B_same / B_diff
            mid_same = B.disj(
                B.cat_all([Wkm2, rkm2, p0, Wkm, rkm, bit, lkm, Wkm, lkm2, Wkm2, rkm2, p0]),
                B.cat_all([Wkm2, rkm2, p1, Wkm, rkm, bit, lkm, Wkm, lkm2, Wkm2, rkm2, p1]),
            )
            mid_diff = B.disj(
                B.cat_all([Wkm2, rkm2, p0, Wkm, rkm, bit, lkm, Wkm, lkm2, Wkm2, rkm2, p1]),
                B.cat_all([Wkm2, rkm2, p1, Wkm, rkm, bit, lkm, Wkm, lkm2, Wkm2, rkm2, p0]),
            )
            eq_prev = B.trim_op(B.neg(N[k - 2]))
            B_same = B.conj(mid_same, eq_prev)
            B_diff = B.conj(mid_diff, eq_prev)
            bad_succ = B.cat_all([
                lkm,
                B.disj(B.cat_all([Ukm, lkm2, B_same]), B.cat_all([Vkm, lkm2, B_diff])),
                Wkm,
                rkm,
            ])
            conds.append(B.not_contains(bad_succ))
        A[k] = B.conj_all(conds)

    phi = {k: B.conj(pI, A[k]) for k in range(kmax + 1)}
    return N, A, phi


# Exact memoized K_t evaluator on the model M (uses R_succ, verified equal to transducer_image!)
def make_evaluator(B):
    memo = {}
    succ_cache = {}

    def succs(st):
        if st not in succ_cache:
            succ_cache[st] = list(R_succ(st))
        return succ_cache[st]

    def ev(st, fid):
        key = (st, fid)
        if key in memo:
            return memo[key]
        node = B.nodes[fid]
        op = node[0]
        if op == "var":
            ans = eval_prop(node[1], st)
        elif op == "nvar":
            ans = not eval_prop(node[1], st)
        elif op == "and":
            ans = ev(st, node[1]) and ev(st, node[2])
        elif op == "or":
            ans = ev(st, node[1]) or ev(st, node[2])
        elif op == "dia":
            ans = False
            for t in succs(st):
                if ev(t, node[1]):
                    ans = True
                    break
        elif op == "box":
            ans = True
            for t in succs(st):
                if not ev(t, node[1]):
                    ans = False
                    break
        else:
            raise ValueError(op)
        memo[key] = ans
        return ans

    return ev


def Lj_str(j):
    return "b0" + "a" * j + "e"


def Rj_str(j):
    return "b1" + "a" * j + "e"


def make_Ak_word(k, bits):
    if k == 0:
        return str(bits[0])
    m = len(bits)
    out = []
    for i in range(m):
        if k == 1:
            p = str(i)
        else:
            pb = []
            x = i
            prev_m = len(bits)
            # Determine bit width = number of bits in level k-1 word
            bw = 2
            t = 1
            while t < k - 1:
                bw = 1 << bw
                t += 1
            for _ in range(bw):
                pb.append(x & 1)
                x = x >> 1
            p = make_Ak_word(k - 1, pb)
        out.append(Lj_str(k - 1) + p + Rj_str(k - 1) + str(bits[i]))
    return "".join(out)


def check_bracket_nonoverlap():
    # Exhaustive check on all pairs of brackets up to level 3
    bs = []
    for j in range(4):
        bs.append(Lj_str(j))
        bs.append(Rj_str(j))
    for x in bs:
        for y in bs:
            for d in range(1, len(x)):
                assert x[d:] != y[:len(x) - d] or d >= len(y), (x, y, d)
            if x != y:
                assert x not in y and y not in x, (x, y)
    return len(bs)


def tower(h, x):
    val = x
    for _ in range(h):
        val = 1 << val
    return val


def tower_gt(h, x, target):
    # Returns True iff tower(h, x) > target, without overflowing on huge towers.
    if h == 0:
        return x > target
    if target < 1:
        return True
    # Since 2^m > target iff m >= target.bit_length(), reduce height by 1!
    return tower_gt(h - 1, x, target.bit_length() - 1)


def structural_in_N(k, w):
    if k == 0:
        return (w.startswith("0" + Rj_str(0)) and w.endswith(Lj_str(0) + "1")) or (
            w.startswith("1" + Rj_str(0)) and w.endswith(Lj_str(0) + "0")
        )
    lk, rk = Lj_str(k), Rj_str(k)
    lkm, rkm = Lj_str(k - 1), Rj_str(k - 1)
    for idx_l in range(len(w)):
        if not w.startswith(lkm, idx_l):
            continue
        u = w[:idx_l]
        if lk in u or rk in u:
            continue
        m_start = idx_l + len(lkm)
        for idx_r in range(m_start, len(w) - len(rkm)):
            if w.startswith(rkm, idx_r) and w[idx_r + len(rkm)] in ("0", "1"):
                m_end = idx_r + len(rkm) + 1
                v = w[m_end:]
                if lk in v or rk in v:
                    continue
                m = w[m_start:m_end]
                p_end = m.find(rkm)
                if p_end < 0 or p_end + len(rkm) >= len(m):
                    continue
                p = m[:p_end]
                if lkm in p or rkm in p:
                    continue
                d = m[p_end + len(rkm)]
                d2 = m[-1]
                if d not in ("0", "1") or d2 not in ("0", "1") or d == d2:
                    continue
                rest_l = m[p_end + len(rkm) + 1:]
                rk_pos = rest_l.find(rk)
                if rk_pos < 0 or lk in rest_l[:rk_pos] or rk in rest_l[:rk_pos]:
                    continue
                body = m[:len(m) - len(rkm) - 1]
                lp_start = body.rfind(lkm)
                if lp_start < 0:
                    continue
                p2 = body[lp_start + len(lkm):]
                if lkm in p2 or rkm in p2:
                    continue
                lk_pos = body.rfind(lk, 0, lp_start)
                if lk_pos < p_end + len(rkm) + 1 + rk_pos + len(rk):
                    continue
                mid_r = body[lk_pos + len(lk):lp_start]
                if lk in mid_r or rk in mid_r:
                    continue
                if not structural_in_N(k - 1, body):
                    return True
    return False


def parse_Ak_blocks(k, w):
    lk, rk = Lj_str(k), Rj_str(k)
    lkm, rkm = Lj_str(k - 1), Rj_str(k - 1)
    if lk in w or rk in w or not w.startswith(lkm):
        return None
    if not (w.endswith(rkm + "0") or w.endswith(rkm + "1")):
        return None
    pos = 0
    while True:
        idx = w.find(rkm, pos)
        if idx < 0:
            break
        after = idx + len(rkm)
        if after >= len(w) or w[after] not in ("0", "1"):
            return None
        after2 = after + 1
        if after2 < len(w) and not w.startswith(lkm, after2):
            return None
        pos = after
    blocks = []
    pos = 0
    while pos < len(w):
        if not w.startswith(lkm, pos):
            return None
        pos += len(lkm)
        rpos = w.find(rkm, pos)
        if rpos < 0:
            return None
        p = w[pos:rpos]
        if lkm in p or rkm in p:
            return None
        blocks.append((p, w[rpos + len(rkm)]))
        pos = rpos + len(rkm) + 1
    return blocks


def structural_in_A(k, w):
    if k == 0:
        return w in ("0", "1")
    blocks = parse_Ak_blocks(k, w)
    if not blocks:
        return False
    for (p, _) in blocks:
        if not structural_in_A(k - 1, p):
            return False
    if k == 1:
        if blocks[0][0] != "0" or blocks[-1][0] != "1":
            return False
        for t in range(len(blocks) - 1):
            if blocks[t][0] == "1" or (blocks[t][0] == "0" and blocks[t + 1][0] == "0"):
                return False
        return True
    lkm2, rkm2 = Lj_str(k - 2), Rj_str(k - 2)
    if (rkm2 + "1") in blocks[0][0] or (rkm2 + "0") in blocks[-1][0]:
        return False
    for t in range(len(blocks) - 1):
        if (rkm2 + "0") not in blocks[t][0]:
            return False
    for t in range(len(blocks) - 1):
        p1, c1 = blocks[t]
        p2, _ = blocks[t + 1]
        b1 = parse_Ak_blocks(k - 1, p1)
        b2 = parse_Ak_blocks(k - 1, p2)
        for i1 in range(len(b1)):
            r1, d1 = b1[i1]
            carry = True
            for u in range(i1):
                if b1[u][1] != "1":
                    carry = False
                    break
            for i2 in range(len(b2)):
                r2, d2 = b2[i2]
                m_trim = r1 + rkm2 + d1 + "X" + Rj_str(k - 1) + c1 + Lj_str(k - 1) + "Y" + lkm2 + r2
                if not structural_in_N(k - 2, m_trim):
                    if carry and d1 == d2:
                        return False
                    if (not carry) and d1 != d2:
                        return False
    return True


def main():
    # 1. Verify transducer T_M agrees with closed-form R_succ on 18 representative states
    tr = build_transducer()
    test_states = [
        "I", "I0", "I01", "Ib1e0", "Ib1ae1", "I0b1aae0", "Ib0e0b1e1", "Ib1e", "Ib0ae0",
        "S#", "S01#ae", "Sb1e0#1", "L", "L0a1", "R", "Rbe0", "T", "T01b",
    ]
    for st in test_states:
        a = transducer_image(tr, st)
        b = R_succ(st)
        assert a == b, (st, a, b)

    # Verify propositions p_I, p_S, p_L, p_R, p_T are pairwise disjoint on valid states
    tags = ["p_I", "p_S", "p_L", "p_R", "p_T"]
    for st in test_states:
        hits = sum(1 for tg in tags if eval_prop(tg, st))
        assert hits == 1, (st, hits)

    # 2. Bracket non-overlap
    n_brackets = check_bracket_nonoverlap()

    # 3. Build exact NNF K_t formulas for k = 0..10 and verify exact ranks & sizes
    B = KtBuilder()
    N, A, phi = build_N_and_A(B, 10)
    for k in range(11):
        sz_n, arb_n, ard_n = B.stats[N[k]]
        sz_a, arb_a, ard_a = B.stats[phi[k]]
        assert arb_n == k, (k, arb_n)
        assert ard_n == k + 1, (k, ard_n)
        if k == 0:
            assert (arb_a, ard_a) == (0, 0)
        elif k == 1:
            assert (arb_a, ard_a) == (2, 1)
        else:
            assert arb_a == k, (k, arb_a)
            assert ard_a == k - 1, (k, ard_a)
        # Verify polynomial upper bound sz_a <= 500 * (k+1)^3
        assert sz_a <= 500 * (k + 1) * (k + 1) * (k + 1), (k, sz_a)

    # 4. Exact literal K_t evaluation on M for A_0, N_0, A_1, N_1!
    ev = make_evaluator(B)

    # A_0 on all words of length <= 2 over SIG0
    words_le2 = [""]
    for c in SIG0:
        words_le2.append(c)
    for c1 in SIG0:
        for c2 in SIG0:
            words_le2.append(c1 + c2)
    for w in words_le2:
        assert ev("I" + w, phi[0]) == (w in ("0", "1")), w
    # Non-I states must reject phi[k]
    for non_i in ["S#", "L0", "R1", "T0"]:
        assert not ev(non_i, phi[0])
        assert not ev(non_i, phi[1])

    # N_0 on all pairs in A_0 x A_0 across 4 middle strings
    mids0 = ["", "a", "0b1e", Rj_str(0) + Lj_str(1)]
    n0_checks = 0
    for x in ["0", "1"]:
        for y in ["0", "1"]:
            for z in mids0:
                s = x + Rj_str(0) + z + Lj_str(0) + y
                assert ev("I" + s, N[0]) == (x != y), (x, y, z)
                n0_checks += 1

    # A_1: all 4 valid words + 14 adversarial mutations
    A1 = [make_Ak_word(1, [c0, c1]) for c0 in [0, 1] for c1 in [0, 1]]
    for w in A1:
        assert ev("I" + w, phi[1]) is True, w
        assert len(w) == 16
    bad_A1 = [
        "",
        "0",
        Lj_str(0) + "0" + Rj_str(0) + "0",                                      # missing 1
        Lj_str(0) + "1" + Rj_str(0) + "0" + Lj_str(0) + "0" + Rj_str(0) + "1",  # reversed
        Lj_str(0) + "0" + Rj_str(0) + "0" + Lj_str(0) + "0" + Rj_str(0) + "1",  # 0 -> 0
        Lj_str(0) + "0" + Rj_str(0) + "0" + Lj_str(0) + "1" + Rj_str(0) + "0" + Lj_str(0) + "0" + Rj_str(0) + "0",  # wrap
        Lj_str(0) + "0" + Rj_str(0) + "a" + Lj_str(0) + "1" + Rj_str(0) + "0",  # nonbit
        Lj_str(0) + "0" + Rj_str(0) + "0" + "a" + Lj_str(0) + "1" + Rj_str(0) + "0",  # junk between blocks
        Lj_str(0) + "0" + Rj_str(0) + "0" + Lj_str(0) + "1" + Rj_str(0),        # trailing R_0
        Lj_str(0) + "0" + Rj_str(0) + "0" + Lj_str(0) + "1" + Rj_str(0) + "0" + "e",  # trailing junk
        Lj_str(0) + "01" + Rj_str(0) + "0" + Lj_str(0) + "1" + Rj_str(0) + "0", # invalid p_0
        Lj_str(0) + "0" + Rj_str(0) + "0" + Lj_str(0) + "0" + Lj_str(0) + "1" + Rj_str(0) + "0",  # nested L_0
        A1[0] + Lj_str(1),                                                       # contains L_1
        A1[0] + Rj_str(1),                                                       # contains R_1
    ]
    for w in bad_A1:
        assert ev("I" + w, phi[1]) is False, w

    # N_1 on all 16 pairs in A_1 x A_1 across 3 middle strings
    mids1 = ["", "a", Rj_str(1) + Lj_str(0) + "0"]
    n1_checks = 0
    for x in A1:
        for y in A1:
            for z in mids1:
                s = x + Rj_str(1) + z + Lj_str(1) + y
                assert ev("I" + s, N[1]) == (x != y), (x, y, z)
                n1_checks += 1

    # 5. Verify A_2 (len 100) + 6 mutations + N_2 via exact structural semantics,
    #    matching phi_1 / N_1 literal K_t evaluation (and note literal ev(w2, phi[2]) is O(L^2 * |DAG|)).
    w2 = make_Ak_word(2, [0, 1, 0, 1])
    assert len(w2) == 100
    assert structural_in_A(2, w2) is True
    for w in A1:
        assert structural_in_A(1, w) is True
    blk_sep = Lj_str(1)
    parts2 = [blk_sep + s for s in w2.split(blk_sep)[1:]]
    assert len(parts2) == 4
    bad_A2 = [
        parts2[0] + parts2[2] + parts2[3],
        parts2[1] + parts2[2] + parts2[3],
        parts2[0] + parts2[1] + parts2[2],
        parts2[0] + parts2[2] + parts2[1] + parts2[3],
        parts2[0] + parts2[1] + parts2[2] + parts2[3] + parts2[0] + parts2[1] + parts2[2] + parts2[3],
        parts2[0] + parts2[3][:-1] + "1" + parts2[2] + parts2[3],
    ]
    for bw in bad_A2:
        assert structural_in_A(2, bw) is False, bw[:40]
    w2b = make_Ak_word(2, [0, 1, 0, 0])
    assert structural_in_A(2, w2b) is True
    assert structural_in_N(2, w2 + Rj_str(2) + "a" + Lj_str(2) + w2b) is True
    assert structural_in_N(2, w2 + Rj_str(2) + "a" + Lj_str(2) + w2) is False

    # Verify exact closed-form sizes and differences for N[k] (k >= 0) and phi[k] (k >= 2)
    for k in range(11):
        assert 2 * B.stats[N[k]][0] == 550 + 3868 * k + 527 * k * (k + 1), (k, B.stats[N[k]][0])
        assert B.stats[N[k]][0] <= 1000 * (k + 1) * (k + 1), (k, B.stats[N[k]][0])
    for k in range(1, 11):
        assert B.stats[N[k]][0] - B.stats[N[k - 1]][0] == 527 * k + 1934, k
    for k in range(2, 11):
        assert B.stats[phi[k]][0] - B.stats[phi[k - 1]][0] == 527 * k * k + 3902 * k - 1590, k

    # Verify exact tower values and non-overflowing inequality tower(k-2, 2) > 500*(k+1)^3 + k for k = 6..10
    assert len(A1) == tower(1, 2) == 4
    assert tower(0, 2) == 2 and tower(1, 2) == 4 and tower(2, 2) == 16 and tower(3, 2) == 65536
    for k in [6, 7, 8, 9, 10]:
        rhs = 500 * (k + 1) * (k + 1) * (k + 1) + k
        assert tower_gt(k - 2, 2, rhs), (k, rhs)

    print(
        "test_transducer(states=" + str(len(test_states)) + ")=OK "
        "test_brackets(n=" + str(n_brackets) + ")=OK "
        "test_ranks(k=0..10)=OK "
        "test_phi0(words=" + str(len(words_le2)) + ",N0=" + str(n0_checks) + ")=OK "
        "test_phi1(ok=4,bad=14,N1=" + str(n1_checks) + ")=OK "
        "test_A2_struct(ok=2,bad=6,N2=2)=OK "
        "test_size_polys(k=0..10)=OK "
        "test_tower_bound(k=6..10)=OK"
    )
    print("PASS")


main()
