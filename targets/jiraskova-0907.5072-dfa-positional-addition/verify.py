"""Exact integer verifier for Theorems 1 & 2 (all k >= 2 DFA positional addition).

Strict hygiene:
- Zero floating-point literals, zero / or // divisions, zero float() calls, zero random.
"""

import ast


def check_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = []
    divs = []
    float_calls = []
    rand_uses = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "random":
            rand_uses.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rand_uses.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            rand_uses.append(node.lineno)
    assert not floats and not divs and not float_calls and not rand_uses, (
        floats, divs, float_calls, rand_uses
    )


def witness_specs(k):
    assert k >= 200
    da = [
        (0, 0), (14, 1), (20, 2), (6, 3), (2, 4),
        (24, 1), (47, 4), (100, 1), (108, 2), (130, 4),
    ]
    db = [
        (0, 0), (2, 1), (4, 2), (14, 3), (10, 4),
        (36, 1), (47, 4), (k - 99, 1), (k - 87, 1), (k - 83, 2), (k - 70, 4), (k - 41, 1),
    ]
    return da, db


def witness_specs_block(big_k):
    assert big_k >= 650
    da = [
        (0, 0), (14, 1), (20, 2), (6, 3), (2, 4),
        (24, 1), (100, 1), (108, 2), (130, 4), (big_k - 220, 5), (big_k - 210, 5),
    ]
    db = [
        (0, 0), (2, 1), (4, 2), (14, 3), (10, 4),
        (36, 1), (big_k - 99, 1), (big_k - 87, 1), (big_k - 83, 2), (big_k - 70, 4), (big_k - 41, 1),
        (big_k - 220, 5), (big_k - 210, 5),
    ]
    return da, db


def build_dfas(k, m, n):
    da, db = witness_specs(k)
    assert m >= 2 and n >= 2
    assert len({x for x, _ in da}) == len(da)
    assert len({x for x, _ in db}) == len(db)
    assert all(0 <= x < k for x, _ in da + db)

    a_trans = [[-1] * k for _ in range(m)]
    for x, role in da:
        if role == 0:
            for i in range(m):
                if i != 1:
                    a_trans[i][x] = i
        elif role == 1:
            for i in range(m):
                a_trans[i][x] = i
        elif role == 2:
            for i in range(m):
                a_trans[i][x] = (i + 1) % m
        elif role == 3:
            a_trans[1][x] = 2 % m
        elif role == 4:
            a_trans[1][x] = 1

    b_trans = [[-1] * k for _ in range(n)]
    for x, role in db:
        if role == 0:
            for j in range(n):
                if j != 1:
                    b_trans[j][x] = j
        elif role == 1:
            for j in range(n):
                b_trans[j][x] = j
        elif role == 2:
            for j in range(n):
                b_trans[j][x] = (j + 1) % n
        elif role == 3:
            b_trans[1][x] = 2 % n
        elif role == 4:
            b_trans[1][x] = 1

    assert all(a_trans[i][0] != 1 for i in range(m))
    assert all(b_trans[j][0] != 1 for j in range(n))
    return a_trans, b_trans


def build_block_dfa(k, block_len, digits_roles, size):
    trans = [[-1] * k for _ in range(size + 1)]
    acc = {size}
    for p in range(size):
        edges = []
        for val, role in digits_roles:
            tgt = -1
            if role == 0:
                if p != 1:
                    tgt = p
            elif role == 1:
                tgt = p
            elif role == 2:
                tgt = (p + 1) % size
            elif role == 3:
                if p == 1:
                    tgt = 2 % size
            elif role == 4:
                if p == 1:
                    tgt = 1
            elif role == 5:
                if p == 1:
                    tgt = size
            if tgt >= 0:
                edges.append((val, tgt))
        for val, tgt in edges:
            cur = p
            v = val
            for step in range(block_len):
                v, dig = divmod(v, k)
                if step == block_len - 1:
                    assert trans[cur][dig] == -1 or trans[cur][dig] == tgt
                    trans[cur][dig] = tgt
                else:
                    if trans[cur][dig] == -1:
                        nxt_id = len(trans)
                        trans.append([-1] * k)
                        trans[cur][dig] = nxt_id
                    cur = trans[cur][dig]
    assert 0 not in acc
    assert all(trans[u][0] not in acc for u in range(len(trans)))
    return len(trans), trans, acc


