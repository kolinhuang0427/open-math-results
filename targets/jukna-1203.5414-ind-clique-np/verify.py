"""Exact verifier for Jukna (arXiv:1203.5414v2) induced k-clique graph family G_{m,k}.

Verifies:
1. G_{m,k} has exact vertex count binom(k, 2) * m * (m - 1) and exact clique number K = binom(k, 2).
2. Monotone projection equivalence: for ALL graphs H on m=4 (64 graphs) and m=5 (1024 graphs)
   with k=3, and sampled adversarial/random graphs on m=6, k=4:
   G_{m,k}[S(H)] has a K-clique iff H has a k-clique.
3. Clique Game O(log n) protocol correctness: for valid disjoint clique pairs (A, B) with
   |A| + |B| > K on G_{4,3} and G_{5,3}, I_A and I_B always share a pair (i, j), yielding an
   explicit non-edge between A and B.
"""
import itertools
import random


def build_G(m, k):
    """Build G_{m,k} explicitly as (vertices, adj_dict)."""
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    vertices = []
    for p_idx, (i, j) in enumerate(pairs):
        for u in range(m):
            for v in range(m):
                if u != v:
                    vertices.append((i, j, u, v))
    adj = {idx: set() for idx in range(len(vertices))}
    for a_idx in range(len(vertices)):
        i1, j1, u1, v1 = vertices[a_idx]
        map1 = {i1: u1, j1: v1}
        for b_idx in range(a_idx + 1, len(vertices)):
            i2, j2, u2, v2 = vertices[b_idx]
            if (i1, j1) == (i2, j2):
                continue
            map2 = {i2: u2, j2: v2}
            # Check consistency on shared keys and injectivity on union
            ok = True
            merged = dict(map1)
            for key, val in map2.items():
                if key in merged:
                    if merged[key] != val:
                        ok = False
                        break
                else:
                    merged[key] = val
            if not ok:
                continue
            if len(set(merged.values())) != len(merged):
                continue
            adj[a_idx].add(b_idx)
            adj[b_idx].add(a_idx)
    return vertices, adj


def has_k_clique_H(m, edges_set, k):
    """Exact check if H=([m], edges_set) has a k-clique."""
    for comb in itertools.combinations(range(m), k):
        if all((comb[a], comb[b]) in edges_set for a in range(k) for b in range(a + 1, k)):
            return True
    return False


def has_K_clique_induced(vertices, adj, S_indices, k):
    """Exact check if G_{m,k}[S_indices] has a K=binom(k,2)-clique.

    Groups S_indices by pair (i,j) and backtracks with exact adjacency pruning.
    """
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    by_pair = {p: [] for p in pairs}
    for idx in S_indices:
        i, j, _, _ = vertices[idx]
        by_pair[(i, j)].append(idx)
    if any(len(by_pair[p]) == 0 for p in pairs):
        return False
    ordered_pairs = sorted(pairs, key=lambda p: len(by_pair[p]))

    def dfs(pos, chosen):
        if pos == len(ordered_pairs):
            return True
        p = ordered_pairs[pos]
        for cand in by_pair[p]:
            if all(cand in adj[c] for c in chosen):
                chosen.append(cand)
                if dfs(pos + 1, chosen):
                    return True
                chosen.pop()
        return False

    return dfs(0, [])


def max_clique_size_G(vertices, adj, k):
    """Exact clique number of G_{m,k}: upper bound K by pair-partition, verify K-clique exists."""
    K = k * (k - 1) // 2
    # Construct canonical K-clique from {0, ..., k-1}
    v_to_idx = {v: idx for idx, v in enumerate(vertices)}
    q = [v_to_idx[(i, j, i, j)] for i in range(k) for j in range(i + 1, k)]
    for a in range(len(q)):
        for b in range(a + 1, len(q)):
            assert q[b] in adj[q[a]]
    # Also verify no two vertices with same (i, j) are adjacent
    for a in range(len(vertices)):
        for b in adj[a]:
            assert vertices[a][:2] != vertices[b][:2]
    return K


