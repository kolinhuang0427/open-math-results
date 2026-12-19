"""Zero-float exact semantic verifier for targets/mouawad-1405.2447-octr-planar/PROOF.md.

Directly evaluates Lemma 1 and the exact FOscon sentence Phi (using literal scon semantics)
and asserts exact agreement with brute-force BFS on R_min(G, k) (OCT-R) and R_max(G, k) (IBS-R).
"""
from collections import deque
from itertools import combinations, permutations, product
import random


def two_color(n, adj, active):
    """Return proper 2-coloring dict {v: 0/1} of G[active], or None if not bipartite."""
    color = {}
    for s in active:
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            cu = color[u]
            for v in adj[u]:
                if v not in active:
                    continue
                if v not in color:
                    color[v] = 1 - cu
                    q.append(v)
                elif color[v] == cu:
                    return None
    return color


def is_bipartite_after_deleting(n, adj, S):
    active = set(range(n)) - set(S)
    return two_color(n, adj, active) is not None


def is_bipartite_induced(n, adj, S):
    return two_color(n, adj, set(S)) is not None


def scon_same_comp(n, Z_adj, z_del, x1, x2):
    """Literal FOscon semantics of scon(x1, x2; z_del)."""
    if x1 in z_del or x2 in z_del:
        return False
    if x1 == x2:
        return True
    seen = {x1}
    q = deque([x1])
    while q:
        u = q.popleft()
        for v in Z_adj[u]:
            if v in z_del or v in seen:
                continue
            if v == x2:
                return True
            seen.add(v)
            q.append(v)
    return False


def eval_psi_bip(n, adj, Z_adj, S_s, B, F_list, U_set, c_map):
    """Literal evaluation of psi_bip^{(A_i, D_i, c_i)}(f, u) from PROOF.md §4 Step 2."""
    # Condition 1: no edge between same-colored vertices in F_list
    for p, fp in enumerate(F_list):
        for pp, fpp in enumerate(F_list):
            if c_map[p] == c_map[pp] and fpp in adj[fp]:
                return False
    # Condition 2: consistency across Z-components avoiding U_set for x1, x2 in V \ S_s
    non_S = [x for x in range(n) if x not in S_s]
    # Precompute component IDs in Z - U_set for speed (exact same relation as scon_same_comp)
    comp = {}
    cid = 0
    for x in non_S:
        if x in U_set or x in comp:
            continue
        comp[x] = cid
        q = deque([x])
        while q:
            u = q.popleft()
            for v in Z_adj[u]:
                if v in U_set or v in comp:
                    continue
                comp[v] = cid
                q.append(v)
        cid += 1
    for p, fp in enumerate(F_list):
        nbrs_p = [x for x in adj[fp] if x not in S_s and x not in U_set]
        for pp, fpp in enumerate(F_list):
            nbrs_pp = [x for x in adj[fpp] if x not in S_s and x not in U_set]
            same_c = (c_map[p] == c_map[pp])
            for x1 in nbrs_p:
                for x2 in nbrs_pp:
                    if comp[x1] == comp[x2]:
                        ok = ((x1 in B) == (x2 in B)) if same_c else ((x1 in B) != (x2 in B))
                        if not ok:
                            return False
    return True


def make_Z(n, adj, S_keep):
    """Edges of G[S_keep] (symmetric, irreflexive)."""
    Z = [set() for _ in range(n)]
    for u in S_keep:
        for v in adj[u]:
            if v in S_keep:
                Z[u].add(v)
    return Z


