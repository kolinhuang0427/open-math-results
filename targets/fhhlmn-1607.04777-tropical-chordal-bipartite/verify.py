#!/usr/bin/env python3
"""Exact zero-float verifier for targets/fhhlmn-1607.04777-tropical-chordal-bipartite/.

Checks:
1. Base graph G_2 (10v): simple, loopless, connected, bipartite, chordal bipartite
   (exact P_4-BFS characterization proving no induced C_{2k} for any k >= 3),
   G_1-free (exhaustive search for induced subdivided claw), and false-twin-free.
2. Exact 31-vertex 14-coloured tropical graph (H, c_H):
   - |V(H)| = 31, simple, loopless, connected, bipartite (15 + 16), surjective projection pi.
   - Directly verified chordal bipartite (exact P_4-BFS) AND G_1-free (exhaustive).
   - Directly verified tropical core (every colour class has pairwise incomparable neighborhoods).
   - Also directly verifies C_{2k} (k>=3) and G_1 are false-twin-free (for Lemma 2).
3. Exact gadget relations (NEQ, R_8, R_7, R_9) verified directly on (H, c_H) by full
   colour-preserving homomorphism enumeration (NOT just on G_2!).
4. End-to-end 3-SAT reduction verification on (G_Phi, c_1) -> (H, c_H):
   - Checks G_Phi is simple, loopless, exact size (11n+10m vertices, 10n+12m edges),
     and matches colour-preserving homomorphism existence iff Phi is satisfiable
     on exhaustive edge cases (repeated literals, UNSAT 1-var/2-var/3-var, SAT, random 3-SAT).
   - For satisfiable formulas, explicitly constructs the homomorphism h from a satisfying
     assignment and verifies every edge and colour of (G_Phi, c_1) -> (H, c_H).
"""

import itertools
import random


# Base graph G_2 = {{1}, {1,2,3,4}, {2,4,5}, {2,3,6}} (0-indexed)
G2_SETS = {
    6: {0},
    7: {0, 1, 2, 3},
    8: {1, 3, 4},
    9: {1, 2, 5},
}
G2_ADJ = [set() for _ in range(10)]
for y, nbrs in G2_SETS.items():
    for x in nbrs:
        G2_ADJ[x].add(y)
        G2_ADJ[y].add(x)

LISTS = {
    "X0": (0, 1),
    "X1": (0, 4),
    "X2": (0, 5),
    "X3": (2, 3),
    "X4": (2, 4),
    "X5": (3, 5),
    "X6": (0, 4, 5),
    "Y0": (7, 8),
    "Y1": (7, 8, 9),
    "Y2": (6, 8),
    "Y3": (6, 9),
    "Y4": (6, 8, 9),
    "Y5": (7, 9),
    "Y6": (8, 9),
}

NEQ_SEQ = ("Y0", "X1", "Y2", "X0", "Y3", "X2", "Y5", "X5", "Y6", "X4", "Y0")
R8_SEQ = ("Y0", "X0", "Y3", "X2", "Y5", "X3", "Y1")
R7_SEQ = ("Y0", "X0", "Y4", "X6", "Y1")
R9_SEQ = ("Y0", "X3", "Y1")


def build_H():
    verts = []
    v_idx = {}
    col = {}
    pi = {}
    for c_name, S in LISTS.items():
        for v in S:
            idx = len(verts)
            verts.append((c_name, v))
            v_idx[(c_name, v)] = idx
            col[idx] = c_name
            pi[idx] = v
    n = len(verts)
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if pi[j] in G2_ADJ[pi[i]]:
                adj[i].add(j)
                adj[j].add(i)
    return n, adj, col, pi, verts, v_idx


def is_connected(adj):
    n = len(adj)
    if n == 0:
        return True
    vis = {0}
    q = [0]
    while q:
        u = q.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    return len(vis) == n


