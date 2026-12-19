#!/usr/bin/env python3
"""
Exact zero-float verifier for targets/kullmann-tr07-055-conj83-matching-lean/
(Oliver Kullmann, ECCC TR07-055 Rev. 1 Conj. 8.3 / arXiv:1103.3693v1 Conj. 2.7.3).

Verifies:
1. Counterexample 1: G = K_{2,3} (5 vertices, 4 Boolean variables, delta = 1).
   - Connectedness and exact distance matrix D(K_{2,3}).
   - Clause-distinct Boolean clause-set F, no pure variables, exact CM(F) == D(K_{2,3}).
   - Satisfiability witness.
   - Explicit nonempty matching autarky phi = <v3->1, v4->0> touching {C2, C3}.
   - Strict tight subset S = {C0, C1, C4} with delta(S) = 3 - 2 = 1 = delta(F).
   - Complete exhaustive nonexistence of ANY generalised multiclique partition of
     D(K_{2,3}) of cost <= 3 (all partitions of cost <= 3: (2), (3), (2,2), (4), (3,2), (2,2,2)).
2. Counterexample 2: G = K_{2,4} (6 vertices, 5 Boolean variables, delta = 1).
   - Connectedness, exact CM(F_{2,4}) == D(K_{2,4}), no pure variables, matching autarky,
     strict tight subset {0, 1, 5}.
   - Complete exhaustive nonexistence of ANY generalised multiclique partition of
     D(K_{2,4}) of cost <= 4 (edge count rules out cost<=3 except (2,2,2) [max 27] & (3,2) [max 21<22];
     checks (4,2), (3,3), (3,2,2), (2,2,2,2), and (2,2,2)).
"""
from __future__ import annotations
from collections import deque
from itertools import combinations


def dist_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D = []
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(d >= 0 for d in dist), "graph not connected"
        D.append(dist)
    return D


def check_clause_set(name: str, clauses: list[dict[str, int]], D: list[list[int]],
                     autarky: dict[str, int], match_map: dict[int, str],
                     tight_subset: tuple[int, ...], sat_assign: dict[str, int]):
    n = len(clauses)
    assert len(D) == n
    # Pairwise distinct clauses
    frozen = {frozenset(c.items()) for c in clauses}
    assert len(frozen) == n, "duplicate clauses"
    # Boolean, no pure variables
    vars_all = sorted({v for c in clauses for v in c})
    for v in vars_all:
        vals = {c[v] for c in clauses if v in c}
        assert vals == {0, 1}, f"variable {v} has values {vals}"
    # Exact conflict matrix == D
    for i in range(n):
        assert D[i][i] == 0
        for j in range(i + 1, n):
            confs = sum(1 for v in clauses[i] if v in clauses[j] and clauses[i][v] != clauses[j][v])
            assert confs == D[i][j], f"{name}: ({i},{j}) got {confs}, expected {D[i][j]}"
    delta_F = n - len(vars_all)
    # Check satisfiability witness
    for i, c in enumerate(clauses):
        assert any(sat_assign[v] != val for v, val in c.items()), f"{name}: sat fails on C{i}"
    # Check nonempty matching autarky
    assert len(autarky) >= 1
    touched = [i for i, c in enumerate(clauses) if set(c.keys()) & set(autarky.keys())]
    assert set(touched) == set(match_map.keys()), (touched, match_map)
    used_vars = set()
    for i, v in match_map.items():
        assert v in autarky and v in clauses[i]
        assert autarky[v] != clauses[i][v]  # literal (v != clauses[i][v]) satisfied by autarky
        assert v not in used_vars  # Boolean: each var used at most |D_v| - 1 = 1 time
        used_vars.add(v)
    # Check strict tight subset
    assert 1 <= len(tight_subset) < n
    vs_S = {v for i in tight_subset for v in clauses[i]}
    delta_S = len(tight_subset) - len(vs_S)
    assert delta_S == delta_F, (delta_S, delta_F)
    print(f"[OK] {name}: c={n}, n={len(vars_all)}, delta={delta_F}, strict S={tight_subset} delta(S)={delta_S}, autarky={autarky}")


