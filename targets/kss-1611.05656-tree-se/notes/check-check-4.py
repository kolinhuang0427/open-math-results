"""Independent pure-integer zero-float verifier for targets/kss-1611.05656-tree-se.

Written directly from PROOF.md and arXiv:1611.05656v1 (swap-article.tex) BEFORE
reading the finder's verify.py. Zero floats, zero true division (`/`), pure stdlib.
"""

import ast
from collections import deque
import sys


def bfs_components_minus(adj, banned):
    """Return list of components (each a list of vertices) of graph minus banned vertex."""
    n = len(adj)
    seen = [False] * n
    seen[banned] = True
    comps = []
    for start in range(n):
        if seen[start]:
            continue
        comp = [start]
        seen[start] = True
        q = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    comp.append(v)
                    q.append(v)
        comps.append(comp)
    return comps


def tree_metrics_from_source(adj):
    """Compute sep(u) and rel(u, v) literally from swap-article.tex L281-298."""
    n = len(adj)
    s_vals = [0] * n
    sep_vals = [0] * n
    rel = [[0] * n for _ in range(n)]
    for u in range(n):
        comps = bfs_components_minus(adj, u)
        sq = sum(len(c) * len(c) for c in comps)
        s_vals[u] = sq
        # Literal definition: ordered pairs (v, w) separated when u's edges are removed
        # Isolated u is separated from all n-1 other vertices (both directions: 2(n-1)),
        # and each pair in distinct components is separated: sum_{i} |C_i| * (n - 1 - |C_i|).
        ordered_sep = 2 * (n - 1) + sum(len(c) * (n - 1 - len(c)) for c in comps)
        eq_sep = n * n - 1 - sq
        assert ordered_sep == eq_sep
        sep_vals[u] = ordered_sep
        rel[u][u] = n - 1
        for c in comps:
            sz = len(c)
            cut = n - sz
            for v in c:
                rel[u][v] = cut
    s_min = min(s_vals)
    vmax = [u for u in range(n) if s_vals[u] == s_min]
    return s_vals, s_min, vmax, sep_vals, rel


def apply_swap(adj, a, b, c):
    """Return new adjacency list for G + (a, b, c) or None if disconnected / invalid."""
    n = len(adj)
    if b not in adj[a] or c == a or c == b or c in adj[a]:
        return None
    nadj = [lst[:] for lst in adj]
    nadj[a].remove(b)
    nadj[b].remove(a)
    nadj[a].append(c)
    nadj[c].append(a)
    # Check connected
    seen = [False] * n
    seen[0] = True
    q = deque([0])
    cnt = 1
    while q:
        u = q.popleft()
        for v in nadj[u]:
            if not seen[v]:
                seen[v] = True
                cnt += 1
                q.append(v)
    if cnt != n:
        return None
    return nadj


def cost_strictly_less(rel1, vmax1, rel2, vmax2, a):
    """Exact comparison cost1(a) < cost2(a) using integer cross-multiplication."""
    s1 = sum(rel1[u][a] for u in vmax1)
    s2 = sum(rel2[u][a] for u in vmax2)
    return s1 * len(vmax2) < s2 * len(vmax1)


def is_se_exhaustive(adj):
    """Return (is_se, improving_swap_or_None) checking ALL valid swaps."""
    n = len(adj)
    _, _, vmax, _, rel = tree_metrics_from_source(adj)
    for a in range(n):
        for b in adj[a]:
            for c in range(n):
                if c == a or c == b or c in adj[a]:
                    continue
                nadj = apply_swap(adj, a, b, c)
                if nadj is None:
                    continue
                _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
                if cost_strictly_less(rel2, vmax2, rel, vmax, a):
                    return False, (a, b, c)
    return True, None


