"""Pure-integer self-contained verifier for the minimal undecidability constant
m = 1 for DTA membership of unary NTA_{1,m} (Clemente, Lasota, and Piorkowski,
CONCUR 2020, Remark 5.4 and Section 6, pp. 42:14-42:15).

Uses only {ast, signal, sys}, exact integer rational pairs (num, den) reduced
via divmod-based Euclidean GCD, and ZERO // (FloorDiv), / (Div), or ** (Pow).

Suites:
1. Hardened AST self-audit of this file.
2. m = 0 exact determinization (NTA_{1,0} -> DTA_{1,0}) verified on three
   nondeterministic NTA_{1,0} instances across weakly monotonic timed words.
3. m = 1 full 4-component complement automaton A_A U A_B U A_C U A_D for a
   concrete 4-LCM (testing c++, c--, c==0?, (new=1, dec=1), lossy drops, and
   non-integer fake markers), plus exact deterministic circular-buffer DTA
   cross-check on every positive and adversarial test word.
"""
import ast
import signal
import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a = b
        b = r
    return a


def q_make(num, den=1):
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    qn, r1 = divmod(num, g)
    qd, r2 = divmod(den, g)
    assert r1 == 0 and r2 == 0
    return (qn, qd)


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_eq_int(a, n):
    return a[0] == n * a[1]


def q_gt_int(a, n):
    return a[0] > n * a[1]


def q_lt_int(a, n):
    return a[0] < n * a[1]


def q_between_01(a):
    return q_gt_int(a, 0) and q_lt_int(a, 1)


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_calls = {
        "eval", "exec", "input", "pow", "bytes", "bytearray",
        "chr", "ord", "float", "complex", "compile", "__import__",
    }
    forbidden_names = {"random", "float", "complex"}
    node_count = 0
    open_calls = 0
    floor_div_ops = 0
    saw_alarm = False

    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("import alias forbidden")
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex", "bytes"):
            raise AssertionError("float/complex/bytes literal forbidden")
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("Div/Pow forbidden")
        if isinstance(node, ast.FloorDiv):
            floor_div_ops += 1
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute):
            if node.attr == "argv" and isinstance(node.value, ast.Name) and node.value.id == "sys":
                raise AssertionError("sys.argv forbidden")
            if node.attr == "alarm" and isinstance(node.value, ast.Name) and node.value.id == "signal":
                saw_alarm = True
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls += 1
                    assert len(node.args) >= 1
                    assert isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__"

    assert open_calls == 1, open_calls
    assert floor_div_ops == 0, floor_div_ops
    assert saw_alarm
    return node_count, floor_div_ops, open_calls


# Guards strictly use integer constants in {0, 1}.
GUARDS = {
    "true": (lambda x: True, 0),
    "eq0": (lambda x: q_eq_int(x, 0), 0),
    "gt0": (lambda x: q_gt_int(x, 0), 0),
    "01": (lambda x: q_between_01(x), 1),
    "eq1": (lambda x: q_eq_int(x, 1), 1),
    "gt1": (lambda x: q_gt_int(x, 1), 1),
}


def check_weakly_mono(word):
    prev = q_make(0)
    for item in word:
        ts = item[1]
        assert q_le(prev, ts)
        prev = ts


def accepts_nta1(aut, word, max_const):
    init, acc, trans = aut
    check_weakly_mono(word)
    cur = {(q, q_make(0)) for q in init}
    for sym, ts in word:
        nxt = set()
        for q, mu in cur:
            x = q_sub(ts, mu)
            for gsym, gname, rst, q2 in trans.get(q, ()):
                if gsym != sym:
                    continue
                gfn, gconst = GUARDS[gname]
                assert gconst <= max_const
                if gfn(x):
                    nxt.add((q2, ts if rst else mu))
        cur = nxt
        if not cur:
            return False
    return any(q in acc for q, _ in cur)


