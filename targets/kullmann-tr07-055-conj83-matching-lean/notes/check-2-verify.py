"""Independent from-scratch pure-int verifier for kullmann-tr07-055-conj83-matching-lean.

ZERO floating point. Checks:
1. Counterexample 1 (K_{2,3}): connectedness, exact 5x5 distance matrix D(K_{2,3}),
   exact CM(F) == D(K_{2,3}), clause-distinctness, no pure variables, hitting,
   delta(F)=1, satisfiability witness, strict tight subset S={0,1,4} (delta=1),
   nonempty matching autarky <v3->1, v4->0>, and EXHAUSTIVE proof over ALL
   multicliques (complete k-partite subgraphs, k>=2) of D(K_{2,3}) that NO
   multiclique partition has cost <= 3!
2. Counterexample 2 (K_{2,4}): connectedness, exact 6x6 distance matrix D(K_{2,4}),
   exact CM(F_{2,4}) == D(K_{2,4}), clause-distinctness, no pure variables,
   delta=1, strict tight subset S={0,1,5}, matching autarky <v3->1, v4->1, v5->0>,
   and EXHAUSTIVE proof over ALL multiclique partitions of cost <= 4 (incl.
   (5), (4,2), (3,3), (3,2,2), (2,2,2,2)) that NONE exists!
"""

from collections import deque


def dist_matrix(n: int, edges: list) -> list:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        dq = deque([s])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if d[y] == -1:
                    d[y] = d[x] + 1
                    dq.append(y)
        assert all(x >= 0 for x in d), "graph disconnected!"
        D.append(d)
    return D


def cm_of_boolean_clauses(clauses: list) -> list:
    c = len(clauses)
    M = [[0] * c for _ in range(c)]
    for i in range(c):
        for j in range(i + 1, c):
            cnt = 0
            for v, val in clauses[i].items():
                if v in clauses[j] and clauses[j][v] != val:
                    cnt += 1
            M[i][j] = M[j][i] = cnt
    return M


def check_clause_set_props(clauses: list, vars_list: list, D: list, tight_S: set, autarky: dict, sat_w: dict):
    c = len(clauses)
    # Pairwise distinct clauses
    frozen = [frozenset(cl.items()) for cl in clauses]
    assert len(set(frozen)) == c
    # Boolean values in {0, 1} & no pure variables
    for v in vars_list:
        vals = {cl[v] for cl in clauses if v in cl}
        assert vals == {0, 1}, f"pure or unused var {v}: {vals}"
    # Exact CM == D
    assert cm_of_boolean_clauses(clauses) == D
    # Hitting
    for i in range(c):
        for j in range(i + 1, c):
            assert D[i][j] >= 1
    # Deficiency
    assert c - len(vars_list) == 1
    # Satisfiability witness (each clause {v != val} satisfied iff sat_w[v] != val)
    for cl in clauses:
        assert any(sat_w[v] != val for v, val in cl.items())
    # Strict tight subset S
    assert 0 < len(tight_S) < c
    s_vars = {v for i in tight_S for v in clauses[i].keys()}
    assert len(tight_S) - len(s_vars) == 1
    # Nonempty matching autarky: touches exactly comp(S), injective matching var -> clause
    touched = {i for i in range(c) if any(v in autarky for v in clauses[i].keys())}
    assert touched == set(range(c)) - tight_S
    # Check existence of injective matching (each v in autarky used <= 1 time)
    t_list = sorted(touched)
    used_v = set()

    def match_dfs(idx: int) -> bool:
        if idx == len(t_list):
            return True
        ci = t_list[idx]
        for v, val in clauses[ci].items():
            if v in autarky and autarky[v] != val and v not in used_v:
                used_v.add(v)
                if match_dfs(idx + 1):
                    return True
                used_v.remove(v)
        return False

    assert len(autarky) >= 1 and match_dfs(0)


def enumerate_multicliques(n: int, cap_mat: list, k: int) -> list:
    """All canonical complete k-partite subgraphs (k nonempty parts) fitting in cap_mat.
    Represented as tuple of edge-bitmasks / edge-weight list length m = n(n-1)/2."""
    # Assign each vertex to 0 (absent) or 1..k (part id), canonicalizing first occurrence of each part!
    parts = [0] * n
    pair_idx = {}
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            pair_idx[(i, j)] = len(pairs)
            pairs.append((i, j))
    out = []

    def dfs(v: int, max_p: int):
        if n - v < k - max_p:
            return
        if v == n:
            if max_p == k:
                # Compute edge list
                vec = [0] * len(pairs)
                cnt = 0
                for idx, (a, b) in enumerate(pairs):
                    if parts[a] > 0 and parts[b] > 0 and parts[a] != parts[b]:
                        if cap_mat[a][b] == 0:
                            return
                        vec[idx] = 1
                        cnt += 1
                out.append((cnt, tuple(vec)))
            return
        # Option 0: absent
        parts[v] = 0
        dfs(v + 1, max_p)
        # Option 1..min(k, max_p+1)
        upper = min(k, max_p + 1)
        for p in range(1, upper + 1):
            # Prune immediately against already placed vertices
            ok = True
            for u in range(v):
                if parts[u] > 0 and parts[u] != p and cap_mat[u][v] == 0:
                    ok = False
                    break
            if ok:
                parts[v] = p
                dfs(v + 1, max(max_p, p))

    dfs(0, 0)
    # Deduplicate edge vectors (different vertex assignments only produce distinct edge vectors when same graph? keep unique)
    return sorted(set(out), reverse=True)


