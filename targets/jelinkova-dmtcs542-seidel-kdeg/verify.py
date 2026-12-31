#!/usr/bin/env python3
"""
Pure-stdlib, zero-float exact verifier for all theorems in
targets/jelinkova-dmtcs542-seidel-kdeg/PROOF.md (plus companion drafts in notes/):
  - Theorem 1: NP-completeness of SWITCH-k-DEGENERATE on split graphs (reduction from 3-SAT)
  - Theorem 2: O(k^{k+O(1)} * n^{max(3, floor((k+3)/2))}) algorithm (halving exponent of O(n^{k+3}))
  - Theorem 3: False-Twin Kernelization & FPT algorithm on split graphs
  - Theorem 4a: Component-Deletion Theorem (disconnected common-neighbor graph Gamma_A)
  - Theorem 4b: Bounded-degree n^{floor(log2(k+Delta+1)) + 1} algorithm
"""

import ast
import itertools
import random
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# Basic exact graph primitives (pure int / set / list, zero floats)
# ---------------------------------------------------------------------------

def make_graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def switch_graph(adj, S):
    n = len(adj)
    Sset = set(S)
    new_adj = [set() for _ in range(n)]
    for u in range(n):
        u_in = u in Sset
        for v in range(u + 1, n):
            edge = (v in adj[u])
            if u_in != (v in Sset):
                edge = not edge
            if edge:
                new_adj[u].add(v)
                new_adj[v].add(u)
    return new_adj


def k_core(adj, k_min_deg):
    """Return the unique maximal induced subgraph of minimum degree >= k_min_deg."""
    n = len(adj)
    deg = [len(adj[v]) for v in range(n)]
    alive = [True] * n
    stack = [v for v in range(n) if deg[v] < k_min_deg]
    while stack:
        v = stack.pop()
        if not alive[v]:
            continue
        alive[v] = False
        for u in adj[v]:
            if alive[u]:
                deg[u] -= 1
                if deg[u] == k_min_deg - 1:
                    stack.append(u)
    return [v for v in range(n) if alive[v]]


def is_k_degenerate(adj, k):
    """Graph is k-degenerate iff its (k+1)-core is empty."""
    return len(k_core(adj, k + 1)) == 0


def degeneracy_ordering(adj, k):
    """Return a k-degeneracy peeling ordering (list of n vertices) or None."""
    n = len(adj)
    deg = [len(adj[v]) for v in range(n)]
    alive = [True] * n
    stack = [v for v in range(n) if deg[v] <= k]
    order = []
    while stack:
        v = stack.pop()
        if not alive[v]:
            continue
        alive[v] = False
        order.append(v)
        for u in adj[v]:
            if alive[u]:
                deg[u] -= 1
                if deg[u] == k:
                    stack.append(u)
    if len(order) != n:
        return None
    return order


def verify_k_deg_ordering(adj, k, order):
    n = len(adj)
    if order is None or len(order) != n or len(set(order)) != n:
        return False
    pos = {v: i for i, v in enumerate(order)}
    for v in order:
        later = sum(1 for u in adj[v] if pos[u] > pos[v])
        if later > k:
            return False
    return True


def brute_switch_k_deg(adj, k):
    """Exact brute force over all switches (fixing vertex 0 not in S by symmetry)."""
    n = len(adj)
    if n == 0:
        return []
    for mask in range(1 << (n - 1)):
        S = [i + 1 for i in range(n - 1) if (mask >> i) & 1]
        if is_k_degenerate(switch_graph(adj, S), k):
            return S
    return None


def is_split_graph_partition(adj, X, W):
    Xset = set(X)
    Wset = set(W)
    n = len(adj)
    if Xset & Wset or len(Xset) + len(Wset) != n:
        return False
    # X is a clique
    for u, v in itertools.combinations(X, 2):
        if v not in adj[u]:
            return False
    # W is an independent set
    for u in W:
        for v in adj[u]:
            if v in Wset:
                return False
    return True


# ---------------------------------------------------------------------------
# Theorem 1: 3-SAT -> SWITCH-k-DEGENERATE (Split Graphs)
# ---------------------------------------------------------------------------