def determinize_nta10(aut, alphabet):
    # Exact translation of any NTA_{1,0} to a complete DTA_{1,0}.
    init, acc, trans = aut
    start = frozenset((q, 1) for q in init)
    dfa_trans = {}
    seen = {start}
    queue = [start]
    while queue:
        st = queue.pop()
        for sym in alphabet:
            for d_bit in (0, 1):
                # d_bit == 0 means x == 0 (Delta t == 0); d_bit == 1 means x > 0.
                nxt = set()
                for q, eq in st:
                    eq_mid = eq if d_bit == 0 else 0
                    for gsym, gname, rst, q2 in trans.get(q, ()):
                        if gsym != sym:
                            continue
                        if gname == "true":
                            ok = True
                        elif gname == "eq0":
                            ok = (eq_mid == 1)
                        elif gname == "gt0":
                            ok = (eq_mid == 0)
                        else:
                            raise AssertionError("non-zero guard in NTA_{1,0}: " + gname)
                        if ok:
                            nxt.add((q2, 1 if rst else eq_mid))
                nf = frozenset(nxt)
                dfa_trans[(st, sym, d_bit)] = nf
                if nf not in seen:
                    seen.add(nf)
                    queue.append(nf)
    dfa_acc = {st for st in seen if any(q in acc for q, _ in st)}
    # Convert DFA over Sigma x {0, +} back to complete DTA_{1,0} resetting x on every step.
    dta_trans = {}
    for st in seen:
        edges = []
        for sym in alphabet:
            edges.append((sym, "eq0", True, dfa_trans[(st, sym, 0)]))
            edges.append((sym, "gt0", True, dfa_trans[(st, sym, 1)]))
        dta_trans[st] = edges
    # Verify determinism: exactly one eq0 and one gt0 edge per (state, symbol).
    for st in seen:
        keys = [(sym, gname) for sym, gname, _, _ in dta_trans[st]]
        assert len(keys) == len(set(keys)) == 2 * len(alphabet)
    return ({start}, dfa_acc, dta_trans)


def suite_m0_determinization():
    # Instance 1: nondeterministic choice of resetting x; accepts if some pair has same timestamp.
    a1 = (
        {"s0"}, {"acc"},
        {
            "s0": [("a", "true", True, "s0"), ("a", "true", True, "wait"), ("b", "true", True, "s0")],
            "wait": [("a", "eq0", False, "acc"), ("a", "gt0", False, "dead"), ("b", "gt0", False, "dead")],
            "acc": [("a", "true", False, "acc"), ("b", "true", False, "acc")],
        },
    )
    # Instance 2: accepts words containing an 'a' at t = 0 followed later (non-reset) by 'b' with x = 0.
    a2 = (
        {"s0"}, {"s2"},
        {
            "s0": [("a", "eq0", False, "s1"), ("a", "eq0", True, "s0"), ("b", "true", True, "s0")],
            "s1": [("a", "eq0", False, "s1"), ("b", "eq0", False, "s2")],
            "s2": [("a", "true", False, "s2"), ("b", "true", False, "s2")],
        },
    )
    # Instance 3: unary nondeterministic burst-parity automaton (accepts iff some burst has even length >= 2).
    a3 = (
        {"s0"}, {"done"},
        {
            "s0": [("a", "true", True, "s0"), ("a", "gt0", True, "p1"), ("a", "eq0", True, "p1")],
            "p1": [("a", "eq0", False, "p2")],
            "p2": [("a", "eq0", False, "p1"), ("a", "gt0", False, "done")],
            "done": [("a", "true", False, "done")],
        },
    )
    t0 = q_make(0)
    th = q_make(1, 2)
    t1 = q_make(1)
    t2 = q_make(3, 2)
    words_ab = [
        [],
        [("a", t0)],
        [("a", th)],
        [("a", t0), ("b", t0)],
        [("a", t0), ("a", t0), ("b", t0)],
        [("a", t0), ("a", th), ("b", th)],
        [("a", t0), ("b", th), ("a", th)],
        [("a", th), ("b", t1), ("a", t1)],
        [("b", t0), ("a", t1), ("a", t1), ("b", t2)],
        [("a", t0), ("b", t0), ("a", t1), ("b", t2)],
    ]
    d1 = determinize_nta10(a1, ("a", "b"))
    d2 = determinize_nta10(a2, ("a", "b"))
    for w in words_ab:
        assert accepts_nta1(a1, w, 0) == accepts_nta1(d1, w, 0), w
        assert accepts_nta1(a2, w, 0) == accepts_nta1(d2, w, 0), w

    words_u = [
        [],
        [("a", t0)],
        [("a", t0), ("a", t0)],
        [("a", t0), ("a", t0), ("a", t0)],
        [("a", t0), ("a", t0), ("a", t0), ("a", t1)],
        [("a", th), ("a", th), ("a", t1)],
        [("a", th), ("a", t1), ("a", t2)],
    ]
    d3 = determinize_nta10(a3, ("a",))
    for w in words_u:
        assert accepts_nta1(a3, w, 0) == accepts_nta1(d3, w, 0), w
    return len(words_ab) * 2 + len(words_u)