def rooted_ahu(adj, root):
    """Return canonical AHU string for tree rooted at root."""
    n = len(adj)
    parent = [-1] * n
    order = [root]
    parent[root] = root
    for u in order:
        for v in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                order.append(v)
    codes = [""] * n
    for u in reversed(order):
        ch = sorted(codes[v] for v in adj[u] if v != parent[u])
        codes[u] = "(" + "".join(ch) + ")"
    return codes[root]


def free_tree_canonical(adj):
    """Canonical representation via AHU from the 1 or 2 centers of the tree."""
    n = len(adj)
    if n == 1:
        return "()"
    if n == 2:
        return "(())"
    deg = [len(adj[u]) for u in range(n)]
    rem = n
    q = deque(u for u in range(n) if deg[u] == 1)
    alive = [True] * n
    while rem > 2:
        sz = len(q)
        for _ in range(sz):
            u = q.popleft()
            alive[u] = False
            rem -= 1
            for v in adj[u]:
                if alive[v]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        q.append(v)
    centers = [u for u in range(n) if alive[u]]
    return min(rooted_ahu(adj, c) for c in centers)


def gen_all_noniso_trees(n):
    """Independent recursive generator of all non-isomorphic free trees on n vertices."""
    # Generate all rooted trees up to size n-1 as canonical sorted tuples of subtrees.
    rooted = {1: [()]}
    for sz in range(2, n + 1):
        res = set()
        # Partition sz-1 into non-increasing part sizes
        def parts(rem, maxp, cur):
            if rem == 0:
                # Choose multisets of rooted trees for each size multiplicity
                groups = {}
                for p in cur:
                    groups[p] = groups.get(p, 0) + 1
                sizes = sorted(groups.keys(), reverse=True)

                def build(idx, acc):
                    if idx == len(sizes):
                        res.add(tuple(acc))
                        return
                    s_cur = sizes[idx]
                    k = groups[s_cur]
                    opts = rooted[s_cur]

                    def comb_wr(start, left, picked):
                        if left == 0:
                            build(idx + 1, acc + picked)
                            return
                        for j in range(start, len(opts)):
                            comb_wr(j, left - 1, picked + [opts[j]])

                    comb_wr(0, k, [])

                build(0, [])
                return
            for p in range(min(rem, maxp), 0, -1):
                cur.append(p)
                parts(rem - p, p, cur)
                cur.pop()

        parts(sz - 1, sz - 1, [])
        rooted[sz] = sorted(res)

    def to_adj(rt):
        adj = []

        def dfs(node, par):
            u = len(adj)
            adj.append([])
            if par >= 0:
                adj[u].append(par)
                adj[par].append(u)
            for child in node:
                dfs(child, u)

        dfs(rt, -1)
        return adj

    seen = set()
    trees = []
    for rt in rooted[n]:
        adj = to_adj(rt)
        can = free_tree_canonical(adj)
        if can not in seen:
            seen.add(can)
            trees.append(adj)
    return trees


def find_path(adj, src, dst):
    n = len(adj)
    parent = [-1] * n
    parent[src] = src
    q = deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            break
        for v in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                q.append(v)
    path = []
    cur = dst
    while cur != src:
        path.append(cur)
        cur = parent[cur]
    path.append(src)
    path.reverse()
    return path


def component_containing(adj, banned, target):
    seen = {banned, target}
    comp = [target]
    q = deque([target])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                comp.append(v)
                q.append(v)
    return comp