def is_chordal_bipartite_exact(adj):
    """Exact O(n^4) check: bipartite and no induced cycle of length >= 6.

    Proof: every induced C_{2k} (k>=3) contains an induced P_4 = (a,b,c,d) whose
    remaining vertices avoid (N[b] u N[c]) \\ {a,d}, and conversely any shortest path
    between a and d avoiding (N[b] u N[c]) \\ {a,d} yields an induced cycle of len >= 6.
    """
    n = len(adj)
    # Simple & loopless
    for u in range(n):
        if u in adj[u]:
            return False, ("loop", u)
    # Bipartite
    side = [-1] * n
    for s in range(n):
        if side[s] != -1:
            continue
        side[s] = 0
        q = [s]
        while q:
            u = q.pop()
            for w in adj[u]:
                if side[w] == -1:
                    side[w] = 1 - side[u]
                    q.append(w)
                elif side[w] == side[u]:
                    return False, ("odd_cycle", u, w)
    # No induced C_{>=6}
    for b in range(n):
        for c in adj[b]:
            if c < b:
                continue
            forb = adj[b] | adj[c] | {b, c}
            A = adj[b] - {c}
            D = adj[c] - {b}
            for a in A:
                Dv = D - adj[a]
                if not Dv:
                    continue
                vis = {a}
                q = [a]
                while q:
                    u = q.pop()
                    for w in adj[u]:
                        if w in Dv:
                            return False, ("ind_C>=6", a, b, c, w)
                        if w in forb or w in vis:
                            continue
                        vis.add(w)
                        q.append(w)
    return True, None


def has_induced_g1(adj):
    """Exhaustive check for induced G_1 (claw with each edge subdivided twice)."""
    n = len(adj)
    for c in range(n):
        if len(adj[c]) < 3:
            continue
        paths = []
        for x1 in adj[c]:
            for x2 in adj[x1]:
                if x2 == c or x2 in adj[c]:
                    continue
                for x3 in adj[x2]:
                    if x3 in (c, x1) or x3 in adj[c] or x3 in adj[x1]:
                        continue
                    paths.append((x1, x2, x3))
        for i in range(len(paths)):
            p1 = paths[i]
            b1 = set(p1) | set().union(*(adj[v] for v in p1))
            for j in range(i + 1, len(paths)):
                p2 = paths[j]
                if any(v in b1 for v in p2):
                    continue
                b12 = b1 | set(p2) | set().union(*(adj[v] for v in p2))
                for k in range(j + 1, len(paths)):
                    p3 = paths[k]
                    if any(v in b12 for v in p3):
                        continue
                    return True
    return False


def is_false_twin_free(adj):
    n = len(adj)
    for i in range(n):
        for j in range(i + 1, n):
            if j not in adj[i] and adj[i] == adj[j]:
                return False
    return True


def exact_path_relation_on_H(h_adj, h_col, h_pi, seq):
    """Compute exact (pi(h(p_0)), pi(h(p_r))) pairs over ALL colour-preserving homs of path seq into (H, c_H)."""
    by_col = {}
    for u, c in h_col.items():
        by_col.setdefault(c, []).append(u)
    pairs = set()
    for start_u in by_col[seq[0]]:
        cur = {start_u}
        for c_next in seq[1:]:
            allowed = set(by_col[c_next])
            nxt = set()
            for x in cur:
                nxt.update(h_adj[x] & allowed)
            cur = nxt
            if not cur:
                break
        for end_u in cur:
            pairs.add((h_pi[start_u], h_pi[end_u]))
    return pairs


def find_hom_extension(h_adj, h_col, h_pi, seq, a_val, b_val, v_idx):
    """Return a concrete colour-preserving path homomorphism in H from (seq[0], a_val) to (seq[-1], b_val)."""
    layers = [{v_idx[(seq[0], a_val)]}]
    for i in range(1, len(seq)):
        c_next = seq[i]
        nxt = {w for x in layers[-1] for w in h_adj[x] if h_col[w] == c_next}
        layers.append(nxt)
    end_v = v_idx[(seq[-1], b_val)]
    assert end_v in layers[-1]
    path = [end_v]
    for i in range(len(seq) - 2, -1, -1):
        prev_v = next(x for x in layers[i] if path[-1] in h_adj[x])
        path.append(prev_v)
    path.reverse()
    assert path[0] == v_idx[(seq[0], a_val)] and path[-1] == end_v
    return path


