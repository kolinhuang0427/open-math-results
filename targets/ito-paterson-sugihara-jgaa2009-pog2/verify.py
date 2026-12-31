import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.LShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
    )
    allowed_augops = (ast.Add, ast.Sub, ast.Mult, ast.BitXor)
    allowed_unops = (ast.USub, ast.Not)
    banned_names = {
        "eval", "exec", "compile", "pow", "float", "complex",
        "__import__", "random", "subprocess", "socket", "urllib", "http",
    }
    imports = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_attr = 0
    bad_names = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    bad_names += 1
        elif isinstance(node, ast.ImportFrom):
            bad_names += 1
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_augops):
                raise AssertionError("Disallowed AugOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
            if not isinstance(node.op, allowed_unops):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                fconsts += 1
            elif type(node.value).__name__ == "complex":
                cconsts += 1
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                bad_names += 1
            if node.id == "open":
                open_calls += 1
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_names:
                bad_attr += 1
    assert fconsts == 0 and cconsts == 0 and bad_attr == 0 and bad_names == 0
    assert open_calls == 1
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " cconsts=" + str(cconsts)
        + " open_calls=" + str(open_calls)
        + " bad_attr=" + str(bad_attr)
        + " bad_names=" + str(bad_names)
    )


def build_tk(k, positive_weights):
    # Vertex indices: 0=m, 1=x, 2=y, 3=w,
    # 4..4+2k-1 = X = {x_1..x_{2k}},
    # 4+2k..4+4k+1 = A = {a_1..a_{2k+2}}.
    n = 4 * k + 6
    if positive_weights:
        big_m = 24 * k * k + 20 * k + 10
        edges = [
            (0, 1, big_m),
            (0, 2, big_m + 2),
            (0, 3, big_m - 2),
        ]
        for i in range(2 * k):
            edges.append((1, 4 + i, 2 * big_m + 3))
        for j in range(2 * k + 2):
            edges.append((3, 4 + 2 * k + j, 1))
    else:
        big_m = 0
        edges = [(0, 1, 1), (0, 2, 1), (0, 3, 1)]
        for i in range(2 * k):
            edges.append((1, 4 + i, 2))
        for j in range(2 * k + 2):
            edges.append((3, 4 + 2 * k + j, 0))
    return n, edges, big_m


def check_tree_and_distances(n, edges, positive_weights):
    assert len(edges) == n - 1
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        if positive_weights:
            assert w > 0
        else:
            assert w >= 0
        adj[u].append((v, w))
        adj[v].append((u, w))
    seen = [False] * n
    stack = [0]
    seen[0] = True
    count = 1
    while stack:
        u = stack.pop()
        for v, _ in adj[u]:
            if not seen[v]:
                seen[v] = True
                count += 1
                stack.append(v)
    assert count == n
    dist = [[0] * n for _ in range(n)]
    for s in range(n):
        st = [(s, -1, 0)]
        while st:
            u, parent, d = st.pop()
            dist[s][u] = d
            for v, w in adj[u]:
                if v != parent:
                    st.append((v, u, d + w))
    return dist


def check_k2_cut_profit_equals_dist(n, edges, dist):
    # Direct verification from unit-capacity edge-connectivity definition:
    # for every pair S = {s, t}, a vertex v is covered iff no single edge
    # separates v from S, and an edge uv is covered iff both u and v are covered.
    adj = [[] for _ in range(n)]
    for idx, (u, v, _) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    # Precompute bipartition mask for removing each single edge
    side_a = []
    for drop_idx in range(len(edges)):
        start = edges[drop_idx][0]
        seen = 0
        st = [start]
        seen = seen | (1 << start)
        while st:
            u = st.pop()
            for v, eidx in adj[u]:
                if eidx != drop_idx and not (seen & (1 << v)):
                    seen = seen | (1 << v)
                    st.append(v)
        side_a.append(seen)
    all_mask = (1 << n) - 1
    for s in range(n):
        for t in range(s + 1, n):
            covered = all_mask
            sb = 1 << s
            tb = 1 << t
            for mask_a in side_a:
                s_in = bool(mask_a & sb)
                t_in = bool(mask_a & tb)
                if s_in and t_in:
                    covered = covered & mask_a
                elif (not s_in) and (not t_in):
                    covered = covered & (all_mask ^ mask_a)
            profit = 0
            for u, v, w in edges:
                if (covered & (1 << u)) and (covered & (1 << v)):
                    profit += w
            assert profit == dist[s][t]


def bitcount(x):
    c = 0
    while x:
        x = x & (x - 1)
        c += 1
    return c


def max_matching_p(dist, p):
    n = len(dist)
    memo = {}

    def dp(mask, rem):
        if rem == 0:
            return 0
        key = (mask, rem)
        if key in memo:
            return memo[key]
        if bitcount(mask) < 2 * rem:
            memo[key] = -1000000000000
            return memo[key]
        lsb = mask & (-mask)
        u = lsb.bit_length() - 1
        m1 = mask ^ lsb
        best = dp(m1, rem)
        rest = m1
        while rest:
            vsb = rest & (-rest)
            v = vsb.bit_length() - 1
            cand = dist[u][v] + dp(m1 ^ vsb, rem - 1)
            if cand > best:
                best = cand
            rest ^= vsb
        memo[key] = best
        return best

    return dp((1 << n) - 1, p)


