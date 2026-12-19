"""Independent from-scratch exact-arithmetic verifier for ECCC TR98-061 §7 p. 18:
Deterministic O(n^6(n+m))-delay enumeration of maximal fairly independent sets.

Written directly from TR98-061 p. 18 and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division: pure Python int.
"""

from __future__ import annotations

import itertools
import random
from collections import deque
from typing import FrozenSet, List, Sequence, Set, Tuple


Adj = List[Set[int]]


def induced_edge_count(adj: Adj, S: Set[int] | FrozenSet[int]) -> int:
    deg_sum = 0
    for u in S:
        for w in adj[u]:
            if w in S:
                deg_sum += 1
    assert deg_sum % 2 == 0
    return deg_sum // 2


def comp_greedy(adj: Adj, n: int, t: int, X: Set[int] | FrozenSet[int]) -> FrozenSet[int]:
    S = set(X)
    cur_e = induced_edge_count(adj, S)
    assert cur_e <= t
    for w in range(n):
        if w in S:
            continue
        add_e = sum(1 for z in adj[w] if z in S)
        if cur_e + add_e <= t:
            S.add(w)
            cur_e += add_e
    return frozenset(S)


def core_d(adj: Adj, S: Set[int] | FrozenSet[int], d: int) -> Set[int]:
    K = set(S)
    deg = {u: sum(1 for w in adj[u] if w in K) for u in K}
    dq = deque(u for u in K if deg[u] < d)
    in_q = set(dq)
    while dq:
        u = dq.popleft()
        if u not in K:
            continue
        K.remove(u)
        for w in adj[u]:
            if w in K:
                deg[w] -= 1
                if deg[w] < d and w not in in_q:
                    in_q.add(w)
                    dq.append(w)
    for u in K:
        assert sum(1 for w in adj[u] if w in K) >= d
    return K


def canonical_order(adj: Adj, I_star: FrozenSet[int]) -> List[int]:
    H = set(I_star)
    rev: List[int] = []
    while H:
        # minimize deg_H(v), break ties by largest label (1-based == 0-based order)
        v = min(H, key=lambda u: (sum(1 for w in adj[u] if w in H), -u))
        rev.append(v)
        H.remove(v)
    rev.reverse()
    return rev


def prefix_overlap_len(I: FrozenSet[int], can: Sequence[int]) -> int:
    k = 0
    for v in can:
        if v in I:
            k += 1
        else:
            break
    return k


def generate_neighbors(adj: Adj, n: int, t: int, I: FrozenSet[int]) -> Set[FrozenSet[int]]:
    out: Set[FrozenSet[int]] = set()
    I_set = set(I)
    for v_star in range(n):
        if v_star in I_set:
            continue
        # Rule 0 (d* = 0)
        X0 = (I_set - adj[v_star]) | {v_star}
        if induced_edge_count(adj, X0) <= t:
            out.add(comp_greedy(adj, n, t, X0))
        I_plus = I_set | {v_star}
        # Rule 1 (1 <= d* <= 4)
        for d_star in range(1, min(5, n)):
            K = core_d(adj, I_plus, d_star)
            if v_star not in K:
                continue
            N_K = sorted(adj[v_star] & K)
            if len(N_K) < d_star:
                continue
            if induced_edge_count(adj, K) <= t:
                out.add(comp_greedy(adj, n, t, K))
            # Avoid combinatorial blowup on huge dense graphs? Here n <= 11 so exact!
            for P0_tup in itertools.combinations(N_K, d_star):
                P0 = set(P0_tup)
                rem_nb = set(N_K) - P0
                K1 = core_d(adj, K - rem_nb, d_star)
                if v_star not in K1:
                    continue
                if induced_edge_count(adj, K1) <= t:
                    out.add(comp_greedy(adj, n, t, K1))
                for u in K1:
                    if u != v_star:
                        X = K1 - {u}
                        if induced_edge_count(adj, X) <= t:
                            out.add(comp_greedy(adj, n, t, X))
        # Rule 2 (5 <= d* <= n - 1)
        for d_star in range(5, n):
            K = core_d(adj, I_plus, d_star)
            if v_star not in K:
                continue
            N0 = sorted(adj[v_star] & K)
            if len(N0) < d_star:
                continue
            if induced_edge_count(adj, K) <= t:
                out.add(comp_greedy(adj, n, t, K))
            # Rule 2A: 1 <= |D| <= 4, D subset K \ {v*}
            K_minus = sorted(K - {v_star})
            for sz in range(1, min(5, len(K_minus) + 1)):
                for D_tup in itertools.combinations(K_minus, sz):
                    X = K - set(D_tup)
                    if induced_edge_count(adj, X) <= t:
                        out.add(comp_greedy(adj, n, t, X))
            # Rule 2B: balanced r = d* + 4 blocks
            r = d_star + 4
            blocks: List[List[int]] = [[] for _ in range(r)]
            for idx, w in enumerate(N0):
                blocks[idx % r].append(w)
            for idxs in itertools.combinations(range(r), 4):
                D = set()
                for bi in idxs:
                    D.update(blocks[bi])
                X = K - D
                if induced_edge_count(adj, X) <= t:
                    out.add(comp_greedy(adj, n, t, X))
    return out