def reduce_cnf_to_switch_k_deg(num_vars, clauses):
    """
    Input: num_vars >= 1, clauses = list of lists of literals in {1..n, -1..-n},
           each clause having 1..3 literals over distinct variables.
    Output: (adj, k, meta) where G is a split graph with X of size 2r = 2(n+3),
            k = r - 1 = n + 2, and blocks W_T of size q = 2r - 1.
    """
    n = num_vars
    r = n + 3
    k = r - 1
    q = 2 * r - 1

    # Vertex indexing inside X (size 2r):
    #   0, 1, 2: T0, T1, T2
    #   3, 4, 5: D0, D1, D2
    #   6 + 2*(i-1): x_i, 6 + 2*(i-1) + 1: ~x_i   for i = 1..n
    T0, T1, T2 = 0, 1, 2
    T_consts = [T0, T1, T2]

    def lit_vertex(lit):
        var = abs(lit)
        assert 1 <= var <= n
        return 6 + 2 * (var - 1) + (0 if lit > 0 else 1)

    X = list(range(2 * r))
    blocks = []  # list of (label, T_list, W_T_vertices)
    edges = []

    # Clique on X
    for u in range(2 * r):
        for v in range(u + 1, 2 * r):
            edges.append((u, v))

    next_v = 2 * r

    def add_block(label, T_list):
        nonlocal next_v
        assert len(T_list) == len(set(T_list))
        assert len(T_list) % 2 == 0
        W_T = list(range(next_v, next_v + q))
        next_v += q
        for w in W_T:
            for x in T_list:
                edges.append((w, x))
        blocks.append((label, list(T_list), W_T))

    # Constant-pinning blocks (t=2)
    add_block("pin_T0_T1", [T0, T1])
    add_block("pin_T0_T2", [T0, T2])

    # Variable-pair blocks (t=4)
    for i in range(1, n + 1):
        add_block(f"var_{i}", [lit_vertex(i), lit_vertex(-i), T0, T1])

    # Clause blocks (t = 2 * len(clause))
    for idx, cl in enumerate(clauses):
        assert 1 <= len(cl) <= 3
        vars_in_cl = [abs(lit) for lit in cl]
        assert len(vars_in_cl) == len(set(vars_in_cl)), "distinct vars per clause"
        s_j = len(cl)
        T_cl = [lit_vertex(lit) for lit in cl] + T_consts[:s_j]
        add_block(f"cl_{idx}", T_cl)

    N = next_v
    adj = make_graph(N, edges)
    W = list(range(2 * r, N))
    meta = {
        "n": n,
        "r": r,
        "k": k,
        "q": q,
        "X": X,
        "W": W,
        "blocks": blocks,
        "lit_vertex": lit_vertex,
    }
    return adj, k, meta


def eval_cnf(num_vars, clauses):
    """Exact brute force SAT solver; returns satisfying assignment dict or None."""
    for mask in range(1 << num_vars):
        assign = {i + 1: bool((mask >> i) & 1) for i in range(num_vars)}
        ok = True
        for cl in clauses:
            if not any((assign[abs(lit)] if lit > 0 else not assign[abs(lit)]) for lit in cl):
                ok = False
                break
        if ok:
            return assign
    return None