def all_ties_greedy_bounds(dist, p):
    n = len(dist)
    memo = {}

    def dp(mask, rem):
        if rem == 0:
            return (0, 0)
        key = (mask, rem)
        if key in memo:
            return memo[key]
        free = []
        for i in range(n):
            if mask & (1 << i):
                free.append(i)
        mx = -1
        pairs = []
        flen = len(free)
        for i in range(flen):
            u = free[i]
            for j in range(i + 1, flen):
                v = free[j]
                d = dist[u][v]
                if d > mx:
                    mx = d
                    pairs = [(u, v)]
                elif d == mx:
                    pairs.append((u, v))
        lo = 1000000000000
        hi = -1000000000000
        for u, v in pairs:
            sub_lo, sub_hi = dp(mask ^ (1 << u) ^ (1 << v), rem - 1)
            if mx + sub_lo < lo:
                lo = mx + sub_lo
            if mx + sub_hi > hi:
                hi = mx + sub_hi
        memo[key] = (lo, hi)
        return memo[key]

    return dp((1 << n) - 1, p)


def verify_explicit_greedy_tk(dist, k, p):
    n = len(dist)
    free = set(range(n))
    seq = []
    for i in range(k):
        seq.append((4 + 2 * i, 4 + 2 * i + 1))
    seq.append((1, 2))
    seq.append((0, 3))
    rem_pairs = p - k - 2
    for r in range(rem_pairs):
        seq.append((4 + 2 * k + 2 * r, 4 + 2 * k + 2 * r + 1))
    assert len(seq) == p
    total = 0
    for u, v in seq:
        assert u in free and v in free and u != v
        mx = -1
        fl = sorted(free)
        for i in range(len(fl)):
            for j in range(i + 1, len(fl)):
                d = dist[fl[i]][fl[j]]
                if d > mx:
                    mx = d
        assert dist[u][v] == mx
        total += dist[u][v]
        free.remove(u)
        free.remove(v)
    return total


def verify_witness_opt(dist, k, p):
    pairs = []
    for i in range(2 * k):
        pairs.append((4 + i, 4 + 2 * k + i))
    pairs.append((1, 4 + 4 * k))
    pairs.append((2, 4 + 4 * k + 1))
    if p == 2 * k + 3:
        pairs.append((0, 3))
    assert len(pairs) == p
    used = set()
    total = 0
    for u, v in pairs:
        assert u not in used and v not in used and u != v
        used.add(u)
        used.add(v)
        total += dist[u][v]
    return total


def verify_pos_all_greedy_structure(dist, k, big_m):
    x_set = set(range(4, 4 + 2 * k))
    a_set = set(range(4 + 2 * k, 4 + 4 * k + 2))
    max_x = 4 * big_m + 6
    n = len(dist)
    for u in range(n):
        for v in range(u + 1, n):
            d = dist[u][v]
            if u in x_set and v in x_set:
                assert d == max_x
            else:
                assert d < max_x
    stage2 = {0, 1, 2, 3} | a_set
    max_2 = 2 * big_m + 2
    for u in stage2:
        for v in stage2:
            if u >= v:
                continue
            d = dist[u][v]
            if u == 1 and v == 2:
                assert d == max_2
            else:
                assert d < max_2
    stage3 = {0, 3} | a_set
    max_3 = big_m - 1
    for u in stage3:
        for v in stage3:
            if u >= v:
                continue
            d = dist[u][v]
            if u == 0 and v in a_set:
                assert d == max_3
            else:
                assert d < max_3
    for u in a_set:
        assert dist[3][u] == 1
        for v in a_set:
            if u < v:
                assert dist[u][v] == 2