# 4-LCM encoding constants:
# Counter unit (s in 1..4, new in 0..1, dec in 0..1) -> length 4*(s-1) + 2*new + dec + 1 in 1..16.
def enc_unit(s, new, dec):
    return 4 * (s - 1) + 2 * new + dec + 1


def dec_unit(length):
    idx = length - 1
    s = exact_q(idx, 4) + 1
    rem = idx - 4 * (s - 1)
    new = exact_q(rem, 2)
    dec = rem - 2 * new
    return (s, new, dec)


def exact_q(num, den):
    q, _ = divmod(num, den)
    return q


def build_toy_lcm():
    # Toy 4-LCM with all 3 op types: c1++, c1--, c2++, c2==0?, c3++, c4++.
    states = ("q0", "q1", "q2", "q3")
    deltas = (
        ("q0", ("inc", 1), "q1"),
        ("q1", ("dec", 1), "q2"),
        ("q1", ("inc", 2), "q1"),
        ("q2", ("zero", 1), "q3"),
        ("q3", ("inc", 3), "q3"),
        ("q3", ("inc", 4), "q0"),
    )
    # Markers start at M0 = 17: (p, None) for u0, and (p, delta_idx) for i >= 1.
    marker_list = []
    marker_map = {}
    for p in states:
        item = (p, None)
        marker_map[item] = 17 + len(marker_list)
        marker_list.append(item)
    for p in states:
        for di, d in enumerate(deltas):
            if d[2] == p:
                item = (p, di)
                marker_map[item] = 17 + len(marker_list)
                marker_list.append(item)
    return states, deltas, marker_list, marker_map, 17, 16 + len(marker_list)


def build_rule_A(m0):
    init = {"start"}
    acc = {"acc", "start", "walk"} | {("next", k) for k in range(1, m0)}
    trans = {"acc": [("a", "true", False, "acc")]}
    trans["start"] = [("a", "gt0", False, "acc"), ("a", "eq0", True, ("next", 1))]
    for k in range(1, m0):
        trans[("next", k)] = [("a", "eq0", False, ("next", k + 1)), ("a", "gt0", False, "acc")]
    trans[("next", m0)] = [
        ("a", "eq0", False, ("next", m0)),
        ("a", "01", False, "walk"),
        ("a", "eq1", True, ("next", 1)),
        ("a", "gt1", False, "acc"),
    ]
    trans["walk"] = [
        ("a", "01", False, "walk"),
        ("a", "eq1", True, ("next", 1)),
        ("a", "gt1", False, "acc"),
    ]
    return (init, acc, trans)