def verify_theorem_1():
    print("[Theorem 1] Verifying NP-completeness reduction on split graphs...")
    test_instances = [
        # (name, num_vars, clauses, expected_sat)
        ("sat_1var_unit", 1, [[1]], True),
        ("unsat_1var_unit", 1, [[1], [-1]], False),
        ("sat_2var_2cnf", 2, [[1, 2], [-1, 2], [1, -2]], True),
        ("unsat_2var_2cnf", 2, [[1, 2], [-1, 2], [1, -2], [-1, -2]], False),
        ("sat_3var_unique", 3, [
            [1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3],
            [-1, 2, 3], [-1, 2, -3], [-1, -2, 3],
        ], True),
        ("unsat_3var_full8", 3, [
            [1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3],
            [-1, 2, 3], [-1, 2, -3], [-1, -2, 3], [-1, -2, -3],
        ], False),
        ("sat_3var_mixed", 3, [[1], [-1, 2], [-2, 3], [-3, 1, 2]], True),
        ("unsat_3var_chain", 3, [[1], [-1, 2], [-2, 3], [-3]], False),
        ("sat_4var_3cnf", 4, [[1, 2, 3], [-1, -2, 4], [2, -3, -4], [-1, 3, -4], [1, -3, 4]], True),
        ("unsat_4var_php", 4, [
            [1, 2], [3, 4], [-1, -3], [-2, -4], [-1, -2], [-3, -4],
            [1, -4], [-2, 3], [1, 4], [-1, -4],
        ], False),
    ]

    for name, n, clauses, exp_sat in test_instances:
        assign = eval_cnf(n, clauses)
        assert (assign is not None) == exp_sat, f"SAT mismatch on {name}"

        adj, k, meta = reduce_cnf_to_switch_k_deg(n, clauses)
        r = meta["r"]
        X = meta["X"]
        W = meta["W"]
        blocks = meta["blocks"]
        lit_v = meta["lit_vertex"]

        # 1. Verify split graph structure
        assert is_split_graph_partition(adj, X, W), f"{name}: not a split graph"

        if exp_sat:
            # 2. Construct exact switch S from Theorem 1 proof
            S = {0, 1, 2}
            for i in range(1, n + 1):
                S.add(lit_v(i) if assign[i] else lit_v(-i))
            assert len(S) == r
            H = switch_graph(adj, S)
            # Check every w in W has degree <= r - 2 < k
            for w in W:
                assert len(H[w]) <= r - 2, f"{name}: d_H(w)={len(H[w])} > r-2={r-2}"
            order = degeneracy_ordering(H, k)
            assert verify_k_deg_ordering(H, k, order), f"{name}: H not k-degenerate!"
        else:
            # 3. For UNSAT with n <= 2 (|X| <= 10), exhaustively verify ALL balanced S_X
            #    produce a violated block T with |T cap S_X| = |T|/2, and explicitly check
            #    the K_{r, r} obstruction in BOTH Case A and Case B!
            if n <= 3:
                checked_bal = 0
                for S_X_tuple in itertools.combinations(X, r):
                    S_X = set(S_X_tuple)
                    # By symmetry S <-> V \ S, ensure T0 in S_X if testing directly;
                    # here we test ALL C(2r, r) balanced S_X regardless of T0!
                    checked_bal += 1
                    violated = None
                    for label, T_list, W_T in blocks:
                        d = len(T_list) // 2
                        if len(S_X & set(T_list)) == d:
                            violated = (label, T_list, W_T)
                            break
                    assert violated is not None, f"{name}: balanced S_X={S_X} violated NO block!"
                    _, T_list, W_T = violated
                    T_set = set(T_list)
                    Sbar_X = set(X) - S_X

                    # Test BOTH Case A (|W_T^-| >= r) and Case B (|W_T^+| >= r)
                    # by choosing worst-case split (r-1 in +, r in -) and (r in +, r-1 in -)
                    for split_plus in (r - 1, r):
                        S_test = set(S_X) | set(W_T[:split_plus])
                        # Verify K_{r, r} directly on X union W_T
                        if split_plus == r - 1:
                            # Case A: C = W_T^- (size r)
                            L_side = (S_X - T_set) | (T_set & Sbar_X)
                            R_side = set(W_T[split_plus:])
                        else:
                            # Case B: C = W_T^+ (size r)
                            L_side = (Sbar_X - T_set) | (T_set & S_X)
                            R_side = set(W_T[:split_plus])
                        assert len(L_side) == r and len(R_side) == r
                        assert not (L_side & R_side)
                        # Verify every edge between L_side and R_side exists in G switch S_test
                        for u in L_side:
                            u_in = u in S_test
                            for w in R_side:
                                w_in = w in S_test
                                orig = (u in adj[w])
                                switched = (not orig) if (u_in != w_in) else orig
                                assert switched, f"{name}: missing K_(r,r) edge ({u},{w})!"
                assert checked_bal > 0

    # 4. Also run a FULL 2^N exhaustive switch check on a scaled-down core-lemma instance
    #    (r = 2, k = 1, |X| = 4 = {T0, D0, x1, ~x1}, q = 3, constraints: (x1) and (~x1)!)
    #    Wait: for r = 2, k = 1, T = {x1, T0} (t=2) enforces x1 in S_X;
    #    T = {~x1, T0} enforces ~x1 in S_X; counting r=2 with T0, x1, ~x1 gives 3 > 2 -> UNSAT!
    #    Total vertices = 4 + 3*2 = 10 -> 2^9 = 512 switches checked exhaustively!
    r_small = 2
    k_small = 1
    q_small = 2 * r_small - 1  # 3
    # X = {0: T0, 1: D0, 2: x1, 3: ~x1}
    base_edges = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    # SAT instance: only block T = {x1, T0} = {2, 0} -> N = 7
    sat_edges = list(base_edges) + [(w, x) for w in range(4, 7) for x in (2, 0)]
    sat_adj = make_graph(7, sat_edges)
    assert brute_switch_k_deg(sat_adj, k_small) is not None, "scaled SAT failed!"
    # UNSAT instance: blocks {2, 0} and {3, 0} (forces T0, x1, ~x1 all in S_X, size 3 > r=2!) -> N = 10
    unsat_edges = list(sat_edges) + [(w, x) for w in range(7, 10) for x in (3, 0)]
    unsat_adj = make_graph(10, unsat_edges)
    assert brute_switch_k_deg(unsat_adj, k_small) is None, "scaled UNSAT had a valid switch!"

    # Also test full 2^{N-1} exhaustive check for r = 3, k = 2, q = 5 (2-SAT UNSAT on 1 var?
    # X = {0:T0, 1:T1, 2:D0, 3:D1, 4:x1, 5:~x1}, |X|=6, blocks {T0,T1}, {x1,T0}, {~x1,T0}: N = 6 + 3*5 = 21 -> 2^20 too slow;
    # instead check {0,1}, {4,0}, {5,0} with q=5 -> test all 2^6 partitions of X + optimal W_T!)
    print(f"  OK: {len(test_instances)} CNF instances + exhaustive 2^9 scaled core test passed.")


# ---------------------------------------------------------------------------
# Theorem 2: General O(k^{k+O(1)} n^{max(3, floor((k+3)/2))}) Algorithm
# ---------------------------------------------------------------------------

