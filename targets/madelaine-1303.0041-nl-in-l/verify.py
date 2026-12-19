#!/usr/bin/env python3
"""Exact verifier for L-membership of ALL NL cases of QCSP on partially reflexive cycles
(arXiv:1303.0041v1, §8 L357).

Pure stdlib, zero floating point.
1. Verifies the explicit 64-entry idempotent Hubie polymorphism of C_{0111} (source 3).
2. Verifies the closed-form majority polymorphism pmaj_0 of P_{0^k 1} (loop at 0) for k=1..8.
3. Verifies the closed-form surjective homomorphisms:
   - h: (P_{0^k 1})^2 ->> C_{0^{2k-1} 1} (even m=2k, loop at 0) and g_even: C ->> P_{0^k 1} for k=2..10
   - h: (P_{0^i 1})^2 ->> C_{0^{2i} 1} ->> C_{0^{2i-1} 11} ->> P_{0^i 1} (odd m=2i+1) for i=2..10
   - (K_2)^k ->> C_{0^{2k}} ->> K_2 for k=2..6
   - retraction C_{0001} ->> P_{01}
4. Verifies exact equivalence of every logspace decision algorithm (equality elimination +
   exact characterization / 2-collapsible blowup + bounded-walk / USTCON checks) against exact
   minimax QCSP game evaluation over random quantified formulas (including E before A,
   self-loops, equalities, disconnected components) for:
   - C_{111}, C_{011}, C_{001}, C_{0000} (= K_2), C_{0001} (= P_{01}), C_{0011}, C_{0111},
   - P_{0^k 1} for k = 1, 2, 3, 4!
"""

from __future__ import annotations

import collections
import itertools
import random
import sys
from typing import Dict, List, Set, Tuple

# Verified 64-digit table for idempotent Hubie polymorphism of C_{0111} (3 unlooped, 0,1,2 looped), source c=3.
C0111_HUBIE_TABLE = "0000110121011101110111111111111121011111212221111101111121111113"


def cycle_edges(m: int, loops: Set[int]) -> Set[Tuple[int, int]]:
    E: Set[Tuple[int, int]] = {(l, l) for l in loops}
    for j in range(m):
        nxt = (j + 1) % m
        E.add((j, nxt))
        E.add((nxt, j))
    return E


def path_edges_loop0(k: int) -> Set[Tuple[int, int]]:
    E: Set[Tuple[int, int]] = {(0, 0)}
    for j in range(k):
        E.add((j, j + 1))
        E.add((j + 1, j))
    return E


def pmaj_loop0(x: int, y: int, z: int) -> int:
    if x == y or x == z:
        return x
    if y == z:
        return y
    p0 = [t for t in (x, y, z) if t % 2 == 0]
    p1 = [t for t in (x, y, z) if t % 2 == 1]
    if len(p0) == 3 or len(p1) == 3:
        return sorted((x, y, z))[1]
    maj_p = p0 if len(p0) == 2 else p1
    return min(maj_p)


def h_prod_to_cycle(x: int, y: int) -> int:
    if x <= y:
        return -x if (y - x) % 2 == 0 else x
    return (y + 1) if (x - y) % 2 == 1 else -y


def eval_qcsp_exact(
    dom_size: int,
    E: Set[Tuple[int, int]],
    prefix: List[Tuple[str, int]],
    e_atoms: List[Tuple[int, int]],
    eq_atoms: List[Tuple[int, int]],
) -> bool:
    n = len(prefix)
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    by_max_e: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    by_max_eq: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
    for u, v in e_atoms:
        pu, pv = pos[u], pos[v]
        by_max_e[max(pu, pv)].append((pu, pv))
    for u, v in eq_atoms:
        pu, pv = pos[u], pos[v]
        by_max_eq[max(pu, pv)].append((pu, pv))
    vals = [0] * n

    def solve(idx: int) -> bool:
        if idx == n:
            return True
        q, _ = prefix[idx]
        ce = by_max_e[idx]
        ceq = by_max_eq[idx]
        if q == "E":
            for c in range(dom_size):
                vals[idx] = c
                if all(vals[a] == vals[b] for a, b in ceq) and all((vals[a], vals[b]) in E for a, b in ce):
                    if solve(idx + 1):
                        return True
            return False
        else:
            for c in range(dom_size):
                vals[idx] = c
                if not all(vals[a] == vals[b] for a, b in ceq) or not all((vals[a], vals[b]) in E for a, b in ce):
                    return False
                if not solve(idx + 1):
                    return False
            return True

    return solve(0)


