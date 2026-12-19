"""Independent from-scratch exact-arithmetic verifier for Gutin-Kim (arXiv:0805.3901v3 §3):
Exact optimality of the XP-gadget among all P-gadgets (with K_4 caveat at z=4, Y=empty).

Written directly from main.tex §3 and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division: pure Python int + z3.
"""

from __future__ import annotations

import itertools
import random
from typing import Dict, List, Sequence, Set, Tuple

import z3


def has_pm_mask(n: int, edges: Sequence[Tuple[int, int]], keep_mask: int) -> bool:
    """Exact bitmask DP for whether induced subgraph on keep_mask has a perfect matching."""
    if keep_mask.bit_count() % 2 == 1:
        return False
    if keep_mask == 0:
        return True
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    memo: Dict[int, bool] = {0: True}

    def dfs(m: int) -> bool:
        if m in memo:
            return memo[m]
        lsb = m & -m
        u = lsb.bit_length() - 1
        rest = m ^ lsb
        nbrs = adj[u] & rest
        while nbrs:
            lb = nbrs & -nbrs
            v = lb.bit_length() - 1
            nbrs ^= lb
            if dfs(rest ^ lb):
                memo[m] = True
                return True
        memo[m] = False
        return False

    return dfs(keep_mask)


def is_p_gadget(n: int, z: int, edges: Sequence[Tuple[int, int]]) -> bool:
    full = (1 << n) - 1
    # P2
    if not has_pm_mask(n, edges, full):
        return False
    # P3
    for p, q in itertools.combinations(range(z), 2):
        rem = full ^ (1 << p) ^ (1 << q)
        if rem != 0 and not has_pm_mask(n, edges, rem):
            return False
    # P4
    for r in range(3, z + 1):
        for L in itertools.combinations(range(z), r):
            lmask = 0
            for v in L:
                lmask |= 1 << v
            rem = full ^ lmask
            if rem != 0 and has_pm_mask(n, edges, rem):
                return False
    return True


def build_xp(z: int) -> Tuple[int, List[Tuple[int, int]]]:
    # X = 0..z-1, Y = z..2z-3 (matching x_1=0, x_z=z-1, x_j=j-1, y_j=z+j-2 for j=2..z-1)
    n = 2 * z - 2
    edges = [(0, z - 1)]
    for idx in range(z - 2):
        xj = 1 + idx
        yj = z + idx
        edges.extend([(xj, yj), (0, yj), (z - 1, yj)])
    assert len(edges) == 3 * z - 5
    return n, edges


def test_xp_gadgets() -> None:
    for z in range(2, 10):
        n, edges = build_xp(z)
        assert is_p_gadget(n, z, edges), z
    print("  [OK] XP_z satisfies P1-P4 for all z=2..9 (|V|=2z-2, |E|=3z-5)")


def test_small_exhaustive_and_z3() -> None:
    # z = 2, n = 2: edge needed
    assert not is_p_gadget(2, 2, [])
    assert is_p_gadget(2, 2, [(0, 1)])
    # z = 3, n = 4: all graphs with <= 3 edges fail
    all_e4 = list(itertools.combinations(range(4), 2))
    for k in range(4):
        for edges in itertools.combinations(all_e4, k):
            assert not is_p_gadget(4, 3, edges)
    # z = 4, n = 4: ONLY K_4 (all 6 edges) satisfies P1-P4 literally!
    for k in range(7):
        for edges in itertools.combinations(all_e4, k):
            ok = is_p_gadget(4, 4, edges)
            assert ok == (k == 6), (edges, ok)
    # z = 4, n = 6, |E| <= 6: UNSAT via Z3 encoding of P2-P4 (using exact PM choices!)
    # (Quick check: encode all 15 PMs? Easier: fast exact Z3 with PM indicator vars for each S!)
    def check_no_p_gadget(z: int, n: int, max_e: int) -> bool:
        s = z3.Solver()
        all_e = list(itertools.combinations(range(n), 2))
        ev = {e: z3.Bool(f"e_{e[0]}_{e[1]}") for e in all_e}
        s.add(z3.Sum([z3.If(v, 1, 0) for v in ev.values()]) <= max_e)
        # P2 & P3: for each S (empty or pair), there exists a PM -> enumerate all PMs of K_n - S
        def all_pms(verts: List[int]) -> List[List[Tuple[int, int]]]:
            if not verts:
                return [[]]
            v0 = verts[0]
            res = []
            for i in range(1, len(verts)):
                v1 = verts[i]
                e = (min(v0, v1), max(v0, v1))
                for sub in all_pms(verts[1:i] + verts[i + 1 :]):
                    res.append([e] + sub)
            return res

        # P2
        if n % 2 == 1:
            return True
        s.add(z3.Or([z3.And([ev[e] for e in pm]) for pm in all_pms(list(range(n)))]))
        # P3
        for p, q in itertools.combinations(range(z), 2):
            verts = [v for v in range(n) if v not in (p, q)]
            if verts:
                s.add(z3.Or([z3.And([ev[e] for e in pm]) for pm in all_pms(verts)]))
        # P4
        for r in range(3, z + 1):
            for L in itertools.combinations(range(z), r):
                Lset = set(L)
                verts = [v for v in range(n) if v not in Lset]
                if verts and len(verts) % 2 == 0:
                    for pm in all_pms(verts):
                        s.add(z3.Not(z3.And([ev[e] for e in pm])))
        return s.check() == z3.unsat

    assert check_no_p_gadget(4, 6, 6)
    print("  [OK] Exact minimality verified: z=2, z=3, z=4 n=4 (unique K_4), z=4 n=6 |E|<=6 UNSAT")


