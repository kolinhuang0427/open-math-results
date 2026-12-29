"""Exact zero-float verification of the proof in PROOF.md:
Every finite simple (K4, K4-, butterfly)-free graph G with Delta(G) <= 4
is partitionable into B (Delta(G[B]) <= 1, hence P3-free) and R (K3-free).

Uses only exact integer arithmetic (no float, no /, //, **, %).
"""

import ast
import random
import sys


def check_ast_clean(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append((node.lineno, type(node).__name__))
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append((node.lineno, "float"))
    return bad


def make_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            raise ValueError("Invalid edge")
        adj[u].add(v)
        adj[v].add(u)
    return adj


def max_degree(adj):
    if not adj:
        return 0
    return max(len(nb) for nb in adj)


def find_triangles(adj):
    n = len(adj)
    tris = []
    for a in range(n):
        for b in adj[a]:
            if b <= a:
                continue
            common = adj[a] & adj[b]
            for c in common:
                if c > b:
                    tris.append((a, b, c))
    return tris


def has_induced_k4(adj):
    n = len(adj)
    for a in range(n):
        nb_a = [x for x in adj[a] if x > a]
        for i in range(len(nb_a)):
            b = nb_a[i]
            for j in range(i + 1, len(nb_a)):
                c = nb_a[j]
                if c not in adj[b]:
                    continue
                for k in range(j + 1, len(nb_a)):
                    d = nb_a[k]
                    if d in adj[b] and d in adj[c]:
                        return True
    return False


def has_induced_k4_minus(adj):
    n = len(adj)
    for a in range(n):
        for b in adj[a]:
            if b <= a:
                continue
            common = sorted(adj[a] & adj[b])
            for i in range(len(common)):
                c = common[i]
                for j in range(i + 1, len(common)):
                    d = common[j]
                    if d not in adj[c]:
                        return True
    return False


def has_induced_butterfly(adj):
    # Two triangles (a, b, c) and (a, d, e) with no edges between {b,c} and {d,e}.
    n = len(adj)
    for a in range(n):
        nb = sorted(adj[a])
        pairs = []
        for i in range(len(nb)):
            u = nb[i]
            for j in range(i + 1, len(nb)):
                v = nb[j]
                if v in adj[u]:
                    pairs.append((u, v))
        for i in range(len(pairs)):
            b, c = pairs[i]
            for j in range(i + 1, len(pairs)):
                d, e = pairs[j]
                if d == b or d == c or e == b or e == c:
                    continue
                if (
                    d not in adj[b]
                    and e not in adj[b]
                    and d not in adj[c]
                    and e not in adj[c]
                ):
                    return True
    return False


def has_c4_induced(adj):
    n = len(adj)
    for a in range(n):
        for c in range(a + 1, n):
            if c in adj[a]:
                continue
            common = sorted(adj[a] & adj[c])
            for i in range(len(common)):
                b = common[i]
                for j in range(i + 1, len(common)):
                    d = common[j]
                    if d not in adj[b]:
                        return True
    return False


def is_in_target_class(adj):
    return (
        max_degree(adj) <= 4
        and not has_induced_k4(adj)
        and not has_induced_k4_minus(adj)
        and not has_induced_butterfly(adj)
    )


def is_3_colorable(adj):
    n = len(adj)
    color = [-1] * n
    order = sorted(range(n), key=lambda v: -len(adj[v]))

    def backtrack(idx):
        if idx == n:
            return True
        v = order[idx]
        used = {color[u] for u in adj[v] if color[u] != -1}
        for c in (0, 1, 2):
            if c not in used:
                color[v] = c
                if backtrack(idx + 1):
                    return True
                color[v] = -1
        return False

    return backtrack(0)


def is_even(k):
    while k >= 2:
        k -= 2
    return k == 0


def order_component(comp_verts, hp_adj):
    # Every component of a graph with max degree <= 2 is a path or cycle.
    if len(comp_verts) == 1:
        return list(comp_verts), False
    endpoints = [v for v in comp_verts if len(hp_adj[v]) == 1]
    if endpoints:
        start = endpoints[0]
        is_cycle = False
    else:
        start = comp_verts[0]
        is_cycle = True
    seq = [start]
    prev = -1
    cur = start
    while True:
        nxt_cands = [w for w in hp_adj[cur] if w != prev]
        if not nxt_cands:
            break
        nxt = nxt_cands[0]
        if nxt == start:
            break
        seq.append(nxt)
        prev = cur
        cur = nxt
    if len(seq) != len(comp_verts):
        raise AssertionError("Component walk missed vertices")
    for idx in range(len(seq) - 1):
        if seq[idx + 1] not in hp_adj[seq[idx]]:
            raise AssertionError("Consecutive vertices not adjacent in H'")
    if is_cycle and seq[0] not in hp_adj[seq[-1]]:
        raise AssertionError("Cycle closing edge missing in H'")
    return seq, is_cycle


def construct_partition(adj, check_all_hall=False):
    n = len(adj)
    if not is_in_target_class(adj):
        raise AssertionError("Input graph not in (K4, K4-, butterfly)-free, Delta<=4")

    tris = find_triangles(adj)
    m = len(tris)

    # Step 1: check triangles pairwise vertex-disjoint.
    seen_in_tri = {}
    for ti, tri in enumerate(tris):
        for v in tri:
            if v in seen_in_tri:
                raise AssertionError("Triangles not vertex-disjoint")
            seen_in_tri[v] = ti

    if m == 0:
        B = set()
        R = set(range(n))
        verify_partition(adj, B, R)
        return B, R, {"m": 0, "s": 0, "hall_checked": True}

    # Step 2: construct H' on U = union(tris) removing intra-triangle edges.
    U = sorted(seen_in_tri.keys())
    hp_adj = {v: set() for v in U}
    for u in U:
        tu = seen_in_tri[u]
        for v in adj[u]:
            if v in seen_in_tri and seen_in_tri[v] != tu:
                hp_adj[u].add(v)
        if len(hp_adj[u]) > 2:
            raise AssertionError("Delta(H') > 2")

    # Step 3: decompose each component of H' into connected parts of size 1, 2, or 3.
    visited = set()
    parts = []
    for u in U:
        if u in visited:
            continue
        # BFS/DFS for component
        stack = [u]
        comp = []
        visited.add(u)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in hp_adj[x]:
                if y not in visited:
                    visited.add(y)
                    stack.append(y)
        seq, _ = order_component(comp, hp_adj)
        length = len(seq)
        if length == 1:
            parts.append((seq[0],))
        elif is_even(length):
            idx = 0
            while idx < length:
                parts.append((seq[idx], seq[idx + 1]))
                idx += 2
        else:
            parts.append((seq[0], seq[1], seq[2]))
            idx = 3
            while idx < length:
                parts.append((seq[idx], seq[idx + 1]))
                idx += 2

    # Check partition properties of Q.
    vert_to_part = {}
    for qi, Q in enumerate(parts):
        if len(Q) < 1 or len(Q) > 3:
            raise AssertionError("Part size outside {1,2,3}")
        for v in Q:
            if v in vert_to_part:
                raise AssertionError("Parts overlap")
            vert_to_part[v] = qi
        if len(Q) == 1:
            if len(hp_adj[Q[0]]) != 0:
                raise AssertionError("Size-1 part is not isolated in H'")
        else:
            qset = set(Q)
            for v in Q:
                if not (hp_adj[v] & qset):
                    raise AssertionError("Vertex in part of size>=2 lacks neighbor in part")
    if len(vert_to_part) != len(U):
        raise AssertionError("Parts do not cover U")

    # Step 4: simple bipartite graph F = (T, Q).
    s = len(parts)
    bipartite = [sorted({vert_to_part[v] for v in tris[ti]}) for ti in range(m)]

    hall_checked = False
    if check_all_hall and m <= 10:
        hall_checked = True
        total_masks = 1 << m
        for mask in range(total_masks):
            cnt_s = 0
            nbrs = set()
            for ti in range(m):
                if (mask >> ti) & 1:
                    cnt_s += 1
                    nbrs.update(bipartite[ti])
            if len(nbrs) < cnt_s:
                raise AssertionError("Hall condition violated")

    # Maximum bipartite matching via Kuhn's augmenting paths.
    match_q = [-1] * s
    match_t = [-1] * m

    def dfs(ti, seen_q):
        for qi in bipartite[ti]:
            if seen_q[qi]:
                continue
            seen_q[qi] = True
            if match_q[qi] == -1 or dfs(match_q[qi], seen_q):
                match_q[qi] = ti
                match_t[ti] = qi
                return True
        return False

    for ti in range(m):
        seen_q = [False] * s
        if not dfs(ti, seen_q):
            raise AssertionError("Matching failed to saturate T")

    # Step 5: pick b_i in T_i cap Q_{match_t[i]}.
    B = set()
    for ti in range(m):
        qi = match_t[ti]
        qset = set(parts[qi])
        picked = None
        for v in tris[ti]:
            if v in qset:
                picked = v
                break
        if picked is None:
            raise AssertionError("Matched pair has empty intersection")
        B.add(picked)
    R = set(range(n)) - B

    # Check exact sizes |B cap T_i| == 1 and |B cap Q_j| <= 1.
    for ti in range(m):
        if len(B & set(tris[ti])) != 1:
            raise AssertionError("|B cap T_i| != 1")
    for qi in range(s):
        if len(B & set(parts[qi])) > 1:
            raise AssertionError("|B cap Q_j| > 1")

    verify_partition(adj, B, R)
    return B, R, {"m": m, "s": s, "hall_checked": hall_checked}


def verify_partition(adj, B, R):
    n = len(adj)
    if B & R:
        raise AssertionError("B and R overlap")
    if (B | R) != set(range(n)):
        raise AssertionError("B union R != V")
    # Check Delta(G[B]) <= 1 (implies P3-free, disjoint union of K1 and K2).
    for u in B:
        deg_b = len(adj[u] & B)
        if deg_b > 1:
            raise AssertionError("Delta(G[B]) > 1")
    # Check G[R] is K3-free.
    for a in R:
        nb_a = adj[a] & R
        for b in nb_a:
            if b <= a:
                continue
            if adj[b] & nb_a:
                raise AssertionError("Triangle found in G[R]")


def build_from_triangles_and_hp(m, hp_edges, extra_n=0, extra_edges=()):
    # Triangles on 3*i, 3*i+1, 3*i+2; extra vertices on 3*m .. 3*m+extra_n-1.
    n = 3 * m + extra_n
    edges = []
    for i in range(m):
        a, b, c = 3 * i, 3 * i + 1, 3 * i + 2
        edges.extend([(a, b), (b, c), (a, c)])
    edges.extend(hp_edges)
    edges.extend(extra_edges)
    return make_adj(n, edges)


def test_predicates():
    # K4
    assert has_induced_k4(make_adj(4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]))
    # K4-
    assert has_induced_k4_minus(make_adj(4, [(0,1),(0,2),(0,3),(1,2),(1,3)]))
    assert not has_induced_k4(make_adj(4, [(0,1),(0,2),(0,3),(1,2),(1,3)]))
    # butterfly
    assert has_induced_butterfly(make_adj(5, [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)]))
    assert not has_induced_k4_minus(make_adj(5, [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)]))
    # C4
    assert has_c4_induced(make_adj(4, [(0,1),(1,2),(2,3),(3,0)]))
    # verify_partition rejects P3 in B and K3 in R
    p3 = make_adj(3, [(0,1),(1,2)])
    rejected_p3 = False
    try:
        verify_partition(p3, {0,1,2}, set())
    except AssertionError:
        rejected_p3 = True
    assert rejected_p3
    k3 = make_adj(3, [(0,1),(1,2),(0,2)])
    rejected_k3 = False
    try:
        verify_partition(k3, set(), {0,1,2})
    except AssertionError:
        rejected_k3 = True
    assert rejected_k3
    print("TEST 1 (predicate self-tests): PASS")