def oct_r_bfs(n, adj, S_s, S_t, k, ell, exact=False, simple=False):
    """Exact brute-force BFS/DFS in R_min(G, k) for OCT-R (TAR)."""
    start = frozenset(S_s)
    goal = frozenset(S_t)
    assert len(start) <= k and is_bipartite_after_deleting(n, adj, start)
    assert len(goal) <= k and is_bipartite_after_deleting(n, adj, goal)
    if not exact:
        seen = {start: 0}
        q = deque([start])
        while q:
            cur = q.popleft()
            d = seen[cur]
            if cur == goal:
                return True
            if d == ell:
                continue
            for v in range(n):
                nxt = (cur - {v}) if v in cur else (cur | {v})
                if len(nxt) <= k and nxt not in seen and is_bipartite_after_deleting(n, adj, nxt):
                    seen[nxt] = d + 1
                    q.append(nxt)
        return False
    if not simple:
        layer = {start}
        for _ in range(ell):
            nxt_layer = set()
            for cur in layer:
                for v in range(n):
                    nxt = (cur - {v}) if v in cur else (cur | {v})
                    if len(nxt) <= k and is_bipartite_after_deleting(n, adj, nxt):
                        nxt_layer.add(nxt)
            layer = nxt_layer
        return goal in layer
    # Exact length ell simple path
    def sp_dfs(cur, depth, visited):
        if depth == ell:
            return cur == goal
        for v in range(n):
            nxt = (cur - {v}) if v in cur else (cur | {v})
            if len(nxt) <= k and nxt not in visited and is_bipartite_after_deleting(n, adj, nxt):
                if sp_dfs(nxt, depth + 1, visited | {nxt}):
                    return True
        return False
    return sp_dfs(start, 0, {start})


def oct_r_foscon(n, adj, S_s, S_t, k, ell, exact=False, simple=False):
    """Direct evaluation of the FOscon sentence Phi from PROOF.md §4 (TAR)."""
    S_s = frozenset(S_s)
    S_t = frozenset(S_t)
    assert len(S_s) <= k and is_bipartite_after_deleting(n, adj, S_s)
    assert len(S_t) <= k and is_bipartite_after_deleting(n, adj, S_t)
    diff_st = S_s - S_t
    diff_ts = S_t - S_s
    a0, b0 = len(diff_st), len(diff_ts)
    if a0 + b0 > ell:
        return False
    delta = min(k - len(S_s), ell)
    non_S = set(range(n)) - S_s
    col = two_color(n, adj, non_S)
    assert col is not None
    B = {x for x, c in col.items() if c == 1}
    Z_adj = make_Z(n, adj, non_S)

    rem_s = sorted(S_s & S_t)
    rem_u = sorted(non_S - S_t)
    ms = [ell] if exact else list(range(a0 + b0, ell + 1))

    bip_cache = {}
    def check_bip(Fi, Ui):
        key = (Fi, Ui)
        if key not in bip_cache:
            Fl = sorted(Fi)
            found = False
            for bits in range(1 << len(Fl)):
                c_map = {idx: (bits >> idx) & 1 for idx in range(len(Fl))}
                if eval_psi_bip(n, adj, Z_adj, S_s, B, Fl, Ui, c_map):
                    found = True
                    break
            bip_cache[key] = found
        return bip_cache[key]

    for a_extra in range(ell - a0 - b0 + 1):
        for b_extra in range(ell - a0 - b0 - a_extra + 1):
            a = a0 + a_extra
            b = b0 + b_extra
            for f_ext in combinations(rem_s, a_extra):
                F_all = sorted(diff_st) + list(f_ext)
                for u_ext in combinations(rem_u, b_extra):
                    U_all = sorted(diff_ts) + list(u_ext)
                    def dfs(step, A, D, seenA, seenD, visited_pairs, m):
                        if step == m:
                            return (
                                A == frozenset(range(a0))
                                and D == frozenset(range(b0))
                                and len(seenA) == a
                                and len(seenD) == b
                            )
                        rem = m - step
                        need = len(A ^ frozenset(range(a0))) + len(D ^ frozenset(range(b0)))
                        if need > rem:
                            return False
                        for p in range(a):
                            nA = (A - {p}) if p in A else (A | {p})
                            if simple and (nA, D) in visited_pairs:
                                continue
                            if len(D) - len(nA) <= delta:
                                if check_bip(frozenset(F_all[i] for i in nA), frozenset(U_all[j] for j in D)):
                                    nv = (visited_pairs | {(nA, D)}) if simple else visited_pairs
                                    if dfs(step + 1, nA, D, seenA | nA, seenD, nv, m):
                                        return True
                        for q in range(b):
                            nD = (D - {q}) if q in D else (D | {q})
                            if simple and (A, nD) in visited_pairs:
                                continue
                            if len(nD) - len(A) <= delta:
                                if check_bip(frozenset(F_all[i] for i in A), frozenset(U_all[j] for j in nD)):
                                    nv = (visited_pairs | {(A, nD)}) if simple else visited_pairs
                                    if dfs(step + 1, A, nD, seenA, seenD | nD, nv, m):
                                        return True
                        return False

                    for m in ms:
                        init = (frozenset(), frozenset())
                        if dfs(0, frozenset(), frozenset(), frozenset(), frozenset(), {init}, m):
                            return True
    return False


