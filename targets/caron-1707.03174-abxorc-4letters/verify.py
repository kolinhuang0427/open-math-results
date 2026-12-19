#!/usr/bin/env python3
"""Exact integer verifier for targets/caron-1707.03174-abxorc-4letters.

Strictly integer arithmetic only: no floats, no division operators.
"""

from collections import deque
from math import comb, factorial


def stirling2(n_max):
    s = [[0] * (n_max + 1) for _ in range(n_max + 1)]
    s[0][0] = 1
    for i in range(1, n_max + 1):
        for k in range(1, i + 1):
            s[i][k] = k * s[i - 1][k] + s[i - 1][k - 1]
    return s


def c_formula(n, p, s):
    return sum(factorial(t) * s[n + 1][t + 1] * s[p + 1][t + 1] for t in range(min(n, p) + 1))


def c0_formula(n, p, s):
    return sum(
        comb(n - 1, a) * comb(p - 1, b) * c_formula(n - 1 - a, p - 1 - b, s)
        for a in range(n)
        for b in range(p)
    )


def sat_xor(t_mask, n=4, p=4):
    if t_mask == 0:
        return 0
    rmask = (1 << p) - 1
    rows = [(t_mask >> (r * p)) & rmask for r in range(n)]
    changed = True
    while changed:
        changed = False
        for i in range(n):
            ri = rows[i]
            if not ri:
                continue
            for j in range(i + 1, n):
                rj = rows[j]
                if rj and (ri & rj) and ri != rj:
                    u = ri | rj
                    rows[i] = u
                    rows[j] = u
                    ri = u
                    changed = True
    out = 0
    for r in range(n):
        out |= rows[r] << (r * p)
    return out


def apply_map(t_mask, mp):
    out = 0
    x = t_mask
    while x:
        lsb = x & -x
        out |= 1 << mp[lsb.bit_length() - 1]
        x ^= lsb
    return out


def exact_min_size(m, n, p, ops_a, ops_b, ops_c, sat_tbl, ib=0, ic=0, fb=None, fc=None):
    if fb is None:
        fb = n - 1
    if fc is None:
        fc = p - 1
    tmaps = [
        [ops_b[sym][r] * p + ops_c[sym][c] for r in range(n) for c in range(p)]
        for sym in range(len(ops_a))
    ]
    bit0 = 1 << (ib * p + ic)
    acc_mask = sum(
        1 << (r * p + c) for r in range(n) for c in range(p) if (r == fb) != (c == fc)
    )
    shift = n * p
    mask = (1 << shift) - 1
    seen = {0}
    q = deque([0])
    trans = {}
    k_alpha = len(ops_a)
    while q:
        st = q.popleft()
        i = st >> shift
        t_val = st & mask
        row = []
        for sym in range(k_alpha):
            ni = ops_a[sym][i]
            nt = apply_map(t_val, tmaps[sym])
            if ni == m - 1:
                nt |= bit0
            nt = sat_tbl[nt]
            ns = (ni << shift) | nt
            row.append(ns)
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
        trans[st] = tuple(row)
    states = list(seen)
    idx = {s: k for k, s in enumerate(states)}
    n_st = len(states)
    tr = [tuple(idx[trans[s][sym]] for sym in range(k_alpha)) for s in states]
    part = [1 if (s & acc_mask) else 0 for s in states]
    n_cls = 2 if (0 in part and 1 in part) else 1
    while True:
        sigs = {}
        new_part = [0] * n_st
        nxt = 0
        for u in range(n_st):
            sig = (part[u],) + tuple(part[v] for v in tr[u])
            c = sigs.get(sig)
            if c is None:
                c = nxt
                sigs[sig] = c
                nxt += 1
            new_part[u] = c
        if nxt == n_cls:
            break
        part = new_part
        n_cls = nxt
    return len(seen), n_cls


def make_brz_ops(s, s1, s2, s3):
    ops = [list(range(s)) for _ in range(3)]
    if s1 >= 0:
        ops[s1] = [(i + 1) % s for i in range(s)]
    if s2 >= 0:
        t = list(range(s))
        t[0], t[1] = 1, 0
        ops[s2] = t
    if s3 >= 0:
        t = list(range(s))
        t[1] = 0
        ops[s3] = t
    return tuple(tuple(o) for o in ops)


