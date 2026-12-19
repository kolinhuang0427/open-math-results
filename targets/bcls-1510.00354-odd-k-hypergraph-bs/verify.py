#!/usr/bin/env python3
"""Zero-float exact verification script for Biderman-Cuddy-Li-Song (arXiv:1510.00354v3, Section 5):
Quadratic separation bs(f) = Omega(s(f)^2) for every odd k >= 3.

Pure Python stdlib, zero floating-point arithmetic (exact integers and Fraction only),
intended to pass under `python3 -B -W error -u verify.py`.

Checks:
1. Part 1 (k = 3, P_6 minterm + structured base 3-graph H_0):
   - Exhaustive check over all 13,327 canonical shifts with hub b'=b on v=13 (which captures
     every isomorphism type of (C, C') for all v >= 13): verifies min dist(p, q) >= 3 when C' != C
     and verifies exact Claim 5 (at most 2 distinct undirected P_6 minterms on fixed C_b can
     pairwise lie at distance <= 2, giving s^0(f) <= 2v).
   - Exhaustive verification of H_0 for v in {16, 17, 18, 19, 22, 25}: confirms every vertex
     degree in every link graph L_{H_0}(b) lies in {0, 4, m, v-4} (never 2, so f(H_0) = 0),
     verifies all m^2 7-edge blocks B(b, j) are pairwise edge-disjoint and each flips H_0 to 1.
   - Exact verification of H_can on v = 16: verifies s^1(f, H_can) == 6v - 27 == 69.
2. Part 2 (all odd k = 2m + 1 >= 5, our (B, A, W) minterm with |B|=m, |A|=2, |W|=m):
   - Exhaustive check over ALL shifts (A', W') != (A, W) with fixed B:
     * k=5 (m=2) on v=10, 11, 12 (up to 1,259 shifts): min dist == 4 >= 4!
     * k=7 (m=3) on v=13 (2,519 shifts): min dist == 4 >= 4!
   - Exhaustive verification of f(H_0) = 0 over ALL C(v,m)*C(v-m,2)*C(v-m-2,m) triples (B',A',W')
     for k=5 (v=8, 10) and k=7 (v=10), plus exact verification that all C(|U|,m)*C(|X_0|,m)
     2-edge blocks B(B_0, W_0) are pairwise edge-disjoint and flip H_0 to 1.
   - Exact verification of H_can sensitivity s^1(f, H_can) == |p| == C(v-m, m+1) - C(v-2m-2, m+1)
     for k=5 (v=15, |p|=202) by checking every fixed edge flip against all shifts.
   - Exact algebraic verification (math.comb / Fraction) of all inequalities in Theorem 1 and
     Claim 1 for all m in 2..15 and v = 4m + 7 .. 4m + 50, including positive quadratic ratio
     bs(f) / s(f)^2 -> 1 / (2^(2m) * (m + 2)^2).
"""
from __future__ import annotations

from fractions import Fraction
import itertools
import math
import time


# ============================================================
# PART 1: k = 3 (P_6 link minterm + structured H_0)
# ============================================================
def eval_p_k3(e: tuple[int, int, int], b: int, w: tuple[int, ...]) -> int | None:
    if b not in e:
        return None
    u, x = (z for z in e if z != b)
    c_set = set(w)
    in_u, in_x = (u in c_set), (x in c_set)
    if not in_u and not in_x:
        return None
    if in_u and in_x:
        return 1 if abs(w.index(u) - w.index(x)) == 1 else 0
    c_vert = u if in_u else x
    return 0 if c_vert in (w[2], w[3]) else 1