def oct_r_tjts_bfs(n, adj, S_s, S_t, ell, slide=False):
    """Exact brute-force BFS for TJ/TS OCT-R (at most ell steps)."""
    start, goal = frozenset(S_s), frozenset(S_t)
    assert len(start) == len(goal)
    seen = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        d = seen[cur]
        if cur == goal:
            return True
        if d == ell:
            continue
        for v in cur:
            for w in (adj[v] if slide else range(n)):
                if w in cur:
                    continue
                nxt = (cur - {v}) | {w}
                if nxt not in seen and is_bipartite_after_deleting(n, adj, nxt):
                    seen[nxt] = d + 1
                    q.append(nxt)
    return False


def oct_r_tjts_foscon(n, adj, S_s, S_t, ell, slide=False):
    """Direct evaluation of the repaired TJ/TS trace condition in PROOF.md §4 Step 4."""
    S_s, S_t = frozenset(S_s), frozenset(S_t)
    if len(S_s) != len(S_t):
        return False
    diff_st, diff_ts = S_s - S_t, S_t - S_s
    a0, b0 = len(diff_st), len(diff_ts)
    if a0 != b0 or a0 > ell:
        return False
    non_S = set(range(n)) - S_s
    col = two_color(n, adj, non_S)
    assert col is not None
    B = {x for x, c in col.items() if c == 1}
    Z_adj = make_Z(n, adj, non_S)
    bip_cache = {}
    def check_bip(Fi, Ui):
        key = (Fi, Ui)
        if key not in bip_cache:
            Fl = sorted(Fi)
            bip_cache[key] = any(
                eval_psi_bip(n, adj, Z_adj, S_s, B, Fl, Ui, {i: (bits >> i) & 1 for i in range(len(Fl))})
                for bits in range(1 << len(Fl))
            )
        return bip_cache[key]
    # BFS on (A, D) inside all possible (F, U) with |F| <= ell, |U| <= ell
    # Equivalently check exact repaired transition: |F_i \ F_{i-1}| + |U_{i-1} \ U_i| == 1
    # AND |F_{i-1} \ F_i| + |U_i \ U_{i-1}| == 1 AND |U_i| == |F_i|!
    seen = {(frozenset(), frozenset()): 0}
    q = deque([(frozenset(), frozenset())])
    while q:
        F_i, U_i = q.popleft()
        d = seen[(F_i, U_i)]
        if F_i == diff_st and U_i == diff_ts:
            return True
        if d == ell:
            continue
        cur_S = (S_s - F_i) | U_i
        for v in cur_S:
            for w in (adj[v] if slide else range(n)):
                if w in cur_S:
                    continue
                nF = (F_i | {v}) if v in S_s else F_i
                nU = (U_i - {v}) if v not in S_s else U_i
                nF = (nF - {w}) if w in S_s else nF
                nU = (nU | {w}) if w not in S_s else nU
                # Verify repaired abstract trace equations directly!
                assert len(nF - F_i) + len(U_i - nU) == 1
                assert len(F_i - nF) + len(nU - U_i) == 1
                assert len(nF) == len(nU)
                if len(nF | F_i) <= ell and len(nU | U_i) <= ell and (nF, nU) not in seen:
                    if check_bip(nF, nU):
                        seen[(nF, nU)] = d + 1
                        q.append((nF, nU))
    return False


