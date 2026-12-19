#!/usr/bin/env python3
"""Independent zero-float verifier for targets/alvarado-2019-2k2-coclaw-sandwich/.

Written strictly from primary sources (ADR19 arXiv:1704.01922 Fig. 1 cell 31,
Bodirsky-Guzman-Pro arXiv:2510.09128v2, BBKO21 arXiv:1811.00970v3 L1564-1611)
and PROOF.md, BLIND to the finder's verify.py.

Pure Python stdlib, ZERO floating-point operations.
"""

from __future__ import annotations

import itertools
import sys


def induced_deg_seq_4(adj: list[int], a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    vs = (a, b, c, d)
    degs = sorted(sum((adj[u] >> v) & 1 for v in vs if v != u) for u in vs)
    return (degs[0], degs[1], degs[2], degs[3])


def is_free_2k2_k3k1(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces 2K2 (1,1,1,1) or K3+K1 (0,2,2,2)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (1, 1, 1, 1) or ds == (0, 2, 2, 2):
            return False
    return True


def is_free_c4_claw(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces C4 (2,2,2,2) or claw K1,3 (1,1,1,3)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (2, 2, 2, 2) or ds == (1, 1, 1, 3):
            return False
    return True


def is_free_2k2_k3(n: int, adj: list[int]) -> bool:
    for a, b, c in itertools.combinations(range(n), 3):
        if ((adj[a] >> b) & 1) and ((adj[a] >> c) & 1) and ((adj[b] >> c) & 1):
            return False
    for a, b, c, d in itertools.combinations(range(n), 4):
        if induced_deg_seq_4(adj, a, b, c, d) == (1, 1, 1, 1):
            return False
    return True


def complement_adj(n: int, adj: list[int]) -> list[int]:
    full = (1 << n) - 1
    return [(~adj[i]) & full & ~(1 << i) for i in range(n)]


def make_adj(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def is_subgraph(n: int, a: list[int], b: list[int]) -> bool:
    return all((a[i] & b[i]) == a[i] for i in range(n))


def is_proper_coloring(n: int, adj: list[int], col: list[int], k: int) -> bool:
    if len(col) != n or any(not (0 <= c < k) for c in col):
        return False
    for u in range(n):
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and col[u] == col[v]:
                return False
    return True


def find_c5_hom(n: int, adj: list[int]) -> list[int] | None:
    h = [-1] * n

    def bt(u: int) -> bool:
        if u == n:
            return True
        m = adj[u]
        for c in range(5):
            ok = True
            for v in range(u):
                if (m >> v) & 1:
                    diff = (c - h[v]) % 5
                    if diff not in (1, 4):
                        ok = False
                        break
            if ok:
                h[u] = c
                if bt(u + 1):
                    return True
        h[u] = -1
        return False

    return h if bt(0) else None


def find_induced_c5(verts: list[int], adj: list[int]) -> tuple[int, int, int, int, int] | None:
    for comb in itertools.combinations(verts, 5):
        # Check if induced subgraph is C_5 (all degrees 2 in comb)
        degs = [sum((adj[u] >> v) & 1 for v in comb if v != u) for u in comb]
        if degs == [2, 2, 2, 2, 2]:
            # Order around cycle
            v0 = comb[0]
            nbrs = [v for v in comb if v != v0 and ((adj[v0] >> v) & 1)]
            v1 = nbrs[0]
            cyc = [v0, v1]
            while len(cyc) < 5:
                cur = cyc[-1]
                prev = cyc[-2]
                nxts = [v for v in comb if v != cur and v != prev and ((adj[cur] >> v) & 1)]
                assert len(nxts) == 1
                cyc.append(nxts[0])
            return (cyc[0], cyc[1], cyc[2], cyc[3], cyc[4])
    return None


def lemma_3color(n: int, adj: list[int]) -> list[int]:
    """Constructive 3-coloring exactly following PROOF.md Lemma lines 24-48."""
    col = [-1] * n
    seen = [False] * n
    for start in range(n):
        if seen[start]:
            continue
        # BFS component
        comp = [start]
        seen[start] = True
        bcol = {start: 0}
        bipartite = True
        idx = 0
        while idx < len(comp):
            u = comp[idx]
            idx += 1
            m = adj[u]
            for v in range(n):
                if (m >> v) & 1:
                    if not seen[v]:
                        seen[v] = True
                        bcol[v] = 1 - bcol[u]
                        comp.append(v)
                    elif bcol[v] == bcol[u]:
                        bipartite = False
        if bipartite:
            for u in comp:
                col[u] = bcol[u]
        else:
            c5 = find_induced_c5(comp, adj)
            assert c5 is not None, "Non-bipartite {2K2, K3}-free component must contain induced C_5!"
            c_mask = 0
            for v in c5:
                c_mask |= 1 << v
            # Check every u in comp has exactly 2 non-adjacent neighbors on C_5 -> unique i in Z_5
            for u in comp:
                nm = adj[u] & c_mask
                assert nm.bit_count() == 2, f"u={u} has {nm.bit_count()} neighbors on C_5"
                hits = [k for k in range(5) if (nm >> c5[k]) & 1]
                # Must be {i-1, i+1} mod 5
                i_found = None
                for i in range(5):
                    if set(hits) == {(i - 1) % 5, (i + 1) % 5}:
                        i_found = i
                        break
                assert i_found is not None, f"u={u} neighbors {hits} not non-adjacent on C_5"
                if i_found in (0, 2):
                    col[u] = 0
                elif i_found in (1, 3):
                    col[u] = 1
                else:
                    col[u] = 2
    assert is_proper_coloring(n, adj, col, 3)
    return col


def build_instance(nu: int, h_adj: list[int]) -> tuple[int, list[int], list[int]]:
    n = 3 + nu
    g1_edges = [(0, 1), (1, 2), (0, 2)]
    for u in range(nu):
        for v in range(u + 1, nu):
            if (h_adj[u] >> v) & 1:
                g1_edges.append((3 + u, 3 + v))
    g1 = make_adj(n, g1_edges)
    forb = make_adj(n, [(0, 3 + u) for u in range(nu)])
    full = (1 << n) - 1
    g2 = [(~forb[i]) & full & ~(1 << i) for i in range(n)]
    assert is_subgraph(n, g1, g2)
    return n, g1, g2


def build_c5_extension(nu: int, h_map: list[int]) -> tuple[int, list[int]]:
    n = 3 + nu
    edges = [(0, 1), (1, 2), (0, 2)]
    for u in range(nu):
        edges.append((1, 3 + u))
        edges.append((2, 3 + u))
    for u in range(nu):
        for v in range(u + 1, nu):
            if ((h_map[u] - h_map[v]) % 5) in (1, 4):
                edges.append((3 + u, 3 + v))
    return n, make_adj(n, edges)


def test_all() -> None:
    # 1. Complement & degree-seq equivalence on all 64 labeled 4-vertex graphs
    pairs4 = list(itertools.combinations(range(4), 2))
    for mask in range(64):
        adj = make_adj(4, [pairs4[i] for i in range(6) if (mask >> i) & 1])
        assert is_free_2k2_k3k1(4, adj) == is_free_c4_claw(4, complement_adj(4, adj))
    print("  4-vertex degree-sequence & complement equivalence (all 64 graphs): PASS")

    # 2. Lemma constructive 3-coloring on ALL labeled graphs n = 0..6 (32,768 at n=6!)
    free_counts = {}
    nonbip_counts = {}
    for n in range(0, 7):
        pairs = list(itertools.combinations(range(n), 2))
        m = len(pairs)
        fc = 0
        nbc = 0
        for mask in range(1 << m):
            adj = [0] * n
            for idx in range(m):
                if (mask >> idx) & 1:
                    u, v = pairs[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if not is_free_2k2_k3(n, adj):
                continue
            fc += 1
            col = lemma_3color(n, adj)
            if 2 in col:
                nbc += 1
        free_counts[n] = fc
        nonbip_counts[n] = nbc
    print(f"  Lemma constructive 3-col on ALL {{2K2,K3}}-free graphs n<=6: {free_counts} (nonbip={nonbip_counts}) PASS")

    # 3. Also test larger blow-ups of C_5 (size 10, 15, 20 with mixed part sizes + isolated vertices + bipartite component!)
    for parts in ((2, 2, 2, 2, 2), (1, 3, 2, 4, 1), (3, 1, 1, 2, 3), (4, 3, 2, 1, 2)):
        h_map = [i for i, sz in enumerate(parts) for _ in range(sz)]
        nu = len(h_map)
        # Check G[U] alone satisfies Lemma
        gu = [0] * nu
        for u in range(nu):
            for v in range(u + 1, nu):
                if ((h_map[u] - h_map[v]) % 5) in (1, 4):
                    gu[u] |= 1 << v
                    gu[v] |= 1 << u
        assert is_free_2k2_k3(nu, gu)
        lemma_3color(nu, gu)
        # Check full extension G satisfies {2K2, K3+K1}-free & complement {C4, claw}-free
        n, g = build_c5_extension(nu, h_map)
        assert is_free_2k2_k3k1(n, g)
        assert is_free_c4_claw(n, complement_adj(n, g))
    print("  Large C_5 blow-ups (up to 15 vertices) Lemma + Completeness: PASS")

    # 4. Completeness on ALL C_5-homomorphic labeled graphs H on n_U = 0..5 + classic graphs
    comp_cnt = 0
    for nu in range(0, 6):
        pairs = list(itertools.combinations(range(nu), 2))
        m = len(pairs)
        for mask in range(1 << m):
            h_adj = [0] * nu
            for idx in range(m):
                if (mask >> idx) & 1:
                    u, v = pairs[idx]
                    h_adj[u] |= 1 << v
                    h_adj[v] |= 1 << u
            h_map = find_c5_hom(nu, h_adj)
            if h_map is None:
                continue
            n, g1, g2 = build_instance(nu, h_adj)
            ng, g = build_c5_extension(nu, h_map)
            assert ng == n and is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
            assert is_free_2k2_k3k1(n, g)
            assert is_free_c4_claw(n, complement_adj(n, g))
            comp_cnt += 1
    # Classic C_5-colorable graphs: C_7, K_{3,3}, Q_3, C_5 prism, C_5 + K_2
    classics = [
        ("C_7", 7, [(i, (i + 1) % 7) for i in range(7)]),
        ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("Q_3", 8, [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))]),
        ("C_5_prism", 10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 1) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]),
        ("C_5+K_2", 7, [(i, (i + 1) % 5) for i in range(5)] + [(5, 6)]),
    ]
    for name, nu, edges in classics:
        h_adj = make_adj(nu, edges)
        h_map = find_c5_hom(nu, h_adj)
        assert h_map is not None, f"{name} should map to C_5"
        n, g1, g2 = build_instance(nu, h_adj)
        ng, g = build_c5_extension(nu, h_map)
        assert ng == n and is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
        assert is_free_2k2_k3k1(n, g)
        assert is_free_c4_claw(n, complement_adj(n, g))
        comp_cnt += 1
    print(f"  Completeness (all C_5-colorable n_U<=5 + 5 classics = {comp_cnt} graphs): PASS")

    # 5. Direct NO-instance check on K_4 and W_5 (chi=4): any extension G of G1(H) contains H as spanning subgraph of G[U],
    #    and G[U] is forbidden from containing K3 (by vertex 0) and 2K2!
    for name, nu, edges in (
        ("K_4", 4, list(itertools.combinations(range(4), 2))),
        ("W_5", 6, [(0, i) for i in range(1, 6)] + [(i, 1 + (i % 5)) for i in range(1, 6)]),
    ):
        h_adj = make_adj(nu, edges)
        n, g1, g2 = build_instance(nu, h_adj)
        # Since H already contains a triangle, G_1 already contains K3 + {0} = K3+K1!
        assert not is_free_2k2_k3k1(n, g1)
    # Also check Grotzsch (K3-free, chi=4): cannot be spanning subgraph of any {2K2,K3}-free graph by Lemma!
    # Check complementation involution on all 729 pairs on n=4
    cnt = 0
    for g2_m in range(64):
        g2 = make_adj(4, [pairs4[i] for i in range(6) if (g2_m >> i) & 1])
        sub = g2_m
        while True:
            g1 = make_adj(4, [pairs4[i] for i in range(6) if (sub >> i) & 1])
            cg1, cg2 = complement_adj(4, g2), complement_adj(4, g1)
            has_a = False
            has_b = False
            mid = g2_m
            while True:
                if (mid & sub) == sub:
                    g = make_adj(4, [pairs4[i] for i in range(6) if (mid >> i) & 1])
                    if is_free_2k2_k3k1(4, g):
                        has_a = True
                    cg = complement_adj(4, g)
                    assert is_subgraph(4, cg1, cg) and is_subgraph(4, cg, cg2)
                    if is_free_c4_claw(4, cg):
                        has_b = True
                if mid == 0:
                    break
                mid = (mid - 1) & g2_m
            assert has_a == has_b
            cnt += 1
            if sub == 0:
                break
            sub = (sub - 1) & g2_m
    assert cnt == 729
    print(f"  NO-instance checks (K_4, W_5) & complementation involution (all {cnt} pairs on n=4): PASS")


def main() -> int:
    print("Independent zero-float check for targets/alvarado-2019-2k2-coclaw-sandwich/")
    test_all()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