def enum_fairly_indep(adj: Adj, n: int, t: int) -> List[FrozenSet[int]]:
    if n == 0:
        return [frozenset()]
    I0 = comp_greedy(adj, n, t, set())
    visited: Set[FrozenSet[int]] = {I0}
    dq = deque([I0])
    out: List[FrozenSet[int]] = []
    while dq:
        I = dq.popleft()
        out.append(I)
        for Ip in generate_neighbors(adj, n, t, I):
            if Ip not in visited:
                visited.add(Ip)
                dq.append(Ip)
    return out


def brute_fairly_indep(adj: Adj, n: int, t: int) -> Set[FrozenSet[int]]:
    feasible: List[int] = []
    edge_pairs = [(u, w) for u in range(n) for w in adj[u] if u < w]
    for mask in range(1 << n):
        ec = 0
        for u, w in edge_pairs:
            if ((mask >> u) & 1) and ((mask >> w) & 1):
                ec += 1
        if ec <= t:
            feasible.append(mask)
    feas_set = set(feasible)
    res: Set[FrozenSet[int]] = set()
    for mask in feasible:
        maximal = True
        for v in range(n):
            if not ((mask >> v) & 1):
                if (mask | (1 << v)) in feas_set:
                    maximal = False
                    break
        if maximal:
            res.add(frozenset(v for v in range(n) if (mask >> v) & 1))
    return res


def test_subcase_2b_arithmetic() -> None:
    q1_pairs = []
    checked = 0
    for d_star in range(5, 101):
        r = d_star + 4
        for N in range(4 * d_star - 5, max(4 * d_star + 100, 3 * r + 5)):
            q = N // r
            rho = N % r
            assert q >= 1
            if q == 1:
                q1_pairs.append((d_star, N))
            D_lb = 4 * q + max(0, rho - d_star)
            lhs = D_lb * (d_star + 1)
            rhs = 2 * N
            assert lhs >= rhs, (d_star, N, q, rho, D_lb, lhs, rhs)
            checked += 1
    assert q1_pairs == [(5, 15), (5, 16), (5, 17), (6, 19)], q1_pairs
    print(f"  [OK] Subcase 2B exact arithmetic PASS ({checked} pairs; q=1 exact 4 pairs)")


def make_graph(n: int, edges: Sequence[Tuple[int, int]]) -> Adj:
    adj: Adj = [set() for _ in range(n)]
    for u, w in edges:
        assert u != w
        adj[u].add(w)
        adj[w].add(u)
    return adj