def build_sat_instance(num_vars, clauses, h_adj, h_col, v_idx):
    """Build (G_Phi, c_1) from 3-SAT instance; clauses are triples of nonzero ints (+i = x_i, -i = not x_i)."""
    g_col = []
    g_edges = []

    def new_v(c_name):
        idx = len(g_col)
        g_col.append(c_name)
        return idx

    def add_path(u, w, seq):
        assert g_col[u] == seq[0] and g_col[w] == seq[-1]
        prev = u
        for c_name in seq[1:-1]:
            cur = new_v(c_name)
            g_edges.append((prev, cur))
            prev = cur
        g_edges.append((prev, w))

    pos_u = {}
    neg_u = {}
    for i in range(1, num_vars + 1):
        u = new_v("Y0")
        nb = new_v("Y0")
        pos_u[i] = u
        neg_u[i] = nb
        add_path(u, nb, NEQ_SEQ)

    def lit_v(lit):
        return pos_u[lit] if lit > 0 else neg_u[-lit]

    y_verts = []
    for l1, l2, l3 in clauses:
        y = new_v("Y1")
        y_verts.append(y)
        add_path(lit_v(l1), y, R8_SEQ)
        add_path(lit_v(l2), y, R7_SEQ)
        add_path(lit_v(l3), y, R9_SEQ)

    # Check simplicity & exact size formula
    n_expected = 11 * num_vars + 10 * len(clauses)
    m_expected = 10 * num_vars + 12 * len(clauses)
    assert len(g_col) == n_expected
    assert len(g_edges) == m_expected
    edge_set = set()
    for a, b in g_edges:
        assert a != b
        e = (a, b) if a < b else (b, a)
        assert e not in edge_set
        edge_set.add(e)
    return g_col, g_edges, pos_u, neg_u, y_verts


def verify_hom(g_col, g_edges, h_adj, h_col, hom):
    assert len(hom) == len(g_col)
    for u, hu in enumerate(hom):
        assert h_col[hu] == g_col[u]
    for a, b in g_edges:
        assert hom[b] in h_adj[hom[a]]


def construct_hom_from_sat(num_vars, clauses, assign, g_col, g_edges, pos_u, neg_u, y_verts, h_adj, h_col, h_pi, v_idx):
    hom = [None] * len(g_col)
    # Reconstruct along exact node creation order
    for i in range(1, num_vars + 1):
        val = 7 if assign[i] else 8
        nval = 8 if assign[i] else 7
        hom[pos_u[i]] = v_idx[("Y0", val)]
        hom[neg_u[i]] = v_idx[("Y0", nval)]

    # Build adjacency of G_Phi to walk each path cleanly
    g_adj = [[] for _ in range(len(g_col))]
    for a, b in g_edges:
        g_adj[a].append(b)
        g_adj[b].append(a)

    # Walk NEQ paths (created interleaved with u_i, neg_u_i: 2 endpoint + 9 internal per variable)
    for i in range(1, num_vars + 1):
        val = 7 if assign[i] else 8
        nval = 8 if assign[i] else 7
        hp = find_hom_extension(h_adj, h_col, h_pi, NEQ_SEQ, val, nval, v_idx)
        base = pos_u[i] + 2
        for k in range(1, len(NEQ_SEQ) - 1):
            hom[base + k - 1] = hp[k]
    cur = 11 * num_vars

    # Walk clause paths
    for (l1, l2, l3), y in zip(clauses, y_verts):
        v1 = 7 if ((l1 > 0) == assign[abs(l1)]) else 8
        v2 = 7 if ((l2 > 0) == assign[abs(l2)]) else 8
        v3 = 7 if ((l3 > 0) == assign[abs(l3)]) else 8
        if v1 == 7:
            yv = 8
        elif v2 == 7:
            yv = 7
        elif v3 == 7:
            yv = 9
        else:
            raise AssertionError("unsatisfied clause")
        cur += 1  # skip y itself
        hom[y] = v_idx[("Y1", yv)]
        for seq, lv in [(R8_SEQ, v1), (R7_SEQ, v2), (R9_SEQ, v3)]:
            hp = find_hom_extension(h_adj, h_col, h_pi, seq, lv, yv, v_idx)
            for k in range(1, len(seq) - 1):
                hom[cur + k - 1] = hp[k]
            cur += len(seq) - 2
    assert cur == len(g_col)
    verify_hom(g_col, g_edges, h_adj, h_col, hom)
    return hom


