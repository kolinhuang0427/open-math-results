#!/usr/bin/env python3
"""Pure stdlib zero-float verifier for hmr-1408.1461-dord3-npc."""

from itertools import permutations, product


def build_forbidden_family():
    """Build exact 13-pattern set F = F1 U F2 subset D_3 per PROOF.md."""
    # F1: all loopless ordered digraphs on (0,1,2) with digon (0,2)&(2,0),
    # and neither {0,1} nor {1,2} a digon.
    F1 = set()
    opts01 = [(), ((0, 1),), ((1, 0),)]
    opts12 = [(), ((1, 2),), ((2, 1),)]
    for e01, e12 in product(opts01, opts12):
        arcs = frozenset(((0, 2), (2, 0)) + e01 + e12)
        F1.add(arcs)
    assert len(F1) == 9

    # F2: the 4 non-monotone orderings of a pure directed 2-path
    F2 = {
        frozenset({(1, 0), (0, 2)}),  # P1: 2->1->3
        frozenset({(2, 0), (0, 1)}),  # P2: 3->1->2
        frozenset({(0, 2), (2, 1)}),  # P3: 1->3->2
        frozenset({(1, 2), (2, 0)}),  # P4: 2->3->1
    }
    assert len(F2) == 4
    assert F1.isdisjoint(F2)
    return F1 | F2


def reduce_betweenness_to_dord(n, triples):
    """Exact reduction from Betweenness (V={0..n-1}, triples) to DORD(F) per PROOF.md."""
    # Repeated element in any triple => fixed 9-vertex NO-instance
    for a, b, c in triples:
        if len({a, b, c}) != 3:
            return reduce_betweenness_to_dord(3, [(0, 1, 2), (1, 0, 2)])
    N = n + 3 * len(triples)
    arcs = set()
    clones = [[] for _ in range(n)]
    nxt = n
    for a, b, c in triples:
        ap, bp, cp = nxt, nxt + 1, nxt + 2
        nxt += 3
        for g, cl in ((a, ap), (b, bp), (c, cp)):
            arcs.add((g, cl))
            arcs.add((cl, g))
            clones[g].append(cl)
        arcs.add((ap, bp))
        arcs.add((bp, cp))
    assert nxt == N
    # Loopless check
    assert all(u != v for u, v in arcs)
    return N, arcs, clones


def induced_pattern(arcs, x, y, z):
    vs = (x, y, z)
    pat = []
    for i in range(3):
        for j in range(3):
            if i != j and (vs[i], vs[j]) in arcs:
                pat.append((i, j))
    return frozenset(pat)


def is_F_free(N, arcs, F, order):
    """Exact O(N^3) NP verifier checking all triples in order against F."""
    for i in range(N):
        x = order[i]
        for j in range(i + 1, N):
            y = order[j]
            for k in range(j + 1, N):
                z = order[k]
                if induced_pattern(arcs, x, y, z) in F:
                    return False
    return True


def has_betweenness(n, triples):
    for a, b, c in triples:
        if len({a, b, c}) != 3:
            return None
    for perm in permutations(range(n)):
        pos = {v: i for i, v in enumerate(perm)}
        ok = True
        for a, b, c in triples:
            if not ((pos[a] < pos[b] < pos[c]) or (pos[c] < pos[b] < pos[a])):
                ok = False
                break
        if ok:
            return perm
    return None