def can_partition_cost(n: int, D: list, max_cost: int) -> bool:
    """Exact exhaustive check whether D admits a multiclique partition of cost sum(k_r-1) <= max_cost."""
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    target = tuple(D[i][j] for i, j in pairs)
    total_e = sum(target)
    # Cache multicliques for k = 2..min(n, max_cost+1)
    mc = {}
    for k in range(2, min(n, max_cost + 1) + 1):
        mc[k] = enumerate_multicliques(n, D, k)
    # Max edges per k
    max_e = {k: (mc[k][0][0] if mc[k] else 0) for k in mc}

    # Enumerate integer partitions of cost c <= max_cost into parts (k_r - 1) >= 1 (sorted desc)
    def gen_k_multisets(rem_cost: int, max_part: int):
        yield []
        for p in range(min(rem_cost, max_part), 0, -1):
            if p + 1 <= n:
                for rest in gen_k_multisets(rem_cost - p, p):
                    yield [p + 1] + rest

    for ks in gen_k_multisets(max_cost, max_cost):
        if sum(max_e[k] for k in ks) < total_e:
            continue
        # Backtracking exact partition using ks (sorted descending)
        m = len(pairs)
        rem_cap = list(target)
        # Precompute suffix max edge capacities
        suf_max = [0] * (len(ks) + 1)
        for i in range(len(ks) - 1, -1, -1):
            suf_max[i] = suf_max[i + 1] + max_e[ks[i]]

        def bt(idx: int, min_mc_idx: int, rem_sum: int) -> bool:
            if idx == len(ks):
                return rem_sum == 0
            k = ks[idx]
            if rem_sum > suf_max[idx]:
                return False
            cands = mc[k]
            start = min_mc_idx if (idx > 0 and ks[idx] == ks[idx - 1]) else 0
            # Find need: must cover at least rem_sum - suf_max[idx+1]
            min_cnt = rem_sum - suf_max[idx + 1]
            for ci in range(start, len(cands)):
                cnt, vec = cands[ci]
                if cnt < min_cnt:
                    break  # sorted descending!
                ok = True
                for e in range(m):
                    if vec[e] and rem_cap[e] == 0:
                        ok = False
                        break
                if ok:
                    for e in range(m):
                        if vec[e]:
                            rem_cap[e] -= 1
                    if bt(idx + 1, ci, rem_sum - cnt):
                        return True
                    for e in range(m):
                        if vec[e]:
                            rem_cap[e] += 1
            return False

        if bt(0, 0, total_e):
            return True
    return False


def main() -> None:
    print("Independent pure-int verifier: kullmann-tr07-055-conj83-matching-lean")

    # 1. K_{2,3} (5 clauses, 4 Boolean vars)
    e23 = [(i, j) for i in (0, 1) for j in (2, 3, 4)]
    D23 = dist_matrix(5, e23)
    F23 = [
        {1: 0, 2: 0},
        {1: 1, 2: 1},
        {1: 0, 2: 1, 3: 0, 4: 0},
        {1: 0, 2: 1, 3: 1, 4: 1},
        {1: 1, 2: 0},
    ]
    check_clause_set_props(F23, [1, 2, 3, 4], D23, {0, 1, 4}, {3: 1, 4: 0}, {1: 0, 2: 1, 3: 1, 4: 0})
    assert not can_partition_cost(5, D23, 3)
    assert can_partition_cost(5, D23, 4)
    print("  [OK] K_{2,3}: CM==D, delta=1, matching autarky, EXACT (no cost<=3 partition, cost 4 exists)")

    # 2. K_{2,4} (6 clauses, 5 Boolean vars)
    e24 = [(i, j) for i in (0, 1) for j in (2, 3, 4, 5)]
    D24 = dist_matrix(6, e24)
    # Build F24 from the 5 bicliques in PROOF.md l. 107:
    bics = [
        ({1, 2, 3, 4}, {0, 5}),
        ({1, 5}, {0, 2, 3, 4}),
        ({2}, {3, 4}),
        ({2, 4}, {3}),
        ({4}, {2, 3}),
    ]
    F24 = [{} for _ in range(6)]
    for vi, (A, B) in enumerate(bics, 1):
        for c in A:
            F24[c][vi] = 0
        for c in B:
            F24[c][vi] = 1
    check_clause_set_props(F24, [1, 2, 3, 4, 5], D24, {0, 1, 5}, {3: 1, 4: 1, 5: 0}, {1: 0, 2: 1, 3: 1, 4: 1, 5: 0})
    assert not can_partition_cost(6, D24, 4)
    assert can_partition_cost(6, D24, 5)
    print("  [OK] K_{2,4}: CM==D, delta=1, matching autarky, EXACT (no cost<=4 partition, cost 5 exists)")
    print("PASS")


if __name__ == "__main__":
    main()