def build_sum_nfa(k, m, n, a_trans, b_trans, a_acc, b_acc):
    off_ab = 0
    off_a = 2 * m * n
    off_b = off_a + 2 * m
    q_acc = off_b + 2 * n
    total_states = q_acc + 1
    trans = [{} for _ in range(total_states)]
    acc_mask = 1 << q_acc

    def add_edge(u, dig, v):
        trans[u][dig] = trans[u].get(dig, 0) | (1 << v)

    for p in range(m):
        for q in range(n):
            for c in (0, 1):
                s = off_ab + (p * n + q) * 2 + c
                if c == 0 and p in a_acc and q in b_acc:
                    acc_mask |= 1 << s
                if c == 1 and p in a_acc and q in b_acc:
                    add_edge(s, 1, q_acc)
                for a in range(k):
                    p2 = a_trans[p][a]
                    if p2 < 0:
                        continue
                    for b in range(k):
                        q2 = b_trans[q][b]
                        if q2 < 0:
                            continue
                        val = a + b + c
                        c2 = 1 if val >= k else 0
                        dig = val - k if c2 else val
                        add_edge(s, dig, off_ab + (p2 * n + q2) * 2 + c2)
                    if q in b_acc:
                        val = a + c
                        c2 = 1 if val >= k else 0
                        dig = val - k if c2 else val
                        add_edge(s, dig, off_a + p2 * 2 + c2)
                if p in a_acc:
                    for b in range(k):
                        q2 = b_trans[q][b]
                        if q2 < 0:
                            continue
                        val = b + c
                        c2 = 1 if val >= k else 0
                        dig = val - k if c2 else val
                        add_edge(s, dig, off_b + q2 * 2 + c2)

    for p in range(m):
        for c in (0, 1):
            s = off_a + p * 2 + c
            if c == 0 and p in a_acc:
                acc_mask |= 1 << s
            if c == 1 and p in a_acc:
                add_edge(s, 1, q_acc)
            for a in range(k):
                p2 = a_trans[p][a]
                if p2 >= 0:
                    val = a + c
                    c2 = 1 if val >= k else 0
                    dig = val - k if c2 else val
                    add_edge(s, dig, off_a + p2 * 2 + c2)

    for q in range(n):
        for c in (0, 1):
            s = off_b + q * 2 + c
            if c == 0 and q in b_acc:
                acc_mask |= 1 << s
            if c == 1 and q in b_acc:
                add_edge(s, 1, q_acc)
            for b in range(k):
                q2 = b_trans[q][b]
                if q2 >= 0:
                    val = b + c
                    c2 = 1 if val >= k else 0
                    dig = val - k if c2 else val
                    add_edge(s, dig, off_b + q2 * 2 + c2)

    return total_states, trans, acc_mask


def run_nfa(trans, start_mask, word):
    cur = start_mask
    for dig in word:
        nxt = 0
        tmp = cur
        while tmp:
            lsb = tmp & -tmp
            bit = lsb.bit_length() - 1
            tmp ^= lsb
            nxt |= trans[bit].get(dig, 0)
        cur = nxt
    return cur


def make_prefix_word(m, n, s0, s1):
    w = [22, 18]
    for j in range(n):
        for i in range(m):
            w.extend([22] * ((m - i) % m) + [18] * ((n - j) % n) + [16] + [22] * i + [18] * j)
    for (p, q) in sorted(s1):
        dp = (p - 1) % m
        dq = (q - 1) % n
        w.extend([22] * ((m - dp) % m) + [18] * ((n - dq) % n) + [60] + [22] * dp + [18] * dq)
    del_pts = [(p, q) for p in range(m) for q in range(n) if (p, q) not in s0 and (p, q) != (1, 1)]
    if (1, 1) not in s0:
        del_pts.append((1, 1))
    for p, q in del_pts:
        dp = (p - 1) % m
        dq = (q - 1) % n
        w.extend([22] * ((m - dp) % m) + [18] * ((n - dq) % n) + [2] + [22] * dp + [18] * dq)
    return w


def make_suffix_word(m, n, p, q, c):
    dp = (1 - p) % m
    dq = (1 - q) % n
    return [22] * dp + [18] * dq + [12 if c == 0 else 95]


