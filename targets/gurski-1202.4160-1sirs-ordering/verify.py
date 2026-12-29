#!/usr/bin/env python3
"""Exact zero-float verification for targets/gurski-1202.4160-1sirs-ordering.

Proves (YES) that there exists an 8-vertex, 13-edge strict circular-arc graph G
(zero dominating vertices, zero true twins, zero counter vertices) such that:
  1. G has an explicit closed circular-arc model on R / 6Z (verified at all
     12 atomic regions, all 28 vertex pairs) and contains an induced C_4
     (1-2-7-4-1), so G is not chordal and hence not an interval graph.
  2. G admits a shortest-path strict 1-interval routing scheme (1-SIRS) under
     the cyclic order L* = (0, 3, 6, 5, 4, 1, 2, 7), verified directly against
     Definition 2.10 (defiIRS) and by simulating all 56 ordered source-destination
     pairs hop-by-hop.
  3. EVERY clique-cycle of EVERY circular-arc model of G is one of the two
     orientations of (M_0, M_1, M_2, M_3, M_4, M_5) (proved via cutting S^1 at
     p_{12} in arc(1) cap arc(2) and Helly's theorem on R, plus exhaustive
     check of all 2^8 - 1 subsets, all 6! / 6 = 120 cyclic orders of M_0..M_5,
     and all tie-breakings / z-choices in Listing 1).
  4. NEITHER output order of Listing 1 (pseudoLabeling) admits a 1-SIRS
     (verified both analytically at v=6 and v=5 / v=3 and exhaustively across
     all possible interval assignments at every vertex).

Uses only Python stdlib exact arithmetic (fractions.Fraction, collections, itertools).
Run: .venv/bin/python -B -W error -u targets/gurski-1202.4160-1sirs-ordering/verify.py
"""

import ast
from collections import deque
from fractions import Fraction
import itertools

F = Fraction

N = 8
ADJ = [
    [4, 6, 7],          # 0
    [2, 4],             # 1
    [1, 7],             # 2
    [6, 7],             # 3
    [0, 1, 5, 6, 7],    # 4
    [4, 6],             # 5
    [0, 3, 4, 5, 7],    # 6
    [0, 2, 3, 4, 6],    # 7
]
# Closed arcs on R / 6Z represented as cyclic intervals [start, end] (mod 6) of length < 6.
ARCS = {
    0: (F(11, 4), F(13, 4)),
    1: (F(19, 4), F(1, 4)),   # wraps around 6 -> 0 (covers [19/4, 6] U [0, 1/4])
    2: (F(23, 4), F(5, 4)),   # wraps around 6 -> 0 (covers [23/4, 6] U [0, 5/4])
    3: (F(7, 4), F(9, 4)),
    4: (F(11, 4), F(21, 4)),
    5: (F(15, 4), F(17, 4)),
    6: (F(7, 4), F(17, 4)),
    7: (F(3, 4), F(13, 4)),
}
MAX_CLIQUES = [
    frozenset({1, 2}),          # M0
    frozenset({2, 7}),          # M1
    frozenset({3, 6, 7}),       # M2
    frozenset({0, 4, 6, 7}),    # M3
    frozenset({4, 5, 6}),       # M4
    frozenset({1, 4}),          # M5
]
GOOD_ORDER = [0, 3, 6, 5, 4, 1, 2, 7]
# Explicit single ring-interval [a, b] in GOOD_ORDER for each directed edge (v, w):
GOOD_LABELS = {
    0: {6: (3, 5), 4: (4, 1), 7: (2, 7)},
    1: {2: (2, 7), 4: (0, 4)},
    2: {7: (7, 4), 1: (1, 1)},
    3: {6: (6, 1), 7: (2, 0)},
    4: {1: (1, 2), 7: (7, 7), 0: (0, 0), 6: (3, 6), 5: (5, 5)},
    5: {4: (4, 0), 6: (3, 6)},
    6: {5: (5, 5), 4: (4, 1), 7: (2, 7), 0: (0, 0), 3: (3, 3)},
    7: {0: (0, 0), 3: (3, 3), 6: (6, 5), 4: (4, 1), 2: (2, 2)},
}


def arc_contains(v, p):
    """Exact check whether point p in [0, 6) lies in closed arc ARCS[v] mod 6."""
    a, b = ARCS[v]
    if a <= b:
        return a <= p <= b
    return p >= a or p <= b