def gen_multiclique_evs(n: int, k: int, target: tuple[int, ...]) -> list[tuple[int, ...]]:
    """All distinct edge-indicator vectors of complete k-partite subgraphs <= target."""
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    seen = set()

    def bt(u: int, maxc: int, col: list[int]):
        if u == n:
            if maxc == k:
                ev = tuple(
                    1 if (col[i] and col[j] and col[i] != col[j]) else 0
                    for i, j in pairs
                )
                for e in range(len(pairs)):
                    if ev[e] > target[e]:
                        return
                seen.add(ev)
            return
        lim = min(k, maxc + 1)
        for c in range(0, lim + 1):
            col[u] = c
            bt(u + 1, max(maxc, c), col)

    bt(0, 0, [0] * n)
    return sorted(seen)


def turan_max_edges(n: int, k: int) -> int:
    q, r = divmod(n, k)
    sizes = [q + (1 if i < r else 0) for i in range(k)]
    return (n * n - sum(s * s for s in sizes)) // 2


def has_partition(target: tuple[int, ...], ps: tuple[int, ...], cache: dict[int, list[tuple[int, ...]]],
                  sets: dict[int, set[tuple[int, ...]]]) -> bool:
    m = len(target)
    rem_tot = sum(target)
    # Compute suffix max edge sums using len(target) = n*(n-1)//2
    n = 1
    while n * (n - 1) // 2 < m:
        n += 1
    assert n * (n - 1) // 2 == m
    suf = [0] * (len(ps) + 1)
    for i in range(len(ps) - 1, -1, -1):
        suf[i] = suf[i + 1] + turan_max_edges(n, ps[i])
    if rem_tot > suf[0]:
        return False

    def rec(idx: int, rem: tuple[int, ...], srem: int, start: int) -> bool:
        if idx == len(ps) - 1:
            return rem in sets[ps[idx]]
        k = ps[idx]
        cands = cache[k]
        same_next = (ps[idx + 1] == k)
        min_ev_sum = srem - suf[idx + 1]
        for j in range(start, len(cands)):
            ev = cands[j]
            es = sum(ev)
            if es < min_ev_sum:
                continue
            ok = True
            for e in range(m):
                if ev[e] > rem[e]:
                    ok = False
                    break
            if not ok:
                continue
            rem2 = tuple(rem[e] - ev[e] for e in range(m))
            if rec(idx + 1, rem2, srem - es, j if same_next else 0):
                return True
        return False

    return rec(0, target, rem_tot, 0)


def test_k23():
    n = 5
    edges = [(i, j) for i in range(2) for j in range(2, 5)]
    D = dist_matrix(n, edges)
    F = [
        {"v1": 0, "v2": 0},
        {"v1": 1, "v2": 1},
        {"v1": 0, "v2": 1, "v3": 0, "v4": 0},
        {"v1": 0, "v2": 1, "v3": 1, "v4": 1},
        {"v1": 1, "v2": 0},
    ]
    check_clause_set(
        "K_{2,3}", F, D,
        autarky={"v3": 1, "v4": 0},
        match_map={2: "v3", 3: "v4"},
        tight_subset=(0, 1, 4),
        sat_assign={"v1": 0, "v2": 1, "v3": 1, "v4": 0},
    )
    target = tuple(D[i][j] for i in range(n) for j in range(i + 1, n))
    assert sum(target) == 14
    cache = {k: gen_multiclique_evs(n, k, target) for k in (2, 3, 4)}
    sets = {k: set(v) for k, v in cache.items()}
    # Check ALL partitions of total cost <= 3
    for ps in [(2,), (3,), (2, 2), (4,), (3, 2), (2, 2, 2)]:
        assert not has_partition(target, ps, cache, sets), f"unexpected partition {ps}"
    print(f"[OK] K_{{2,3}} exhaustive exactness: no multiclique partition of cost <= 3 ({ {k: len(v) for k, v in cache.items()} })")