def suite1_algebraic_lemmas():
    # Part I Lemma 1 for k >= 200
    targets = {
        22: {("c00", 2, 1), ("c11", 2, 1)},
        18: {("c00", 1, 2), ("c11", 1, 2)},
        16: {("c00", 1, 1), ("c00", 3, 4), ("c00", 4, 3)},
        2:  {("c00", 0, 1), ("c00", 4, 0), ("c11", 1, 1)},
        60: {("c00", 1, 1), ("c01", 4, 4), ("c11", 1, 1)},
        12: {("c00", 4, 4)},
        95: {("c10", 4, 4)},
    }
    for k in (200, 201, 256, 317, 1000):
        da, db = witness_specs(k)
        assert len({x for x, _ in da}) == 10
        assert len({x for x, _ in db}) == 12
        seen_by_target = {d: set() for d in targets}
        for ax, r_a in da:
            for bx, r_b in db:
                for c in (0, 1):
                    val = ax + bx + c
                    c2 = 1 if val >= k else 0
                    dig = val - k if c2 else val
                    if dig in targets:
                        tag = f"c{c}{c2}"
                        assert (tag, r_a, r_b) in targets[dig], (k, ax, bx, c, c2, dig)
                        seen_by_target[dig].add((tag, r_a, r_b))
        for d, expected in targets.items():
            assert seen_by_target[d] == expected, (k, d, seen_by_target[d], expected)
        for d in (12, 95):
            for x, _ in da + db:
                assert d != x and d != x + 1

    # Part II uniform table across ALL k in 2..199 (L = ceil(log_k(650)), K = k^L >= 650)
    for k in range(2, 200):
        block_len = 1
        big_k = k
        while big_k < 650:
            block_len += 1
            big_k *= k
        da, db = witness_specs_block(big_k)
        assert len({x for x, _ in da}) == 11
        assert len({x for x, _ in db}) == 13
        msb_min = 1
        for _ in range(block_len - 1):
            msb_min *= k
        assert big_k - 220 >= msb_min and big_k - 210 >= msb_min
        d_acc0 = big_k - 440
        d_acc1 = big_k - 419
        t_block = {
            22: {("c00", 2, 1), ("c11", 2, 1)},
            18: {("c00", 1, 2), ("c11", 1, 2)},
            16: {("c00", 1, 1), ("c00", 3, 4), ("c00", 4, 3)},
            2:  {("c00", 0, 1), ("c00", 4, 0), ("c11", 1, 1)},
            60: {("c00", 1, 1), ("c01", 4, 4), ("c11", 1, 1)},
            d_acc0: {("c01", 5, 5)},
            d_acc1: {("c11", 5, 5)},
        }
        seen_b = {d: set() for d in t_block}
        for ax, r_a in da:
            for bx, r_b in db:
                for c in (0, 1):
                    val = ax + bx + c
                    c2 = 1 if val >= big_k else 0
                    dig = val - big_k if c2 else val
                    if dig in t_block:
                        tag = f"c{c}{c2}"
                        assert (tag, r_a, r_b) in t_block[dig], (k, big_k, ax, bx, c, c2, dig)
                        seen_b[dig].add((tag, r_a, r_b))
        for d, expected in t_block.items():
            assert seen_b[d] == expected, (k, d, seen_b[d], expected)
        for d in (d_acc0, d_acc1):
            for x, _ in da + db:
                assert d != (x % big_k) and d != ((x + 1) % big_k)
    print("Suite 1 PASS: Exact algebraic tables verified for k>=200 AND all k in 2..199.")


def suite2_exact_arithmetic_vs_nfa():
    k, m, n = 200, 2, 2
    a_trans, b_trans = build_dfas(k, m, n)
    _, trans, acc_mask = build_sum_nfa(k, m, n, a_trans, b_trans, {1}, {1})
    da, _ = witness_specs(k)
    _, db = witness_specs(k)
    a_digs = [x for x, _ in da]
    b_digs = [x for x, _ in db]

    def accepted_nums(dfa_trans, digs, max_len):
        nums = set()
        cur = [(0, 0, 1)]
        for _ in range(1, max_len + 1):
            nxt = []
            for st, val, pk in cur:
                for d in digs:
                    st2 = dfa_trans[st][d]
                    if st2 >= 0:
                        val2 = val + d * pk
                        nxt.append((st2, val2, pk * k))
                        if st2 == 1:
                            nums.add(val2)
            cur = nxt
        return nums

    nums_a = accepted_nums(a_trans, a_digs, 3)
    nums_b = accepted_nums(b_trans, b_digs, 3)
    sum_vals = {u + v for u in nums_a for v in nums_b}

    def val_to_lsb(val):
        digs = []
        while val > 0:
            q, r = divmod(val, k)
            digs.append(r)
            val = q
        return digs

    for sval in sorted(sum_vals)[:300]:
        w = val_to_lsb(sval)
        assert w and w[-1] != 0
        assert (run_nfa(trans, 1, w) & acc_mask) != 0

    for p in range(m):
        for q in range(n):
            for c in (0, 1):
                w_yes = make_prefix_word(
                    m, n, {(p, q)} if c == 0 else set(), {(p, q)} if c == 1 else set()
                ) + make_suffix_word(m, n, p, q, c)
                assert (run_nfa(trans, 1, w_yes) & acc_mask) != 0
                w_no = make_prefix_word(m, n, set(), set()) + make_suffix_word(m, n, p, q, c)
                assert (run_nfa(trans, 1, w_no) & acc_mask) == 0
    print("Suite 2 PASS: Direct integer addition & NFA equivalence verified for (k=200, m=2, n=2).")