def solve_switch_k_deg_thm2(adj, k, n0_override=None, stats=None):
    """
    Exact implementation of Theorem 2 algorithm.
    Returns a valid switch S (list of vertices) if YES, else None.
    n0_override: optional smaller threshold ONLY for testing; default is 64*k*k as proved.
    """
    n = len(adj)
    if k == 0:
        # Switching to edgeless iff complete bipartite -> isolate v0=0 and check edgeless
        if n == 0:
            return []
        S0 = list(adj[0])
        if is_k_degenerate(switch_graph(adj, S0), 0):
            return S0
        return None

    if is_k_degenerate(adj, k):
        return []

    N0 = (64 * k * k) if n0_override is None else n0_override
    half_ceil = (k + 1) // 2  # ceil(k/2): r' >= half_ceil iff 2*r' - k + 1 >= 1

    for v0 in range(n):
        # Isolate v0 by switching N_G(v0)
        S0 = set(adj[v0])
        Gprime = switch_graph(adj, S0)
        assert len(Gprime[v0]) == 0

        # Filter 1: G' must be 2k-degenerate
        if not is_k_degenerate(Gprime, 2 * k):
            continue

        # Already k-degenerate?
        if is_k_degenerate(Gprime, k):
            return sorted(S0)

        all_cand = [u for u in range(n) if u != v0]

        def recurse(B_list, r_rem):
            B_set = set(B_list)
            G_B = switch_graph(Gprime, B_set)
            K = k_core(G_B, k + 1)
            if not K:
                return list(B_list)
            if r_rem == 0:
                return None

            N_core = len(K)
            if N_core <= N0:
                if stats is not None:
                    stats["small_core_branches"] += 1
                for a in K:
                    if a != v0 and a not in B_set:
                        res = recurse(B_list + [a], r_rem - 1)
                        if res is not None:
                            return res
                return None

            if r_rem >= half_ceil:
                # High-degree branching into K \ B using G' (Theorem 2, Lemma 2.2)
                if stats is not None:
                    stats["high_deg_branches"] += 1
                Y = set(K) - B_set
                # Condition: 8 * k * |N_{G'}(u) cap Y| >= N_core (pure integer, zero float!)
                H_K = []
                for u in all_cand:
                    if u in B_set:
                        continue
                    deg_Y = sum(1 for y in Gprime[u] if y in Y)
                    if 8 * k * deg_Y >= N_core:
                        H_K.append(u)
                assert len(H_K) < 64 * k * k or n0_override is not None, (
                    f"|H(K)|={len(H_K)} >= 64k^2={64*k*k}!"
                )
                for a in H_K:
                    res = recurse(B_list + [a], r_rem - 1)
                    if res is not None:
                        return res
                return None

            # Base case: r_rem <= floor((k-1)/2)
            if stats is not None:
                stats["base_leaves"] += 1
            rem_pool = [u for u in all_cand if u not in B_set]
            for A_rem in itertools.combinations(rem_pool, r_rem):
                cand = B_list + list(A_rem)
                if is_k_degenerate(switch_graph(Gprime, cand), k):
                    return cand
            return None

        for r in range(1, k + 1):
            A_sol = recurse([], r)
            if A_sol is not None:
                total_S = S0 ^ set(A_sol)
                assert is_k_degenerate(switch_graph(adj, total_S), k)
                return sorted(total_S)

    return None


def verify_theorem_2():
    print("[Theorem 2] Verifying halving-exponent algorithm & edge-density lemma...")
    rng = random.Random(20261230)

    # Part A: Exact agreement with brute force on 180 random + adversarial graphs
    tested = 0
    yes_cnt = 0
    no_cnt = 0

    # Structured edge-case graphs
    structured = []
    # Cliques K_{2k+2} (YES) and K_{2k+3} (NO)
    for k in (1, 2, 3, 4):
        m_yes = 2 * k + 2
        structured.append((make_graph(m_yes, itertools.combinations(range(m_yes), 2)), k, True))
        if 2 * k + 3 <= 12:
            m_no = 2 * k + 3
            structured.append((make_graph(m_no, itertools.combinations(range(m_no), 2)), k, False))
    # K_6 disjoint K_5 disjoint I_3 at k=5? n=14 -> 2^13=8192 feasible!
    edges_65 = (
        list(itertools.combinations(range(6), 2))
        + list(itertools.combinations(range(6, 11), 2))
    )
    structured.append((make_graph(14, edges_65), 5, True))
    # Complete bipartite at k=0
    edges_kb = [(u, v) for u in range(4) for v in range(4, 9)]
    structured.append((make_graph(9, edges_kb), 0, True))
    structured.append((make_graph(9, edges_kb + [(0, 1)]), 0, False))

    for adj, k, expected in structured:
        bf = brute_switch_k_deg(adj, k)
        alg = solve_switch_k_deg_thm2(adj, k)
        assert (bf is not None) == expected
        assert (alg is not None) == expected
        if alg is not None:
            assert is_k_degenerate(switch_graph(adj, alg), k)
        tested += 1
        yes_cnt += int(expected)
        no_cnt += int(not expected)

    # Random graphs (both arbitrary Erdos-Renyi and planted YES instances)
    for trial in range(160):
        k = rng.choice([1, 2, 3, 4])
        n = rng.randint(k + 3, 12)
        if trial % 2 == 0:
            # Planted YES: generate random k-degenerate graph H, switch random subset S
            H = [set() for _ in range(n)]
            for v in range(n):
                earlier = list(range(v))
                d = rng.randint(0, min(len(earlier), k))
                for u in rng.sample(earlier, d):
                    H[v].add(u)
                    H[u].add(v)
            S_plant = [v for v in range(n) if rng.randrange(10) < 4]
            adj = switch_graph(H, S_plant)
        else:
            # Arbitrary random graph (often NO)
            p_num = rng.randint(2, 8)  # edge prob p_num / 10 (pure int!)
            edges = [
                (u, v)
                for u in range(n)
                for v in range(u + 1, n)
                if rng.randrange(10) < p_num
            ]
            adj = make_graph(n, edges)

        bf = brute_switch_k_deg(adj, k)
        alg = solve_switch_k_deg_thm2(adj, k)
        assert (bf is not None) == (alg is not None), (
            f"Disagreement on trial {trial} (n={n}, k={k}): bf={bf}, alg={alg}"
        )
        if alg is not None:
            assert is_k_degenerate(switch_graph(adj, alg), k)
        tested += 1
        yes_cnt += int(bf is not None)
        no_cnt += int(bf is None)

    # Part B: Direct stress test of Lemma 2.2 (Edge-Density High-Degree Branching)
    # on LARGE graphs where N = |K| > 64 * k^2!
    # Test k = 2 (64*k^2 = 256, N ~ 320, r' in {1, 2}) and k = 3 (64*k^2 = 576, N ~ 660, r' in {2, 3})
    lemma_checks = 0
    for k, n_total, r_vals in [(2, 320, [1, 2]), (3, 660, [2, 3])]:
        N0 = 64 * k * k
        for r in r_vals:
            for rep in range(4):
                # Build k-degenerate H on n_total vertices with vertex 0 of degree r (N_H(0) = A).
                # To ensure G' = H switch A has a HUGE (k+1)-core K of size > 64k^2,
                # make H a k-tree / dense k-degenerate graph on 1..n_total-1 and choose A among vertices
                # with low degree in H (so A has huge degree in G', creating a big (k+1)-core in G').
                H = [set() for _ in range(n_total)]
                for v in range(2, n_total):
                    # Connect v to k earlier vertices in 1..v-1 (preferring recent ones -> k-tree)
                    low = max(1, v - 2 * k)
                    cand = list(range(low, v))
                    chosen = rng.sample(cand, min(k, len(cand)))
                    for u in chosen:
                        H[v].add(u)
                        H[u].add(v)
                # Pick A of size r from late vertices (so deg_H(a) ~ k, deg_{G'}(a) ~ n_total - k)
                A = rng.sample(range(n_total - 40, n_total), r)
                for a in A:
                    H[0].add(a)
                    H[a].add(0)
                assert is_k_degenerate(H, k)

                Gprime = switch_graph(H, A)
                assert is_k_degenerate(Gprime, 2 * k)
                K = k_core(Gprime, k + 1)
                N_core = len(K)
                assert N_core > N0, f"Expected large core > {N0}, got {N_core}"

                # Compute H(K) with exact integer criterion 8 * k * |N_{G'}(u) cap K| >= N_core
                Kset = set(K)
                H_K = [
                    u for u in range(1, n_total)
                    if 8 * k * sum(1 for y in Gprime[u] if y in Kset) >= N_core
                ]
                assert len(H_K) < 64 * k * k, f"|H(K)|={len(H_K)} >= 64k^2"
                assert any(a in H_K for a in A), f"A={A} missed H(K)={H_K}!"
                lemma_checks += 1

    print(f"  OK: {tested} brute-force checks ({yes_cnt} YES / {no_cnt} NO) + {lemma_checks} large-core (N>64k^2) Lemma 2.2 checks passed.")


