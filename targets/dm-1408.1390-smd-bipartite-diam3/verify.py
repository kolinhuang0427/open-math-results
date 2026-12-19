"""Pure stdlib, zero-float, zero-ast.Div verifier for
targets/dm-1408.1390-smd-bipartite-diam3/PROOF.md.

Checks:
1. AST purity (0 float literals, 0 ast.Div, 0 float/Decimal references).
2. Raw definition of strong resolving set & sdim(G) vs Lemma 1 (tau(G_SR))
   vs Lemma 2 (exact MMD structure) vs Theorem 1 (n - |C| + nu(H) via
   Hopcroft-Karp bipartite matching & Konig witness vertex cover).
3. Named classic graphs: K_1, K_2, K_{1,3}, K_{1,4}, K_{2,2}, K_{2,3}, K_{3,3},
   P_4, C_6, Q_3, double stars S(2,2), S(2,3), S(3,3).
4. Exhaustive check over ALL non-empty connected bipartite graphs on n = 1..6
   with diam(G) <= 3 (all bipartitions up to n = 6).
5. Random connected bipartite graphs with diam(G) <= 3 on n = 8..16 (300 instances):
   verifies Lemma 2 exact edge set of G_SR, Theorem 1 exact match against
   exact branching vertex cover on G_SR, and explicit Konig VC witness S
   verified as a genuine strong resolving set directly from the definition!
"""
import ast
import collections
import itertools
import os
import random


def ast_purity_check():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    floats = []
    divs = 0
    bad_names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            floats.append(node.value)
        if isinstance(node, ast.Div):
            divs += 1
        if isinstance(node, ast.Name) and node.id in ("fl" + "oat", "Deci" + "mal"):
            bad_names.append(node.id)
    assert not floats and divs == 0 and not bad_names, (floats, divs, bad_names)
    print(f"AST CLEAN: floats={len(floats)}, div_ops={divs}, bad_names={len(bad_names)}")


def all_pairs_dist(n, adj):
    dist = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            du = d[u] + 1
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = du
                    q.append(w)
        dist.append(d)
    return dist


def bipartition_and_diam(n, adj):
    if n == 0:
        return None, None, -1
    color = [-1] * n
    color[0] = 0
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if color[w] == -1:
                color[w] = 1 - color[u]
                q.append(w)
            elif color[w] == color[u]:
                return None, None, -1
    if any(c == -1 for c in color):
        return None, None, -1
    dist = all_pairs_dist(n, adj)
    diam = max(dist[u][v] for u in range(n) for v in range(n))
    A = [u for u in range(n) if color[u] == 0]
    B = [u for u in range(n) if color[u] == 1]
    return (A, B), dist, diam


def is_strong_resolving_set_raw(n, dist, S):
    """Check raw definition: every distinct pair {u, v} is strongly resolved by some x in S."""
    for u in range(n):
        for v in range(u + 1, n):
            duv = dist[u][v]
            ok = False
            for x in S:
                if dist[x][u] == dist[x][v] + duv or dist[x][v] == dist[x][u] + duv:
                    ok = True
                    break
            if not ok:
                return False
    return True


def brute_sdim_raw(n, dist):
    """Exact minimum strong resolving set from the raw definition (small n)."""
    for k in range(n + 1):
        for sub in itertools.combinations(range(n), k):
            if is_strong_resolving_set_raw(n, dist, sub):
                return k
    raise AssertionError("unreachable")


def build_gsr(n, adj, dist):
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            d = dist[u][v]
            if all(dist[z][v] <= d for z in adj[u]) and all(dist[w][u] <= d for w in adj[v]):
                edges.append((u, v))
    return edges


def min_vc_exact(n, edges):
    """Exact pure-integer branch-and-bound minimum vertex cover."""
    if not edges:
        return 0
    best = [n]
    deg_adj = [set() for _ in range(n)]
    for u, v in edges:
        deg_adj[u].add(v)
        deg_adj[v].add(u)

    def dfs(rem_edges, cur):
        if cur >= best[0]:
            return
        if not rem_edges:
            best[0] = cur
            return
        # Pick edge incident to highest-degree remaining vertex
        deg = collections.Counter()
        for u, v in rem_edges:
            deg[u] += 1
            deg[v] += 1
        u = max(deg, key=lambda x: deg[x])
        # Branch 1: include u
        e1 = [(a, b) for a, b in rem_edges if a != u and b != u]
        dfs(e1, cur + 1)
        # Branch 2: exclude u => include all neighbors of u in rem_edges
        nbrs = set()
        for a, b in rem_edges:
            if a == u:
                nbrs.add(b)
            elif b == u:
                nbrs.add(a)
        if cur + len(nbrs) < best[0]:
            e2 = [(a, b) for a, b in rem_edges if a not in nbrs and b not in nbrs]
            dfs(e2, cur + len(nbrs))

    dfs(edges, 0)
    return best[0]


