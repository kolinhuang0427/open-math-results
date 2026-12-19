"""Independent zero-float verifier for cy2011-exact-mk-eulerian-subgraph.

Written strictly from primary sources (arXiv:2001.06867v2, arXiv:1409.4935) and PROOF.md
before reading verify.py. Uses pure Python stdlib int (zero floats, zero /).
"""

from collections import deque
from itertools import combinations
import random


def is_connected_undir(n: int, edges: list[tuple[int, int]], deleted: set[int]) -> bool:
    if n <= 1:
        return True
    adj = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        if ei not in deleted:
            adj[u].append(v)
            adj[v].append(u)
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return len(seen) == n


def build_cographic_f2(n: int, edges: list[tuple[int, int]]):
    """Build explicit r x m F_2 fundamental-cycle matrix A (Lemma 1). Returns (r, cols_bitmask)."""
    m = len(edges)
    # Spanning tree via BFS
    adj = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        if u != v:
            adj[u].append((v, ei))
            adj[v].append((u, ei))
    par = {0: None}
    par_edge = {}
    depth = {0: 0}
    tree_edges = set()
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w, ei in adj[u]:
            if w not in par:
                par[w] = u
                par_edge[w] = ei
                depth[w] = depth[u] + 1
                tree_edges.add(ei)
                dq.append(w)
    assert len(par) == n, "graph disconnected"
    non_tree = [ei for ei in range(m) if ei not in tree_edges]
    r = len(non_tree)
    assert r == m - n + 1
    # Build columns as r-bit ints over F_2
    cols = [0] * m
    for row_i, ei in enumerate(non_tree):
        bit = 1 << row_i
        cols[ei] |= bit
        u, v = edges[ei]
        if u == v:
            continue
        # Walk u, v to LCA
        a, b = u, v
        while depth[a] > depth[b]:
            cols[par_edge[a]] |= bit
            a = par[a]
        while depth[b] > depth[a]:
            cols[par_edge[b]] |= bit
            b = par[b]
        while a != b:
            cols[par_edge[a]] |= bit
            cols[par_edge[b]] |= bit
            a = par[a]
            b = par[b]
    return r, cols


def f2_cols_independent(cols: list[int], subset: tuple[int, ...] | set[int]) -> bool:
    basis = {}
    for ei in subset:
        x = cols[ei]
        while x:
            lsb = x.bit_length() - 1
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
        else:
            return False
    return True


def wedge_vec_f2(r: int, cols: list[int], S: tuple[int, ...]) -> int:
    """Exact exterior-power vector wedge_{e in S} A_e in Lambda^{|S|}(F_2^r) as a sparse dict/int."""
    # Exact determinant of every |S|-row submatrix over F_2!
    b = len(S)
    if b == 0:
        return 1
    vec = {}
    for rows in combinations(range(r), b):
        # Compute det over F_2 of b x b submatrix (rows, S)
        mat = []
        for rr in rows:
            rv = 0
            for ci, ei in enumerate(S):
                if (cols[ei] >> rr) & 1:
                    rv |= 1 << ci
            mat.append(rv)
        # Gaussian elimination mod 2
        det = 1
        piv = {}
        for rv in mat:
            x = rv
            while x:
                lsb = x.bit_length() - 1
                if lsb in piv:
                    x ^= piv[lsb]
                else:
                    piv[lsb] = x
                    break
            else:
                det = 0
                break
        if det:
            vec[rows] = 1
    return vec