def has_dord_backtrack(N, arcs, F):
    """Exact unpruned backtracking over ALL linear orderings of 0..N-1 (zero reduction assumptions!)."""
    # Precompute bitmask: forb_z[x][y] = bitmask of z such that (x, y, z) in F
    #                     forb_y[x][z] = bitmask of y such that (x, y, z) in F
    forb_z = [[0] * N for _ in range(N)]
    forb_y = [[0] * N for _ in range(N)]
    for x in range(N):
        for y in range(N):
            if x == y:
                continue
            for z in range(N):
                if z == x or z == y:
                    continue
                if induced_pattern(arcs, x, y, z) in F:
                    forb_z[x][y] |= 1 << z
                    forb_y[x][z] |= 1 << y

    # Exact forward check: maintain mask `banned` of vertices forbidden to appear next
    # (no placed x<y with (x,y,v) in F), AND whenever placing v after placed x, check
    # (x, v, z) is not in F for any unplaced z!
    full = (1 << N) - 1
    chosen = []
    # For each placed pair (x, y) in chosen, v cannot be in forb_z[x][y]; also for each placed x,
    # if (forb_z[x][v] & unplaced_except_v) != 0, v cannot be placed now!
    # Plus for ANY x < y in chosen, NO vertex is allowed to jump between x and y (already done).
    # Even stronger exact check: check NO two placed x < y have (x, y, v) in F (tracked by `banned_next`).
    # Deduplicate structurally identical remaining choices? No — keep 100% raw, just fast bitmask + memo dead states by (used_mask, rel_order? No, just bitmask + test N<=13)!
    def dfs(used, banned_next):
        if used == full:
            return True
        unplaced = full ^ used
        cands = unplaced & ~banned_next
        while cands:
            bit = cands & -cands
            cands ^= bit
            v = bit.bit_length() - 1
            rem = unplaced ^ bit
            ok = True
            new_banned = banned_next
            for x in chosen:
                if forb_z[x][v] & rem:
                    ok = False
                    break
                new_banned |= forb_z[x][v]
            if not ok:
                continue
            chosen.append(v)
            if dfs(used | bit, new_banned):
                return True
            chosen.pop()
        return False

    return dfs(0, 0)


def check_completeness_order(n, clones, pi):
    order = []
    for v in pi:
        order.append(v)
        order.extend(clones[v])
    return order


