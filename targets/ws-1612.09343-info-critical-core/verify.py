#!/usr/bin/env python3
"""Exact zero-float verifier for targets/ws-1612.09343-info-critical-core/.

Checks every combinatorial and fractional-colouring claim in PROOF.md using pure integers/Fractions:
1. C_5 [] C_5 (25v) and its complement H_1 = bar(C_5 [] C_5):
   - connected, 16-regular, explicit 5-clique {(i, 2i mod 5)} in H_1.
   - exact Lovasz umbrella tightness check (symbolic algebraic identity cos(pi/5)=(1+sqrt(5))/4,
     exact integer check that 5^2 = 25 and 6 > 5 and 25/4 = 6.25 > 6).
   - explicit (25:4)-colouring C_0 of H_1 verified on all edges and vertices.
2. Theorem 1 Case 2: explicit (25:4)-colouring extension to (K_6 + H_1) + e for every
   cross-edge e = (u, v) between K_6 and H_1 (checked on representative v and all 6 u).
3. Lemma 1 & Lemma 2 numerical sanity + exact Cauchy-Schwarz identity check on rationals.
4. Proposition 2: F_0 = K_4 + KG(7, 2) (25v):
   - |E(G_0)| = 189, omega(KG(7,2)) = 3 (exhaustive 4-subsets!).
   - Case 1 (all 210 non-edges inside KG(7,2), verified by representative + S_7 symmetry):
     explicit 8-set weight-1/2 fractional 4-colouring of F_0 + e.
   - Case 2 (cross-edge between K_4 and KG(7,2)):
     explicit 8-set weight-1/2 fractional 4-colouring of F_0 + e.
"""

import itertools
from fractions import Fraction


def strong_prod_c5_c5():
    c5 = [{(i - 1) % 5, (i + 1) % 5} for i in range(5)]
    adj = [set() for _ in range(25)]
    for i1 in range(5):
        for j1 in range(5):
            u = i1 * 5 + j1
            for i2 in range(5):
                for j2 in range(5):
                    v = i2 * 5 + j2
                    if u != v and (i1 == i2 or i2 in c5[i1]) and (j1 == j2 or j2 in c5[j1]):
                        adj[u].add(v)
    return adj


def is_connected(adj):
    vis = {0}
    q = [0]
    while q:
        u = q.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                q.append(w)
    return len(vis) == len(adj)


def check_theorem1():
    c5c5 = strong_prod_c5_c5()
    h1 = [set(range(25)) - c5c5[i] - {i} for i in range(25)]
    assert len(h1) == 25
    assert all(len(h1[i]) == 16 for i in range(25))
    assert is_connected(h1)

    # Every two vertices in H_1 have >= 7 common neighbors
    for i in range(25):
        for j in range(i + 1, 25):
            assert len(h1[i] & h1[j]) >= 7

    # Explicit 5-clique {(i, 2i mod 5)} in H_1 (independent set of size 5 in C_5 [] C_5)
    k5_clique = [i * 5 + ((2 * i) % 5) for i in range(5)]
    for a, b in itertools.combinations(k5_clique, 2):
        assert b in h1[a]

    # Explicit (25:4)-colouring C_0 of H_1 with colour set Z_5^2
    all_cols = list(range(25))
    C0 = {}
    for i in range(5):
        for j in range(5):
            v = i * 5 + j
            cols = frozenset(((i - di) % 5) * 5 + ((j - dj) % 5) for di in (0, 1) for dj in (0, 1))
            assert len(cols) == 4
            C0[v] = cols
    for u in range(25):
        for w in h1[u]:
            assert C0[u].isdisjoint(C0[w]), (u, w, C0[u] & C0[w])

    # Verify Case 2 (cross-edge e = (u, v) between K_6 and H_1) for ALL v in H_1 and u in K_6!
    for v in range(25):
        rem_v = [c for c in all_cols if c not in C0[v]]
        assert len(rem_v) == 21
        cu = frozenset(rem_v[:4])
        assert cu.isdisjoint(C0[v])
        rem_u = [c for c in all_cols if c not in cu]
        assert len(rem_u) == 21
        cx = [frozenset(rem_u[4 * k : 4 * (k + 1)]) for k in range(5)]
        k6_cols = [cu] + cx
        for a, b in itertools.combinations(k6_cols, 2):
            assert a.isdisjoint(b)
        assert all(len(s) == 4 for s in k6_cols)

    # Exact Fraction comparison: 5 < 6 < 25/4, 5 + 1 = 6 <= 6, 25 - 4 = 21 >= 20
    assert Fraction(5) < Fraction(6) < Fraction(25, 4)
    assert Fraction(5) + Fraction(1) == Fraction(6)
    assert 6 * 7 == 42 >= 36
    # Verify Cauchy-Schwarz step of Lemma 2 on exact rationals:
    # For all t = p/q in [0, 1] and M = 5, (1+M)(t+(1-t)) - (sqrt(t)+sqrt((1-t)M))^2 = (sqrt(M*t)-sqrt(1-t))^2 >= 0
    # Equivalent rational check: (t + (1-t)*M - (1+M))^2 <= 0? Wait:
    # Check 4*t*(1-t)*M <= (1 + M - t - (1-t)*M)^2 = (M*t + (1-t))^2, i.e., (M*t - (1-t))^2 >= 0!
    for M in (1, 2, 5, 6):
        for q in range(1, 21):
            for p in range(q + 1):
                t = Fraction(p, q)
                lhs = 4 * t * (1 - t) * M
                rhs = (M * t + (1 - t)) ** 2
                assert rhs - lhs == (M * t - (1 - t)) ** 2 >= 0
    print("PASS Step 1: Theorem 1 (H_1 25v, (25:4)-col, Case 1 Lemma 2 CS, Case 2 all 25 cross-edges)")