def test_structured_cases():
    # 1. Empty graph and triangle-free graphs
    for n, edges in [(0, []), (1, []), (5, [(0,1),(1,2),(2,3),(3,4),(4,0)])]:
        adj = make_adj(n, edges)
        construct_partition(adj, check_all_hall=True)

    # 2. Isolated triangles (all parts size 1)
    construct_partition(build_from_triangles_and_hp(3, []), check_all_hall=True)

    # 3. Single path P_l on distinct triangles (l = 1..9), plus remaining isolated vertices
    for l in range(1, 10):
        hp = [(3 * i, 3 * (i + 1)) for i in range(l - 1)]
        construct_partition(build_from_triangles_and_hp(l, hp), check_all_hall=True)

    # 4. Single cycle C_l (l = 4..12) on distinct triangles, plus a 3-cycle-free check
    for l in range(4, 13):
        hp = [(3 * i, 3 * (i + 1)) for i in range(l - 1)] + [(3 * (l - 1), 0)]
        construct_partition(build_from_triangles_and_hp(l, hp), check_all_hall=(l <= 10))

    # 5. Non-3-colorable (K4, K4-, butterfly)-free graph with Delta=4:
    #    4 triangles T0={0,1,2}, T1={3,4,5}, T2={6,7,8}, T3={9,10,11}
    #    with H' = C4 U C8:
    c4c8_edges = [
        (7, 10), (10, 0), (0, 4), (4, 7),
        (9, 6), (6, 3), (3, 1), (1, 11), (11, 8), (8, 5), (5, 2), (2, 9),
    ]
    g_ex = build_from_triangles_and_hp(4, c4c8_edges)
    assert is_in_target_class(g_ex)
    assert max_degree(g_ex) == 4
    assert not is_3_colorable(g_ex)
    B, R, _ = construct_partition(g_ex, check_all_hall=True)
    print(
        "TEST 2 (structured + non-3-colorable 4tri_C4C8): PASS"
        f" (c4_free={not has_c4_induced(g_ex)}, |B|={len(B)}, |R|={len(R)}, 3col=False)"
    )


