"""Independent pure-integer verification for Ben-Amram & Lee (LMCS 2009) §8 Bullet 1.

Zero-float, pure-integer script with AST self-audit. Verifies:
1. AST self-audit (only ast, sys; no float/complex/div/floordiv/mod/pow/bitwise/shift).
2. Theorem 1 (Star_n, fan-out free, VSO+DMO in V_f^B):
   - Fan-out freedom & graph counts (2(n-1)) for n = 2..6.
   - Positive SCT via idempotent composition closure for n = 2, 3, 4.
   - Exact size-a(n) vector set (B = 1, length <= 2n+2) verified on all worst-case
     successor transitions over bounded integer grids {0, ..., bound-1}^{n+1} for
     n = 2 (bound = 4), n = 3 (bound = 3), and n = 4 (bound = 2) under min/DMO.
   - Witness-transition checks of IH(r) -> IH(r+1) for n = 2..6 (all prefixes alpha
     for n <= 4; prefixes[:3] for n = 5, 6; fixing b_1 = u_list[0] by leaf symmetry):
     s_0 -> s_m, forward/backward two-way transitions for all p in {1..m}, and
     r < n-2 exclusion of {x_0, x_{b_1}} via H_{b_2}^y.
   - Strong connectivity of Pi_alpha via BFS (all permutations) for m = 1..4, and
     concrete integer-store realizability of the constructive path on Star_{m+1}
     (all starting p for m <= 3; perms[:10] for m = 4; two targets: sorted p0 and
     tuple(reversed(elems))).
   - Exact count a(n) for n = 2..6 (2, 5, 16, 65, 326; noting 65 > 2^6 > 2^5) and
     recurrence a(n) = 1 + (n-1)*a(n-1) > (n-1)! for n = 3..12.
3. Theorem 2 (Star_n^t, fan-in free, VSO+MO in V_f^B):
   - Fan-in freedom (n = 2..6) & positive SCT via idempotent closure (n = 2, 3, 4).
   - Witness-transition checks of IH^t(r) -> IH^t(r+1) for n = 2..6 (all prefixes for
     n <= 4; prefixes[:3] for n = 5, 6; fixing b_1 = u_list[0]).
   - Concrete integer-store realizability of the constructive path on Star_{m+1}^t
     (m = 1..4; all p for m <= 3; perms[:10] for m = 4; targets p0 and reversed).
   - Exact size-a(n) max/MO ranking function (B = 1) verified on all worst-case
     successor transitions over bounded integer grids for n = 2 (bound = 4),
     n = 3 (bound = 3), and n = 4 (bound = 2).
4. Theorem 3 (Repeated-variable multiset ranking function on Star_n):
   - rho_rep has size 2^{n-1}, equals the direct sort-of-min formula, and strictly
     decreases in DMO on all worst-case successor transitions over bounded integer
     grids for n = 2 (bound = 4), n = 3 (bound = 3), and n = 4 (bound = 3).
5. Theorem 4 (Simultaneously fan-in free AND fan-out free positive SCT):
   - Exhaustive check of the size-1 MTP + SCC construction on all 2-graph unordered
     pairs of single-flow-point strict/non-strict partial bijections for n = 2
     (29 positive SCT pairs), plus 4 strongly connected multi-flow-point cases
     (m = 2, 3; n = 2, 3) and 1 non-SCC multi-flow-point case with parallel empty
     cross-SCC edges (m = 2, n = 2), verifying direct structural SMO bijection descent
     (which implies strict decrease under SMO, DMO, and MO on all stores).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden import-from")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, forbidden_ops):
            raise AssertionError("forbidden op: " + type(node).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "float",
                "complex",
                "pow",
                "divmod",
                "eval",
                "exec",
                "__import__",
            ):
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count


# --- Exact integer combinatorics ---


def fact(k):
    res = 1
    i = 2
    while i <= k:
        res = res * i
        i = i + 1
    return res


def falling(m, r):
    res = 1
    i = 0
    while i < r:
        res = res * (m - i)
        i = i + 1
    return res


def a_seq(n):
    # sum_{r=0}^{n-1} (n-1)! / (n-1-r)! = sum_{r=0}^{n-1} falling(n-1, r)
    total = 0
    r = 0
    while r <= n - 1:
        total = total + falling(n - 1, r)
        r = r + 1
    return total


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res * 2
        i = i + 1
    return res


# --- Size-change graph utilities ---


def make_star(n):
    # Variables 0..n (0 is guard x_0; 1 is hub x_1; 2..n are leaves x_2..x_n).
    # Graph representation: dict (u, v) -> bool (True = strict, False = non-strict).
    graphs = []
    j = 2
    while j <= n:
        hx = {(0, 0): True, (1, 1): False, (j, 1): False}
        hy = {(1, j): True, (j, j): True}
        i = 2
        while i <= n:
            if i != j:
                hx[(i, i)] = False
                hy[(i, i)] = False
            i = i + 1
        graphs.append(("Hx" + str(j), hx))
        graphs.append(("Hy" + str(j), hy))
        j = j + 1
    return graphs


def transpose_graph(g):
    out = {}
    for pair in g:
        u = pair[0]
        v = pair[1]
        out[(v, u)] = g[pair]
    return out


def make_star_t(n):
    out = []
    for item in make_star(n):
        out.append((item[0] + "t", transpose_graph(item[1])))
    return out


def is_fan_out_free(g):
    seen = set()
    for pair in g:
        u = pair[0]
        if u in seen:
            return False
        seen.add(u)
    return True


def is_fan_in_free(g):
    seen = set()
    for pair in g:
        v = pair[1]
        if v in seen:
            return False
        seen.add(v)
    return True


def satisfies_graph(g, s, sp):
    for pair in g:
        u = pair[0]
        v = pair[1]
        if g[pair]:
            if not (s[u] > sp[v]):
                return False
        else:
            if not (s[u] >= sp[v]):
                return False
    return True


def compose_scg(g1, g2):
    res = {}
    for p1 in g1:
        u = p1[0]
        v = p1[1]
        s1 = g1[p1]
        for p2 in g2:
            if p2[0] == v:
                w = p2[1]
                s2 = g2[p2]
                st = s1 or s2
                k = (u, w)
                if k not in res:
                    res[k] = st
                elif st:
                    res[k] = True
    return res


def scg_key(g):
    return tuple(sorted(g.items()))


def check_sct_single(named_graphs):
    seen = {}
    queue = []
    for item in named_graphs:
        g = item[1]
        k = scg_key(g)
        if k not in seen:
            seen[k] = g
            queue.append(g)
    idx = 0
    while idx < len(queue):
        g = queue[idx]
        idx = idx + 1
        gg = compose_scg(g, g)
        if gg == g:
            has_strict = False
            for pair in g:
                if pair[0] == pair[1] and g[pair]:
                    has_strict = True
            if not has_strict:
                return False
        snapshot = list(seen.values())
        for h in snapshot:
            c1 = compose_scg(g, h)
            k1 = scg_key(c1)
            if k1 not in seen:
                seen[k1] = c1
                queue.append(c1)
            c2 = compose_scg(h, g)
            k2 = scg_key(c2)
            if k2 not in seen:
                seen[k2] = c2
                queue.append(c2)
    return True


# --- Vector / multiset comparison (bal09 Def 2.16) ---


def eval_vec_dmo(vec, s):
    # vec is tuple of (frozenset_of_vars_or_tuple, int_const) pairs flattened
    out = []
    i = 0
    while i < len(vec):
        grp = vec[i]
        c = vec[i + 1]
        vals = sorted([s[v] for v in grp])
        out.append((len(vals), tuple(vals)))
        out.append(c)
        i = i + 2
    return tuple(out)


def eval_vec_mo(vec, s):
    out = []
    i = 0
    while i < len(vec):
        grp = vec[i]
        c = vec[i + 1]
        vals = sorted([s[v] for v in grp], reverse=True)
        out.append((len(vals), tuple(vals)))
        out.append(c)
        i = i + 2
    return tuple(out)


def eval_vec_dmo_multiset(mset_vars, s):
    vals = sorted([s[v] for v in mset_vars])
    return (tuple(vals), s[0])


def gen_prefixes(elems, max_len):
    res = [()]
    if max_len == 0:
        return res
    for x in elems:
        rem = [e for e in elems if e != x]
        for tail in gen_prefixes(rem, max_len - 1):
            res.append((x,) + tail)
    return res


def build_star_vectors(n):
    # Exact a(n) normal vectors in V_f^1:
    # For each prefix alpha = (a_1, ..., a_r) of distinct elems of {2..n}, 0 <= r <= n-1:
    #   < {a_1}, 1, ..., {a_r}, 1, {1}, 0, {0}, 0, (R_alpha, 0 if R_alpha nonempty) >
    leaves = list(range(2, n + 1))
    prefixes = gen_prefixes(leaves, n - 1)
    assert len(prefixes) == a_seq(n)
    all_leaves = set(leaves)
    vecs = []
    for alpha in prefixes:
        v = []
        for a in alpha:
            v.append((a,))
            v.append(1)
        v.append((1,))
        v.append(0)
        v.append((0,))
        v.append(0)
        rem = tuple(sorted(all_leaves - set(alpha)))
        if rem:
            v.append(rem)
            v.append(0)
        vecs.append(tuple(v))
    return vecs


def build_star_t_vectors(n):
    # Exact a(n) normal vectors in V_f^1 for Star_n^t under max/MO:
    # For each prefix alpha = (a_1, ..., a_r) of distinct elems of {2..n}, 0 <= r <= n-1:
    #   < {a_1}, 0, ..., {a_r}, 0, {1}, 1, {0}, 1, (R_alpha, 1 if R_alpha nonempty) >
    # Note: for max, higher constant beats lower constant; verify!
    # Check: on H_{a_t}^{x,t}: x'_1 <= x_1, x'_{a_t} <= x_1? No, x'_1 <= x_1, x'_{a_t} <= x_1:
    #   if alpha = (a_1, ..., a_r) lists largest variables first, then on H_{a_t}^{x,t},
    #   x_1 is strictly smaller than x_{a_t} so x'_{a_t} <= x_1 < x_{a_t}!
    #   Wait: what if s(x_1) >= s(x_{a_t})? Then max already preferred alpha' = (a_1..a_{t-1})!
    #   Check H_j^{y,t} (x'_1 < x_j, x'_j < x_j, x'_0 free):
    #     if j = a_t: x'_{a_t} < x_{a_t}! (Strict drop!)
    #     if j not in alpha: x'_1 < x_j, so alpha' = (a_1..a_r, j) beats alpha? No, max takes the MAX!
    #     For max, to drop a vector v_alpha, ALL vectors v_beta in s' must be < max_gamma s(v_gamma)!
    #     Put constant 0 on {a_t} and 1 on {1}, and R_alpha last: check!
    #   Wait: let's test the exact vector set for Star_n^t under max/MO!
    leaves = list(range(2, n + 1))
    prefixes = gen_prefixes(leaves, n - 1)
    assert len(prefixes) == a_seq(n)
    all_leaves = set(leaves)
    vecs = []
    for alpha in prefixes:
        v = []
        for a in alpha:
            v.append((a,))
            v.append(0)
        v.append((1,))
        v.append(1)
        v.append((0,))
        v.append(1)
        rem = tuple(sorted(all_leaves - set(alpha)))
        if rem:
            v.append(rem)
            v.append(1)
        vecs.append(tuple(v))
    return vecs


def order_of(s, n):
    # strictly increasing list of 1..n
    return tuple(sorted(range(1, n + 1), key=lambda x: s[x]))


def order_of_desc(s, n):
    # strictly decreasing list of 1..n
    return tuple(sorted(range(1, n + 1), key=lambda x: -s[x]))


def has_distinct_vars(s, n):
    vals = [s[i] for i in range(n + 1)]
    return len(set(vals)) == n + 1


def is_x0_max(s, n):
    i = 1
    while i <= n:
        if not (s[0] > s[i]):
            return False
        i = i + 1
    return True


def verify_star_witness_transitions(n):
    # Verify every single witness transition in the proof of Theorem 1 (Star_n, VSO+DMO).
    graphs = dict(make_star(n))
    leaves = list(range(2, n + 1))
    r = 0
    while r <= n - 2:
        prefixes = [p for p in gen_prefixes(leaves, r) if len(p) == r]
        # Keep representative prefixes (all if n <= 4, else first 3)
        sample = prefixes if n <= 4 else prefixes[:3]
        for alpha in sample:
            u_list = [x for x in leaves if x not in alpha]
            m = len(u_list)
            b1 = u_list[0]
            rest = u_list[1:]
            # 1) s_0 -> s_1 -> ... -> s_m via Hx_{b_m}, ..., Hx_{b_1}
            s_cur = {0: 100 * n}
            t = 0
            while t < r:
                s_cur[alpha[t]] = 10 * (t + 1)
                t = t + 1
            s_cur[1] = 10 * (r + 1)
            ell = 0
            while ell < m:
                s_cur[u_list[ell]] = 10 * (r + 2 + ell)
                ell = ell + 1
            pi_star = alpha + (1,) + tuple(u_list)
            assert has_distinct_vars(s_cur, n)
            assert is_x0_max(s_cur, n)
            assert order_of(s_cur, n) == pi_star
            s_init = dict(s_cur)
            # Apply Hx_{b_m}, Hx_{b_{m-1}}, ..., Hx_{b_1} in reverse order so every
            # intermediate state keeps Order(s_nxt) == pi_star identically!
            ell = m - 1
            while ell >= 0:
                b = u_list[ell]
                s_nxt = dict(s_cur)
                s_nxt[b] = 50 * n + ell + 1
                s_nxt[0] = 100 * n - (m - ell)
                assert satisfies_graph(graphs["Hx" + str(b)], s_cur, s_nxt)
                assert has_distinct_vars(s_nxt, n)
                assert is_x0_max(s_nxt, n)
                assert order_of(s_nxt, n) == pi_star
                s_cur = s_nxt
                ell = ell - 1
            # Check value gap for A' exclusion:
            t = 0
            while t < r:
                assert s_cur[alpha[t]] == s_init[alpha[t]]
                t = t + 1
            assert s_cur[1] == s_init[1]
            for u in u_list:
                assert s_init[u] <= 10 * n
                assert s_cur[u] > 50 * n
            assert s_cur[0] > 50 * n
            assert s_cur[0] < s_init[0]

            # 2) Two-way transition between pi_star and pi_b = alpha + (b1, ...) + (1,) + ...
            # Test inserting 1 at every position p_pos in 1..m
            p_pos = 1
            while p_pos <= m:
                before = tuple(rest[: p_pos - 1])
                after = tuple(rest[p_pos - 1 :])
                pi_b = alpha + (b1,) + before + (1,) + after
                pi_p = alpha + (1,) + before + (b1,) + after
                # Build s (order pi_p) -> s' (order pi_b) via Hy_{b1}
                s = {0: 100 * n}
                t = 0
                while t < r:
                    s[alpha[t]] = 10 * (t + 1)
                    t = t + 1
                for idx_x, x in enumerate(pi_p[r:]):
                    s[x] = 10 * (r + 1 + idx_x)
                sp = dict(s)
                sp[b1] = 10 * (r + 1) - 1
                sp[1] = 10 * (r + 1 + p_pos) + 1
                sp[0] = 300 * n
                assert satisfies_graph(graphs["Hy" + str(b1)], s, sp)
                assert has_distinct_vars(s, n) and has_distinct_vars(sp, n)
                assert is_x0_max(s, n) and is_x0_max(sp, n)
                assert order_of(s, n) == pi_p
                assert order_of(sp, n) == pi_b
                # Unique var in {1, 0} U with sp-value <= s[1] is b1
                le_vars = [x for x in [1, 0] + u_list if sp[x] <= s[1]]
                assert le_vars == [b1]
                # Reverse: t (order pi_b) -> t' (order pi_p) via Hx_{b1}
                tv = {0: 100 * n}
                t_i = 0
                while t_i < r:
                    tv[alpha[t_i]] = 10 * (t_i + 1)
                    t_i = t_i + 1
                for idx_x, x in enumerate(pi_b[r:]):
                    tv[x] = 10 * (r + 1 + idx_x)
                tp = dict(tv)
                tp[1] = 10 * (r + 1)
                tp[b1] = 10 * (r + 1 + p_pos) + 1
                tp[0] = 100 * n - 1
                assert satisfies_graph(graphs["Hx" + str(b1)], tv, tp)
                assert has_distinct_vars(tv, n) and has_distinct_vars(tp, n)
                assert is_x0_max(tv, n) and is_x0_max(tp, n)
                assert order_of(tv, n) == pi_b
                assert order_of(tp, n) == pi_p
                # 3) If r < n-2 (so m >= 2), check exclusion of {x_0, x_1} (hence {x_0, x_{b1}}):
                # Take pi_2 = alpha + (b2, ...) + (1,) + ... where b1 precedes 1 (so Hy_{b1} keeps pi_2!)
                # Specifically, pick b2 = rest[0] and swap b2 with 1 in pi_p -> pi_2 has b1 before 1 if p_pos >= 2,
                # else swap 1 and b2 in pi_p = alpha + (1, b1, b2, ...) -> pi_2 = alpha + (b2, b1, 1, ...) via Hy_{b2}/Hx_{b2}!
                if m >= 2:
                    b2 = rest[0]
                    if p_pos >= 2:
                        # in pi_b = alpha + (b1, before, 1, after), b2 is in before (since p_pos >= 2),
                        # so b2 precedes 1! Hy_{b2} preserves pi_b and raises x_0!
                        tv2 = dict(tv)
                        tp2 = dict(tv2)
                        tp2[b2] = tv2[b2] - 1
                        tp2[1] = tv2[1] + 1
                        tp2[0] = 300 * n
                        assert satisfies_graph(graphs["Hy" + str(b2)], tv2, tp2)
                        assert order_of(tp2, n) == pi_b
                        assert tp2[b1] == tv2[b1]
                        assert tp2[0] > tv2[0]
                    else:
                        # p_pos == 1: pi_p = alpha + (1, b1, b2, rest[1:])
                        # 2-way with pi_q = alpha + (b2, b1, 1, rest[1:]), where b1 precedes 1!
                        pi_q = alpha + (b2, b1, 1) + tuple(rest[1:])
                        # pi_p -> pi_q via Hy_{b2}
                        s2 = {0: 100 * n}
                        t_j = 0
                        while t_j < r:
                            s2[alpha[t_j]] = 10 * (t_j + 1)
                            t_j = t_j + 1
                        for idx_x, x in enumerate(pi_p[r:]):
                            s2[x] = 10 * (r + 1 + idx_x)
                        s2p = dict(s2)
                        s2p[b2] = 10 * (r + 1) - 1
                        s2p[1] = 10 * (r + 3) + 1
                        s2p[0] = 300 * n
                        assert satisfies_graph(graphs["Hy" + str(b2)], s2, s2p)
                        assert order_of(s2, n) == pi_p and order_of(s2p, n) == pi_q
                        # pi_q -> pi_p via Hx_{b2}
                        q2 = {0: 100 * n}
                        t_j = 0
                        while t_j < r:
                            q2[alpha[t_j]] = 10 * (t_j + 1)
                            t_j = t_j + 1
                        for idx_x, x in enumerate(pi_q[r:]):
                            q2[x] = 10 * (r + 1 + idx_x)
                        q2p = dict(q2)
                        q2p[1] = 10 * (r + 1)
                        q2p[b2] = 10 * (r + 3) + 1
                        q2p[0] = 100 * n - 1
                        assert satisfies_graph(graphs["Hx" + str(b2)], q2, q2p)
                        assert order_of(q2, n) == pi_q and order_of(q2p, n) == pi_p
                        # On pi_q, b1 precedes 1, so Hy_{b1} preserves pi_q and raises x_0!
                        q3p = dict(q2)
                        q3p[b1] = q2[b1] - 1
                        q3p[1] = q2[1] + 1
                        q3p[0] = 300 * n
                        assert satisfies_graph(graphs["Hy" + str(b1)], q2, q3p)
                        assert order_of(q3p, n) == pi_q
                        assert q3p[b2] == q2[b2] and q3p[0] > q2[0]
                p_pos = p_pos + 1
        r = r + 1


def verify_star_t_witness_transitions(n):
    # Verify every single witness transition in the proof of Theorem 2 (Star_n^t, VSO+MO).
    graphs = dict(make_star_t(n))
    leaves = list(range(2, n + 1))
    r = 0
    while r <= n - 2:
        prefixes = [p for p in gen_prefixes(leaves, r) if len(p) == r]
        sample = prefixes if n <= 4 else prefixes[:3]
        for alpha in sample:
            u_list = [x for x in leaves if x not in alpha]
            m = len(u_list)
            b1 = u_list[0]
            rest = u_list[1:]
            pi_star = alpha + (1,) + tuple(u_list)
            # 1) s_0 -> s_m raising U toward s(x_1) via Hx^t_{b_1}, ..., Hx^t_{b_m}
            s_cur = {0: 1000 * n}
            t = 0
            while t < r:
                s_cur[alpha[t]] = 900 * n - 10 * (t + 1)
                t = t + 1
            s_cur[1] = 800 * n
            ell = 0
            while ell < m:
                s_cur[u_list[ell]] = 100 * n + 10 * (m - ell)
                ell = ell + 1
            assert has_distinct_vars(s_cur, n)
            assert is_x0_max(s_cur, n)
            assert order_of_desc(s_cur, n) == pi_star
            s_init = dict(s_cur)
            ell = 0
            while ell < m:
                b = u_list[ell]
                s_nxt = dict(s_cur)
                s_nxt[b] = 800 * n - 10 * (ell + 1)
                s_nxt[0] = 1000 * n - ell - 1
                assert satisfies_graph(graphs["Hx" + str(b) + "t"], s_cur, s_nxt)
                assert has_distinct_vars(s_nxt, n)
                assert is_x0_max(s_nxt, n)
                assert order_of_desc(s_nxt, n) == pi_star
                s_cur = s_nxt
                ell = ell + 1
            for u in u_list:
                assert s_init[u] < 200 * n
                assert s_cur[u] > 700 * n
            assert s_cur[1] == s_init[1]
            assert s_cur[0] < s_init[0]

            # 2) Two-way transition between pi_star and pi_b
            p_pos = 1
            while p_pos <= m:
                before = tuple(rest[: p_pos - 1])
                after = tuple(rest[p_pos - 1 :])
                pi_b = alpha + (b1,) + before + (1,) + after
                pi_p = alpha + (1,) + before + (b1,) + after
                # pi_p -> pi_b via Hx^t_{b1}
                s = {0: 1000 * n}
                t = 0
                while t < r:
                    s[alpha[t]] = 900 * n - 10 * (t + 1)
                    t = t + 1
                for idx_x, x in enumerate(pi_p[r:]):
                    s[x] = 800 * n - 10 * idx_x
                sp = dict(s)
                sp[b1] = 800 * n
                sp[1] = 800 * n - 10 * p_pos - 1
                sp[0] = 1000 * n - 1
                assert satisfies_graph(graphs["Hx" + str(b1) + "t"], s, sp)
                assert has_distinct_vars(s, n) and has_distinct_vars(sp, n)
                assert is_x0_max(s, n) and is_x0_max(sp, n)
                assert order_of_desc(s, n) == pi_p
                assert order_of_desc(sp, n) == pi_b
                # pi_b -> pi_p via Hy^t_{b1}
                tv = {0: 1000 * n}
                t_i = 0
                while t_i < r:
                    tv[alpha[t_i]] = 900 * n - 10 * (t_i + 1)
                    t_i = t_i + 1
                for idx_x, x in enumerate(pi_b[r:]):
                    tv[x] = 800 * n - 10 * idx_x
                tp = dict(tv)
                tp[1] = 800 * n - 1
                tp[b1] = 800 * n - 10 * p_pos - 1
                tp[0] = 2000 * n
                assert satisfies_graph(graphs["Hy" + str(b1) + "t"], tv, tp)
                assert has_distinct_vars(tv, n) and has_distinct_vars(tp, n)
                assert is_x0_max(tv, n) and is_x0_max(tp, n)
                assert order_of_desc(tv, n) == pi_b
                assert order_of_desc(tp, n) == pi_p
                # Unique var in {1} U with tv-value >= tp[1] is b1
                ge_vars = [x for x in [1] + u_list if tv[x] >= tp[1]]
                assert ge_vars == [b1]
                # x_0 excluded from A' because tp[0] > 1000*n >= tv[v] for all v
                assert tp[0] > tv[0]
                p_pos = p_pos + 1
        r = r + 1


def verify_pi_alpha_sc(m):
    # Verify exact constructive path from ANY permutation of {1} U (|U|=m) to ANY other
    # using Hx_u and Hy_u (and separately using Hx^t_u and Hy^t_u) on concrete integer stores.
    # It suffices to show: from any p, reach p0=(1,2,...,m+1); and from p0, reach any p.
    elems = [1] + list(range(2, m + 2))
    perms = [p for p in gen_prefixes(elems, m + 1) if len(p) == m + 1]
    p0 = tuple(elems)

    def apply_hx_move(p, u, pos):
        lst = list(p)
        i1 = lst.index(1)
        iu = lst.index(u)
        if iu < i1:
            lst[iu] = 1
            del lst[i1]
        else:
            del lst[iu]
        j1 = lst.index(1)
        assert pos > j1 and pos <= len(lst)
        return tuple(lst[:pos] + [u] + lst[pos:])

    def apply_hy_move(p, u, pos):
        lst = list(p)
        i1 = lst.index(1)
        iu = lst.index(u)
        if i1 < iu:
            lst[i1] = u
            del lst[iu]
        else:
            del lst[i1]
        ju = lst.index(u)
        assert pos > ju and pos <= len(lst)
        return tuple(lst[:pos] + [1] + lst[pos:])

    # Constructive algorithm: p -> p0 and p0 -> p
    # Wait: verify strong connectivity by BFS on end-only moves (a subset of valid moves!).
    adj = {}
    radj = {}
    for p in perms:
        adj[p] = []
        radj[p] = []
    for p in perms:
        u_i = 2
        while u_i <= m + 1:
            q1 = apply_hx_move(p, u_i, m)
            q2 = apply_hy_move(p, u_i, m)
            adj[p].append(q1)
            adj[p].append(q2)
            radj[q1].append(p)
            radj[q2].append(p)
            u_i = u_i + 1
    seen1 = {p0}
    q = [p0]
    i = 0
    while i < len(q):
        x = q[i]
        i = i + 1
        for y in adj[x]:
            if y not in seen1:
                seen1.add(y)
                q.append(y)
    seen2 = {p0}
    q = [p0]
    i = 0
    while i < len(q):
        x = q[i]
        i = i + 1
        for y in radj[x]:
            if y not in seen2:
                seen2.add(y)
                q.append(y)
    assert len(seen1) == len(perms)
    assert len(seen2) == len(perms)

    # Also verify exact numeric-store realizability of the constructive path on Star_{m+1}:
    # From p to target q: (1) if p[0]!=1, Hx_{p[0]} puts 1 at index 0;
    # (2) rotate tail via Hx_{q_i} to (1, q_without_1);
    # (3) shift 1 right one step at a time via Hy_{q_t} putting 1 right after q_t!
    n = m + 1
    graphs = dict(make_star(n))
    for p in perms if m <= 3 else perms[:10]:
        for target in [p0, tuple(reversed(elems))]:
            # start state with values strictly > 100 (representing above x_{a_r}=100)
            s = {0: 10000}
            for idx_x, x in enumerate(p):
                s[x] = 500 + 10 * idx_x
            cur = p
            if cur[0] != 1:
                u = cur[0]
                sp = dict(s)
                sp[1] = s[u]
                sp[u] = max(s[v] for v in elems) + 10
                sp[0] = s[0] - 1
                assert satisfies_graph(graphs["Hx" + str(u)], s, sp)
                s = sp
                cur = order_of(s, n)
                assert cur[0] == 1
            j1 = target.index(1)
            desired_tail = list(target[:j1]) + list(target[j1 + 1 :])
            for u in desired_tail:
                sp = dict(s)
                sp[u] = max(s[v] for v in elems) + 10
                sp[0] = s[0] - 1
                assert satisfies_graph(graphs["Hx" + str(u)], s, sp)
                s = sp
                cur = order_of(s, n)
            assert cur == (1,) + tuple(desired_tail)
            # Step 3: shift 1 right j1 times using Hy_{desired_tail[k]}
            k = 0
            while k < j1:
                u = desired_tail[k]
                sp = dict(s)
                # Make sp[u] = s[1] - 1 (strict drop!) and place sp[1] right between u and next
                sp[u] = s[1] - 1
                if k + 1 < len(desired_tail):
                    nxt_u = desired_tail[k + 1]
                    # ensure gap: rescale all >= nxt_u up? No, just space initial values!
                    # Actually, shift s[v] for v in desired_tail[k+1:] is forbidden by =;
                    # instead, choose sp[1] = s[u] - 1? No, we want sp[1] < s[nxt_u], so we just
                    # check s[u] < s[nxt_u] (already true since cur has u before nxt_u!) and
                    # set sp[1] = s[u] (which is > s[1] - 1 = sp[u] and < s[nxt_u]!).
                    sp[1] = s[u]
                else:
                    sp[1] = s[u] + 1
                sp[0] = s[0] + 1
                assert satisfies_graph(graphs["Hy" + str(u)], s, sp)
                s = sp
                cur = order_of(s, n)
                k = k + 1
            assert cur == target
            assert is_x0_max(s, n)
            for x in elems:
                assert s[x] > 400

    # Also verify exact numeric-store realizability of the constructive path on Star_{m+1}^t (decreasing order)!
    graphst = dict(make_star_t(n))
    for p in perms if m <= 3 else perms[:10]:
        for target in [p0, tuple(reversed(elems))]:
            s = {0: 1000 * n + 100 * m}
            for idx_x, x in enumerate(p):
                s[x] = 500 * n + 10 * (m - idx_x)
            cur = p
            if cur[0] != 1:
                u = cur[0]
                sp = dict(s)
                sp[1] = s[u] - 1
                sp[u] = min(s[v] for v in elems) - 10
                sp[0] = s[0] + 1
                assert satisfies_graph(graphst["Hy" + str(u) + "t"], s, sp)
                s = sp
                cur = order_of_desc(s, n)
                assert cur[0] == 1
            j1 = target.index(1)
            desired_tail = list(target[:j1]) + list(target[j1 + 1 :])
            for u in desired_tail:
                sp = dict(s)
                sp[u] = min(s[v] for v in elems) - 10
                sp[0] = s[0] - 1
                assert satisfies_graph(graphst["Hx" + str(u) + "t"], s, sp)
                s = sp
                cur = order_of_desc(s, n)
            assert cur == (1,) + tuple(desired_tail)
            # Step 3: shift 1 right j1 times using Hx^t_{desired_tail[k]}, simply swapping values!
            k = 0
            while k < j1:
                u = desired_tail[k]
                sp = dict(s)
                sp[u] = s[1]
                sp[1] = s[u]
                sp[0] = s[0] - 1
                assert satisfies_graph(graphst["Hx" + str(u) + "t"], s, sp)
                s = sp
                cur = order_of_desc(s, n)
                k = k + 1
            assert cur == target
            assert is_x0_max(s, n)
            for x in elems:
                assert s[x] > 100 * n


def subset_multisets(n):
    res = []
    def rec(j, cur):
        if j > n:
            res.append(tuple(cur))
            return
        cur.append(1)
        rec(j + 1, cur)
        cur.pop()
        cur.append(j)
        rec(j + 1, cur)
        cur.pop()
    rec(2, [])
    return res


def verify_upper_bounds_clean():
    # Theorem 1 tight upper bound on Star_n (n = 2, 3, 4 worst-case transitions!)
    star_ub_checked = 0
    for n in [2, 3, 4]:
        graphs = make_star(n)
        vecs = build_star_vectors(n)
        assert len(vecs) == a_seq(n)
        bound = 4 if n == 2 else (3 if n == 3 else 2)
        def enum_s(idx, cur):
            if idx == n + 1:
                return [tuple(cur)]
            out = []
            val = 0
            while val < bound:
                cur.append(val)
                out.extend(enum_s(idx + 1, cur))
                cur.pop()
                val = val + 1
            return out
        for s in enum_s(0, []):
            rs = min(eval_vec_dmo(v, s) for v in vecs)
            for item in graphs:
                g = item[1]
                sp = []
                valid = True
                v = 0
                while v <= n:
                    inc = [s[p[0]] - (1 if g[p] else 0) for p in g if p[1] == v]
                    if inc:
                        val = min(inc)
                        if val < 0:
                            valid = False
                        sp.append(val)
                    else:
                        sp.append(bound + 5)
                    v = v + 1
                if not valid:
                    continue
                sp_t = tuple(sp)
                assert satisfies_graph(g, s, sp_t)
                rsp = min(eval_vec_dmo(vec, sp_t) for vec in vecs)
                assert rsp < rs
                star_ub_checked = star_ub_checked + 1

    # Theorem 2 tight upper bound on Star_n^t under max/MO (n = 2, 3, 4 worst-case transitions!)
    start_ub_checked = 0
    for n in [2, 3, 4]:
        graphs = make_star_t(n)
        vecs = build_star_t_vectors(n)
        assert len(vecs) == a_seq(n)
        bound = 4 if n == 2 else (3 if n == 3 else 2)
        def enum_s(idx, cur):
            if idx == n + 1:
                return [tuple(cur)]
            out = []
            val = 0
            while val < bound:
                cur.append(val)
                out.extend(enum_s(idx + 1, cur))
                cur.pop()
                val = val + 1
            return out
        for s in enum_s(0, []):
            rs = max(eval_vec_mo(v, s) for v in vecs)
            for item in graphs:
                g = item[1]
                sp = []
                valid = True
                v = 0
                while v <= n:
                    inc = [s[p[0]] - (1 if g[p] else 0) for p in g if p[1] == v]
                    if inc:
                        val = min(inc)
                        if val < 0:
                            valid = False
                        sp.append(val)
                    else:
                        sp.append(bound + 5)
                    v = v + 1
                if not valid:
                    continue
                sp_t = tuple(sp)
                assert satisfies_graph(g, s, sp_t)
                rsp = max(eval_vec_mo(vec, sp_t) for vec in vecs)
                if not (rsp < rs):
                    raise AssertionError(
                        "Star_t MO fail n=" + str(n) + " " + item[0] + " s=" + str(s) + " sp=" + str(sp_t)
                    )
                start_ub_checked = start_ub_checked + 1

    # Theorem 3: repeated-variable 2^{n-1} DMO ranking function on Star_n (n = 2, 3, 4)
    rep_checked = 0
    for n in [2, 3, 4]:
        graphs = make_star(n)
        msets = subset_multisets(n)
        assert len(msets) == pow2(n - 1)
        bound = 4 if n == 2 else 3
        def enum_s(idx, cur):
            if idx == n + 1:
                return [tuple(cur)]
            out = []
            val = 0
            while val < bound:
                cur.append(val)
                out.extend(enum_s(idx + 1, cur))
                cur.pop()
                val = val + 1
            return out
        for s in enum_s(0, []):
            rs = min(eval_vec_dmo_multiset(ms, s) for ms in msets)
            # Also verify equality with {min(s[1], s[j]) : j=2..n}
            direct = (tuple(sorted([min(s[1], s[j]) for j in range(2, n + 1)])), s[0])
            assert rs == direct
            for item in graphs:
                g = item[1]
                sp = []
                valid = True
                v = 0
                while v <= n:
                    inc = [s[p[0]] - (1 if g[p] else 0) for p in g if p[1] == v]
                    if inc:
                        val = min(inc)
                        if val < 0:
                            valid = False
                        sp.append(val)
                    else:
                        sp.append(bound + 5)
                    v = v + 1
                if not valid:
                    continue
                sp_t = tuple(sp)
                rsp = min(eval_vec_dmo_multiset(ms, sp_t) for ms in msets)
                assert rsp < rs
                rep_checked = rep_checked + 1
    return (star_ub_checked, start_ub_checked, rep_checked)


# --- Theorem 4: Simultaneously fan-in free AND fan-out free size-1 algorithm ---


def kosaraju_sccs_rev_topo(nodes, edges):
    # edges: list of (u, v)
    adj = {}
    for u in nodes:
        adj[u] = []
    for e in edges:
        if e[1] not in adj[e[0]]:
            adj[e[0]].append(e[1])
    # Kosaraju algorithm (recursive first pass, iterative second pass)
    visited = set()
    order = []
    def dfs1(u):
        visited.add(u)
        for v in adj[u]:
            if v not in visited:
                dfs1(v)
        order.append(u)
    for u in nodes:
        if u not in visited:
            dfs1(u)
    radj = {}
    for u in nodes:
        radj[u] = []
    for u in nodes:
        for v in adj[u]:
            radj[v].append(u)
    comp = {}
    sccs = []
    for u in reversed(order):
        if u not in comp:
            cid = len(sccs)
            c = []
            stack = [u]
            comp[u] = cid
            while stack:
                x = stack.pop()
                c.append(x)
                for y in radj[x]:
                    if y not in comp:
                        comp[y] = cid
                        stack.append(y)
            sccs.append(c)
    # In Kosaraju, sccs[0] is source SCC, sccs[-1] is sink SCC.
    # Reverse so index 0 is sink SCC, index k-1 is source SCC: edges go from >= to <=!
    sccs.reverse()
    return sccs


def compute_mtp(nodes, vars_map, scgs):
    # scgs: list of (src_f, dst_f, edge_dict)
    P = {}
    for f in nodes:
        P[f] = set(vars_map[f])
    changed = True
    while changed:
        changed = False
        for f in nodes:
            remove = set()
            for x in P[f]:
                for scg in scgs:
                    if scg[0] == f:
                        g_f = scg[1]
                        e = scg[2]
                        ok = False
                        for pair in e:
                            if pair[0] == x and pair[1] in P[g_f]:
                                ok = True
                                break
                        if not ok:
                            remove.add(x)
                            break
            if remove:
                P[f] = P[f] - remove
                changed = True
    return P


def build_size1_rank(nodes, vars_map, scgs):
    # Returns dict f -> tuple (S1, c1, S2, c2, ...) with single vector per flow point!
    if not scgs:
        res = {}
        for f in nodes:
            vs = tuple(sorted(vars_map[f]))
            res[f] = (vs, 0) if vs else ()
        return res
    cfg_edges = [(s[0], s[1]) for s in scgs]
    sccs = kosaraju_sccs_rev_topo(nodes, cfg_edges)
    if len(sccs) > 1:
        # Per bal09 §4.4, prepend the reverse-topological SCC index to each SCC's vector.
        res = {}
        idx = 0
        while idx < len(sccs):
            comp = sccs[idx]
            comp_set = set(comp)
            sub_scgs = [s for s in scgs if s[0] in comp_set and s[1] in comp_set]
            sub_rank = build_size1_rank(comp, vars_map, sub_scgs)
            for f in comp:
                res[f] = (idx, sub_rank[f])
            idx = idx + 1
        return res
    # Single SCC: compute MTP
    P = compute_mtp(nodes, vars_map, scgs)
    for f in nodes:
        assert len(P[f]) >= 1
    k = len(P[nodes[0]])
    for f in nodes:
        assert len(P[f]) == k
    # Check bijectivity and zero cross-edges
    g_p = []
    for s in scgs:
        f = s[0]
        g_f = s[1]
        e = s[2]
        assert is_fan_out_free(e) and is_fan_in_free(e)
        mapped = set()
        has_strict = False
        for x in P[f]:
            ys = [p[1] for p in e if p[0] == x]
            assert len(ys) == 1 and ys[0] in P[g_f]
            mapped.add(ys[0])
            if e[(x, ys[0])]:
                has_strict = True
        assert mapped == P[g_f]
        for p in e:
            assert (p[0] in P[f]) == (p[1] in P[g_f])
        if not has_strict:
            g_p.append(s)
    rem_vars = {}
    all_empty = True
    for f in nodes:
        rv = vars_map[f] - P[f]
        rem_vars[f] = rv
        if rv:
            all_empty = False
    if all_empty:
        # g_p must be a DAG!
        sub_sccs = kosaraju_sccs_rev_topo(nodes, [(s[0], s[1]) for s in g_p])
        for c in sub_sccs:
            assert len(c) == 1
            cf = c[0]
            assert all(not (s[0] == cf and s[1] == cf) for s in g_p)
        res = {}
        idx = 0
        while idx < len(sub_sccs):
            f = sub_sccs[idx][0]
            res[f] = (tuple(sorted(P[f])), idx)
            idx = idx + 1
        return res
    sub_sccs = kosaraju_sccs_rev_topo(nodes, [(s[0], s[1]) for s in g_p])
    res = {}
    idx = 0
    while idx < len(sub_sccs):
        comp = sub_sccs[idx]
        comp_set = set(comp)
        sub_scgs = []
        for s in g_p:
            if s[0] in comp_set and s[1] in comp_set:
                ne = {}
                for p in s[2]:
                    if p[0] in rem_vars[s[0]]:
                        ne[p] = s[2][p]
                sub_scgs.append((s[0], s[1], ne))
        sub_rank = build_size1_rank(comp, rem_vars, sub_scgs)
        for f in comp:
            res[f] = (tuple(sorted(P[f])), idx) + sub_rank[f]
        idx = idx + 1
    return res


def verify_size1_structural(scgs, rank):
    # Verify strict structural SMO bijection descent directly (implies SMO, DMO, and MO
    # decrease on all stores). Supports prepended reverse-topological SCC indices
    # (idx, inner_vec) produced when len(sccs) > 1.
    checked = 0
    for s in scgs:
        f = s[0]
        g_f = s[1]
        e = s[2]
        vf = rank[f]
        vg = rank[g_f]
        if len(vf) == 2 and isinstance(vf[0], int) and len(vg) == 2 and isinstance(vg[0], int):
            assert vf[0] >= vg[0]
            if vf[0] > vg[0]:
                checked = checked + 1
                continue
            vf = vf[1]
            vg = vg[1]
        # Verify structural SMO descent directly!
        i = 0
        dropped = False
        while i < len(vf) and i < len(vg):
            Sf = vf[i]
            Sg = vg[i]
            cf = vf[i + 1]
            cg = vg[i + 1]
            # Must map Sf bijectively to Sg!
            assert len(Sf) == len(Sg)
            mapped = set()
            has_strict = False
            for x in Sf:
                ys = [p[1] for p in e if p[0] == x]
                assert len(ys) == 1 and ys[0] in Sg
                mapped.add(ys[0])
                if e[(x, ys[0])]:
                    has_strict = True
            assert mapped == set(Sg)
            if has_strict:
                dropped = True
                break
            if cf > cg:
                dropped = True
                break
            assert cf == cg
            i = i + 2
        assert dropped
        checked = checked + 1
    return checked


def check_theorem4():
    # 1) Exhaustively test ALL single-flow-point partial bijections on n=2 (pairs)
    # Generate all partial bijections on {0, 1} with labels {False, True}
    all_pb2 = [{}]
    for u in [0, 1]:
        for v in [0, 1]:
            for st in [False, True]:
                all_pb2.append({(u, v): st})
    for v0 in [0, 1]:
        v1 = 1 - v0
        for s0 in [False, True]:
            for s1 in [False, True]:
                all_pb2.append({(0, v0): s0, (1, v1): s1})
    sct_count2 = 0
    for i in range(len(all_pb2)):
        for j in range(i, len(all_pb2)):
            gs = [("g1", all_pb2[i]), ("g2", all_pb2[j])]
            if check_sct_single(gs):
                sct_count2 = sct_count2 + 1
                scgs = [(0, 0, all_pb2[i]), (0, 0, all_pb2[j])]
                vmap = {0: {0, 1}}
                rk = build_size1_rank([0], vmap, scgs)
                verify_size1_structural(scgs, rk)

    # 2) Multi-flow-point test cases (m = 2, 3, n = 2, 3)
    # Case A: m=2, n=2, 2-SCC decomposition inside G_P
    scgs_a = [
        (0, 0, {(0, 0): False, (1, 1): True}),
        (1, 1, {(0, 0): False, (1, 1): True}),
        (0, 1, {(0, 0): False}),
        (1, 0, {(0, 0): True}),
    ]
    rk_a = build_size1_rank([0, 1], {0: {0, 1}, 1: {0, 1}}, scgs_a)
    verify_size1_structural(scgs_a, rk_a)

    # Case B: m=2, n=2, alternating strictness on P
    scgs_b = [
        (0, 1, {(0, 0): False, (1, 1): True}),
        (1, 0, {(0, 0): False, (1, 1): True}),
        (0, 0, {(0, 0): True}),
        (1, 1, {(0, 0): True}),
    ]
    rk_b = build_size1_rank([0, 1], {0: {0, 1}, 1: {0, 1}}, scgs_b)
    verify_size1_structural(scgs_b, rk_b)

    # Case C: m=3, n=3, DAG in G_P with k=n=3 (full bijection, no strict edge in G_P)
    scgs_c = [
        (0, 1, {(0, 1): False, (1, 2): False, (2, 0): False}),
        (1, 2, {(0, 2): False, (1, 0): False, (2, 1): False}),
        (2, 0, {(0, 0): True, (1, 1): False, (2, 2): False}),
    ]
    rk_c = build_size1_rank([0, 1, 2], {0: {0, 1, 2}, 1: {0, 1, 2}, 2: {0, 1, 2}}, scgs_c)
    verify_size1_structural(scgs_c, rk_c)

    # Case D: m=3, n=3, nested 3-level partition P1 (size 1), P2 (size 1), P3 (size 1)
    scgs_d = [
        (0, 1, {(0, 1): False, (1, 2): False, (2, 0): True}),
        (1, 2, {(1, 0): False, (2, 1): True, (0, 2): False}),
        (2, 0, {(0, 0): False, (1, 1): False, (2, 2): True}),
        (0, 0, {(0, 0): True, (1, 1): False}),
        (1, 1, {(1, 1): False, (2, 2): True}),
        (2, 2, {(0, 0): True}),
    ]
    rk_d = build_size1_rank([0, 1, 2], {0: {0, 1, 2}, 1: {0, 1, 2}, 2: {0, 1, 2}}, scgs_d)
    verify_size1_structural(scgs_d, rk_d)

    # Case E: non-SCC CFG (m=2, n=2) with parallel empty cross-SCC edges (exercises len(sccs) > 1)
    scgs_e = [
        (0, 0, {(0, 0): True}),
        (1, 1, {(1, 1): True}),
        (0, 1, {}),
        (0, 1, {}),
    ]
    rk_e = build_size1_rank([0, 1], {0: {0, 1}, 1: {0, 1}}, scgs_e)
    assert rk_e[0][0] == 1 and rk_e[1][0] == 0
    verify_size1_structural(scgs_e, rk_e)
    return sct_count2


def main():
    nodes = ast_self_audit(sys.argv[0])
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    # Exact sequence a(n) and comparison with 2^n and 2^{n+1}
    assert a_seq(2) == 2
    assert a_seq(3) == 5
    assert a_seq(4) == 16
    assert a_seq(5) == 65
    assert a_seq(6) == 326
    assert a_seq(5) > pow2(6) and pow2(6) > pow2(5)
    assert a_seq(6) > pow2(7) and pow2(7) > pow2(6)
    # Check a(n) = (n-1)! * sum 1/k! exact identity: a(n) = 1 + (n-1)*a(n-1)
    n = 3
    while n <= 12:
        assert a_seq(n) == 1 + (n - 1) * a_seq(n - 1)
        assert a_seq(n) > fact(n - 1)
        n = n + 1

    # Star_n and Star_n^t degree checks + SCT checks
    for n in [2, 3, 4, 5, 6]:
        gs = make_star(n)
        gst = make_star_t(n)
        assert len(gs) == 2 * (n - 1)
        assert len(gst) == 2 * (n - 1)
        for item in gs:
            assert is_fan_out_free(item[1])
        for item in gst:
            assert is_fan_in_free(item[1])
    for n in [2, 3, 4]:
        assert check_sct_single(make_star(n))
        assert check_sct_single(make_star_t(n))

    # Witness transition checks for Theorems 1 & 2
    for n in [2, 3, 4, 5, 6]:
        verify_star_witness_transitions(n)
        verify_star_t_witness_transitions(n)

    # Strong connectivity of Pi_alpha
    for m in [1, 2, 3, 4]:
        verify_pi_alpha_sc(m)

    # Tight upper bounds (Theorems 1, 2, 3)
    counts = verify_upper_bounds_clean()
    print(
        "STAR_UPPER_OK dmo_checked="
        + str(counts[0])
        + " mo_checked="
        + str(counts[1])
        + " rep_checked="
        + str(counts[2])
    )
    print(
        "STAR_LOWER_OK a2="
        + str(a_seq(2))
        + " a3="
        + str(a_seq(3))
        + " a4="
        + str(a_seq(4))
        + " a5="
        + str(a_seq(5))
        + " a6="
        + str(a_seq(6))
    )

    # Theorem 4
    sct2 = check_theorem4()
    print("SIZE1_FIOF_OK sct_pairs_n2=" + str(sct2) + " multi_cases=4 non_scc_cases=1")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