def build_rule_B(m0):
    init = {"start"}
    acc = {"acc", "walk"} | {("next", k) for k in range(1, m0)}
    trans = {"acc": [("a", "true", False, "acc")]}
    trans["start"] = [("a", "true", False, "start"), ("a", "true", True, ("chk", 1))]
    for k in range(1, m0):
        trans[("chk", k)] = [("a", "eq0", False, ("chk", k + 1))]
    trans[("chk", m0)] = [
        ("a", "eq0", False, ("chk", m0)),
        ("a", "01", False, "walk"),
        ("a", "eq1", True, ("next", 1)),
        ("a", "gt1", False, "acc"),
    ]
    for k in range(1, m0):
        trans[("next", k)] = [("a", "eq0", False, ("next", k + 1)), ("a", "gt0", False, "acc")]
    trans[("next", m0)] = [
        ("a", "eq0", False, ("next", m0)),
        ("a", "01", False, "walk"),
        ("a", "eq1", True, ("next", 1)),
        ("a", "gt1", False, "acc"),
    ]
    trans["walk"] = [
        ("a", "01", False, "walk"),
        ("a", "eq1", True, ("next", 1)),
        ("a", "gt1", False, "acc"),
    ]
    return (init, acc, trans)


def build_rule_D_for_len(length, allowed, max_cap):
    init = {"start"}
    acc = {"acc", "walk", ("b", length)} | {
        ("at", c) for c in range(1, max_cap + 1) if c not in allowed
    }
    trans = {"acc": [("a", "true", False, "acc")]}
    trans["start"] = [("a", "true", False, "start"), ("a", "true", True, "after_prev")]
    trans["after_prev"] = [("a", "gt0", True, ("b", 1))]
    for k in range(1, length):
        trans[("b", k)] = [("a", "eq0", False, ("b", k + 1))]
    trans[("b", length)] = [
        ("a", "01", False, "walk"),
        ("a", "eq1", False, ("at", 1)),
        ("a", "gt1", False, "acc"),
    ]
    trans["walk"] = [
        ("a", "01", False, "walk"),
        ("a", "eq1", False, ("at", 1)),
        ("a", "gt1", False, "acc"),
    ]
    for c in range(1, max_cap + 1):
        nc = c + 1 if c < max_cap else max_cap
        lst = [("a", "eq1", False, ("at", nc))]
        if c not in allowed:
            lst.append(("a", "gt1", False, "acc"))
        trans[("at", c)] = lst
    return (init, acc, trans)