def solve_tropical_hom_backtrack(g_col, g_edges, h_adj, h_col):
    """Exact arc-consistency + backtracking solver for (G, c_1) -> (H, c_H)."""
    ng = len(g_col)
    by_col = {}
    for u, c in h_col.items():
        by_col.setdefault(c, set()).add(u)
    g_adj = [[] for _ in range(ng)]
    for a, b in g_edges:
        g_adj[a].append(b)
        g_adj[b].append(a)
    doms = [set(by_col[g_col[u]]) for u in range(ng)]

    def ac3(ds):
        q = list(range(ng))
        inq = set(q)
        while q:
            u = q.pop()
            inq.discard(u)
            for w in g_adj[u]:
                new_dw = {y for y in ds[w] if any(x in h_adj[y] for x in ds[u])}
                if not new_dw:
                    return None
                if len(new_dw) < len(ds[w]):
                    ds[w] = new_dw
                    if w not in inq:
                        q.append(w)
                        inq.add(w)
        return ds

    def search(ds):
        ds = ac3(ds)
        if ds is None:
            return None
        # Pick smallest non-singleton domain
        pick = None
        for u in range(ng):
            if len(ds[u]) > 1:
                if pick is None or len(ds[u]) < len(ds[pick]):
                    pick = u
        if pick is None:
            return [next(iter(d)) for d in ds]
        for val in sorted(ds[pick]):
            nds = [set(d) for d in ds]
            nds[pick] = {val}
            ans = search(nds)
            if ans is not None:
                return ans
        return None

    return search(doms)


def sat_bruteforce(num_vars, clauses):
    for bits in itertools.product((False, True), repeat=num_vars):
        assign = {i + 1: bits[i] for i in range(num_vars)}
        if all(any((l > 0) == assign[abs(l)] for l in cl) for cl in clauses):
            return assign
    return None


