import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    banned_calls = {
        "pow",
        "divmod",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    seen_binops = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise SystemExit("FAIL: ImportFrom forbidden")
        elif isinstance(node, ast.Assert):
            raise SystemExit("FAIL: Assert forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise SystemExit("FAIL: float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise SystemExit(
                    "FAIL: forbidden binop " + type(node.op).__name__
                )
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise SystemExit(
                    "FAIL: forbidden augassign " + type(node.op).__name__
                )
            seen_binops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in banned_calls:
                    raise SystemExit(
                        "FAIL: forbidden call " + node.func.id
                    )
                if node.func.id == "float" or node.func.id == "complex":
                    raise SystemExit("FAIL: float/complex call forbidden")
    if imports != {"ast", "sys"}:
        raise SystemExit("FAIL: unexpected imports " + str(sorted(imports)))
    return nodes, sorted(imports), sorted(seen_binops)


def require(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


def ipow(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i += 1
    return res


def has_bit(mask, idx):
    return (mask - (ipow(2, idx + 1) * q_floor_pow2(mask, idx + 1))) >= ipow(2, idx)


def q_floor_pow2(val, k):
    # Exact floor(val / 2^k) via binary subtraction, zero // or >>
    if val < 0:
        raise SystemExit("FAIL: negative val in q_floor_pow2")
    p = ipow(2, k)
    if val < p:
        return 0
    powers = []
    cur = p
    bit = 1
    while cur <= val:
        powers.append((cur, bit))
        cur = cur + cur
        bit = bit + bit
    q = 0
    rem = val
    idx = len(powers) - 1
    while idx >= 0:
        cval, cbit = powers[idx]
        if rem >= cval:
            rem = rem - cval
            q = q + cbit
        idx -= 1
    return q


def bit_at(mask, idx):
    p = ipow(2, idx)
    p2 = p + p
    q = q_floor_pow2(mask, idx + 1)
    rem = mask - q * p2
    if rem >= p:
        return 1
    return 0


def set_bit(mask, idx):
    if bit_at(mask, idx) == 1:
        return mask
    return mask + ipow(2, idx)


def is_subset(sub, sup, m):
    j = 0
    while j < m:
        if bit_at(sub, j) == 1 and bit_at(sup, j) == 0:
            return False
        j += 1
    return True


def is_submod_mon(m, v):
    if v[0] != 0:
        return False
    n_sets = ipow(2, m)
    s = 0
    while s < n_sets:
        e = 0
        while e < m:
            if bit_at(s, e) == 0:
                se = set_bit(s, e)
                if v[se] < v[s]:
                    return False
                m1 = v[se] - v[s]
                t = 0
                while t < n_sets:
                    if is_subset(s, t, m) and bit_at(t, e) == 0:
                        te = set_bit(t, e)
                        if v[te] - v[t] > m1:
                            return False
                    t += 1
            e += 1
        s += 1
    return True


def alloc_greedy(m, n, bids, tie_order):
    rank = [0] * n
    idx = 0
    while idx < n:
        rank[tie_order[idx]] = idx
        idx += 1
    bundles = [0] * n
    e = 0
    while e < m:
        best_p = 0
        best_m = bids[0][set_bit(bundles[0], e)] - bids[0][bundles[0]]
        best_r = rank[0]
        p = 1
        while p < n:
            mg = bids[p][set_bit(bundles[p], e)] - bids[p][bundles[p]]
            if mg > best_m or (mg == best_m and rank[p] < best_r):
                best_m = mg
                best_p = p
                best_r = rank[p]
            p += 1
        bundles[best_p] = set_bit(bundles[best_p], e)
        e += 1
    return bundles


def strong_ver_edge(m, a, b, sb):
    n_sets = ipow(2, m)
    t = 0
    while t < n_sets:
        if is_subset(t, sb, m):
            if a[t] < b[t]:
                return False
        t += 1
    return True


def p_lex_int_sum(m, b, sb, b_max):
    # Integer valuations in [0, b_max], delta = 1
    k = 4 * b_max + 3
    total = 0
    pref = 0
    j = 0
    while j < m:
        in_s = bit_at(sb, j)
        q = 2 * b[pref] + in_s
        total = total - ipow(k, m - j) * q
        if in_s == 1:
            pref = set_bit(pref, j)
        j += 1
    return total


def p_lex_int_horner(m, b, sb, b_max):
    k = 4 * b_max + 3
    acc = 0
    pref = 0
    j = 0
    while j < m:
        in_s = bit_at(sb, j)
        q = 2 * b[pref] + in_s
        acc = k * acc - q
        if in_s == 1:
            pref = set_bit(pref, j)
        j += 1
    return k * acc


def p_lex_rat_horner(m, b_num, b_den, sb, b_tilde, delta_inv):
    # Exact rational payment (num, den) for valuations b_num[T]/b_den[T] in [0, B],
    # delta = 1/delta_inv, b_tilde >= B * delta_inv
    k = 4 * b_tilde + 3
    num = 0
    den = 1
    pref = 0
    j = 0
    while j < m:
        in_s = bit_at(sb, j)
        pj = b_num[pref]
        qj = b_den[pref]
        num = k * num * qj - (2 * delta_inv * pj + in_s * qj) * den
        den = den * qj
        if in_s == 1:
            pref = set_bit(pref, j)
        j += 1
    return k * num, delta_inv * den


def check_domain_int(m, n, others, i_bidder, dom, tie_order, b_max, label):
    num_d = len(dom)
    allocs = []
    ps = []
    idx = 0
    while idx < num_d:
        x = dom[idx]
        require(x[0] == 0, label + " not normalized")
        t = 0
        while t < ipow(2, m):
            require(0 <= x[t] and x[t] <= b_max, label + " out of [0, B]")
            t += 1
        prof = others[:i_bidder] + [x] + others[i_bidder:]
        si = alloc_greedy(m, n, prof, tie_order)[i_bidder]
        p_sum = p_lex_int_sum(m, x, si, b_max)
        p_hor = p_lex_int_horner(m, x, si, b_max)
        require(p_sum == p_hor, label + " horner mismatch")
        require(p_sum <= 0, label + " positive payment")
        require(x[si] - p_sum >= 0, label + " IR violated")
        if si == 0:
            require(p_sum == 0, label + " nonzero payment on empty set")
        allocs.append(si)
        ps.append(p_sum)
        idx += 1

    edges = 0
    a_idx = 0
    while a_idx < num_d:
        a = dom[a_idx]
        sa = allocs[a_idx]
        pa = ps[a_idx]
        b_idx = 0
        while b_idx < num_d:
            if a_idx != b_idx:
                b = dom[b_idx]
                sb = allocs[b_idx]
                pb = ps[b_idx]
                if strong_ver_edge(m, a, b, sb):
                    edges += 1
                    lhs = a[sa] - pa
                    rhs = a[sb] - pb
                    require(lhs >= rhs, label + " truthfulness violated")
                    if sa != sb:
                        require(lhs > rhs, label + " strictness violated")
                    # Clique consistency check (if mutual strong-ver edges exist)
                    if strong_ver_edge(m, b, a, sa):
                        require(sa == sb, label + " cycle alloc mismatch")
                        require(pa == pb, label + " clique payment mismatch")
            b_idx += 1
        a_idx += 1
    return edges


def check_algebra():
    # Exact integer identity: (K-1)*sum_{s=1}^t K^s = K^{t+1} - K
    # and 2*(2*B_tilde+1) == K-1, and -2*K^{t+1} + (K^{t+1}-K) <= -2*K < -2*B_tilde
    b_tilde = 0
    checks = 0
    while b_tilde <= 30:
        k = 4 * b_tilde + 3
        require(k - 1 == 2 * (2 * b_tilde + 1), "K-1 identity")
        t = 0
        geom = 0
        while t <= 8:
            if t >= 1:
                geom = geom + ipow(k, t)
            kt1 = ipow(k, t + 1)
            require((k - 1) * geom == kt1 - k, "geom sum identity")
            bound = -2 * kt1 + 2 * (2 * b_tilde + 1) * geom
            require(bound == -kt1 - k, "bound identity")
            require(bound <= -2 * k, "bound <= -2K")
            require(bound < -2 * b_tilde, "bound < -2 B_tilde")
            checks += 1
            t += 1
        b_tilde += 1
    return checks


def all_mon_submod_int(m, b_max):
    n_sets = ipow(2, m)
    # Generate all normalized monotone submodular functions in {0..b_max}^{2^m}
    # by DFS in subset-size order
    sets_by_size = []
    sz = 1
    while sz <= m:
        s = 0
        while s < n_sets:
            cnt = 0
            e = 0
            while e < m:
                cnt += bit_at(s, e)
                e += 1
            if cnt == sz:
                sets_by_size.append(s)
            s += 1
        sz += 1

    results = []
    v = [0] * n_sets

    def dfs(pos):
        if pos == len(sets_by_size):
            results.append(tuple(v))
            return
        s = sets_by_size[pos]
        lo = 0
        hi = b_max
        e = 0
        while e < m:
            if bit_at(s, e) == 1:
                s_minus = s - ipow(2, e)
                if v[s_minus] > lo:
                    lo = v[s_minus]
                # submodularity: v[s] - v[s_minus] <= v[t_e] - v[t] for all t <= s_minus, e not in t
                t = 0
                while t < n_sets:
                    if t != s_minus and is_subset(t, s_minus, m):
                        cand = v[s_minus] + (v[set_bit(t, e)] - v[t])
                        if cand < hi:
                            hi = cand
                    t += 1
            e += 1
        val = lo
        while val <= hi:
            v[s] = val
            dfs(pos + 1)
            val += 1
        v[s] = 0

    dfs(0)
    return results


def mk_budget_add(m, weights, cap):
    n_sets = ipow(2, m)
    v = []
    s = 0
    while s < n_sets:
        tot = 0
        e = 0
        while e < m:
            if bit_at(s, e) == 1:
                tot = tot + weights[e]
            e += 1
        if tot > cap:
            tot = cap
        v.append(tot)
        s += 1
    return tuple(v)


def add_tuple(a, b):
    res = []
    j = 0
    while j < len(a):
        res.append(a[j] + b[j])
        j += 1
    return tuple(res)


def run_all():
    nodes, imports, binops = ast_self_audit(__file__)
    alg_checks = check_algebra()

    # 1. Section 5.1 (eps = 1/100, scaled by 1100)
    v1_51 = (0, 11990, 13200, 13200)
    b2a = (0, 25300, 13200, 25300)
    b2b = (0, 12100, 13200, 13200)
    b2c = (0, 11000, 12000, 12000)
    require(is_submod_mon(2, v1_51), "sec51 v1")
    for x in (b2a, b2b, b2c):
        require(is_submod_mon(2, x), "sec51 b2")
    require(alloc_greedy(2, 2, [v1_51, b2a], [0, 1])[1] == 1, "sec51 alloc a")
    require(alloc_greedy(2, 2, [v1_51, b2b], [0, 1])[1] == 1, "sec51 alloc b")
    require(alloc_greedy(2, 2, [v1_51, b2c], [0, 1])[1] == 2, "sec51 alloc c")
    e51 = check_domain_int(2, 2, [v1_51], 1, [b2a, b2b, b2c], [0, 1], 25300, "sec51")

    # 2. Theorem 6 (m=2, n=2, k=2 -> j=1..4, x=2, y=3, eps=1/10, scaled by 120)
    # 120*x=240, 120*y=360, 120*eps=12, 120*eps/j in {12, 6, 4, 3}
    b2_6 = (0, 240, 360, 600)
    b1_0 = (0, 252, 372, 606)
    d1_6 = [b1_0]
    for j in (1, 2, 3, 4):
        if j == 1:
            ej = 12
        elif j == 2:
            ej = 6
        elif j == 3:
            ej = 4
        else:
            ej = 3
        d1_6.append((0, 240 - ej, 366, 606 - ej))
        d1_6.append((0, 240 - ej, 384, 624 - ej))
    for x in d1_6:
        require(is_submod_mon(2, x), "thm6 submod")
    require(alloc_greedy(2, 2, [b1_0, b2_6], [1, 0])[0] == 1, "thm6 b0 alloc")
    idx6 = 1
    while idx6 < len(d1_6):
        require(alloc_greedy(2, 2, [d1_6[idx6], b2_6], [1, 0])[0] == 2, "thm6 other alloc")
        idx6 += 1
    e6 = check_domain_int(2, 2, [b1_6_o for b1_6_o in [b2_6]], 0, d1_6, [1, 0], 624, "thm6")

    # 3. Theorem 8 (m=3, n=2, eps=1/10, scaled by 30: eps*30=3)
    # Index order: 0=empty, 1=a, 2=b, 3=ab, 4=g, 5=ag, 6=bg, 7=abg
    b2_8 = (0, 30, 30, 60, 30, 60, 60, 90)
    ta = (0, 33, 60, 66, 60, 93, 93, 93)
    tb = (0, 33, 60, 60, 60, 93, 93, 93)
    tc = (0, 33, 33, 62, 35, 66, 60, 66)
    td = (0, 31, 33, 62, 35, 66, 60, 66)
    for x in (b2_8, ta, tb, tc, td):
        require(is_submod_mon(3, x), "thm8 submod")
    aa = alloc_greedy(3, 2, [ta, b2_8], [1, 0])[0]
    ab = alloc_greedy(3, 2, [tb, b2_8], [1, 0])[0]
    ac = alloc_greedy(3, 2, [tc, b2_8], [1, 0])[0]
    ad = alloc_greedy(3, 2, [td, b2_8], [1, 0])[0]
    require((aa, ab, ac, ad) == (3, 5, 5, 3), "thm8 allocs")
    require(strong_ver_edge(3, ta, tb, ab), "thm8 a->b")
    require(strong_ver_edge(3, tc, td, ad), "thm8 c->d")
    w_ab = ta[aa] - ta[ab]
    w_cd = tc[ac] - tc[ad]
    require(w_ab == -27 and w_cd == 4 and w_ab + w_cd == -23, "thm8 outcome cycle")
    e8 = check_domain_int(3, 2, [b2_8], 0, [ta, tb, tc, td], [1, 0], 93, "thm8")

    # 4. Exhaustive checks: ALL normalized monotone submodular functions
    dom_m2_b3 = all_mon_submod_int(2, 3)
    dom_m3_b1 = all_mon_submod_int(3, 1)
    require(len(dom_m2_b3) == 20, "m2 B3 count")
    require(len(dom_m3_b1) == 8, "m3 B1 count")
    for x in dom_m2_b3:
        require(is_submod_mon(2, x), "m2 B3 submod")
    for x in dom_m3_b1:
        require(is_submod_mon(3, x), "m3 B1 submod")
    ex_edges = 0
    for oth in (dom_m2_b3[0], dom_m2_b3[5], dom_m2_b3[10], dom_m2_b3[19]):
        for tie in ([0, 1], [1, 0]):
            ex_edges += check_domain_int(2, 2, [oth], 0, dom_m2_b3, tie, 3, "ex_m2_b3")
    for oth in (dom_m3_b1[0], dom_m3_b1[2], dom_m3_b1[5], dom_m3_b1[7]):
        for tie in ([0, 1], [1, 0]):
            ex_edges += check_domain_int(3, 2, [oth], 0, dom_m3_b1, tie, 1, "ex_m3_b1")

    # 5. Edge cases: m=0, m=1, n=1, B=0, ties with n=3, non-submodular monotone
    edge_case_edges = 0
    edge_case_edges += check_domain_int(0, 2, [(0,)], 0, [(0,)], [0, 1], 0, "m0")
    edge_case_edges += check_domain_int(1, 2, [(0, 2)], 0, [(0, 0), (0, 1), (0, 2), (0, 3)], [1, 0], 3, "m1_tie0")
    edge_case_edges += check_domain_int(1, 2, [(0, 2)], 0, [(0, 0), (0, 1), (0, 2), (0, 3)], [0, 1], 3, "m1_tie1")
    edge_case_edges += check_domain_int(3, 1, [], 0, dom_m3_b1, [0], 1, "n1")
    edge_case_edges += check_domain_int(3, 2, [(0, 0, 0, 0, 0, 0, 0, 0)], 0, [(0, 0, 0, 0, 0, 0, 0, 0)], [1, 0], 0, "B0")
    # Non-submodular (supermodular) normalized monotone functions on m=3, B=6
    ns1 = (0, 0, 0, 3, 0, 3, 3, 6)
    ns2 = (0, 1, 0, 4, 0, 2, 1, 6)
    ns3 = (0, 1, 1, 4, 1, 3, 2, 5)
    ns4 = (0, 0, 0, 0, 0, 0, 0, 0)
    ns5 = (0, 2, 2, 2, 2, 2, 2, 6)
    edge_case_edges += check_domain_int(3, 2, [ns3], 0, [ns1, ns2, ns3, ns4, ns5], [1, 0], 6, "nonsub")
    # 3-bidder tie-heavy m=4 check
    d4 = [
        (0,) * 16,
        mk_budget_add(4, (1, 1, 1, 1), 2),
        mk_budget_add(4, (2, 1, 0, 1), 3),
        mk_budget_add(4, (1, 2, 1, 0), 3),
        mk_budget_add(4, (2, 0, 2, 1), 4),
        mk_budget_add(4, (0, 2, 1, 2), 4),
        add_tuple(mk_budget_add(4, (1, 1, 0, 0), 1), mk_budget_add(4, (0, 0, 1, 2), 2)),
        add_tuple(mk_budget_add(4, (2, 0, 1, 0), 2), mk_budget_add(4, (0, 1, 0, 2), 2)),
        add_tuple(mk_budget_add(4, (1, 1, 1, 0), 2), mk_budget_add(4, (0, 1, 1, 1), 2)),
        mk_budget_add(4, (1, 1, 1, 1), 4),
    ]
    for x in d4:
        require(is_submod_mon(4, x), "d4 submod")
    for tie in ([0, 1, 2], [1, 0, 2], [2, 1, 0]):
        edge_case_edges += check_domain_int(4, 3, [d4[1], d4[2]], 1, d4, tie, 4, "m4_n3")

    # 6. Mixed-denominator rationals using delta = 1 / Q^2 (no domain lcm in K or D!)
    # Use denominators in {1, 2, 3, 5}, Q = 5, delta_inv = 25, B = 4, b_tilde = 100
    # Common multiplier C = 30 used ONLY to run exact integer alloc_greedy / strong_ver_edge comparisons
    rat_specs = [
        # (num_weights, w_den, cap_num, cap_den) -> sum capped, wait: keep uniform den per bid or mixed
        ((0, 0, 0), 1, 0, 1),
        ((1, 2, 1), 2, 3, 2),
        ((2, 1, 3), 3, 4, 3),
        ((5, 3, 4), 5, 7, 5),
        ((1, 1, 1), 1, 2, 1),
        ((3, 2, 2), 2, 5, 2),
        ((4, 5, 2), 3, 8, 3),
        ((6, 4, 9), 5, 11, 5),
        ((2, 2, 2), 1, 4, 1),
        ((7, 5, 3), 5, 10, 5),
    ]
    b_num_list = []
    b_den_list = []
    b_scaled30 = []
    for ws, wd, cn, cd in rat_specs:
        # wd == cd in every spec above so each value stays a single fraction with den <= 5
        require(wd == cd, "spec den")
        ns = []
        ds = []
        sc = []
        s = 0
        while s < 8:
            tot = 0
            e = 0
            while e < 3:
                if bit_at(s, e) == 1:
                    tot = tot + ws[e]
                e += 1
            if tot > cn:
                tot = cn
            require(tot <= 4 * wd, "rat <= B=4")
            ns.append(tot)
            ds.append(wd)
            # exact integer 30 * (tot / wd)
            mult30 = 0
            if wd == 1:
                mult30 = 30
            elif wd == 2:
                mult30 = 15
            elif wd == 3:
                mult30 = 10
            elif wd == 5:
                mult30 = 6
            else:
                raise SystemExit("FAIL: unexpected wd")
            sc.append(tot * mult30)
            s += 1
        b_num_list.append(tuple(ns))
        b_den_list.append(tuple(ds))
        b_scaled30.append(tuple(sc))
    rat_edges = 0
    b2_rat = b_scaled30[4]
    r_allocs = [alloc_greedy(3, 2, [x, b2_rat], [1, 0])[0] for x in b_scaled30]
    r_ps = [
        p_lex_rat_horner(3, b_num_list[idx], b_den_list[idx], r_allocs[idx], 100, 25)
        for idx in range(len(b_scaled30))
    ]
    for idx in range(len(b_scaled30)):
        pn, pd = r_ps[idx]
        require(pn <= 0 and pd > 0, "rat sign")
        if r_allocs[idx] == 0:
            require(pn == 0, "rat empty zero")
    ai = 0
    while ai < len(b_scaled30):
        bi = 0
        while bi < len(b_scaled30):
            if ai != bi and strong_ver_edge(3, b_scaled30[ai], b_scaled30[bi], r_allocs[bi]):
                rat_edges += 1
                # Compare 30 * (a[sa] - a[sb]) >= 30 * (pn_a/pd_a - pn_b/pd_b)
                # Cross-multiply by pd_a * pd_b > 0:
                pna, pda = r_ps[ai]
                pnb, pdb = r_ps[bi]
                lhs = (b_scaled30[ai][r_allocs[ai]] - b_scaled30[ai][r_allocs[bi]]) * pda * pdb
                rhs = 30 * (pna * pdb - pnb * pda)
                require(lhs >= rhs, "rat truthfulness violated")
                if r_allocs[ai] != r_allocs[bi]:
                    require(lhs > rhs, "rat strictness violated")
            bi += 1
        ai += 1

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + str(imports)
        + " binops=" + str(binops)
        + " | ALG_CHECKS=" + str(alg_checks)
        + " | SEC51_E=" + str(e51)
        + " THM6_E=" + str(e6)
        + " THM8_CYC=" + str(w_ab + w_cd) + "_E=" + str(e8)
        + " | EX_M2B3=" + str(len(dom_m2_b3))
        + " EX_M3B1=" + str(len(dom_m3_b1))
        + " EX_E=" + str(ex_edges)
        + " | EDGE_CASE_E=" + str(edge_case_edges)
        + " | RAT_E=" + str(rat_edges)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    run_all()