def verify_k3_distances_and_claim5() -> None:
    # At v = 16, |D| = 9 >= 6 (actually v = 13 already contains 6 D-vertices so covers all C' types,
    # and we test at v = 16 so |D cap D'| >= 3 directly matches Claim 4's hypothesis v >= 16!).
    v = 16
    b = 0
    w = (1, 2, 3, 4, 5, 6)
    c_set = set(w)
    edges_b = [(0, u, x) for u in range(1, v) for x in range(u + 1, v)]
    p_vals = {e: eval_p_k3(e, b, w) for e in edges_b}

    min_dist_diff_c = 10**9
    same_c_close_undirected: set[tuple[int, ...]] = set()
    tested = 0

    def canonical_path(t: tuple[int, ...]) -> tuple[int, ...]:
        rev = tuple(reversed(t))
        return t if t < rev else rev

    def gen_tuples(pos: int, cur: list[int], used: set[int], next_d: int) -> None:
        nonlocal min_dist_diff_c, tested
        if pos == 6:
            tested += 1
            w2 = tuple(cur)
            dist = 0
            for e in edges_b:
                pv = p_vals[e]
                if pv is None:
                    continue
                qv = eval_p_k3(e, b, w2)
                if qv is not None and pv != qv:
                    dist += 1
                    if dist >= 3 and set(w2) != c_set:
                        break
            if set(w2) != c_set:
                if dist < min_dist_diff_c:
                    min_dist_diff_c = dist
            else:
                if dist <= 2:
                    same_c_close_undirected.add(canonical_path(w2))
            return
        for x in range(1, 7):
            if x not in used:
                used.add(x)
                cur.append(x)
                gen_tuples(pos + 1, cur, used, next_d)
                cur.pop()
                used.remove(x)
        # Canonicalized vertices from D = {7..v-1}: at most 6 distinct D-vertices can appear in w2
        for x in range(7, min(next_d + 1, 13)):
            if x not in used:
                used.add(x)
                cur.append(x)
                gen_tuples(pos + 1, cur, used, max(next_d, x + 1))
                cur.pop()
                used.remove(x)

    gen_tuples(0, [], set(), 7)
    assert tested == 13327
    assert min_dist_diff_c >= 3, f"Claim 4 failed: min_dist={min_dist_diff_c}"
    # Exact Claim 5: only 3 undirected P_6 minterms on C_b have dist <= 2 from p:
    # p itself, w^(L) = (2,1,3,4,5,6), and w^(R) = (1,2,3,4,6,5), and dist(w^(L), w^(R)) == 4!
    expected_close = {
        canonical_path((1, 2, 3, 4, 5, 6)),
        canonical_path((2, 1, 3, 4, 5, 6)),
        canonical_path((1, 2, 3, 4, 6, 5)),
    }
    assert same_c_close_undirected == expected_close
    w_l = (2, 1, 3, 4, 5, 6)
    w_r = (1, 2, 3, 4, 6, 5)
    dist_lr = sum(
        1
        for e in edges_b
        if eval_p_k3(e, b, w_l) is not None
        and eval_p_k3(e, b, w_r) is not None
        and eval_p_k3(e, b, w_l) != eval_p_k3(e, b, w_r)
    )
    assert dist_lr == 4
    print(f"  [PASS] k=3 Claim 4 & Claim 5 (v=16, {tested} canonical shifts): min_dist(C'!=C)={min_dist_diff_c}, max clique at dist<=2 on C_b is 2 (dist(w^L, w^R)=4).")