def check_lemma0_on_tree(adj):
    """Exhaustively check Lemma 0 formula on every valid swap in adj."""
    n = len(adj)
    s_vals, _, _, _, rel = tree_metrics_from_source(adj)
    checked = 0
    for a in range(n):
        for b in adj[a]:
            B_list = component_containing(adj, a, b)
            B_set = set(B_list)
            beta = len(B_list)
            alpha = n - beta
            for c in B_list:
                if c == b:
                    continue
                nadj = apply_swap(adj, a, b, c)
                assert nadj is not None
                s2, _, _, _, rel2 = tree_metrics_from_source(nadj)
                # Build path Q in B (same as in T since B doesn't contain a)
                Q = find_path(adj, b, c)
                Q_set = set(Q)
                for z in range(n):
                    if z not in Q_set:
                        assert s2[z] == s_vals[z]
                        assert rel2[z][a] == rel[z][a]
                for idx, xi in enumerate(Q):
                    Li = 0 if idx == 0 else len(component_containing(adj, xi, b)) - alpha
                    Ri = 0 if idx == len(Q) - 1 else len(component_containing(adj, xi, c))
                    assert s2[xi] == s_vals[xi] + 2 * alpha * (Ri - Li)
                    assert rel2[xi][a] == beta - Ri
                checked += 1
    return checked


def find_leaf_in(adj, subset_set, avoid):
    for v in subset_set:
        if v != avoid and len(adj[v]) == 1:
            return v
    raise AssertionError("No leaf found in component")