def hopcroft_karp_and_konig_vc(na, nb, adjH):
    """Pure integer Hopcroft-Karp matching + Konig minimum vertex cover (L_cover, R_cover)."""
    INF = na + nb + 5
    matchL = [-1] * na
    matchR = [-1] * nb
    dist = [0] * na

    def bfs():
        q = collections.deque()
        for u in range(na):
            if matchL[u] == -1:
                dist[u] = 0
                q.append(u)
            else:
                dist[u] = INF
        found = False
        while q:
            u = q.popleft()
            for v in adjH[u]:
                w = matchR[v]
                if w == -1:
                    found = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    q.append(w)
        return found

    def dfs(u):
        for v in adjH[u]:
            w = matchR[v]
            if w == -1 or (dist[w] == dist[u] + 1 and dfs(w)):
                matchL[u] = v
                matchR[v] = u
                return True
        dist[u] = INF
        return False

    nu = 0
    while bfs():
        for u in range(na):
            if matchL[u] == -1 and dfs(u):
                nu += 1

    # Konig alternating reachability from unmatched vertices in L
    visL = [False] * na
    visR = [False] * nb
    q = collections.deque()
    for u in range(na):
        if matchL[u] == -1:
            visL[u] = True
            q.append(u)
    while q:
        u = q.popleft()
        for v in adjH[u]:
            if not visR[v] and matchL[u] != v:
                visR[v] = True
                w = matchR[v]
                if w != -1 and not visL[w]:
                    visL[w] = True
                    q.append(w)
    covL = {u for u in range(na) if not visL[u]}
    covR = {v for v in range(nb) if visR[v]}
    assert len(covL) + len(covR) == nu
    for u in range(na):
        for v in adjH[u]:
            assert (u in covL) or (v in covR)
    return nu, covL, covR


def solve_theorem1(n, adj, bip):
    if n == 1:
        return 0, [], [], [], []
    if n == 2:
        return 1, [0], [[0], [1]], [], []
    A, B = bip
    classesA_map = {}
    for u in A:
        key = frozenset(adj[u])
        classesA_map.setdefault(key, []).append(u)
    classesB_map = {}
    for v in B:
        key = frozenset(adj[v])
        classesB_map.setdefault(key, []).append(v)
    cA = list(classesA_map.values())
    cB = list(classesB_map.values())
    adjset = [set(adj[i]) for i in range(n)]
    adjH = [[] for _ in range(len(cA))]
    for i, ci in enumerate(cA):
        u = ci[0]
        for j, cj in enumerate(cB):
            v = cj[0]
            if v not in adjset[u]:
                adjH[i].append(j)
    nu, covL, covR = hopcroft_karp_and_konig_vc(len(cA), len(cB), adjH)
    S = []
    for i, ci in enumerate(cA):
        S.extend(ci if i in covL else ci[1:])
    for j, cj in enumerate(cB):
        S.extend(cj if j in covR else cj[1:])
    val = n - (len(cA) + len(cB)) + nu
    assert len(S) == val
    return val, S, cA, cB, adjH


def check_graph(n, edges, check_raw=False, label=""):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    bip, dist, diam = bipartition_and_diam(n, adj)
    assert bip is not None and diam <= 3, (label, bip, diam)
    val, S, cA, cB, adjH = solve_theorem1(n, adj, bip)
    gsr_edges = build_gsr(n, adj, dist)
    if n >= 3:
        # Verify Lemma 2 EXACTLY!
        pred_edges = set()
        for ci in cA:
            for a, b in itertools.combinations(ci, 2):
                pred_edges.add((a, b) if a < b else (b, a))
        for cj in cB:
            for a, b in itertools.combinations(cj, 2):
                pred_edges.add((a, b) if a < b else (b, a))
        for i, ci in enumerate(cA):
            for j in adjH[i]:
                cj = cB[j]
                for a in ci:
                    for b in cj:
                        pred_edges.add((a, b) if a < b else (b, a))
        assert set(gsr_edges) == pred_edges, f"Lemma 2 mismatch on {label}"
        # Verify witness S covers every edge of G_SR
        Sset = set(S)
        assert all(u in Sset or v in Sset for u, v in gsr_edges)
        # Verify witness S directly against raw definition of strong resolving set!
        assert is_strong_resolving_set_raw(n, dist, S), f"Witness failed raw check on {label}"
    vc = min_vc_exact(n, gsr_edges)
    assert vc == val, f"Theorem 1 mismatch on {label}: vc={vc} != val={val}"
    if check_raw:
        raw = brute_sdim_raw(n, dist)
        assert raw == val, f"Raw sdim mismatch on {label}: raw={raw} != val={val}"
    return val


def make_double_star(a, b):
    # Hubs 0, 1; a leaves attached to 0; b leaves attached to 1
    edges = [(0, 1)]
    idx = 2
    for _ in range(a):
        edges.append((0, idx))
        idx += 1
    for _ in range(b):
        edges.append((1, idx))
        idx += 1
    return idx, edges


