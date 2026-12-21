"""Exact zero-float verifier for scout-3's NP-completeness proof of
deciding whether the Rabin index RI(V, E, c) >= k for a parity game arena
(Huth-Kuo-Piterman, GandALF 2013 / arXiv:1307.4466v1 / Inf. Comput. 2015).

Suites:
0. Zero-float AST audit (no floats, /, //, **).
1. Exact Alternating Simple-Cycle Tower (S_t, c*) vs algorithm ccc (Fig. fig:ccc
   of 1307.4466v1) on 500 random directed graphs (n=2..7, incl. self-loops and
   large-offset binary-like colors), checking c* == c (equiv), c* <= c_ccc
   (pointwise minimality), RI(G,c) == max{t : S_t != empty} <= n, and S_{2n} == empty.
2. Exact NP DAG-witness verifier (soundness & completeness) across 100 random
   graphs and all k in {0..n+1}.
3. Self-contained NP-hardness reduction G_0 -> G' (out-degree >= 1, clique-pin
   gadgets) across 200 random directed graphs for k in {2, 3, 4, 5, 6}, verifying
   RI(G', c) >= k iff G_0 has a simple cycle passing through s and t.
4. Boundary & sharpness checks: RI = 0, RI = 1, RI = n (sharpness of RI <= n),
   and large colors c(v) + 1000000.
"""

import ast
import random

def all_simple_cycles(n, adj):
    res = []
    for s in range(n):
        stack = [(s, [s], 1 << s)]
        while stack:
            u, path, mask = stack.pop()
            for v in adj[u]:
                if v == s:
                    res.append(tuple(path))
                elif v > s and not (mask & (1 << v)):
                    stack.append((v, path + [v], mask | (1 << v)))
    return res

def compute_tower(n, adj, col, cycs=None):
    if cycs is None:
        cycs = all_simple_cycles(n, adj)
    S_list = [set(range(n))]
    witnesses = {}  # (t, v) -> simple cycle C in S_{t-1}
    t = 0
    while S_list[-1]:
        S = S_list[-1]
        nxt = set()
        for C in cycs:
            if all(u in S for u in C) and (min(col[u] for u in C) & 1) != (t & 1):
                for u in C:
                    if u not in nxt:
                        nxt.add(u)
                        witnesses[(t + 1, u)] = C
        S_list.append(nxt)
        t += 1
    cstar = [0] * n
    for level in range(1, len(S_list)):
        for u in S_list[level]:
            cstar[u] = level
    ri = len(S_list) - 2  # largest t with S_t != empty
    return ri, cstar, S_list, witnesses

def verify_np_witness(n, adj_sets, col, k, S_hat, cyc_wit):
    """Deterministic polynomial-time NP verifier for RI(G, c) >= k."""
    if k <= 0:
        return True
    if k > n:
        return False
    if len(S_hat) != k + 1:
        return False
    if S_hat[0] != set(range(n)):
        return False
    for t in range(1, k + 1):
        if not S_hat[t].issubset(S_hat[t - 1]):
            return False
    if not S_hat[k]:
        return False
    for t in range(1, k + 1):
        for v in S_hat[t]:
            C = cyc_wit.get((t, v))
            if not C or len(C) > n:
                return False
            if len(set(C)) != len(C):
                return False
            if v not in C:
                return False
            for u in C:
                if u not in S_hat[t - 1]:
                    return False
            L = len(C)
            for i in range(L):
                nxt = C[(i + 1) % L]
                if nxt not in adj_sets[C[i]]:
                    return False
            if (min(col[u] for u in C) & 1) == ((t - 1) & 1):
                return False
    return True

def ccc_rabin(n, adj, col, cycs):
    c = list(col)
    while True:
        old = tuple(c)
        order = sorted(range(n), key=lambda u: c[u])
        for v in order:
            anc = -1
            target_par = (c[v] - 1) & 1
            for C in cycs:
                if v in C:
                    mc = min(c[u] for u in C)
                    if mc < c[v] and (mc & 1) == target_par and mc > anc:
                        anc = mc
            if anc == -1:
                c[v] = c[v] & 1
            else:
                c[v] = anc + 1
        m = max(c)
        while m > 0:
            if any(min(c[u] for u in C) == m for C in cycs):
                break
            c = [m - 1 if x == m else x for x in c]
            m -= 1
        if tuple(c) == old:
            return max(c), c

def are_equiv(cycs, c1, c2):
    return all((min(c1[u] for u in C) & 1) == (min(c2[u] for u in C) & 1) for C in cycs)

def build_hardness(n, adj, s, t, k):
    """Self-contained reduction from simple cycle through (s, t) to RI(G', c) >= k."""
    assert k >= 2 and s != t
    adj2 = [[v for v in adj[u] if v != u] for u in range(n)]
    col = [k + 1] * n
    col[s] = k - 1
    col[t] = k
    p_k = n
    adj2.append([])
    col.append(k)
    adj2[t].append(p_k)
    adj2[p_k].append(t)

    def add_pin(hub, m_max):
        if m_max <= 0:
            return
        ids = []
        for r in range(1, m_max + 1):
            nid = len(adj2)
            adj2.append([])
            col.append(r)
            ids.append(nid)
            adj2[hub].append(nid)
            adj2[nid].append(hub)
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                adj2[ids[i]].append(ids[j])
                adj2[ids[j]].append(ids[i])

    for u in range(n):
        add_pin(u, k - 2)
    add_pin(p_k, k - 1)
    if k == 2:
        for u in range(n):
            if u != s and u != t:
                adj2[u].append(u)
        d_s = len(adj2)
        adj2.append([s])
        col.append(0)
        adj2[s].append(d_s)
    adj2 = [sorted(set(lst)) for lst in adj2]
    assert all(len(lst) >= 1 for lst in adj2)
    return len(adj2), adj2, col

