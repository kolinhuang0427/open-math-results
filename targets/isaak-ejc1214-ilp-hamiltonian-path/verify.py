import ast
import sys


def ast_self_audit():
    with open(sys.argv[0], "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned_names = {
        "__import__",
        "eval",
        "exec",
        "getattr",
        "setattr",
        "delattr",
        "compile",
        "complex",
        "random",
    }
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts = fconsts + 1
            elif type(node.value).__name__ == "complex":
                cconsts = cconsts + 1
        elif isinstance(node, ast.Attribute):
            if node.attr == "open":
                raise AssertionError("forbidden .open attribute")
            if node.attr in banned_names:
                raise AssertionError("forbidden attribute: " + node.attr)
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("forbidden name: " + node.id)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert binops.issubset({"Add", "Mult", "Sub"}), binops
    assert not augops, augops
    assert unops.issubset({"Not", "USub"}), unops
    assert fconsts == 0, fconsts
    assert cconsts == 0, cconsts
    assert open_calls == 1, open_calls
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def build_tournament_arcs(n, A_D, xv):
    order = []
    i = 1
    while i <= n:
        order.append(("v", i))
        if i < n:
            b = 1
            while b <= xv[i - 1]:
                order.append(("u", i, b))
                b = b + 1
        i = i + 1
    arcs = set()
    p = 0
    while p < len(order):
        q = p + 1
        while q < len(order):
            x = order[p]
            y = order[q]
            if x[0] == "v" and y[0] == "v" and (y[1], x[1]) in A_D:
                arcs.add((y, x))
            else:
                arcs.add((x, y))
            q = q + 1
        p = p + 1
    N = len(order)
    assert len(arcs) * 2 == N * (N - 1)
    return order, arcs


def count_backward_arcs(arcs, seq):
    cnt = 0
    p = 0
    while p < len(seq):
        q = p + 1
        while q < len(seq):
            if (seq[q], seq[p]) in arcs:
                cnt = cnt + 1
            q = q + 1
        p = p + 1
    return cnt


def list_backward_arcs(arcs, seq):
    bad = []
    p = 0
    while p < len(seq):
        q = p + 1
        while q < len(seq):
            if (seq[q], seq[p]) in arcs:
                bad.append((seq[q], seq[p]))
            q = q + 1
        p = p + 1
    return bad


def seg_ineq_lhs(j, h, xv):
    d = h - j
    lhs = 0
    i = 1
    while 2 * i <= d:
        lhs = lhs + i * (xv[j + i - 2] + xv[h - i - 1])
        i = i + 1
    if 2 * (i - 1) < d:
        lhs = lhs + i * xv[j + i - 2]
    return lhs


def seg_counts(j, h, A_D):
    nd = 0
    tot = 0
    a = j
    while a < h:
        b = a + 1
        while b <= h:
            tot = tot + 1
            if (b, a) in A_D:
                nd = nd + 1
            b = b + 1
        a = a + 1
    return nd, tot - nd


def seg_violations(n, A_D, xv, use_nn):
    bad = []
    j = 1
    while j < n:
        h = j + 1
        while h <= n:
            lhs = seg_ineq_lhs(j, h, xv)
            nd, nn = seg_counts(j, h, A_D)
            rhs = (nd - nn) if use_nn else nd
            if lhs < rhs:
                bad.append((j, h, lhs, rhs))
            h = h + 1
        j = j + 1
    return bad


def abs_int(z):
    return z if z >= 0 else -z


def gen_perms(items):
    if len(items) <= 1:
        return [tuple(items)]
    res = []
    idx = 0
    while idx < len(items):
        head = items[idx]
        rest = items[:idx] + items[idx + 1:]
        for tail in gen_perms(rest):
            res.append((head,) + tail)
        idx = idx + 1
    return res


def dp_min_backward(n, A_D, xv):
    pref = [0]
    i = 0
    while i < n - 1:
        pref.append(pref[i] + xv[i])
        i = i + 1
    num_D = len(A_D)
    best_delta = 0
    best_pi = tuple(range(1, n + 1))
    best_slots = [t for t in range(n)]
    for pi in gen_perms(list(range(1, n + 1))):
        arc_delta = 0
        p1 = 0
        while p1 < n:
            p2 = p1 + 1
            while p2 < n:
                a = pi[p1]
                b = pi[p2]
                if a > b:
                    if (a, b) in A_D:
                        arc_delta = arc_delta - 1
                    else:
                        arc_delta = arc_delta + 1
                p2 = p2 + 1
            p1 = p1 + 1
        dp = []
        back = []
        s = 0
        while s < n:
            dp.append(abs_int(pref[s] - pref[pi[0] - 1]))
            s = s + 1
        back.append([t for t in range(n)])
        idx = 1
        while idx < n:
            cur_best = dp[0]
            cur_best_s = 0
            ndp = []
            nb = []
            s = 0
            while s < n:
                if dp[s] < cur_best:
                    cur_best = dp[s]
                    cur_best_s = s
                ndp.append(cur_best + abs_int(pref[s] - pref[pi[idx] - 1]))
                nb.append(cur_best_s)
                s = s + 1
            dp = ndp
            back.append(nb)
            idx = idx + 1
        min_dp = dp[0]
        s_end = 0
        s = 1
        while s < n:
            if dp[s] < min_dp:
                min_dp = dp[s]
                s_end = s
            s = s + 1
        tot = arc_delta + min_dp
        if tot < best_delta:
            best_delta = tot
            best_pi = pi
            slots = [s_end]
            idx = n - 1
            while idx > 0:
                slots.append(back[idx][slots[len(slots) - 1]])
                idx = idx - 1
            slots.reverse()
            best_slots = slots
    return num_D + best_delta, best_pi, best_slots