def main():
    ast_self_audit(sys.argv[0])

    # 1. Exact tree, direct k=2 edge-connectivity cut check, and exact bitmask DP
    n1, e1, _ = build_tk(1, False)
    d1 = check_tree_and_distances(n1, e1, False)
    check_k2_cut_profit_equals_dist(n1, e1, d1)
    opt_p4 = max_matching_p(d1, 4)
    grd_p4_lo, _ = all_ties_greedy_bounds(d1, 4)
    assert opt_p4 == 12 and grd_p4_lo == 7 and opt_p4 * 3 > grd_p4_lo * 5
    opt_p5 = max_matching_p(d1, 5)
    grd_p5_lo, _ = all_ties_greedy_bounds(d1, 5)
    assert opt_p5 == 13 and grd_p5_lo == 7 and opt_p5 * 5 > grd_p5_lo * 9

    n1p, e1p, m1 = build_tk(1, True)
    d1p = check_tree_and_distances(n1p, e1p, True)
    check_k2_cut_profit_equals_dist(n1p, e1p, d1p)
    opt_p4p = max_matching_p(d1p, 4)
    g4p_lo, g4p_hi = all_ties_greedy_bounds(d1p, 4)
    assert opt_p4p == 12 * m1 + 4 and g4p_lo == 7 * m1 + 9 and g4p_hi == g4p_lo
    assert opt_p4p * 3 > g4p_hi * 5
    opt_p5p = max_matching_p(d1p, 5)
    g5p_lo, g5p_hi = all_ties_greedy_bounds(d1p, 5)
    assert opt_p5p == 13 * m1 + 2 and g5p_lo == 7 * m1 + 10 and g5p_hi == g5p_lo
    assert opt_p5p * 5 > g5p_hi * 9

    n2, e2, _ = build_tk(2, False)
    d2 = check_tree_and_distances(n2, e2, False)
    check_k2_cut_profit_equals_dist(n2, e2, d2)
    opt_p6 = max_matching_p(d2, 6)
    opt_p7 = max_matching_p(d2, 7)
    assert opt_p6 == 20 and opt_p7 == 21
    g6 = verify_explicit_greedy_tk(d2, 2, 6)
    g7 = verify_explicit_greedy_tk(d2, 2, 7)
    assert g6 == 11 and g7 == 11
    assert opt_p6 * 5 > g6 * 9 and opt_p7 * 7 > g7 * 13

    # 2. Full distance-matrix and step-by-step verification for k=1..20 (p=4..43)
    for k in range(1, 21):
        n, e, _ = build_tk(k, False)
        d = check_tree_and_distances(n, e, False)
        for p in (2 * k + 2, 2 * k + 3):
            assert n >= 2 * p
            opt = verify_witness_opt(d, k, p)
            grd = verify_explicit_greedy_tk(d, k, p)
            assert grd == 4 * k + 3
            if p == 2 * k + 2:
                assert opt == 4 * p - 4 and grd == 2 * p - 1
                assert opt * (p - 1) - grd * (2 * p - 3) == 1
            else:
                assert opt == 4 * p - 7 and grd == 2 * p - 3
                assert opt * p - grd * (2 * p - 1) == p - 3

        np, ep, big_m = build_tk(k, True)
        dp = check_tree_and_distances(np, ep, True)
        verify_pos_all_greedy_structure(dp, k, big_m)
        for p in (2 * k + 2, 2 * k + 3):
            opt = verify_witness_opt(dp, k, p)
            if p == 2 * k + 2:
                grd = (4 * k + 3) * big_m + 8 * k + 1
                assert opt == (8 * k + 4) * big_m + 4 * k
                margin = opt * (p - 1) - grd * (2 * p - 3)
                assert margin == big_m - (24 * k * k + 8 * k + 1)
                assert margin == 12 * k + 9 and margin > 0
            else:
                grd = (4 * k + 3) * big_m + 8 * k + 2
                assert opt == (8 * k + 5) * big_m + 4 * k - 2
                margin = opt * p - grd * (2 * p - 1)
                assert margin == 2 * k * big_m - (24 * k * k + 40 * k + 16)
                assert margin == 48 * k * k * k + 16 * k * k - 20 * k - 16 and margin > 0

    # 3. Closed-form polynomial identities for k=1..50 (p=4..103)
    for k in range(1, 51):
        pe = 2 * k + 2
        po = 2 * k + 3
        assert (4 * pe - 4) * (pe - 1) - (2 * pe - 1) * (2 * pe - 3) == 1
        assert (4 * po - 7) * po - (2 * po - 3) * (2 * po - 1) == po - 3
        big_m = 24 * k * k + 20 * k + 10
        assert (2 * k + 1) * ((8 * k + 4) * big_m + 4 * k) - (4 * k + 1) * ((4 * k + 3) * big_m + 8 * k + 1) == 12 * k + 9
        odd_m = (2 * k + 3) * ((8 * k + 5) * big_m + 4 * k - 2) - (4 * k + 5) * ((4 * k + 3) * big_m + 8 * k + 2)
        assert odd_m == 48 * k * k * k + 16 * k * k - 20 * k - 16 and odd_m > 0

    print(
        "IPS09_POG2_VERIFY_OK"
        + " cut_eq_dist=T1,T1pos,T2"
        + " T1_p4=" + str(opt_p4) + "/" + str(grd_p4_lo) + ">5/3"
        + " T1_p5=" + str(opt_p5) + "/" + str(grd_p5_lo) + ">9/5"
        + " T1pos_M=" + str(m1) + "_p4=" + str(opt_p4p) + "/" + str(g4p_lo) + "==" + str(g4p_hi)
        + "_p5=" + str(opt_p5p) + "/" + str(g5p_lo) + "==" + str(g5p_hi)
        + " T2_p6=" + str(opt_p6) + "/" + str(g6) + "_p7=" + str(opt_p7) + "/" + str(g7)
        + " full_k=1..20(p=4..43) poly_k=1..50(p=4..103) ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