def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    rng = random.Random(13074466)

    # Suite 1: Alternating Simple-Cycle Tower vs ccc on 500 random directed graphs
    max_ri = 0
    for trial in range(500):
        n = rng.randint(2, 7)
        adj = [[] for _ in range(n)]
        for u in range(n):
            for v in range(n):
                if rng.randrange(100) < 45:
                    adj[u].append(v)
            if not adj[u]:
                adj[u].append(rng.randrange(n))
        cycs = all_simple_cycles(n, adj)
        offset = 1000000 if trial < 50 else 0
        col = [offset + rng.randrange(6) for _ in range(n)]
        ri_t, cstar, S_list, _ = compute_tower(n, adj, col, cycs)
        ri_c, c_out = ccc_rabin(n, adj, col, cycs)
        assert are_equiv(cycs, col, cstar)
        assert are_equiv(cycs, col, c_out)
        assert all(cstar[v] <= c_out[v] for v in range(n))
        assert ri_t == ri_c
        assert 0 <= ri_t <= n
        assert len(S_list) - 1 <= 2 * n
        if ri_t > max_ri:
            max_ri = ri_t
    print(f"SUITE 1 PASS: Tower == ccc on 500 random graphs (equiv + pointwise min + RI<=n, max_ri={max_ri})")

    # Suite 2: Exact NP DAG-witness verifier (completeness + forged-witness soundness check)
    checked_wit = 0
    for _ in range(100):
        n = rng.randint(2, 6)
        adj = [[] for _ in range(n)]
        for u in range(n):
            for v in range(n):
                if rng.randrange(100) < 45:
                    adj[u].append(v)
            if not adj[u]:
                adj[u].append(rng.randrange(n))
        adj_sets = [set(lst) for lst in adj]
        col = [rng.randrange(6) for _ in range(n)]
        ri, _, S_list, witnesses = compute_tower(n, adj, col)
        for k in range(n + 2):
            if k <= ri:
                S_hat = S_list[:k + 1]
                assert verify_np_witness(n, adj_sets, col, k, S_hat, witnesses)
            else:
                # Forging S_hat with empty S_k must be rejected
                assert not verify_np_witness(n, adj_sets, col, k, [set(range(n))] * k + [set()], witnesses)
            checked_wit += 1
    # Also verify a forged cycle with wrong parity is rejected
    adj_f = [[1], [0]]
    adj_f_sets = [{1}, {0}]
    assert not verify_np_witness(2, adj_f_sets, [0, 1], 1, [{0, 1}, {0, 1}], {(1, 0): (0, 1), (1, 1): (0, 1)})
    print(f"SUITE 2 PASS: NP DAG-witness verifier exact ({checked_wit} (G,k) checks + wrong-parity rejection)")

    # Suite 3: Self-contained NP-hardness reduction for k = 2, 3, 4, 5, 6
    total_h = 0
    pos_h = 0
    for k in [2, 3, 4, 5, 6]:
        for _ in range(40):
            n = rng.randint(3, 6)
            adj = [[] for _ in range(n)]
            for u in range(n):
                for v in range(n):
                    if u != v and rng.randrange(100) < 38:
                        adj[u].append(v)
            s, t = 0, 1
            cycs = all_simple_cycles(n, adj)
            has_st = any(s in C and t in C for C in cycs)
            n2, adj2, col2 = build_hardness(n, adj, s, t, k)
            ri, _, _, _ = compute_tower(n2, adj2, col2)
            assert (ri >= k) == has_st, f"FAIL k={k} has_st={has_st} ri={ri}"
            if has_st:
                pos_h += 1
            total_h += 1
    print(f"SUITE 3 PASS: NP-hardness reduction exact ({total_h}/200 graphs, k=2..6, pos={pos_h}, neg={total_h-pos_h})")

    # Suite 4: Boundary & sharpness checks (RI=0, RI=1, RI=n)
    # RI = 0: single even self-loop
    assert compute_tower(1, [[0]], [0])[0] == 0
    assert compute_tower(1, [[0]], [1000000])[0] == 0
    # RI = 1 = n: single odd self-loop (sharpness of RI <= n!)
    assert compute_tower(1, [[0]], [1])[0] == 1
    assert compute_tower(1, [[0]], [1000001])[0] == 1
    # RI = 2 = n: u(1) <-> v(2) with self-loop v(2) -> v(2)
    assert compute_tower(2, [[1], [0, 1]], [1, 2])[0] == 2
    # General clique K_m with colors 1..m achieves RI = m = n!
    for m in range(1, 6):
        adj_k = [[j for j in range(m)] for _ in range(m)]
        col_k = [i + 1 for i in range(m)]
        assert compute_tower(m, adj_k, col_k)[0] == m
    print("SUITE 4 PASS: Boundary & sharpness checks exact (RI=0, RI=1, RI=n for n=1..5, offset 10^6)")
    print("PASS")

if __name__ == "__main__":
    main()
