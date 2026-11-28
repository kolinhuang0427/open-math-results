#!/usr/bin/env python3
"""
Exact-arithmetic independent verification for:
  targets/dickey-2611.17312-degree-five/PROOF.md
(Degree-Five Local Uniqueness for Minimal TEQ-Retentive Sets, arXiv:2611.17312v1)

Zero floats, zero float(), zero '/' true-division operators (AST-audited).
All computations use exact integer bitmask arithmetic.
"""

import ast
import itertools
import pathlib
import random


# ---------------------------------------------------------------------------
# AST Self-Audit: Zero float literals, zero float() calls, zero '/' operators
# ---------------------------------------------------------------------------

def ast_audit_self() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"float literal at line {node.lineno}: {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"true-division '/' at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                violations.append(f"float() call at line {node.lineno}")
    assert not violations, f"AST exactness audit failed: {violations}"
    print("[AST AUDIT] PASS (floats=0, true_divs=0, float_calls=0)")


# ---------------------------------------------------------------------------
# Exact Bitmask Tournament & TEQ Engine
# ---------------------------------------------------------------------------

def check_valid_tournament(n: int, adj: list[int]) -> None:
    assert len(adj) == n
    full = (1 << n) - 1
    for i in range(n):
        assert ((adj[i] >> i) & 1) == 0, f"Self-loop at {i}"
        assert (adj[i] & ~full) == 0, f"Out-of-range bit at {i}"
        for j in range(i + 1, n):
            ij = (adj[i] >> j) & 1
            ji = (adj[j] >> i) & 1
            assert ij + ji == 1, f"Invalid tournament pair ({i}, {j})"


def dom_masks(n: int, adj: list[int]) -> list[int]:
    dom = [0] * n
    for i in range(n):
        m = adj[i]
        while m:
            lsb = m & -m
            j = lsb.bit_length() - 1
            dom[j] |= 1 << i
            m ^= lsb
    return dom


def compute_teq_and_sccs(n: int, adj: list[int]) -> tuple[int, list[int], list[int]]:
    """
    Returns (teq_mask, list_of_minimal_retentive_sets_as_masks, top_in_edges)
    for the full tournament T on {0, ..., n-1}.
    """
    dom = dom_masks(n, adj)
    memo: dict[int, int] = {}

    def solve(mask: int) -> int:
        if mask == 0:
            return 0
        if mask in memo:
            return memo[mask]
        in_e: dict[int, int] = {}
        verts = []
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            verts.append(u)
            in_e[u] = solve(mask & dom[u])
            m ^= lsb
        # Compute reverse reachability in contestation graph R_mask
        rev_reach: dict[int, int] = {}
        for u in verts:
            vis = 1 << u
            stack = [u]
            while stack:
                cur = stack.pop()
                nxt = in_e[cur] & ~vis
                while nxt:
                    lsb = nxt & -nxt
                    w = lsb.bit_length() - 1
                    vis |= lsb
                    stack.append(w)
                    nxt ^= lsb
            rev_reach[u] = vis
        res = 0
        for u in verts:
            rr = rev_reach[u]
            ok = True
            mm = rr
            while mm:
                lsb = mm & -mm
                w = lsb.bit_length() - 1
                if not ((rev_reach[w] >> u) & 1):
                    ok = False
                    break
                mm ^= lsb
            if ok:
                res |= 1 << u
        memo[mask] = res
        return res

    full = (1 << n) - 1
    top_in = [solve(dom[u]) for u in range(n)]
    # Extract distinct source SCCs (minimal retentive sets) explicitly
    rev_reach = []
    for u in range(n):
        vis = 1 << u
        stack = [u]
        while stack:
            cur = stack.pop()
            nxt = top_in[cur] & ~vis
            while nxt:
                lsb = nxt & -nxt
                w = lsb.bit_length() - 1
                vis |= lsb
                stack.append(w)
                nxt ^= lsb
        rev_reach.append(vis)
    source_sccs: list[int] = []
    seen = 0
    for u in range(n):
        if (seen >> u) & 1:
            continue
        rr = rev_reach[u]
        if all(((rev_reach[w] >> u) & 1) for w in range(n) if (rr >> w) & 1):
            source_sccs.append(rr)
            seen |= rr
    teq_mask = 0
    for s in source_sccs:
        teq_mask |= s
    assert teq_mask == solve(full)
    return teq_mask, source_sccs, top_in


def global_captain_edges_in_subset(n: int, adj: list[int], subset: list[int]) -> list[tuple[int, int]]:
    dom = dom_masks(n, adj)
    return [
        (i, j)
        for i in subset
        for j in subset
        if ((adj[i] >> j) & 1) and (dom[i] & dom[j]) == 0
    ]


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Local Captain Edges for All Tournaments of Order 2..5)
# ---------------------------------------------------------------------------