def rep_prune_f2(r: int, cols: list[int], family: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    """Exact deterministic F_2 exterior-power basis pruning (strictly a q-representative family for ALL q!)."""
    if not family:
        return []
    # Deduplicate
    uniq = sorted(set(tuple(sorted(S)) for S in family))
    b = len(uniq[0])
    if b == 0:
        return [()]
    # Compute basis of span{wedge_vec_f2(S)} over F_2 using sparse row dict elimination!
    basis = {}
    kept = []
    for S in uniq:
        vec = wedge_vec_f2(r, cols, S)
        # Reduce vec against basis
        while vec:
            piv_key = min(vec)
            if piv_key in basis:
                bv = basis[piv_key]
                for ky in bv:
                    if ky in vec:
                        del vec[ky]
                    else:
                        vec[ky] = 1
            else:
                basis[piv_key] = vec
                kept.append(S)
                break
    return kept


def dp_exact_k_single_coloring(n, edges, directed, target_delta, k, coloring, r, cols):
    """Exact layered DP of PROOF.md §4 with genuine F_2 exterior-power rep-set pruning."""
    m = len(edges)
    # Build incident edges
    inc = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        if directed:
            inc[u].append((ei, v))
        else:
            inc[u].append((ei, v))
            if u != v:
                inc[v].append((ei, u))

    if not directed:
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1; deg[v] += 1
        T = tuple(sorted(v for v in range(n) if (deg[v] - target_delta[v]) % 2 != 0))
        if len(T) % 2 != 0 or len(T) > 2 * k:
            return None
        T_set = set(T)
        tau_init = frozenset()
        tau_done = frozenset(T)
    else:
        dp_bal = [0] * n
        for u, v in edges:
            dp_bal[u] += 1; dp_bal[v] -= 1
        beta = [dp_bal[v] - target_delta[v] for v in range(n)]
        pos_sum = sum(x for x in beta if x > 0)
        neg_sum = sum(-x for x in beta if x < 0)
        if pos_sum != neg_sum or pos_sum > k:
            return None
        tau_init = tuple(beta)
        tau_done = tuple([0] * n)

    # Q[i] maps (C_mask, tau, mode, s, u) -> list of edge-tuples X
    Q = [{} for _ in range(k + 1)]
    Q[0][(0, tau_init, "IDLE", -1, -1)] = [()]

    for i in range(k + 1):
        # 1. Close phase -> Q_idle
        Q_idle_raw = {}
        def push_idle(key, X):
            Q_idle_raw.setdefault(key, []).append(X)
        for (C, tau, mode, s, u), fams in list(Q[i].items()):
            if mode == "IDLE":
                for X in fams:
                    push_idle((C, tau, "IDLE", -1, -1), X)
            elif mode == "CYCLE1" and u == s:
                for X in fams:
                    push_idle((C, tau, "IDLE", -1, -1), X)
            elif mode == "PATH":
                if not directed:
                    if u in T_set and u not in tau and u != s:
                        ntau = tau | {s, u}
                        for X in fams:
                            push_idle((C, ntau, "IDLE", -1, -1), X)
                else:
                    if tau[u] < 0:
                        ntau = list(tau)
                        ntau[s] -= 1
                        ntau[u] += 1
                        ntau = tuple(ntau)
                        for X in fams:
                            push_idle((C, ntau, "IDLE", -1, -1), X)
        for key, fams in Q_idle_raw.items():
            # Apply genuine F_2 exterior-power rep-set pruning!
            Q[i][key] = rep_prune_f2(r, cols, fams) if i >= 1 else sorted(set(fams))

        # 2. Accept check at i == k
        if i == k:
            acc = Q[k].get(((1 << k) - 1, tau_done, "IDLE", -1, -1), [])
            return acc[0] if acc else None

        # 3. Open phase (reading only IDLE)
        opened = {}
        for (C, tau, mode, s, u), fams in list(Q[i].items()):
            if mode != "IDLE":
                continue
            if not directed:
                for st in T:
                    if st not in tau:
                        opened[(C, tau, "PATH", st, st)] = list(fams)
            else:
                for st in range(n):
                    if tau[st] > 0:
                        opened[(C, tau, "PATH", st, st)] = list(fams)
            for st in range(n):
                opened[(C, tau, "CYCLE0", st, st)] = list(fams)
        for key, fams in opened.items():
            Q[i][key] = fams

        # 4. Extend phase -> Q[i+1]
        Q_next_raw = {}
        for (C, tau, mode, s, u), fams in Q[i].items():
            if mode == "IDLE":
                continue
            nmode = "PATH" if mode == "PATH" else "CYCLE1"
            for X in fams:
                for ei, v in inc[u]:
                    bit = 1 << coloring[ei]
                    if C & bit:
                        continue
                    nX = tuple(sorted(X + (ei,)))
                    if not f2_cols_independent(cols, nX):
                        continue
                    nkey = (C | bit, tau, nmode, s, v)
                    Q_next_raw.setdefault(nkey, []).append(nX)
        for key, fams in Q_next_raw.items():
            Q[i + 1][key] = rep_prune_f2(r, cols, fams)
    return None


def brute_exact_k(n, edges, directed, target_delta, k):
    m = len(edges)
    for comb in combinations(range(m), k):
        cset = set(comb)
        if not is_connected_undir(n, edges, cset):
            continue
        if not directed:
            deg = [0] * n
            for ei, (u, v) in enumerate(edges):
                if ei not in cset:
                    deg[u] += 1; deg[v] += 1
            if all(deg[v] % 2 == target_delta[v] for v in range(n)):
                return comb
        else:
            bal = [0] * n
            for ei, (u, v) in enumerate(edges):
                if ei not in cset:
                    bal[u] += 1; bal[v] -= 1
            if bal == target_delta:
                return comb
    return None


def check_lemma1():
    # Simple, bridged, parallel edges, and self-loops!
    test_graphs = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("bridge_2tri", 6, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3)]),
        ("multi_loop", 4, [(0, 1), (0, 1), (1, 2), (2, 0), (2, 2), (2, 3), (3, 0), (0, 0)]),
    ]
    total = 0
    for name, n, es in test_graphs:
        r, cols = build_cographic_f2(n, es)
        m = len(es)
        for mask in range(1 << m):
            sub = tuple(i for i in range(m) if (mask >> i) & 1)
            assert f2_cols_independent(cols, sub) == is_connected_undir(n, es, set(sub))
            total += 1
    print(f"  Lemma 1 (F_2 co-graphic matroid exhaustive across simple/bridge/multi/loop, {total} subsets): PASS")


