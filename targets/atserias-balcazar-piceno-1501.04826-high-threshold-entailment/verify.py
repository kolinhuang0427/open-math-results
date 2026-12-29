import ast
import sys


def self_audit():
    with open(sys.argv[0], "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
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
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts = fconsts + 1
        elif isinstance(node, ast.Attribute) and node.attr == "open":
            raise AssertionError("forbidden .open attribute")
        elif isinstance(node, ast.Name) and node.id == "__import__":
            raise AssertionError("forbidden __import__")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "open":
                open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"], imports
    assert binops.issubset({"Add", "Mult", "Sub"}), binops
    assert not augops, augops
    assert unops.issubset({"Not", "USub"}), unops
    assert fconsts == 0, fconsts
    assert open_calls == 1, open_calls
    return (
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def set_union(a, b):
    return a.union(b)


def set_from_list(xs):
    return frozenset(xs)


def closure_bruteforce(rules, seed):
    z = set(seed)
    changed = True
    while changed:
        changed = False
        for lhs, rhs in rules:
            if lhs.issubset(z) and (not rhs.issubset(z)):
                z.update(rhs)
                changed = True
    return frozenset(z)


def closure_horn_queue(n, rules, seed):
    # Counter-based linear-time Horn forward chaining (Lemma 1).
    in_cl = [False] * n
    queue = []
    occ = []
    i = 0
    while i < n:
        occ.append([])
        i = i + 1
    rem = []
    rhss = []
    ridx = 0
    for lhs, rhs in rules:
        # Deduplicated sets guaranteed by frozenset representation
        rem.append(len(lhs))
        rhss.append(rhs)
        for a in lhs:
            occ[a].append(ridx)
        ridx = ridx + 1
    for a in seed:
        if not in_cl[a]:
            in_cl[a] = True
            queue.append(a)
    ridx = 0
    while ridx < len(rhss):
        if rem[ridx] == 0:
            for b in rhss[ridx]:
                if not in_cl[b]:
                    in_cl[b] = True
                    queue.append(b)
        ridx = ridx + 1
    head = 0
    while head < len(queue):
        a = queue[head]
        head = head + 1
        for h in occ[a]:
            rem[h] = rem[h] - 1
            if rem[h] == 0:
                for b in rhss[h]:
                    if not in_cl[b]:
                        in_cl[b] = True
                        queue.append(b)
    out = []
    i = 0
    while i < n:
        if in_cl[i]:
            out.append(i)
        i = i + 1
    return frozenset(out)


def all_subsets(n):
    subs = [frozenset()]
    i = 0
    while i < n:
        extra = []
        for s in subs:
            extra.append(s.union(frozenset([i])))
        for e in extra:
            subs.append(e)
        i = i + 1
    return subs


def enforces_homogeneity(n, bg, l_rules, univ_subs):
    for z in univ_subs:
        if closure_bruteforce(bg, z) != z:
            continue
        ok = True
        saw_cov = False
        saw_uncov = False
        for x, y in l_rules:
            cov = x.issubset(z)
            wit = x.union(y).issubset(z)
            if cov and (not wit):
                ok = False
                break
            if cov:
                saw_cov = True
            else:
                saw_uncov = True
        if ok and saw_cov and saw_uncov:
            return False
    return True


def check_cond3(n, bg, rules, x0, y0, l_idx, univ_subs):
    l_rules = []
    for idx in l_idx:
        l_rules.append(rules[idx])
    if not enforces_homogeneity(n, bg, l_rules, univ_subs):
        return False
    cl_x0 = closure_bruteforce(bg, x0)
    u_x = set()
    u_xy = set()
    for x, y in l_rules:
        u_x.update(x)
        u_xy.update(x)
        u_xy.update(y)
    if not frozenset(u_x).issubset(cl_x0):
        return False
    cl_uxy = closure_bruteforce(bg, u_xy)
    if not cl_x0.issubset(cl_uxy):
        return False
    for x, y in l_rules:
        if not y0.issubset(closure_bruteforce(bg, x0.union(y))):
            return False
    return True


def alg1(n, bg, rules, x0, y0):
    # Algorithm 1 (Theorem 1) using linear-time Horn queue closure (Lemma 1).
    c0 = closure_horn_queue(n, bg, x0)
    assert c0 == closure_bruteforce(bg, x0)
    if y0.issubset(c0):
        return True, ()
    s_cur = []
    i = 0
    while i < len(rules):
        xi, yi = rules[i]
        cl_x0y = closure_horn_queue(n, bg, x0.union(yi))
        assert cl_x0y == closure_bruteforce(bg, x0.union(yi))
        if xi.issubset(c0) and y0.issubset(cl_x0y):
            s_cur.append(i)
        i = i + 1
    while True:
        h_sr = list(bg)
        for idx in s_cur:
            h_sr.append(rules[idx])
        s_next = []
        for j in s_cur:
            cl_j = closure_horn_queue(n, h_sr, rules[j][0])
            assert cl_j == closure_bruteforce(h_sr, rules[j][0])
            if x0.issubset(cl_j):
                s_next.append(j)
        if len(s_next) == len(s_cur):
            break
        s_cur = s_next
    if not s_cur:
        return False, None
    u_star = set()
    for idx in s_cur:
        u_star.update(rules[idx][0])
        u_star.update(rules[idx][1])
    cl_u = closure_horn_queue(n, bg, u_star)
    assert cl_u == closure_bruteforce(bg, u_star)
    if x0.issubset(cl_u):
        return True, tuple(s_cur)
    return False, None


def alg1_proper(n, bg, rules, x0, y0):
    # Corollary 1: proper entailment for gamma >= (k-1)/k (k >= 1).
    k = len(rules)
    assert k >= 1
    ans, wit = alg1(n, bg, rules, x0, y0)
    if not ans:
        return False
    m = 0
    while m < k:
        sub = []
        i = 0
        while i < k:
            if i != m:
                sub.append(rules[i])
            i = i + 1
        sub_ans, _ = alg1(n, bg, sub, x0, y0)
        if sub_ans:
            return False
        m = m + 1
    return True


def brute_force_cond3(n, bg, rules, x0, y0, univ_subs):
    c0 = closure_bruteforce(bg, x0)
    if y0.issubset(c0):
        return True, ()
    k = len(rules)
    idx_subs = all_subsets(k)
    for ls in idx_subs:
        if not ls:
            continue
        l_idx = sorted(ls)
        if check_cond3(n, bg, rules, x0, y0, l_idx, univ_subs):
            return True, tuple(l_idx)
    return False, None


def brute_force_proper(n, bg, rules, x0, y0, univ_subs):
    k = len(rules)
    full_ok, _ = brute_force_cond3(n, bg, rules, x0, y0, univ_subs)
    if not full_ok:
        return False
    idx_subs = all_subsets(k)
    for ls in idx_subs:
        if len(ls) == k:
            continue
        sub = []
        for i in sorted(ls):
            sub.append(rules[i])
        sub_ok, _ = brute_force_cond3(n, bg, sub, x0, y0, univ_subs)
        if sub_ok:
            return False
    return True


def w_z_scaled(z, x, y, k):
    # Scaled by k at gamma = (k-1)/k: k*(1-gamma)=1, k*(-gamma)=-(k-1), 0.
    if not x.issubset(z):
        return 0
    if x.union(y).issubset(z):
        return 1
    return 1 - k


def verify_lp_dual(bg, rules, x0, y0, wit, univ_subs):
    k = len(rules)
    if k == 0:
        assert y0.issubset(closure_bruteforce(bg, x0))
        return
    for z in univ_subs:
        if closure_bruteforce(bg, z) != z:
            continue
        if len(wit) == 0:
            # Y0 <= cl(X0), so w_z(X0 -> Y0) >= 0 always (lambda = 0 works)
            assert w_z_scaled(z, x0, y0, k) >= 0
        else:
            lhs = 0
            for idx in wit:
                lhs = lhs + w_z_scaled(z, rules[idx][0], rules[idx][1], k)
            rhs = len(wit) * w_z_scaled(z, x0, y0, k)
            assert lhs <= rhs, (z, wit, lhs, rhs)


# Pure-integer LCG (modulus 2^31 - 1 via subtraction only, zero %/div)
MOD_M = 2147483647
LCG_A = 16807


def lcg_next(state):
    # Exact modular reduction mod 2^31 - 1 using repeated doubling subtraction
    prod = state * LCG_A
    # Since prod < 2^31 * 2^15 = 2^46, subtract shifted multiples of MOD_M
    shift_vals = []
    cur = MOD_M
    while cur <= prod:
        shift_vals.append(cur)
        cur = cur + cur
    idx = len(shift_vals) - 1
    while idx >= 0:
        if prod >= shift_vals[idx]:
            prod = prod - shift_vals[idx]
        idx = idx - 1
    return prod


def lcg_range(state, hi):
    # Return value in [0, hi - 1] via small subtraction (hi <= 16)
    state = lcg_next(state)
    rem = state
    step = hi
    steps = []
    while step <= rem:
        steps.append(step)
        step = step + step
    idx = len(steps) - 1
    while idx >= 0:
        if rem >= steps[idx]:
            rem = rem - steps[idx]
        idx = idx - 1
    return state, rem


def rand_subset(state, n):
    elems = []
    i = 0
    while i < n:
        state, b = lcg_range(state, 2)
        if b == 1:
            elems.append(i)
        i = i + 1
    return state, frozenset(elems)


def check_instance(n, bg, rules, x0, y0, univ_subs, check_prop):
    pa_ans, pa_wit = alg1(n, bg, rules, x0, y0)
    bf_ans, bf_wit = brute_force_cond3(n, bg, rules, x0, y0, univ_subs)
    assert pa_ans == bf_ans, (n, bg, rules, x0, y0, pa_ans, bf_ans)
    non_proper_wit = False
    if pa_ans:
        verify_lp_dual(bg, rules, x0, y0, pa_wit, univ_subs)
        if len(pa_wit) > 0:
            # Verify pa_wit satisfies (a)-(c) AND contains every valid L!
            assert check_cond3(n, bg, rules, x0, y0, list(pa_wit), univ_subs)
            pa_set = frozenset(pa_wit)
            for ls in all_subsets(len(rules)):
                if ls and check_cond3(n, bg, rules, x0, y0, sorted(ls), univ_subs):
                    assert ls.issubset(pa_set), (ls, pa_set)
            # Check whether pa_wit itself is non-proper
            for rem in pa_wit:
                smaller = []
                for x in pa_wit:
                    if x != rem:
                        smaller.append(x)
                if smaller and check_cond3(n, bg, rules, x0, y0, smaller, univ_subs):
                    non_proper_wit = True
                    break
    if check_prop and len(rules) >= 1:
        p1 = alg1_proper(n, bg, rules, x0, y0)
        p2 = brute_force_proper(n, bg, rules, x0, y0, univ_subs)
        assert p1 == p2, (n, bg, rules, x0, y0, p1, p2)
    return pa_ans, non_proper_wit


def verify_q2_counterexamples():
    # Primary counterexample: U = {A=0, B=1, C=2, D=3, E=4}, B = empty, k = 3, gamma = 2/3
    # r1: A -> BC, r2: A -> BD, r3: A -> BE, conclusion: ACD -> B
    n = 5
    univ_subs = all_subsets(n)
    r1 = (frozenset([0]), frozenset([1, 2]))
    r2 = (frozenset([0]), frozenset([1, 3]))
    r3 = (frozenset([0]), frozenset([1, 4]))
    rules = [r1, r2, r3]
    x0 = frozenset([0, 2, 3])
    y0 = frozenset([1])
    assert not y0.issubset(x0)
    # Conditions (a)-(c) hold for L = [0, 1, 2]
    assert check_cond3(n, [], rules, x0, y0, [0, 1, 2], univ_subs)
    # L = [0, 1] already satisfies (a)-(c)
    assert check_cond3(n, [], rules, x0, y0, [0, 1], univ_subs)
    # Dual LP check for {r1, r2} at gamma = 2/3 (and at gamma = 1/2: 2*(1-g)=1, -2g=-1)
    for z in univ_subs:
        lhs = w_z_scaled(z, r1[0], r1[1], 2) + w_z_scaled(z, r2[0], r2[1], 2)
        rhs = 2 * w_z_scaled(z, x0, y0, 2)
        assert lhs <= rhs, (z, lhs, rhs)
        # Also at gamma = 2/3 (scaled by 3: 1, -2, 0)
        lhs3 = w_z_scaled(z, r1[0], r1[1], 3) + w_z_scaled(z, r2[0], r2[1], 3)
        rhs3 = 2 * w_z_scaled(z, x0, y0, 3)
        assert lhs3 <= rhs3, (z, lhs3, rhs3)
    # Verify not proper via alg1_proper AND brute_force_proper
    assert not alg1_proper(n, [], rules, x0, y0)
    assert not brute_force_proper(n, [], rules, x0, y0, univ_subs)
    # Verify {r1, r2} IS proper at gamma = 2/3 via explicit singleton-refuting datasets D_i:
    # D_i = [2 * (X_i union Y_i), 1 * {A, C, D}]
    i = 0
    while i < 3:
        txns = [
            rules[i][0].union(rules[i][1]),
            rules[i][0].union(rules[i][1]),
            frozenset([0, 2, 3]),
        ]
        s_xi = 0
        s_xiyi = 0
        s_x0 = 0
        s_x0y0 = 0
        for t in txns:
            if rules[i][0].issubset(t):
                s_xi = s_xi + 1
                if rules[i][1].issubset(t):
                    s_xiyi = s_xiyi + 1
            if x0.issubset(t):
                s_x0 = s_x0 + 1
                if y0.issubset(t):
                    s_x0y0 = s_x0y0 + 1
        assert s_xi == 3 and s_xiyi == 2
        assert 3 * s_xiyi >= 2 * s_xi  # conf(r_i) >= 2/3
        assert s_x0 == 1 and s_x0y0 == 0
        assert 3 * s_x0y0 < 2 * s_x0  # conf(ACD -> B) < 2/3
        i = i + 1
    # Minimal-size counterexample: k = 2, gamma = 1/2
    # U = {A=0, B=1, C=2, D=3}, r1: A -> BC, r2: A -> BD, conclusion: AC -> B
    n2 = 4
    us2 = all_subsets(n2)
    r2_1 = (frozenset([0]), frozenset([1, 2]))
    r2_2 = (frozenset([0]), frozenset([1, 3]))
    x0_2 = frozenset([0, 2])
    y0_2 = frozenset([1])
    assert check_cond3(n2, [], [r2_1, r2_2], x0_2, y0_2, [0, 1], us2)
    assert check_cond3(n2, [], [r2_1, r2_2], x0_2, y0_2, [0], us2)
    assert not alg1_proper(n2, [], [r2_1, r2_2], x0_2, y0_2)
    assert not brute_force_proper(n2, [], [r2_1, r2_2], x0_2, y0_2, us2)
    # Also check paper's 3-rule homogeneous example B->ACE, C->AD, D->AB (L2431)
    paper_rules = [
        (frozenset([1]), frozenset([0, 2, 4])),
        (frozenset([2]), frozenset([0, 3])),
        (frozenset([3]), frozenset([0, 1])),
    ]
    assert enforces_homogeneity(5, [], paper_rules, univ_subs)
    assert not enforces_homogeneity(5, [], [paper_rules[0], paper_rules[1]], univ_subs)
    assert not enforces_homogeneity(5, [], [paper_rules[0], paper_rules[2]], univ_subs)
    assert not enforces_homogeneity(5, [], [paper_rules[1], paper_rules[2]], univ_subs)
    return True


def verify_edge_cases():
    # Edge cases: k=0, empty X0, empty Y0, X0 <= cl(empty), duplicate rules, trivial B
    us3 = all_subsets(3)
    us4 = all_subsets(4)
    # k = 0: Y0 <= cl(X0) vs not
    a1, _ = alg1(3, [(frozenset([0]), frozenset([1]))], [], frozenset([0]), frozenset([1]))
    a2, _ = alg1(3, [(frozenset([0]), frozenset([1]))], [], frozenset([0]), frozenset([2]))
    assert a1 and (not a2)
    # Empty X0 with X0 <= cl(empty) via B: empty => 0
    bg_e = [(frozenset(), frozenset([0]))]
    r_e = [(frozenset([0]), frozenset([1, 2])), (frozenset([1]), frozenset([2]))]
    ans, _ = check_instance(3, bg_e, r_e, frozenset(), frozenset([2]), us3, True)
    assert ans
    # Empty Y0: always YES (L = empty)
    ans_y0, wit_y0 = alg1(3, [], [(frozenset([0]), frozenset([1]))], frozenset([2]), frozenset())
    assert ans_y0 and wit_y0 == ()
    # Duplicate rules
    r_dup = [(frozenset([0]), frozenset([1, 2])), (frozenset([0]), frozenset([1, 2]))]
    ans_d, _ = check_instance(4, [], r_dup, frozenset([0, 2]), frozenset([1]), us4, True)
    assert ans_d
    assert not alg1_proper(4, [], r_dup, frozenset([0, 2]), frozenset([1]))
    # Rule requiring iterative shrinking (2+ rounds)
    # U={0,1,2,3}, X0={0,1}, Y0={2}, B=[]
    # r0: {0} -> {1,2}, r1: {1} -> {0,2}, r2: {0} -> {3,2} (3 is unreached by r0,r1!)
    # r3: {1} -> {0,2,3} -- wait, r2 produces 3 and r3 produces 3 so they join!
    # Instead: r0: {0}->{1,2}, r1: {1}->{0,2}, r2: {0}->{2,3} where r0,r1 cannot reach 3;
    # Wait: S0={r0,r1,r2}, then 3 is IN U_{S0}, so r0 hits {0,1,2,3} via r2!
    # Use r0: {0}->{1,2}, r1: {1}->{0,2}, r2: {3}->{2} (3 not in cl(X0), dropped in S0),
    # and for 2-round shrinking: B={0=>3}, X0={1,2}, B has {2=>0}?
    # Exact 2-round shrinking:
    # r0: {0}->{1,2}, r1: {1}->{2,3}, r2: {2}->{0,3} with X0={0,1,2}, Y0={3}:
    # Add r3: {0,1}->{3} with dead-end: put X0={0,1}, B={(0,1)=>2}, so cl(X0)={0,1,2}.
    # r0: {0}->{1,3} (reaches {0,1,2,3}), r1: {2}->{3} (reaches {2,3}, NOT {0,1} -> dropped in round 1!),
    # r2: {0}->{2,3} (needs r0 to reach 1!). If r0 is dropped, r2 falls in round 2!
    r_sh = [
        (frozenset([0]), frozenset([1, 3])),
        (frozenset([2]), frozenset([3])),
        (frozenset([0]), frozenset([2, 3])),
    ]
    ans_sh, _ = check_instance(4, [(frozenset([0, 1]), frozenset([2]))], r_sh, frozenset([0, 1]), frozenset([3]), us4, True)
    assert ans_sh
    return True


def main():
    audit = self_audit()
    assert verify_q2_counterexamples()
    assert verify_edge_cases()

    cache_subs = {}
    ni = 1
    while ni <= 5:
        cache_subs[ni] = all_subsets(ni)
        ni = ni + 1

    state = 20261228
    trials = 400
    yes_cnt = 0
    no_cnt = 0
    non_proper_sstar = 0
    t = 0
    while t < trials:
        state, rn = lcg_range(state, 4)
        n = rn + 2  # 2..5
        state, rk = lcg_range(state, 5)
        k = rk + 1  # 1..5
        state, b = lcg_range(state, 4)  # 0..3
        bg = []
        bi = 0
        while bi < b:
            state, lhs = rand_subset(state, n)
            state, rhs = rand_subset(state, n)
            bg.append((lhs, rhs))
            bi = bi + 1
        rules = []
        ri = 0
        while ri < k:
            state, lhs = rand_subset(state, n)
            state, rhs = rand_subset(state, n)
            rules.append((lhs, rhs))
            ri = ri + 1
        state, x0 = rand_subset(state, n)
        state, y0 = rand_subset(state, n)
        ans, npw = check_instance(n, bg, rules, x0, y0, cache_subs[n], True)
        if ans:
            yes_cnt = yes_cnt + 1
            if npw:
                non_proper_sstar = non_proper_sstar + 1
        else:
            no_cnt = no_cnt + 1
        t = t + 1

    print(
        audit
        + " | LMCS3791_OK trials=" + str(trials)
        + " yes=" + str(yes_cnt)
        + " no=" + str(no_cnt)
        + " non_proper_sstar=" + str(non_proper_sstar)
        + " q2_k3_k2=PASS edge_cases=PASS"
    )


if __name__ == "__main__":
    main()
