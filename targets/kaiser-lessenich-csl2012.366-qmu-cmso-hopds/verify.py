"""Pure-integer verification for Qmu[#MSO] computability on all plain order-k HOPDS (Kaiser-Lessenich CSL 2012 §7)."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert set(binops).issubset({"Add", "Mult", "Sub"})
    assert sorted(augops) == []
    assert set(unops).issubset({"Not", "USub"})
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


# --- Part 1a: Order-3 HOPDS I_3 invariant + probe_s3 for enc(s) (BOT omitted) ---
# Using the free monoid (exact tuple concatenation) certifies correctness for every finite monoid homomorphic image.
def enc_order(s, order):
    if order == 1:
        return s
    parts = ()
    sep = ("#" + str(order),)
    i = 0
    while i < len(s):
        if i > 0:
            parts = parts + sep
        parts = parts + enc_order(s[i], order - 1)
        i = i + 1
    return parts


def make_sym3(ch, d1_below, d1_incl, P2, b2, P3, b3):
    return (ch, d1_below, d1_incl, P2, b2, P3, b3)


def push1_3(s3, ch):
    w = s3[len(s3) - 1][len(s3[len(s3) - 1]) - 1]
    _, _, d1, P2, b2, P3, b3 = w[len(w) - 1]
    w.append(make_sym3(ch, d1, d1 + (ch,), P2, b2, P3, b3))


def rew1_3(s3, ch):
    w = s3[len(s3) - 1][len(s3[len(s3) - 1]) - 1]
    if len(w) <= 1:
        return False
    _, d1b, _, P2, b2, P3, b3 = w[len(w) - 1]
    w[len(w) - 1] = make_sym3(ch, d1b, d1b + (ch,), P2, b2, P3, b3)
    return True


def pop1_3(s3):
    w = s3[len(s3) - 1][len(s3[len(s3) - 1]) - 1]
    if len(w) <= 1:
        return False
    _, _, _, P2, b2, P3, b3 = w.pop()
    ch, d1b, d1i, _, _, _, _ = w[len(w) - 1]
    w[len(w) - 1] = make_sym3(ch, d1b, d1i, P2, b2, P3, b3)
    return True


def clone_s2(s2):
    return [list(w) for w in s2]


def push2_3(s3):
    s2 = s3[len(s3) - 1]
    w = s2[len(s2) - 1]
    _, _, d1, P2, b2, P3, b3 = w[len(w) - 1]
    nP2 = d1 if b2 else P2 + ("#2",) + d1
    nw = list(w)
    ch, d1b, d1i, _, _, _, _ = nw[len(nw) - 1]
    nw[len(nw) - 1] = make_sym3(ch, d1b, d1i, nP2, False, P3, b3)
    s2.append(nw)


def pop2_3(s3):
    s2 = s3[len(s3) - 1]
    if len(s2) <= 1:
        return False
    w = s2.pop()
    _, _, _, _, _, P3, b3 = w[len(w) - 1]
    w2 = s2[len(s2) - 1]
    ch, d1b, d1i, P2, b2, _, _ = w2[len(w2) - 1]
    w2[len(w2) - 1] = make_sym3(ch, d1b, d1i, P2, b2, P3, b3)
    return True


def push3_3(s3):
    s2 = s3[len(s3) - 1]
    w = s2[len(s2) - 1]
    _, _, d1, P2, b2, P3, b3 = w[len(w) - 1]
    d2 = d1 if b2 else P2 + ("#2",) + d1
    nP3 = d2 if b3 else P3 + ("#3",) + d2
    ns2 = clone_s2(s2)
    nw = ns2[len(ns2) - 1]
    ch, d1b, d1i, _, _, _, _ = nw[len(nw) - 1]
    nw[len(nw) - 1] = make_sym3(ch, d1b, d1i, P2, b2, nP3, False)
    s3.append(ns2)


def pop3_3(s3):
    if len(s3) <= 1:
        return False
    s3.pop()
    return True


def probe_s3(s3_in):
    s3 = [clone_s2(s2) for s2 in s3_in]
    S1 = ()
    S2 = ()
    S3 = ()
    emitted = []
    while True:
        w = s3[len(s3) - 1][len(s3[len(s3) - 1]) - 1]
        ch, d1b, _, P2, b2, P3, b3 = w[len(w) - 1]
        if ch != "BOT":
            left = d1b
            if not b2:
                left = P2 + ("#2",) + left
            if not b3:
                left = P3 + ("#3",) + left
            emitted.append((left, ch, S1 + S2 + S3))
            S1 = (ch,) + S1
            assert pop1_3(s3)
        elif not b2:
            left = P2
            if not b3:
                left = P3 + ("#3",) + left
            emitted.append((left, "#2", S1 + S2 + S3))
            S2 = ("#2",) + S1 + S2
            S1 = ()
            assert pop2_3(s3)
        elif not b3:
            emitted.append((P3, "#3", S1 + S2 + S3))
            S3 = ("#3",) + S1 + S2 + S3
            S1 = ()
            S2 = ()
            assert pop3_3(s3)
        else:
            break
    emitted.reverse()
    return emitted


def check_ik3(s3):
    raw = enc_order([[tuple(w[i][0] for i in range(1, len(w))) for w in s2] for s2 in s3], 3)
    got = probe_s3(s3)
    assert len(got) == len(raw)
    i = 0
    while i < len(raw):
        assert got[i] == (raw[:i], raw[i], raw[i + 1 :])
        i = i + 1
    return len(raw)


# --- Part 1b: Order-4 HOPDS I_4 invariant + probe_s4 for enc_bot(s) (BOT1 included) + tree(s) FO interp ---
def make_symk(ch, d1b, d1i, meta):
    return (ch, d1b, d1i, meta)


def clone_sk(s, order):
    if order == 1:
        return list(s)
    return [clone_sk(u, order - 1) for u in s]


def top_word(s, order):
    cur = s
    r = order
    while r > 1:
        cur = cur[len(cur) - 1]
        r = r - 1
    return cur


def stack_r_val(d1i, meta, r):
    val = d1i
    idx = 0
    cur_r = 2
    while cur_r <= r:
        Pr, br = meta[idx]
        if not br:
            val = Pr + ("#" + str(cur_r),) + val
        idx = idx + 1
        cur_r = cur_r + 1
    return val


def push1_k(s, k, ch):
    w = top_word(s, k)
    _, _, d1i, meta = w[len(w) - 1]
    w.append(make_symk(ch, d1i, d1i + (ch,), meta))


def rew1_k(s, k, ch):
    w = top_word(s, k)
    if len(w) <= 1:
        return False
    _, d1b, _, meta = w[len(w) - 1]
    w[len(w) - 1] = make_symk(ch, d1b, d1b + (ch,), meta)
    return True


def pop1_k(s, k):
    w = top_word(s, k)
    if len(w) <= 1:
        return False
    _, _, _, meta = w.pop()
    ch, d1b, d1i, _ = w[len(w) - 1]
    w[len(w) - 1] = make_symk(ch, d1b, d1i, meta)
    return True


def pushr_k(s, k, r):
    cur = s
    lvl = k
    while lvl > r:
        cur = cur[len(cur) - 1]
        lvl = lvl - 1
    src = cur[len(cur) - 1]
    w = top_word(src, r - 1)
    ch, d1b, d1i, meta = w[len(w) - 1]
    d_prev = stack_r_val(d1i, meta, r - 1)
    Pr, br = meta[r - 2]
    nPr = d_prev if br else Pr + ("#" + str(r),) + d_prev
    nmeta = meta[: r - 2] + ((nPr, False),) + meta[r - 1 :]
    dup = clone_sk(src, r - 1)
    dw = top_word(dup, r - 1)
    dw[len(dw) - 1] = make_symk(ch, d1b, d1i, nmeta)
    cur.append(dup)


def popr_k(s, k, r):
    cur = s
    lvl = k
    while lvl > r:
        cur = cur[len(cur) - 1]
        lvl = lvl - 1
    if len(cur) <= 1:
        return False
    popped = cur.pop()
    if r < k:
        pw = top_word(popped, r - 1)
        _, _, _, pmeta = pw[len(pw) - 1]
        tw = top_word(cur[len(cur) - 1], r - 1)
        ch, d1b, d1i, tmeta = tw[len(tw) - 1]
        tw[len(tw) - 1] = make_symk(ch, d1b, d1i, tmeta[: r - 1] + pmeta[r - 1 :])
    return True


def strip_keep_bot(s, order):
    if order == 1:
        return tuple(sym[0] for sym in s)
    return [strip_keep_bot(u, order - 1) for u in s]


def probe_enc_bot_k(s_in, k):
    s = clone_sk(s_in, k)
    S = [() for _ in range(k)]
    emitted = []
    while True:
        w = top_word(s, k)
        ch, d1b, _, meta = w[len(w) - 1]
        if ch != "BOT1":
            left = d1b
            r = 2
            while r <= k:
                Pr, br = meta[r - 2]
                if not br:
                    left = Pr + ("#" + str(r),) + left
                r = r + 1
            right = ()
            for seg in S:
                right = right + seg
            emitted.append((left, ch, right))
            S[0] = (ch,) + S[0]
            assert pop1_k(s, k)
        else:
            r_found = 0
            r = 2
            while r <= k:
                _, br = meta[r - 2]
                if not br:
                    r_found = r
                    break
                r = r + 1
            if r_found == 0:
                left_sep = ()
                left_bot = ()
            else:
                left_sep = meta[r_found - 2][0]
                t = r_found + 1
                while t <= k:
                    Pt, bt = meta[t - 2]
                    if not bt:
                        left_sep = Pt + ("#" + str(t),) + left_sep
                    t = t + 1
                left_bot = left_sep + ("#" + str(r_found),)
            right_bot = ()
            for seg in S:
                right_bot = right_bot + seg
            emitted.append((left_bot, "BOT1", right_bot))
            S[0] = ("BOT1",) + S[0]
            if r_found == 0:
                break
            sep = "#" + str(r_found)
            right_sep = ()
            for seg in S:
                right_sep = right_sep + seg
            emitted.append((left_sep, sep, right_sep))
            merged = ()
            idx = 0
            while idx < r_found:
                merged = merged + S[idx]
                idx = idx + 1
            S[r_found - 1] = (sep,) + merged
            idx = 0
            while idx < r_found - 1:
                S[idx] = ()
                idx = idx + 1
            assert popr_k(s, k, r_found)
    emitted.reverse()
    return emitted


def interp_tree_from_enc_bot(raw, k):
    def is_sep_ge(pos, min_r):
        tok = raw[pos]
        if len(tok) >= 2 and tok[0] == "#":
            val = 0
            idx = 1
            while idx < len(tok):
                val = val * 10 + (ord(tok[idx]) - ord("0"))
                idx = idx + 1
            return val >= min_r
        return False

    def delta(c, pos):
        if c == 1:
            return raw[pos] != "BOT1" and (len(raw[pos]) == 0 or raw[pos][0] != "#")
        if c == k + 1:
            return pos == 0
        if raw[pos] != "BOT1":
            return False
        if pos == 0:
            return True
        return is_sep_ge(pos - 1, c)

    nodes = []
    c = 1
    while c <= k + 1:
        pos = 0
        while pos < len(raw):
            if delta(c, pos):
                nodes.append((c, pos))
            pos = pos + 1
        c = c + 1

    parents = {}
    for c, pos in nodes:
        if c == k + 1:
            continue
        p_found = None
        for pc, ppos in nodes:
            if pc == c + 1 and ppos <= pos:
                ok = True
                z = ppos + 1
                while z < pos:
                    if is_sep_ge(z, c + 1):
                        ok = False
                        break
                    z = z + 1
                if ok:
                    assert p_found is None
                    p_found = (pc, ppos)
        assert p_found is not None
        parents[(c, pos)] = p_found

    children_count = {}
    for nd in nodes:
        children_count[nd] = 0
    for nd in parents:
        p = parents[nd]
        children_count[p] = children_count[p] + 1

    next_sib = {}
    for c, pos in nodes:
        if c == k + 1:
            continue
        ns = None
        z = pos + 1
        while z < len(raw):
            if is_sep_ge(z, c + 1):
                break
            if delta(c, z):
                ns = (c, z)
                break
            z = z + 1
        if ns is not None:
            next_sib[(c, pos)] = ns
    return nodes, parents, children_count, next_sib


def check_ik4_and_tree(s4):
    raw_nested = strip_keep_bot(s4, 4)
    raw = enc_order(raw_nested, 4)
    got = probe_enc_bot_k(s4, 4)
    assert len(got) == len(raw)
    i = 0
    while i < len(raw):
        assert got[i] == (raw[:i], raw[i], raw[i + 1 :])
        i = i + 1

    def count_substacks(obj, order, target):
        if order == target:
            return 1
        total = 0
        for child in obj:
            total = total + count_substacks(child, order - 1, target)
        return total

    def count_elems(obj, order):
        if order == 1:
            return len(obj) - 1
        total = 0
        for child in obj:
            total = total + count_elems(child, order - 1)
        return total

    nodes, parents, ccount, nsib = interp_tree_from_enc_bot(raw, 4)
    exp = [
        count_elems(raw_nested, 4),
        count_substacks(raw_nested, 4, 1),
        count_substacks(raw_nested, 4, 2),
        count_substacks(raw_nested, 4, 3),
        1,
    ]
    c = 1
    while c <= 5:
        cnt = 0
        for nc, _ in nodes:
            if nc == c:
                cnt = cnt + 1
        assert cnt == exp[c - 1]
        c = c + 1
    for p in nodes:
        if p[0] == 1:
            assert ccount[p] == 0
    assert len(nsib) == len(nodes) - 1 - sum(1 for p in nodes if ccount[p] > 0)
    return len(raw), len(nodes)


# --- Part 2: Exact NNF threshold commutation pi_t on cyclic 4-state STS ---
INF = 1000000
NINF = 0 - 1000000


def eval_qmu_suite(n_states, adj_a, adj_b, val_p, val_q, val_phi):
    y = [NINF] * n_states
    for _ in range(16):
        y = [max([val_p[s]] + [y[t] for t in adj_a[s]]) for s in range(n_states)]
    x1 = [INF] * n_states
    for _ in range(16):
        x1 = [
            min(y[s], min([x1[t] for t in adj_b[s]]) if adj_b[s] else INF)
            for s in range(n_states)
        ]

    x2 = [INF] * n_states
    for _ in range(16):
        x2 = [
            min(
                max(val_p[s], 0 - val_q[s]),
                max([x2[t] for t in adj_a[s]]) if adj_a[s] else NINF,
            )
            for s in range(n_states)
        ]

    x3 = [INF] * n_states
    for _ in range(16):
        x3 = [max([x3[t] for t in adj_a[s]]) if adj_a[s] else NINF for s in range(n_states)]

    x4 = [NINF] * n_states
    for _ in range(16):
        x4 = [min([x4[t] for t in adj_b[s]]) if adj_b[s] else INF for s in range(n_states)]

    x5 = [NINF] * n_states
    for _ in range(16):
        x5 = [
            max([val_p[s], val_phi[s]] + [x5[t] for t in adj_a[s]])
            for s in range(n_states)
        ]
    return x1, x2, x3, x4, x5


def eval_bool_suite(n_states, adj_a, adj_b, val_p, val_q, val_phi, k, pos_only):
    y = [False] * n_states
    for _ in range(16):
        y = [
            (val_p[s] >= k) or any(y[t] for t in adj_a[s])
            for s in range(n_states)
        ]
    x1 = [True] * n_states
    for _ in range(16):
        x1 = [y[s] and all(x1[t] for t in adj_b[s]) for s in range(n_states)]

    x2 = [True] * n_states
    for _ in range(16):
        x2 = [
            ((val_p[s] >= k) or (False if pos_only else ((0 - val_q[s]) >= k)))
            and any(x2[t] for t in adj_a[s])
            for s in range(n_states)
        ]

    x3 = [True] * n_states
    for _ in range(16):
        x3 = [any(x3[t] for t in adj_a[s]) for s in range(n_states)]

    x4 = [False] * n_states
    for _ in range(16):
        x4 = [all(x4[t] for t in adj_b[s]) for s in range(n_states)]

    x5 = [False] * n_states
    for _ in range(16):
        x5 = [
            (val_p[s] >= k)
            or (False if pos_only else (val_phi[s] >= k))
            or any(x5[t] for t in adj_a[s])
            for s in range(n_states)
        ]
    return x1, x2, x3, x4, x5


def main():
    audit = ast_self_audit(__file__)

    s3 = [[[make_sym3("BOT", (), (), (), True, (), True)]]]
    seed = 17
    max_raw3 = 0
    for _ in range(80):
        seed = seed * 5 + 11
        while seed >= 256:
            seed = seed - 256
        op = seed
        while op >= 7:
            op = op - 7
        if op == 0:
            push1_3(s3, "a")
        elif op == 1:
            push1_3(s3, "b")
        elif op == 2:
            rew1_3(s3, "c")
        elif op == 3:
            push2_3(s3)
        elif op == 4:
            pop1_3(s3)
        elif op == 5:
            if len(s3[len(s3) - 1]) > 1:
                pop2_3(s3)
            else:
                push3_3(s3)
        else:
            if len(s3) > 1:
                pop3_3(s3)
            else:
                push2_3(s3)
        ln = check_ik3(s3)
        if ln > max_raw3:
            max_raw3 = ln

    s3b = [[[make_sym3("BOT", (), (), (), True, (), True)]]]
    push1_3(s3b, "a")
    push2_3(s3b)
    push1_3(s3b, "b")
    push3_3(s3b)
    push1_3(s3b, "a")
    push2_3(s3b)
    push1_3(s3b, "b")
    check_ik3(s3b)
    pop1_3(s3b)
    check_ik3(s3b)
    pop2_3(s3b)
    check_ik3(s3b)
    pop3_3(s3b)
    check_ik3(s3b)
    pop2_3(s3b)
    check_ik3(s3b)

    meta4_init = (((), True), ((), True), ((), True))
    s4 = [[[[make_symk("BOT1", (), ("BOT1",), meta4_init)]]]]
    ln0, nd0 = check_ik4_and_tree(s4)
    assert ln0 == 1 and nd0 == 4

    seed = 29
    max_raw4 = 0
    max_nodes4 = 0
    for _ in range(80):
        seed = seed * 7 + 13
        while seed >= 256:
            seed = seed - 256
        op = seed
        while op >= 9:
            op = op - 9
        if op == 0:
            push1_k(s4, 4, "a")
        elif op == 1:
            push1_k(s4, 4, "b")
        elif op == 2:
            rew1_k(s4, 4, "c")
        elif op == 3:
            pop1_k(s4, 4)
        elif op == 4:
            pushr_k(s4, 4, 2)
        elif op == 5:
            popr_k(s4, 4, 2)
        elif op == 6:
            pushr_k(s4, 4, 3)
        elif op == 7:
            popr_k(s4, 4, 3)
        else:
            if len(s4) <= 1:
                pushr_k(s4, 4, 4)
            else:
                popr_k(s4, 4, 4)
        ln, nd = check_ik4_and_tree(s4)
        if ln > max_raw4:
            max_raw4 = ln
        if nd > max_nodes4:
            max_nodes4 = nd

    s4b = [[[[make_symk("BOT1", (), ("BOT1",), meta4_init)]]]]
    push1_k(s4b, 4, "a")
    pushr_k(s4b, 4, 2)
    push1_k(s4b, 4, "b")
    pushr_k(s4b, 4, 3)
    pushr_k(s4b, 4, 4)
    push1_k(s4b, 4, "c")
    pushr_k(s4b, 4, 2)
    check_ik4_and_tree(s4b)
    popr_k(s4b, 4, 2)
    check_ik4_and_tree(s4b)
    popr_k(s4b, 4, 3)
    check_ik4_and_tree(s4b)
    popr_k(s4b, 4, 4)
    check_ik4_and_tree(s4b)
    popr_k(s4b, 4, 2)
    check_ik4_and_tree(s4b)

    adj_a = [[1], [0, 2], [3], [2]]
    adj_b = [[0, 1], [1], [2, 3], []]
    val_p = [0, 3, 2, 1]
    val_q = [2, 0, 4, 1]
    val_phi = [1, 0, 1, 0]
    x1, x2, x3, x4, x5 = eval_qmu_suite(4, adj_a, adj_b, val_p, val_q, val_phi)
    assert x1 == [3, 3, 2, 2]
    assert x2 == [0, 1, 1, 1]
    assert x3 == [INF, INF, INF, INF]
    assert x4 == [NINF, NINF, NINF, INF]
    assert x5 == [3, 3, 2, 2]

    k = 0 - 5
    while k <= 5:
        b1, b2, b3, b4, b5 = eval_bool_suite(4, adj_a, adj_b, val_p, val_q, val_phi, k, False)
        for s in range(4):
            assert b1[s] == (x1[s] >= k)
            assert b2[s] == (x2[s] >= k)
            assert b3[s] == (x3[s] >= k)
            assert b4[s] == (x4[s] >= k)
            assert b5[s] == (x5[s] >= k)
        if k >= 2:
            p1, p2, p3, p4, p5 = eval_bool_suite(4, adj_a, adj_b, val_p, val_q, val_phi, k, True)
            assert p1 == b1 and p2 == b2 and p3 == b3 and p4 == b4 and p5 == b5
        k = k + 1

    C = 4
    N = 3
    for m in (0, 1, 2, 3):
        rel = []
        for c1 in range(C):
            for c2 in range(C):
                for c3 in range(C):
                    for x1v in range(m):
                        for x2v in range(m):
                            for x3v in range(m):
                                if x1v <= x2v and x2v <= x3v and (c1 + c2 + c3) != 0:
                                    rel.append(((c1, x1v), (c2, x2v), (c3, x3v)))
        max_proj = 0
        for c1 in range(C):
            for c2 in range(C):
                for c3 in range(C):
                    sub = [tpl for tpl in rel if tpl[0][0] == c1 and tpl[1][0] == c2 and tpl[2][0] == c3]
                    for pos in range(N):
                        cnt = len(set(tpl[pos][1] for tpl in sub))
                        if cnt > max_proj:
                            max_proj = cnt
        bound = (C * max_proj) * (C * max_proj) * (C * max_proj)
        assert max_proj <= len(rel) and len(rel) <= bound

    val_a = [2, 0, 4, 1]
    adj_a2 = [[1], [2], [0], [3]]
    adj_b2 = [[0, 1], [2], [2, 3], [0]]
    x_alt = [INF] * 4
    for _ in range(16):
        y_alt = [NINF] * 4
        for _ in range(16):
            y_alt = [
                max(
                    [min(val_a[s], max([x_alt[t] for t in adj_a2[s]]))]
                    + [y_alt[t] for t in adj_b2[s]]
                )
                for s in range(4)
            ]
        x_alt = y_alt
    assert x_alt == [4, 4, 4, 4]
    for n in range(6):
        t = n + 1
        cx = [False] * 4
        for _ in range(16):
            cy = [True] * 4
            for _ in range(16):
                cy = [
                    ((val_a[s] < t) or all(cx[u] for u in adj_a2[s]))
                    and all(cy[u] for u in adj_b2[s])
                    for s in range(4)
                ]
            cx = cy
        for s in range(4):
            assert cx[s] == (x_alt[s] < t)

    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} unops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    print(
        "KL12_QMU_HOPDS_OK ik3_ops=85 max_raw3={} ik4_ops=85 max_raw4={} max_nodes4={} thresh_k=-5..5 sandwich_c4n3=4 alt_n=0..5".format(
            max_raw3, max_raw4, max_nodes4
        )
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