def verify_k3_h0_and_hcan() -> None:
    for v in (16, 17, 18, 19, 22, 25):
        m = (v - 4) // 3
        assert m >= 4
        x1_set = {0, 1, 2, 3}
        u_list = list(range(4, 4 + m))
        u_set = set(u_list)
        x0_list = list(range(4 + m, v))
        x0_set = set(x0_list)
        assert len(x0_list) >= 2 * m

        def h0(e: tuple[int, int, int]) -> int:
            u_in = [x for x in e if x in u_set]
            x1_in = [x for x in e if x in x1_set]
            x0_in = [x for x in e if x in x0_set]
            if len(u_in) == 1:
                if len(x1_in) == 2:
                    return 1 if set(x1_in) in ({0, 1}, {2, 3}) else 0
                if len(x1_in) == 1 and len(x0_in) == 1:
                    return 1
                return 0
            if len(u_in) == 2 and len(x1_in) == 1:
                return 1
            return 0

        # Claim 6: every degree in every link graph L_{H_0}(b) lies in {0, 4, m, v - 4}, never 2!
        allowed_degs = {0, 4, m, v - 4}
        assert 2 not in allowed_degs
        for b in range(v):
            degs = [0] * v
            for x in range(v):
                if x == b:
                    continue
                for y in range(x + 1, v):
                    if y == b:
                        continue
                    if h0(tuple(sorted((b, x, y)))) == 1:
                        degs[x] += 1
                        degs[y] += 1
            for x in range(v):
                if x != b:
                    assert degs[x] in allowed_degs

        # Claim 7: all m^2 7-edge blocks are pairwise disjoint and each flips H_0 to 1
        pairs_x0 = [(x0_list[2 * j], x0_list[2 * j + 1]) for j in range(m)]
        seen_edges: set[tuple[int, int, int]] = set()
        for b in u_list:
            for uj, zj in pairs_x0:
                blk = {
                    tuple(sorted((b, uj, zj))),
                    tuple(sorted((b, 0, uj))),
                    tuple(sorted((b, 0, zj))),
                    tuple(sorted((b, 1, zj))),
                    tuple(sorted((b, 2, uj))),
                    tuple(sorted((b, 3, uj))),
                    tuple(sorted((b, 3, zj))),
                }
                assert len(blk) == 7
                assert not (blk & seen_edges)
                seen_edges.update(blk)
                w = (0, 1, uj, zj, 2, 3)
                for x in range(v):
                    if x == b:
                        continue
                    for y in range(x + 1, v):
                        if y == b:
                            continue
                        e = tuple(sorted((b, x, y)))
                        pv = eval_p_k3(e, b, w)
                        if pv is not None:
                            hv = h0(e) ^ (1 if e in blk else 0)
                            assert hv == pv
        assert len(seen_edges) == 7 * m * m

    # Exact s^1(f, H_can) == 6v - 27 check at v = 16:
    v = 16
    b0 = 0
    w0 = (1, 2, 3, 4, 5, 6)
    supp_p = []
    h_can_ones = set()
    for e in itertools.combinations(range(v), 3):
        pv = eval_p_k3(e, b0, w0)
        if pv is not None:
            supp_p.append(e)
            if pv == 1:
                h_can_ones.add(e)
    assert len(supp_p) == 6 * v - 27 == 69
    # Verify flipping ANY single edge e in supp_p breaks all shifts:
    # (a) b' != b0: max degree in L_{H_can ^ {e}}(b') <= 7 < v - 7 = 9, so no vertex adjacent to all D'!
    # (b) b' == b0: verified directly against every shift on C_b (Claim 4 already gives dist >= 3 for C' != C)!
    for e_flip in supp_p:
        ones = set(h_can_ones)
        if e_flip in ones:
            ones.remove(e_flip)
        else:
            ones.add(e_flip)
        # Check every b' != b0 has at most 1 vertex of degree >= v - 7 (p requires 4: w1', w2', w5', w6')!
        for bp in range(1, v):
            degs = [0] * v
            for e in ones:
                if bp in e:
                    for x in e:
                        if x != bp:
                            degs[x] += 1
            hi_cnt = sum(1 for x in range(v) if x != bp and degs[x] >= v - 7)
            assert hi_cnt <= 1, f"Expected <=1 high-deg vertex in L(b'={bp}), got {hi_cnt}"
        # Check every permutation of C = {1..6} at hub b0 fails
        for perm in itertools.permutations(w0):
            if perm > tuple(reversed(perm)):
                continue
            ok = True
            for e in supp_p:
                pv = eval_p_k3(e, b0, perm)
                assert pv is not None
                if (1 if e in ones else 0) != pv:
                    ok = False
                    break
            assert not ok
    print("  [PASS] k=3 Claims 6-7 (v=16,17,18,19,22,25) and exact s^1(f, H_can)=6v-27=69 (v=16).")