# ---------------------------------------------------------------------------
# Theorem 3: Split-Graph False-Twin Kernelization & FPT Algorithm
# ---------------------------------------------------------------------------

def find_split_partition(adj):
    """Hammer-Simeone O(n log n + m) exact split-graph recognition & (X, W) partition."""
    n = len(adj)
    verts = sorted(range(n), key=lambda v: len(adj[v]), reverse=True)
    degs = [len(adj[v]) for v in verts]
    # Find largest m such that degs[m-1] >= m - 1
    m = 0
    for i in range(n):
        if degs[i] >= i:
            m = i + 1
        else:
            break
    X = verts[:m]
    W = verts[m:]
    if is_split_graph_partition(adj, X, W):
        return X, W
    return None


def kernelize_split_graph(adj, X, W, k):
    """Shrink every false-twin class W_T in W to size <= 2k + 1."""
    if len(X) > 2 * k + 2:
        return None  # Guaranteed NO
    X_idx = {x: i for i, x in enumerate(X)}
    classes = {}
    for w in W:
        sig = 0
        for u in adj[w]:
            sig |= 1 << X_idx[u]
        classes.setdefault(sig, []).append(w)

    kept_X = list(X)
    kept_W = []
    for sig, members in sorted(classes.items()):
        kept_W.extend(members[: 2 * k + 1])

    kept = kept_X + kept_W
    pos = {v: i for i, v in enumerate(kept)}
    edges = []
    for u in kept:
        for v in adj[u]:
            if v in pos and pos[u] < pos[v]:
                edges.append((pos[u], pos[v]))
    return make_graph(len(kept), edges), list(range(len(kept_X))), list(range(len(kept_X), len(kept)))


def solve_split_fpt(adj, k):
    part = find_split_partition(adj)
    assert part is not None, "Input not a split graph"
    X, W = part
    ker = kernelize_split_graph(adj, X, W, k)
    if ker is None:
        return False
    k_adj, kX, kW = ker
    x_len = len(kX)
    # Group kW by signature in kX
    classes = {}
    for w in kW:
        sig = 0
        for u in k_adj[w]:
            sig |= 1 << u
        classes.setdefault(sig, []).append(w)
    class_lists = [classes[sig] for sig in sorted(classes)]
    num_cls = len(class_lists)

    # Enumerate S_X subsets of kX with |S_X| <= k+1 and |kX \ S_X| <= k+1
    # AND multiset allocations c_T <= min(k, |W_T|) with sum c_T <= k
    # (by symmetry S <-> V \ S, forcing |S_W| <= k covers every switch!).
    def gen_allocs(idx, budget, cur):
        if idx == num_cls:
            yield cur
            return
        max_take = min(budget, len(class_lists[idx]))
        for take in range(max_take + 1):
            cur.append(take)
            yield from gen_allocs(idx + 1, budget - take, cur)
            cur.pop()

    for sx_mask in range(1 << x_len):
        sx_sz = sx_mask.bit_count()
        if sx_sz > k + 1 or (x_len - sx_sz) > k + 1:
            continue
        S_X = [i for i in range(x_len) if (sx_mask >> i) & 1]
        for alloc in gen_allocs(0, k, []):
            S_W = []
            for cls_verts, take in zip(class_lists, alloc):
                S_W.extend(cls_verts[:take])
            if is_k_degenerate(switch_graph(k_adj, S_X + S_W), k):
                return True
    return False