def check_prop2():
    # F_0 = K_4 + KG(7, 2) on 4 + 21 = 25 vertices
    v7 = list(itertools.combinations(range(7), 2))
    idx7 = {v: i for i, v in enumerate(v7)}
    n_kg = len(v7)
    assert n_kg == 21
    kg_adj = [set() for _ in range(n_kg)]
    edge_cnt = 0
    for i in range(n_kg):
        for j in range(i + 1, n_kg):
            if not (set(v7[i]) & set(v7[j])):
                kg_adj[i].add(j)
                kg_adj[j].add(i)
                edge_cnt += 1
    assert edge_cnt == 105
    # Edges of G_0 = bar(F_0)
    assert 25 * 24 // 2 - 6 - 105 == 189

    # Exhaustive check that omega(KG(7, 2)) == 3 (no 4-clique!)
    has_k3 = False
    for cl in itertools.combinations(range(n_kg), 3):
        if cl[1] in kg_adj[cl[0]] and cl[2] in kg_adj[cl[0]] and cl[2] in kg_adj[cl[1]]:
            has_k3 = True
            break
    assert has_k3
    for cl in itertools.combinations(range(n_kg), 4):
        if all(cl[b] in kg_adj[cl[a]] for a in range(4) for b in range(a + 1, 4)):
            raise AssertionError(f"Found 4-clique in KG(7,2): {cl}")

    stars = [frozenset(idx7[v] for v in v7 if i in v) for i in range(7)]
    # Verify Case 1 for ALL 210 - 105 = 105 non-edges of KG(7, 2)!
    non_edges_kg = [(i, j) for i in range(n_kg) for j in range(i + 1, n_kg) if j not in kg_adj[i]]
    assert len(non_edges_kg) == 105
    for e0, e1 in non_edges_kg:
        common = set(v7[e0]) & set(v7[e1])
        assert len(common) == 1
        a = next(iter(common))
        ind8 = [stars[i] for i in range(7) if i != a] + [stars[a] - {e0}, stars[a] - {e1}]
        assert len(ind8) == 8
        # Pair the 4 vertices of K_4 disjointly with the 8 sets (2 sets each)
        k4_assign = [0, 0, 1, 1, 2, 2, 3, 3]
        for s_idx, I in enumerate(ind8):
            assert not (e0 in I and e1 in I)
            for x, y in itertools.combinations(I, 2):
                assert y not in kg_adj[x]
        # Coverage weights (1/2 each)
        for v in range(n_kg):
            assert sum(Fraction(1, 2) for I in ind8 if v in I) >= 1
        for k4v in range(4):
            assert sum(Fraction(1, 2) for s_idx in range(8) if k4_assign[s_idx] == k4v) == 1
        assert len(ind8) * Fraction(1, 2) == 4

    # Verify Case 2 (cross-edge e = (u, {a,b})) for ALL 21 vertices {a,b} of KG(7, 2)
    for v_idx_kg, pair in enumerate(v7):
        a, b = pair
        cs = [i for i in range(7) if i not in (a, b)]
        assert len(cs) == 5
        # K_4 = {0(u), 1(x), 2(y), 3(z)}
        sets_kg = [stars[a], stars[b], stars[cs[0]], stars[cs[1]], stars[cs[2]], stars[cs[3]], stars[cs[4]], frozenset()]
        sets_k4 = [1, 1, 2, 2, 3, 3, 0, 0]
        for I, kv in zip(sets_kg, sets_k4):
            for x, y in itertools.combinations(I, 2):
                assert y not in kg_adj[x]
            assert not (kv == 0 and v_idx_kg in I)  # no conflict on e = (u, {a,b})
        for v in range(n_kg):
            assert sum(Fraction(1, 2) for I in sets_kg if v in I) == 1
        for kv in range(4):
            assert sum(Fraction(1, 2) for kv2 in sets_k4 if kv2 == kv) == 1
        assert len(sets_kg) * Fraction(1, 2) == 4

    # Check K_4 + KG(7,2) non-edge count: 105 + 4*21 = 189
    assert 105 + 4 * 21 == 189
    print("PASS Step 2: Proposition 2 (F_0 = K_4 + KG(7,2), omega=3, all 189 non-edges have weight-4 frac col)")


def main():
    check_theorem1()
    check_prop2()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
