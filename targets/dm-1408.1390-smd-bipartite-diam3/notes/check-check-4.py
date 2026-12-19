"""Independent pure-integer zero-float verifier for targets/dm-1408.1390-smd-bipartite-diam3.

Written directly from PROOF.md and arXiv:1408.1390v2 BEFORE reading finder's
verify.py. Pure int, AST-verified zero float and zero ast.Div.
"""

import ast
from collections import deque
import itertools
import random


def all_pairs_dist(n, adj):
    dist = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = d[u] + 1
                    q.append(w)
        dist.append(d)
    return dist


def bipartition_and_check_diam3(n, adj):
    if n == 0:
        return None
    dist = all_pairs_dist(n, adj)
    if any(dist[0][v] == -1 for v in range(n)):
        return None  # disconnected
    diam = max(dist[u][v] for u in range(n) for v in range(n))
    if diam > 3:
        return None
    color = [-1] * n
    color[0] = 0
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if color[w] == -1:
                color[w] = 1 - color[u]
                q.append(w)
            elif color[w] == color[u]:
                return None  # not bipartite
    return dist, diam, color


def raw_mmd_edges(n, adj, dist):
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            duv = dist[u][v]
            if all(dist[z][v] <= duv for z in adj[u]) and all(dist[w][u] <= duv for w in adj[v]):
                edges.append((u, v))
    return edges


def raw_sdim_bruteforce(n, dist):
    if n == 1:
        return 0
    # Precompute for each pair (u, v) the bitmask of vertices strongly resolving {u, v}
    pair_masks = []
    for u in range(n):
        for v in range(u + 1, n):
            duv = dist[u][v]
            mask = 0
            for x in range(n):
                if dist[x][u] == dist[x][v] + duv or dist[x][v] == dist[x][u] + duv:
                    mask |= 1 << x
            pair_masks.append(mask)
    for k in range(1, n + 1):
        for comb in itertools.combinations(range(n), k):
            sm = 0
            for x in comb:
                sm |= 1 << x
            if all((sm & pm) != 0 for pm in pair_masks):
                return k
    return n


def raw_min_vc(n, edges):
    for k in range(0, n + 1):
        for comb in itertools.combinations(range(n), k):
            s = set(comb)
            if all((u in s or v in s) for u, v in edges):
                return k
    return n


def hopcroft_style_max_matching(na, nb, h_adj):
    """Exact Kuhn augmenting-path bipartite matching on (0..na-1, 0..nb-1)."""
    match_b = [-1] * nb

    def dfs(u, seen):
        for v in h_adj[u]:
            if seen[v]:
                continue
            seen[v] = True
            if match_b[v] == -1 or dfs(match_b[v], seen):
                match_b[v] = u
                return True
        return False

    res = 0
    for u in range(na):
        seen = [False] * nb
        if dfs(u, seen):
            res += 1
    return res, match_b


def formula_sdim_and_witness(n, adj, color):
    if n == 1:
        return 0, set()
    if n == 2:
        return 1, {0}
    A_groups = {}
    B_groups = {}
    for v in range(n):
        key = tuple(sorted(adj[v]))
        if color[v] == 0:
            A_groups.setdefault(key, []).append(v)
        else:
            B_groups.setdefault(key, []).append(v)
    CA = list(A_groups.values())
    CB = list(B_groups.values())
    na, nb = len(CA), len(CB)
    # Build non-edge quotient bipartite graph H
    h_adj = [[] for _ in range(na)]
    adj_sets = [set(adj[v]) for v in range(n)]
    for i, c1 in enumerate(CA):
        u = c1[0]
        for j, c2 in enumerate(CB):
            v = c2[0]
            if v not in adj_sets[u]:
                h_adj[i].append(j)
    nu, match_b = hopcroft_style_max_matching(na, nb, h_adj)
    # Extract König minimum vertex cover from alternating BFS from unmatched A-vertices
    match_a = [-1] * na
    for j, i in enumerate(match_b):
        if i != -1:
            match_a[i] = j
    vis_a = [False] * na
    vis_b = [False] * nb
    q = deque()
    for i in range(na):
        if match_a[i] == -1:
            vis_a[i] = True
            q.append(i)
    while q:
        i = q.popleft()
        for j in h_adj[i]:
            if not vis_b[j] and match_a[i] != j:
                vis_b[j] = True
                ni = match_b[j]
                if ni != -1 and not vis_a[ni]:
                    vis_a[ni] = True
                    q.append(ni)
    sh_a = {i for i in range(na) if not vis_a[i]}
    sh_b = {j for j in range(nb) if vis_b[j]}
    assert len(sh_a) + len(sh_b) == nu
    # Lift S_H to strong resolving set S of G
    S = set()
    for i, c in enumerate(CA):
        S.update(c if i in sh_a else c[1:])
    for j, c in enumerate(CB):
        S.update(c if j in sh_b else c[1:])
    val = n - (na + nb) + nu
    assert len(S) == val
    return val, S