def test_k24():
    n = 6
    edges = [(i, j) for i in range(2) for j in range(2, 6)]
    D = dist_matrix(n, edges)
    bicliques = [
        ("v1", [1, 2, 3, 4], [0, 5]),
        ("v2", [1, 5], [0, 2, 3, 4]),
        ("v3", [2], [3, 4]),
        ("v4", [2, 4], [3]),
        ("v5", [4], [2, 3]),
    ]
    F = [{} for _ in range(n)]
    for name, A, B in bicliques:
        for u in A:
            F[u][name] = 0
        for u in B:
            F[u][name] = 1
    check_clause_set(
        "K_{2,4}", F, D,
        autarky={"v3": 1, "v4": 1, "v5": 0},
        match_map={2: "v3", 3: "v5", 4: "v4"},
        tight_subset=(0, 1, 5),
        sat_assign={"v1": 0, "v2": 1, "v3": 1, "v4": 1, "v5": 0},
    )
    target = tuple(D[i][j] for i in range(n) for j in range(i + 1, n))
    assert sum(target) == 22
    cache = {k: gen_multiclique_evs(n, k, target) for k in (2, 3, 4, 5)}
    sets = {k: set(v) for k, v in cache.items()}
    # Note: partitions of cost <= 3: (2)[9], (3)[12], (2,2)[18], (4)[13], (3,2)[21] all < 22;
    # check (2,2,2) and all partitions of cost == 4: (5), (4,2), (3,3), (3,2,2), (2,2,2,2)
    for ps in [(2, 2, 2), (5,), (4, 2), (3, 3), (3, 2, 2)]:
        assert not has_partition(target, ps, cache, sets), f"unexpected partition {ps}"
    # Check (2,2,2,2) with exact SAT (fast & complete, zero floats)
    from pysat.solvers import Solver
    t = 4
    nxt = 1

    def nv():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    a = [[nv() for _ in range(n)] for _ in range(t)]
    b = [[nv() for _ in range(n)] for _ in range(t)]
    e = [{(u, v): nv() for u in range(n) for v in range(u + 1, n)} for _ in range(t)]
    s = Solver(name="cd195")
    for r in range(t):
        for u in range(n):
            s.add_clause([-a[r][u], -b[r][u]])
        for u in range(n):
            for v in range(u + 1, n):
                x1, x2 = nv(), nv()
                s.add_clause([-x1, a[r][u]])
                s.add_clause([-x1, b[r][v]])
                s.add_clause([x1, -a[r][u], -b[r][v]])
                s.add_clause([-x2, b[r][u]])
                s.add_clause([-x2, a[r][v]])
                s.add_clause([x2, -b[r][u], -a[r][v]])
                s.add_clause([-e[r][(u, v)], x1, x2])
                s.add_clause([e[r][(u, v)], -x1])
                s.add_clause([e[r][(u, v)], -x2])
    for u in range(n):
        for v in range(u + 1, n):
            lits = [e[r][(u, v)] for r in range(t)]
            d = D[u][v]
            for comb in combinations(lits, d + 1):
                s.add_clause([-x for x in comb])
            for comb in combinations(lits, t - d + 1):
                s.add_clause(list(comb))
    assert not s.solve(), "unexpected (2,2,2,2) partition for K_{2,4}"
    s.delete()
    print("[OK] K_{2,4} exhaustive exactness: no multiclique partition of cost <= 4 (incl. CaDiCaL195 UNSAT for (2,2,2,2))")


def main():
    test_k23()
    test_k24()
    print("PASS")


if __name__ == "__main__":
    main()