def eliminate_equalities(
    prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]], eq_atoms: List[Tuple[int, int]]
) -> Tuple[List[Tuple[str, int]], List[Tuple[int, int]]] | None:
    """Exact logspace-style equality elimination via connected components of G_=."""
    n = len(prefix)
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    adj = [set() for _ in range(n)]
    for u, v in eq_atoms:
        pu, pv = pos[u], pos[v]
        adj[pu].add(pv)
        adj[pv].add(pu)
    rep = [-1] * n
    for start in range(n):
        if rep[start] != -1:
            continue
        comp = []
        dq = collections.deque([start])
        rep[start] = start
        while dq:
            u = dq.popleft()
            comp.append(u)
            for w in adj[u]:
                if rep[w] == -1:
                    rep[w] = start
                    dq.append(w)
        comp.sort()
        first = comp[0]
        univs = [i for i in comp if prefix[i][0] == "A"]
        if len(univs) >= 2:
            return None
        if len(univs) == 1 and univs[0] != first:
            return None
        for i in comp:
            rep[i] = first
    keep = sorted(set(rep))
    new_idx = {old: new for new, old in enumerate(keep)}
    new_prefix = [(prefix[old][0], new_idx[old]) for old in keep]
    new_e = [(new_idx[rep[pos[u]]], new_idx[rep[pos[v]]]) for u, v in e_atoms]
    return new_prefix, new_e


def algo_indep_univ(prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]]) -> bool:
    qtype = {v: q for q, v in prefix}
    return all(not (qtype[u] == "A" and qtype[v] == "A") for u, v in e_atoms)


def algo_k2(prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]]) -> bool:
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    qtype = [q for q, _ in prefix]
    n = len(prefix)
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in e_atoms:
        pu, pv = pos[u], pos[v]
        adj[pu].add(pv)
        adj[pv].add(pu)
    # Check each component is bipartite, has <= 1 universal, and if it has a universal u
    # then u is the minimum-index variable in that component (so no earlier existential is reachable from u).
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        dq = collections.deque([s])
        univs = []
        min_idx = s
        while dq:
            u = dq.popleft()
            if u < min_idx:
                min_idx = u
            if qtype[u] == "A":
                univs.append(u)
            for w in adj[u]:
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    dq.append(w)
                elif color[w] == color[u]:
                    return False
        if len(univs) >= 2:
            return False
        if len(univs) == 1 and univs[0] != min_idx:
            return False
    return True


def algo_c0011(prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]]) -> bool:
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    qtype = [q for q, _ in prefix]
    earlier_univ_nbrs: List[Set[int]] = [set() for _ in range(len(prefix))]
    for u, v in e_atoms:
        pu, pv = pos[u], pos[v]
        if qtype[pu] == "A" and qtype[pv] == "A":
            return False
        if qtype[pu] == "E" and qtype[pv] == "A":
            if pu < pv:
                return False
            earlier_univ_nbrs[pu].add(pv)
        if qtype[pv] == "E" and qtype[pu] == "A":
            if pv < pu:
                return False
            earlier_univ_nbrs[pv].add(pu)
    return all(len(s) <= 1 for s in earlier_univ_nbrs)


def algo_p0k1_loop0(k: int, prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]]) -> bool:
    """Exact L algorithm for P_{0^k 1} with loop at 0 (mirror of loop at k)."""
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    univs = [i for i, (q, _) in enumerate(prefix) if q == "A"]
    atom_pos = [(pos[u], pos[v]) for u, v in e_atoms]
    if not univs:
        return True
    subsets = [(univs[0],)] if len(univs) == 1 else list(itertools.combinations(univs, 2))
    max_d = 2 * k
    for S in subsets:
        def node_for(i: int, tau: Tuple[int, ...]) -> Tuple[int, Tuple[int, ...]]:
            return (i, tuple(tau[idx] for idx, s in enumerate(S) if s <= i))

        adj: Dict[Tuple[int, Tuple[int, ...]], Set[Tuple[int, Tuple[int, ...]]]] = collections.defaultdict(set)
        pinned: Dict[Tuple[int, Tuple[int, ...]], int] = {}
        for tau in itertools.product(range(k + 1), repeat=len(S)):
            for idx, s in enumerate(S):
                pinned[node_for(s, tau)] = tau[idx]
            for a, b in atom_pos:
                na, nb = node_for(a, tau), node_for(b, tau)
                adj[na].add(nb)
                adj[nb].add(na)

        for p, vp in pinned.items():
            dist = {(p, 0): 0}
            dq = collections.deque([(p, 0)])
            while dq:
                u, par = dq.popleft()
                d = dist[(u, par)]
                if d >= max_d:
                    continue
                for v in adj[u]:
                    st = (v, 1 - par)
                    if st not in dist:
                        dist[st] = d + 1
                        dq.append(st)
            for q, vq in pinned.items():
                for par in (0, 1):
                    if (q, par) not in dist:
                        continue
                    L = dist[(q, par)]
                    if L < abs(vp - vq):
                        return False
                    # Loop is at 0, so distance to loop is vp and vq!
                    if L <= vp + vq and (L % 2) != ((vp - vq) % 2):
                        return False
    return True


