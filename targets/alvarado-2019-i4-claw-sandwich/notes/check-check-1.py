#!/usr/bin/env python3
"""Independent zero-float verifier for targets/alvarado-2019-i4-claw-sandwich/.

Written strictly from primary sources (ADR19 arXiv:1704.01922 Fig. 1 cell 15,
Bodirsky-Guzman-Pro arXiv:2510.09128v2, BBKO21 arXiv:1811.00970v3) and PROOF.md,
BLIND to the finder's verify.py and notes/*.py.

Pure stdlib, ZERO floating-point operations.
"""

from __future__ import annotations

import itertools
import sys


# ---------------------------------------------------------------------------
# Exact graph predicates (bitmask adjacency lists)
# ---------------------------------------------------------------------------

def induced_deg_seq_4(adj: list[int], a: int, b: int, c: int, d: int) -> tuple[int, int, int, int]:
    vs = (a, b, c, d)
    degs = []
    for u in vs:
        m = adj[u]
        degs.append(sum((m >> v) & 1 for v in vs if v != u))
    degs.sort()
    return (degs[0], degs[1], degs[2], degs[3])


def is_free_k4_k3k1(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces K4 (3,3,3,3) or K3+K1 (0,2,2,2)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (3, 3, 3, 3) or ds == (0, 2, 2, 2):
            return False
    return True


def is_free_i4_claw(n: int, adj: list[int]) -> bool:
    """True iff no 4-subset induces I4 (0,0,0,0) or claw K_{1,3} (1,1,1,3)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        ds = induced_deg_seq_4(adj, a, b, c, d)
        if ds == (0, 0, 0, 0) or ds == (1, 1, 1, 3):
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


def add_edge(adj: list[int], u: int, v: int) -> None:
    adj[u] |= 1 << v
    adj[v] |= 1 << u


def is_subgraph(n: int, a: list[int], b: list[int]) -> bool:
    return all((a[i] & b[i]) == a[i] for i in range(n))


def can_k_color(n: int, adj: list[int], k: int) -> list[int] | None:
    col = [-1] * n

    def bt(u: int) -> bool:
        if u == n:
            return True
        used = 0
        m = adj[u]
        for v in range(u):
            if (m >> v) & 1:
                used |= 1 << col[v]
        for c in range(k):
            if not ((used >> c) & 1):
                col[u] = c
                if bt(u + 1):
                    return True
        col[u] = -1
        return False

    return col if bt(0) else None


# ---------------------------------------------------------------------------
# Reduction construction from PROOF.md (lines 30-39)
# ---------------------------------------------------------------------------

# T = {0, 1, 2}, D_0 = {3, 4, 5} (representing d_0, d_1, d_2)
GADGET_REQ_EDGES = [
    (0, 1), (1, 2), (0, 2),
    (3, 1), (3, 2),  # d_0 to {1, 2}
    (4, 0), (4, 2),  # d_1 to {0, 2}
    (5, 0), (5, 1),  # d_2 to {0, 1}
]
GADGET_FORB_EDGES = [
    (3, 0), (4, 1), (5, 2),
    (3, 4), (4, 5), (3, 5),
]


def build_instance(nu: int, h_adj: list[int]) -> tuple[int, list[int], list[int]]:
    n = 6 + nu
    g1_edges = list(GADGET_REQ_EDGES)
    for u in range(nu):
        m = h_adj[u]
        for v in range(u + 1, nu):
            if (m >> v) & 1:
                g1_edges.append((6 + u, 6 + v))
    g1 = make_adj(n, g1_edges)
    forb = make_adj(n, GADGET_FORB_EDGES)
    full = (1 << n) - 1
    g2 = [(~forb[i]) & full & ~(1 << i) for i in range(n)]
    assert is_subgraph(n, g1, g2)
    return n, g1, g2


def build_complete_extension(nu: int, phi: list[int]) -> tuple[int, list[int]]:
    n = 6 + nu
    edges = list(GADGET_REQ_EDGES)
    for u in range(nu):
        c = phi[u]
        assert 0 <= c <= 2
        edges.append((6 + u, c))
        edges.append((6 + u, 3 + c))
    for u in range(nu):
        for v in range(u + 1, nu):
            if phi[u] != phi[v]:
                edges.append((6 + u, 6 + v))
    return n, make_adj(n, edges)


def proof_color_class(dm: int) -> int:
    """Assign least index c in {0..4} such that type with D_0-mask dm belongs to C_c.

    Bit i of dm corresponds to d_i (i in {0, 1, 2}).
    """
    if dm == 0:
        return 0
    if dm == 7:
        return 4
    for i in range(3):
        in_i = (dm >> i) & 1
        in_prev = (dm >> ((i - 1) % 3)) & 1
        if in_i and not in_prev:
            return i + 1
    raise AssertionError(f"Unreachable dm={dm}")


def test_gadget_and_soundness() -> None:
    # 1. Verify degree sequence characterization on ALL 2^6 = 64 labeled 4-vertex graphs
    for mask in range(64):
        pairs = list(itertools.combinations(range(4), 2))
        edges = [pairs[i] for i in range(6) if (mask >> i) & 1]
        adj = make_adj(4, edges)
        c_adj = complement_adj(4, adj)
        assert is_free_k4_k3k1(4, adj) == is_free_i4_claw(4, c_adj)
    print("  4-vertex degree-sequence & complement equivalence (all 64 graphs): PASS")

    # 2. Base 6-vertex gadget (U = empty)
    g0 = make_adj(6, GADGET_REQ_EDGES)
    assert is_free_k4_k3k1(6, g0)
    assert is_free_i4_claw(6, complement_adj(6, g0))
    print("  Base 6-vertex gadget (U=empty) is {K4, K3+K1}-free (comp {I4, claw}-free): PASS")

    # 3. Exhaustive 64 U-types (tm in 0..7, dm in 0..7)
    feasible: list[tuple[int, int]] = []
    for tm in range(8):
        for dm in range(8):
            nm = tm | (dm << 3)
            adj7 = g0 + [nm]
            for v in range(6):
                if (nm >> v) & 1:
                    adj7[v] |= 1 << 6
            if is_free_k4_k3k1(7, adj7):
                feasible.append((tm, dm))
                # Verify claims in PROOF.md lines 73-76 & 82-84:
                if dm == 0:
                    assert tm.bit_count() == 2
                if dm == 7:
                    assert tm.bit_count() == 1
    assert len(feasible) == 18, f"Expected 18 feasible types, got {len(feasible)}"

    # Check C_0..C_4 forms a partition of the 18 feasible types
    buckets: dict[int, list[tuple[int, int]]] = {c: [] for c in range(5)}
    for tm, dm in feasible:
        hits = []
        if dm == 0:
            hits.append(0)
        for i in range(3):
            if ((dm >> i) & 1) and not ((dm >> ((i - 1) % 3)) & 1):
                hits.append(i + 1)
        if dm == 7:
            hits.append(4)
        assert len(hits) == 1, f"Type {(tm, dm)} hit {hits}"
        buckets[hits[0]].append((tm, dm))
    print(f"  Exact feasible U-types: {len(feasible)} (class sizes {[len(buckets[c]) for c in range(5)]}): PASS")

    # 4. Exhaustive pairwise soundness check over ALL ordered pairs (with replacement!) of feasible types
    safe_adj_pairs = 0
    for tau1 in feasible:
        for tau2 in feasible:
            tm1, dm1 = tau1
            tm2, dm2 = tau2
            nm1 = tm1 | (dm1 << 3)
            nm2 = tm2 | (dm2 << 3)
            adj8 = g0 + [nm1 | (1 << 7), nm2 | (1 << 6)]
            for v in range(6):
                if (nm1 >> v) & 1:
                    adj8[v] |= 1 << 6
                if (nm2 >> v) & 1:
                    adj8[v] |= 1 << 7
            if is_free_k4_k3k1(8, adj8):
                safe_adj_pairs += 1
                assert proof_color_class(dm1) != proof_color_class(dm2), (
                    f"Soundness FAIL: {tau1} and {tau2} can be adjacent in same class!"
                )
    print(f"  Exhaustive pairwise soundness ({safe_adj_pairs} feasible adjacent pairs across 18x18): PASS")


def test_completeness_and_end_to_end() -> None:
    # 1. Complete 3-partite extensions on K_{p,q,r} for 0 <= p <= q <= r, p+q+r <= 11
    c3p = 0
    for total in range(0, 12):
        for p in range(total + 1):
            for q in range(p, total - p + 1):
                r = total - p - q
                if r < q:
                    continue
                phi = [0] * p + [1] * q + [2] * r
                n, g = build_complete_extension(total, phi)
                assert is_free_k4_k3k1(n, g), f"Completeness FAIL for K_{{{p},{q},{r}}}"
                assert is_free_i4_claw(n, complement_adj(n, g))
                # Check sandwich containment for H = K_{p,q,r}
                h_adj = [0] * total
                for u in range(total):
                    for v in range(u + 1, total):
                        if phi[u] != phi[v]:
                            add_edge(h_adj, u, v)
                ng, g1, g2 = build_instance(total, h_adj)
                assert ng == n
                assert is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
                # Complement sandwich containment
                assert is_subgraph(n, complement_adj(n, g2), complement_adj(n, g))
                assert is_subgraph(n, complement_adj(n, g), complement_adj(n, g1))
                c3p += 1
    print(f"  Completeness on K_{{p,q,r}} (n_U <= 11, {c3p} graphs + complements): PASS")

    # 2. All labeled graphs H on n_U = 0..4 (and all 1024 on n_U = 5!)
    tri_col_checked = 0
    for nu in range(0, 6):
        pairs = list(itertools.combinations(range(nu), 2))
        m = len(pairs)
        for mask in range(1 << m):
            h_adj = [0] * nu
            for i in range(m):
                if (mask >> i) & 1:
                    add_edge(h_adj, pairs[i][0], pairs[i][1])
            phi = can_k_color(nu, h_adj, 3)
            if phi is not None:
                n, g1, g2 = build_instance(nu, h_adj)
                ng, g = build_complete_extension(nu, phi)
                assert ng == n and is_subgraph(n, g1, g) and is_subgraph(n, g, g2)
                assert is_free_k4_k3k1(n, g)
                assert is_free_i4_claw(n, complement_adj(n, g))
                tri_col_checked += 1
    print(f"  All 3-colorable labeled graphs H (n_U = 0..5, {tri_col_checked} instances): PASS")

    # 3. Direct non-existence check for K_6 (not 5-colorable): prove via backtracking
    #    that NO assignment of U-types from the 18 feasible types satisfies K_6!
    #    (Since K_6 is a clique on U, all 6 vertices need distinct classes in {0..4} — impossible!)
    g0 = make_adj(6, GADGET_REQ_EDGES)
    feasible: list[tuple[int, int]] = []
    for tm in range(8):
        for dm in range(8):
            nm = tm | (dm << 3)
            adj7 = g0 + [nm]
            for v in range(6):
                if (nm >> v) & 1:
                    adj7[v] |= 1 << 6
            if is_free_k4_k3k1(7, adj7):
                feasible.append((tm, dm))
    # Precompute compatibility among adjacent U-vertices
    compat = [[False] * len(feasible) for _ in range(len(feasible))]
    for i, (tm1, dm1) in enumerate(feasible):
        nm1 = tm1 | (dm1 << 3)
        for j, (tm2, dm2) in enumerate(feasible):
            nm2 = tm2 | (dm2 << 3)
            adj8 = g0 + [nm1 | (1 << 7), nm2 | (1 << 6)]
            for v in range(6):
                if (nm1 >> v) & 1:
                    adj8[v] |= 1 << 6
                if (nm2 >> v) & 1:
                    adj8[v] |= 1 << 7
            compat[i][j] = is_free_k4_k3k1(8, adj8)

    # Check max clique size of compat graph over all 18 feasible types (must be <= 5!)
    max_clique = 0
    for r in range(6, 1, -1):
        found_r = False
        for comb in itertools.combinations(range(len(feasible)), r):
            if all(compat[comb[a]][comb[b]] for a in range(r) for b in range(a + 1, r)):
                found_r = True
                max_clique = max(max_clique, r)
                break
        if found_r:
            break
    assert max_clique <= 5, f"Found compatible clique of size {max_clique} > 5!"
    print(f"  Max compatible clique among all 18 feasible types = {max_clique} (<= 5, hence K_6 impossible): PASS")


def test_sandwich_complement_involution() -> None:
    # Check complementation equivalence on ALL pairs (G1, G2) with G1 <= G2 on n = 4 vertices!
    pairs = list(itertools.combinations(range(4), 2))
    checked = 0
    for g2_mask in range(64):
        g2 = make_adj(4, [pairs[i] for i in range(6) if (g2_mask >> i) & 1])
        # Enumerate submasks of g2_mask
        sub = g2_mask
        while True:
            g1 = make_adj(4, [pairs[i] for i in range(6) if (sub >> i) & 1])
            # Exists {I4, claw}-free G with g1 <= G <= g2?
            has_i4c = False
            has_k4k = False
            cg1 = complement_adj(4, g2)
            cg2 = complement_adj(4, g1)
            mid = g2_mask
            while True:
                if (mid & sub) == sub:
                    g = make_adj(4, [pairs[i] for i in range(6) if (mid >> i) & 1])
                    if is_free_i4_claw(4, g):
                        has_i4c = True
                    cg = complement_adj(4, g)
                    assert is_subgraph(4, cg1, cg) and is_subgraph(4, cg, cg2)
                    if is_free_k4_k3k1(4, cg):
                        has_k4k = True
                if mid == 0:
                    break
                mid = (mid - 1) & g2_mask
            assert has_i4c == has_k4k
            checked += 1
            if sub == 0:
                break
            sub = (sub - 1) & g2_mask
    assert checked == 729  # 3^6
    print(f"  Sandwich complementation involution (all {checked} pairs on n=4): PASS")


def main() -> int:
    print("Independent zero-float check for targets/alvarado-2019-i4-claw-sandwich/")
    test_gadget_and_soundness()
    test_completeness_and_end_to_end()
    test_sandwich_complement_involution()
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