def build_seq_from_pi_slots(n, xv, pi, slots):
    seq = []
    next_a = 1
    t = 0
    while t < n:
        while next_a <= slots[t]:
            b = 1
            while b <= xv[next_a - 1]:
                seq.append(("u", next_a, b))
                b = b + 1
            next_a = next_a + 1
        seq.append(("v", pi[t]))
        t = t + 1
    while next_a <= n - 1:
        b = 1
        while b <= xv[next_a - 1]:
            seq.append(("u", next_a, b))
            b = b + 1
        next_a = next_a + 1
    return seq


def gen_compositions(k, total):
    if k == 1:
        if total >= 1:
            return [(total,)]
        return []
    res = []
    v = 1
    while v <= total - (k - 1):
        for tail in gen_compositions(k - 1, total - v):
            res.append((v,) + tail)
        v = v + 1
    return res


def verify_dag_and_ham_path(n, A_D):
    for arc in A_D:
        assert 1 <= arc[1] and arc[1] < arc[0] and arc[0] <= n, arc
    i = 1
    while i < n:
        assert (i + 1, i) in A_D, i
        i = i + 1


def brute_force_min_backward(n, A_D, xv):
    order, arcs = build_tournament_arcs(n, A_D, xv)
    N = len(order)
    idx_of = {}
    i = 0
    while i < N:
        idx_of[order[i]] = i
        i = i + 1
    # rev[a] holds list of b such that (b, a) is an arc (so placing a before b makes (b, a) backward)
    rev_tbl = []
    i = 0
    while i < N:
        rev_tbl.append([0 for _ in range(N)])
        i = i + 1
    for src, dst in arcs:
        rev_tbl[idx_of[dst]][idx_of[src]] = 1
    used = [0 for _ in range(N)]
    best = [N * N]
    checked = [0]

    def dfs_all(depth, cost, chosen):
        if depth == N:
            checked[0] = checked[0] + 1
            if cost < best[0]:
                best[0] = cost
            return
        cand = 0
        while cand < N:
            if not used[cand]:
                add = 0
                k = 0
                while k < depth:
                    if rev_tbl[chosen[k]][cand]:
                        add = add + 1
                    k = k + 1
                used[cand] = 1
                chosen.append(cand)
                dfs_all(depth + 1, cost + add, chosen)
                chosen.pop()
                used[cand] = 0
            cand = cand + 1

    dfs_all(0, 0, [])
    return best[0], checked[0]