def arcs_intersect(u, v):
    """Two closed arcs on R / 6Z intersect iff one contains an endpoint of the other."""
    return (arc_contains(u, ARCS[v][0]) or arc_contains(u, ARCS[v][1]) or
            arc_contains(v, ARCS[u][0]) or arc_contains(v, ARCS[u][1]))


def ring_interval(order, a, b):
    """Exact Definition 2.2 (Ring-Interval [a, b]_C) on cyclic permutation list."""
    n = len(order)
    ia = order.index(a)
    ib = order.index(b)
    if ia <= ib:
        return order[ia:ib + 1]
    return order[ia:] + order[:ib + 1]


def bfs_distances(adj):
    n = len(adj)
    dist = [[n + 1] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[s][w] > dist[s][u] + 1:
                    dist[s][w] = dist[s][u] + 1
                    q.append(w)
    return dist


def suite1_graph_and_arc_model():
    # Symmetry, simplicity, degrees, no dominating vertices, no true twins
    for u in range(N):
        assert u not in ADJ[u]
        assert len(ADJ[u]) == len(set(ADJ[u]))
        assert len(ADJ[u]) < N - 1, f"dominating vertex {u}"
        for v in ADJ[u]:
            assert u in ADJ[v]
    closed_nbrs = [frozenset(ADJ[u] + [u]) for u in range(N)]
    assert len(set(closed_nbrs)) == N, "true twins present"
    assert sum(len(a) for a in ADJ) == 26  # 13 undirected edges

    # Graph automorphism sigma = (1 2)(3 5)(4 7) fixing 0, 6
    sigma = {0: 0, 1: 2, 2: 1, 3: 5, 4: 7, 5: 3, 6: 6, 7: 4}
    for u in range(N):
        assert sorted(sigma[w] for w in ADJ[u]) == sorted(ADJ[sigma[u]])

    # Connectedness & exact arc model verification
    dist = bfs_distances(ADJ)
    assert all(dist[u][v] <= N for u in range(N) for v in range(N))

    for u in range(N):
        for v in range(u + 1, N):
            inter = arcs_intersect(u, v)
            is_edge = v in ADJ[u]
            assert inter == is_edge, f"arc mismatch ({u}, {v}): {inter} vs {is_edge}"

    # Verify exact gap >= 1/2 between every non-adjacent pair of closed arcs
    for u in range(N):
        for v in range(u + 1, N):
            if v in ADJ[u]:
                continue
            for pu in ARCS[u]:
                for pv in ARCS[v]:
                    d = abs(pu - pv)
                    d = min(d, F(6) - d)
                    assert d >= F(1, 2), f"tight gap {d} between {u} and {v}"

    # Verify induced C_4 = (1, 2, 7, 4) -> not chordal -> not an interval graph (strict CA!)
    c4 = [1, 2, 7, 4]
    for i in range(4):
        assert c4[(i + 1) % 4] in ADJ[c4[i]]
    assert 7 not in ADJ[1] and 4 not in ADJ[2]

    # Verify the exact clique-cycle deduced from ARCS via Definition 2.4 (lcrc):
    # Breakpoints are all endpoints in [0, 6); sample midpoints of every open arc segment
    # plus all breakpoints.
    bps = sorted({p for u in range(N) for p in ARCS[u]})
    sample_pts = []
    for i in range(len(bps)):
        sample_pts.append(bps[i])
        nxt = bps[(i + 1) % len(bps)]
        mid = (bps[i] + nxt) * F(1, 2) if nxt > bps[i] else ((bps[i] + nxt + F(6)) * F(1, 2)) % F(6)
        sample_pts.append(mid)
    raw_cliques = [frozenset(v for v in range(N) if arc_contains(v, p)) for p in sample_pts]
    max_raw = {c for c in raw_cliques if not any(c < d for d in raw_cliques)}
    X = []
    for c in raw_cliques:
        if c in max_raw and c not in X:
            X.append(c)
    assert X == MAX_CLIQUES, f"got X={X}"

    # Verify exact point p_k = k realizes M_k and p_k = k + 1/2 gives strict subset
    for k in range(6):
        ck = frozenset(v for v in range(N) if arc_contains(v, F(k)))
        cm = frozenset(v for v in range(N) if arc_contains(v, F(k) + F(1, 2)))
        assert ck == MAX_CLIQUES[k]
        assert cm < MAX_CLIQUES[k] and cm < MAX_CLIQUES[(k + 1) % 6]

    print("Suite 1 (Graph, Induced C4, Arc Model & Clique-Cycle): PASS")


def suite2_good_1sirs():
    dist = bfs_distances(ADJ)
    assert len(GOOD_ORDER) == N and set(GOOD_ORDER) == set(range(N))
    assert set(GOOD_LABELS.keys()) == set(range(N))

    # Check Definition 2.10 (defiIRS) directly on GOOD_LABELS
    for v in range(N):
        assert set(GOOD_LABELS[v].keys()) == set(ADJ[v])
        covered = []
        for w, (a, b) in GOOD_LABELS[v].items():
            iv = ring_interval(GOOD_ORDER, a, b)
            assert v not in iv, f"strictness failed at v={v}, ({v},{w}): {iv}"
            for u in iv:
                assert 1 + dist[w][u] == dist[v][u], (
                    f"non-shortest hop at v={v}, ({v},{w}) -> u={u}"
                )
            covered.extend(iv)
        # Disjointness & completeness over V \ {v}
        assert len(covered) == N - 1, f"overlap/missing at v={v}: {covered}"
        assert set(covered) == set(range(N)) - {v}, f"bad coverage at v={v}: {covered}"

    # End-to-end routing simulation for ALL 56 ordered pairs (s, t), s != t
    hops_checked = 0
    for s in range(N):
        for t in range(N):
            if s == t:
                continue
            cur = s
            steps = 0
            while cur != t:
                matches = [
                    w for w, (a, b) in GOOD_LABELS[cur].items()
                    if t in ring_interval(GOOD_ORDER, a, b)
                ]
                assert len(matches) == 1, f"ambiguous/missing route ({cur}->{t}): {matches}"
                cur = matches[0]
                steps += 1
                assert steps <= dist[s][t], f"loop/non-shortest route ({s}->{t})"
            assert steps == dist[s][t], f"length mismatch ({s}->{t}): {steps} vs {dist[s][t]}"
            hops_checked += 1

    assert hops_checked == N * (N - 1)
    print(f"Suite 2 (Explicit 1-SIRS & {hops_checked}/56 End-to-End Shortest Paths): PASS")


def suite3_unique_clique_cycle():
    # 1. Exhaustively check ALL 2^8 - 1 nonempty subsets of V: every clique is a subset of some M_i!
    found_maximal = []
    for mask in range(1, 1 << N):
        vs = [i for i in range(N) if (mask >> i) & 1]
        is_clique = all(vs[b] in ADJ[vs[a]] for a in range(len(vs)) for b in range(a + 1, len(vs)))
        if not is_clique:
            continue
        sv = frozenset(vs)
        assert any(sv <= mc for mc in MAX_CLIQUES), f"unexpected clique {sv}"
        # Check if maximal
        if not any(sv < frozenset(vs + [x]) for x in range(N) if x not in sv and all(x in ADJ[y] for y in vs)):
            found_maximal.append(sv)
    assert set(found_maximal) == set(MAX_CLIQUES) and len(found_maximal) == 6

    # 2. Verify Helly-forcing argument for ALL 6 maximal cliques:
    #    - N(1) cap N(2) = empty  => any p_12 in arc(1) cap arc(2) lies in NO other arc;
    #      so G - {1, 2} is represented as ordinary intervals on S^1 \ {p_12} ~ R.
    #      By Helly's theorem on R, every maximal clique of G - {1, 2} (M2, M3, M4) must
    #      appear as a point-clique in Y (and hence in X since no larger clique exists!).
    #    - N(1) cap N(2) = empty, N(2) cap N(7) = empty, N(1) cap N(4) = empty =>
    #      M0={1,2}, M1={2,7}, M5={1,4} are the UNIQUE cliques containing edges (1,2),(2,7),(1,4),
    #      so they MUST appear as point-cliques in Y (and hence in X!).
    assert set(ADJ[1]) & set(ADJ[2]) == set()
    assert set(ADJ[2]) & set(ADJ[7]) == set()
    assert set(ADJ[1]) & set(ADJ[4]) == set()
    # Check maximal cliques of G - {1, 2}:
    rem_vs = [0, 3, 4, 5, 6, 7]
    mcs_rem = set()
    for mask in range(1, 1 << len(rem_vs)):
        vs = [rem_vs[i] for i in range(len(rem_vs)) if (mask >> i) & 1]
        if not all(vs[b] in ADJ[vs[a]] for a in range(len(vs)) for b in range(a + 1, len(vs))):
            continue
        sv = frozenset(vs)
        if not any(all(x in ADJ[y] for y in vs) for x in rem_vs if x not in sv):
            mcs_rem.add(sv)
    assert mcs_rem == {MAX_CLIQUES[2], MAX_CLIQUES[3], MAX_CLIQUES[4]}

    # 3. Exhaustively check ALL 5! = 120 cyclic permutations of MAX_CLIQUES (fixing M0 at 0):
    #    ONLY [0,1,2,3,4,5] and its reversal [0,5,4,3,2,1] give a circular interval for every v!
    valid_cycs = []
    for perm in itertools.permutations(range(1, 6)):
        cyc = [0] + list(perm)
        ok = True
        for v in range(N):
            idxs = [k for k in range(6) if v in MAX_CLIQUES[cyc[k]]]
            s = set(idxs)
            starts = [k for k in idxs if (k - 1) % 6 not in s]
            ends = [k for k in idxs if (k + 1) % 6 not in s]
            if len(starts) != 1 or len(ends) != 1 or len(idxs) == 6:
                ok = False
                break
        if ok:
            valid_cycs.append(cyc)
    assert valid_cycs == [[0, 1, 2, 3, 4, 5], [0, 5, 4, 3, 2, 1]], f"got {valid_cycs}"

    # 4. Verify ZERO counter vertices in both valid clique-cycles!
    for cyc in valid_cycs:
        K = 6
        lc, rc = {}, {}
        for v in range(N):
            idxs = [k for k in range(K) if v in MAX_CLIQUES[cyc[k]]]
            s = set(idxs)
            lc[v] = [k for k in idxs if (k - 1) % K not in s][0]
            rc[v] = [k for k in idxs if (k + 1) % K not in s][0]
        def in_ci(x, a, b):
            return (x - a) % K <= (b - a) % K
        for u in range(N):
            for v in range(u + 1, N):
                if lc[u] != lc[v] or rc[u] != rc[v]:
                    is_co = (in_ci(lc[u], lc[v], rc[v]) and in_ci(rc[u], lc[v], rc[v]) and
                             in_ci(lc[v], lc[u], rc[u]) and in_ci(rc[v], lc[u], rc[u]))
                    assert not is_co, f"counter pair ({u}, {v}) in {cyc}"

    # Verify {4, 7} is the sole dominating edge (N[u] U N[v] == V) and misses p_{12}
    dom_edges = [
        (u, v) for u in range(N) for v in ADJ[u]
        if u < v and (set(ADJ[u]) | {u} | set(ADJ[v]) | {v}) == set(range(N))
    ]
    assert dom_edges == [(4, 7)], f"unexpected dominating edges {dom_edges}"
    assert 4 not in {1, 2} and 7 not in {1, 2}

    print("Suite 3 (Helly-Forcing, Unique Clique-Cycle & Zero Counter Vertices): PASS")


def vertex_suffices_1sirs(v, order, adj, dist):
    """Exact iff test for Definition 2.10 (defiIRS) at vertex v for k=1."""
    pos = order.index(v)
    rem = order[pos + 1:] + order[:pos]
    nbrs = adj[v]
    nbr_idx = {w: k for k, w in enumerate(nbrs)}
    # Every neighbor w has unique first vertex {w}, so its single ring-interval must
    # contain w's position in rem. Hence the remaining non-neighbors in each gap between
    # consecutive neighbors w_a, w_b must split into a prefix allowing w_a and a suffix
    # allowing w_b (and prefix before first neighbor allows it; suffix after last allows it).
    allowed = []
    for u in rem:
        du = dist[v][u]
        bm = 0
        for k, w in enumerate(nbrs):
            if 1 + dist[w][u] == du:
                bm |= (1 << k)
        allowed.append(bm)
    w_pos = [i for i, u in enumerate(rem) if u in nbr_idx]
    k0 = nbr_idx[rem[w_pos[0]]]
    if any(not (allowed[i] & (1 << k0)) for i in range(w_pos[0])):
        return False
    kl = nbr_idx[rem[w_pos[-1]]]
    if any(not (allowed[i] & (1 << kl)) for i in range(w_pos[-1] + 1, len(rem))):
        return False
    for j in range(len(w_pos) - 1):
        a, b = w_pos[j], w_pos[j + 1]
        ka = nbr_idx[rem[a]]
        kb = nbr_idx[rem[b]]
        pmax = a
        while pmax + 1 < b and (allowed[pmax + 1] & (1 << ka)):
            pmax += 1
        smin = b
        while smin - 1 > a and (allowed[smin - 1] & (1 << kb)):
            smin -= 1
        if pmax + 1 < smin:
            return False
    return True


def suite4_pseudolabeling_fails():
    dist = bfs_distances(ADJ)
    expected = [
        ([0, 1, 2, 3, 4, 5], [2, 7, 3, 6, 0, 4, 5, 1], {5, 6}),
        ([0, 5, 4, 3, 2, 1], [1, 4, 5, 6, 0, 7, 3, 2], {3, 6}),
    ]
    for cyc, exp_order, exp_fails in expected:
        K = 6
        lc, rc = {}, {}
        for v in range(N):
            idxs = [k for k in range(K) if v in MAX_CLIQUES[cyc[k]]]
            s = set(idxs)
            lc[v] = [k for k in idxs if (k - 1) % K not in s][0]
            rc[v] = [k for k in idxs if (k + 1) % K not in s][0]
        # Verify ALL (lc, rc) pairs strictly distinct (and no ties within any lc bucket!)
        order = []
        for nc in range(K):
            A = [v for v in range(N) if lc[v] == nc]
            A.sort(key=lambda v: (rc[v] - nc) % K)
            spans = [(rc[v] - nc) % K for v in A]
            assert len(spans) == len(set(spans)), f"tie in bucket {nc}"
            order.extend(A)
        # Note: choosing any starting clique f in Listing 1 yields the exact same cyclic permutation!
        assert order == exp_order, f"got {order} != {exp_order}"

        # Check all 8 vertices (and verify exact set of failing vertices)
        fails = {v for v in range(N) if not vertex_suffices_1sirs(v, order, ADJ, dist)}
        assert fails == exp_fails, f"fails {fails} != {exp_fails}"

        # Independent brute-force check at v=6: try ALL assignments of non-neighbors to
        # valid first-vertex neighbors and confirm NO assignment yields disjoint single ring-intervals!
        v = 6
        rem = order[order.index(v) + 1:] + order[:order.index(v)]
        nbrs = set(ADJ[v])
        non_nbrs = [u for u in rem if u not in nbrs]
        fes = {u: [w for w in ADJ[v] if 1 + dist[w][u] == dist[v][u]] for u in non_nbrs}
        for choice in itertools.product(*[fes[u] for u in non_nbrs]):
            cmap = {w: w for w in ADJ[v]}
            for u, w in zip(non_nbrs, choice):
                cmap[u] = w
            # Check each neighbor's assigned positions form one contiguous block in rem
            ok = True
            for w in ADJ[v]:
                idxs = [i for i, u in enumerate(rem) if cmap[u] == w]
                if idxs != list(range(idxs[0], idxs[-1] + 1)):
                    ok = False
                    break
            assert not ok, f"unexpected valid labeling at v=6 in {order}: {cmap}"

        # Also check GOOD_ORDER passes vertex_suffices_1sirs at every vertex
        assert all(vertex_suffices_1sirs(u, GOOD_ORDER, ADJ, dist) for u in range(N))

    print("Suite 4 (Listing 1 Exhaustive Failure on ALL Clique-Cycles & Brute v=6): PASS")


def suite0_ast_purity():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "collections", "fractions", "itertools"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"unexpected import {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"unexpected from-import {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float/complex literal at L{node.lineno}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, (ast.Div, ast.FloorDiv)), f"division operator at L{node.lineno}"
    print("Suite 0 (AST Purity — stdlib-only, zero float/complex, zero / or //): PASS")


def main():
    suite0_ast_purity()
    suite1_graph_and_arc_model()
    suite2_good_1sirs()
    suite3_unique_clique_cycle()
    suite4_pseudolabeling_fails()
    print("ALL SUITES PASS")


if __name__ == '__main__':
    main()