def build_rule_C_checker(lcm):
    # Checks condition (C) directly on the parsed burst-length sequence (equivalent to A_C with x=0/x>0).
    _, deltas, marker_list, _, m0, r_max = lcm

    def valid_bursts(bursts):
        if not bursts:
            return False
        for length in bursts:
            if length < 1 or length > r_max:
                return False
        # Split into marker + block pairs.
        if bursts[0] < m0:
            return False
        blocks = []
        i = 0
        while i < len(bursts):
            if bursts[i] < m0:
                return False
            mk_idx = bursts[i] - m0
            mk = marker_list[mk_idx]
            i += 1
            blk = []
            while i < len(bursts) and bursts[i] < m0:
                blk.append(bursts[i])
                i += 1
            blocks.append((mk, blk))
        # Last marker must be (q0, None) with empty u_0.
        last_mk, last_blk = blocks[-1]
        if last_mk != ("q0", None) or len(last_blk) != 0:
            return False
        # All earlier markers must carry a valid transition connecting to the next marker's state.
        n_blocks = len(blocks)
        for bi in range(n_blocks - 1):
            (p_cur, di_cur), blk = blocks[bi]
            if di_cur is None:
                return False
            src_st, op_cur, dst_st = deltas[di_cur]
            if dst_st != p_cur:
                return False
            p_next, _ = blocks[bi + 1][0]
            if src_st != p_next:
                return False
            if bi == n_blocks - 2 and op_cur[0] == "dec":
                return False
            op_prev = None
            if bi > 0:
                _, di_prev = blocks[bi - 1][0]
                op_prev = deltas[di_prev][1]
            # Validate counter ordering and (new, dec) counts.
            prev_s = 0
            new_cnt = {1: 0, 2: 0, 3: 0, 4: 0}
            dec_cnt = {1: 0, 2: 0, 3: 0, 4: 0}
            tot_cnt = {1: 0, 2: 0, 3: 0, 4: 0}
            for bl in blk:
                s, new, dec = dec_unit(bl)
                if s < prev_s:
                    return False
                prev_s = s
                tot_cnt[s] += 1
                new_cnt[s] += new
                dec_cnt[s] += dec
            for s in (1, 2, 3, 4):
                if op_cur == ("inc", s):
                    if new_cnt[s] > 1:
                        return False
                else:
                    if new_cnt[s] != 0:
                        return False
                if op_prev == ("dec", s):
                    if dec_cnt[s] != 1:
                        return False
                else:
                    if dec_cnt[s] != 0:
                        return False
                if op_cur == ("zero", s) or op_prev == ("zero", s):
                    if tot_cnt[s] != 0:
                        return False
        return True

    def parse_bursts_with_nta10(word):
        # Simulate resetting x := 0 on every letter and reading x == 0 vs x > 0.
        check_weakly_mono(word)
        if not word:
            return []
        bursts = []
        mu = q_make(0)
        cur_len = 0
        for _, ts in word:
            x = q_sub(ts, mu)
            if cur_len == 0:
                cur_len = 1
            elif q_eq_int(x, 0):
                cur_len += 1
            else:
                bursts.append(cur_len)
                cur_len = 1
            mu = ts
        bursts.append(cur_len)
        return bursts

    return lambda word: not valid_bursts(parse_bursts_with_nta10(word))


def dta_circular_buffer_accepts_enc(lcm, word):
    # Deterministic verifier mirroring the bounded-buffer DTA for L_enc(M) (constants {0, 1}).
    _, _, _, _, m0, r_max = lcm
    check_weakly_mono(word)
    if not word:
        return False
    # Each entry: [ts, length, is_first, matched_at_cur, eq1_prev]
    buf = []
    cur = None
    c_reject = build_rule_C_checker(lcm)
    if c_reject(word):
        return False

    def commit_cur(c_entry, active):
        t_c, len_c, is_first, _, _ = c_entry
        has_eq1_marker = False
        for b in active:
            t_b, len_b, _, _, eq1_flag = b
            if eq1_flag:
                if len_b >= m0:
                    has_eq1_marker = True
                    if len_c < m0:
                        return False
                    b[3] = True
                else:
                    s, new, _ = dec_unit(len_b)
                    if new == 0:
                        if len_c not in (4 * s - 3, 4 * s - 1):
                            return False
                        b[3] = True
        if len_c >= m0 and not is_first and not has_eq1_marker:
            return False
        return True

    for idx, (_, ts) in enumerate(word):
        if idx == 0:
            if q_gt_int(ts, 0):
                return False
            cur = [ts, 1, True, False, False]
            continue
        if q_eq_int(q_sub(ts, cur[0]), 0):
            cur[1] += 1
            if cur[1] > r_max:
                return False
        else:
            if not commit_cur(cur, buf):
                return False
            buf.append(cur)
            # Retire strictly expired bursts (t_new - t_b > 1) and record eq1 for the new burst.
            nxt_buf = []
            for b in buf:
                diff = q_sub(ts, b[0])
                if q_gt_int(diff, 1):
                    if b[1] >= m0:
                        if not b[3]:
                            return False
                    else:
                        _, new, _ = dec_unit(b[1])
                        if new == 0 and not b[3]:
                            return False
                else:
                    b[4] = q_eq_int(diff, 1)
                    nxt_buf.append(b)
            buf = nxt_buf
            cur = [ts, 1, False, False, False]

    # Commit final burst (must be a marker at an integer timestamp),
    # and reject if any active (unexpired) new=0 counter burst remains unmatched.
    if not commit_cur(cur, buf):
        return False
    if cur[1] < m0:
        return False
    if not cur[2]:
        if not any(b[4] and b[1] >= m0 for b in buf):
            return False
    for b in buf:
        if b[1] < m0:
            _, new, _ = dec_unit(b[1])
            if new == 0 and not b[3]:
                return False
    return True