def main():
    # 1. Verify G_2
    assert is_connected(G2_ADJ)
    cb2, wit2 = is_chordal_bipartite_exact(G2_ADJ)
    assert cb2, wit2
    assert not has_induced_g1(G2_ADJ)
    assert is_false_twin_free(G2_ADJ)
    # Also verify G_1 itself and C_6, C_8, C_10 are false-twin-free
    g1_adj = [set() for _ in range(10)]
    for a, b in [(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(0,7),(7,8),(8,9)]:
        g1_adj[a].add(b); g1_adj[b].add(a)
    assert has_induced_g1(g1_adj) and is_false_twin_free(g1_adj)
    for k in (3, 4, 5):
        m = 2 * k
        ck = [{(i - 1) % m, (i + 1) % m} for i in range(m)]
        assert not is_chordal_bipartite_exact(ck)[0]
        assert is_false_twin_free(ck)
    print("PASS Step 1: G_2 (10v) chordal bipartite, G_1-free, false-twin-free; checker sanity OK")

    # 2. Build and verify 31-vertex (H, c_H)
    nh, h_adj, h_col, h_pi, h_verts, v_idx = build_H()
    assert nh == 31
    assert set(h_pi.values()) == set(range(10))  # surjective
    assert is_connected(h_adj)
    cbh, with_ = is_chordal_bipartite_exact(h_adj)
    assert cbh, with_
    assert not has_induced_g1(h_adj)
    # Verify pairwise incomparable open neighbourhoods within every colour class
    for c_name, S in LISTS.items():
        for a, b in itertools.combinations(S, 2):
            assert not (G2_ADJ[a] <= G2_ADJ[b]) and not (G2_ADJ[b] <= G2_ADJ[a]), (c_name, a, b)
    print(f"PASS Step 2: H ({nh}v, {len(LISTS)} colours) connected, chordal bipartite, G_1-free")

    # 3. Verify all 4 gadget relations DIRECTLY on (H, c_H)
    assert exact_path_relation_on_H(h_adj, h_col, h_pi, NEQ_SEQ) == {(7, 8), (8, 7)}
    full = {(a, b) for a in (7, 8) for b in (7, 8, 9)}
    assert exact_path_relation_on_H(h_adj, h_col, h_pi, R8_SEQ) == full - {(8, 8)}
    assert exact_path_relation_on_H(h_adj, h_col, h_pi, R7_SEQ) == full - {(8, 7)}
    assert exact_path_relation_on_H(h_adj, h_col, h_pi, R9_SEQ) == full - {(8, 9)}
    print("PASS Step 3: Exact NEQ, R_8, R_7, R_9 relations verified directly on (H, c_H)")

    # 4. End-to-end 3-SAT reduction tests
    cases = [
        # Repeated literals: UNSAT (x1 v x1 v x1) & (~x1 v ~x1 v ~x1)
        (1, [(1, 1, 1), (-1, -1, -1)]),
        # Repeated literals: SAT (x1 v x1 v x1) & (x1 v ~x1 v x1)
        (1, [(1, 1, 1), (1, -1, 1)]),
        # 2-var UNSAT (all 4 sign triples)
        (2, [(1, 1, 2), (1, -2, 2), (-1, 1, 2), (-1, -2, -2)]),
        # 2-var SAT (x1 xor x2)
        (2, [(1, 2, 1), (-1, -2, -1)]),
        # 3-var UNSAT (all 8 clauses!)
        (3, [(s1 * 1, s2 * 2, s3 * 3) for s1, s2, s3 in itertools.product((1, -1), repeat=3)]),
        # 3-var SAT (7 of 8 clauses!)
        (3, [(s1 * 1, s2 * 2, s3 * 3) for s1, s2, s3 in itertools.product((1, -1), repeat=3) if (s1, s2, s3) != (-1, -1, -1)]),
    ]
    rng = random.Random(160704777)
    for _ in range(40):
        nv = rng.choice([2, 3, 4])
        nc = rng.randint(2, 10)
        cls = [tuple(rng.choice([1, -1]) * rng.randint(1, nv) for _ in range(3)) for _ in range(nc)]
        cases.append((nv, cls))

    sat_cnt = 0
    unsat_cnt = 0
    for nv, cls in cases:
        g_col, g_edges, pos_u, neg_u, y_verts = build_sat_instance(nv, cls, h_adj, h_col, v_idx)
        assign = sat_bruteforce(nv, cls)
        hom_bt = solve_tropical_hom_backtrack(g_col, g_edges, h_adj, h_col)
        if assign is not None:
            assert hom_bt is not None, (nv, cls)
            verify_hom(g_col, g_edges, h_adj, h_col, hom_bt)
            # Also verify our explicit constructive homomorphism from PROOF.md!
            construct_hom_from_sat(nv, cls, assign, g_col, g_edges, pos_u, neg_u, y_verts, h_adj, h_col, h_pi, v_idx)
            sat_cnt += 1
        else:
            assert hom_bt is None, (nv, cls)
            unsat_cnt += 1
    print(f"PASS Step 4: End-to-end 3-SAT reduction ({sat_cnt} SAT + {unsat_cnt} UNSAT instances)")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