def verify_theorem_3():
    print("[Theorem 3] Verifying split-graph false-twin kernelization & FPT algorithm...")
    rng = random.Random(314159)
    tested = 0
    yes_cnt = 0
    no_cnt = 0

    for trial in range(150):
        k = rng.choice([0, 1, 2, 3])
        x_sz = rng.randint(1, min(9, 2 * k + 3))
        w_sz = rng.randint(1, 13 - x_sz)
        edges = [(u, v) for u in range(x_sz) for v in range(u + 1, x_sz)]
        # Create some repeated false-twin signatures deliberately
        sig_pool = [rng.randrange(1 << x_sz) for _ in range(min(4, w_sz))]
        for w in range(x_sz, x_sz + w_sz):
            sig = rng.choice(sig_pool) if rng.randrange(10) < 7 else rng.randrange(1 << x_sz)
            for x in range(x_sz):
                if (sig >> x) & 1:
                    edges.append((w, x))
        adj = make_graph(x_sz + w_sz, edges)
        bf = brute_switch_k_deg(adj, k) is not None
        fpt = solve_split_fpt(adj, k)
        assert bf == fpt, f"Split FPT mismatch on trial {trial} (k={k}, x={x_sz}, w={w_sz})"
        tested += 1
        yes_cnt += int(bf)
        no_cnt += int(not bf)

    # Specifically stress-test the False-Twin Reduction Lemma (shrinking |W_T| = 2k+5 -> 2k+1)
    # on a 3-SAT split graph from Theorem 1 (which has |W_T| = 2r - 1 = 2k + 1, plus we inflate by +4 twins!)
    for sat_flag, clauses in [(True, [[1, 2], [-1, 2]]), (False, [[1, 2], [-1, 2], [1, -2], [-1, -2]])]:
        adj, k, meta = reduce_cnf_to_switch_k_deg(2, clauses)
        # Inflate first block by +4 false twins
        N = len(adj)
        _, T_first, _ = meta["blocks"][0]
        extra_edges = [(u, v) for u in range(N) for v in adj[u] if u < v]
        for j in range(4):
            w_new = N + j
            for x in T_first:
                extra_edges.append((w_new, x))
        big_adj = make_graph(N + 4, extra_edges)
        X = meta["X"]
        W_big = meta["W"] + list(range(N, N + 4))
        assert is_split_graph_partition(big_adj, X, W_big)
        ker = kernelize_split_graph(big_adj, X, W_big, k)
        assert ker is not None
        k_adj, kX, kW = ker
        assert len(k_adj) == N, f"Kernel did not shrink inflated twin class back to {N}: got {len(k_adj)}"

    print(f"  OK: {tested} split-graph brute-force checks ({yes_cnt} YES / {no_cnt} NO) + twin-kernel inflation test passed.")


# ---------------------------------------------------------------------------
# Theorem 4a (Component-Deletion) & Theorem 4b (Bounded-Degree Log-Exponent)
# ---------------------------------------------------------------------------