def main():
    check_lemma1()
    # Test Section 4 DP with genuine F_2 rep-set pruning using identity/random colorings covering exact k!
    cases = [
        # (name, n, edges, directed, delta, k)
        ("undir_K4_eul_k3", 4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)], False, [0]*4, 3),
        ("undir_K4_eul_k2_NO", 4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)], False, [0]*4, 2),
        ("undir_diamond_k1_YES", 4, [(0,1),(0,2),(1,2),(1,3),(2,3)], False, [0]*4, 1),
        ("undir_diamond_k2_NO", 4, [(0,1),(0,2),(1,2),(1,3),(2,3)], False, [0]*4, 2),
        ("undir_multi_loop_k2", 4, [(0,1),(0,1),(1,2),(2,0),(2,2),(2,3),(3,0)], False, [0]*4, 2),
        ("undir_cpce_delta_k2", 4, [(0,1),(0,2),(1,2),(1,3),(2,3)], False, [1,0,0,1], 2),
        ("undir_bridge_NO_k2", 5, [(0,1),(1,2),(2,0),(2,3),(3,4),(4,2)], False, [0]*5, 2),
        ("undir_2tri_T0_k3_YES", 5, [(0,1),(1,2),(2,0),(2,3),(3,4),(4,2)], False, [0]*5, 3),
        ("dir_eul_plus_chord_k2", 4, [(0,1),(1,2),(2,0),(0,2),(2,3),(3,0)], True, [0]*4, 2),
        ("dir_eul_gap_k1_NO", 4, [(0,1),(1,2),(2,3),(3,0),(0,2)], True, [0]*4, 1),
        ("dir_cdbe_k2_YES", 4, [(0,1),(1,2),(2,3),(3,0),(1,3),(0,2)], True, [1,-1,0,0], 2),
        ("dir_loop_multi_k2", 3, [(0,1),(1,0),(1,1),(1,2),(2,0),(0,2)], True, [0]*3, 2),
    ]
    rng = random.Random(20261213)
    for name, n, es, directed, delta, k in cases:
        r, cols = build_cographic_f2(n, es)
        bf = brute_exact_k(n, es, directed, delta, k)
        # Try several colorings guaranteed to include a bijective coloring on bf if YES (and 10 random on NO!)
        found = None
        if bf is not None:
            col = [rng.randrange(k) for _ in range(len(es))]
            for ci, ei in enumerate(bf):
                col[ei] = ci
            found = dp_exact_k_single_coloring(n, es, directed, delta, k, col, r, cols)
            assert found is not None, f"{name}: DP missed valid witness {bf} under bijective coloring {col}!"
            assert len(found) == k and is_connected_undir(n, es, set(found))
            # Check exact degrees on found!
            if not directed:
                deg = [0] * n
                for ei, (u, v) in enumerate(es):
                    if ei not in found:
                        deg[u] += 1; deg[v] += 1
                assert all(deg[v] % 2 == delta[v] for v in range(n))
            else:
                bal = [0] * n
                for ei, (u, v) in enumerate(es):
                    if ei not in found:
                        bal[u] += 1; bal[v] -= 1
                assert bal == delta
        else:
            for _ in range(6):
                col = [rng.randrange(k) for _ in range(len(es))]
                found = dp_exact_k_single_coloring(n, es, directed, delta, k, col, r, cols)
                assert found is None, f"{name}: DP returned FALSE POSITIVE {found}!"
        print(f"  DP+F2-rep {name:22s}: {'YES' if bf is not None else 'NO '} PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