def suite_1_lemma1() -> None:
    total = 0
    for m in (2, 3, 4, 5):
        pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
        min_caps = m * m
        for bits in range(1 << len(pairs)):
            adj = [0] * m
            for idx, (i, j) in enumerate(pairs):
                if (bits >> idx) & 1:
                    adj[i] |= 1 << j
                else:
                    adj[j] |= 1 << i
            caps = global_captain_edges_in_subset(m, adj, list(range(m)))
            assert len(caps) >= 1, f"Lemma 1 failed at m={m}, bits={bits}"
            if len(caps) < min_caps:
                min_caps = len(caps)
            total += 1
        if m in (4, 5):
            assert min_caps == 3
    assert total == 2 + 8 + 64 + 1024
    print(f"[Suite 1] PASS (Lemma 1 verified exhaustively on all {total} tournaments of orders 2..5; min captains=3 for m=4,5)")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 1 Case 3 (Exhaustive 0/1024 Check on 5-Vertex D(v))
# ---------------------------------------------------------------------------

def suite_2_case3() -> None:
    # A = {0, 1, 2}, {c, d} = {3, 4}. Check 0/1024 tournaments on {0..4} have:
    # (1) TEQ(H) <= A, AND (2) no vertex of A beats both 3 and 4.
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    A_mask = 0b00111
    cd_mask = 0b11000
    hits = 0
    for bits in range(1 << len(pairs)):
        adj = [0] * 5
        for idx, (i, j) in enumerate(pairs):
            if (bits >> idx) & 1:
                adj[i] |= 1 << j
            else:
                adj[j] |= 1 << i
        if any((adj[a] & cd_mask) == cd_mask for a in (0, 1, 2)):
            continue
        teq_m, _, _ = compute_teq_and_sccs(5, adj)
        if (teq_m & ~A_mask) == 0:
            hits += 1
    assert hits == 0, f"Case 3 violated on {hits} tournaments!"
    print("[Suite 2] PASS (Theorem 1 Case 3 verified exhaustively: 0/1024 5-vertex tournaments admit TEQ <= A with no a > {c,d})")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2 Four-Type Classification of All 64 4-Vertex Tournaments
# ---------------------------------------------------------------------------

def suite_3_four_vertex_types() -> None:
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    type_counts = {
        (0, 1, 2, 3): 0,  # Type I: transitive
        (0, 2, 2, 2): 0,  # Type II: Condorcet winner + 3-cycle
        (1, 1, 1, 3): 0,  # Type III: 3-cycle + sink
        (1, 1, 2, 2): 0,  # Type IV: strongly connected
    }
    for bits in range(1 << len(pairs)):
        adj = [0] * 4
        for idx, (i, j) in enumerate(pairs):
            if (bits >> idx) & 1:
                adj[i] |= 1 << j
            else:
                adj[j] |= 1 << i
        dom = dom_masks(4, adj)
        seq = tuple(sorted(dom[u].bit_count() for u in range(4)))
        assert seq in type_counts
        type_counts[seq] += 1
        caps = global_captain_edges_in_subset(4, adj, [0, 1, 2, 3])
        if seq == (1, 1, 2, 2):
            # Must contain two vertex-disjoint local captain edges
            has_disjoint = any(len({a1, b1, a2, b2}) == 4 for a1, b1 in caps for a2, b2 in caps)
            assert has_disjoint
        elif seq == (1, 1, 1, 3):
            # Sink has indegree 3, the other 3 form a directed 3-cycle of local captain edges
            sink = next(u for u in range(4) if dom[u].bit_count() == 3)
            cyc = [u for u in range(4) if u != sink]
            cyc_caps = [(a, b) for a, b in caps if a in cyc and b in cyc]
            assert len(cyc_caps) == 3
        else:
            # Has a Condorcet winner b1 with 3 outgoing local captain edges
            cw = next(u for u in range(4) if dom[u] == 0)
            out_caps = [(a, b) for a, b in caps if a == cw]
            assert len(out_caps) == 3
    assert sum(type_counts.values()) == 64
    print(f"[Suite 3] PASS (Theorem 2 classification of all 64 4-vertex tournaments: {type_counts})")


# ---------------------------------------------------------------------------
# Suite 4: Proposition 2.2 (T_6) & Theorem 3 (T^(v), T^(1), T^(2), T^(3))
# ---------------------------------------------------------------------------