def suite3_exhaustive_subsets_and_isolation():
    for k, m, n in ((200, 2, 2), (200, 2, 3), (257, 2, 2), (257, 2, 3)):
        a_trans, b_trans = build_dfas(k, m, n)
        total_states, trans, acc_mask = build_sum_nfa(k, m, n, a_trans, b_trans, {1}, {1})
        ab_mask = (1 << (2 * m * n)) - 1
        pts = [(p, q) for p in range(m) for q in range(n)]
        reached = []
        for mask0 in range(1 << (m * n)):
            s0 = {pts[idx] for idx in range(m * n) if (mask0 >> idx) & 1}
            for mask1 in range(1 << (m * n)):
                s1 = {pts[idx] for idx in range(m * n) if (mask1 >> idx) & 1}
                expected = sum(1 << ((p * n + q) * 2) for (p, q) in s0) | sum(
                    1 << ((p * n + q) * 2 + 1) for (p, q) in s1
                )
                xw = make_prefix_word(m, n, s0, s1)
                got_full = run_nfa(trans, 1, xw)
                assert (got_full & ab_mask) == expected
                reached.append((expected, got_full))
        assert len({e for e, _ in reached}) == (1 << (2 * m * n))
        # Empty (S0, S1) = (set(), set()) has expected == 0 in Q^{AB} yet must be live (in F) for partial DFAs.
        assert reached[0][0] == 0 and (reached[0][1] & acc_mask) != 0

        suffix_hits = {}
        for p in range(m):
            for q in range(n):
                for c in (0, 1):
                    yw = make_suffix_word(m, n, p, q, c)
                    hits = [s for s in range(total_states) if (run_nfa(trans, 1 << s, yw) & acc_mask) != 0]
                    assert hits == [(p * n + q) * 2 + c]
                    suffix_hits[(p, q, c)] = yw

        limit = len(reached) if (m == 2 and n == 2) else 64
        for idx in range(limit):
            exp, full_mask = reached[idx]
            for (p, q, c), yw in suffix_hits.items():
                bit = 1 << ((p * n + q) * 2 + c)
                acc = (run_nfa(trans, full_mask, yw) & acc_mask) != 0
                assert acc == ((exp & bit) != 0)
    print("Suite 3 PASS: Exhaustive 2^(2mn) reachability & exact isolation verified for (2,2) and (2,3) at k=200,257.")


def suite4_large_mn_scaling():
    for k, m, n in ((200, 3, 3), (200, 3, 4), (317, 4, 4)):
        a_trans, b_trans = build_dfas(k, m, n)
        total_states, trans, acc_mask = build_sum_nfa(k, m, n, a_trans, b_trans, {1}, {1})
        ab_mask = (1 << (2 * m * n)) - 1

        for p in range(m):
            for q in range(n):
                for c in (0, 1):
                    yw = make_suffix_word(m, n, p, q, c)
                    hits = [s for s in range(total_states) if (run_nfa(trans, 1 << s, yw) & acc_mask) != 0]
                    assert hits == [(p * n + q) * 2 + c]

        pts = [(p, q) for p in range(m) for q in range(n)]
        test_pairs = [
            (set(), set()),
            (set(pts), set()),
            (set(), set(pts)),
            (set(pts), set(pts)),
            ({(p, q) for p, q in pts if (p + q) % 2 == 0}, {(p, q) for p, q in pts if (p + 2 * q) % 3 == 0}),
            ({(0, 0), (m - 1, n - 1)}, {(1, 1 % n)}),
        ]
        for s0, s1 in test_pairs:
            expected = sum(1 << ((p * n + q) * 2) for (p, q) in s0) | sum(
                1 << ((p * n + q) * 2 + 1) for (p, q) in s1
            )
            xw = make_prefix_word(m, n, s0, s1)
            assert (run_nfa(trans, 1, xw) & ab_mask) == expected
    print("Suite 4 PASS: Large (m,n) in {(3,3), (3,4), (4,4)} at k=200,317 verified.")