def mk_unary(pairs):
    out = []
    for ts, cnt in pairs:
        out.extend([("a", ts)] * cnt)
    return out


def suite_m1_unary_4lcm():
    lcm = build_toy_lcm()
    _, deltas, _, marker_map, m0, _ = lcm
    # Delta indices:
    # 0: q0 --c1++--> q1
    # 1: q1 --c1-- --> q2
    # 2: q1 --c2++--> q1
    # 3: q2 --c1==0?--> q3
    r_q0_bot = marker_map[("q0", None)]
    r_q1_d0 = marker_map[("q1", 0)]
    r_q1_d2 = marker_map[("q1", 2)]
    r_q2_d1 = marker_map[("q2", 1)]
    r_q3_d3 = marker_map[("q3", 3)]

    a_a = build_rule_A(m0)
    a_b = build_rule_B(m0)
    a_c = build_rule_C_checker(lcm)
    a_d_list = []
    for s in (1, 2, 3, 4):
        allowed = {4 * s - 3, 4 * s - 1}
        for new_len in (4 * s - 3, 4 * s - 2):
            a_d_list.append((new_len, build_rule_D_for_len(new_len, allowed, m0)))

    def comp_accepts(word):
        if accepts_nta1(a_a, word, 1):
            return "A"
        if accepts_nta1(a_b, word, 1):
            return "B"
        if a_c(word):
            return "C"
        for new_len, aut in a_d_list:
            if accepts_nta1(aut, word, 1):
                return "D" + str(new_len)
        return None

    # Valid run 1 (n = 0): (q0, 0).
    w_n0 = mk_unary([(q_make(0), r_q0_bot)])
    # Valid run 2 (n = 4):
    # q0 --c1++--> q1 (1,0,0,0) --c2++--> q1 (1,1,0,0) --c1-- --> q2 (0,1,0,0) --c1==0?--> q3 (0,1,0,0)
    # Reversed: r_q3_d3 u4 r_q2_d1 u3 r_q1_d2 u2 r_q1_d0 u1 r_q0_bot u0
    # c2 unit alive in u2,u3,u4 at frac 1/3: new=1 in u2, new=0 in u3, u4.
    # c1 unit alive in u1,u2 at frac 1/5: new=1,dec=0 in u1; new=0,dec=1 in u2.
    w_valid = mk_unary([
        (q_make(0), r_q3_d3), (q_make(1, 3), enc_unit(2, 0, 0)),
        (q_make(1), r_q2_d1), (q_make(4, 3), enc_unit(2, 0, 0)),
        (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 1, 0)),
        (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
        (q_make(4), r_q0_bot),
    ])
    # Valid run 3 (lossy drop): c2 created in u2, kept in u3, dropped in u4.
    w_lossy = mk_unary([
        (q_make(0), r_q3_d3),
        (q_make(1), r_q2_d1), (q_make(4, 3), enc_unit(2, 0, 0)),
        (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 1, 0)),
        (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
        (q_make(4), r_q0_bot),
    ])
    # Valid run 4 (n = 2): immediate c1++ then c1-- produces (1, new=1, dec=1) in u1.
    w_new_dec = mk_unary([
        (q_make(0), r_q2_d1),
        (q_make(1), r_q1_d0), (q_make(6, 5), enc_unit(1, 1, 1)),
        (q_make(2), r_q0_bot),
    ])
    for name, w in (("n0", w_n0), ("valid4", w_valid), ("lossy", w_lossy), ("new_dec", w_new_dec)):
        r = comp_accepts(w)
        assert r is None, (name, r)
        assert dta_circular_buffer_accepts_enc(lcm, w), name

    # Adversarial tests: (word, expected_component_prefix)
    bad_cases = [
        ("empty", [], "A"),
        ("t1_gt_0", mk_unary([(q_make(1, 2), r_q0_bot)]), "A"),
        ("short_marker", mk_unary([(q_make(0), 10)]), "A"),
        ("skipped_int", mk_unary([(q_make(0), r_q1_d0), (q_make(2), r_q0_bot)]), "A"),
        ("eof_between_int", mk_unary([(q_make(0), r_q1_d0), (q_make(1, 2), enc_unit(1, 1, 0))]), "A"),
        ("fake_nonint_marker", mk_unary([
            (q_make(0), r_q1_d0),
            (q_make(1, 2), r_q0_bot),
            (q_make(1), r_q0_bot),
        ]), "B"),
        ("fake_nonint_marker_paired", mk_unary([
            (q_make(0), r_q3_d3),
            (q_make(1, 2), r_q1_d0),
            (q_make(1), r_q2_d1),
            (q_make(3, 2), r_q1_d0),
            (q_make(2), r_q1_d2),
            (q_make(3), r_q1_d0),
            (q_make(4), r_q0_bot),
        ]), "B"),
        ("wrong_order_counters", mk_unary([
            (q_make(0), r_q3_d3),
            (q_make(1), r_q2_d1), (q_make(4, 3), enc_unit(2, 0, 0)), (q_make(3, 2), enc_unit(1, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 1, 0)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "C"),
        ("missing_dec_flag", mk_unary([
            (q_make(0), r_q3_d3), (q_make(1, 3), enc_unit(2, 0, 0)),
            (q_make(1), r_q2_d1), (q_make(4, 3), enc_unit(2, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 0)), (q_make(7, 3), enc_unit(2, 1, 0)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "C"),
        ("zero_test_violated", mk_unary([
            (q_make(0), r_q3_d3), (q_make(1, 5), enc_unit(1, 0, 0)),
            (q_make(1), r_q2_d1), (q_make(6, 5), enc_unit(1, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "C"),
        ("bad_transition", mk_unary([
            (q_make(0), r_q2_d1),
            (q_make(1), r_q0_bot),
        ]), "C"),
        ("shifted_t_plus_1", mk_unary([
            (q_make(0), r_q3_d3), (q_make(1, 3), enc_unit(2, 0, 0)),
            (q_make(1), r_q2_d1), (q_make(3, 2), enc_unit(2, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 1, 0)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "D"),
        ("missing_t_plus_1", mk_unary([
            (q_make(0), r_q3_d3), (q_make(1, 3), enc_unit(2, 0, 0)),
            (q_make(1), r_q2_d1),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 1, 0)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "D"),
        ("wrong_counter_at_t_plus_1", mk_unary([
            (q_make(0), r_q3_d3), (q_make(1, 3), enc_unit(2, 0, 0)),
            (q_make(1), r_q2_d1), (q_make(4, 3), enc_unit(2, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)), (q_make(7, 3), enc_unit(2, 0, 0)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "D"),
        ("match_against_dec1_rejected", mk_unary([
            (q_make(0), r_q3_d3),
            (q_make(1), r_q2_d1), (q_make(6, 5), enc_unit(1, 0, 0)),
            (q_make(2), r_q1_d2), (q_make(11, 5), enc_unit(1, 0, 1)),
            (q_make(3), r_q1_d0), (q_make(16, 5), enc_unit(1, 1, 0)),
            (q_make(4), r_q0_bot),
        ]), "C"),
        ("match_dec1_only_d", mk_unary([
            (q_make(0), r_q2_d1), (q_make(1, 5), enc_unit(1, 0, 0)),
            (q_make(1), r_q1_d0), (q_make(6, 5), enc_unit(1, 1, 1)),
            (q_make(2), r_q0_bot),
        ]), "D"),
        ("u0_nonempty", mk_unary([
            (q_make(0), r_q0_bot), (q_make(1, 2), enc_unit(1, 1, 0)),
        ]), "A"),
        ("u0_nonempty_int_end", mk_unary([
            (q_make(0), r_q0_bot), (q_make(1), r_q0_bot),
        ]), "C"),
        ("u1_new0_no_match", mk_unary([
            (q_make(0), r_q1_d0), (q_make(1, 5), enc_unit(1, 0, 0)),
            (q_make(1), r_q0_bot),
        ]), "D"),
    ]
    for name, w, expected_prefix in bad_cases:
        got = comp_accepts(w)
        assert got is not None and got.startswith(expected_prefix), (name, expected_prefix, got)
        assert not dta_circular_buffer_accepts_enc(lcm, w), name

    # B1 regression test: 4-LCM with decrement transition out of initial state q0
    bug_states = ["q0", "q1"]
    bug_deltas = [("q0", ("dec", 1), "q1"), ("q1", ("inc", 1), "q1")]
    bug_markers = []
    bug_mmap = {}
    for p in bug_states:
        if p == "q0":
            bug_mmap[(p, None)] = 17 + len(bug_markers)
            bug_markers.append((p, None))
        for di, d in enumerate(bug_deltas):
            if d[2] == p:
                bug_mmap[(p, di)] = 17 + len(bug_markers)
                bug_markers.append((p, di))
    lcm_bug = (bug_states, bug_deltas, bug_markers, bug_mmap, 17, 16 + len(bug_markers))
    bug_c = build_rule_C_checker(lcm_bug)
    b_q0_bot = bug_mmap[("q0", None)]
    b_q1_d0 = bug_mmap[("q1", 0)]
    b_q1_d1 = bug_mmap[("q1", 1)]
    bug_words = [
        ("q0_dec_n1", mk_unary([(q_make(0), b_q1_d0), (q_make(1), b_q0_bot)])),
        ("q0_dec_n3", mk_unary([
            (q_make(0), b_q1_d1), (q_make(1, 5), enc_unit(1, 1, 0)), (q_make(2, 5), enc_unit(1, 0, 0)),
            (q_make(1), b_q1_d1), (q_make(7, 5), enc_unit(1, 1, 0)),
            (q_make(2), b_q1_d0),
            (q_make(3), b_q0_bot),
        ])),
    ]
    for name, bw in bug_words:
        assert bug_c(bw), name
        assert not dta_circular_buffer_accepts_enc(lcm_bug, bw), name

    # Verify unit bijection 1..16.
    seen = set()
    for s in (1, 2, 3, 4):
        for new in (0, 1):
            for dec in (0, 1):
                code = enc_unit(s, new, dec)
                assert 1 <= code <= 16
                assert dec_unit(code) == (s, new, dec)
                seen.add(code)
    assert seen == set(range(1, 17))
    return 4 + len(bad_cases) + len(bug_words)


def main():
    signal.alarm(30)
    node_count, floor_div_ops, open_calls = ast_self_audit()
    m0_tests = suite_m0_determinization()
    m1_tests = suite_m1_unary_4lcm()
    print(
        "PASS"
        + " ast_nodes=" + str(node_count)
        + " floor_div_ops=" + str(floor_div_ops)
        + " open_calls=" + str(open_calls)
        + " m0_tests=" + str(m0_tests)
        + " m1_tests=" + str(m1_tests)
        + " unit_bijection=16"
        + " rules=A,B,C,D"
        + " dta_buffer=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