def permute_tournament(n: int, adj: list[int], perm: list[int]) -> list[int]:
    """Relabel vertex u -> perm[u]."""
    new_adj = [0] * n
    for i in range(n):
        for j in range(n):
            if (adj[i] >> j) & 1:
                new_adj[perm[i]] |= 1 << perm[j]
    return new_adj


def suite_4_explicit_constructions() -> None:
    # 1. Proposition 2.2: T_6 (order 6)
    # 0=v, {1,2,3,4}=B, 5=x
    adj6 = [
        1 << 5,                        # 0 -> 5
        (1 << 0) | (1 << 2) | (1 << 4),  # 1 -> 0, 2, 4
        (1 << 0) | (1 << 3) | (1 << 4),  # 2 -> 0, 3, 4
        (1 << 0) | (1 << 1) | (1 << 4),  # 3 -> 0, 1, 4
        (1 << 0) | (1 << 5),             # 4 -> 0, 5
        (1 << 1) | (1 << 2) | (1 << 3),  # 5 -> 1, 2, 3
    ]
    check_valid_tournament(6, adj6)
    teq6, sccs6, top6 = compute_teq_and_sccs(6, adj6)
    assert len(sccs6) == 1 and teq6 == 0b111110  # {1,2,3,4,5}
    dom6 = dom_masks(6, adj6)
    assert dom6[0] == 0b011110  # D(0) = {1,2,3,4}
    assert global_captain_edges_in_subset(6, adj6, [1, 2, 3, 4]) == []
    assert top6[1] == (1 << 5) and top6[2] == (1 << 5) and top6[3] == (1 << 5)
    assert top6[4] == 0b001110 and top6[5] == (1 << 4)

    # 2. Theorem 3: T^(v) (order 7) and T^(1), T^(2), T^(3) (order 9)
    # Expected labeled A_5 on {1,2,3,4,5}: 1>2>3>1, {1,2,3}>{4,5}, 4>5
    expected_A5 = {
        1: (1 << 2) | (1 << 4) | (1 << 5),
        2: (1 << 3) | (1 << 4) | (1 << 5),
        3: (1 << 1) | (1 << 4) | (1 << 5),
        4: (1 << 5),
        5: 0,
    }
    mask_A = 0b111110  # {1,2,3,4,5}
    mask_0A = 0b111111  # {0,1,2,3,4,5}

    adj_v = [64, 53, 57, 51, 33, 1, 62]
    check_valid_tournament(7, adj_v)
    teq_v, sccs_v, top_v = compute_teq_and_sccs(7, adj_v)
    assert len(sccs_v) == 1 and teq_v == 0b1001111  # {0,1,2,3,6}
    assert dom_masks(7, adj_v)[0] == mask_A
    for u in range(1, 6):
        assert (adj_v[u] & mask_A) == expected_A5[u]
    assert global_captain_edges_in_subset(7, adj_v, [1, 2, 3, 4, 5]) == []

    adj_1 = [448, 53, 57, 435, 225, 321, 398, 38, 150]
    perm_123 = [0, 2, 3, 1, 4, 5, 6, 7, 8]
    perm_132 = [0, 3, 1, 2, 4, 5, 6, 7, 8]
    adj_2 = permute_tournament(9, adj_1, perm_123)
    adj_3 = permute_tournament(9, adj_1, perm_132)

    expected_inter = [
        ("T^(v)", 7, adj_v, 0b001111),  # {0,1,2,3}
        ("T^(1)", 9, adj_1, 0b111100),  # {2,3,4,5}
        ("T^(2)", 9, adj_2, 0b111010),  # {1,3,4,5}
        ("T^(3)", 9, adj_3, 0b110110),  # {1,2,4,5}
    ]
    common = mask_0A
    for name, n, adj, exp_0A in expected_inter:
        check_valid_tournament(n, adj)
        assert dom_masks(n, adj)[0] == mask_A, f"{name}: D(0) != {{1..5}}"
        for u in range(1, 6):
            assert (adj[u] & mask_A) == expected_A5[u], f"{name}: T[D(0)] != A_5"
        assert global_captain_edges_in_subset(n, adj, [1, 2, 3, 4, 5]) == [], f"{name}: C != []"
        teq_m, sccs, top_in = compute_teq_and_sccs(n, adj)
        assert len(sccs) == 1, f"{name}: non-unique minimal retentive set!"
        assert (teq_m & mask_0A) == exp_0A, f"{name}: got {bin(teq_m & mask_0A)}, expected {bin(exp_0A)}"
        if name == "T^(1)":
            # Verify exact queries cited in PROOF.md Section 4
            assert top_in[2] == (1 << 6)
            assert top_in[3] == (1 << 6)
            assert top_in[4] == ((1 << 2) | (1 << 3) | (1 << 8))
            assert top_in[5] == ((1 << 2) | (1 << 3) | (1 << 7))
            assert top_in[6] == (1 << 4)
            assert top_in[7] == ((1 << 3) | (1 << 4) | (1 << 6))
            assert top_in[8] == ((1 << 3) | (1 << 5) | (1 << 6))
        common &= teq_m & mask_0A
    assert common == 0, f"Common intersection not empty: {bin(common)}"
    print("[Suite 4] PASS (Proposition 2.2 T_6 & Theorem 3 T^(v), T^(1), T^(2), T^(3) verified; common intersection = empty)")