def test_random_graphs():
    rng = random.Random(151202207)
    tested_total = 0
    tested_c4free = 0
    tested_hall_all = 0
    tested_with_extra = 0

    for m in range(1, 16):
        trials = 25 if m <= 10 else 15
        for trial in range(trials):
            # Generate random H' (Delta <= 2) between disjoint triangles T_0..T_{m-1}
            # keeping G (K4, K4-, butterfly)-free and Delta <= 4.
            hp_edges = []
            extra_n = 0 if is_even(trial) else rng.randint(1, 6)
            n = 3 * m + extra_n
            adj = build_from_triangles_and_hp(m, [], extra_n=extra_n)
            tri_id = {}
            for i in range(m):
                tri_id[3 * i] = i
                tri_id[3 * i + 1] = i
                tri_id[3 * i + 2] = i
            # Try adding random edges preserving Delta <= 4, no triangles outside T_i
            # (which guarantees K4-, K4, butterfly-free!).
            attempts = 4 * n
            for _ in range(attempts):
                u = rng.randrange(n)
                v = rng.randrange(n)
                if u == v or v in adj[u]:
                    continue
                if len(adj[u]) >= 4 or len(adj[v]) >= 4:
                    continue
                if u in tri_id and v in tri_id and tri_id[u] == tri_id[v]:
                    continue
                # Avoid creating any new triangle
                if adj[u] & adj[v]:
                    continue
                adj[u].add(v)
                adj[v].add(u)
                if u in tri_id and v in tri_id:
                    hp_edges.append((u, v))
            # Check graph is valid and run our constructive Hall-matching proof!
            assert is_in_target_class(adj)
            check_all = m <= 8
            construct_partition(adj, check_all_hall=check_all)
            tested_total += 1
            if check_all:
                tested_hall_all += 1
            if extra_n > 0:
                tested_with_extra += 1
            if not has_c4_induced(adj):
                tested_c4free += 1

    # Also test random 2-regular H' (all vertices degree 4 in G!) for m=4..12.
    tested_2reg = 0
    for m in range(4, 13):
        got = 0
        for _ in range(80):
            if got >= 12:
                break
            verts = list(range(3 * m))
            rng.shuffle(verts)
            # Split into 2 or 3 cycles of length >= 4 avoiding intra-triangle edges.
            if m <= 5:
                cycs = [verts]
            else:
                split = rng.randint(4, 3 * m - 4)
                cycs = [verts[:split], verts[split:]]
            hp = []
            adj = build_from_triangles_and_hp(m, [])
            ok = True
            for cyc in cycs:
                clen = len(cyc)
                for idx in range(clen):
                    u = cyc[idx]
                    v = cyc[(idx + 1) if idx + 1 < clen else 0]
                    if u == v or v in adj[u] or (adj[u] & adj[v]):
                        ok = False
                        break
                    adj[u].add(v)
                    adj[v].add(u)
                    hp.append((u, v))
                if not ok:
                    break
            if not ok:
                continue
            if not is_in_target_class(adj):
                continue
            construct_partition(adj, check_all_hall=(m <= 8))
            got += 1
            tested_2reg += 1

    print(
        "TEST 3 (random graphs + 2-regular 4-regular-G): PASS"
        f" (total={tested_total}, hall_all_subsets={tested_hall_all},"
        f" c4_free={tested_c4free}, with_non_tri_verts={tested_with_extra},"
        f" 4reg_2reg_hp={tested_2reg})"
    )


def main():
    bad = check_ast_clean(__file__)
    print("AST_BAD:", bad)
    if bad:
        print("FAIL")
        sys.exit(1)
    test_predicates()
    test_structured_cases()
    test_random_graphs()
    print("PASS")


if __name__ == "__main__":
    main()