def proof_improving_swap(adj):
    """Exact implementation of PROOF.md Lemma 2(1) and Section 3 for n >= 8.

    Returns (label, swap=(a,b,c)) and asserts every intermediate inequality cited in PROOF.md.
    """
    n = len(adj)
    assert n >= 8
    s_vals, s_min, vmax, _, rel = tree_metrics_from_source(adj)
    m = len(vmax)

    # Lemma 2(1): m == 1
    if m == 1:
        u = vmax[0]
        comps = bfs_components_minus(adj, u)
        assert len(comps) >= 2
        comps.sort(key=len)
        sizes = [len(c) for c in comps]
        k = len(comps)
        r = []
        for c in comps:
            cs = set(c)
            nbr = [x for x in adj[u] if x in cs]
            assert len(nbr) == 1
            r.append(nbr[0])
        if k == 2:
            n1, n2 = sizes
            assert n2 >= 4
            assert len(adj[r[1]]) == 2
            w_list = [x for x in adj[r[1]] if x != u]
            assert len(w_list) == 1
            w = w_list[0]
            assert len(adj[w]) >= 2
            nadj = apply_swap(adj, u, r[1], w)
            _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
            assert vmax2 == [w]
            assert cost_strictly_less(rel2, vmax2, rel, vmax, u)
            return "L2(1)-k2", (u, r[1], w)
        else:
            # k >= 3
            K1_set = set(comps[0])
            K2_set = set(comps[1])
            n1, n2 = sizes[0], sizes[1]
            S3 = sum(sizes[2:])
            w = find_leaf_in(adj, K2_set, u)
            if n1 == 1:
                nadj = apply_swap(adj, r[0], u, w)
                s2, s2min, vmax2, _, rel2 = tree_metrics_from_source(nadj)
                # Check exact L61 formula
                cross = sum(sizes[i] * sizes[j] for i in range(2, k) for j in range(i + 1, k))
                assert s2[w] - s2[u] == 2 * n2 * (S3 - 1) + 2 * cross > 0
                assert s2[r[0]] == (n - 1) * (n - 1) > s2[u]
                assert not (set(vmax2) & (K1_set | {w}))
                assert cost_strictly_less(rel2, vmax2, rel, vmax, r[0])
                return "L2(1)-k>=3-n1=1", (r[0], u, w)
            else:
                a = find_leaf_in(adj, K1_set, u)
                b = adj[a][0]
                assert b in K1_set
                nadj2 = apply_swap(adj, a, b, w)
                s2, _, vmax2, _, rel2 = tree_metrics_from_source(nadj2)
                assert s2[u] == (n1 - 1) ** 2 + (n2 + 1) ** 2 + sum(sz * sz for sz in sizes[2:])
                assert s2[w] == (n - 2) ** 2 + 1 > (n - 3) ** 2 + 4 >= s2[u]
                for z in K1_set:
                    assert s2[z] > s2[u]
                Q2 = find_path(adj, b, w)
                bad_x = [x for x in Q2 if x in K2_set and x != w and s2[x] <= s2[u]]
                if not bad_x:
                    assert cost_strictly_less(rel2, vmax2, rel, vmax, a)
                    return "L2(1)-k>=3-n1>=2-T''", (a, b, w)
                else:
                    nadj1 = apply_swap(adj, r[0], u, w)
                    s1, _, vmax1, _, rel1 = tree_metrics_from_source(nadj1)
                    x = bad_x[0]
                    assert s1[x] < s2[x] <= s2[u]
                    for z in K1_set:
                        assert s1[z] >= (n - n1) ** 2 > s2[u]
                    # Verify BOTH the exact formula for s1[w] AND the PROOF.md L73 bound
                    assert s1[w] == n1 * n1 + (n - n1 - 1) * (n - n1 - 1)
                    l73_rhs = n2 * n2 + (n - n2 - 1) * (n - n2 - 1)
                    assert s1[w] >= l73_rhs
                    cross = sum(sizes[i] * sizes[j] for i in range(2, k) for j in range(i + 1, k))
                    assert l73_rhs - s2[u] == 2 * n1 * S3 + 2 * cross + 2 * n1 - 2 * n2 - 2
                    assert l73_rhs - s2[u] >= 2 * (n1 - 1) * (n2 + 1) > 0
                    assert not (set(vmax1) & (K1_set | {w}))
                    assert cost_strictly_less(rel1, vmax1, rel, vmax, r[0])
                    return "L2(1)-k>=3-n1>=2-T'", (r[0], u, w)

    # Lemma 2(2): collinearity of V_max
    # Find pair maximizing distance
    best_pair = None
    best_dist = -1
    for i in range(m):
        for j in range(i + 1, m):
            p = find_path(adj, vmax[i], vmax[j])
            if len(p) > best_dist:
                best_dist = len(p)
                best_pair = p
    assert set(vmax).issubset(set(best_pair)), "Lemma 2(2) violated!"
    u1 = best_pair[0]
    um = best_pair[-1]

    def side_info(u, other):
        comps = bfs_components_minus(adj, u)
        K0 = None
        Ks = []
        for c in comps:
            if other in c:
                K0 = c
            else:
                Ks.append(c)
        Ks.sort(key=len)
        alpha = n - len(K0)
        return K0, Ks, alpha

    K0_1, Ks_1, alpha_1 = side_info(u1, um)
    K0_m, Ks_m, alpha_m = side_info(um, u1)
    if alpha_1 > alpha_m:
        u1, um = um, u1
        K0_1, Ks_1, alpha_1 = side_info(u1, um)
        K0_m, Ks_m, alpha_m = side_info(um, u1)

    d1 = len(Ks_1)
    dm = len(Ks_m)
    L = n - alpha_1 - alpha_m
    assert alpha_1 <= alpha_m and L >= 0
    assert (L == 0) == (um in adj[u1])
    w0 = best_pair[1] if best_pair[0] == u1 else best_pair[-2]
    assert w0 in adj[u1] and w0 in K0_1

    # Step 1: d1 == 1
    if d1 == 1:
        assert n == 2 * alpha_1 and alpha_1 == alpha_m and L == 0 and m == 2
        assert len(adj[um]) == 2
        c_list = [x for x in adj[um] if x != u1]
        assert len(c_list) == 1
        c = c_list[0]
        nadj = apply_swap(adj, u1, um, c)
        _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
        assert vmax2 == [c]
        assert cost_strictly_less(rel2, vmax2, rel, vmax, u1)
        return "Step1-d1=1", (u1, um, c)

    # Step 2: d1 >= 2
    sizes_1 = [len(c) for c in Ks_1]
    n0 = len(K0_1)
    assert n0 * n0 > 2 * sum(sizes_1[i] * sizes_1[j] for i in range(d1) for j in range(i + 1, d1))

    def try_2abc(u, other, K0, Ks, alpha, tag_prefix):
        d = len(Ks)
        sz = [len(c) for c in Ks]
        nbrs = [[x for x in adj[u] if x in set(c)][0] for c in Ks]
        if sz[0] == 1:
            c1 = Ks[0][0]
            sw = (nbrs[1], u, c1)
            nadj = apply_swap(adj, *sw)
            _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
            assert set(vmax2) == set(vmax) - {u}
            assert cost_strictly_less(rel2, vmax2, rel, vmax, sw[0])
            return tag_prefix + "2a", sw
        if d >= 3:
            c1 = find_leaf_in(adj, set(Ks[0]), u)
            sw = (nbrs[1], u, c1)
            nadj = apply_swap(adj, *sw)
            _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
            assert set(vmax2) == set(vmax) - {u}
            assert cost_strictly_less(rel2, vmax2, rel, vmax, sw[0])
            return tag_prefix + "2b", sw
        if d == 2 and sz[1] <= 2 * sz[0]:
            a = find_leaf_in(adj, set(Ks[0]), u)
            b = adj[a][0]
            c2 = find_leaf_in(adj, set(Ks[1]), u)
            sw = (a, b, c2)
            nadj = apply_swap(adj, *sw)
            _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
            assert set(vmax2) == set(vmax) - {u}
            assert cost_strictly_less(rel2, vmax2, rel, vmax, a)
            return tag_prefix + "2c", sw
        return None

    res = try_2abc(u1, um, K0_1, Ks_1, alpha_1, "")
    if res is not None:
        return res

    # Subcase 2d: d1 == 2, n1 >= 2, n2 > 2*n1
    assert d1 == 2 and sizes_1[0] >= 2 and sizes_1[1] > 2 * sizes_1[0]
    r2 = [x for x in adj[u1] if x in set(Ks_1[1])][0]

    if m >= 3 or alpha_m > alpha_1:
        sw = (w0, u1, r2)
        nadj = apply_swap(adj, *sw)
        _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
        assert vmax2 == [r2]
        assert rel2[r2][w0] == alpha_1
        assert rel[u1][w0] == alpha_1
        assert rel[um][w0] >= alpha_m  # strictly > if w0 == um
        assert cost_strictly_less(rel2, vmax2, rel, vmax, w0)
        return "2d(i)", sw

    if L >= 1:
        assert m == 2 and alpha_m == alpha_1 and L <= alpha_1 - 2
        sw = (u1, w0, um)
        nadj = apply_swap(adj, *sw)
        _, _, vmax2, _, rel2 = tree_metrics_from_source(nadj)
        assert cost_strictly_less(rel2, vmax2, rel, vmax, u1)
        return "2d(ii)", sw

    # Case (iii): m == 2, alpha_m == alpha_1, L == 0
    assert m == 2 and alpha_m == alpha_1 and L == 0 and dm >= 2
    res_m = try_2abc(um, u1, K0_m, Ks_m, alpha_m, "sym-")
    if res_m is not None:
        return res_m

    sz_m = [len(c) for c in Ks_m]
    assert dm == 2 and sz_m[0] >= 2 and sz_m[1] > 2 * sz_m[0]
    r1p = [x for x in adj[um] if x in set(Ks_m[0])][0]
    r2p = [x for x in adj[um] if x in set(Ks_m[1])][0]
    sw1 = (u1, um, r1p)
    nadj1 = apply_swap(adj, *sw1)
    s1, _, vmax1, _, rel1 = tree_metrics_from_source(nadj1)
    if s1[r1p] < s_min:
        assert vmax1 == [r1p]
        assert cost_strictly_less(rel1, vmax1, rel, vmax, u1)
        return "2d(iii)-swap1", sw1
    sw2 = (r2p, um, r1p)
    nadj2 = apply_swap(adj, *sw2)
    s2, _, vmax2, _, rel2 = tree_metrics_from_source(nadj2)
    assert s2[r1p] == s1[r1p] + 2 * (sz_m[0] + 1) > s_min
    assert vmax2 == [u1]
    assert cost_strictly_less(rel2, vmax2, rel, vmax, r2p)
    return "2d(iii)-swap2", sw2