# ---------------------------------------------------------------------------
# Suite 5: Exhaustive Order 5 & 6 + Deterministic Order 7..12 Stress Test
# ---------------------------------------------------------------------------

def suite_5_uniqueness_and_condorcet() -> None:
    # 1. Exhaustive over ALL 1,024 tournaments of order 5 and ALL 32,768 of order 6
    cw_checks = 0
    for n in (5, 6):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for bits in range(1 << len(pairs)):
            adj = [0] * n
            for idx, (i, j) in enumerate(pairs):
                if (bits >> idx) & 1:
                    adj[i] |= 1 << j
                else:
                    adj[j] |= 1 << i
            teq_m, sccs, _ = compute_teq_and_sccs(n, adj)
            assert len(sccs) == 1, f"Non-unique minimal retentive set at n={n}, bits={bits}"
            # Check Corollary 2.1 on every vertex (all have indegree <= 5)
            dom = dom_masks(n, adj)
            for v in range(n):
                dv = dom[v]
                if dv and dv.bit_count() <= 5:
                    # check if T[dv] has a Condorcet winner c
                    m = dv
                    while m:
                        lsb = m & -m
                        c = lsb.bit_length() - 1
                        if (dom[c] & dv) == 0:
                            assert (teq_m >> c) & 1, f"Corollary 2.1 failed at n={n}, v={v}, c={c}"
                            cw_checks += 1
                            break
                        m ^= lsb

    # 2. Deterministic pseudo-random stress test on orders 7..12 (500 tournaments total)
    rng = random.Random(261117312)
    rand_cw_checks = 0
    for n in range(7, 13):
        count = 100 if n <= 10 else 50
        for _ in range(count):
            adj = [0] * n
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.getrandbits(1):
                        adj[i] |= 1 << j
                    else:
                        adj[j] |= 1 << i
            teq_m, sccs, _ = compute_teq_and_sccs(n, adj)
            assert len(sccs) == 1, f"Non-unique TEQ at n={n}!"
            dom = dom_masks(n, adj)
            assert min(dom[v].bit_count() for v in range(n)) <= 5
            for v in range(n):
                dv = dom[v]
                if dv and dv.bit_count() <= 5:
                    m = dv
                    while m:
                        lsb = m & -m
                        c = lsb.bit_length() - 1
                        if (dom[c] & dv) == 0:
                            assert (teq_m >> c) & 1
                            rand_cw_checks += 1
                            break
                        m ^= lsb
    print(f"[Suite 5] PASS (Exhaustive n=5,6 [33,792 tournaments] + 500 tournaments n=7..12: 100% unique; {cw_checks}+{rand_cw_checks} Corollary 2.1 checks)")


# ---------------------------------------------------------------------------
# Suite 6: Corollary 1.2 Arithmetic Threshold (N <= 12 vs Regular C_13)
# ---------------------------------------------------------------------------

def suite_6_order_threshold() -> None:
    for N in range(1, 13):
        edges = (N * (N - 1)) // 2
        assert edges < 6 * N, f"Average indegree >= 6 at N={N}"
        assert (N - 1) // 2 <= 5
    # Verify regular circulant tournament C_13 has every vertex of indegree 6
    adj13 = [0] * 13
    for i in range(13):
        for step in range(1, 7):
            adj13[i] |= 1 << ((i + step) % 13)
    check_valid_tournament(13, adj13)
    dom13 = dom_masks(13, adj13)
    assert all(dom13[i].bit_count() == 6 for i in range(13))
    print("[Suite 6] PASS (Corollary 1.2 threshold: min indegree <= 5 for N=1..12; C_13 is 6-regular)")


def main() -> None:
    ast_audit_self()
    suite_1_lemma1()
    suite_2_case3()
    suite_3_four_vertex_types()
    suite_4_explicit_constructions()
    suite_5_uniqueness_and_condorcet()
    suite_6_order_threshold()
    print("OVERALL: PASS")


if __name__ == "__main__":
    main()