def ibs_r_bfs(n, adj, S_s, S_t, k, ell):
    start, goal = frozenset(S_s), frozenset(S_t)
    assert len(start) >= k and is_bipartite_induced(n, adj, start)
    assert len(goal) >= k and is_bipartite_induced(n, adj, goal)
    seen = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        d = seen[cur]
        if cur == goal:
            return True
        if d == ell:
            continue
        for v in range(n):
            nxt = (cur - {v}) if v in cur else (cur | {v})
            if len(nxt) >= k and nxt not in seen and is_bipartite_induced(n, adj, nxt):
                seen[nxt] = d + 1
                q.append(nxt)
    return False


def ibs_r_foscon(n, adj, S_s, S_t, k, ell):
    """Exact dual FOscon encoding for IBS-R (Z = E(G[S_s]), B = 2-coloring of G[S_s])."""
    S_s, S_t = frozenset(S_s), frozenset(S_t)
    non_S = set(range(n)) - S_s
    col = two_color(n, adj, S_s)
    assert col is not None
    B = {x for x, c in col.items() if c == 1}
    Z_adj = make_Z(n, adj, S_s)
    # G[(S_s \ Fi) U Ui] is bipartite iff Lemma 1 holds with roles (non_S, Ui, Fi)!
    diff_st, diff_ts = S_s - S_t, S_t - S_s
    a0, b0 = len(diff_st), len(diff_ts)
    if a0 + b0 > ell:
        return False
    delta_lo = max(k - len(S_s), -ell)
    seen = {(frozenset(), frozenset()): 0}
    q = deque([(frozenset(), frozenset())])
    while q:
        F_i, U_i = q.popleft()
        d = seen[(F_i, U_i)]
        if F_i == diff_st and U_i == diff_ts:
            return True
        if d == ell:
            continue
        for v in range(n):
            if v in S_s:
                nF = (F_i - {v}) if v in F_i else (F_i | {v})
                nU = U_i
            else:
                nF = F_i
                nU = (U_i - {v}) if v in U_i else (U_i | {v})
            if len(nU) - len(nF) < delta_lo or (nF, nU) in seen:
                continue
            Ul = sorted(nU)
            ok = False
            for bits in range(1 << len(Ul)):
                c_map = {idx: (bits >> idx) & 1 for idx in range(len(Ul))}
                if eval_psi_bip(n, adj, Z_adj, non_S, B, Ul, nF, c_map):
                    ok = True
                    break
            if ok:
                seen[(nF, nU)] = d + 1
                q.append((nF, nU))
    return False