def make_tree_from_edges(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def attach_path(edges, next_v, parent, length):
    cur = parent
    for _ in range(length):
        v = next_v[0]
        next_v[0] += 1
        edges.append((cur, v))
        cur = v
    return cur


def attach_star(edges, next_v, parent, size):
    center = next_v[0]
    next_v[0] += 1
    edges.append((parent, center))
    for _ in range(size - 1):
        leaf = next_v[0]
        next_v[0] += 1
        edges.append((center, leaf))
    return center


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "check_ast_zero_float":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise AssertionError(f"Float literal at line {node.lineno}")
            if isinstance(node, ast.Div):
                raise AssertionError(f"Division '/' at line {node.lineno}")
            if isinstance(node, ast.Name) and node.id == "float":
                raise AssertionError(f"'float' name at line {node.lineno}")


def main():
    check_ast_zero_float(__file__)

    # 1. Exhaustive SE classification + Lemma 0 + Lemma 1 on n=3..8
    expected_counts = {3: 1, 4: 2, 5: 3, 6: 6, 7: 11, 8: 23}
    expected_ses = {3: 1, 4: 1, 5: 1, 6: 0, 7: 0, 8: 0}
    total_lem0 = 0
    for n in range(3, 9):
        trees = gen_all_noniso_trees(n)
        assert len(trees) == expected_counts[n], f"n={n}: got {len(trees)} trees"
        se_list = []
        for adj in trees:
            _, s_min, _, _, _ = tree_metrics_from_source(adj)
            # Lemma 1: 2 * s_min <= (n - 1)^2 + 1
            assert 2 * s_min <= (n - 1) * (n - 1) + 1
            total_lem0 += check_lemma0_on_tree(adj)
            ok, _ = is_se_exhaustive(adj)
            if ok:
                se_list.append(adj)
        assert len(se_list) == expected_ses[n], f"n={n}: got {len(se_list)} SEs"
        if n in (3, 4, 5):
            # Confirm unique SE is the path P_n (two leaves, rest deg 2)
            degs = sorted(len(x) for x in se_list[0])
            assert degs == [1, 1] + [2] * (n - 2)
    print(f"OK exhaustive n=3..8 (46 trees, {total_lem0} Lemma-0 swaps, SEs match P_3,P_4,P_5 only)")

    # 2. PROOF.md witness check on ALL non-isomorphic trees for n=8..12
    expected_8_12 = {8: 23, 9: 47, 10: 106, 11: 235, 12: 551}
    branch_hits = {}
    total_big = 0
    for n in range(8, 13):
        trees = gen_all_noniso_trees(n)
        assert len(trees) == expected_8_12[n], f"n={n}: got {len(trees)}"
        for adj in trees:
            _, s_min, _, _, _ = tree_metrics_from_source(adj)
            assert 2 * s_min <= (n - 1) * (n - 1) + 1
            tag, _ = proof_improving_swap(adj)
            branch_hits[tag] = branch_hits.get(tag, 0) + 1
            total_big += 1
    print(f"OK PROOF.md witness verified on all {total_big} trees n=8..12; branches={sorted(branch_hits.items())}")

    # 3. KSS L878-890 gap witness: n=37, K1=K_{1,11}, K2=P_{12}, K3=P_{12}
    nv = [1]
    edges = []
    r1 = attach_star(edges, nv, 0, 12)
    attach_path(edges, nv, 0, 12)
    w2 = attach_path(edges, nv, 0, 12)
    assert nv[0] == 37
    adj37 = make_tree_from_edges(37, edges)
    _, _, vmax37, _, rel37 = tree_metrics_from_source(adj37)
    assert vmax37 == [0]
    assert rel37[0][r1] == 25
    adj37_kss = apply_swap(adj37, r1, 0, w2)
    _, _, vmax37p, _, rel37p = tree_metrics_from_source(adj37_kss)
    assert vmax37p == [r1]
    assert rel37p[r1][r1] == 36
    tag37, _ = proof_improving_swap(adj37)
    print(f"OK KSS gap witness (n=37): V'_max={{r1}}, cost 25->36; PROOF.md tag={tag37}")

    # 4. Adversarial trees hitting rarer branches:
    # (a) L2(1)-k>=3-n1>=2-T' (need x in Q2 with s''(x) <= s''(u))
    # Try n1=10, n2=10, n3=10, K1=K_{1,9}, K2=P_{10}, K3=P_{10} -> no, try K1=P_{10} or K1=star, K2=path with heavy tail
    nv = [1]
    e = []
    attach_star(e, nv, 0, 2)
    attach_path(e, nv, 0, 20)
    attach_path(e, nv, 0, 20)
    adj_t = make_tree_from_edges(nv[0], e)
    tag_a, _ = proof_improving_swap(adj_t)
    # Try n1=4, n2=5, n3=5, K1=P4, K2=P5, K3=P5
    found_tprime = False
    for n1 in (2, 3, 4, 5, 6):
        for n2 in (n1, n1 + 1, n1 + 2):
            for k1_star in (True, False):
                for k2_leaf_heavy in (0, 1, 2):
                    nv = [1]
                    e = []
                    if k1_star:
                        attach_star(e, nv, 0, n1)
                    else:
                        attach_path(e, nv, 0, n1)
                    # K2: r2 -> mid (with k2_leaf_heavy leaves) -> rest path
                    r2 = nv[0]; nv[0] += 1; e.append((0, r2))
                    for _ in range(k2_leaf_heavy):
                        lf = nv[0]; nv[0] += 1; e.append((r2, lf))
                    rem = n2 - 1 - k2_leaf_heavy
                    if rem > 0:
                        attach_path(e, nv, r2, rem)
                    attach_path(e, nv, 0, n2)
                    adj_cand = make_tree_from_edges(nv[0], e)
                    _, _, vm, _, _ = tree_metrics_from_source(adj_cand)
                    if nv[0] >= 8 and vm == [0]:
                        tg, _ = proof_improving_swap(adj_cand)
                        if tg == "L2(1)-k>=3-n1>=2-T'":
                            found_tprime = True
                            print(f"  hit L2(1)-k>=3-n1>=2-T' at n={nv[0]} (n1={n1}, n2={n2}, k1_star={k1_star})")
                            break
                if found_tprime:
                    break
            if found_tprime:
                break
        if found_tprime:
            break

    # (b) Construct 2d(i) with w0 = u_m (m=2, L=0, alpha_m > alpha_1)
    # u1: K1=P2 (4), K2=P5 (25) => alpha_1=8, s(0)=100+29=129; um: K1'=P1 (1), K2'=P8 (64) => alpha_m=10, s(1)=64+65=129
    nv = [2]
    e = [(0, 1)]
    attach_path(e, nv, 0, 2)
    attach_path(e, nv, 0, 5)
    attach_path(e, nv, 1, 8)
    attach_path(e, nv, 1, 1)
    adj_2di_adj = make_tree_from_edges(nv[0], e)
    _, _, vm, _, _ = tree_metrics_from_source(adj_2di_adj)
    assert vm == [0, 1], f"Expected [0, 1], got {vm}"
    tg, _ = proof_improving_swap(adj_2di_adj)
    assert tg == "2d(i)"
    print(f"OK 2d(i) with w0=um (n={nv[0]}, m=2, L=0, alpha_1=8, alpha_m=10): tag={tg}")

    # (c) Construct 2d(ii) (m=2, alpha_1=alpha_m, L>=1)
    # K1=P2, K2=P5 (alpha=8), L=1: n=17, n0=9, s(0)=s(1)=81+29=110; s(2)=64+64=128 > 110
    nv = [3]
    e = [(0, 2), (2, 1)]
    attach_path(e, nv, 0, 2)
    attach_path(e, nv, 0, 5)
    attach_path(e, nv, 1, 2)
    attach_path(e, nv, 1, 5)
    adj_2dii = make_tree_from_edges(nv[0], e)
    _, _, vm, _, _ = tree_metrics_from_source(adj_2dii)
    assert vm == [0, 1], f"Expected [0, 1], got {vm}"
    tg, _ = proof_improving_swap(adj_2dii)
    assert tg == "2d(ii)"
    print(f"OK 2d(ii) (n={nv[0]}, m=2, alpha=8, L=1): tag={tg}")

    # (d) Construct 2d(iii)-swap1 AND 2d(iii)-swap2 (m=2, alpha_1=alpha_m, L=0, d1=dm=2, n2>2n1, n2'>2n1')
    # u1: K1=P2, K2=P5; um: K1'=P2, K2'=P5 => alpha=8, s(0)=s(1)=93; s_{T1}(r1')=64+36+1=101 >= 93 => swap2!
    nv = [2]
    e = [(0, 1)]
    attach_path(e, nv, 0, 2)
    attach_path(e, nv, 0, 5)
    attach_path(e, nv, 1, 2)
    attach_path(e, nv, 1, 5)
    adj_sw2 = make_tree_from_edges(nv[0], e)
    _, _, vm, _, _ = tree_metrics_from_source(adj_sw2)
    assert vm == [0, 1], f"Expected [0, 1], got {vm}"
    tg, _ = proof_improving_swap(adj_sw2)
    assert tg == "2d(iii)-swap2", f"Expected 2d(iii)-swap2, got {tg}"
    print(f"OK 2d(iii)-swap2 (n={nv[0]}, alpha=8, n1'=2, n2'=5, K1'=P2): tag={tg}")

    # Swap 1: need s_{T1}(r1') = alpha^2 + (n2'+1)^2 + s_{K1'}(r1') < alpha^2 + (n1')^2 + (n2')^2
    # i.e. 2*n2' + 1 + s_{K1'}(r1') < (n1')^2. Take n1'=12 (star => s=11), n2'=25 (path), alpha=38: 51+11=62 < 144!
    nv = [2]
    e = [(0, 1)]
    attach_star(e, nv, 0, 12)
    attach_path(e, nv, 0, 25)
    attach_star(e, nv, 1, 12)
    attach_path(e, nv, 1, 25)
    adj_sw1 = make_tree_from_edges(nv[0], e)
    _, _, vm, _, _ = tree_metrics_from_source(adj_sw1)
    assert vm == [0, 1], f"Expected [0, 1], got {vm}"
    tg, _ = proof_improving_swap(adj_sw1)
    assert tg == "2d(iii)-swap1", f"Expected 2d(iii)-swap1, got {tg}"
    print(f"OK 2d(iii)-swap1 (n={nv[0]}, alpha=38, n1'=12, n2'=25, K1'=K_{{1,11}}): tag={tg}")

    # (e) Construct 2b (d1>=3, n1>=2, m=2)
    nv = [2]
    e = [(0, 1)]
    for _ in range(3):
        attach_path(e, nv, 0, 2)
        attach_path(e, nv, 1, 2)
    adj_2b = make_tree_from_edges(nv[0], e)
    _, _, vm, _, _ = tree_metrics_from_source(adj_2b)
    assert vm == [0, 1]
    tg, _ = proof_improving_swap(adj_2b)
    assert tg == "2b"
    print(f"OK 2b (n={nv[0]}, d1=3, n1=2): tag={tg}")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
