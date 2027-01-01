#!/usr/bin/env python3
"""Self-contained, zero-float verifier for the polynomial-time algorithm computing WCW(G)
on {C_4, C_6, C_7}-free simple graphs (Levit-Tankus, arXiv:0901.0858v4, Conjecture 1).

Uses strictly integer and exact fractions.Fraction arithmetic (no floats, no '/' operator
on ints/floats -- only Fraction(a, b) and '//').
"""

from __future__ import annotations

import random
import time
from collections import deque
from fractions import Fraction
from typing import Dict, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# Basic graph helpers (all exact integer sets/lists)
# ---------------------------------------------------------------------------

def make_adj(n: int, edges: List[Tuple[int, int]]) -> List[Set[int]]:
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, w in edges:
        if u == w:
            raise ValueError("self-loop")
        adj[u].add(w)
        adj[w].add(u)
    return adj


def closed_nbr(nodes: Set[int], adj: List[Set[int]]) -> Set[int]:
    out = set(nodes)
    for u in nodes:
        out |= adj[u]
    return out


def has_cycle_of_length(n: int, adj: List[Set[int]], target: int) -> bool:
    """Exact DFS check for a not-necessarily-induced simple cycle of length `target`."""
    for s in range(n):
        stack: List[Tuple[int, int, int]] = [(s, 1, 1 << s)]
        while stack:
            u, length, mask = stack.pop()
            if length == target:
                if s in adj[u]:
                    return True
                continue
            rem = target - length
            for w in adj[u]:
                if w > s and not ((mask >> w) & 1):
                    # Prune only by requiring w > s (canonical minimum vertex on cycle).
                    if rem >= 1:
                        stack.append((w, length + 1, mask | (1 << w)))
    return False


def is_c467_free(n: int, adj: List[Set[int]]) -> bool:
    return (
        not has_cycle_of_length(n, adj, 4)
        and not has_cycle_of_length(n, adj, 6)
        and not has_cycle_of_length(n, adj, 7)
    )


def greedy_mis_in(verts: Set[int], adj: List[Set[int]]) -> Set[int]:
    ind: Set[int] = set()
    for u in sorted(verts):
        if not (adj[u] & ind):
            ind.add(u)
    return ind


def is_mis(n: int, adj: List[Set[int]], cand: Set[int]) -> bool:
    for u in cand:
        if adj[u] & cand:
            return False
    return len(closed_nbr(cand, adj)) == n


# ---------------------------------------------------------------------------
# Exact rational linear algebra (zero-float RREF & nullspace basis)
# ---------------------------------------------------------------------------

