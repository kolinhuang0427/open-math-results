"""Independent exact verifier for targets/kun-1402.4376-resilient-coloring.

Written from scratch directly from PROOF.md (arXiv:1402.4376v2),
WITHOUT reading verify.py. Zero floating point.
Uses python-sat (Minisat22) for exact 3-coloring SAT checks.
"""

from collections import deque
import itertools
from pysat.solvers import Minisat22


# Exact 42 edges transcribed from PROOF.md L27-31
S_STAR_EDGES = sorted({
    tuple(sorted(e)) for e in [
        (0,1), (0,6), (0,7), (0,11), (1,2), (1,8), (1,12), (2,3), (2,9), (2,13),
        (3,4), (3,7), (3,10), (4,5), (4,8), (4,11), (5,6), (5,9), (5,12), (6,10),
        (6,13), (7,14), (7,15), (8,15), (8,16), (9,16), (9,17), (11,18), (11,19),
        (12,19), (12,20), (13,20), (13,21), (14,19), (15,17), (15,20), (16,18),
        (16,21), (17,19), (17,22), (18,20), (18,22),
    ]
})

U, V, X, Y = 14, 21, 10, 22
TERMINALS = [U, V, X, Y]
INTERNAL = [i for i in range(23) if i not in TERMINALS]