def test_lemma2_contraction_bijection() -> None:
    rng = random.Random(8053901)
    checked = 0
    for trial in range(100):
        z = rng.randint(3, 5)
        n = z + rng.randint(3, 5)
        y = n - 1  # y in Y
        # Pick 2 neighbors u, v with v in Y
        v = n - 2
        u = rng.randrange(n - 2)
        edges = [(min(u, y), max(u, y)), (min(v, y), max(v, y))]
        for a, b in itertools.combinations(range(n), 2):
            if a == y or b == y:
                continue
            if (a, b) in ((min(u, v), max(u, v)),):
                if rng.randint(0, 1) == 1:
                    edges.append((a, b))
            elif rng.randint(1, 3) == 1:
                edges.append((a, b))
        # Build G' removing {u, y, v} and inserting w
        rem_nodes = [a for a in range(n) if a not in (u, y, v)]
        remap = {a: i for i, a in enumerate(rem_nodes)}
        w_id = len(rem_nodes)
        adj_uv = set()
        edges_p: Set[Tuple[int, int]] = set()
        for a, b in edges:
            if a == y or b == y:
                continue
            if a in (u, v) and b in (u, v):
                continue
            if a in (u, v):
                adj_uv.add(remap[b])
            elif b in (u, v):
                adj_uv.add(remap[a])
            else:
                ra, rb = remap[a], remap[b]
                edges_p.add((min(ra, rb), max(ra, rb)))
        for t in adj_uv:
            edges_p.add((t, w_id))
        edges_p_list = sorted(edges_p)
        assert len(edges_p_list) <= len(edges) - 2
        # Check exact PM equivalence for ALL subsets S subseteq X = 0..z-1!
        n_p = n - 2
        full = (1 << n) - 1
        full_p = (1 << n_p) - 1
        for smask in range(1 << z):
            smask_p = 0
            for x in range(z):
                if (smask >> x) & 1:
                    if x == u:
                        smask_p |= 1 << w_id
                    else:
                        smask_p |= 1 << remap[x]
            assert has_pm_mask(n, edges, full ^ smask) == has_pm_mask(n_p, edges_p_list, full_p ^ smask_p)
        checked += 1
    print(f"  [OK] Lemma 2 deg=2 contraction exact PM equivalence across all S <= X ({checked} random graphs)")


def test_edge_count_formulas() -> None:
    for z in range(4, 201):
        assert 1 + 3 * (z - 2) == 3 * z - 5
        assert 3 * z > 3 * z - 5
        assert 3 + 3 + 3 * (z - 3) == 3 * z - 3 > 3 * z - 5
        for s in range(1, z):
            assert s + 1 + 2 * s + 3 * (z - 1 - s) == 3 * z - 2 > 3 * z - 5
    print("  [OK] Main Theorem edge-count identities verified for all z=4..200 and 1<=s<=z-1")


def main() -> None:
    print("Running check-1 independent verifier for Gutin-Kim (arXiv:0805.3901v3 §3)...")
    test_xp_gadgets()
    test_small_exhaustive_and_z3()
    test_lemma2_contraction_bijection()
    test_edge_count_formulas()
    print("PASS")


if __name__ == "__main__":
    main()