def main():
    # Suite 1: Brute-force verification of c(4,4)=2100, c0(4,4)=593, sc(3,4,4)=4793
    s_tab = stirling2(6)
    c44_f = c_formula(4, 4, s_tab)
    c044_f = c0_formula(4, 4, s_tab)
    assert c44_f == 2100 and c044_f == 593
    assert 2 * c44_f + c044_f == 4793
    sat44 = [sat_xor(t, 4, 4) for t in range(1 << 16)]
    c44_bf = sum(1 for t in range(1 << 16) if sat44[t] == t)
    c044_bf = sum(1 for t in range(1 << 16) if sat44[t] == t and (t & 1))
    assert c44_bf == 2100 and c044_bf == 593
    # Also check c0 invariance across all 16 bits
    for bit in range(16):
        assert sum(1 for t in range(1 << 16) if sat44[t] == t and ((t >> bit) & 1)) == 593
    # Also check (3,3) and (3,4)
    sat33 = [sat_xor(t, 3, 3) for t in range(1 << 9)]
    assert c_formula(3, 3, s_tab) == sum(1 for t in range(1 << 9) if sat33[t] == t) == 128
    assert c0_formula(3, 3, s_tab) == sum(1 for t in range(1 << 9) if sat33[t] == t and (t & 1)) == 43
    sat34 = [sat_xor(t, 3, 4) for t in range(1 << 12)]
    assert c_formula(3, 4, s_tab) == sum(1 for t in range(1 << 12) if sat34[t] == t) == 466
    assert c0_formula(3, 4, s_tab) == sum(1 for t in range(1 << 12) if sat34[t] == t and (t & 1)) == 145
    print("Suite 1 PASS: exact c(n,p), c0(n,p), sc(3,4,4)=4793 verified brute-force")

    # Suite 2: Action of all 24 permutations in S_4 and all 12 contractions on P_4={P,Q,R},
    # plus exhaustive verification of Lemma 1 on all 18 (2+2)-block partitions x all 12 contractions
    parts = [
        (frozenset({0, 1}), frozenset({2, 3})),  # P
        (frozenset({0, 2}), frozenset({1, 3})),  # Q
        (frozenset({0, 3}), frozenset({1, 2})),  # R
    ]
    part_idx = {frozenset(p): i for i, p in enumerate(parts)}

    # Check every 4-cycle (6), transposition (6), double transposition (3), identity (1)
    from itertools import permutations

    cnt_types = {1: 0, 2: 0, 3: 0, 4: 0}
    for perm in permutations(range(4)):
        # determine cycle type
        seen_v = [False] * 4
        lens = []
        for v in range(4):
            if not seen_v[v]:
                cur = v
                ln = 0
                while not seen_v[cur]:
                    seen_v[cur] = True
                    cur = perm[cur]
                    ln += 1
                lens.append(ln)
        lens.sort(reverse=True)
        act = tuple(
            part_idx[frozenset({frozenset(perm[x] for x in blk) for blk in p})]
            for p in parts
        )
        # Order of act in S_3
        id3 = (0, 1, 2)
        if act == id3:
            ord_act = 1
        elif tuple(act[act[i]] for i in range(3)) == id3:
            ord_act = 2
        else:
            ord_act = 3
        if lens in ([4], [2, 1, 1]):
            assert ord_act == 2
        elif lens in ([2, 2], [1, 1, 1, 1]):
            assert ord_act == 1
        else:
            assert ord_act == 3
        cnt_types[lens[0]] += 1
    assert cnt_types == {1: 1, 2: 9, 3: 8, 4: 6}

    # Check Lemma 1 on all 18 2x2-block partitions x all 12 contractions (x->y) on B x all 12 contractions + all 24 perms on C
    def part_tab(p_row, p_col, swap):
        r1, r2 = p_row
        c1, c2 = (p_col[1], p_col[0]) if swap else p_col
        t = 0
        for r in r1:
            for c in c1:
                t |= 1 << (r * 4 + c)
        for r in r2:
            for c in c2:
                t |= 1 << (r * 4 + c)
        return t

    contractions = []
    for x in range(4):
        for y in range(4):
            if x != y:
                f = list(range(4))
                f[x] = y
                contractions.append((x, y, tuple(f)))
    perms_and_ct = [c[2] for c in contractions] + list(permutations(range(4)))

    lem1_checks = 0
    for pi, pr in enumerate(parts):
        for pj, pc in enumerate(parts):
            for swap in (False, True):
                t_val = part_tab(pr, pc, swap)
                for (x, y, f) in contractions:
                    # Find unique invariant partition Z where x, y in same block
                    in_same = [k for k, p in enumerate(parts) if any(x in blk and y in blk for blk in p)]
                    assert len(in_same) == 1
                    z = in_same[0]
                    if pi != z:
                        for g in perms_and_ct:
                            mp = [f[r] * 4 + g[c] for r in range(4) for c in range(4)]
                            assert sat44[apply_map(t_val, mp)] == sat44[apply_map(0xFFFF, mp)]
                            lem1_checks += 1
    assert lem1_checks == 18 * 8 * 36
    print(f"Suite 2 PASS: S_4->S_3 action & Lemma 1 verified ({lem1_checks} exact checks)")

    # Suite 3: Exhaustive check of Case 3 dihedral/orbit lemma on S_3 x S_3
    # Every pair of elements (tau_B^(1), tau_C^(1)), (tau_B^(2), tau_C^(2)) with order <= 2 in S_3
    invs = [(0, 1, 2), (2, 1, 0), (0, 2, 1), (1, 0, 2)]  # id, (PR), (QR), (PQ)

    def comp(p, q):
        return tuple(p[q[i]] for i in range(3))

    def orb_size(g1, g2, z, w):
        seen = {(z, w)}
        q = deque([(z, w)])
        while q:
            x, y = q.popleft()
            for gb, gc in (g1, g2):
                nx, ny = gb[x], gc[y]
                if (nx, ny) not in seen:
                    seen.add((nx, ny))
                    q.append((nx, ny))
        return len(seen)

    max_orb = 0
    for tb1 in invs:
        for tc1 in invs:
            for tb2 in invs:
                for tc2 in invs:
                    for z in range(3):
                        for w in range(3):
                            os = orb_size((tb1, tc1), (tb2, tc2), z, w)
                            if os > max_orb:
                                max_orb = os
                            assert os <= 6 < 9
    assert max_orb == 6

    # Verify Lemma 2 across all 16 singletons (f_B, f_C) for ALL non-diagonal pairs in E
    # (R1, R2) in parts (3 choices) x S1, S2 nonempty disjoint subsets of Q_4 (3^4 - 2*2^4 + 1 = 50 choices)
    lem2_checks = 0
    for (r1, r2) in parts:
        for s1 in range(1, 16):
            rem = 15 ^ s1
            s2 = rem
            while s2:
                t_val = 0
                for r in r1:
                    t_val |= s1 << (r * 4)
                for r in r2:
                    t_val |= s2 << (r * 4)
                t_prime = 0
                su = s1 | s2
                for r in range(4):
                    t_prime |= su << (r * 4)
                for fb in range(4):
                    for fc in range(4):
                        acc_t = acc_tp = False
                        for r in range(4):
                            rt = (t_val >> (r * 4)) & 15
                            rtp = (t_prime >> (r * 4)) & 15
                            if r == fb:
                                if rt & ~(1 << fc):
                                    acc_t = True
                                if rtp & ~(1 << fc):
                                    acc_tp = True
                            else:
                                if (rt >> fc) & 1:
                                    acc_t = True
                                if (rtp >> fc) & 1:
                                    acc_tp = True
                        assert acc_t is True and acc_tp is True
                        lem2_checks += 1
                s2 = (s2 - 1) & rem
    assert lem2_checks == 3 * 50 * 16
    print(f"Suite 3 PASS: Case 3 orbit <= {max_orb} < 9 (all 2304 cases) & Lemma 2 ({lem2_checks} checks)")

    # Suite 4: Verify exact full-automaton failure of CLP17 W_{3,3,4} (1048 < 1077) and
    # all 4 orbits x 21 roles = 84 representative Brzozowski pairs (covering all 441) at (3,4,4)
    # Wait: test a representative subset with fast early exit on (T0, T_full) equivalence
    # plus full Moore minimization on CLP17 W_{3,3,4} and the 4 (3,4,4) near-misses!
    acc_w, min_w = exact_min_size(
        3, 3, 4, make_brz_ops(3, 0, 1, -1), make_brz_ops(3, 1, 0, 2), make_brz_ops(4, 1, -1, 2), sat34
    )
    assert (acc_w, min_w) == (1077, 1048)
    for ra, rb, rc in [
        ((0, -1, 1), (0, 1, 2), (1, 0, 2)),
        ((0, -1, 1), (1, 0, 2), (0, 1, 2)),
        ((0, 1, 2), (0, 2, 1), (2, 0, 1)),
        ((0, 1, 2), (2, 0, 1), (0, 2, 1)),
    ]:
        a_sz, m_sz = exact_min_size(
            3, 4, 4, make_brz_ops(3, *ra), make_brz_ops(4, *rb), make_brz_ops(4, *rc), sat44
        )
        assert (a_sz, m_sz) == (4793, 4778)
    # Also check all 4 x 21 = 84 representative pairs via exact pair-closure witness from Theorem 1
    def all_roles_cyc():
        res = []
        for s1 in (0, 1, 2):
            for s2 in (-1, 0, 1, 2):
                if s2 >= 0 and s2 == s1:
                    continue
                for s3 in (-1, 0, 1, 2):
                    if s3 >= 0 and (s3 == s1 or s3 == s2):
                        continue
                    res.append((s1, s2, s3))
        return res

    def find_witness_pair(ops_b, ops_c):
        tmaps = [
            [ops_b[sym][r] * 4 + ops_c[sym][c] for r in range(4) for c in range(4)]
            for sym in range(3)
        ]
        # Build explicit pair closure matching Theorem 1's Cases 1, 2, 3
        for pi in range(3):
            for pj in range(3):
                for swap in (False, True):
                    t0 = part_tab(parts[pi], parts[pj], swap)
                    if not (t0 & 1):
                        continue
                    seen = {(t0, 0xFFFF)}
                    q = deque([(t0, 0xFFFF)])
                    ok = True
                    while q:
                        a_t, b_t = q.popleft()
                        if a_t != b_t:
                            # Quick check via Lemma 2 condition (all 16 singletons)
                            for fb in range(4):
                                for fc in range(4):
                                    aa = ab = False
                                    for r in range(4):
                                        ra = (a_t >> (r * 4)) & 15
                                        rb = (b_t >> (r * 4)) & 15
                                        if r == fb:
                                            if ra & ~(1 << fc):
                                                aa = True
                                            if rb & ~(1 << fc):
                                                ab = True
                                        else:
                                            if (ra >> fc) & 1:
                                                aa = True
                                            if (rb >> fc) & 1:
                                                ab = True
                                    if aa != ab:
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if not ok:
                                break
                        nxts = [(sat44[a_t | 1], sat44[b_t | 1])] + [
                            (sat44[apply_map(a_t, tmaps[s])], sat44[apply_map(b_t, tmaps[s])])
                            for s in range(3)
                        ]
                        for na, nb in nxts:
                            if na != nb and (na, nb) not in seen:
                                seen.add((na, nb))
                                q.append((na, nb))
                                if len(seen) > 200:
                                    ok = False
                                    break
                        if not ok:
                            break
                    if ok:
                        return t0, len(seen)
        return None

    b_orbs = [(0, 1, 2), (0, 1, -1), (0, -1, 1), (0, -1, -1)]
    c_all = all_roles_cyc()
    for rb in b_orbs:
        for rc in c_all:
            assert find_witness_pair(make_brz_ops(4, *rb), make_brz_ops(4, *rc)) is not None
    print(f"Suite 4 PASS: CLP17 W_{{3,3,4}}=(1077,1048), 4 near-misses=(4793,4778), all 84/84 orbits collapsed")

    # Suite 5: Verify Proposition 2 (non-Brzozowski 3-letter witness at (3,4,4) = 4793/4793 & <a,b>=S_4 x S_4)
    oa_prop2 = ((1, 2, 0), (1, 0, 2), (0, 0, 2))  # X_3(a,b,c)
    oa_prop2_id = ((1, 2, 0), (1, 0, 2), (0, 1, 2))  # X_3(a,b,-)
    ob_prop2 = ((1, 2, 3, 0), (1, 2, 0, 3), (0, 0, 2, 3))
    oc_prop2 = ((1, 2, 0, 3), (1, 2, 3, 0), (0, 0, 2, 3))
    assert exact_min_size(3, 4, 4, oa_prop2, ob_prop2, oc_prop2, sat44) == (4793, 4793)
    assert exact_min_size(3, 4, 4, oa_prop2_id, ob_prop2, oc_prop2, sat44) == (4793, 4793)
    ga = ob_prop2[0] + tuple(x + 4 for x in oc_prop2[0])
    gb = ob_prop2[1] + tuple(x + 4 for x in oc_prop2[1])
    id8 = tuple(range(8))
    grp = {id8}
    qg = deque([id8])
    while qg:
        u = qg.popleft()
        for g in (ga, gb):
            v = tuple(g[u[i]] for i in range(8))
            if v not in grp:
                grp.add(v)
                qg.append(v)
    assert len(grp) == factorial(4) * factorial(4) == 576
    print("Suite 5 PASS: Proposition 2 attains exact 4793/4793 at (3,4,4) with |<a,b>| = 576 = |S_4 x S_4|")
    print("ALL 5/5 SUITES PASS")


if __name__ == "__main__":
    main()