def test_exhaustive(m, k):
    vertices, adj = build_G(m, k)
    K = max_clique_size_G(vertices, adj, k)
    assert len(vertices) == K * m * (m - 1)
    all_edges = [(u, v) for u in range(m) for v in range(u + 1, m)]
    for mask in range(1 << len(all_edges)):
        edges_set = {all_edges[b] for b in range(len(all_edges)) if (mask >> b) & 1}
        h_has = has_k_clique_H(m, edges_set, k)
        S_indices = [
            idx
            for idx, (i, j, u, v) in enumerate(vertices)
            if (min(u, v), max(u, v)) in edges_set
        ]
        g_has = has_K_clique_induced(vertices, adj, S_indices, k)
        if h_has != g_has:
            raise AssertionError(f"Mismatch for m={m}, k={k}, edges={edges_set}: H={h_has}, G={g_has}")
    return len(vertices), K, 1 << len(all_edges)


def test_sampled(m, k, trials=200):
    vertices, adj = build_G(m, k)
    K = max_clique_size_G(vertices, adj, k)
    assert len(vertices) == K * m * (m - 1)
    all_edges = [(u, v) for u in range(m) for v in range(u + 1, m)]
    rng = random.Random(20261128)
    for t in range(trials):
        if t == 0:
            # Near-threshold Turan / K_k-free dense graph
            edges_set = {e for e in all_edges if not (e[0] < k and e[1] < k and e == (0, 1))}
        elif t == 1:
            # Barely containing K_k
            edges_set = {(u, v) for u in range(k) for v in range(u + 1, k)}
        else:
            p = 0.6 if t % 2 == 0 else 0.8
            edges_set = {e for e in all_edges if rng.random() < p}
        h_has = has_k_clique_H(m, edges_set, k)
        S_indices = [
            idx
            for idx, (i, j, u, v) in enumerate(vertices)
            if (min(u, v), max(u, v)) in edges_set
        ]
        g_has = has_K_clique_induced(vertices, adj, S_indices, k)
        if h_has != g_has:
            raise AssertionError(f"Mismatch in sampled m={m}, k={k}, trial={t}")
    return len(vertices), K, trials


def test_clique_game_protocol(m, k):
    vertices, adj = build_G(m, k)
    K = k * (k - 1) // 2
    v_to_idx = {v: idx for idx, v in enumerate(vertices)}
    # All cliques of size <= K in G_{m,k} come from partial injective maps pi: S -> [m], |S|<=k,
    # or subset of pairs of a k-tuple. Let's sample 500 disjoint clique pairs with |A|+|B| > K.
    rng = random.Random(12035414)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    checked = 0
    for _ in range(500):
        piA = rng.sample(range(m), k)
        piB = rng.sample(range(m), k)
        # Pick random subsets of pairs I_A, I_B with |I_A| + |I_B| > K
        szA = rng.randint(1, K)
        szB = rng.randint(max(1, K + 1 - szA), K)
        IA = rng.sample(pairs, szA)
        IB = rng.sample(pairs, szB)
        A = {v_to_idx[(i, j, piA[i], piA[j])] for (i, j) in IA}
        B = {v_to_idx[(i, j, piB[i], piB[j])] for (i, j) in IB}
        # Ensure A and B are disjoint (if they intersect, resample)
        if A & B:
            continue
        # Protocol finds common pair in IA & IB
        common_pairs = set(IA) & set(IB)
        assert len(common_pairs) >= 1
        p = min(common_pairs)
        a_vert = v_to_idx[(p[0], p[1], piA[p[0]], piA[p[1]])]
        b_vert = v_to_idx[(p[0], p[1], piB[p[0]], piB[p[1]])]
        assert a_vert in A and b_vert in B
        assert b_vert not in adj[a_vert]  # genuine non-edge!
        checked += 1
    assert checked >= 100
    return checked


if __name__ == "__main__":
    n43, K43, cnt43 = test_exhaustive(4, 3)
    print(f"Exhaustive m=4,k=3 (n={n43}, K={K43}, {cnt43} graphs): OK")
    n53, K53, cnt53 = test_exhaustive(5, 3)
    print(f"Exhaustive m=5,k=3 (n={n53}, K={K53}, {cnt53} graphs): OK")
    n64, K64, cnt64 = test_sampled(6, 4, trials=200)
    print(f"Sampled m=6,k=4 (n={n64}, K={K64}, {cnt64} trials): OK")
    c43 = test_clique_game_protocol(4, 3)
    c53 = test_clique_game_protocol(5, 3)
    print(f"Clique game protocol checks: {c43} (m=4,k=3), {c53} (m=5,k=3): OK")
    print("PASS")