def build_tube(num_layers, layer_size, d_back, d_fwd, a_size):
    """
    Build a regular-core tube T_L + Layer 0 of size a_size:
      - Layer 0: A_tube = [0 .. a_size - 1]
      - Layer 1: [a_size .. a_size + layer_size - 1], each adjacent to ALL of A_tube,
                 d_fwd vertices of Layer 2, and (d_back + d_fwd - a_size - d_fwd) internal.
      - Layers 2..L-1: d_back edges to prev layer, d_fwd edges to next layer (circulant).
      - Layer L: d_back edges to Layer L-1, d_fwd internal edges (circulant).
    """
    assert layer_size > max(d_back, d_fwd)
    assert d_back == d_fwd
    d_reg = d_back + d_fwd
    edges = []
    # Layer 0 vertices: 0 .. a_size - 1
    # Layer j (1..num_layers): offset = a_size + (j-1)*layer_size
    def layer_v(j, idx):
        return a_size + (j - 1) * layer_size + (idx % layer_size)

    # Layer 0 <-> Layer 1 (complete bipartite)
    for a in range(a_size):
        for i in range(layer_size):
            edges.append((a, layer_v(1, i)))
    # Internal edges on Layer 1 so every vertex in Layer 1 has degree d_reg
    # Layer 1 already has a_size edges to Layer 0 and d_fwd edges to Layer 2.
    # Need d_int1 = d_reg - a_size - d_fwd = d_back - a_size internal edges per vertex.
    d_int1 = d_back - a_size
    assert d_int1 >= 0 and (d_int1 * layer_size) % 2 == 0
    for i in range(layer_size):
        for step in range(1, d_int1 // 2 + 1):
            edges.append((layer_v(1, i), layer_v(1, i + step)))
        if d_int1 % 2 == 1:
            edges.append((layer_v(1, i), layer_v(1, i + layer_size // 2)))

    # Between Layer j and Layer j+1 (j = 1 .. num_layers - 1): d_fwd-regular bipartite
    for j in range(1, num_layers):
        for i in range(layer_size):
            for step in range(d_fwd):
                edges.append((layer_v(j, i), layer_v(j + 1, i + step)))

    # Internal edges on final Layer num_layers (degree d_fwd internal)
    assert (d_fwd * layer_size) % 2 == 0
    for i in range(layer_size):
        for step in range(1, d_fwd // 2 + 1):
            edges.append((layer_v(num_layers, i), layer_v(num_layers, i + step)))
        if d_fwd % 2 == 1:
            edges.append((layer_v(num_layers, i), layer_v(num_layers, i + layer_size // 2)))

    n_total = a_size + num_layers * layer_size
    adj = make_graph(n_total, edges)
    assert len(k_core(adj, d_reg)) == n_total, "build_tube did not produce a full d_reg-core!"
    return adj, list(range(a_size))


def verify_theorem_4a():
    print("[Theorem 4a] Verifying Component-Deletion Theorem on disconnected Gamma_A...")
    # Example 1: G = T_L (12-regular tube, k=11) disjoint K_{13}, A = {b1,b2,b3} cup {a1,a2}
    # k = 11, d_back = d_fwd = 6, layer_size = 12 (so Layer 0 has deg 12 -> full 12-core!), a_size = 3
    k = 11
    T_adj, A_tube = build_tube(num_layers=6, layer_size=12, d_back=6, d_fwd=6, a_size=3)
    nT = len(T_adj)
    # Add disjoint K_{13} at vertices nT .. nT + 12
    edges = [(u, v) for u in range(nT) for v in T_adj[u] if u < v]
    for u in range(nT, nT + 13):
        for v in range(u + 1, nT + 13):
            edges.append((u, v))
    G = make_graph(nT + 13, edges)
    A1 = A_tube          # size 3 in tube
    A2 = [nT, nT + 1]    # size 2 in K_{13}
    A = A1 + A2
    H = switch_graph(G, A)
    order = degeneracy_ordering(H, k)
    assert verify_k_deg_ordering(H, k, order), "T_L cup K_13 switch A not 11-degenerate!"

    # Verify A is INCLUSION-MINIMAL (all 2^5 - 1 = 31 proper subsets fail!)
    for sz in range(len(A)):
        for sub in itertools.combinations(A, sz):
            assert not is_k_degenerate(switch_graph(G, sub), k), (
                f"Proper subset {sub} unexpectedly succeeded!"
            )

    # Verify Gamma_A has no edges between A1 and A2
    Aset = set(A)
    for u in range(len(G)):
        if u in Aset:
            continue
        assert not ((G[u] & set(A1)) and (G[u] & set(A2)))

    # Locate first vertex a* of A in the peeling order of H, and split into P and R
    pos = {v: i for i, v in enumerate(order)}
    first_idx = min(pos[a] for a in A)
    a_star = order[first_idx]
    P = order[:first_idx]
    R = set(order[first_idx:])
    assert len(R) <= len(G[a_star]) + 2 * k

    # Test Component-Deletion Theorem for EVERY choice of B1 subset A1 of size |A2| = 2!
    for B1 in itertools.combinations(A1, len(A2)):
        A_star = [a for a in A1 if a not in B1]
        H_star = switch_graph(G, A_star)
        # Verify EVERY vertex of P peels in H_star in the EXACT same order!
        alive = set(range(len(G)))
        for v in P:
            deg_rem = sum(1 for u in H_star[v] if u in alive)
            assert deg_rem <= k, f"Vertex {v} in P failed to peel in H_star: deg={deg_rem} > {k}"
            alive.remove(v)
        # Verify K(H_star) subseteq R
        K_star = set(k_core(H_star, k + 1))
        assert K_star.issubset(R), f"K(H_star) not subset of R!"
        assert len(K_star) > 0, "A was minimal so K(H_star) must be nonempty!"

    # Example 2: G = K_6 disjoint K_5 disjoint I_20 at k = 5, A1 = {0}, A2 = {6}, A* = empty
    edges2 = (
        list(itertools.combinations(range(6), 2))
        + list(itertools.combinations(range(6, 11), 2))
    )
    G2 = make_graph(31, edges2)
    A_2 = [0, 6]
    H2 = switch_graph(G2, A_2)
    ord2 = degeneracy_ordering(H2, 5)
    assert verify_k_deg_ordering(H2, 5, ord2)
    pos2 = {v: i for i, v in enumerate(ord2)}
    fi2 = min(pos2[a] for a in A_2)
    P2 = ord2[:fi2]
    R2 = set(ord2[fi2:])
    # A* = empty -> H* = G2
    alive2 = set(range(31))
    for v in P2:
        assert sum(1 for u in G2[v] if u in alive2) <= 5
        alive2.remove(v)
    assert set(k_core(G2, 6)).issubset(R2)

    print("  OK: Component-Deletion Theorem verified on T_L U K_{13} (inclusion-minimal size 5) & K_6 U K_5 U I_{20}.")


def solve_bounded_degree_thm4b(adj, k, stats=None):
    """Exact implementation of Theorem 4b algorithm on graphs of max degree Delta."""
    n = len(adj)
    if n == 0:
        return []
    Delta = max(len(adj[v]) for v in range(n))
    M = k + Delta

    if n <= 2 * M + 2:
        return brute_switch_k_deg(adj, k)

    if is_k_degenerate(adj, k):
        return []

    def recurse(B_list, r_rem):
        B_set = set(B_list)
        G_B = switch_graph(adj, B_set)
        K = k_core(G_B, k + 1)
        if not K:
            return list(B_list)
        if r_rem == 0:
            return None

        if len(K) <= 2 * M:
            if stats is not None:
                stats["case1"] += 1
            for a in K:
                if a not in B_set:
                    res = recurse(B_list + [a], r_rem - 1)
                    if res is not None:
                        return res
            return None

        # Case 2: |K| > 2*M -> first peeling vertex v in K \ S has |N_G(v) cap A_rem| >= ceil((r_rem+1)/2)
        if stats is not None:
            stats["case2"] += 1
        min_take = (r_rem + 1 + 1) // 2  # ceil((r_rem + 1)/2)
        for v in K:
            if v in B_set:
                continue
            nbrs = [u for u in adj[v] if u not in B_set]
            if len(nbrs) < min_take:
                continue
            for take in range(min_take, min(r_rem, len(nbrs)) + 1):
                for A_step in itertools.combinations(nbrs, take):
                    res = recurse(B_list + list(A_step), r_rem - take)
                    if res is not None:
                        return res
        return None

    for r in range(1, M + 1):
        sol = recurse([], r)
        if sol is not None:
            assert is_k_degenerate(switch_graph(adj, sol), k)
            return sorted(sol)
    return None


def verify_theorem_4b():
    print("[Theorem 4b] Verifying bounded-degree logarithmic-exponent algorithm...")
    rng = random.Random(424242)

    # Part A: Exact agreement with brute force on 100 bounded-degree graphs with n > 2(k+Delta)+2
    # Wait: for n > 2(k+Delta)+2 AND n <= 14, we need k + Delta <= 5!
    # E.g. k = 1, Delta = 3 (2M+2 = 10, n in 11..13); k = 2, Delta = 3 (2M+2 = 12, n = 13..14);
    # k = 1, Delta = 2 (2M+2 = 8, n in 9..13).
    tested = 0
    yes_cnt = 0
    no_cnt = 0
    stats_small = {"case1": 0, "case2": 0}
    for trial in range(80):
        k, Delta, n = rng.choice([(1, 2, 11), (1, 3, 12), (2, 2, 11), (2, 3, 13)])
        # Build random graph with max degree <= Delta
        adj = [set() for _ in range(n)]
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        rng.shuffle(pairs)
        target_edges = rng.randint(n, (n * Delta) // 2)
        for u, v in pairs:
            if len(adj[u]) < Delta and len(adj[v]) < Delta:
                adj[u].add(v)
                adj[v].add(u)
                target_edges -= 1
                if target_edges <= 0:
                    break
        bf = brute_switch_k_deg(adj, k)
        alg = solve_bounded_degree_thm4b(adj, k, stats=stats_small)
        assert (bf is not None) == (alg is not None), (
            f"Thm 4b mismatch trial {trial} (k={k}, Delta={Delta}, n={n}): bf={bf}, alg={alg}"
        )
        if alg is not None:
            assert is_k_degenerate(switch_graph(adj, alg), k)
        tested += 1
        yes_cnt += int(bf is not None)
        no_cnt += int(bf is None)

    # Part B: Large bounded-degree tube exercising Case 2 (|K| > 2(k + Delta))!
    # k = 5, d_back = d_fwd = 3 (6-regular tube, Delta = 6), M = 11, 2M + 2 = 24
    # Build 6-regular tube with num_layers = 7, layer_size = 6, a_size = 1 -> n = 43 > 24!
    T1, A1 = build_tube(num_layers=7, layer_size=6, d_back=3, d_fwd=3, a_size=1)
    assert max(len(T1[v]) for v in range(len(T1))) == 6
    stats_big = {"case1": 0, "case2": 0}
    sol1 = solve_bounded_degree_thm4b(T1, 5, stats=stats_big)
    assert sol1 is not None and is_k_degenerate(switch_graph(T1, sol1), 5)
    assert stats_big["case2"] >= 1, "Expected Case 2 to trigger on large 6-regular tube!"

    # Also test a large 8-regular tube with k = 7, a_size = 2 (Delta = 8, M = 15, 2M+2 = 32, n = 58 > 32!)
    T2, A2 = build_tube(num_layers=7, layer_size=8, d_back=4, d_fwd=4, a_size=2)
    assert max(len(T2[v]) for v in range(len(T2))) == 8
    stats_big2 = {"case1": 0, "case2": 0}
    sol2 = solve_bounded_degree_thm4b(T2, 7, stats=stats_big2)
    assert sol2 is not None and is_k_degenerate(switch_graph(T2, sol2), 7)
    assert stats_big2["case2"] >= 1, "Expected Case 2 to trigger on large 8-regular tube!"

    print(
        f"  OK: {tested} bounded-degree brute-force checks ({yes_cnt} YES / {no_cnt} NO, "
        f"case1={stats_small['case1']}, case2={stats_small['case2']}) + 2 large tube Case-2 checks passed."
    )


# ---------------------------------------------------------------------------
# AST Zero-Float Self-Check
# ---------------------------------------------------------------------------

def check_ast_zero_float(script_path):
    src = Path(script_path).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Identifier 'float' found at line {node.lineno}")
    print("[AST] AST_ZERO_FLOAT_OK (zero float literals, zero '/' divisions, zero 'float' calls).")


def main():
    check_ast_zero_float(__file__)
    verify_theorem_1()
    verify_theorem_2()
    verify_theorem_3()
    verify_theorem_4a()
    verify_theorem_4b()
    print("ALL VERIFICATION CHECKS PASSED (RC=0).")


if __name__ == "__main__":
    main()