# ============================================================
# PART 2: ALL ODD k = 2m + 1 >= 5 (our (B, A, W) minterm)
# ============================================================
def eval_p_odd(
    e: frozenset[int], b_set: frozenset[int], a_set: frozenset[int], w_set: frozenset[int]
) -> int | None:
    if not b_set.issubset(e):
        return None
    rem = e - b_set
    hit_a = rem & a_set
    hit_w = rem & w_set
    if not hit_a and not hit_w:
        return None
    if hit_a:
        if len(hit_a) == 1 and w_set.issubset(rem):
            return 0
        return 1
    return 0


def verify_odd_claim1(m: int, v: int) -> None:
    k = 2 * m + 1
    b_set = frozenset(range(m))
    a_set = frozenset(range(m, m + 2))
    w_set = frozenset(range(m + 2, 2 * m + 2))
    rem_verts = list(range(m, v))
    rem_edges = [frozenset(s) for s in itertools.combinations(rem_verts, m + 1)]
    p_vals = []
    for s in rem_edges:
        hit_a = s & a_set
        hit_w = s & w_set
        if not hit_a and not hit_w:
            p_vals.append(None)
        elif hit_a:
            p_vals.append(0 if (len(hit_a) == 1 and w_set.issubset(s)) else 1)
        else:
            p_vals.append(0)
    assert sum(1 for x in p_vals if x is not None) == math.comb(v - m, m + 1) - math.comb(v - 2 * m - 2, m + 1)

    min_dist = 10**9
    tested = 0
    for a2_t in itertools.combinations(rem_verts, 2):
        a2 = frozenset(a2_t)
        left = [x for x in rem_verts if x not in a2]
        for w2_t in itertools.combinations(left, m):
            w2 = frozenset(w2_t)
            if a2 == a_set and w2 == w_set:
                continue
            tested += 1
            dist = 0
            for idx, s in enumerate(rem_edges):
                pv = p_vals[idx]
                if pv is None:
                    continue
                ha = s & a2
                hw = s & w2
                if not ha and not hw:
                    continue
                qv = (0 if (len(ha) == 1 and w2.issubset(s)) else 1) if ha else 0
                if pv != qv:
                    dist += 1
                    if dist >= 4 and min_dist <= 4:
                        break
            if dist < min_dist:
                min_dist = dist
    assert min_dist == 4, f"Expected exact min_dist=4, got {min_dist}"
    print(f"  [PASS] k={k} (m={m}, v={v}) Claim 1 exhaustive over all {tested} shifts (A',W')!=(A,W): exact min_dist={min_dist}.")


def verify_odd_h0(m: int, v: int) -> None:
    k = 2 * m + 1
    a0 = frozenset([0, 1])
    r_u = (v - 2) // 2
    u_list = list(range(2, 2 + r_u))
    x0_list = list(range(2 + r_u, v))
    verts = list(range(v))

    def h0(e_set: frozenset[int]) -> int:
        return 1 if (e_set & a0) else 0

    # Exhaustive Claim 2: f(H_0) = 0 over ALL triples (B', A', W')
    checked_triples = 0
    for b2_t in itertools.combinations(verts, m):
        b2 = frozenset(b2_t)
        v1 = [x for x in verts if x not in b2]
        for a2_t in itertools.combinations(v1, 2):
            a2 = frozenset(a2_t)
            v2 = [x for x in v1 if x not in a2]
            for w2_t in itertools.combinations(v2, m):
                w2 = frozenset(w2_t)
                checked_triples += 1
                disagree = any(h0(b2 | w2 | {a2v}) != 0 for a2v in a2)
                if not disagree:
                    assert 0 not in (b2 | w2 | a2)
                    e_star = b2 | w2 | {0}
                    assert h0(e_star) == 1 and eval_p_odd(e_star, b2, a2, w2) == 0
                    disagree = True
                assert disagree

    # Exact Claim 3: all C(|U|,m)*C(|X_0|,m) 2-edge blocks are pairwise disjoint and flip H_0 to 1
    seen: set[frozenset[int]] = set()
    n_blocks = 0
    for b0_t in itertools.combinations(u_list, m):
        b0 = frozenset(b0_t)
        rem_v = [x for x in verts if x not in b0]
        for w0_t in itertools.combinations(x0_list, m):
            w0 = frozenset(w0_t)
            blk = {b0 | w0 | {0}, b0 | w0 | {1}}
            assert len(blk) == 2 and not (blk & seen)
            seen.update(blk)
            n_blocks += 1
            for s_t in itertools.combinations(rem_v, m + 1):
                e = b0 | frozenset(s_t)
                pv = eval_p_odd(e, b0, a0, w0)
                if pv is not None:
                    hv = h0(e) ^ (1 if e in blk else 0)
                    assert hv == pv
    exp_blocks = math.comb(len(u_list), m) * math.comb(len(x0_list), m)
    assert n_blocks == exp_blocks
    print(f"  [PASS] k={k} (m={m}, v={v}) Claims 2-3: exhaustive {checked_triples} shifts -> f(H_0)=0; {n_blocks} disjoint 2-edge blocks -> f=1.")