def rref(mat: List[List[Fraction]], ncols: int) -> Tuple[List[List[Fraction]], List[int]]:
    m = [list(row) for row in mat if any(x != 0 for x in row)]
    nrows = len(m)
    pivots: List[int] = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x * Fraction(pv.denominator, pv.numerator) for x in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                factor = m[i][c]
                m[i] = [m[i][j] - factor * m[r][j] for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return m[:r], pivots


def nullspace_basis(ncols: int, eqs: List[List[Fraction]]) -> List[List[Fraction]]:
    if ncols == 0:
        return []
    red, pivots = rref(eqs, ncols)
    piv_set = set(pivots)
    basis: List[List[Fraction]] = []
    for free_col in range(ncols):
        if free_col in piv_set:
            continue
        vec = [Fraction(0)] * ncols
        vec[free_col] = Fraction(1)
        for row_idx, pcol in enumerate(pivots):
            vec[pcol] = -red[row_idx][free_col]
        basis.append(vec)
    return basis


def same_subspace(ncols: int, basis_a: List[List[Fraction]], basis_b: List[List[Fraction]]) -> bool:
    if len(basis_a) != len(basis_b):
        return False
    if not basis_a:
        return True
    red_a, _ = rref(basis_a, ncols)
    red_b, _ = rref(basis_b, ncols)
    return red_a == red_b


# ---------------------------------------------------------------------------
# Exact brute-force WCW(G) via Bron-Kerbosch on the complement graph
# ---------------------------------------------------------------------------

def popcount(x: int) -> int:
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def all_maximal_independent_sets(n: int, adj: List[Set[int]]) -> List[int]:
    if n == 0:
        return [0]
    full = (1 << n) - 1
    non_adj = [0] * n
    for u in range(n):
        mask = full ^ (1 << u)
        for w in adj[u]:
            mask ^= (1 << w)
        non_adj[u] = mask
    out: List[int] = []

    def bk(R: int, P: int, X: int) -> None:
        if P == 0 and X == 0:
            out.append(R)
            return
        # Pivot from P | X maximizing |P & non_adj[u]|
        px = P | X
        best_u = -1
        best_deg = -1
        tmp = px
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            deg = popcount(P & non_adj[u])
            if deg > best_deg:
                best_deg = deg
                best_u = u
        cands = P & ~non_adj[best_u]
        while cands:
            lsb = cands & -cands
            u = lsb.bit_length() - 1
            cands ^= lsb
            bk(R | lsb, P & non_adj[u], X & non_adj[u])
            P ^= lsb
            X |= lsb

    bk(0, full, 0)
    return out


def brute_wcw_basis(n: int, adj: List[Set[int]]) -> List[List[Fraction]]:
    if n == 0:
        return []
    mis = all_maximal_independent_sets(n, adj)
    base = mis[0]
    eqs: List[List[Fraction]] = []
    for m in mis[1:]:
        diff = m ^ base
        if diff == 0:
            continue
        row = [Fraction(0)] * n
        for u in range(n):
            if (m >> u) & 1:
                row[u] += 1
            if (base >> u) & 1:
                row[u] -= 1
        eqs.append(row)
    return nullspace_basis(n, eqs)


# ---------------------------------------------------------------------------
# Polynomial-time algorithm (Theorem generating1 flow + our decomposition)
# ---------------------------------------------------------------------------

def max_dom_is_flow(
    m1: Set[int],
    m2: Set[int],
    adj: List[Set[int]],
) -> Tuple[bool, Set[int]]:
    """Polynomial-time Ford-Fulkerson unit-capacity network from Levit-Tankus Theorem generating1.

    Precondition (asserted explicitly): every vertex in m2 has exactly 1 neighbor in m1,
    and every connected component of G[m2] has size <= 2.
    Returns (dominates_all_m1, independent_witness_in_m2).
    """
    if not m1:
        return True, set()
    if not m2:
        return False, set()
    for w in m2:
        nbrs_m1 = adj[w] & m1
        assert len(nbrs_m1) <= 1, "m2 vertex has >= 2 neighbors in m1 (C4 violation)"
    # Filter m2 to vertices having a neighbor in m1 (already true for M2(P)).
    m2_active = {w for w in m2 if adj[w] & m1}
    if not m2_active:
        return False, set()
    # Connected components of G[m2_active]
    comps: List[List[int]] = []
    seen: Set[int] = set()
    for u in sorted(m2_active):
        if u in seen:
            continue
        comp: List[int] = []
        q = deque([u])
        seen.add(u)
        while q:
            x = q.popleft()
            comp.append(x)
            for y in sorted(adj[x] & m2_active):
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        assert len(comp) <= 2, f"m2 component has size {len(comp)} > 2 (C4/C6/C7 violation)"
        comps.append(comp)

    # Build unit-capacity directed graph:
    # 0 = source, 1..len(m1) = m1, next len(m2_active) = m2, next len(comps) = a_i, last = sink
    m1_list = sorted(m1)
    m2_list = sorted(m2_active)
    m1_id = {u: 1 + i for i, u in enumerate(m1_list)}
    off2 = 1 + len(m1_list)
    m2_id = {w: off2 + i for i, w in enumerate(m2_list)}
    off_a = off2 + len(m2_list)
    sink = off_a + len(comps)
    total = sink + 1

    # Residual adjacency with unit capacities represented as sets of directed edges.
    res: List[Set[int]] = [set() for _ in range(total)]
    for u in m1_list:
        res[0].add(m1_id[u])
    for w in m2_list:
        for u in sorted(adj[w] & m1):
            res[m1_id[u]].add(m2_id[w])
    for ci, comp in enumerate(comps):
        aid = off_a + ci
        for w in comp:
            res[m2_id[w]].add(aid)
        res[aid].add(sink)

    # Ford-Fulkerson with BFS augmenting paths (each path increases flow by 1).
    flow = 0
    while True:
        parent = [-1] * total
        parent[0] = 0
        q = deque([0])
        while q and parent[sink] == -1:
            x = q.popleft()
            for y in res[x]:
                if parent[y] == -1:
                    parent[y] = x
                    q.append(y)
        if parent[sink] == -1:
            break
        cur = sink
        while cur != 0:
            prv = parent[cur]
            res[prv].remove(cur)
            res[cur].add(prv)
            cur = prv
        flow += 1

    # Vertices in m2 with positive flow are those w such that the edge (w -> a_i) was reversed.
    witness: Set[int] = set()
    for ci, comp in enumerate(comps):
        aid = off_a + ci
        used = [w for w in comp if m2_id[w] in res[aid]]
        assert len(used) <= 1, "flow violated component capacity 1"
        witness.update(used)
    for u in witness:
        assert not (adj[u] & witness), "witness not independent"
    return (flow == len(m1_list)), witness


def check_generating_star(
    v: int,
    by_set: Set[int],
    adj: List[Set[int]],
) -> Tuple[bool, Set[int]]:
    """Polynomial-time exact check whether B = ({v}, by_set) is generating in G."""
    if not by_set:
        return False, set()
    n1v = adj[v]
    if not (by_set <= n1v):
        return False, set()
    for y in by_set:
        if adj[y] & by_set:
            return False, set()
    n1_by = set()
    for y in by_set:
        n1_by |= adj[y]
    forb = {v} | n1v | n1_by
    m1_x = n1v - (by_set | n1_by)
    m1_y: Set[int] = set()
    for y in by_set:
        m1_y |= (adj[y] - (n1v | {v}))
    m2_x: Set[int] = set()
    for u in m1_x:
        m2_x |= (adj[u] - forb)
    m2_y: Set[int] = set()
    for z in m1_y:
        m2_y |= (adj[z] - (forb | m1_y))
    ok_x, sx = max_dom_is_flow(m1_x, m2_x, adj)
    if not ok_x:
        return False, set()
    ok_y, sy = max_dom_is_flow(m1_y, m2_y, adj)
    if not ok_y:
        return False, set()
    wit = sx | sy
    for w in wit:
        assert not (adj[w] & wit), "combined witness sx U sy not independent"
    return True, wit


def cand_witness(v: int, y: int, adj: List[Set[int]]) -> Tuple[bool, Set[int]]:
    """Decide whether y in D_cand(v) and return witness S_y in M2_cand(y) in polynomial time."""
    n1v = adj[v]
    m1_y = adj[y] - (n1v | {v})
    if not m1_y:
        return True, set()
    forb = {v} | n1v | m1_y
    m2_y: Set[int] = set()
    for z in m1_y:
        m2_y |= (adj[z] - forb)
    return max_dom_is_flow(m1_y, m2_y, adj)


def poly_wcw_system(n: int, adj: List[Set[int]]) -> Tuple[List[List[Fraction]], Dict[str, int]]:
    """Build the O(|V| + |E|)-row integer {-1,0,1} linear system defining WCW(G)."""
    eqs: List[List[Fraction]] = []
    stats = {"star_calls": 0, "cand_calls": 0, "h1": 0, "h2": 0, "h3": 0, "k2": 0}

    def add_eq(pos: List[int], neg: List[int]) -> None:
        row = [Fraction(0)] * n
        for u in pos:
            row[u] += 1
        for u in neg:
            row[u] -= 1
        if any(x != 0 for x in row):
            eqs.append(row)

    def add_star(v: int, by_set: Set[int]) -> bool:
        if not by_set:
            return False
        stats["star_calls"] += 1
        ok, _ = check_generating_star(v, by_set, adj)
        if ok:
            add_eq([v], sorted(by_set))
        return ok

    for v in range(n):
        n1v = adj[v]
        if not n1v:
            continue
        k1 = {y for y in n1v if not (adj[y] & n1v)}
        k2 = n1v - k1
        m1 = {y: adj[y] - (n1v | {v}) for y in n1v}

        d_cand: Set[int] = set()
        wit_map: Dict[int, Set[int]] = {}
        for y in sorted(n1v):
            stats["cand_calls"] += 1
            ok, sy = cand_witness(v, y, adj)
            if ok:
                d_cand.add(y)
                wit_map[y] = sy
        if not d_cand:
            continue

        # K2 components meeting d_cand
        k2_comps: List[List[int]] = []
        seen_k2: Set[int] = set()
        for t in sorted(k2):
            if t in seen_k2:
                continue
            comp = sorted({t} | (adj[t] & n1v))
            assert len(comp) == 2
            seen_k2.update(comp)
            c_in = [x for x in comp if x in d_cand]
            if c_in:
                k2_comps.append(c_in)
                stats["k2"] += 1

        # C5-graph H(v) on k1 & d_cand
        c_nodes = sorted(k1 & d_cand)
        c_adj: Dict[int, Set[int]] = {y: set() for y in c_nodes}
        for i in range(len(c_nodes)):
            y1 = c_nodes[i]
            for j in range(i + 1, len(c_nodes)):
                y2 = c_nodes[j]
                if any(adj[z1] & m1[y2] for z1 in m1[y1]):
                    c_adj[y1].add(y2)
                    c_adj[y2].add(y1)

        h1_nodes: List[int] = []
        h2_comps: List[List[int]] = []
        h3_comps: List[List[int]] = []
        seen_c: Set[int] = set()
        for s in c_nodes:
            if s in seen_c:
                continue
            comp = [s]
            seen_c.add(s)
            q = deque([s])
            while q:
                u = q.popleft()
                for w in sorted(c_adj[u]):
                    if w not in seen_c:
                        seen_c.add(w)
                        comp.append(w)
                        q.append(w)
            comp.sort()
            if len(comp) == 1:
                h1_nodes.append(comp[0])
                stats["h1"] += 1
            elif len(comp) == 2:
                h2_comps.append(comp)
                stats["h2"] += 1
                add_eq([comp[0]], [comp[1]])
            else:
                h3_comps.append(comp)
                stats["h3"] += 1
                for y in comp:
                    add_eq([y], [])

        def make_vr(comp_q: List[int], seed_y: Optional[int] = None) -> Set[int]:
            m1q: Set[int] = set()
            for u in comp_q:
                m1q |= m1[u]
            if seed_y is None:
                sr = greedy_mis_in(m1q, adj)
                return {u for u in comp_q if not (adj[u] & sr)}
            sy = wit_map[seed_y]
            forb_t = closed_nbr(sy | {seed_y}, adj)
            t_set = greedy_mis_in(m1q - forb_t, adj)
            sr = (sy & m1q) | t_set
            return {u for u in comp_q if not (adj[u] & sr)}

        non_h3: List[Tuple[str, List[int], Set[int]]] = []
        for c_in in k2_comps:
            non_h3.append(("k2", c_in, {c_in[0]}))
        for y in h1_nodes:
            non_h3.append(("h1", [y], {y}))
        for comp in h2_comps:
            non_h3.append(("h2", comp, {comp[0]}))

        v_h3: Set[int] = set()
        for comp_q in h3_comps:
            v_h3 |= make_vr(comp_q)
        b_canon = set(v_h3)
        for _, _, vp in non_h3:
            b_canon |= vp

        if b_canon:
            ok_canon = add_star(v, b_canon)
            assert ok_canon, f"B_canon unexpectedly not generating at v={v}, B_canon={b_canon}"
            for kind, comp, vp in non_h3:
                if kind == "k2" and len(comp) == 2:
                    ok_swap = add_star(v, (b_canon - vp) | {comp[1]})
                    assert ok_swap, f"K2 swap unexpectedly failed at v={v}"
                if kind == "h2":
                    ok_swap = add_star(v, (b_canon - vp) | {comp[1]})
                    assert ok_swap, f"H2 swap unexpectedly failed at v={v}"
                    add_star(v, b_canon | {comp[1]})
                rem = b_canon - vp
                if rem:
                    add_star(v, rem)
                else:
                    for comp_q in h3_comps:
                        for y in comp_q:
                            add_star(v, make_vr(comp_q, seed_y=y))
        else:
            for comp_q in h3_comps:
                for y in comp_q:
                    add_star(v, make_vr(comp_q, seed_y=y))

    return eqs, stats


def poly_wcw_basis(n: int, adj: List[Set[int]]) -> Tuple[List[List[Fraction]], Dict[str, int]]:
    eqs, stats = poly_wcw_system(n, adj)
    return nullspace_basis(n, eqs), stats


# ---------------------------------------------------------------------------
# Explicit verification of structural lemmas & MIS proofs
# ---------------------------------------------------------------------------

def verify_structural_and_mis_lemmas(n: int, adj: List[Set[int]]) -> Dict[str, int]:
    """Verify:
    - K1/K2 decoupling, pairwise disjoint M1, unique C5-edge, KST bound,
    - Non-Candidate Isolation m*(t) for every t in K1 \\ D_cand(v),
    - C5-Component Constancy 4-MIS construction (I1..I4) for every C5-edge in K1 & D_cand,
    - |V(H5)| >= 3 => w(y) = 0 MIS constructions (Case 1 induced P3; Case 2 C3 subcases).
    """
    counts = {"c5_edges": 0, "mstar": 0, "case1": 0, "case2_t0": 0, "case2_gg": 0, "case2_gb": 0, "case2_bb": 0}
    # Check 1-line KST bound: sum deg(v)*(deg(v)-1) <= n*(n-1)
    cherries = sum(len(adj[v]) * (len(adj[v]) - 1) for v in range(n))
    assert cherries <= n * (n - 1), "C4-free cherry bound failed"

    for v in range(n):
        n1v = adj[v]
        if not n1v:
            continue
        k1 = {y for y in n1v if not (adj[y] & n1v)}
        k2 = n1v - k1
        for t in k2:
            assert len(adj[t] & n1v) == 1, "K2 component > 2"
        m1 = {y: adj[y] - (n1v | {v}) for y in n1v}
        # Disjoint M1
        seen_m1: Set[int] = set()
        for y in n1v:
            assert not (seen_m1 & m1[y]), "M1 not disjoint"
            seen_m1 |= m1[y]
        # No edge from M1(K2) to M1(other)
        for t in k2:
            for y in n1v:
                if y != t:
                    for u in m1[t]:
                        assert not (adj[u] & m1[y]), "edge between M1(K2) and M1(other)"

        d_cand: Set[int] = set()
        wit_map: Dict[int, Set[int]] = {}
        for y in n1v:
            ok, sy = cand_witness(v, y, adj)
            if ok:
                d_cand.add(y)
                wit_map[y] = sy

        # Non-Candidate Isolation check for every t in K1 \ d_cand
        for t in k1 - d_cand:
            assert m1[t], "bare leaf must be in d_cand"
            other_m1_union: Set[int] = set()
            other_m2_union: Set[int] = set()
            for y in n1v:
                if y == t:
                    continue
                other_m1_union |= m1[y]
                forb_y = {v} | n1v | m1[y]
                for z in m1[y]:
                    other_m2_union |= (adj[z] - forb_y)
            found_mstar = False
            for zt in m1[t]:
                if not (adj[zt] & other_m1_union) and not (adj[zt] & other_m2_union):
                    found_mstar = True
                    break
            assert found_mstar, f"Non-Candidate Isolation failed at v={v}, t={t}"
            counts["mstar"] += 1

        # Unique C5-edge & Constancy 4-MIS proof
        c_nodes = sorted(k1 & d_cand)
        c_edge: Dict[Tuple[int, int], Tuple[int, int]] = {}
        c_adj: Dict[int, Set[int]] = {y: set() for y in c_nodes}
        for i in range(len(c_nodes)):
            y1 = c_nodes[i]
            for j in range(i + 1, len(c_nodes)):
                y2 = c_nodes[j]
                pairs = [(z1, z2) for z1 in m1[y1] for z2 in (adj[z1] & m1[y2])]
                assert len(pairs) <= 1, "multiple C5 edges between y1 and y2"
                if pairs:
                    z1, z2 = pairs[0]
                    c_edge[(y1, y2)] = (z1, z2)
                    c_edge[(y2, y1)] = (z2, z1)
                    c_adj[y1].add(y2)
                    c_adj[y2].add(y1)
                    counts["c5_edges"] += 1
                    s1p = {s for s in wit_map[y1] if z1 not in adj[s]}
                    s2p = {s for s in wit_map[y2] if z2 not in adj[s]}
                    s12 = s1p | s2p
                    bad_m1: Set[int] = set()
                    for t in k2:
                        bad_m1 |= m1[t]
                    m_bad = greedy_mis_in(bad_m1, adj)
                    other_m1: Set[int] = set()
                    for t in k1:
                        if t not in (y1, y2):
                            other_m1 |= m1[t]
                    m_other = greedy_mis_in(other_m1 - closed_nbr(s12 | m_bad, adj), adj)
                    w0 = s12 | m_bad | m_other
                    t0 = greedy_mis_in(
                        {t for t in n1v if t not in (y1, y2) and not (adj[t] & w0)},
                        adj,
                    )
                    u12 = greedy_mis_in(
                        set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, z2}, adj),
                        adj,
                    )
                    u34 = greedy_mis_in(
                        set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, z1}, adj),
                        adj,
                    )
                    assert is_mis(n, adj, u12 | w0 | {v, z2})
                    assert is_mis(n, adj, u12 | w0 | t0 | {y1, z2})
                    assert is_mis(n, adj, u34 | w0 | {v, z1})
                    assert is_mis(n, adj, u34 | w0 | t0 | {y2, z1})

        # |V(H5)| >= 3 => w(y) = 0 MIS proofs
        n2v: Set[int] = set()
        for t in n1v:
            n2v |= m1[t]
        n3v = {x for x in range(n) if x != v and x not in n1v and x not in n2v and (adj[x] & n2v)}
        for y2 in c_nodes:
            nbrs = sorted(c_adj[y2])
            if len(nbrs) < 2:
                continue
            y1, y3 = nbrs[0], nbrs[1]
            z1, z2 = c_edge[(y1, y2)]
            z3, z4 = c_edge[(y2, y3)]
            assert z2 != z3 and z3 not in adj[z2] and z4 not in adj[z1]
            s1, s2, s3 = wit_map[y1], wit_map[y2], wit_map[y3]
            bad_m1 = set()
            for t in k2:
                bad_m1 |= m1[t]
            m_bad = greedy_mis_in(bad_m1, adj)
            other_m1 = set()
            for t in k1:
                if t not in (y1, y2, y3):
                    other_m1 |= m1[t]
            if y3 not in c_adj[y1]:
                s1p = {s for s in s1 if z1 not in adj[s]}
                s2pp = {s for s in s2 if z2 not in adj[s] and z3 not in adj[s]}
                s3p = {s for s in s3 if z4 not in adj[s]}
                s123 = s1p | s2pp | s3p
                m_other = greedy_mis_in(other_m1 - closed_nbr(s123 | m_bad, adj), adj)
                w0 = s123 | m_bad | m_other
                t0 = greedy_mis_in(
                    {t for t in n1v if t not in (y1, y2, y3) and not (adj[t] & w0)},
                    adj,
                )
                ua = greedy_mis_in(
                    set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, y3, z1, z4}, adj),
                    adj,
                )
                ub = greedy_mis_in(
                    set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, y3, z2, z3}, adj),
                    adj,
                )
                assert is_mis(n, adj, ua | w0 | {v, z1, z4})
                assert is_mis(n, adj, ua | w0 | t0 | {y2, z1, z4})
                assert is_mis(n, adj, ub | w0 | {v, z2, z3})
                assert is_mis(n, adj, ub | w0 | t0 | {y1, y3, z2, z3})
                counts["case1"] += 1
            else:
                z5, z6 = c_edge[(y3, y1)]
                # Induced 3K2 check
                six = [z1, z2, z3, z4, z5, z6]
                assert len(set(six)) == 6
                allowed_e = {(z1, z2), (z2, z1), (z3, z4), (z4, z3), (z5, z6), (z6, z5)}
                for a in six:
                    for b in six:
                        if a != b:
                            assert ((a, b) in allowed_e) == (b in adj[a])
                s1pp = {s for s in s1 if z1 not in adj[s] and z6 not in adj[s]}
                s2pp = {s for s in s2 if z2 not in adj[s] and z3 not in adj[s]}
                s3pp = {s for s in s3 if z4 not in adj[s] and z5 not in adj[s]}
                s123 = s1pp | s2pp | s3pp
                m_other = greedy_mis_in(other_m1 - closed_nbr(s123 | m_bad, adj), adj)
                w0 = s123 | m_bad | m_other
                t0 = greedy_mis_in(
                    {t for t in n1v if t not in (y1, y2, y3) and not (adj[t] & w0)},
                    adj,
                )
                if t0:
                    ua = greedy_mis_in(
                        set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, y3, z1, z3, z5}, adj),
                        adj,
                    )
                    ub = greedy_mis_in(
                        set(range(n)) - closed_nbr(w0 | t0 | {v, y1, y2, y3, z1, z4, z5}, adj),
                        adj,
                    )
                    assert is_mis(n, adj, ua | w0 | {v, z1, z3, z5})
                    assert is_mis(n, adj, ua | w0 | t0 | {z1, z3, z5})
                    assert is_mis(n, adj, ub | w0 | {v, z1, z4, z5})
                    assert is_mis(n, adj, ub | w0 | t0 | {y2, z1, z4, z5})
                    counts["case2_t0"] += 1
                else:
                    gn = {
                        z1: (adj[z1] & n3v) - closed_nbr(s1pp, adj),
                        z2: (adj[z2] & n3v) - closed_nbr(s2pp, adj),
                        z3: (adj[z3] & n3v) - closed_nbr(s2pp, adj),
                        z4: (adj[z4] & n3v) - closed_nbr(s3pp, adj),
                        z5: (adj[z5] & n3v) - closed_nbr(s3pp, adj),
                        z6: (adj[z6] & n3v) - closed_nbr(s1pp, adj),
                    }
                    edges3 = [
                        (z1, z2, y1, y2, y3, z3, z4, z5, z6),
                        (z3, z4, y2, y3, y1, z5, z6, z1, z2),
                        (z5, z6, y3, y1, y2, z1, z2, z3, z4),
                    ]
                    gg = [x for x in edges3 if gn[x[0]] and gn[x[1]]]
                    gb = [x for x in edges3 if bool(gn[x[0]]) != bool(gn[x[1]])]
                    if gg:
                        za, zb, ya, yb, yc, zc, zd, ze, zf = gg[0]
                        a1 = min(gn[za])
                        a2 = min(gn[zb])
                        a12 = {a1, a2}
                        u_set = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | a12 | {v, ya, yb, yc, zd, ze}, adj),
                            adj,
                        )
                        assert is_mis(n, adj, u_set | w0 | a12 | {v, zd, ze})
                        assert is_mis(n, adj, u_set | w0 | a12 | {ya, yb, zd, ze})
                        counts["case2_gg"] += 1
                    elif gb:
                        za, zb, ya, yb, yc, zc, zd, ze, zf = gb[0]
                        if not gn[za]:
                            za, zb, ya, yb, zc, zd, ze, zf = zb, za, yb, ya, zf, ze, zd, zc
                        a1 = min(gn[za])
                        u1 = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | {a1, ya, yb, zd, ze}, adj),
                            adj,
                        )
                        u2 = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | {a1, v, yb, zd, zf, zb}, adj),
                            adj,
                        )
                        assert is_mis(n, adj, u1 | w0 | {a1, ya, zd, ze, yb})
                        assert is_mis(n, adj, u1 | w0 | {a1, ya, zd, ze, zb})
                        assert is_mis(n, adj, u2 | w0 | {a1, zd, zf, yb})
                        assert is_mis(n, adj, u2 | w0 | {a1, zd, zf, v, zb})
                        counts["case2_gb"] += 1
                    else:
                        u1 = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | {v, y1, y2, y3, z1, z6}, adj),
                            adj,
                        )
                        u2 = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | {v, y1, y2, z1, z4, z5}, adj),
                            adj,
                        )
                        u3 = greedy_mis_in(
                            set(range(n)) - closed_nbr(w0 | {v, y1, y3, z6, z2, z3}, adj),
                            adj,
                        )
                        assert is_mis(n, adj, u1 | w0 | {y1, y2, y3})
                        assert is_mis(n, adj, u1 | w0 | {z1, z6, y2, y3})
                        assert is_mis(n, adj, u2 | w0 | {y1, y2, z4, z5})
                        assert is_mis(n, adj, u2 | w0 | {z1, y2, z4, z5})
                        assert is_mis(n, adj, u3 | w0 | {y1, y3, z2, z3})
                        assert is_mis(n, adj, u3 | w0 | {z6, y3, z2, z3})
                        counts["case2_bb"] += 1
    return counts