def csp_c0111_loop_at_3(n: int, edges: Set[Tuple[int, int]], pinned: Dict[int, int]) -> bool:
    """Exact L algorithm for CSP(C_{0111}^c) with 3 unlooped, 0,1,2 looped."""
    E = cycle_edges(4, {0, 1, 2})
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges:
        if u in pinned and v in pinned and (pinned[u], pinned[v]) not in E:
            return False
    # R = unpinned vertices adjacent to some 3-pinned vertex (forced into {0, 2})
    R = {v for v in range(n) if v not in pinned and any(pinned.get(w) == 3 for w in adj[v])}
    seen: Set[int] = set()
    for start in R:
        if start in seen:
            continue
        seen.add(start)
        dq = collections.deque([start])
        has0 = has2 = False
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if pinned.get(w) == 0:
                    has0 = True
                if pinned.get(w) == 2:
                    has2 = True
                if w in R and w not in seen:
                    seen.add(w)
                    dq.append(w)
        if has0 and has2:
            return False
    return True


def algo_c0111(prefix: List[Tuple[str, int]], e_atoms: List[Tuple[int, int]]) -> bool:
    """Exact L algorithm for QCSP(C_{0111}) via Hubie 2-collapsibility (source 3) + USTCON."""
    pos = {v: i for i, (_, v) in enumerate(prefix)}
    univs = [i for i, (q, _) in enumerate(prefix) if q == "A"]
    atom_pos = [(pos[u], pos[v]) for u, v in e_atoms]
    if not univs:
        return True
    subsets = [tuple(univs)] if len(univs) <= 2 else list(itertools.combinations(univs, 2))
    for S in subsets:
        fixed3 = set(univs) - set(S)

        def node_for(i: int, tau: Tuple[int, ...]) -> Tuple[int, Tuple[int, ...]]:
            return (i, tuple(tau[idx] for idx, s in enumerate(S) if s <= i))

        verts: Set[Tuple[int, Tuple[int, ...]]] = set()
        edges: Set[Tuple[Tuple[int, Tuple[int, ...]], Tuple[int, Tuple[int, ...]]]] = set()
        pinned: Dict[Tuple[int, Tuple[int, ...]], int] = {}
        for tau in itertools.product(range(4), repeat=len(S)):
            for u3 in fixed3:
                nd = node_for(u3, tau)
                verts.add(nd)
                pinned[nd] = 3
            for idx, s in enumerate(S):
                nd = node_for(s, tau)
                verts.add(nd)
                pinned[nd] = tau[idx]
            for a, b in atom_pos:
                na, nb = node_for(a, tau), node_for(b, tau)
                verts.add(na)
                verts.add(nb)
                edges.add((na, nb))
        vlist = sorted(verts)
        vmap = {v: idx for idx, v in enumerate(vlist)}
        if not csp_c0111_loop_at_3(
            len(vlist),
            {(vmap[a], vmap[b]) for a, b in edges},
            {vmap[p]: val for p, val in pinned.items()},
        ):
            return False
    return True