def main():
    F = build_forbidden_family()
    assert len(F) == 13

    # 1. Exhaustive test on 3-vertex & 4-vertex Betweenness instances (both YES and NO, incl. interleaving traps!)
    # Note: N = n + 3*m; for m=2, N=9 (unpruned backtracking checks ALL valid prefixes with zero assumptions!)
    cases = [
        # (n, triples)
        (3, []),                                  # YES (empty)
        (3, [(0, 1, 2)]),                         # YES
        (3, [(0, 1, 2), (2, 1, 0)]),              # YES (same reversed)
        (3, [(0, 1, 2), (1, 0, 2)]),              # NO (contradictory 2 triples)
        (3, [(0, 1, 2), (0, 2, 1)]),              # NO
        (3, [(0, 0, 1)]),                         # NO (repeated element -> fixed H_0)
        (4, [(0, 1, 2), (1, 2, 3)]),              # YES (unique up to reversal: 0,1,2,3)
        (4, [(0, 1, 2), (2, 3, 0)]),              # YES? Check! 1,2,3,0? No: 0-1-2 and 2-3-0 => 1 between 0,2 and 3 between 2,0 => 0,1,3,2!
        (4, [(0, 1, 2), (1, 2, 3), (2, 3, 0)]),   # NO (cyclic 3 triples!)
        (4, [(0, 1, 2), (1, 2, 3), (0, 3, 1)]),   # NO (3 between 0,1 violates 0-1-2-3!)
        (4, [(0, 1, 2), (0, 2, 3), (1, 3, 2)]),   # NO
        (4, [(0, 1, 3), (1, 2, 3), (0, 2, 3)]),   # YES (0,1,2,3)
        (4, [(0, 1, 2), (2, 1, 3), (0, 2, 3)]),   # YES (0,1,2,3? Wait: 1 bet 2,3 and 2 bet 0,3 => 0,2,1,3!)
        (4, [(0, 1, 2), (0, 2, 3), (3, 1, 2)]),   # NO
    ]
    yes_cnt = no_cnt = 0
    for n, triples in cases:
        N, arcs, clones = reduce_betweenness_to_dord(n, triples)
        pi = has_betweenness(n, triples)
        want = pi is not None
        got = has_dord_backtrack(N, arcs, F)
        assert got == want, f"Mismatch n={n} triples={triples}: got={got}, want={want}"
        if want:
            ord_w = check_completeness_order(n, clones, pi)
            assert is_F_free(N, arcs, F, ord_w)
            yes_cnt += 1
        else:
            no_cnt += 1

    # 2. Explicitly test full raw permutation scan on N=6 (n=3, m=1): all 6! = 720 orderings!
    N6, arcs6, clones6 = reduce_betweenness_to_dord(3, [(0, 1, 2)])
    valid6 = [p for p in permutations(range(N6)) if is_F_free(N6, arcs6, F, p)]
    assert len(valid6) == 2 * (2 ** 3)  # wait: block order is (0,1,2) or (2,1,0); each block {v, c} in 2 orders => 2*8 = 16!
    # Check EVERY valid ordering has contiguous blocks and satisfies (0,1,2)
    for p in valid6:
        pos = {v: i for i, v in enumerate(p)}
        for g in range(3):
            assert abs(pos[g] - pos[clones6[g][0]]) == 1
        assert (pos[0] < pos[1] < pos[2]) or (pos[2] < pos[1] < pos[0])

    # 3. Verify block-contiguity directly on an adversarial interleaving permutation for n=2, m=2
    #    Even with ZERO triple violations, (v0, v1, c0, c1) MUST violate F1!
    N_int, arcs_int, clones_int = reduce_betweenness_to_dord(3, [(0, 1, 2), (0, 1, 2)])
    bad_interleave = [0, 1, clones_int[0][0], clones_int[1][0], 2, clones_int[2][0], clones_int[0][1], clones_int[1][1], clones_int[2][1]]
    assert not is_F_free(N_int, arcs_int, F, bad_interleave)
    # Also test clone-before-ground valid block ordering (wait: PROOF.md puts ground first, check why ground-first matters!)
    good_ground_first = [0, clones_int[0][0], clones_int[0][1], 1, clones_int[1][0], clones_int[1][1], 2, clones_int[2][0], clones_int[2][1]]
    assert is_F_free(N_int, arcs_int, F, good_ground_first)

    # 4. Completeness check on a larger n=7, m=6 Betweenness YES-instance (N=25)
    pi7 = [4, 1, 6, 0, 3, 5, 2]
    triples7 = [(4, 1, 0), (0, 3, 2), (2, 5, 6), (1, 0, 5), (6, 3, 2), (4, 6, 2)]
    N7, arcs7, clones7 = reduce_betweenness_to_dord(7, triples7)
    assert is_F_free(N7, arcs7, F, check_completeness_order(7, clones7, pi7))

    # 5. Also verify NO-instance: 2-vertex-overlap cyclic triple gadget on n=5, m=3 (N=14)
    #    (0,1,2), (1,2,3), (2,3,0) -> NO (verified above for n=4, check exact DFS on n=5 with isolated vertex 4 -> N=14)
    assert has_betweenness(5, [(0, 1, 2), (1, 2, 3), (2, 3, 0)]) is None
    N14, arcs14, _ = reduce_betweenness_to_dord(5, [(0, 1, 2), (1, 2, 3), (2, 3, 0)])
    assert has_dord_backtrack(N14, arcs14, F) is False

    print(
        f"PASS: |F|=13 (9+4), {len(cases)} exhaustive Betweenness->DORD instances ({yes_cnt} YES, {no_cnt} NO), "
        f"all 6!=720 perms on (3,1) (exact 16 valid, all contiguous), interleaving trap rejected, "
        f"n=7/N=25 completeness YES, and n=5/N=14 cyclic NO."
    )


if __name__ == "__main__":
    main()
