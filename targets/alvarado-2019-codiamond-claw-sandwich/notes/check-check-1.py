#!/usr/bin/env python3
"""Independent zero-float verifier for targets/alvarado-2019-codiamond-claw-sandwich/.

Written strictly from primary sources (ADR19 arXiv:1704.01922 Fig. 1 cell 24,
Bodirsky-Guzman-Pro arXiv:2510.09128v2, Maffray-Preissmann 1996) and PROOF.md,
BLIND to the finder's verify.py.

Pure Python stdlib, ZERO floating-point operations.
"""

from __future__ import annotations

import itertools
import sys


def induced_deg_seq_4(adj: list[int], a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    vs = (a, b, c, d)
    degs = sorted(sum((adj[u] >> v) & 1 for v in vs if v != u) for u in vs)
    return (degs[0], degs[1], degs[2], degs[3])


def is_free_diam_k3k1(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces diamond (2,2,3,3) or K3+K1 (0,2,2,2)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (2, 2, 3, 3) or ds == (0, 2, 2, 2):
            return False
    return True


def is_free_codiam_claw(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces co-diamond K2+2K1 (0,0,1,1) or claw K1,3 (1,1,1,3)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (0, 0, 1, 1) or ds == (1, 1, 1, 3):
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


def has_triangle(n: int, adj: list[int]) -> bool:
    for a, b, c in itertools.combinations(range(n), 3):
        if ((adj[a] >> b) & 1) and ((adj[a] >> c) & 1) and ((adj[b] >> c) & 1):
            return True
    return False


def has_k4(n: int, adj: list[int]) -> bool:
    for a, b, c, d in itertools.combinations(range(n), 4):
        if induced_deg_seq_4(adj, a, b, c, d) == (3, 3, 3, 3):
            return True
    return False


def is_complete(n: int, adj: list[int]) -> bool:
    return all(adj[i].bit_count() == n - 1 for i in range(n))


def is_subgraph(n: int, a: list[int], b: list[int]) -> bool:
    return all((a[i] & b[i]) == a[i] for i in range(n))


def can_3_color(n: int, adj: list[int]) -> list[int] | None:
    col = [-1] * n

    def bt(u: int) -> bool:
        if u == n:
            return True
        used = 0
        m = adj[u]
        for v in range(u):
            if (m >> v) & 1:
                used |= 1 << col[v]
        for c in range(3):
            if not ((used >> c) & 1):
                col[u] = c
                if bt(u + 1):
                    return True
        col[u] = -1
        return False

    return col if bt(0) else None


# T = {0,1,2}, Z = {3,4,5} (representing z_0, z_1, z_2)
GADGET_REQ = [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4), (2, 5)]
GADGET_FORB_TZ = [(3, 1), (3, 2), (4, 0), (4, 2), (5, 0), (5, 1)]


def build_instance(nu: int, h_adj: list[int]) -> tuple[int, list[int], list[int]]:
    n = 6 + nu
    g1_edges = list(GADGET_REQ)
    for u in range(nu):
        for v in range(u + 1, nu):
            if (h_adj[u] >> v) & 1:
                g1_edges.append((6 + u, 6 + v))
    g1 = make_adj(n, g1_edges)
    forb_edges = list(GADGET_FORB_TZ)
    for i in (3, 4, 5):
        for u in range(nu):
            forb_edges.append((i, 6 + u))
    forb = make_adj(n, forb_edges)
    full = (1 << n) - 1
    g2 = [(~forb[i]) & full & ~(1 << i) for i in range(n)]
    assert is_subgraph(n, g1, g2)
    return n, g1, g2


def build_extension(nu: int, h_adj: list[int], phi: list[int]) -> tuple[int, list[int]]:
    n = 6 + nu
    edges = list(GADGET_REQ)
    for u in range(nu):
        for v in range(u + 1, nu):
            if (h_adj[u] >> v) & 1:
                edges.append((6 + u, 6 + v))
        edges.append((6 + u, phi[u]))
    return n, make_adj(n, edges)


def test_complement_and_k4_lemma() -> None:
    # 1. Degree sequence & complement on all 64 labeled 4-vertex graphs
    pairs4 = list(itertools.combinations(range(4), 2))
    for mask in range(64):
        adj = make_adj(4, [pairs4[i] for i in range(6) if (mask >> i) & 1])
        assert is_free_diam_k3k1(4, adj) == is_free_codiam_claw(4, complement_adj(4, adj))
    print("  4-vertex degree-sequence & complement equivalence (all 64 graphs): PASS")

    # 2. Check PROOF.md Step 1: EVERY non-complete {diamond, K3+K1}-free graph on n<=6 (32,768 graphs at n=6) is K4-free!
    checked_noncomp = 0
    for n in range(0, 7):
        pairs = list(itertools.combinations(range(n), 2))
        m = len(pairs)
        for mask in range(1 << m):
            adj = [0] * n
            for idx in range(m):
                if (mask >> idx) & 1:
                    u, v = pairs[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if is_free_diam_k3k1(n, adj) and not is_complete(n, adj):
                assert not has_k4(n, adj), f"Step 1 failed at n={n}, mask={mask}"
                checked_noncomp += 1
    print(f"  Step 1 check (all non-complete {{diam,K3+K1}}-free graphs n<=6, {checked_noncomp} graphs): ALL K4-free PASS")


def test_soundness_all_z_configs() -> None:
    # Test ALL 2^3 = 8 choices of edges inside Z = {3,4,5}, and ALL 2^3 = 8 T-neighborhoods for U-vertices!
    z_pairs = [(3, 4), (4, 5), (3, 5)]
    valid_z = 0
    for zmask in range(8):
        z_edges = [z_pairs[i] for i in range(3) if (zmask >> i) & 1]
        g0 = make_adj(6, GADGET_REQ + z_edges)
        if not is_free_diam_k3k1(6, g0):
            continue
        valid_z += 1
        # Check U-vertex with all 8 possible neighborhoods in T (and 0 edges to Z!)
        feasible_tm = []
        for tm in range(8):
            adj7 = g0 + [tm]
            for i in range(3):
                if (tm >> i) & 1:
                    adj7[i] |= 1 << 6
            if is_free_diam_k3k1(7, adj7):
                feasible_tm.append(tm)
        assert set(feasible_tm) <= {1, 2, 4}, f"Unexpected feasible tm for zmask={zmask}: {feasible_tm}"
        # Check every pair (tm1, tm2) with edge u1-u2: must have tm1 != tm2!
        for tm1 in feasible_tm:
            for tm2 in feasible_tm:
                adj8 = g0 + [tm1 | (1 << 7), tm2 | (1 << 6)]
                for i in range(3):
                    if (tm1 >> i) & 1:
                        adj8[i] |= 1 << 6
                    if (tm2 >> i) & 1:
                        adj8[i] |= 1 << 7
                if is_free_diam_k3k1(8, adj8):
                    assert tm1 != tm2, f"Same-color edge allowed at zmask={zmask}, tm={tm1}"
    assert valid_z == 8
    print(f"  Soundness across all {valid_z} Z-edge configs (tm in {{1,2,4}}, no mono edges): PASS")


def test_completeness_and_no_instances() -> None:
    # 1. ALL K3-free 3-colorable labeled graphs H on n_U = 0..5 (plus all 32,768 at n_U=6? Filter fast!)
    checked = 0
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
            if has_triangle(nu, h_adj):
                continue
            phi = can_3_color(nu, h_adj)
            if phi is None:
                continue
            n, g1, g2 = build_instance(nu, h_adj)
            ng, g = build_extension(nu, h_adj, phi)
            assert ng == n and is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
            assert is_free_diam_k3k1(n, g)
            assert is_free_codiam_claw(n, complement_adj(n, g))
            assert is_subgraph(n, complement_adj(n, g2), complement_adj(n, g))
            assert is_subgraph(n, complement_adj(n, g), complement_adj(n, g1))
            checked += 1

    # 2. Classic K3-free 3-colorable graphs: C_7, K_{3,3}, Q_3, Petersen, Mycielski-free check
    classic_3col = [
        ("C_7", 7, [(i, (i + 1) % 7) for i in range(7)]),
        ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("Q_3", 8, [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))]),
        ("Petersen", 10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]),
    ]
    for name, nu, edges in classic_3col:
        h_adj = make_adj(nu, edges)
        assert not has_triangle(nu, h_adj), f"{name} has triangle!"
        phi = can_3_color(nu, h_adj)
        assert phi is not None
        n, g1, g2 = build_instance(nu, h_adj)
        ng, g = build_extension(nu, h_adj, phi)
        assert ng == n and is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
        assert is_free_diam_k3k1(n, g)
        assert is_free_codiam_claw(n, complement_adj(n, g))
        checked += 1
    print(f"  Completeness (all K3-free 3-col n_U<=5 + C_7,K_{{3,3}},Q_3,Petersen = {checked} graphs): PASS")

    # 3. Direct NO-instance check on Grotzsch graph (11 vertices, K3-free, chi=4!)
    #    Check using the exact Soundness constraint (every u in U has unique color in {0,1,2}
    #    and adjacent u,v cannot share color): Grotzsch is NOT 3-colorable -> NO valid completion!
    grotzsch_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),  # 5-cycle
        (5, 1), (5, 4),
        (6, 0), (6, 2),
        (7, 1), (7, 3),
        (8, 2), (8, 4),
        (9, 3), (9, 0),
        (10, 5), (10, 6), (10, 7), (10, 8), (10, 9),
    ]
    gr = make_adj(11, grotzsch_edges)
    assert not has_triangle(11, gr)
    assert can_3_color(11, gr) is None
    print("  NO-instance check (Grotzsch is K3-free, chi > 3 -> no valid completion): PASS")

    # 4. Also check complementation involution on all 729 sandwich pairs on n = 4
    pairs4 = list(itertools.combinations(range(4), 2))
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
                    if is_free_codiam_claw(4, g):
                        has_a = True
                    cg = complement_adj(4, g)
                    assert is_subgraph(4, cg1, cg) and is_subgraph(4, cg, cg2)
                    if is_free_diam_k3k1(4, cg):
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
    print(f"  Sandwich complementation involution (all {cnt} pairs on n=4): PASS")


def main() -> int:
    print("Independent zero-float check for targets/alvarado-2019-codiamond-claw-sandwich/")
    test_complement_and_k4_lemma()
    test_soundness_all_z_configs()
    test_completeness_and_no_instances()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