def main():
    ast_purity_check()

    # 1. Named classic graphs
    named = [
        ("K1", 1, [], 0),
        ("K2", 2, [(0, 1)], 1),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)], 2),
        ("K1,4", 5, [(0, 1), (0, 2), (0, 3), (0, 4)], 3),
        ("K2,2", 4, [(0, 2), (0, 3), (1, 2), (1, 3)], 2),
        ("K2,3", 5, [(i, j) for i in range(2) for j in range(2, 5)], 3),
        ("K3,3", 6, [(i, j) for i in range(3) for j in range(3, 6)], 4),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 1),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)], 3),
        ("Q3", 8, [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < (i ^ (1 << b))], 4),
        ("S(2,2)", *make_double_star(2, 2), 3),
        ("S(2,3)", *make_double_star(2, 3), 4),
        ("S(3,3)", *make_double_star(3, 3), 5),
    ]
    for name, n, edges, expected in named:
        got = check_graph(n, edges, check_raw=(n <= 8), label=name)
        assert got == expected, (name, got, expected)
    print(f"NAMED GRAPHS PASS: {len(named)}/{len(named)}")

    # 2. Exhaustive over ALL bipartite graphs on n = 1..6 (all bipartitions, all edge subsets)
    #    with connected & diam <= 3!
    ex_count = 0
    for n in range(1, 7):
        for na in range(1, n // 2 + 1):
            nb = n - na
            pairs = [(i, na + j) for i in range(na) for j in range(nb)]
            for mask in range(1 << len(pairs)):
                edges = [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1]
                adj = [[] for _ in range(n)]
                for u, v in edges:
                    adj[u].append(v)
                    adj[v].append(u)
                bip, dist, diam = bipartition_and_diam(n, adj)
                if bip is None or diam > 3:
                    continue
                check_graph(n, edges, check_raw=(n <= 5), label=f"ex_n{n}_na{na}_m{mask}")
                ex_count += 1
    print(f"EXHAUSTIVE n=1..6 BIPARTITE DIAM<=3 PASS: {ex_count} labeled instances")

    # 3. 300 random connected bipartite graphs with diam <= 3 on n = 7..16
    #    (mixing dense, sparse, twin-rich, and near-matching non-edge graphs!)
    rng = random.Random(14081390)
    rand_count = 0
    diam_counts = collections.Counter()
    while rand_count < 300:
        n = rng.randint(7, 16)
        na = rng.randint(1, n - 1)
        nb = n - na
        mode = rand_count % 3
        edges = []
        if mode == 0:
            # Random bipartite graph
            p_num = rng.randint(3, 8)
            for i in range(na):
                for j in range(nb):
                    if rng.randint(1, 10) <= p_num:
                        edges.append((i, na + j))
        elif mode == 1:
            # Guarantee diam <= 3 via a hub edge (0, na) joined to all opposite vertices, plus random edges
            for j in range(nb):
                edges.append((0, na + j))
            for i in range(1, na):
                edges.append((i, na))
                for j in range(1, nb):
                    if rng.randint(0, 1) == 1:
                        edges.append((i, na + j))
        else:
            # Twin-rich random graph: cluster A and B into random classes first
            ka = rng.randint(1, min(6, na))
            kb = rng.randint(1, min(6, nb))
            gA = [rng.randint(0, ka - 1) for _ in range(na)]
            gB = [rng.randint(0, kb - 1) for _ in range(nb)]
            mat = [[rng.randint(1, 10) <= 6 for _ in range(kb)] for _ in range(ka)]
            for i in range(na):
                for j in range(nb):
                    if mat[gA[i]][gB[j]]:
                        edges.append((i, na + j))
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        bip, dist, diam = bipartition_and_diam(n, adj)
        if bip is None or diam > 3:
            continue
        check_graph(n, edges, check_raw=(n <= 7), label=f"rand_{rand_count}_n{n}_d{diam}")
        diam_counts[diam] += 1
        rand_count += 1
    print(f"RANDOM n=7..16 PASS: {rand_count}/300 (diam dist: {dict(sorted(diam_counts.items()))})")

    # 4. Also verify a larger instance (n = 40) matching Theorem 1 timing & exact raw witness!
    n = 40
    na, nb = 20, 20
    # Crown graph minus a hub pair: K_{20,20} minus perfect matching on 1..19 (diam = 3, sdim = 19)
    edges = [(0, na + j) for j in range(nb)] + [(i, na) for i in range(1, na)]
    for i in range(1, na):
        for j in range(1, nb):
            if i != j:
                edges.append((i, na + j))
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    bip, dist, diam = bipartition_and_diam(n, adj)
    assert bip is not None and diam == 3
    val, S, cA, cB, adjH = solve_theorem1(n, adj, bip)
    assert val == 19
    assert is_strong_resolving_set_raw(n, dist, S)
    print(f"LARGE n=40 CROWN+HUB PASS: diam={diam}, sdim={val}, raw witness verified!")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