def main():
    audit = ast_self_audit()

    # 1. Counterexample D_6 = T_6 \ {(4, 2), (5, 2)} (13 arcs, unique Ham path 6->5->4->3->2->1)
    n = 6
    A_D6 = set()
    i = 1
    while i < n:
        j = i + 1
        while j <= n:
            if (j, i) != (4, 2) and (j, i) != (5, 2):
                A_D6.add((j, i))
            j = j + 1
        i = i + 1
    assert len(A_D6) == 13
    verify_dag_and_ham_path(n, A_D6)

    # Verify x* = (1, 2, 1, 2, 1) (sum = 7) satisfies all 15 segment inequalities under BOTH RHS=nd and RHS=nd-nn
    x_star = (1, 2, 1, 2, 1)
    assert sum(x_star) == 7
    assert seg_violations(n, A_D6, x_star, False) == []
    assert seg_violations(n, A_D6, x_star, True) == []

    # Verify explicit 13-vertex witness on T(x*, D_6) has exact 12 backward arcs listed in COUNTEREXAMPLE.md
    _, arcs_star = build_tournament_arcs(n, A_D6, x_star)
    witness_seq = [
        ("u", 1, 1), ("v", 2), ("u", 2, 1), ("u", 2, 2), ("u", 3, 1),
        ("v", 6), ("v", 5), ("v", 4), ("v", 3), ("v", 1),
        ("u", 4, 1), ("u", 4, 2), ("u", 5, 1),
    ]
    assert len(witness_seq) == 13 and len(set(witness_seq)) == 13
    bad_star = list_backward_arcs(arcs_star, witness_seq)
    expected_bad = sorted([
        (("v", 6), ("v", 2)),
        (("v", 3), ("v", 2)),
        (("u", 5, 1), ("v", 6)),
        (("u", 4, 1), ("v", 6)),
        (("u", 4, 2), ("v", 6)),
        (("u", 4, 1), ("v", 5)),
        (("u", 4, 2), ("v", 5)),
        (("v", 3), ("u", 3, 1)),
        (("v", 1), ("u", 1, 1)),
        (("v", 1), ("u", 2, 1)),
        (("v", 1), ("u", 2, 2)),
        (("v", 1), ("u", 3, 1)),
    ])
    assert sorted(bad_star) == expected_bad, bad_star
    assert len(bad_star) == 12

    # Verify [i, i+1] forces x_i >= 1 for all x_i in Z under both ILPs
    i = 1
    while i < n:
        nd, nn = seg_counts(i, i + 1, A_D6)
        assert nd == 1 and nn == 0
        i = i + 1

    # Exhaustively verify all 6 compositions in Z_{>=1}^5 with sum <= 6 fail both ILPs (so opt = 7)
    # and all 21 compositions with sum <= 7 admit explicit orderings with < 13 backward arcs
    tested_sum6 = 0
    tested_sum7 = 0
    s = 5
    while s <= 7:
        for xv in gen_compositions(5, s):
            if s <= 6:
                assert len(seg_violations(n, A_D6, xv, True)) >= 1, xv
                assert len(seg_violations(n, A_D6, xv, False)) >= 1, xv
                tested_sum6 = tested_sum6 + 1
            mb, pi, slots = dp_min_backward(n, A_D6, xv)
            assert mb < 13, (xv, mb)
            _, arcs_x = build_tournament_arcs(n, A_D6, xv)
            seq = build_seq_from_pi_slots(n, xv, pi, slots)
            assert len(seq) == n + s and len(set(seq)) == n + s
            assert count_backward_arcs(arcs_x, seq) == mb
            tested_sum7 = tested_sum7 + 1
        s = s + 1
    assert tested_sum6 == 6 and tested_sum7 == 21

    # Verify x_ok = (1, 2, 1, 2, 2) (sum = 8, 14 vertices) satisfies both ILPs and has min FAS = 13
    x_ok = (1, 2, 1, 2, 2)
    assert sum(x_ok) == 8
    assert seg_violations(n, A_D6, x_ok, False) == []
    assert seg_violations(n, A_D6, x_ok, True) == []
    mb_ok, _, _ = dp_min_backward(n, A_D6, x_ok)
    assert mb_ok == 13, mb_ok

    # 2. Independent unpruned 8! = 40320 brute-force cross-check of Lemma 2 DP on D_4 = T_4 \ {(4, 2)}, x = (1, 2, 1)
    n4 = 4
    A_D4 = set([(2, 1), (3, 1), (3, 2), (4, 1), (4, 3)])
    verify_dag_and_ham_path(n4, A_D4)
    x4 = (1, 2, 1)
    dp_n4, _, _ = dp_min_backward(n4, A_D4, x4)
    bf_n4, bf_checked = brute_force_min_backward(n4, A_D4, x4)
    assert bf_checked == 40320, bf_checked
    assert dp_n4 == bf_n4 and bf_n4 == 5, (dp_n4, bf_n4)

    # 3. D_10 = T_10 \ {(j, 2) : 4 <= j <= 9} (39 arcs): backward-arc deficit of 2 at feasible x10 (sum = 14)
    n10 = 10
    A_D10 = set()
    i = 1
    while i < n10:
        j = i + 1
        while j <= n10:
            if not (i == 2 and 4 <= j <= 9):
                A_D10.add((j, i))
            j = j + 1
        i = i + 1
    assert len(A_D10) == 39
    verify_dag_and_ham_path(n10, A_D10)
    x10 = (1, 2, 1, 2, 1, 3, 1, 2, 1)
    assert sum(x10) == 14
    bad_nd10 = seg_violations(n10, A_D10, x10, False)
    bad_ndnn10 = seg_violations(n10, A_D10, x10, True)
    assert bad_nd10 == [] and bad_ndnn10 == [], (bad_nd10, bad_ndnn10)
    _, arcs10 = build_tournament_arcs(n10, A_D10, x10)
    pi10 = (2, 10, 9, 8, 7, 6, 5, 4, 3, 1)
    slots10 = [1, 5, 5, 5, 5, 5, 5, 5, 5, 5]
    seq10 = build_seq_from_pi_slots(n10, x10, pi10, slots10)
    assert len(seq10) == 24 and len(set(seq10)) == 24
    b10 = count_backward_arcs(arcs10, seq10)
    assert b10 == 37, b10

    print(
        audit
        + " | EJC1214_VERIFY_OK"
        + " d6_arcs=13"
        + " ilp_nd_opt=7"
        + " ilp_ndnn_opt=7"
        + " witness_back=12"
        + " tested_sum6=" + str(tested_sum6)
        + " tested_sum7=" + str(tested_sum7)
        + " r_d6=8"
        + " s_d6=14"
        + " d4_bf=" + str(bf_n4) + "/" + str(bf_checked)
        + " d10_feas_sum=14"
        + " d10_bad_nd=0"
        + " d10_bad_ndnn=0"
        + " d10_witness_back=" + str(b10)
        + " d10_arc_deficit=2"
    )


if __name__ == "__main__":
    main()