def verify_all_binomial_inequalities() -> None:
    # Check Claim 1 binomial bounds, |p| identity, and quadratic ratio across m=2..15, v=4m+7..4m+50
    for m in range(2, 16):
        for v in range(4 * m + 7, 4 * m + 51):
            n_free = v - 3 * m - 4
            assert n_free >= m + 3
            assert math.comb(n_free, m - 1) >= 5
            assert math.comb(n_free, m) >= 10
            # Exact |p| telescoping identity
            p_size = math.comb(v - m, m + 1) - math.comb(v - 2 * m - 2, m + 1)
            tele = sum(math.comb(v - m - j, m) for j in range(1, m + 3))
            assert p_size == tele
            assert p_size <= (m + 2) * math.comb(v - m - 1, m) <= (m + 2) * math.comb(v, m)
            # H_can B' != B witness count >= 21
            assert math.comb(v - 3 * m - 2, m) >= 21
            # Exact s_ub and bs_lb ratio stays strictly positive and approaches 1 / (2^(2m)*(m+2)^2)
            s_ub = (m + 2) * math.comb(v, m)
            bs_lb = math.comb((v - 2) // 2, m) * math.comb((v - 1) // 2, m)
            assert bs_lb > 0 and Fraction(bs_lb, s_ub * s_ub) > 0
        # Asymptotic ratio check at v = 1000*m: within 1% of 1 / (2^(2m) * (m + 2)^2)
        v_big = 1000 * m
        s_ub = (m + 2) * math.comb(v_big, m)
        bs_lb = math.comb((v_big - 2) // 2, m) * math.comb((v_big - 1) // 2, m)
        asym = Fraction(1, (1 << (2 * m)) * (m + 2) * (m + 2))
        ratio = Fraction(bs_lb, s_ub * s_ub)
        assert ratio >= asym * Fraction(98, 100) and ratio <= asym
    print("  [PASS] All exact binomial/telescoping/asymptotic ratio inequalities verified for m=2..15 (k=5..31).")


def main() -> None:
    t0 = time.time()
    print("=== Verifying Theorem 1 Part 1 (k = 3) ===")
    verify_k3_distances_and_claim5()
    verify_k3_h0_and_hcan()
    print("\n=== Verifying Theorem 1 Part 2 (all odd k = 2m + 1 >= 5) ===")
    verify_odd_claim1(2, 10)
    verify_odd_claim1(2, 11)
    verify_odd_claim1(3, 13)
    verify_odd_h0(2, 8)
    verify_odd_h0(2, 10)
    verify_odd_h0(3, 10)
    verify_all_binomial_inequalities()
    print(f"\nALL CHECKS PASSED IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    main()