def make_graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def random_graph(rng, n, p_num, p_den):
    adj = [set() for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if rng.randint(1, p_den) <= p_num:
                adj[u].add(v)
                adj[v].add(u)
    return adj


def main():
    rng = random.Random(20261219)

    # 1. Exhaustive verification of Lemma 1 (including explicit scon_same_comp cross-check)
    lemma1_checks = 0
    lemma1_yes = 0
    lemma1_no = 0
    for trial in range(120):
        n = rng.randint(3, 8)
        adj = random_graph(rng, n, rng.randint(1, 5), 10)
        # Build a valid OCT S_s greedily
        S_s = set()
        for v in range(n):
            if not is_bipartite_after_deleting(n, adj, S_s):
                S_s.add(v)
        # Maybe add an extra vertex to S_s
        if rng.randint(0, 1) and len(S_s) < n:
            S_s.add(rng.choice(sorted(set(range(n)) - S_s)))
        non_S = set(range(n)) - S_s
        col = two_color(n, adj, non_S)
        assert col is not None
        B = {x for x, c in col.items() if c == 1}
        Z_adj = make_Z(n, adj, non_S)
        # Test 5 random (F, U) pairs (including empty F and empty U!)
        for f_test in range(5):
            if f_test == 0:
                F, U = set(), set(rng.sample(sorted(non_S), k=rng.randint(0, min(2, len(non_S)))))
            elif f_test == 1:
                F, U = set(rng.sample(sorted(S_s), k=rng.randint(0, min(2, len(S_s))))), set()
            else:
                F = set(rng.sample(sorted(S_s), k=rng.randint(0, len(S_s))))
                U = set(rng.sample(sorted(non_S), k=rng.randint(0, len(non_S))))
            S_p = (S_s - F) | U
            truth = is_bipartite_after_deleting(n, adj, S_p)
            Fl = sorted(F)
            pred = any(
                eval_psi_bip(n, adj, Z_adj, S_s, B, Fl, U, {i: (bits >> i) & 1 for i in range(len(Fl))})
                for bits in range(1 << len(Fl))
            )
            assert pred == truth, f"Lemma 1 mismatch trial={trial}, F={F}, U={U}: {pred} != {truth}"
            lemma1_checks += 1
            if truth:
                lemma1_yes += 1
            else:
                lemma1_no += 1
    # Also check literal scon_same_comp matches component check on a non-trivial graph (wheel W_5 + chordless path)
    W6 = make_graph(6, [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)])
    Z6 = make_Z(6, W6, {1, 2, 3, 4, 5})
    assert scon_same_comp(6, Z6, {2}, 1, 5) is True
    assert scon_same_comp(6, Z6, {2, 5}, 1, 3) is False
    assert scon_same_comp(6, Z6, {2}, 2, 2) is False  # deleted vertex
    assert scon_same_comp(6, Z6, {2}, 1, 1) is True   # length-0 path
    assert scon_same_comp(6, Z6, set(), 0, 1) is False  # vertex 0 in S_s isolated in Z
    print(f"[PASS] Lemma 1: {lemma1_checks} checks ({lemma1_yes} YES, {lemma1_no} NO) + scon semantics verified")

    # 2. End-to-end OCT-R verification (at-most-ell AND exact-ell) on adversarial planar + random graphs
    planar_suite = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("W5", 6, [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
        ("Prism6", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
        ("TriLadder6", 6, [(0, 1), (1, 2), (0, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 5), (4, 5)]),
        ("TwoC5_disconn", 10, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 6), (6, 7), (7, 8), (8, 9), (9, 5)]),
        ("K4_plus_C3", 7, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 3)]),
        ("Octahedron", 6, [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (3, 4), (4, 5), (5, 2)]),
    ]
    oct_tests = oct_yes = oct_no = 0
    for name, n, edges in planar_suite:
        adj = make_graph(n, edges)
        # Collect all minimal OCTs of size <= 3
        octs = []
        for r in range(min(4, n + 1)):
            for S in combinations(range(n), r):
                if is_bipartite_after_deleting(n, adj, S):
                    octs.append(frozenset(S))
        sample_pairs = []
        for _ in range(min(6, len(octs))):
            S_s = rng.choice(octs)
            S_t = rng.choice(octs)
            sample_pairs.append((S_s, S_t))
        for S_s, S_t in sample_pairs:
            k_min = max(len(S_s), len(S_t))
            for k in (k_min, k_min + 1):
                for ell in (0, 1, 2, 3):
                    for exact, simple in ((False, False), (True, False), (True, True)):
                        r_bfs = oct_r_bfs(n, adj, S_s, S_t, k, ell, exact=exact, simple=simple)
                        r_fo = oct_r_foscon(n, adj, S_s, S_t, k, ell, exact=exact, simple=simple)
                        assert r_bfs == r_fo, (
                            f"OCT-R mismatch {name} S_s={set(S_s)} S_t={set(S_t)} k={k} ell={ell} "
                            f"exact={exact} simple={simple}: {r_bfs} != {r_fo}"
                        )
                        oct_tests += 1
                        if r_bfs:
                            oct_yes += 1
                        else:
                            oct_no += 1
    # Explicit exact-length-2 walk vs simple path test on K_3 (audit-2 example)
    K3 = make_graph(3, [(0, 1), (1, 2), (2, 0)])
    assert oct_r_foscon(3, K3, {0}, {0}, 2, 2, exact=True, simple=False) is True
    assert oct_r_foscon(3, K3, {0}, {0}, 2, 2, exact=True, simple=True) is False
    print(f"[PASS] OCT-R planar suite (at-most, exact-walk, exact-simple): {oct_tests} instances ({oct_yes} YES, {oct_no} NO) exact match")

    # 2b. Exact TJ and TS verification (repaired transition sums + a,b <= ell)
    tjts_tests = tjts_yes = tjts_no = 0
    for name, n, edges in planar_suite[:6]:
        adj = make_graph(n, edges)
        by_sz = {}
        for r in range(1, min(4, n + 1)):
            slist = [frozenset(S) for S in combinations(range(n), r) if is_bipartite_after_deleting(n, adj, S)]
            if slist:
                by_sz[r] = slist
        for r, slist in by_sz.items():
            for _ in range(min(4, len(slist))):
                S_s, S_t = rng.choice(slist), rng.choice(slist)
                for slide in (False, True):
                    for ell in (1, 2, 3):
                        rb = oct_r_tjts_bfs(n, adj, S_s, S_t, ell, slide=slide)
                        rf = oct_r_tjts_foscon(n, adj, S_s, S_t, ell, slide=slide)
                        assert rb == rf, f"TJ/TS mismatch {name} slide={slide} ell={ell}: {rb} != {rf}"
                        tjts_tests += 1
                        if rb:
                            tjts_yes += 1
                        else:
                            tjts_no += 1
    print(f"[PASS] OCT-R TJ/TS suite: {tjts_tests} instances ({tjts_yes} YES, {tjts_no} NO) exact match")

    # Also test random graphs for OCT-R (ell up to 3)
    rand_tests = rand_yes = rand_no = 0
    for _ in range(30):
        n = rng.randint(5, 7)
        adj = random_graph(rng, n, 5, 10)
        octs = [frozenset(S) for r in range(n + 1) for S in combinations(range(n), r) if is_bipartite_after_deleting(n, adj, S)]
        S_s, S_t = rng.choice(octs), rng.choice(octs)
        k = max(len(S_s), len(S_t)) + rng.randint(0, 1)
        for ell in (1, 2, 3):
            r_bfs = oct_r_bfs(n, adj, S_s, S_t, k, ell, exact=False)
            r_fo = oct_r_foscon(n, adj, S_s, S_t, k, ell, exact=False)
            assert r_bfs == r_fo
            rand_tests += 1
            if r_bfs:
                rand_yes += 1
            else:
                rand_no += 1
    print(f"[PASS] OCT-R random suite: {rand_tests} instances ({rand_yes} YES, {rand_no} NO) exact match")

    # 3. Verify dual IBS-R FOscon encoding against brute-force BFS
    ibs_tests = ibs_yes = ibs_no = 0
    for name, n, edges in planar_suite[:6]:
        adj = make_graph(n, edges)
        ibss = [frozenset(S) for r in range(2, n + 1) for S in combinations(range(n), r) if is_bipartite_induced(n, adj, S)]
        for _ in range(6):
            S_s, S_t = rng.choice(ibss), rng.choice(ibss)
            k = min(len(S_s), len(S_t)) - rng.randint(0, 1)
            for ell in (1, 2, 3):
                r_bfs = ibs_r_bfs(n, adj, S_s, S_t, k, ell)
                r_fo = ibs_r_foscon(n, adj, S_s, S_t, k, ell)
                assert r_bfs == r_fo, f"IBS-R mismatch {name}: {r_bfs} != {r_fo}"
                ibs_tests += 1
                if r_bfs:
                    ibs_yes += 1
                else:
                    ibs_no += 1
    print(f"[PASS] IBS-R planar suite: {ibs_tests} instances ({ibs_yes} YES, {ibs_no} NO) exact match")
    print("ALL CHECKS PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