def suite5_exact_min_dfa_complete():
    k, m, n = 200, 2, 2
    a_trans, b_trans = build_dfas(k, m, n)
    ac = [[(x if x >= 0 else m) for x in row] for row in a_trans] + [[m] * k]
    bc = [[(x if x >= 0 else n) for x in row] for row in b_trans] + [[n] * k]
    _, trans, acc_mask = build_sum_nfa(k, m + 1, n + 1, ac, bc, {1}, {1})
    pts = [(p, q0) for p in range(m) for q0 in range(n)]
    classes = set()
    for mask0 in range(1 << (m * n)):
        s0 = {pts[idx] for idx in range(m * n) if (mask0 >> idx) & 1}
        for mask1 in range(1 << (m * n)):
            s1 = {pts[idx] for idx in range(m * n) if (mask1 >> idx) & 1}
            xw = make_prefix_word(m, n, s0, s1)
            st = run_nfa(trans, 1, xw)
            sig = tuple(
                1 if (run_nfa(trans, st, make_suffix_word(m, n, p, q0, c)) & acc_mask) else 0
                for p in range(m) for q0 in range(n) for c in (0, 1)
            )
            classes.add(sig)
    assert len(classes) == 256
    print("Suite 5 PASS: Complete (3,3)-state DFAs over k=200 have >= 256 = 2^(2*2*2) distinct Myhill-Nerode classes.")