def test_end_to_end_and_corollaries() -> None:
    rng = random.Random(98061)
    # Named graphs
    cases = [
        ("n0", 0, [], 0),
        ("n1_t0", 1, [], 0),
        ("K6_t0", 6, list(itertools.combinations(range(6), 2)), 0),
        ("K6_t5", 6, list(itertools.combinations(range(6), 2)), 5),
        ("K6_t15", 6, list(itertools.combinations(range(6), 2)), 15),
        ("star_6_t3", 7, [(0, i) for i in range(1, 7)], 3),
        ("K33_t4", 6, [(i, j) for i in range(3) for j in range(3, 6)], 4),
        ("rand_10_4_3_like", 10, list(itertools.combinations(range(10), 2)), 13),
    ]
    for name, n, edges, t in cases:
        adj = make_graph(n, edges)
        got = enum_fairly_indep(adj, n, t)
        assert len(got) == len(set(got)), f"Duplicate in {name}"
        want = brute_fairly_indep(adj, n, t)
        assert set(got) == want, (name, len(got), len(want))
        # Check Cor. 2 bijection (minimal k-edge-covers)
        m = len(edges)
        if t <= m:
            k = m - t
            covers = {frozenset(range(n)) - I for I in got}
            for C in covers:
                assert m - induced_edge_count(adj, set(range(n)) - C) >= k
                for u in C:
                    assert m - induced_edge_count(adj, set(range(n)) - (C - {u})) < k
        # Check Cor. 3 bijection (maximal t-defective cliques of complement H)
        if n > 0:
            edge_set = {(min(u, w), max(u, w)) for u, w in edges}
            H_adj = make_graph(n, [(u, w) for u in range(n) for w in range(u + 1, n) if (u, w) not in edge_set])
            for I in got:
                missing = len(I) * (len(I) - 1) // 2 - induced_edge_count(H_adj, I)
                assert missing <= t

    # Random graphs n=6..9 across varied densities & budgets
    sol_tot = 0
    for trial in range(50):
        n = rng.randint(6, 9)
        p_num = rng.randint(2, 8)
        edges = [(u, w) for u in range(n) for w in range(u + 1, n) if rng.randint(1, 10) <= p_num]
        adj = make_graph(n, edges)
        m = len(edges)
        t = rng.randint(0, m) if m > 0 else 0
        got = enum_fairly_indep(adj, n, t)
        assert len(got) == len(set(got))
        want = brute_fairly_indep(adj, n, t)
        assert set(got) == want, (trial, n, m, t)
        sol_tot += len(got)
    print(f"  [OK] End-to-end EnumFairlyIndependent + Cor. 2/3 exact ({len(cases)} named + 50 random, {sol_tot} sols, 0 dupes)")


def test_subcase_2b_graph_adversarial() -> None:
    """Explicitly trigger the tightest Subcase 2B case (d*=5, N=15, r=9, rho=6, 5*6 == 2*15)
    and several random d* in {5,6,7} Subcase 2B instances!
    """
    rng = random.Random(2026061)
    triggered = 0
    for d_star, N_deg in [(5, 15), (5, 16), (5, 17), (6, 19), (7, 25), (8, 30)]:
        # Build P of size 2*d_star (min deg d_star) + v* connected to P0 (size d_star)
        # Plus A of size a = N_deg - d_star connected to v*, all in I, with min deg of G[I cup {v*}] >= d_star!
        p_sz = d_star + 2  # clique of size d_star + 2 has min deg d_star + 1
        a_sz = N_deg - d_star
        n = p_sz + a_sz + 1
        v_star = n - 1
        P = list(range(p_sz))
        A = list(range(p_sz, p_sz + a_sz))
        adj: Adj = [set() for _ in range(n)]
        # Make P a clique (minus nothing), connect A to enough of A u P so every vertex in I u {v*} has deg >= d_star
        for u, w in itertools.combinations(P, 2):
            adj[u].add(w); adj[w].add(u)
        for u, w in itertools.combinations(A, 2):
            if rng.randint(1, 3) <= 2:
                adj[u].add(w); adj[w].add(u)
        # Ensure every a in A has deg >= d_star in P u A
        for a in A:
            for u in P:
                if len(adj[a]) < d_star:
                    adj[a].add(u); adj[u].add(a)
        # Connect v_star to first d_star vertices of P and ALL of A
        for u in P[:d_star] + A:
            adj[v_star].add(u); adj[u].add(v_star)
        # Check exact core condition
        I_set = set(P + A)
        t = induced_edge_count(adj, I_set)  # tight budget! I is feasible, I u {v*} has excess N_deg!
        K = core_d(adj, I_set | {v_star}, d_star)
        assert v_star in K and len(adj[v_star] & K) == N_deg
        # Apply Rule 2B directly (fast, without enumerating Rule 1/2A)
        N0 = sorted(adj[v_star] & K)
        r = d_star + 4
        blocks: List[List[int]] = [[] for _ in range(r)]
        for idx, w in enumerate(N0):
            blocks[idx % r].append(w)
        found = False
        P0_set = set(P[:d_star])
        for idxs in itertools.combinations(range(r), 4):
            D = set()
            for bi in idxs:
                D.update(blocks[bi])
            if D & P0_set:
                continue
            X = K - D
            if set(P + [v_star]).issubset(X) and induced_edge_count(adj, X) <= t:
                found = True
                break
        assert found, (d_star, N_deg)
        triggered += 1
    print(f"  [OK] Subcase 2B adversarial graph test PASS ({triggered}/{triggered}, incl. tight (5,15) & (6,19))")


def main() -> None:
    print("Running check-1 independent verifier for ECCC TR98-061 §7...")
    test_subcase_2b_arithmetic()
    test_end_to_end_and_corollaries()
    test_subcase_2b_graph_adversarial()
    print("PASS")


if __name__ == "__main__":
    main()
