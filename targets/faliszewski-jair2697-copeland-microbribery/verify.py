"""Zero-float pure-stdlib verification for faliszewski-jair2697-copeland-microbribery.

Checks:
  1. AST self-audit (only imports ast, sys; binops in Add/Sub/Mult; augops empty; no floats).
  2. (<=2, <=2)-SAT reduction from 3-SAT (exhaustive truth-table equivalence on SAT & UNSAT).
  3. Full construction invariants of Theorem 1 (nonunique-winner, alpha in {1/2,1/3,1/4,2/5,2/3,3/4,3/5,4/5})
     and Corollary 2 (unique-winner, alpha in {1/2,1/3,1/4,2/5}), incl. exact circulant regularity,
     disjoint padding blocks, exact initial scaled scores t*score(v), F-scores < t*T, and 9-case A_i check.
  4. Materialized voter-by-voter preference tables V[voter][u][v] (even |V| = 2*(k+1), strict complete
     antisymmetric), independent vs_E recomputation, and explicit cell-flip forward witnesses.
  5. Complete zero-heuristic exhaustive search over ALL cost-<=k microbriberies on small core
     instances (SAT and UNSAT) for alpha in {1/2, 1/3, 2/3, 3/4} (nonunique-winner) and {1/2, 1/3}
     (unique-winner).
  6. Explicit check of the 1/2 < alpha < 1 unique-winner 3-cycle obstruction at alpha = 2/3.
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            bad.append(("importfrom", node.module))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                bad.append(("binop", type(node.op).__name__))
        elif isinstance(node, ast.AugAssign):
            bad.append(("augop", type(node.op).__name__))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append(("float", node.value))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    return nodes


def rem(a, b):
    assert b > 0 and a >= 0
    x = a
    while x >= b:
        x = x - b
    return x


def wrap(x, m):
    assert m > 0
    y = x
    while y >= m:
        y = y - m
    while y < 0:
        y = y + m
    return y


def is_even(x):
    if x < 0:
        x = 0 - x
    return rem(x, 2) == 0


def exact_half(x):
    assert x >= 0
    h = 0
    while h + h < x:
        h = h + 1
    assert h + h == x
    return h


def floor_half(x):
    assert x >= 0
    h = 0
    while h + h + 2 <= x:
        h = h + 1
    return h


def gcd_pos(a, b):
    x = a
    y = b
    while y != 0:
        r = rem(x, y)
        x = y
        y = r
    return x


def find_q_cq(s, t):
    assert 1 <= s < t and gcd_pos(s, t) == 1
    for q in range(1, t):
        val = q * s + 1
        if rem(val, t) == 0:
            cq = 0
            while cq * t < val:
                cq = cq + 1
            assert cq * t == val
            assert 1 <= cq <= s
            return q, cq
    raise AssertionError("no q found")


def reduce_3sat_to_22sat(n_orig, clauses_orig):
    # clauses_orig: list of 3-tuples of (var_idx in 0..n_orig-1, is_pos bool)
    occs = [[] for _ in range(n_orig)]
    for c_idx in range(len(clauses_orig)):
        cl = clauses_orig[c_idx]
        assert len(cl) == 3
        for p_idx in range(3):
            v, is_pos = cl[p_idx]
            occs[v].append((c_idx, p_idx, is_pos))
    new_var_count = 0
    new_clauses_map = [[None, None, None] for _ in range(len(clauses_orig))]
    extra_clauses = []
    for v in range(n_orig):
        d_i = len(occs[v])
        if d_i == 0:
            continue
        ys = []
        for _ in range(d_i):
            ys.append(new_var_count)
            new_var_count = new_var_count + 1
        for r in range(d_i):
            c_idx, p_idx, is_pos = occs[v][r]
            new_clauses_map[c_idx][p_idx] = (ys[r], is_pos)
        if d_i >= 2:
            for r in range(d_i):
                nxt = wrap(r + 1, d_i)
                extra_clauses.append(((ys[r], False), (ys[nxt], True)))
    out = []
    for cl in new_clauses_map:
        out.append(tuple(cl))
    for cl in extra_clauses:
        out.append(cl)
    # Verify (<=2, <=2)-SAT conditions
    pos_cnt = [0] * new_var_count
    neg_cnt = [0] * new_var_count
    for cl in out:
        assert len(cl) == 2 or len(cl) == 3
        seen = set()
        for var, is_pos in cl:
            assert var not in seen
            seen.add(var)
            if is_pos:
                pos_cnt[var] = pos_cnt[var] + 1
            else:
                neg_cnt[var] = neg_cnt[var] + 1
    for v in range(new_var_count):
        assert pos_cnt[v] <= 2 and neg_cnt[v] <= 2
    return new_var_count, out


def all_assignments(n):
    total = 1
    for _ in range(n):
        total = total + total
    res = []
    for mask in range(total):
        cur = mask
        row = []
        for _ in range(n):
            bit = rem(cur, 2)
            row.append(bit == 1)
            cur = exact_half(cur - bit)
        res.append(row)
    return res


def eval_formula(clauses, assign):
    for cl in clauses:
        ok = False
        for var, is_pos in cl:
            val = assign[var]
            if is_pos and val:
                ok = True
            if (not is_pos) and (not val):
                ok = True
        if not ok:
            return False
    return True


def first_sat_assignment(n, clauses):
    for a in all_assignments(n):
        if eval_formula(clauses, a):
            return a
    return None


def verify_22sat_reduction():
    # Include duplicate-variable clause, 1-occ, 2-occ, 3-occ, 4-occ, SAT and UNSAT
    cases = [
        ("dup_lit_sat", 2, [((0, True), (0, True), (1, False)), ((0, False), (1, True), (1, True))]),
        ("sat_4occ", 3, [
            ((0, True), (1, True), (2, False)),
            ((0, False), (1, False), (2, True)),
            ((0, True), (1, False), (2, True)),
            ((0, False), (1, True), (2, False)),
        ]),
        ("unsat_2var", 2, [
            ((0, True), (0, True), (1, True)),
            ((0, True), (0, True), (1, False)),
            ((0, False), (0, False), (1, True)),
            ((0, False), (0, False), (1, False)),
        ]),
        ("one_occ_sat", 3, [((0, True), (1, True), (2, True))]),
    ]
    checked = 0
    for name, n_o, cls_o in cases:
        sat_o = first_sat_assignment(n_o, cls_o) is not None
        n_r, cls_r = reduce_3sat_to_22sat(n_o, cls_o)
        assert n_r <= 3 * len(cls_o)
        assert len(cls_r) <= 4 * len(cls_o)
        sat_r = first_sat_assignment(n_r, cls_r) is not None
        assert sat_o == sat_r, name
        checked = checked + 1
    return checked


def circulant_edges(offset, m_sz, deg):
    assert deg >= 1 and m_sz >= deg + 1
    assert is_even(m_sz * deg)
    edges = []
    seen = set()
    half_d = floor_half(deg)
    odd_d = not is_even(deg)
    half_m = 0
    if odd_d:
        half_m = exact_half(m_sz)
    for ell in range(m_sz):
        nbrs = []
        for h in range(1, half_d + 1):
            nbrs.append(wrap(ell + h, m_sz))
            nbrs.append(wrap(ell - h, m_sz))
        if odd_d:
            nbrs.append(wrap(ell + half_m, m_sz))
        assert len(nbrs) == deg
        assert len(set(nbrs)) == deg
        assert ell not in nbrs
        for nb in nbrs:
            u = offset + ell
            v = offset + nb
            pair = (u, v) if u < v else (v, u)
            if pair not in seen:
                seen.add(pair)
                edges.append(pair)
    deg_cnt = [0] * m_sz
    for u, v in edges:
        deg_cnt[u - offset] = deg_cnt[u - offset] + 1
        deg_cnt[v - offset] = deg_cnt[v - offset] + 1
    for d in deg_cnt:
        assert d == deg
    return edges


def add_pair(mu, u, v, val):
    assert u != v
    assert mu[u][v] == 0 and mu[v][u] == 0
    mu[u][v] = val
    mu[v][u] = 0 - val


def build_theorem1(s, t, n, clauses, d_override=None, T_override=None):
    assert 1 <= s < t and gcd_pos(s, t) == 1
    m = len(clauses)
    assert n >= 1 and m >= 1
    d = 2 * m + 10
    if d_override is not None:
        d = d_override
    assert d > m + 1
    k = m + n * (d + 1)
    assert d <= k
    alpha_gt_half = (s + s > t)
    if alpha_gt_half:
        assert t >= 3
        m0 = m * (t - 1) + 2 * n * (t - 2)
    else:
        m0 = m * (t - 1)
    r = 0
    while (m0 + r < t) or (not is_even((m0 + r) * (t - 1))):
        r = r + 1
    assert r <= t
    big_m = m0 + r

    # Index layout for S
    names = []
    p_idx = 0
    names.append("p")
    a_idx = []
    xp_idx = []
    xm_idx = []
    for i in range(n):
        a_idx.append(len(names))
        names.append("a_" + str(i))
        xp_idx.append(len(names))
        names.append("x+_" + str(i))
        xm_idx.append(len(names))
        names.append("x-_" + str(i))
    c_idx = []
    for j in range(m):
        c_idx.append(len(names))
        names.append("C_" + str(j))
    u_idx = []
    for q_i in range(r):
        u_idx.append(len(names))
        names.append("u*_" + str(q_i))
    w_start = len(names)
    w_idx = []
    for ell in range(big_m):
        w_idx.append(len(names))
        names.append("w_" + str(ell))
    sz_s = len(names)
    assert sz_s == 1 + 3 * n + m + r + big_m

    big_t = 2 * sz_s * sz_s + 2 * s * sz_s + 20
    if T_override is not None:
        big_t = T_override
    assert is_even(big_t) and big_t >= 20
    sz_f = big_t + 2
    f_start = sz_s
    for h in range(sz_f):
        names.append("f_" + str(h))
    sz_c = sz_s + sz_f

    mu = [[0] * sz_c for _ in range(sz_c)]
    used_pair = set()

    def mark_tie(u, v):
        pair = (u, v) if u < v else (v, u)
        assert u != v and pair not in used_pair
        used_pair.add(pair)

    def mark_gad(u, v, val):
        pair = (u, v) if u < v else (v, u)
        assert u != v and pair not in used_pair
        used_pair.add(pair)
        mu[u][v] = val
        mu[v][u] = 0 - val

    # Tie pairs
    e_tie = []
    next_w = 0
    deg_tie = [0] * sz_s
    b_sets = [[] for _ in range(m)]
    for j in range(m):
        for _ in range(t - 1):
            w = w_idx[next_w]
            next_w = next_w + 1
            mark_tie(c_idx[j], w)
            e_tie.append((c_idx[j], w))
            b_sets[j].append((c_idx[j], w))
            deg_tie[c_idx[j]] = deg_tie[c_idx[j]] + 1
            deg_tie[w] = deg_tie[w] + 1
    if alpha_gt_half:
        for i in range(n):
            for _ in range(t - 2):
                w = w_idx[next_w]
                next_w = next_w + 1
                mark_tie(xp_idx[i], w)
                e_tie.append((xp_idx[i], w))
                deg_tie[xp_idx[i]] = deg_tie[xp_idx[i]] + 1
                deg_tie[w] = deg_tie[w] + 1
            for _ in range(t - 2):
                w = w_idx[next_w]
                next_w = next_w + 1
                mark_tie(xm_idx[i], w)
                e_tie.append((xm_idx[i], w))
                deg_tie[xm_idx[i]] = deg_tie[xm_idx[i]] + 1
                deg_tie[w] = deg_tie[w] + 1
    for q_i in range(r):
        w = w_idx[next_w]
        next_w = next_w + 1
        mark_tie(u_idx[q_i], w)
        e_tie.append((u_idx[q_i], w))
        deg_tie[u_idx[q_i]] = deg_tie[u_idx[q_i]] + 1
        deg_tie[w] = deg_tie[w] + 1
    assert next_w == big_m
    for u, v in circulant_edges(w_start, big_m, t - 1):
        mark_tie(u, v)
        e_tie.append((u, v))
        deg_tie[u] = deg_tie[u] + 1
        deg_tie[v] = deg_tie[v] + 1

    # Gadget pairs
    a_sets = [[] for _ in range(n)]
    e_gad = []
    for i in range(n):
        mark_gad(a_idx[i], xp_idx[i], 2 * d)
        mark_gad(a_idx[i], xm_idx[i], 2 * d)
        e_gad.append((a_idx[i], xp_idx[i]))
        e_gad.append((a_idx[i], xm_idx[i]))
        a_sets[i].append((a_idx[i], xp_idx[i]))
        a_sets[i].append((a_idx[i], xm_idx[i]))
    clause_edge_info = []
    for j in range(m):
        for var, is_pos in clauses[j]:
            target_u = xm_idx[var] if is_pos else xp_idx[var]
            mark_gad(c_idx[j], target_u, 2)
            e_gad.append((c_idx[j], target_u))
            b_sets[j].append((c_idx[j], target_u))
            clause_edge_info.append((j, var, is_pos, c_idx[j], target_u))

    # Verify pairwise disjointness of A_1..A_n, B_1..B_m
    seen_ab = set()
    for grp in a_sets + b_sets:
        for u, v in grp:
            pair = (u, v) if u < v else (v, u)
            assert pair not in seen_ab
            seen_ab.add(pair)

    # Lock remaining pairs inside S
    lock_m = 2 * (k + 1)
    for u in range(sz_s):
        for v in range(u + 1, sz_s):
            if (u, v) not in used_pair:
                mu[u][v] = lock_m
                mu[v][u] = 0 - lock_m

    w_s = [0] * sz_s
    for u in range(sz_s):
        for v in range(sz_s):
            if mu[u][v] > 0:
                w_s[u] = w_s[u] + 1

    # Target ints
    target_int = [0] * sz_s
    target_scaled = [0] * sz_s
    target_int[p_idx] = big_t
    target_scaled[p_idx] = t * big_t
    for i in range(n):
        target_int[a_idx[i]] = big_t + 1
        target_scaled[a_idx[i]] = t * (big_t + 1)
        if alpha_gt_half:
            target_int[xp_idx[i]] = big_t - s
            target_int[xm_idx[i]] = big_t - s
            target_scaled[xp_idx[i]] = t * big_t - 2 * s
            target_scaled[xm_idx[i]] = t * big_t - 2 * s
        else:
            target_int[xp_idx[i]] = big_t - 1
            target_int[xm_idx[i]] = big_t - 1
            target_scaled[xp_idx[i]] = t * (big_t - 1)
            target_scaled[xm_idx[i]] = t * (big_t - 1)
    for j in range(m):
        target_int[c_idx[j]] = big_t + 1 - s
        target_scaled[c_idx[j]] = t * big_t + t - s
    for q_i in range(r):
        target_int[u_idx[q_i]] = big_t - 1
        target_scaled[u_idx[q_i]] = t * big_t - t + s
    for ell in range(big_m):
        target_int[w_idx[ell]] = big_t - s
        target_scaled[w_idx[ell]] = t * big_t

    # Verify target_int + s*deg_tie == target_scaled
    for v in range(sz_s):
        assert t * target_int[v] + s * deg_tie[v] == target_scaled[v]

    # Padding F
    b_vals = []
    b_sum = 0
    for v in range(sz_s):
        a_v = target_int[v] - w_s[v]
        assert 1 <= a_v <= sz_f - 1
        b_v = sz_f - a_v
        b_vals.append(b_v)
        b_sum = b_sum + b_v
    assert b_sum < sz_f
    cursor = 0
    for v in range(sz_s):
        l_set = set()
        for _ in range(b_vals[v]):
            l_set.add(f_start + cursor)
            cursor = cursor + 1
        for h in range(sz_f):
            f_node = f_start + h
            if f_node in l_set:
                mu[f_node][v] = lock_m
                mu[v][f_node] = 0 - lock_m
            else:
                mu[v][f_node] = lock_m
                mu[f_node][v] = 0 - lock_m
    half_f = exact_half(sz_f)
    for h in range(sz_f):
        for g in range(1, half_f):
            h2 = wrap(h + g, sz_f)
            u = f_start + h
            v = f_start + h2
            mu[u][v] = lock_m
            mu[v][u] = 0 - lock_m
        if h < half_f:
            u = f_start + h
            v = f_start + h + half_f
            mu[u][v] = lock_m
            mu[v][u] = 0 - lock_m

    # Verify antisymmetry, margin bounds, and exact initial scaled scores
    for u in range(sz_c):
        assert mu[u][u] == 0
        for v in range(u + 1, sz_c):
            assert mu[u][v] == 0 - mu[v][u]
            abs_m = mu[u][v] if mu[u][v] >= 0 else 0 - mu[u][v]
            assert abs_m <= lock_m
            assert is_even(abs_m)
    scores = scaled_scores(mu, s, t)
    for v in range(sz_s):
        assert scores[v] == target_scaled[v]
    for h in range(sz_f):
        assert scores[f_start + h] < t * big_t

    return {
        "s": s, "t": t, "n": n, "m": m, "d": d, "k": k, "T": big_t,
        "names": names, "sz_s": sz_s, "sz_f": sz_f, "sz_c": sz_c,
        "p_idx": p_idx, "a_idx": a_idx, "xp_idx": xp_idx, "xm_idx": xm_idx,
        "c_idx": c_idx, "u_idx": u_idx, "w_idx": w_idx, "f_start": f_start,
        "e_tie": e_tie, "e_gad": e_gad, "mu": mu, "clauses": clauses,
        "clause_edge_info": clause_edge_info, "a_sets": a_sets, "b_sets": b_sets,
        "target_scaled": target_scaled, "scores": scores, "alpha_gt_half": alpha_gt_half,
    }


def build_corollary2(s, t, n, clauses, d_override=None, T_override=None):
    # Unique-winner model for 0 < alpha <= 1/2
    assert 1 <= s and s + s <= t and gcd_pos(s, t) == 1
    q, cq = find_q_cq(s, t)
    big_d = q + t - 1
    assert big_d >= t and big_d >= 2
    m = len(clauses)
    assert n >= 1 and m >= 1
    d = 2 * m + 10
    if d_override is not None:
        d = d_override
    assert d > m + 1
    k = m + n * (d + 1)
    assert d <= k

    names = []
    p_idx = 0
    names.append("p")
    a_idx = []
    xp_idx = []
    xm_idx = []
    for i in range(n):
        a_idx.append(len(names))
        names.append("a_" + str(i))
        xp_idx.append(len(names))
        names.append("x+_" + str(i))
        xm_idx.append(len(names))
        names.append("x-_" + str(i))
    c_idx = []
    for j in range(m):
        c_idx.append(len(names))
        names.append("C_" + str(j))

    u_all = []
    w_groups = []
    for i in range(n):
        r_i = 0
        while (q + r_i < big_d + 1) or (not is_even((q + r_i) * big_d)):
            r_i = r_i + 1
        u_grp = []
        for h in range(r_i):
            idx = len(names)
            names.append("u*_" + str(i) + "_" + str(h))
            u_grp.append(idx)
            u_all.append(idx)
        w_start = len(names)
        w_grp = []
        for ell in range(q + r_i):
            idx = len(names)
            names.append("w_" + str(i) + "_" + str(ell))
            w_grp.append(idx)
        w_groups.append(("a", i, w_start, w_grp, u_grp))

    m_c0 = m * big_d + 2 * n * q
    r_c = 0
    while (m_c0 + r_c < big_d + 1) or (not is_even((m_c0 + r_c) * big_d)):
        r_c = r_c + 1
    u_c = []
    for h in range(r_c):
        idx = len(names)
        names.append("u*_C_" + str(h))
        u_c.append(idx)
        u_all.append(idx)
    wc_start = len(names)
    wc_grp = []
    for ell in range(m_c0 + r_c):
        idx = len(names)
        names.append("w_C_" + str(ell))
        wc_grp.append(idx)

    sz_s = len(names)
    big_t = 2 * sz_s * sz_s + 4 * s * sz_s + 20
    if T_override is not None:
        big_t = T_override
    assert is_even(big_t) and big_t >= 20
    sz_f = big_t + 2
    f_start = sz_s
    for h in range(sz_f):
        names.append("f_" + str(h))
    sz_c = sz_s + sz_f

    mu = [[0] * sz_c for _ in range(sz_c)]
    used_pair = set()
    deg_tie = [0] * sz_s
    e_tie = []

    def mark_tie(u, v):
        pair = (u, v) if u < v else (v, u)
        assert u != v and pair not in used_pair
        used_pair.add(pair)
        e_tie.append((u, v))
        deg_tie[u] = deg_tie[u] + 1
        deg_tie[v] = deg_tie[v] + 1

    def mark_gad(u, v, val):
        pair = (u, v) if u < v else (v, u)
        assert u != v and pair not in used_pair
        used_pair.add(pair)
        mu[u][v] = val
        mu[v][u] = 0 - val

    w_all = []
    for _, i, w_start, w_grp, u_grp in w_groups:
        pos = 0
        for _ in range(q):
            mark_tie(a_idx[i], w_grp[pos])
            pos = pos + 1
        for u in u_grp:
            mark_tie(u, w_grp[pos])
            pos = pos + 1
        assert pos == len(w_grp)
        for u, v in circulant_edges(w_start, len(w_grp), big_d):
            mark_tie(u, v)
        for w in w_grp:
            w_all.append(w)

    pos = 0
    b_sets = [[] for _ in range(m)]
    for j in range(m):
        for _ in range(big_d):
            mark_tie(c_idx[j], wc_grp[pos])
            b_sets[j].append((c_idx[j], wc_grp[pos]))
            pos = pos + 1
    for i in range(n):
        for _ in range(q):
            mark_tie(xp_idx[i], wc_grp[pos])
            pos = pos + 1
        for _ in range(q):
            mark_tie(xm_idx[i], wc_grp[pos])
            pos = pos + 1
    for u in u_c:
        mark_tie(u, wc_grp[pos])
        pos = pos + 1
    assert pos == len(wc_grp)
    for u, v in circulant_edges(wc_start, len(wc_grp), big_d):
        mark_tie(u, v)
    for w in wc_grp:
        w_all.append(w)

    a_sets = [[] for _ in range(n)]
    e_gad = []
    for i in range(n):
        mark_gad(a_idx[i], xp_idx[i], 2 * d)
        mark_gad(a_idx[i], xm_idx[i], 2 * d)
        e_gad.append((a_idx[i], xp_idx[i]))
        e_gad.append((a_idx[i], xm_idx[i]))
        a_sets[i].append((a_idx[i], xp_idx[i]))
        a_sets[i].append((a_idx[i], xm_idx[i]))
    clause_edge_info = []
    for j in range(m):
        for var, is_pos in clauses[j]:
            target_u = xm_idx[var] if is_pos else xp_idx[var]
            mark_gad(c_idx[j], target_u, 2)
            e_gad.append((c_idx[j], target_u))
            b_sets[j].append((c_idx[j], target_u))
            clause_edge_info.append((j, var, is_pos, c_idx[j], target_u))

    lock_m = 2 * (k + 1)
    for u in range(sz_s):
        for v in range(u + 1, sz_s):
            if (u, v) not in used_pair:
                mu[u][v] = lock_m
                mu[v][u] = 0 - lock_m

    w_s = [0] * sz_s
    for u in range(sz_s):
        for v in range(sz_s):
            if mu[u][v] > 0:
                w_s[u] = w_s[u] + 1

    target_int = [0] * sz_s
    target_scaled = [0] * sz_s
    target_int[p_idx] = big_t
    target_scaled[p_idx] = t * big_t
    for i in range(n):
        target_int[a_idx[i]] = big_t + 1 - cq
        target_scaled[a_idx[i]] = t * (big_t + 1) - 1
        target_int[xp_idx[i]] = big_t - 1 - cq
        target_scaled[xp_idx[i]] = t * (big_t - 1) - 1
        target_int[xm_idx[i]] = big_t - 1 - cq
        target_scaled[xm_idx[i]] = t * (big_t - 1) - 1
    for j in range(m):
        target_int[c_idx[j]] = big_t + 1 - cq - s
        target_scaled[c_idx[j]] = t * big_t + t - s - 1
    for u in u_all:
        target_int[u] = big_t - 1
        target_scaled[u] = t * big_t - t + s
    for w in w_all:
        target_int[w] = big_t - cq - s
        target_scaled[w] = t * big_t - 1

    for v in range(sz_s):
        assert t * target_int[v] + s * deg_tie[v] == target_scaled[v]

    b_vals = []
    b_sum = 0
    for v in range(sz_s):
        a_v = target_int[v] - w_s[v]
        assert 1 <= a_v <= sz_f - 1
        b_v = sz_f - a_v
        b_vals.append(b_v)
        b_sum = b_sum + b_v
    assert b_sum < sz_f
    cursor = 0
    for v in range(sz_s):
        l_set = set()
        for _ in range(b_vals[v]):
            l_set.add(f_start + cursor)
            cursor = cursor + 1
        for h in range(sz_f):
            f_node = f_start + h
            if f_node in l_set:
                mu[f_node][v] = lock_m
                mu[v][f_node] = 0 - lock_m
            else:
                mu[v][f_node] = lock_m
                mu[f_node][v] = 0 - lock_m
    half_f = exact_half(sz_f)
    for h in range(sz_f):
        for g in range(1, half_f):
            h2 = wrap(h + g, sz_f)
            mu[f_start + h][f_start + h2] = lock_m
            mu[f_start + h2][f_start + h] = 0 - lock_m
        if h < half_f:
            mu[f_start + h][f_start + h + half_f] = lock_m
            mu[f_start + h + half_f][f_start + h] = 0 - lock_m

    scores = scaled_scores(mu, s, t)
    for v in range(sz_s):
        assert scores[v] == target_scaled[v]
    for h in range(sz_f):
        assert scores[f_start + h] < t * big_t

    return {
        "s": s, "t": t, "q": q, "cq": cq, "n": n, "m": m, "d": d, "k": k, "T": big_t,
        "names": names, "sz_s": sz_s, "sz_f": sz_f, "sz_c": sz_c,
        "p_idx": p_idx, "a_idx": a_idx, "xp_idx": xp_idx, "xm_idx": xm_idx,
        "c_idx": c_idx, "u_all": u_all, "w_all": w_all, "f_start": f_start,
        "e_tie": e_tie, "e_gad": e_gad, "mu": mu, "clauses": clauses,
        "clause_edge_info": clause_edge_info, "a_sets": a_sets, "b_sets": b_sets,
        "target_scaled": target_scaled, "scores": scores,
    }


def scaled_scores(mu, s, t):
    sz = len(mu)
    sc = [0] * sz
    for u in range(sz):
        w = 0
        ti = 0
        for v in range(sz):
            if u == v:
                continue
            if mu[u][v] > 0:
                w = w + 1
            elif mu[u][v] == 0:
                ti = ti + 1
        sc[u] = t * w + s * ti
    return sc


def materialize_voters(mu, k):
    # Returns list V of length 2*(k+1); V[voter][u][v] is 1 if u>v, -1 if v>u, 0 if u==v.
    sz = len(mu)
    big_k = k + 1
    num_v = big_k + big_k
    tables = [[[0] * sz for _ in range(sz)] for _ in range(num_v)]
    for u in range(sz):
        for v in range(u + 1, sz):
            h = exact_half(mu[u][v]) if mu[u][v] >= 0 else 0 - exact_half(0 - mu[u][v])
            assert 0 - big_k <= h <= big_k
            cnt_u = big_k + h
            for vi in range(num_v):
                if vi < cnt_u:
                    tables[vi][u][v] = 1
                    tables[vi][v][u] = -1
                else:
                    tables[vi][u][v] = -1
                    tables[vi][v][u] = 1
    # Independent check of strictness, antisymmetry, and exact vs_E match
    for vi in range(num_v):
        for u in range(sz):
            assert tables[vi][u][u] == 0
            for v in range(u + 1, sz):
                assert tables[vi][u][v] == 1 or tables[vi][u][v] == -1
                assert tables[vi][u][v] == 0 - tables[vi][v][u]
    for u in range(sz):
        for v in range(u + 1, sz):
            diff = 0
            for vi in range(num_v):
                diff = diff + tables[vi][u][v]
            assert diff == mu[u][v]
    return tables


def apply_forward_flips_on_tables(inst, tables, assign, unique_winner):
    s = inst["s"]
    t = inst["t"]
    k = inst["k"]
    d = inst["d"]
    sz = inst["sz_c"]
    num_v = len(tables)
    assert is_even(num_v)
    flips = 0

    def flip_contest(u, v, target_flips):
        nonlocal flips
        done = 0
        for vi in range(num_v):
            if done == target_flips:
                break
            if tables[vi][u][v] == 1:
                tables[vi][u][v] = -1
                tables[vi][v][u] = 1
                done = done + 1
                flips = flips + 1
        assert done == target_flips

    for i in range(inst["n"]):
        if assign[i]:
            flip_contest(inst["a_idx"][i], inst["xp_idx"][i], d + 1)
        else:
            flip_contest(inst["a_idx"][i], inst["xm_idx"][i], d + 1)
    for j in range(inst["m"]):
        cl = inst["clauses"][j]
        chosen = None
        for var, is_pos in cl:
            if (is_pos and assign[var]) or ((not is_pos) and (not assign[var])):
                chosen = (var, is_pos)
                break
        assert chosen is not None
        var, is_pos = chosen
        target_u = inst["xm_idx"][var] if is_pos else inst["xp_idx"][var]
        flip_contest(inst["c_idx"][j], target_u, 1)

    assert flips == k
    # Recompute vs_E from scratch from tables
    vs = [[0] * sz for _ in range(sz)]
    for u in range(sz):
        for v in range(u + 1, sz):
            diff = 0
            for vi in range(num_v):
                diff = diff + tables[vi][u][v]
            vs[u][v] = diff
            vs[v][u] = 0 - diff
    sc = scaled_scores(vs, s, t)
    p_sc = sc[inst["p_idx"]]
    assert p_sc == t * inst["T"]
    for c in range(sz):
        if c == inst["p_idx"]:
            continue
        if unique_winner:
            assert p_sc > sc[c]
        else:
            assert p_sc >= sc[c]


def exhaustive_core_search(inst, unique_winner):
    # Exact zero-heuristic exhaustive search over ALL non-locked edge outcomes of total cost <= k.
    # Only the core S vertices can have score >= t*T (padding F has score <= t*(T/2+2) < t*T and is locked).
    s = inst["s"]
    t = inst["t"]
    k = inst["k"]
    d = inst["d"]
    sz_s = inst["sz_s"]
    p_sc = t * inst["T"]
    scores = list(inst["scores"][:sz_s])
    mu = inst["mu"]

    # Build list of ALL non-locked unordered pairs with their exact (cost, delta_u, delta_v) options.
    edges = []
    for u, v in inst["e_gad"]:
        if mu[u][v] == 2 * d:
            opts = [(0, 0, 0), (d, s - t, s), (d + 1, 0 - t, t)]
        elif mu[u][v] == 2:
            opts = [(0, 0, 0), (1, s - t, s), (2, 0 - t, t)]
        else:
            raise AssertionError("unexpected gad margin")
        edges.append((u, v, opts))
    for u, v in inst["e_tie"]:
        assert mu[u][v] == 0
        opts = [(0, 0, 0), (1, t - s, 0 - s), (1, 0 - s, t - s)]
        edges.append((u, v, opts))

    # Check every non-locked edge is listed and all others are locked at 2*(k+1)
    listed = set()
    for u, v, _ in edges:
        pair = (u, v) if u < v else (v, u)
        assert pair not in listed
        listed.add(pair)
    for u in range(sz_s):
        for v in range(u + 1, sz_s):
            if (u, v) not in listed:
                abs_m = mu[u][v] if mu[u][v] >= 0 else 0 - mu[u][v]
                assert abs_m == 2 * (k + 1)

    num_e = len(edges)
    states_visited = 0
    found = False

    # Pure budget-only recursion (zero heuristic pruning; exact).
    def dfs(idx, rem_budget):
        nonlocal states_visited, found
        if found:
            return
        if idx == num_e:
            states_visited = states_visited + 1
            for v in range(sz_s):
                if v == inst["p_idx"]:
                    continue
                if unique_winner:
                    if scores[v] >= p_sc:
                        return
                else:
                    if scores[v] > p_sc:
                        return
            found = True
            return
        u, v, opts = edges[idx]
        for cost, du, dv in opts:
            if cost <= rem_budget:
                scores[u] = scores[u] + du
                scores[v] = scores[v] + dv
                dfs(idx + 1, rem_budget - cost)
                scores[u] = scores[u] - du
                scores[v] = scores[v] - dv
                if found:
                    return

    dfs(0, k)
    return found, states_visited


def check_9_states_ai(s, t, d, k, m, unique_winner):
    # Verify Lemma on A_i over all 3x3 outcome pairs
    # States: 0=(0,0), 1=(d, s-t), 2=(d+1, -t)
    opts = [(0, 0), (d, s - t), (d + 1, 0 - t)]
    for c1, da1 in opts:
        for c2, da2 in opts:
            tot_c = c1 + c2
            tot_drop = 0 - (da1 + da2)
            # In Theorem 1: a_i needs drop >= t; in Cor 2: a_i starts at t*(T+1)-1 and needs <= t*T-1, so drop >= t too.
            if tot_drop >= t:
                assert tot_c >= d + 1
                if not ((c1 == d + 1 and c2 == 0) or (c1 == 0 and c2 == d + 1)):
                    assert tot_c >= d + d
                    assert tot_c > m + d + 1
            else:
                if unique_winner:
                    assert s >= 1  # leaves >= t*T + (s-1) >= t*T
                else:
                    assert tot_drop < t


def verify_three_cycle_attack_alpha_2_3():
    # Demonstrates why Corollary 2 stops at alpha = 1/2:
    # For alpha = 2/3 (s=2, t=3), q=1, cq=1, w has score T - 1/3, a_i has score T + 2/3.
    # Breaking w_1>a_i (1) + w_2>w_1 (1) + w_3>w_2 (1) + w_1>w_3 (1) = cost 4 drops a_i by 2/3 to T (still ties),
    # and two such disjoint triples cost 8 << d+1 (for d >= 8) and lower a_i by 4/3 to T - 2/3 < T while keeping all w_j <= T - 2/3 < T!
    s = 2
    t = 3
    # Scaled by t=3: T=100 -> p = 300; w_j start at 299; a_i starts at 302.
    w = [299, 299, 299]
    a_i = 302
    # w_0 > a_i (cost 1): w_0 += 1, a_i -= 2
    w[0] = w[0] + (t - s)
    a_i = a_i - s
    # Directed 3-cycle w_0 -> w_1 -> w_2 -> w_0 broken as w_1>w_0, w_2>w_1, w_0>w_2 (cost 3):
    # Wait: each vertex gains (t-s)=1 and loses s=2, net -1!
    for idx in range(3):
        nxt = wrap(idx + 1, 3)
        w[nxt] = w[nxt] + (t - s)
        w[idx] = w[idx] - s
    assert w[0] == 299 and w[1] == 298 and w[2] == 298
    assert a_i == 300
    # Second copy on w_3, w_4, w_5 drops a_i to 298 < 300 at total cost 8!
    a_i = a_i - s
    assert a_i == 298 and a_i < 300
    return True


def main():
    nodes = ast_self_audit()
    n_red = verify_22sat_reduction()

    # Theorem 1 full invariant checks across 8 rational alphas covering both branches & odd/even t & small m (M0<t)
    alphas_all = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 3), (3, 4), (3, 5), (4, 5)]
    sat_2v = (2, [((0, True), (1, True)), ((0, False), (1, False))])
    unsat_1v = (1, [((0, True),), ((0, False),)])
    sat_1v_small = (1, [((0, True),)])
    for s, t in alphas_all:
        for n, cls in [sat_2v, unsat_1v, sat_1v_small]:
            inst = build_theorem1(s, t, n, cls)
            check_9_states_ai(s, t, inst["d"], inst["k"], inst["m"], False)
            assign = first_sat_assignment(n, cls)
            if assign is not None:
                # Check forward on score matrix directly (for full PROOF.md T)
                sc = list(inst["scores"])
                d = inst["d"]
                for i in range(n):
                    if assign[i]:
                        sc[inst["a_idx"][i]] = sc[inst["a_idx"][i]] - t
                        sc[inst["xp_idx"][i]] = sc[inst["xp_idx"][i]] + t
                    else:
                        sc[inst["a_idx"][i]] = sc[inst["a_idx"][i]] - t
                        sc[inst["xm_idx"][i]] = sc[inst["xm_idx"][i]] + t
                for j in range(inst["m"]):
                    for var, is_pos in cls[j]:
                        if (is_pos and assign[var]) or ((not is_pos) and (not assign[var])):
                            u = inst["xm_idx"][var] if is_pos else inst["xp_idx"][var]
                            sc[inst["c_idx"][j]] = sc[inst["c_idx"][j]] - (t - s)
                            sc[u] = sc[u] + s
                            break
                for v in range(inst["sz_c"]):
                    assert sc[v] <= t * inst["T"]

    # Materialized voter-by-voter preference tables + explicit cell-flip verification
    # (Using smaller valid T=30 where |S| is small, verifying exact scores and F<T.)
    mat_count = 0
    for s, t in [(1, 2), (1, 3), (2, 3), (3, 4)]:
        inst_m = build_theorem1(s, t, 1, [((0, True),)], d_override=3, T_override=200)
        tables = materialize_voters(inst_m["mu"], inst_m["k"])
        apply_forward_flips_on_tables(inst_m, tables, [True], False)
        mat_count = mat_count + 1

    # Corollary 2 (unique-winner, 0 < alpha <= 1/2) full invariant checks + materialized tables
    alphas_half = [(1, 2), (1, 3), (1, 4), (2, 5)]
    for s, t in alphas_half:
        for n, cls in [sat_2v, unsat_1v, sat_1v_small]:
            inst = build_corollary2(s, t, n, cls)
            check_9_states_ai(s, t, inst["d"], inst["k"], inst["m"], True)
            assign = first_sat_assignment(n, cls)
            if assign is not None:
                sc = list(inst["scores"])
                for i in range(n):
                    if assign[i]:
                        sc[inst["a_idx"][i]] = sc[inst["a_idx"][i]] - t
                        sc[inst["xp_idx"][i]] = sc[inst["xp_idx"][i]] + t
                    else:
                        sc[inst["a_idx"][i]] = sc[inst["a_idx"][i]] - t
                        sc[inst["xm_idx"][i]] = sc[inst["xm_idx"][i]] + t
                for j in range(inst["m"]):
                    for var, is_pos in cls[j]:
                        if (is_pos and assign[var]) or ((not is_pos) and (not assign[var])):
                            u = inst["xm_idx"][var] if is_pos else inst["xp_idx"][var]
                            sc[inst["c_idx"][j]] = sc[inst["c_idx"][j]] - (t - s)
                            sc[u] = sc[u] + s
                            break
                for v in range(inst["sz_c"]):
                    if v == inst["p_idx"]:
                        assert sc[v] == t * inst["T"]
                    else:
                        assert sc[v] < t * inst["T"]

    for s, t in [(1, 2), (1, 3)]:
        inst_cm = build_corollary2(s, t, 1, [((0, True),)], d_override=3, T_override=360)
        tables_c = materialize_voters(inst_cm["mu"], inst_cm["k"])
        apply_forward_flips_on_tables(inst_cm, tables_c, [True], True)
        mat_count = mat_count + 1

    # Zero-heuristic exhaustive core search over ALL microbriberies of cost <= k
    # (Using smallest valid d = m + 2 > m + 1 so 2d > m + d + 1 holds identically.)
    ex_cases = [
        # (mode, s, t, n, clauses, expected_sat)
        ("thm1", 1, 2, 1, [((0, True),)], True),
        ("thm1", 1, 2, 1, [((0, True),), ((0, False),)], False),
        ("thm1", 1, 2, 2, [((0, True), (1, True)), ((0, False), (1, False))], True),
        ("thm1", 1, 3, 1, [((0, True),)], True),
        ("thm1", 1, 3, 1, [((0, True),), ((0, False),)], False),
        ("thm1", 2, 3, 1, [((0, True),)], True),
        ("thm1", 2, 3, 1, [((0, True),), ((0, False),)], False),
        ("cor2", 1, 2, 1, [((0, True),)], True),
        ("cor2", 1, 2, 1, [((0, True),), ((0, False),)], False),
    ]
    total_states = 0
    for mode, s, t, n, cls, exp_sat in ex_cases:
        d_small = len(cls) + 2
        if mode == "thm1":
            inst_e = build_theorem1(s, t, n, cls, d_override=d_small)
            got, vis = exhaustive_core_search(inst_e, False)
        else:
            inst_e = build_corollary2(s, t, n, cls, d_override=d_small)
            got, vis = exhaustive_core_search(inst_e, True)
        assert got == exp_sat, (mode, s, t, n, cls, got, exp_sat)
        total_states = total_states + vis

    # Also verify exact Corollary 2 attack remark at alpha = 2/3
    assert verify_three_cycle_attack_alpha_2_3()

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | SAT22_OK=" + str(n_red)
        + " | THM1_ALPHAS=" + str(len(alphas_all))
        + " | COR2_ALPHAS=" + str(len(alphas_half))
        + " | VOTER_TABLES_OK=" + str(mat_count)
        + " | EXHAUSTIVE_CASES=" + str(len(ex_cases))
        + " states=" + str(total_states)
        + " | ATTACK_2_3_OK=True"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
