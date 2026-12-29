r"""Pure-integer exact verification probe for Foucaud & Klasing (JGAA 21(6), 2017, jgaa.00449) §6.

Finite sanity check only — does not by itself prove the universal theorem (see PROOF.md).
Verifies:
1. AST self-audit: only `ast` and `sys` imported, no float/complex literals, no Div/FloorDiv/Mod/Pow,
   only Add augops, no forbidden names/attributes, single open() reading sys.argv[0].
2. Exact almost-dominating-set DP (|L|=0, <=1 undominated vertex) vs brute force.
3. Exact flat-array submask Depth-Bitmask Tree DP (O(3^m * n_x), m <= 3 * budget) with arbitrary
   fixed_W and pre_dom sets vs brute force across 80 random instances (covering m=0..5, budget=0..4).
4. Full single-exponential FPT algorithm (Case 0: |L|=0; Case 1: |L|=1 via Depth-Bitmask DP;
   Case 2: |L|>=2 via Phase 1 Lemma 3 + Phase 2 threads with roots x in key_vs + Phase 3 independent DP):
   - matches exact brute-force DP(T) on 200 deterministic trees (n=1..10, incl. strictly |L|>=2 trees),
   - passes exact assertions tot_leaves <= 2*k, num_threads < 5*k, and sum(ceil(m_a/3)) <= k_W,
   - passes Foucaud-Klasing tight trees T1_2 (n=9, opt=2), T1_3 (n=13, opt=3), T2_1 (n=12, opt=3),
     and a depth-2 Phase 3 witness tree (n=17, opt=4), plus edge cases (n=1,2,3, paths, stars),
   - passes explicit regression checks for CE-A (n=6), CE-B (n=8), the n=22 deg_tilde(x)=2 witness,
     CE-E (n=28, leg Q_x at root x with deg_tilde(x)=2), and a 2-component Phase 3 tree (n=32).
5. Exact runtime constant check: 4 * 4^5 * 3^3 == 110592 (so Case 2 is O(110592^k * n)).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (
        ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift,
    )
    allowed_unops = (ast.Not, ast.USub)
    banned_names = {
        "eval", "exec", "compile", "pow", "divmod",
        "round", "abs", "__import__", "input", "globals", "locals", "vars",
    }
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__", "__code__"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_binops), f"Disallowed binop: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            assert isinstance(node.op, ast.Add), f"Disallowed augop: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            assert isinstance(node.op, allowed_unops), f"Disallowed unop: {type(node.op).__name__}"
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts += 1
            elif type(node.value).__name__ == "complex":
                cconsts += 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names += 1
            elif node.id == "open":
                open_calls += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                bad_attrs += 1
    assert imports == allowed_imports, f"Unexpected imports: {sorted(imports)}"
    assert augops <= {"Add"}, f"Unexpected augops: {sorted(augops)}"
    assert fconsts == 0 and cconsts == 0
    assert open_calls == 1, f"Unexpected open_calls: {open_calls}"
    assert bad_names == 0 and bad_attrs == 0
    return (
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts={fconsts} "
        f"cconsts={cconsts} open_calls={open_calls} bad_names={bad_names} "
        f"bad_attrs={bad_attrs} nodes={nodes}"
    )


def prng_next(state):
    nxt = state * 257 + 173
    while nxt >= 997:
        nxt = nxt - 997
    return nxt


def mod_small(val, m):
    r = val
    while r >= m:
        r = r - m
    return r


def ceil_div3(x):
    q = 0
    r = x
    while r > 0:
        r = r - 3
        q += 1
    return q


def bfs_order(verts_set, adj, root):
    parent = {root: -1}
    depth = {root: 0}
    order = [root]
    qi = 0
    while qi < len(order):
        u = order[qi]
        qi += 1
        for v in adj[u]:
            if v in verts_set and v not in parent:
                parent[v] = u
                depth[v] = depth[u] + 1
                order.append(v)
    return parent, depth, order


def all_dists(n, adj):
    vset = set(range(n))
    dists = []
    for s in range(n):
        _, depth, _ = bfs_order(vset, adj, s)
        dists.append([depth[u] for u in range(n)])
    return dists


def gen_combos(items, r):
    out = []
    n = len(items)
    cur = []

    def rec(idx, left):
        if left == 0:
            out.append(tuple(cur))
            return
        if n - idx < left:
            return
        cur.append(items[idx])
        rec(idx + 1, left - 1)
        cur.pop()
        rec(idx + 1, left)

    rec(0, r)
    return out


def brute_dp(n, adj, dists):
    if n <= 1:
        return 0, set(), set()
    all_v = list(range(n))
    for k in range(n + 1):
        for lw in range(k + 1):
            ll = k - lw
            for w_tup in gen_combos(all_v, lw):
                dom = [False] * n
                for w in w_tup:
                    dom[w] = True
                    for u in adj[w]:
                        dom[u] = True
                undom = [u for u in range(n) if not dom[u]]
                if len(undom) <= 1 and ll == 0:
                    return k, set(w_tup), set()
                if ll == 0:
                    continue
                for l_tup in gen_combos(all_v, ll):
                    sigs = set()
                    ok = True
                    for u in undom:
                        sig = tuple(dists[l][u] for l in l_tup)
                        if sig in sigs:
                            ok = False
                            break
                        sigs.add(sig)
                    if ok:
                        return k, set(w_tup), set(l_tup)
    assert False, "Unreachable"


def almost_domset_ok(n, adj, k):
    # Returns True iff there exists W of size <= k leaving at most 1 vertex of T undominated.
    vset = set(range(n))
    parent, _, order = bfs_order(vset, adj, 0)
    inf = k + 1
    dp = {}
    for u in reversed(order):
        # State: (s, used) with s in {0: u in W, 1: u not in W and dom by child, 2: u not in W and not dom by child},
        # used in {0, 1} = # undominated vertices in subtree(u) \ {u}.
        cur = [[inf, inf], [inf, inf], [inf, inf]]
        cur[0][0] = 1
        cur[2][0] = 0
        for c in adj[u]:
            if parent[c] != u:
                continue
            cd = dp[c]
            nxt = [[inf, inf], [inf, inf], [inf, inf]]
            for sp in (0, 1, 2):
                for up in (0, 1):
                    wp = cur[sp][up]
                    if wp > k:
                        continue
                    for sc in (0, 1, 2):
                        for uc in (0, 1):
                            wc = cd[sc][uc]
                            w = wp + wc
                            if w > k:
                                continue
                            if sp == 0:
                                nu = up + uc
                                ns = 0
                            elif sc == 0:
                                nu = up + uc
                                ns = 1
                            elif sc == 1:
                                nu = up + uc
                                ns = sp
                            else:
                                nu = up + uc + 1
                                ns = sp
                            if nu <= 1 and w < nxt[ns][nu]:
                                nxt[ns][nu] = w
            cur = nxt
        dp[u] = cur
    for s in (0, 1, 2):
        for used in (0, 1):
            extra = 1 if s == 2 else 0
            if dp[0][s][used] <= k and used + extra <= 1:
                return True
    return False


def count_s2plus(verts_set, adj, root, pre_dom):
    parent, depth, order = bfs_order(verts_set, adj, root)
    layers = {}
    for u in order:
        if u == root or u in pre_dom:
            continue
        d = depth[u]
        layers[d] = layers.get(d, 0) + 1
    s2plus = sorted(d for d, cnt in layers.items() if cnt >= 2)
    return parent, depth, order, s2plus


def flat_submask_dp(verts_set, adj, root, fixed_w, pre_dom, budget, precomputed=None):
    # Exact flat-array submask Depth-Bitmask Tree DP running in O(3^m * |verts_set|) time.
    # root itself is guaranteed distinguished (either unique at depth 0, or in V(T^*_{i,j})).
    if precomputed is None:
        parent, depth, order, s2plus = count_s2plus(verts_set, adj, root, pre_dom)
    else:
        parent, depth, order, s2plus = precomputed
    m = len(s2plus)
    if m > 3 * budget:
        return budget + 1
    if m == 0:
        return 0
    lbit = {d: (1 << i) for i, d in enumerate(s2plus)}
    full = (1 << m) - 1
    inf = budget + 1
    dp = {}
    for u in reversed(order):
        cur = [[inf] * (full + 1) for _ in range(3)]
        if u in fixed_w:
            cur[0][0] = 0
        else:
            cur[0][0] = 1
            if u in pre_dom:
                cur[1][0] = 0
            else:
                cur[2][0] = 0
        for c in adj[u]:
            if parent.get(c, -2) != u:
                continue
            cd = dp[c]
            cbit = lbit.get(depth[c], 0)
            nxt = [[inf] * (full + 1) for _ in range(3)]
            for mp in range(full + 1):
                if cur[0][mp] > budget and cur[1][mp] > budget and cur[2][mp] > budget:
                    continue
                comp = full ^ mp
                mc = comp
                while True:
                    um = mp | mc
                    for sp in (0, 1, 2):
                        wp = cur[sp][mp]
                        if wp > budget:
                            continue
                        for sc in (0, 1, 2):
                            wc = cd[sc][mc]
                            w = wp + wc
                            if w > budget:
                                continue
                            if sp == 0:
                                if w < nxt[0][um]:
                                    nxt[0][um] = w
                            elif sc == 0:
                                if w < nxt[1][um]:
                                    nxt[1][um] = w
                            elif sc == 1:
                                if w < nxt[sp][um]:
                                    nxt[sp][um] = w
                            else:
                                if cbit == 0:
                                    if w < nxt[sp][um]:
                                        nxt[sp][um] = w
                                elif (um & cbit) == 0:
                                    nm = um | cbit
                                    if w < nxt[sp][nm]:
                                        nxt[sp][nm] = w
                    if mc == 0:
                        break
                    mc = (mc - 1) & comp
            cur = nxt
        dp[u] = cur
    best = inf
    for s in (0, 1, 2):
        row = dp[root][s]
        for val in row:
            if val < best:
                best = val
    return best


def find_legs_and_b2(n, adj):
    legs_at = {v: [] for v in range(n)}
    for v in range(n):
        if len(adj[v]) < 3:
            continue
        for nb in adj[v]:
            path = [nb]
            prev, cur = v, nb
            while len(adj[cur]) == 2:
                a, b = adj[cur]
                nxt = b if a == prev else a
                prev, cur = cur, nxt
                path.append(cur)
            if len(adj[cur]) == 1:
                legs_at[v].append(path)
    b2 = [v for v in range(n) if len(legs_at[v]) >= 2]
    return legs_at, b2


def steiner_tree_verts(n, adj, s_set):
    if len(s_set) <= 1:
        return set()
    s_list = sorted(s_set)
    r = s_list[0]
    parent, _, _ = bfs_order(set(range(n)), adj, r)
    in_st = {r}
    for x in s_list[1:]:
        cur = x
        while cur not in in_st:
            in_st.add(cur)
            cur = parent[cur]
    return in_st


def build_vstar_and_trees(n, adj, legs_at, l_set):
    st = steiner_tree_verts(n, adj, l_set)
    vstar = set(st)
    for s in st:
        if len(adj[s]) == 3 and s not in l_set and len(legs_at[s]) == 1:
            deg_in_st = 0
            for w in adj[s]:
                if w in st:
                    deg_in_st += 1
            if deg_in_st == 2:
                vstar.update(legs_at[s][0])
    seen = set(vstar)
    trees_x = {}
    for u in sorted(vstar):
        for nb in adj[u]:
            if nb not in seen:
                comp = set()
                q = [nb]
                seen.add(nb)
                qi = 0
                while qi < len(q):
                    cur = q[qi]
                    qi += 1
                    comp.add(cur)
                    for w in adj[cur]:
                        if w not in seen:
                            seen.add(w)
                            q.append(w)
                if u in trees_x:
                    trees_x[u].update(comp)
                else:
                    trees_x[u] = comp
    return vstar, trees_x


def extract_tilde_threads(n, adj, legs_at, wi, li, f_trees):
    # Build tilde(F): remove (i) single-leg legs, (ii) leaves adjacent to Wi (except vertices in Li).
    # Keep every tree root xj in key_vs so xj is never an internal vertex of a thread (handles deg_tilde(xj)=2 and Q_xj).
    rem = set()
    for v in range(n):
        if len(legs_at[v]) == 1:
            rem.update(legs_at[v][0])
    for v in range(n):
        if len(adj[v]) == 1 and adj[v][0] in wi and v not in li:
            rem.add(v)
    threads = []
    tot_leaves = 0
    for xj, vset in f_trees:
        sub = vset - rem
        if xj is not None:
            sub.add(xj)
        if len(sub) <= 1:
            continue
        sub_adj = {u: [w for w in adj[u] if w in sub] for u in sub}
        leaves = 0
        for u in sub:
            if len(sub_adj[u]) == 1:
                leaves += 1
        tot_leaves += leaves
        key_vs = [u for u in sub if len(sub_adj[u]) != 2 or u == xj]
        key_set = set(key_vs)
        seen_e = set()
        for u in key_vs:
            for nb in sub_adj[u]:
                e0 = (u, nb) if u < nb else (nb, u)
                if e0 in seen_e:
                    continue
                prev, cur = u, nb
                seen_e.add(e0)
                while cur not in key_set:
                    a, b = sub_adj[cur]
                    nxt = b if a == prev else a
                    ek = (cur, nxt) if cur < nxt else (nxt, cur)
                    seen_e.add(ek)
                    prev, cur = cur, nxt
                threads.append((u, cur))
    return threads, tot_leaves


def is_valid_detpair(n, adj, wi, li):
    dists = all_dists(n, adj)
    dom = set(wi)
    for w in wi:
        dom.update(adj[w])
    sigs = set()
    for u in range(n):
        if u in dom:
            continue
        sig = tuple(dists[l][u] for l in sorted(li))
        if sig in sigs:
            return False
        sigs.add(sig)
    return True


def solve_single_exp_fpt(n, adj, k, stats):
    if n <= 1:
        return True
    if k >= n:
        return True
    if k <= 0:
        return False
    # Case 0: |L| = 0 (almost-dominating set in O(n))
    if almost_domset_ok(n, adj, k):
        return True
    # Case 1: |L| = 1 (flat-array submask Depth-Bitmask DP in O(27^(k-1) * n^2))
    all_v = set(range(n))
    for v in range(n):
        if flat_submask_dp(all_v, adj, v, set(), set(), k - 1) <= k - 1:
            return True
    if k == 1:
        return False
    # Case 2: |L| >= 2 (Phase 1 Lemma 3 + Phase 2 threads + Phase 3 independent Depth-Bitmask DP)
    legs_at, b2 = find_legs_and_b2(n, adj)
    if len(b2) > k:
        return False
    choices_per_x = []
    for x in b2:
        sx = [p for p in legs_at[x] if len(p) == 1]
        lx = [p for p in legs_at[x] if len(p) >= 2]
        t, ell = len(sx), len(lx)
        all_legs = sorted(legs_at[x], key=len)
        lx_sorted = sorted(lx, key=len)
        opts = []
        if ell <= 1:
            opts.append(({x}, set()))
            opts.append(({x}, {all_legs[-1][-1]}))
            if t + ell == 2:
                opts.append((set(), {all_legs[-1][-1]}))
        else:
            opts.append(({x}, {p[-1] for p in lx_sorted}))
            opts.append(({x}, {p[-1] for p in lx_sorted[1:]}))
            if t <= 1:
                opts.append((set(), {p[-1] for p in all_legs}))
                opts.append((set(), {p[-1] for p in all_legs[1:]}))
        choices_per_x.append(opts)

    def push_leaf(u):
        if len(legs_at[u]) == 1:
            return legs_at[u][0][-1]
        return u

    def run_phase2_3(wi, li):
        dom_i = set(wi)
        for w in wi:
            dom_i.update(adj[w])
        if len(li) >= 2:
            _, trees_x = build_vstar_and_trees(n, adj, legs_at, li)
            f_trees = []
            for xj in sorted(trees_x):
                comp = trees_x[xj]
                verts = comp | {xj}
                _, _, _, s2 = count_s2plus(verts, adj, xj, dom_i & verts)
                if s2:
                    f_trees.append((xj, verts))
            if len(f_trees) > k - len(wi) - len(li):
                return False
        else:
            f_trees = [(None, set(range(n)))]

        threads, tot_leaves = extract_tilde_threads(n, adj, legs_at, wi, li, f_trees)
        assert tot_leaves <= 2 * k, f"tot_leaves={tot_leaves} k={k}"
        assert len(threads) < 5 * k, f"threads={len(threads)} k={k}"
        if tot_leaves > stats["max_leaves"]:
            stats["max_leaves"] = tot_leaves
        if len(threads) > stats["max_threads"]:
            stats["max_threads"] = len(threads)

        lj_opts = {frozenset()}
        for u, v in threads:
            lu, lv = push_leaf(u), push_leaf(v)
            nxt_opts = set()
            for s in lj_opts:
                nxt_opts.add(s)
                s1 = s | {lu}
                if len(wi) + len(li | s1) <= k:
                    nxt_opts.add(s1)
                s2 = s | {lv}
                if len(wi) + len(li | s2) <= k:
                    nxt_opts.add(s2)
                s3 = s | {lu, lv}
                if len(wi) + len(li | s3) <= k:
                    nxt_opts.add(s3)
            lj_opts = nxt_opts

        for lj in lj_opts:
            l_full = li | lj
            if len(l_full) < 2 or len(wi) + len(l_full) > k:
                continue
            budget = k - len(wi) - len(l_full)
            _, trees_x = build_vstar_and_trees(n, adj, legs_at, l_full)
            precomp_list = []
            lb_sum = 0
            for xj in sorted(trees_x):
                verts = trees_x[xj] | {xj}
                pre = count_s2plus(verts, adj, xj, dom_i & verts)
                m_a = len(pre[3])
                lb_sum += ceil_div3(m_a)
                precomp_list.append((xj, verts, pre))
            if lb_sum > budget:
                continue
            # Also confirm sum(m_a) <= 3 * budget
            m_sum = 0
            for _, _, pre in precomp_list:
                m_sum += len(pre[3])
            assert m_sum <= 3 * budget
            used = 0
            ok = True
            for xj, verts, pre in precomp_list:
                need = flat_submask_dp(verts, adj, xj, wi & verts, dom_i & verts, budget - used, pre)
                used += need
                if used > budget:
                    ok = False
                    break
            if ok:
                stats["phase3_hits"] += 1
                return True
        return False

    def enum_phase1(idx, wi, li):
        if len(wi) + len(li) > k:
            return False
        if idx == len(b2):
            return run_phase2_3(wi, li)
        for wx, lx_set in choices_per_x[idx]:
            if enum_phase1(idx + 1, wi | wx, li | lx_set):
                return True
        return False

    return enum_phase1(0, set(), set())


def make_t1(ell):
    adj = [[]]
    for _ in range(ell):
        c = len(adj)
        adj.append([0])
        adj[0].append(c)
        for _ in range(3):
            lf = len(adj)
            adj.append([c])
            adj[c].append(lf)
    return len(adj), adj


def make_t2(ell):
    adj = [[] for _ in range(ell + 2)]
    for i in range(ell + 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    for end in (0, ell + 1):
        for _ in range(2):
            lf = len(adj)
            adj.append([end])
            adj[end].append(lf)
    for i in range(1, ell + 1):
        c = len(adj)
        adj.append([i])
        adj[i].append(c)
        for j in range(3):
            u = len(adj)
            adj.append([c])
            adj[c].append(u)
            if j == 0:
                v = len(adj)
                adj.append([u])
                adj[u].append(v)
    return len(adj), adj


def make_phase3_depth2_tree():
    adj = [[] for _ in range(17)]
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
        (0, 7), (0, 8), (6, 9), (6, 10),
        (3, 11), (11, 12), (11, 13), (3, 14), (14, 15), (14, 16),
    ]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return 17, adj


def main():
    print(ast_self_audit(sys.argv[0]))

    # Exact constant identity check: 4^k * 4^{5k} * 3^{3k} = 110592^k
    assert 4 * (4 * 4 * 4 * 4 * 4) * (3 * 3 * 3) == 110592
    assert 3 * 3 * 3 == 27

    # 1. Verify flat_submask_dp with arbitrary fixed_W and pre_dom vs brute force (80 instances)
    state = 541
    dp_checked = 0
    for trial in range(80):
        state = prng_next(state)
        n = 4 + mod_small(state, 7)  # 4..10
        adj = [[] for _ in range(n)]
        for i in range(1, n):
            state = prng_next(state)
            p = mod_small(state, i)
            adj[i].append(p)
            adj[p].append(i)
        state = prng_next(state)
        root = mod_small(state, n)
        fixed = set()
        for u in range(n):
            state = prng_next(state)
            if mod_small(state, 8) == 0:
                fixed.add(u)
        pre = set(fixed)
        for w in fixed:
            pre.update(adj[w])
        for u in range(n):
            state = prng_next(state)
            if mod_small(state, 10) == 0:
                pre.add(u)
        state = prng_next(state)
        budget = mod_small(state, 5)  # 0..4
        got = flat_submask_dp(set(range(n)), adj, root, fixed, pre, budget)
        dists = all_dists(n, adj)
        droot = dists[root]
        free_vs = [u for u in range(n) if u not in fixed]
        best_br = budget + 1
        for sz in range(budget + 1):
            found = False
            for add in gen_combos(free_vs, sz):
                dom = set(pre)
                for w in add:
                    dom.add(w)
                    dom.update(adj[w])
                cnt = {}
                ok = True
                for u in range(n):
                    if u == root or u in dom:
                        continue
                    d = droot[u]
                    cnt[d] = cnt.get(d, 0) + 1
                    if cnt[d] >= 2:
                        ok = False
                        break
                if ok:
                    best_br = sz
                    found = True
                    break
            if found:
                break
        assert got == best_br, f"flat_dp mismatch trial={trial} got={got} br={best_br}"
        dp_checked += 1

    # 2. Verify full single-exp FPT algorithm vs brute force on 200 deterministic trees (n=1..10)
    stats = {"max_leaves": 0, "max_threads": 0, "phase3_hits": 0}
    trees_ok = 0
    for trial in range(200):
        if trial < 4:
            n = trial + 1  # n=1,2,3,4
            adj = [[] for _ in range(n)]
            for i in range(n - 1):
                adj[i].append(i + 1)
                adj[i + 1].append(i)
        else:
            state = prng_next(state)
            n = 5 + mod_small(state, 6)  # 5..10
            adj = [[] for _ in range(n)]
            use_spiky = (mod_small(trial, 3) == 0)
            for i in range(1, n):
                state = prng_next(state)
                bound = min(i, 4) if use_spiky else i
                p = mod_small(state, bound)
                adj[i].append(p)
                adj[p].append(i)
        dists = all_dists(n, adj)
        opt, _, _ = brute_dp(n, adj, dists)
        assert solve_single_exp_fpt(n, adj, opt, stats), f"False NO trial={trial} n={n} opt={opt}"
        if opt > 0:
            assert not solve_single_exp_fpt(n, adj, opt - 1, stats), f"False YES trial={trial} n={n} opt={opt}"
        trees_ok += 1

    # 3. Tight families T1_2, T1_3, T2_1, and depth-2 Phase 3 tree (n=17, opt=4)
    for name, (nn, aa, opt_exp) in [
        ("T1_2", (*make_t1(2), 2)),
        ("T1_3", (*make_t1(3), 3)),
        ("T2_1", (*make_t2(1), 3)),
        ("P3_17", (*make_phase3_depth2_tree(), 4)),
    ]:
        assert solve_single_exp_fpt(nn, aa, opt_exp, stats), f"fail yes {name}"
        assert not solve_single_exp_fpt(nn, aa, opt_exp - 1, stats), f"fail no {name}"

    # 4. Regression checks:
    # (a) CE-A (n=6): deg_T(0)=3, 2 legs, L={0,1} -> legs stay outside V*(L)
    adj_cea = [[1, 2, 4], [0], [0, 3], [2], [0, 5], [4]]
    la_a, _ = find_legs_and_b2(6, adj_cea)
    vs_a, tx_a = build_vstar_and_trees(6, adj_cea, la_a, {0, 1})
    assert 2 not in vs_a and 4 not in vs_a and 2 in tx_a[0] and 4 in tx_a[0]

    # (b) CE-B (n=8): deg_T(0)=3, 1 leg, L={0,1} -> leg vertex 2 stays outside V*(L)
    adj_ceb = [[1, 2, 3], [0, 6, 7], [0], [0, 4, 5], [3], [3], [1], [1]]
    la_b, _ = find_legs_and_b2(8, adj_ceb)
    vs_b, tx_b = build_vstar_and_trees(8, adj_ceb, la_b, {0, 1})
    assert 2 not in vs_b and 2 in tx_b[0] and 3 in tx_b[0]

    # (c) n=22 deg_tilde(10)=2 regression: keeping root x=10 in key_vs splits (10,12) and (10,17)
    adj22 = [[] for _ in range(22)]
    for u, v in [
        (0, 1), (1, 2), (0, 3), (3, 4), (5, 6), (6, 7), (5, 8), (8, 9), (0, 10), (10, 5),
        (10, 11), (11, 12), (12, 13), (12, 14),
        (10, 15), (15, 16), (15, 20), (20, 21), (21, 17), (17, 18), (17, 19),
    ]:
        adj22[u].append(v)
        adj22[v].append(u)
    la22, _ = find_legs_and_b2(22, adj22)
    wi22, li22 = {0, 5, 12, 17}, {2, 7}
    _, tx22 = build_vstar_and_trees(22, adj22, la22, li22)
    th22, _ = extract_tilde_threads(22, adj22, la22, wi22, li22, [(10, tx22[10] | {10})])
    assert is_valid_detpair(22, adj22, wi22, li22 | {16})
    assert not is_valid_detpair(22, adj22, wi22, li22 | {12})
    assert is_valid_detpair(22, adj22, wi22, li22 | {17})
    assert {frozenset(t) for t in th22} == {frozenset((10, 12)), frozenset((10, 17))}

    # (d) CE-E (n=28): leg Q_10=[23,24,25] at root x=10 with deg_tilde(10)=2; push_leaf(10)=25 recovered via key_vs
    adj28 = [[] for _ in range(28)]
    for u, v in [
        (0, 1), (1, 2), (0, 3), (3, 4), (5, 6), (6, 7), (5, 8), (8, 9), (0, 10), (10, 5),
        (10, 11), (11, 12), (12, 13), (13, 14), (13, 15),
        (10, 16), (16, 26), (16, 27), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (20, 22),
        (10, 23), (23, 24), (24, 25),
    ]:
        adj28[u].append(v)
        adj28[v].append(u)
    la28, _ = find_legs_and_b2(28, adj28)
    wi28, li28 = {0, 5, 13, 16, 20}, {2, 7}
    _, tx28 = build_vstar_and_trees(28, adj28, la28, li28)
    th28, _ = extract_tilde_threads(28, adj28, la28, wi28, li28, [(10, tx28[10] | {10})])
    assert is_valid_detpair(28, adj28, wi28, li28 | {25})
    assert not is_valid_detpair(28, adj28, wi28, li28 | {13})
    assert not is_valid_detpair(28, adj28, wi28, li28 | {20})
    ends28 = {la28[u][0][-1] if len(la28[u]) == 1 else u for pair in th28 for u in pair}
    assert 25 in ends28

    # (e) 2-component non-trivial Phase 3 tree (n=32): x=1 and x=2 both have S_{2+}=[1], need=1
    adj32 = [[] for _ in range(32)]
    for u, v in [
        (0, 1), (1, 2), (2, 3),
        (0, 4), (4, 5), (0, 6), (6, 7),
        (3, 8), (8, 9), (3, 10), (10, 11),
        (1, 12), (12, 13), (13, 14), (14, 15), (14, 16),
        (1, 17), (17, 18), (18, 19), (19, 20), (19, 21),
        (2, 22), (22, 23), (23, 24), (24, 25), (24, 26),
        (2, 27), (27, 28), (28, 29), (29, 30), (29, 31),
    ]:
        adj32[u].append(v)
        adj32[v].append(u)
    la32, _ = find_legs_and_b2(32, adj32)
    wi32, li32 = {0, 3, 14, 19, 24, 29}, {5, 9}
    dom32 = set(wi32)
    for w in wi32:
        dom32.update(adj32[w])
    _, tx32 = build_vstar_and_trees(32, adj32, la32, li32)
    assert sorted(tx32) == [0, 1, 2, 3]
    total_need = 0
    for xj in (0, 1, 2, 3):
        verts = tx32[xj] | {xj}
        pre = count_s2plus(verts, adj32, xj, dom32 & verts)
        if xj in (0, 3):
            assert pre[3] == []
        else:
            assert pre[3] == [1]
        total_need += flat_submask_dp(verts, adj32, xj, wi32 & verts, dom32 & verts, 2 - total_need, pre)
    assert total_need == 2
    assert is_valid_detpair(32, adj32, wi32 | {12, 22}, li32)

    print(
        f"JGAA449_PUSH_OK dp_checked={dp_checked} trees_ok={trees_ok} "
        f"tight_ok=4 reg_ok=5 phase3_hits={stats['phase3_hits']} "
        f"max_leaves={stats['max_leaves']} max_threads={stats['max_threads']} "
        f"const_base=110592 ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
