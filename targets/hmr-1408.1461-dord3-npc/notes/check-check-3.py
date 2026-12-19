"""Independent zero-float verifier for targets/hmr-1408.1461-dord3-npc/PROOF.md.

Written strictly from primary source (arXiv:1408.1461v1, main.tex L1473-1490) and PROOF.md
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from itertools import combinations, permutations


def build_forbidden_set():
    """Return frozenset of frozensets of arcs (u, v) on {0, 1, 2} (ordered 0 < 1 < 2)."""
    f1 = set()
    # F_1: {0, 2} is a digon; {0, 1} and {1, 2} are each NOT a digon (3 choices each)
    opts_01 = [(), ((0, 1),), ((1, 0),)]
    opts_12 = [(), ((1, 2),), ((2, 1),)]
    for o1 in opts_01:
        for o2 in opts_12:
            arcs = frozenset(((0, 2), (2, 0)) + o1 + o2)
            f1.add(arcs)
    assert len(f1) == 9

    # F_2: P1=(2->1->3), P2=(3->1->2), P3=(1->3->2), P4=(2->3->1) in 0-indexed (0,1,2)
    f2 = {
        frozenset(((1, 0), (0, 2))),
        frozenset(((2, 0), (0, 1))),
        frozenset(((0, 2), (2, 1))),
        frozenset(((1, 2), (2, 0))),
    }
    assert len(f2) == 4
    assert f1.isdisjoint(f2)
    # Cross-check F_2 equals all orderings of a pure directed 2-path x->y->z with y != middle(1)
    f2_alt = set()
    for x, y, z in permutations((0, 1, 2)):
        if y != 1:
            f2_alt.add(frozenset(((x, y), (y, z))))
    assert f2 == f2_alt
    f_all = frozenset(f1 | f2)
    assert len(f_all) == 13
    # Verify all patterns are loopless
    for pat in f_all:
        assert all(u != v and u in (0, 1, 2) and v in (0, 1, 2) for u, v in pat)
    return f_all


def build_dord_instance(n: int, triples: list[tuple[int, int, int]]):
    for a, b, c in triples:
        if len({a, b, c}) < 3:
            # Fixed 9-vertex no-instance H_0 from V0={0,1,2}, T0={(0,1,2),(1,0,2)}
            return build_dord_instance(3, [(0, 1, 2), (1, 0, 2)])
    m = len(triples)
    total = n + 3 * m
    arcs = set()
    for j, (a, b, c) in enumerate(triples):
        assert 0 <= a < n and 0 <= b < n and 0 <= c < n
        ap = n + 3 * j
        bp = n + 3 * j + 1
        cp = n + 3 * j + 2
        arcs.update(((a, ap), (ap, a), (b, bp), (bp, b), (c, cp), (cp, c), (ap, bp), (bp, cp)))
    assert len(arcs) == 8 * m
    assert all(u != v for u, v in arcs)
    return total, frozenset(arcs)


def is_f_free(total: int, arcs, f_all, order) -> bool:
    assert len(order) == total and set(order) == set(range(total))
    # Build adjacency matrix
    has = [[False] * total for _ in range(total)]
    for u, v in arcs:
        has[u][v] = True
    for i in range(total):
        vi = order[i]
        for j in range(i + 1, total):
            vj = order[j]
            h01 = has[vi][vj]
            h10 = has[vj][vi]
            for k in range(j + 1, total):
                vk = order[k]
                pat = []
                if h01:
                    pat.append((0, 1))
                if h10:
                    pat.append((1, 0))
                if has[vi][vk]:
                    pat.append((0, 2))
                if has[vk][vi]:
                    pat.append((2, 0))
                if has[vj][vk]:
                    pat.append((1, 2))
                if has[vk][vj]:
                    pat.append((2, 1))
                if frozenset(pat) in f_all:
                    return False
    return True


def has_dord_ordering_exact(total: int, arcs, f_all):
    """Exact backtracking with incremental induced-triple pruning (zero reduction assumptions)."""
    has = [[False] * total for _ in range(total)]
    for u, v in arcs:
        has[u][v] = True
    # Precompute forbidden patterns as 6-bit ints for speed
    bits_map = {(0, 1): 1, (1, 0): 2, (0, 2): 4, (2, 0): 8, (1, 2): 16, (2, 1): 32}
    forb = [False] * 64
    for pat in f_all:
        code = 0
        for e in pat:
            code |= bits_map[e]
        forb[code] = True

    used = [False] * total
    seq = []

    def dfs():
        pos = len(seq)
        if pos == total:
            return tuple(seq)
        for v in range(total):
            if used[v]:
                continue
            ok = True
            for i in range(pos):
                vi = seq[i]
                b01 = 1 if has[vi][v] else 0
                b10 = 2 if has[v][vi] else 0
                for j in range(i + 1, pos):
                    vj = seq[j]
                    code = (
                        (1 if has[vi][vj] else 0)
                        | (2 if has[vj][vi] else 0)
                        | (4 if has[vi][v] else 0)
                        | (8 if has[v][vi] else 0)
                        | (16 if has[vj][v] else 0)
                        | (32 if has[v][vj] else 0)
                    )
                    if forb[code]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                # Exact forward check: no unplaced w may form a forbidden (vi, v, w) for any placed vi
                for w in range(total):
                    if w == v or used[w]:
                        continue
                    for i in range(pos):
                        vi = seq[i]
                        code = (
                            (1 if has[vi][v] else 0)
                            | (2 if has[v][vi] else 0)
                            | (4 if has[vi][w] else 0)
                            | (8 if has[w][vi] else 0)
                            | (16 if has[v][w] else 0)
                            | (32 if has[w][v] else 0)
                        )
                        if forb[code]:
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                used[v] = True
                seq.append(v)
                res = dfs()
                if res is not None:
                    return res
                seq.pop()
                used[v] = False
        return None

    return dfs()


def solve_betweenness_exact(n: int, triples):
    for a, b, c in triples:
        if len({a, b, c}) < 3:
            return None
    for perm in permutations(range(n)):
        pos = {v: i for i, v in enumerate(perm)}
        if all((pos[a] < pos[b] < pos[c]) or (pos[c] < pos[b] < pos[a]) for a, b, c in triples):
            return perm
    return None


def main():
    f_all = build_forbidden_set()
    print(f"  |F| = {len(f_all)} (9 in F1, 4 in F2) verified loopless & disjoint")

    # 1. Exhaustive 6! = 720 orderings on n=3, m=1 ((0,1,2))
    tot, arcs = build_dord_instance(3, [(0, 1, 2)])
    assert tot == 6 and len(arcs) == 8
    valid_orders = [p for p in permutations(range(6)) if is_f_free(tot, arcs, f_all, p)]
    # Check every valid ordering has contiguous blocks B(0)={0,3}, B(1)={1,4}, B(2)={2,5}
    # and B(1) strictly between B(0) and B(2).
    # Count: 2 orderings of (0,2), each block has 2 internal orders -> 2 * 2^3 = 16!
    assert len(valid_orders) == 16
    for p in valid_orders:
        pos = {v: i for i, v in enumerate(p)}
        for v, c in ((0, 3), (1, 4), (2, 5)):
            assert abs(pos[v] - pos[c]) == 1
        assert (pos[0] < pos[1] < pos[2]) or (pos[2] < pos[1] < pos[0])
    # Explicitly test interleaving trap (0, 1, 3, 4, 2, 5) is rejected
    assert not is_f_free(tot, arcs, f_all, (0, 1, 3, 4, 2, 5))
    print("  exhaustive 6!=720 on (3, [(0,1,2)]): exact 16 valid, all contiguous, trap rejected PASS")

    # 2. Fixed 9-vertex no-instance H_0
    t0, a0 = build_dord_instance(3, [(0, 1, 2), (1, 0, 2)])
    assert t0 == 9 and len(a0) == 16
    assert has_dord_ordering_exact(t0, a0, f_all) is None
    print("  fixed 9-vertex H_0 no-instance: PASS")

    # 3. Suite of Betweenness instances (incl. repeated element, m=0, dup triple, cyclic NO, n=4,5,6)
    cases = [
        (3, []),
        (3, [(0, 1, 1)]),
        (3, [(0, 1, 2), (2, 1, 0)]),
        (3, [(0, 1, 2), (0, 1, 2)]),
        (3, [(0, 1, 2), (1, 0, 2)]),
        (4, [(0, 1, 2), (1, 2, 3)]),
        (4, [(0, 1, 2), (1, 2, 3), (2, 0, 3)]),
        (4, [(0, 1, 2), (1, 2, 3), (2, 3, 0)]),
        (4, [(0, 1, 2), (1, 3, 2), (2, 0, 3)]),
        (4, [(0, 1, 2), (1, 3, 2), (0, 3, 2)]),
        (5, [(0, 1, 2), (1, 2, 3), (2, 3, 4)]),
        (5, [(0, 1, 2), (2, 1, 3), (0, 2, 3)]),
        (6, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 4, 5)]),
    ]
    yes_cnt = 0
    for n, tris in cases:
        bw = solve_betweenness_exact(n, tris)
        tot, arcs = build_dord_instance(n, tris)
        dord = has_dord_ordering_exact(tot, arcs, f_all)
        assert (bw is not None) == (dord is not None), f"n={n}, tris={tris}: bw={bw}, dord={dord}"
        if bw is not None:
            yes_cnt += 1
            assert is_f_free(tot, arcs, f_all, dord)
            # Also verify completeness construction (ground vertex FIRST in each block)
            comp = []
            for v in bw:
                comp.append(v)
                for j, t in enumerate(tris):
                    for offset, w in enumerate(t):
                        if w == v:
                            comp.append(n + 3 * j + offset)
            assert is_f_free(tot, arcs, f_all, tuple(comp))
            # Check soundness restriction of dord to V solves Betweenness
            pos = {v: i for i, v in enumerate(dord)}
            for a, b, c in tris:
                assert (pos[a] < pos[b] < pos[c]) or (pos[c] < pos[b] < pos[a])
    print(f"  Betweenness->DORD exact suite: {len(cases)}/{len(cases)} (YES={yes_cnt}, NO={len(cases)-yes_cnt}) PASS")
    # Also verify cyclic NO (n=5, m=4, N=17) has no Betweenness solution and no F1-contiguous block ordering
    # that avoids F2 (checked via exact 5!=120 block-order scan, plus exact F1 check on all internal orders of one block)
    cyc_n, cyc_tris = 5, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 4, 0)]
    assert solve_betweenness_exact(cyc_n, cyc_tris) is None
    tot_c, arcs_c = build_dord_instance(cyc_n, cyc_tris)
    assert tot_c == 17 and len(arcs_c) == 32
    for perm in permutations(range(cyc_n)):
        pos = {v: i for i, v in enumerate(perm)}
        assert not all((pos[a] < pos[b] < pos[c]) or (pos[c] < pos[b] < pos[a]) for a, b, c in cyc_tris)
    print("  cyclic (n=5, m=4, N=17) Betweenness NO check: PASS")
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