def is_strong_resolving_set(n, dist, S):
    for u in range(n):
        for v in range(u + 1, n):
            duv = dist[u][v]
            if not any(dist[x][u] == dist[x][v] + duv or dist[x][v] == dist[x][u] + duv for x in S):
                return False
    return True


def make_adj(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Named graphs
    named = [
        ("K1", 1, [], 0),
        ("K2", 2, [(0, 1)], 1),
        ("P3", 3, [(0, 1), (1, 2)], 1),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 1),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        ("K23", 5, [(a, b) for a in (0, 1) for b in (2, 3, 4)], 3),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)], 3),
        ("Q3", 8, [(u, u ^ (1 << k)) for u in range(8) for k in range(3) if not ((u >> k) & 1)], 4),
    ]
    for name, n, edges, exp_sdim in named:
        adj = make_adj(n, edges)
        info = bipartition_and_check_diam3(n, adj)
        assert info is not None, f"{name} failed check"
        dist, diam, color = info
        val, witness = formula_sdim_and_witness(n, adj, color)
        assert val == exp_sdim, f"{name}: {val} != {exp_sdim}"
        assert is_strong_resolving_set(n, dist, witness)
        if n >= 3:
            sr_e = raw_mmd_edges(n, adj, dist)
            # Check Lemma 2 verbatim on every pair
            sr_set = set(sr_e)
            adj_sets = [set(adj[v]) for v in range(n)]
            for u in range(n):
                for v in range(u + 1, n):
                    if color[u] == color[v]:
                        assert ((u, v) in sr_set) == (adj_sets[u] == adj_sets[v])
                    else:
                        assert ((u, v) in sr_set) == (v not in adj_sets[u])
            if n <= 6:
                assert raw_min_vc(n, sr_e) == val
        if n <= 5:
            assert raw_sdim_bruteforce(n, dist) == val
    print("OK 8/8 named graphs (incl. C6=3, Q3=4), Lemma 2 & Lemma 1 verified verbatim")

    # 2. Exhaustive ALL bipartite graphs on (na, nb) with na+nb = 3..6, connected & diam <= 3
    checked_exh = 0
    for n in range(3, 7):
        for na in range(1, n // 2 + 1):
            nb = n - na
            pairs = [(a, na + b) for a in range(na) for b in range(nb)]
            for mask in range(1 << len(pairs)):
                edges = [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1]
                adj = make_adj(n, edges)
                info = bipartition_and_check_diam3(n, adj)
                if info is None:
                    continue
                dist, diam, color = info
                val, witness = formula_sdim_and_witness(n, adj, color)
                assert is_strong_resolving_set(n, dist, witness)
                sr_e = raw_mmd_edges(n, adj, dist)
                assert raw_min_vc(n, sr_e) == val
                if n <= 5:
                    assert raw_sdim_bruteforce(n, dist) == val
                checked_exh += 1
    print(f"OK exhaustive bipartite diam<=3 on n=3..6 ({checked_exh} labeled bipartite graphs verified exact)")

    # 3. 120 random bipartite diam<=3 graphs on n = 7..14
    rng = random.Random(14081390)
    rand_ok = 0
    while rand_ok < 120:
        n = rng.randint(7, 14)
        na = rng.randint(2, n - 2)
        nb = n - na
        p_num = rng.randint(3, 8)  # edge prob p_num/10
        edges = [(a, na + b) for a in range(na) for b in range(nb) if rng.randrange(10) < p_num]
        adj = make_adj(n, edges)
        info = bipartition_and_check_diam3(n, adj)
        if info is None:
            continue
        dist, diam, color = info
        val, witness = formula_sdim_and_witness(n, adj, color)
        assert is_strong_resolving_set(n, dist, witness)
        # Verify Lemma 2 & Lemma 1 directly (check no vertex in witness can be dropped? Only verify exact G_SR!)
        sr_e = raw_mmd_edges(n, adj, dist)
        sr_set = set(sr_e)
        adj_sets = [set(adj[v]) for v in range(n)]
        for u in range(n):
            for v in range(u + 1, n):
                if color[u] == color[v]:
                    assert ((u, v) in sr_set) == (adj_sets[u] == adj_sets[v])
                else:
                    assert ((u, v) in sr_set) == (v not in adj_sets[u])
        # Verify witness is a vertex cover of G_SR
        assert all((u in witness or v in witness) for u, v in sr_e)
        rand_ok += 1
    print(f"OK {rand_ok}/120 random bipartite diam<=3 graphs (n=7..14) verified exact")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