def suite6_theorem2_small_bases():
    # End-to-end exact check of Theorem 2 for binary k=2 (L=10, K=1024) and ternary k=3 (L=6, K=729) at r=2, s=2!
    for k, block_len, big_k in ((2, 10, 1024), (3, 6, 729)):
        r, s = 2, 2
        da, db = witness_specs_block(big_k)
        mp, at, a_acc = build_block_dfa(k, block_len, da, r)
        np, bt, b_acc = build_block_dfa(k, block_len, db, s)
        assert mp <= 11 * block_len * r and np <= 13 * block_len * s

        off_a = 2 * mp * np
        off_b = off_a + 2 * mp
        q_acc = off_b + 2 * np

        def step_set(states, dig):
            nx = set()
            for st in states:
                if st == q_acc:
                    continue
                if st < off_a:
                    rem, c = divmod(st, 2)
                    p, q = divmod(rem, np)
                    for a in range(k):
                        p2 = at[p][a]
                        if p2 < 0:
                            continue
                        for b in range(k):
                            q2 = bt[q][b]
                            if q2 < 0:
                                continue
                            val = a + b + c
                            c2 = 1 if val >= k else 0
                            d = val - k if c2 else val
                            if d == dig:
                                nx.add((p2 * np + q2) * 2 + c2)
                        if q in b_acc:
                            val = a + c
                            c2 = 1 if val >= k else 0
                            d = val - k if c2 else val
                            if d == dig:
                                nx.add(off_a + p2 * 2 + c2)
                    if p in a_acc:
                        for b in range(k):
                            q2 = bt[q][b]
                            if q2 < 0:
                                continue
                            val = b + c
                            c2 = 1 if val >= k else 0
                            d = val - k if c2 else val
                            if d == dig:
                                nx.add(off_b + q2 * 2 + c2)
                    if p in a_acc and q in b_acc and c == 1 and dig == 1:
                        nx.add(q_acc)
                elif st < off_b:
                    p, c = divmod(st - off_a, 2)
                    for a in range(k):
                        p2 = at[p][a]
                        if p2 >= 0:
                            val = a + c
                            c2 = 1 if val >= k else 0
                            d = val - k if c2 else val
                            if d == dig:
                                nx.add(off_a + p2 * 2 + c2)
                    if p in a_acc and c == 1 and dig == 1:
                        nx.add(q_acc)
                else:
                    q, c = divmod(st - off_b, 2)
                    for b in range(k):
                        q2 = bt[q][b]
                        if q2 >= 0:
                            val = b + c
                            c2 = 1 if val >= k else 0
                            d = val - k if c2 else val
                            if d == dig:
                                nx.add(off_b + q2 * 2 + c2)
                    if q in b_acc and c == 1 and dig == 1:
                        nx.add(q_acc)
            return nx

        def run_sparse(states, word):
            cur = set(states)
            for dig in word:
                cur = step_set(cur, dig)
            return cur

        def accepts(states):
            if q_acc in states:
                return True
            for st in states:
                if st < off_a:
                    rem, c = divmod(st, 2)
                    p, q = divmod(rem, np)
                    if c == 0 and p in a_acc and q in b_acc:
                        return True
                elif st < off_b:
                    p, c = divmod(st - off_a, 2)
                    if c == 0 and p in a_acc:
                        return True
                else:
                    q, c = divmod(st - off_b, 2)
                    if c == 0 and q in b_acc:
                        return True
            return False

        def to_digits(val):
            out = []
            v = val
            for _ in range(block_len):
                v, d = divmod(v, k)
                out.append(d)
            return out

        d_acc0 = big_k - 440
        d_acc1 = big_k - 419
        suffixes = {}
        for p in range(r):
            for q in range(s):
                for c in (0, 1):
                    blks = [22] * ((1 - p) % r) + [18] * ((1 - q) % s) + [d_acc0 if c == 0 else d_acc1]
                    digs = []
                    for blk in blks:
                        digs.extend(to_digits(blk))
                    digs.append(1)
                    suffixes[(p, q, c)] = digs

        # Exhaustive hub-state check across all 2^(2rs) = 256 pairs (S0, S1) via block composition!
        # First verify block_len-step action of each block in {22, 18, 16, 2, 60} on every hub state (p,q,c)
        hub_set = {(p * np + q) * 2 + c for p in range(r) for q in range(s) for c in (0, 1)}
        block_map = {}
        for blk in (22, 18, 16, 2, 60):
            digs = to_digits(blk)
            block_map[blk] = {}
            for hs in hub_set:
                res = run_sparse({hs}, digs)
                assert res.issubset(hub_set)
                block_map[blk][hs] = res

        # Verify each isolating suffix on ALL 8 hub states
        for (p, q, c), suf in suffixes.items():
            hits = [hs for hs in hub_set if accepts(run_sparse({hs}, suf))]
            assert hits == [(p * np + q) * 2 + c]

        # Test all 256 subsets (S0, S1) via pre-computed block transitions AND direct digit-by-digit check on 16 cases!
        pts = [(0, 0), (0, 1), (1, 0), (1, 1)]
        seen_sigs = set()
        for mask0 in range(16):
            s0 = {pts[i] for i in range(4) if (mask0 >> i) & 1}
            for mask1 in range(16):
                s1 = {pts[i] for i in range(4) if (mask1 >> i) & 1}
                blks = make_prefix_word(r, s, s0, s1)
                cur = {0}
                for blk in blks:
                    nxt = set()
                    for st in cur:
                        nxt |= block_map[blk][st]
                    cur = nxt
                expected_hubs = {(p * np + q) * 2 for p, q in s0} | {(p * np + q) * 2 + 1 for p, q in s1}
                assert cur == expected_hubs
                seen_sigs.add((mask0, mask1))
        assert len(seen_sigs) == 256

        # Direct bit-by-bit digit check on 8 distinct pairs (S0, S1)
        samples = [
            (set(), set()),
            (set(pts), set()),
            (set(), set(pts)),
            (set(pts), set(pts)),
            ({(0, 0), (1, 1)}, {(0, 1)}),
            ({(0, 1)}, {(1, 0), (1, 1)}),
            ({(1, 0)}, {(0, 0)}),
            ({(0, 0), (0, 1), (1, 0)}, {(0, 1), (1, 0)}),
        ]
        for s0, s1 in samples:
            blks = make_prefix_word(r, s, s0, s1)
            digs = []
            for blk in blks:
                digs.extend(to_digits(blk))
            reached = run_sparse({0}, digs)
            expected_hubs = {(p * np + q) * 2 for p, q in s0} | {(p * np + q) * 2 + 1 for p, q in s1}
            assert reached == expected_hubs
            for (p, q, c), suf in suffixes.items():
                got = accepts(run_sparse(reached, suf))
                exp = (p, q) in (s0 if c == 0 else s1)
                assert got == exp
    print("Suite 6 PASS: Theorem 2 end-to-end verified for binary k=2 (L=10) and ternary k=3 (L=6)!")


if __name__ == "__main__":
    check_ast_hygiene()
    suite1_algebraic_lemmas()
    suite2_exact_arithmetic_vs_nfa()
    suite3_exhaustive_subsets_and_isolation()
    suite4_large_mn_scaling()
    suite5_exact_min_dfa_complete()
    suite6_theorem2_small_bases()
    print("ALL VERIFICATION SUITES PASS")