# ---------------------------------------------------------------------------
# Graph builders
# ---------------------------------------------------------------------------

def build_g_of_h(nh: int, eh: List[Tuple[int, int]]) -> Tuple[int, List[Tuple[int, int]]]:
    n = 1 + nh
    edges = [(0, 1 + u) for u in range(nh)]
    for u, w in eh:
        a, b = n, n + 1
        n += 2
        edges.extend([(1 + u, a), (a, b), (b, 1 + w)])
    return n, edges


def add_counts(dst: Dict[str, int], src: Dict[str, int]) -> None:
    for k, val in src.items():
        dst[k] = dst.get(k, 0) + val


def main() -> None:
    t_start_ns = time.monotonic_ns()

    # Check 1: Canonical edge cases, disconnected graphs, G(H), G(C4)+C5 (V_r == empty!), monsters
    named: List[Tuple[str, int, List[Tuple[int, int]]]] = [
        ("empty_0", 0, []),
        ("K1", 1, []),
        ("2K1", 2, []),
        ("K2", 2, [(0, 1)]),
        ("K3", 3, [(0, 1), (1, 2), (2, 0)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("C5+leaf(0)", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)]),
        ("C5+leaf(1)", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5)]),
        ("C5+leaf(2)", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5)]),
        ("C5+leaf(2,3)", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5), (3, 6)]),
        ("C5+leaf(2,0)", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5), (0, 6)]),
        ("C5+leaf(4,0)", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (4, 5), (0, 6)]),
        ("2xC5", 9, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7), (7, 8), (8, 0)]),
        ("2xC5+leaf(2,3)", 11, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7), (7, 8), (8, 0), (2, 9), (3, 10)]),
        ("2xC5+K2+leaf", 12, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7), (7, 8), (8, 0), (0, 9), (0, 10), (9, 10), (9, 11)]),
        ("disconnected_C5_K2_K1", 8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 6)]),
        ("C8", 8, [(i, (i + 1) % 8) for i in range(8)]),
        ("C9", 9, [(i, (i + 1) % 9) for i in range(9)]),
        ("G(P3)", *build_g_of_h(3, [(0, 1), (1, 2)])),
        ("G(P3)+leaf(0)", 9, build_g_of_h(3, [(0, 1), (1, 2)])[1] + [(0, 8)]),
        ("G(P3)+leaf(1)", 9, build_g_of_h(3, [(0, 1), (1, 2)])[1] + [(1, 8)]),
        ("G(P3)+free_K2", 14, build_g_of_h(3, [(0, 1), (1, 2)])[1] + [(0, 8), (0, 9), (8, 9), (8, 10), (9, 11), (10, 12), (11, 13)]),
        ("G(P3)+free_C5", 12, build_g_of_h(3, [(0, 1), (1, 2)])[1] + [(0, 8), (8, 9), (9, 10), (10, 11), (11, 0)]),
        ("G(P4)", *build_g_of_h(4, [(0, 1), (1, 2), (2, 3)])),
        ("G(K13)", *build_g_of_h(4, [(0, 1), (0, 2), (0, 3)])),
        ("G(C3)", *build_g_of_h(3, [(0, 1), (1, 2), (2, 0)])),
        ("G(C3)+leaf(0)", 11, build_g_of_h(3, [(0, 1), (1, 2), (2, 0)])[1] + [(0, 10)]),
        ("G(C4)", *build_g_of_h(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
        ("G(C4)+leaf(0)", 14, build_g_of_h(4, [(0, 1), (1, 2), (2, 3), (3, 0)])[1] + [(0, 13)]),
        ("G(C4)+C5_rem_empty", 17, build_g_of_h(4, [(0, 1), (1, 2), (2, 3), (3, 0)])[1] + [(0, 13), (13, 14), (14, 15), (15, 16), (16, 0)]),
        ("G(C4)+K2_rem_empty", 15, build_g_of_h(4, [(0, 1), (1, 2), (2, 3), (3, 0)])[1] + [(0, 13), (0, 14), (13, 14)]),
        ("G(C5)", *build_g_of_h(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])),
        ("monster_M1", 10, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5), (4, 6), (0, 7), (7, 8), (7, 9), (9, 5)]),
        ("monster_M12", 11, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5), (4, 10), (0, 6), (6, 7), (6, 8), (8, 5), (6, 9), (9, 10)]),
        ("monster_M23_2h2_bridge", 16, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5), (4, 6), (0, 7), (7, 8), (7, 9), (9, 5), (0, 10), (10, 11), (11, 12), (12, 13), (13, 0), (10, 14), (7, 15), (15, 14)]),
    ]
    # Add all 16 non-isomorphic leaf patterns on G(C3)
    gc3_n, gc3_e = build_g_of_h(3, [(0, 1), (1, 2), (2, 0)])
    seen_pat: Set[Tuple[int, ...]] = set()
    for mask in range(64):
        bits = tuple((mask >> i) & 1 for i in range(6))
        forms = []
        for sh in (0, 2, 4):
            b1 = tuple(bits[(i + sh) % 6] for i in range(6))
            forms.append(b1)
            forms.append(tuple(reversed(b1)))
        canon = min(forms)
        if canon in seen_pat:
            continue
        seen_pat.add(canon)
        ne = list(gc3_e)
        nn = gc3_n
        for i in range(6):
            if bits[i]:
                ne.append((4 + i, nn))
                nn += 1
        named.append((f"G(C3)_leaves_{''.join(str(x) for x in canon)}", nn, ne))

    # Also test G(C3) with M2-K2 components (covering K2-in-M2 Non-Candidate Isolation!)
    named.append((
        "G(C3)+noncand_K2_in_M2",
        14,
        gc3_e + [(0, 10), (10, 11), (11, 12), (11, 13), (12, 13)],
    ))

    lemma_totals: Dict[str, int] = {}
    for name, n, edges in named:
        adj = make_adj(n, edges)
        assert is_c467_free(n, adj), f"Named graph {name} not C4/C6/C7-free!"
        lt = verify_structural_and_mis_lemmas(n, adj)
        add_counts(lemma_totals, lt)
        pb, _ = poly_wcw_basis(n, adj)
        bb = brute_wcw_basis(n, adj)
        assert same_subspace(n, pb, bb), f"MISMATCH on {name}: poly_dim={len(pb)} brute_dim={len(bb)}"
    print(f"[CHECK 1 PASS] {len(named)}/{len(named)} named/monster/G(C3)-leaf/rem-empty graphs exact match")

    # Check 2: Check K1^bad Non-Candidate Isolation Case (2) (M2 K2 blocking domination!)
    # v=0, t=1, z1=2, z2=3, a=4, b=5, a-b, a-2, b-3, plus C5 0-6-7-8-9-0!
    k1bad_case2 = [(0, 1), (1, 2), (1, 3), (2, 4), (3, 5), (4, 5), (0, 6), (6, 7), (7, 8), (8, 9), (9, 0)]
    adj_k2 = make_adj(10, k1bad_case2)
    assert is_c467_free(10, adj_k2)
    lt_k2 = verify_structural_and_mis_lemmas(10, adj_k2)
    assert lt_k2["mstar"] >= 1
    assert same_subspace(10, poly_wcw_basis(10, adj_k2)[0], brute_wcw_basis(10, adj_k2))
    # Also test M2 K2 blocking t=1 WITH a C5-edge from 1 to 6!
    k1bad_case2_c5 = k1bad_case2 + [(1, 10), (10, 11), (11, 6)]
    adj_k2b = make_adj(12, k1bad_case2_c5)
    assert is_c467_free(12, adj_k2b)
    lt_k2b = verify_structural_and_mis_lemmas(12, adj_k2b)
    assert lt_k2b["mstar"] >= 1
    assert same_subspace(12, poly_wcw_basis(12, adj_k2b)[0], brute_wcw_basis(12, adj_k2b))
    add_counts(lemma_totals, lt_k2)
    add_counts(lemma_totals, lt_k2b)
    print("[CHECK 2 PASS] Non-Candidate Isolation M2-K2 obstruction cases exact match")

    # Check 3: Exhaustive check on ALL labeled {C4, C6, C7}-free graphs on n <= 6 (2^15 = 32768 graphs? Fast!)
    n_ex = 6
    pairs6 = [(i, j) for i in range(n_ex) for j in range(i + 1, n_ex)]
    ex_count = 0
    for mask in range(1 << len(pairs6)):
        # Quick edge-count pruning: C4-free bound on n=6 is floor(6*(1+sqrt(21))/4) = 8.
        if popcount(mask) > 8:
            continue
        edges = [pairs6[idx] for idx in range(len(pairs6)) if (mask >> idx) & 1]
        adj = make_adj(n_ex, edges)
        if not is_c467_free(n_ex, adj):
            continue
        ex_count += 1
        pb, _ = poly_wcw_basis(n_ex, adj)
        bb = brute_wcw_basis(n_ex, adj)
        assert same_subspace(n_ex, pb, bb), f"Exhaustive n=6 mismatch: {edges}"
    print(f"[CHECK 3 PASS] Exhaustive all {ex_count} labeled {{C4,C6,C7}}-free graphs on n=6 exact match")

    # Check 4: Random stress test (2000 graphs, n <= 13, 6 diverse generation modes incl. G(P3), G(C3), K2, C5, disconnected)
    rng = random.Random(20261231)
    rand_tested = 0
    for trial in range(2000):
        mode = trial % 6
        if mode == 0:
            n, edges = 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
        elif mode == 1:
            n, edges = build_g_of_h(3, [(0, 1), (1, 2)])
        elif mode == 2:
            n, edges = build_g_of_h(3, [(0, 1), (1, 2), (2, 0)])
        elif mode == 3:
            n, edges = 9, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7), (7, 8), (8, 0)]
        elif mode == 4:
            n, edges = 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (0, 6), (5, 6)]
        else:
            n, edges = 1, []
        e_set: Set[Tuple[int, int]] = {(min(u, w), max(u, w)) for u, w in edges}
        target_n = min(13, max(n, rng.randint(5, 13)))
        while n < target_n:
            if rng.randrange(100) < 8:
                # Add disconnected vertex to test disconnected graphs
                n += 1
                continue
            u = rng.randrange(n)
            e_set.add((u, n))
            n += 1
            op = rng.randrange(100)
            if op < 35:
                u2 = rng.randrange(n - 1)
                if u2 != u:
                    key = (min(u2, n - 1), max(u2, n - 1))
                    e_set.add(key)
                    if not is_c467_free(n, make_adj(n, list(e_set))):
                        e_set.remove(key)
            elif op < 50 and n + 1 <= target_n:
                e_set.add((n - 1, n))
                n += 1
        # Try 0..2 random chords
        for _ in range(rng.randint(0, 2)):
            if n >= 2:
                u, w = rng.sample(range(n), 2)
                key = (min(u, w), max(u, w))
                if key not in e_set:
                    e_set.add(key)
                    if not is_c467_free(n, make_adj(n, list(e_set))):
                        e_set.remove(key)
        el = sorted(e_set)
        adj = make_adj(n, el)
        assert is_c467_free(n, adj)
        lt = verify_structural_and_mis_lemmas(n, adj)
        add_counts(lemma_totals, lt)
        pb, _ = poly_wcw_basis(n, adj)
        bb = brute_wcw_basis(n, adj)
        assert same_subspace(n, pb, bb), f"Random mismatch trial={trial} n={n} edges={el}"
        rand_tested += 1
    print(f"[CHECK 4 PASS] {rand_tested}/{rand_tested} random graphs (6 modes, n<=13) exact match")
    print(f"  Lemma MIS-construction totals: {lemma_totals}")

    # Check 5: Verify exact basis matches lemma equations on concrete graphs with w(y)!=0 and |H5|>=3
    # (a) C5+leaf(0): dim 2, w(1)=w(4)=w(0)-w(5)
    adj_c5l = make_adj(6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)])
    pb_c5l, _ = poly_wcw_basis(6, adj_c5l)
    assert len(pb_c5l) == 2
    for vec in pb_c5l:
        assert vec[1] == vec[4] == vec[0] - vec[5]
    # (b) C5+leaf(1): dim 2, 1 not in D_cand(0), w(1)!=w(4) witness exists
    adj_c5l1 = make_adj(6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 5)])
    pb_c5l1, _ = poly_wcw_basis(6, adj_c5l1)
    assert len(pb_c5l1) == 2 and any(vec[1] != vec[4] for vec in pb_c5l1)
    # (c) G(C3)+leaf(0): dim 1, w(1)=w(2)=w(3)=0, w(0)=w(10)
    adj_gc3l = make_adj(11, gc3_e + [(0, 10)])
    pb_gc3l, _ = poly_wcw_basis(11, adj_gc3l)
    assert len(pb_gc3l) == 1 and pb_gc3l[0][1] == pb_gc3l[0][2] == pb_gc3l[0][3] == 0 and pb_gc3l[0][0] == pb_gc3l[0][10] != 0
    print("[CHECK 5 PASS] Explicit basis equations verified on C5+leaf(0), C5+leaf(1), G(C3)+leaf(0)")

    # Check 6: Scalability & MIS-orthogonality check on larger graphs (n = 26..40)
    large_cases: List[Tuple[str, int, List[Tuple[int, int]]]] = []
    # G(C10) + leaves on 0 and half of z's
    gn10, ge10 = build_g_of_h(10, [(i, (i + 1) % 10) for i in range(10)])
    large_cases.append(("G(C10)+leaf(0)", gn10 + 1, ge10 + [(0, gn10)]))
    # 7 disjoint C5s sharing v=0 (n=29) + leaf on 0 (n=30) + K2 on 0 (n=32)
    e7: List[Tuple[int, int]] = []
    cur = 1
    for _ in range(7):
        a, b, c, d = cur, cur + 1, cur + 2, cur + 3
        cur += 4
        e7.extend([(0, a), (a, b), (b, c), (c, d), (d, 0)])
    e7.extend([(0, cur), (0, cur + 1), (0, cur + 2), (cur + 1, cur + 2)])
    large_cases.append(("7xC5+leaf+K2", cur + 3, e7))
    # Random C4/C6/C7-free graph on n=35
    lrng = random.Random(424242)
    ln = 5
    le_set: Set[Tuple[int, int]] = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)}
    while ln < 35:
        u = lrng.randrange(ln)
        le_set.add((u, ln))
        ln += 1
        if ln + 3 <= 35 and lrng.randrange(100) < 25:
            # Attach a C5 sharing u
            a, b, c, d = ln, ln + 1, ln + 2, ln + 3
            ln += 4
            le_set.update([(u, a), (a, b), (b, c), (c, d), (d, u)])
    large_cases.append(("rand_n35_c5rich", ln, sorted(le_set)))
    # Random C4/C6/C7-free graph on n=40 (with extra chords checked)
    ln2 = 1
    le2: Set[Tuple[int, int]] = set()
    while ln2 < 40:
        u = lrng.randrange(ln2)
        le2.add((u, ln2))
        ln2 += 1
        if lrng.randrange(100) < 30 and ln2 >= 4:
            w = lrng.randrange(ln2 - 1)
            if w != u:
                key = (min(w, ln2 - 1), max(w, ln2 - 1))
                if key not in le2:
                    le2.add(key)
                    if not is_c467_free(ln2, make_adj(ln2, list(le2))):
                        le2.remove(key)
    large_cases.append(("rand_n40_chords", ln2, sorted(le2)))

    for name, n, edges in large_cases:
        adj = make_adj(n, edges)
        assert is_c467_free(n, adj), f"Large case {name} not C4/C6/C7-free!"
        eqs, stats = poly_wcw_system(n, adj)
        assert len(eqs) <= n + 10 * len(edges), "row bound exceeded"
        basis = nullspace_basis(n, eqs)
        # Verify every basis vector assigns identical weight to 200 random MISs
        if basis:
            verts = list(range(n))
            ref_mis = greedy_mis_in(set(verts), adj)
            ref_w = [sum(vec[u] for u in ref_mis) for vec in basis]
            for _ in range(200):
                lrng.shuffle(verts)
                ind: Set[int] = set()
                for u in verts:
                    if not (adj[u] & ind):
                        ind.add(u)
                for bi, vec in enumerate(basis):
                    assert sum(vec[u] for u in ind) == ref_w[bi], f"Orthogonality failed on {name}"
        print(f"  Large {name:18s}: n={n:2d} m={len(edges):2d} eqs={len(eqs):3d} dim={len(basis):2d} stats={stats}")
    elapsed_ms = (time.monotonic_ns() - t_start_ns) // 1000000
    print(f"[CHECK 6 PASS] Scalability & 200-MIS orthogonality verified (elapsed {elapsed_ms} ms)")


if __name__ == "__main__":
    main()