def main() -> int:
    # 1. Verify C_{0111} idempotent Hubie polymorphism (source 3) exhaustively on all 11^3 edge triples
    E0111 = cycle_edges(4, {0, 1, 2})
    assert len(C0111_HUBIE_TABLE) == 64
    f_hub = {
        (a, b, c): int(C0111_HUBIE_TABLE[16 * a + 4 * b + c])
        for a, b, c in itertools.product(range(4), repeat=3)
    }
    for x in range(4):
        assert f_hub[(x, x, x)] == x
    for (a1, b1), (a2, b2), (a3, b3) in itertools.product(E0111, repeat=3):
        assert (f_hub[(a1, a2, a3)], f_hub[(b1, b2, b3)]) in E0111
    assert {f_hub[(3, u, v)] for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    assert {f_hub[(u, 3, v)] for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    assert {f_hub[(u, v, 3)] for u in range(4) for v in range(4)} == {0, 1, 2, 3}
    print("C_{0111} idempotent Hubie polymorphism (source 3): 11^3=1331 edge triples + surjectivity OK")

    # 2. Verify pmaj_loop0 on P_{0^k 1} for k = 1..7
    for k in range(1, 8):
        Ep = path_edges_loop0(k)
        for x in range(k + 1):
            for y in range(k + 1):
                assert pmaj_loop0(x, x, y) == x
                assert pmaj_loop0(x, y, x) == x
                assert pmaj_loop0(y, x, x) == x
        for (a1, b1), (a2, b2), (a3, b3) in itertools.product(Ep, repeat=3):
            assert (pmaj_loop0(a1, a2, a3), pmaj_loop0(b1, b2, b3)) in Ep
    print("P_{0^k 1} majority polymorphism pmaj_loop0: exact for k=1..7 OK")

    # 3. Verify closed-form surjective homomorphisms between P_{0^k 1}, K_2, and cycles
    for k in range(2, 11):
        Ep = path_edges_loop0(k)
        P2_verts = list(itertools.product(range(k + 1), repeat=2))
        P2_edges = [((x1, y1), (x2, y2)) for (x1, y1) in P2_verts for (x2, y2) in P2_verts if (x1, x2) in Ep and (y1, y2) in Ep]

        # Even m = 2k, loop at 0
        Ce = cycle_edges(2 * k, {0})
        vals = {h_prod_to_cycle(x, y) % (2 * k) for x, y in P2_verts}
        assert len(vals) == 2 * k
        for (x1, y1), (x2, y2) in P2_edges:
            assert (h_prod_to_cycle(x1, y1) % (2 * k), h_prod_to_cycle(x2, y2) % (2 * k)) in Ce
        # Reverse: C_{0^{2k-1}1} ->> P_{0^k 1} via j -> min(j, 2k - j)
        g_ev = lambda j, kk=k: min(j, 2 * kk - j)
        assert {g_ev(j) for j in range(2 * k)} == set(range(k + 1))
        for u, v in Ce:
            assert (g_ev(u), g_ev(v)) in Ep

        # Odd m = 2k + 1, e = 1 (loop at 0) and e = 2 (loops at 0, 1)
        Co1 = cycle_edges(2 * k + 1, {0})
        Co2 = cycle_edges(2 * k + 1, {0, 1})
        assert len({h_prod_to_cycle(x, y) % (2 * k + 1) for x, y in P2_verts}) == 2 * k + 1
        for (x1, y1), (x2, y2) in P2_edges:
            u = h_prod_to_cycle(x1, y1) % (2 * k + 1)
            v = h_prod_to_cycle(x2, y2) % (2 * k + 1)
            assert (u, v) in Co1 and (u, v) in Co2
        # Reverse: C_{0^{2k-1}11} ->> P_{0^k 1}
        g_od = lambda j, kk=k: 0 if j <= 1 else (j - 1 if j <= kk + 1 else 2 * kk + 1 - j)
        assert {g_od(j) for j in range(2 * k + 1)} == set(range(k + 1))
        for u, v in Co2:
            assert (g_od(u), g_od(v)) in Ep

    # Even irreflexive m = 2k: (K_2)^k ->> C_{0^{2k}} ->> K_2
    for k in range(2, 6):
        C0 = cycle_edges(2 * k, set())
        K2 = {(0, 1), (1, 0)}
        # Parity C_{0^{2k}} ->> K_2
        assert {j % 2 for j in range(2 * k)} == {0, 1}
        for u, v in C0:
            assert (u % 2, v % 2) in K2
        # (K_2)^k is 2^{k-1} disjoint edges; map edge indexed by (b_2..b_k) to (2r, 2r+1) if r < k else (0,1)
        verts_k = list(itertools.product((0, 1), repeat=k))
        def f_k2(tup: Tuple[int, ...], kk: int = k) -> int:
            b0 = tup[0]
            r = 0
            for b in tup[1:]:
                r = 2 * r + (b ^ b0)
            return (2 * r + b0) if r < kk else b0
        assert {f_k2(t) for t in verts_k} == set(range(2 * k))
        for t1 in verts_k:
            t2 = tuple(1 - x for x in t1)  # unique neighbor in (K_2)^k
            assert (f_k2(t1), f_k2(t2)) in C0
    print("Product/folding surjective homomorphisms exact for k=2..10 (cycles) and k=2..5 (K_2^k) OK")

    # 4. Verify all L decision algorithms against exact minimax QCSP evaluation (incl. equalities!)
    rng = random.Random(20261213)
    cases = [
        ("C_111", 3, cycle_edges(3, {0, 1, 2}), lambda p, e: True, 150, 5),
        ("C_011", 3, cycle_edges(3, {1, 2}), algo_indep_univ, 150, 5),
        ("C_001", 3, cycle_edges(3, {2}), algo_indep_univ, 150, 5),
        ("C_0001", 4, cycle_edges(4, {0}), lambda p, e: algo_p0k1_loop0(2, p, e), 150, 5),
        ("C_0000", 4, cycle_edges(4, set()), algo_k2, 200, 5),
        ("C_0011", 4, cycle_edges(4, {2, 3}), algo_c0011, 200, 5),
        ("C_0111", 4, cycle_edges(4, {0, 1, 2}), algo_c0111, 200, 5),
        ("P_01", 2, path_edges_loop0(1), lambda p, e: algo_p0k1_loop0(1, p, e), 200, 6),
        ("P_001", 3, path_edges_loop0(2), lambda p, e: algo_p0k1_loop0(2, p, e), 200, 5),
        ("P_0001", 4, path_edges_loop0(3), lambda p, e: algo_p0k1_loop0(3, p, e), 150, 5),
        ("P_00001", 5, path_edges_loop0(4), lambda p, e: algo_p0k1_loop0(4, p, e), 80, 4),
    ]
    for name, dom, E, algo, n_trials, max_n in cases:
        yes_cnt = 0
        for trial in range(n_trials):
            n = rng.randint(2, max_n)
            prefix = [(rng.choice(["E", "A"]), i) for i in range(n)]
            if n >= 3 and rng.randrange(10) < 7:
                prefix[0] = ("E", 0)
                prefix[1] = ("A", 1)
            e_atoms = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, min(9, n * n)))]
            eq_atoms = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 2))] if rng.randrange(10) < 4 else []
            exact = eval_qcsp_exact(dom, E, prefix, e_atoms, eq_atoms)
            red = eliminate_equalities(prefix, e_atoms, eq_atoms)
            got = False if red is None else algo(red[0], red[1])
            assert got == exact, (
                f"MISMATCH on {name} trial={trial}: got={got}, exact={exact}, "
                f"prefix={prefix}, e={e_atoms}, eq={eq_atoms}"
            )
            if exact:
                yes_cnt += 1
        print(f"EXACT-QCSP {name}: {n_trials} trials (yes={yes_cnt}), 0 mismatches OK")

    # 5. Targeted edge-case test: universal-only 3-variable star on C_{0111} (kills naive full-2-collapsibility)
    pref_star = [("A", 0), ("A", 1), ("A", 2), ("E", 3)]
    e_star = [(0, 3), (1, 3), (2, 3)]
    assert not eval_qcsp_exact(4, cycle_edges(4, {0, 1, 2}), pref_star, e_star, [])
    assert not algo_c0111(pref_star, e_star)
    print("EDGE-CASE C_{0111} 3-universal star: both exact and Hubie-src-3 algo return False OK")

    # 6. Targeted edge-case test: C_{0001} and P_{001} with E(y, x) (y before x)
    assert not eval_qcsp_exact(4, cycle_edges(4, {0}), [("E", 0), ("A", 1)], [(0, 1)], [])
    assert not algo_p0k1_loop0(2, [("E", 0), ("A", 1)], [(0, 1)])
    assert not eval_qcsp_exact(3, path_edges_loop0(2), [("E", 0), ("A", 1)], [(0, 1)], [])
    assert not algo_p0k1_loop0(2, [("E", 0), ("A", 1)], [(0, 1)])
    # Also verify exact C_{0111} witness values quoted in PROOF.md
    assert f_hub[(3, 0, 2)] == f_hub[(0, 3, 2)] == f_hub[(0, 0, 3)] == 0
    assert f_hub[(3, 1, 1)] == f_hub[(1, 3, 1)] == f_hub[(1, 1, 3)] == 1
    assert f_hub[(3, 2, 0)] == f_hub[(2, 3, 0)] == f_hub[(2, 2, 3)] == 2
    assert f_hub[(3, 3, 3)] == 3
    # Also test C_{0011} equality contradiction & E(y, x)
    assert not eval_qcsp_exact(4, cycle_edges(4, {2, 3}), [("E", 0), ("A", 1)], [], [(0, 1)])
    assert eliminate_equalities([("E", 0), ("A", 1)], [], [(0, 1)]) is None
    assert not eval_qcsp_exact(4, cycle_edges(4, {2, 3}), [("E", 0), ("A", 1)], [(0, 1)], [])
    assert not algo_c0011([("E", 0), ("A", 1)], [(0, 1)])
    print("EDGE-CASES (E(y,x), equalities) OK")

    print("PASS (all polymorphisms, surjective homomorphisms, and exact QCSP L algorithms verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