def girth_and_dist(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert 0 <= a < b < n
        adj[a].add(b)
        adj[b].add(a)
    best = n + 1
    for s in range(n):
        dist = [-1] * n
        par = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    cyc = dist[u] + dist[w] + 1
                    if cyc < best:
                        best = cyc
    return best, adj


def check_3col_cnf(n, edges, fixed=None, forbid=None, extra_edges=None):
    """Exact 3-coloring check using Minisat22. Vars: 1 + 3*v + c for v in 0..n-1, c in 0..2."""
    clauses = []
    for v in range(n):
        a, b, c = 1 + 3*v, 2 + 3*v, 3 + 3*v
        clauses.append([a, b, c])
        clauses.append([-a, -b])
        clauses.append([-a, -c])
        clauses.append([-b, -c])
    all_e = list(edges)
    if extra_edges:
        all_e.extend(extra_edges)
    for u, v in all_e:
        for c in range(3):
            clauses.append([-(1 + 3*u + c), -(1 + 3*v + c)])
    assumps = []
    if fixed:
        for v, c in fixed.items():
            assumps.append(1 + 3*v + c)
    if forbid:
        for v, c in forbid:
            assumps.append(-(1 + 3*v + c))
    with Minisat22(bootstrap_with=clauses) as s:
        return s.solve(assumptions=assumps)


def base_clauses_3col(n, edges):
    clauses = []
    for v in range(n):
        a, b, c = 1 + 3*v, 2 + 3*v, 3 + 3*v
        clauses.append([a, b, c])
        clauses.append([-a, -b])
        clauses.append([-a, -c])
        clauses.append([-b, -c])
    for u, v in edges:
        for c in range(3):
            clauses.append([-(1 + 3*u + c), -(1 + 3*v + c)])
    return clauses


def test_brinkmann_and_lemma0():
    # Build Brinkmann graph B from PROOF.md L13-17
    B_edges = set()
    for i in range(7):
        B_edges.add(tuple(sorted((i, (i + 1) % 7))))
        B_edges.add(tuple(sorted((14 + i, 14 + ((i + 2) % 7)))))
        for d in (0, 3):
            B_edges.add(tuple(sorted((7 + i, (i + d) % 7))))
        for d in (0, 1):
            B_edges.add(tuple(sorted((7 + i, 14 + ((i + d) % 7)))))
    assert len(B_edges) == 42
    gb, adjB = girth_and_dist(21, B_edges)
    assert gb == 5
    assert all(len(adjB[i]) == 4 for i in range(21))
    assert not check_3col_cnf(21, B_edges)
    assert sorted(adjB[14]) == [7, 13, 16, 19]
    assert sorted(adjB[10]) == [3, 6, 17, 18]

    # Split z1=14 into (14, 21) with N(14)={7,19}, N(21)={13,16}
    # Split z2=10 into (10, 22) with N(10)={3,6}, N(22)={17,18}
    split_edges = set()
    for a, b in B_edges:
        if 14 in (a, b):
            other = b if a == 14 else a
            na = 14 if other in (7, 19) else 21
            split_edges.add(tuple(sorted((na, other))))
        elif 10 in (a, b):
            other = b if a == 10 else a
            na = 10 if other in (3, 6) else 22
            split_edges.add(tuple(sorted((na, other))))
        else:
            split_edges.add((a, b))
    assert sorted(split_edges) == S_STAR_EDGES

    # Lemma 0 checks on S*
    assert len(S_STAR_EDGES) == 42
    gs, adjS = girth_and_dist(23, S_STAR_EDGES)
    assert gs == 5
    assert sorted(adjS[U]) == [7, 19]
    assert sorted(adjS[V]) == [13, 16]
    assert sorted(adjS[X]) == [3, 6]
    assert sorted(adjS[Y]) == [17, 18]
    # No terminal edges, pairwise disjoint neighborhoods
    for t1, t2 in itertools.combinations(TERMINALS, 2):
        assert t2 not in adjS[t1]
        assert adjS[t1].isdisjoint(adjS[t2])
    # Also check pairwise distances between terminals in S* (for L64 girth-5 claim on G)
    min_tdist = 23
    for t1 in TERMINALS:
        dist = {t1: 0}
        q = deque([t1])
        while q:
            u = q.popleft()
            for w in adjS[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    q.append(w)
        for t2 in TERMINALS:
            if t1 != t2 and dist[t2] < min_tdist:
                min_tdist = dist[t2]
    assert min_tdist >= 3, min_tdist
    print(f"Brinkmann & Lemma 0 OK: B(21,42,4-reg,girth=5,chi>=4), S*(23,42,girth=5,min_term_dist={min_tdist})")
    return adjS


def test_lemmas_1_to_6():
    base = base_clauses_3col(23, S_STAR_EDGES)
    edge_set = set(S_STAR_EDGES)
    non_edges = [(a, b) for a in range(23) for b in range(a + 1, 23) if (a, b) not in edge_set]
    assert len(non_edges) == 23 * 22 // 2 - 42 == 211
    assert len(non_edges) * (len(non_edges) - 1) // 2 == 22155

    # Lemma 1: Exact OR2NEQ on all 81 terminal precolorings
    with Minisat22(bootstrap_with=base) as s:
        for cu, cv, cx, cy in itertools.product(range(3), repeat=4):
            ass = [1 + 3*U + cu, 1 + 3*V + cv, 1 + 3*X + cx, 1 + 3*Y + cy]
            expected = (cu != cv) or (cx != cy)
            assert s.solve(assumptions=ass) == expected

    # Lemma 2: All 22,155 pairs of distinct non-edges extend both (u=0,v=1) and (x=0,y=1)
    # Use activation literals for each non-edge to stay super fast!
    act_base = len(base)
    next_var = 1 + 3 * 23
    ne_act = {}
    clauses_ne = list(base)
    for e in non_edges:
        act = next_var
        next_var += 1
        ne_act[e] = act
        a, b = e
        for c in range(3):
            clauses_ne.append([-act, -(1 + 3*a + c), -(1 + 3*b + c)])

    with Minisat22(bootstrap_with=clauses_ne) as s:
        ass_uv = [1 + 3*U + 0, 1 + 3*V + 1]
        ass_xy = [1 + 3*X + 0, 1 + 3*Y + 1]
        for i in range(len(non_edges)):
            a1 = ne_act[non_edges[i]]
            for j in range(i + 1, len(non_edges)):
                a2 = ne_act[non_edges[j]]
                assert s.solve(assumptions=ass_uv + [a1, a2]), (non_edges[i], non_edges[j], 'uv')
                assert s.solve(assumptions=ass_xy + [a1, a2]), (non_edges[i], non_edges[j], 'xy')

        # Lemma 3: 513 checks (u=0, v=1, x=cx, y=cy, w != c)
        cnt3 = 0
        for cx, cy in itertools.product(range(3), repeat=2):
            for w in INTERNAL:
                for c in range(3):
                    ass = ass_uv + [1 + 3*X + cx, 1 + 3*Y + cy, -(1 + 3*w + c)]
                    assert s.solve(assumptions=ass), (cx, cy, w, c)
                    cnt3 += 1
        assert cnt3 == 513

        # Lemma 4: 1884 checks (u=0, v=1, x=cx, y=cy, +1 non-edge)
        cnt4 = 0
        for cx, cy in itertools.product(range(3), repeat=2):
            tcol = {U: 0, V: 1, X: cx, Y: cy}
            for e in non_edges:
                a, b = e
                if a in tcol and b in tcol and tcol[a] == tcol[b]:
                    continue
                ass = ass_uv + [1 + 3*X + cx, 1 + 3*Y + cy, ne_act[e]]
                assert s.solve(assumptions=ass), (cx, cy, e)
                cnt4 += 1
        assert cnt4 == 1884, cnt4

        # Lemma 5: 11959 checks (u=0, v=1, +1 non-edge, w != c)
        cnt5 = 0
        for e in non_edges:
            a, b = e
            for w in INTERNAL:
                for c in range(3):
                    if e == (min(w, U), max(w, U)) and c != 0:
                        continue
                    if e == (min(w, V), max(w, V)) and c != 1:
                        continue
                    ass = ass_uv + [ne_act[e], -(1 + 3*w + c)]
                    assert s.solve(assumptions=ass), (e, w, c)
                    cnt5 += 1
        assert cnt5 == 11959, cnt5

        # Lemma 6: 1890 checks (u=0, v=1, w1 != c1, w2 != c2) for w1 != w2 in I U {x, y}
        pool = INTERNAL + [X, Y]
        cnt6 = 0
        for w1, w2 in itertools.combinations(pool, 2):
            for c1, c2 in itertools.product(range(3), repeat=2):
                ass = ass_uv + [-(1 + 3*w1 + c1), -(1 + 3*w2 + c2)]
                assert s.solve(assumptions=ass), (w1, w2, c1, c2)
                cnt6 += 1
        assert cnt6 == 1890, cnt6

    print(f"Lemmas 1-6 OK: L1=81, L2=22155, L3={cnt3}, L4={cnt4}, L5={cnt5}, L6={cnt6}")


def test_lemma7_and_k4():
    # Exact 9-bit / 27-bit feasibility masks over S_3 permutations
    base = base_clauses_3col(23, S_STAR_EDGES)
    pool = INTERNAL + [X, Y]
    perms = list(itertools.permutations(range(3)))
    ass_uv = [1 + 3*U + 0, 1 + 3*V + 1]

    # Build 9-bit masks for (p1, p2) in pool x pool (including p1 == p2!)
    masks9 = set()
    with Minisat22(bootstrap_with=base) as s:
        for i, p1 in enumerate(pool):
            for j in range(i, len(pool)):
                p2 = pool[j]
                m = 0
                for c1 in range(3):
                    if p1 == p2:
                        if s.solve(assumptions=ass_uv + [1 + 3*p1 + c1]):
                            m |= 1 << (3 * c1 + c1)
                    else:
                        for c2 in range(3):
                            if s.solve(assumptions=ass_uv + [1 + 3*p1 + c1, 1 + 3*p2 + c2]):
                                m |= 1 << (3 * c1 + c2)
                masks9.add(m)
                # Also transposed mask for swapped order
                mt = 0
                for c1 in range(3):
                    for c2 in range(3):
                        if (m >> (3 * c1 + c2)) & 1:
                            mt |= 1 << (3 * c2 + c1)
                masks9.add(mt)

    # Precompute permutation action on 9-bit masks
    perm_img9 = {}
    for pi in perms:
        for m in masks9:
            pm = 0
            for c1 in range(3):
                for c2 in range(3):
                    if (m >> (3 * c1 + c2)) & 1:
                        pm |= 1 << (3 * pi[c1] + pi[c2])
            perm_img9[(m, pi)] = pm

    # Precompute conflict compatibility: for each pair (a1, a2), bitmask of valid (b1, b2) with a1!=b1 and a2!=b2
    compat9 = [0] * 9
    for a1 in range(3):
        for a2 in range(3):
            cm = 0
            for b1 in range(3):
                if b1 == a1:
                    continue
                for b2 in range(3):
                    if b2 == a2:
                        continue
                    cm |= 1 << (3 * b1 + b2)
            compat9[3 * a1 + a2] = cm

    # Verify Lemma 7a over all distinct (m1, pm2)
    tested_7a = set()
    for m1 in masks9:
        for m2 in masks9:
            for pi in perms:
                pm2 = perm_img9[(m2, pi)]
                key = (m1, pm2)
                if key in tested_7a:
                    continue
                tested_7a.add(key)
                ok = False
                tmp = m1
                while tmp:
                    lsb = tmp & -tmp
                    idx = lsb.bit_length() - 1
                    if pm2 & compat9[idx]:
                        ok = True
                        break
                    tmp ^= lsb
                assert ok, (m1, pm2)

    # Lemma 7b: one shared hub vertex t in {X, Y}, other vertex o in {X, Y} \ {t}
    # For each choice of t in {X, Y} and each (p1, p2) in (I U {o})^2, compute 27-bit mask (ct, c1, c2)
    masks27 = set()
    with Minisat22(bootstrap_with=base) as s:
        for t in (X, Y):
            o = Y if t == X else X
            pool_t = INTERNAL + [o]
            for i, p1 in enumerate(pool_t):
                for j in range(i, len(pool_t)):
                    p2 = pool_t[j]
                    m = 0
                    mt = 0
                    for ct in range(3):
                        for c1 in range(3):
                            if p1 == p2:
                                if s.solve(assumptions=ass_uv + [1 + 3*t + ct, 1 + 3*p1 + c1]):
                                    bit = 1 << (9 * ct + 3 * c1 + c1)
                                    m |= bit
                                    mt |= bit
                            else:
                                for c2 in range(3):
                                    if s.solve(assumptions=ass_uv + [1 + 3*t + ct, 1 + 3*p1 + c1, 1 + 3*p2 + c2]):
                                        m |= 1 << (9 * ct + 3 * c1 + c2)
                                        mt |= 1 << (9 * ct + 3 * c2 + c1)
                    masks27.add(m)
                    masks27.add(mt)

    # For Lemma 7b, split each 27-bit mask into three 9-bit slices indexed by ct in {0, 1, 2}
    # Check: for all m1, m2, pi in S_3, exists ct in {0,1,2} such that slice(m1, ct) and pi(slice(m2, pi^{-1}(ct))) are compatible!
    slice_set = set()
    for m in masks27:
        for ct in range(3):
            slice_set.add((m >> (9 * ct)) & 0x1FF)
    pi_slice = {}
    for pi in perms:
        for sl in slice_set:
            ps = 0
            for c1 in range(3):
                for c2 in range(3):
                    if (sl >> (3 * c1 + c2)) & 1:
                        ps |= 1 << (3 * pi[c1] + pi[c2])
            pi_slice[(sl, pi)] = ps

    # Precompute pair compatibility cache for 9-bit slices
    compat_cache = {}
    def slices_ok(s1, s2):
        k = (s1, s2)
        if k in compat_cache:
            return compat_cache[k]
        ok = False
        tmp = s1
        while tmp:
            lsb = tmp & -tmp
            idx = lsb.bit_length() - 1
            if s2 & compat9[idx]:
                ok = True
                break
            tmp ^= lsb
        compat_cache[k] = ok
        return ok

    tested_7b = set()
    for m1 in masks27:
        for m2 in masks27:
            for pi in perms:
                # permute m2 (both ct and c1, c2!)
                pm2 = 0
                for ct in range(3):
                    sl = (m2 >> (9 * ct)) & 0x1FF
                    pm2 |= pi_slice[(sl, pi)] << (9 * pi[ct])
                key = (m1, pm2)
                if key in tested_7b:
                    continue
                tested_7b.add(key)
                ok = False
                for ct in range(3):
                    s1 = (m1 >> (9 * ct)) & 0x1FF
                    s2 = (pm2 >> (9 * ct)) & 0x1FF
                    if s1 and s2 and slices_ok(s1, s2):
                        ok = True
                        break
                assert ok, (m1, pm2)

    # K4 hub lemmas (K1) and (K2)
    e4 = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    for em in range(1 << 6):
        es = [e4[i] for i in range(6) if (em >> i) & 1]
        if len(es) <= 4:
            assert any(all(col[a] != col[b] for a, b in es) for col in itertools.product(range(3), repeat=4))
    for c0, c1 in itertools.product(range(3), repeat=2):
        for a, b in e4:
            if (a, b) == (0, 1) and c0 == c1:
                continue
            assert any(
                col[0] == c0 and col[1] == c1 and col[a] != col[b]
                for col in itertools.product(range(3), repeat=4)
            )

    # V-copy 2-edge bipartiteness check (any <=2 edges on 4 vertices is 2-colorable)
    for em in range(1 << 6):
        es = [e4[i] for i in range(6) if (em >> i) & 1]
        if len(es) <= 2:
            assert any(all(col[a] != col[b] for a, b in es) for col in itertools.product(range(2), repeat=4))

    print(f"Lemma 7 & K4 OK: |masks9|={len(masks9)}, 7a pairs={len(tested_7a)}, |masks27|={len(masks27)}, 7b pairs={len(tested_7b)}, K1/K2/2-edge OK")


if __name__ == "__main__":
    test_brinkmann_and_lemma0()
    test_lemmas_1_to_6()
    test_lemma7_and_k4()
    print("PASS")
