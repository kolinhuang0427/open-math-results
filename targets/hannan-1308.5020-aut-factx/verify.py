#!/usr/bin/env python3
"""Exact zero-float verifier for PROOF.md
(Hannan-Harding conjecture, arXiv:1308.5020v1, Section 1).
"""
from __future__ import annotations

from collections import deque
from fractions import Fraction
import itertools
import math


def prime_factors_dict(n: int) -> dict[int, int]:
    d: dict[int, int] = {}
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            d[p] = d.get(p, 0) + 1
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        d[x] = d.get(x, 0) + 1
    return d


def B_formula(M: int) -> int:
    pf = prime_factors_dict(M)
    num = math.factorial(M)
    den = 1
    for p, f in pf.items():
        den *= math.factorial(f) * (math.factorial(p) ** f)
    assert num % den == 0
    return num // den


def gen_reg_partitions(elems: tuple[int, ...], block_size: int):
    """Generate all regular partitions of elems into blocks of size block_size."""
    if not elems:
        yield ()
        return
    first = elems[0]
    rest = elems[1:]
    for comb in itertools.combinations(rest, block_size - 1):
        blk = (first,) + comb
        rem = tuple(x for x in rest if x not in comb)
        for tail in gen_reg_partitions(rem, block_size):
            yield (blk,) + tail


def brute_blocks_count(M: int) -> int:
    """Count unordered factor s-tuples of prime block counts on {0..M-1}."""
    pf = prime_factors_dict(M)
    primes = sorted(pf.keys())
    # Generate all regular partitions A_i with prime number of blocks p in primes
    parts_by_p = {p: list(gen_reg_partitions(tuple(range(M)), M // p)) for p in primes}
    # Represent each partition as tuple of block IDs of length M
    def to_labels(part):
        lbl = [0] * M
        for i, blk in enumerate(part):
            for x in blk:
                lbl[x] = i
        return tuple(lbl)

    lbls_by_p = {p: [to_labels(pt) for pt in parts_by_p[p]] for p in primes}
    seq = []
    for p in primes:
        seq.extend([p] * pf[p])
    s = len(seq)

    # Count ordered factor s-tuples matching seq, then divide by prod f_i!
    ordered = 0
    def dfs(idx: int, cur_classes: list[list[int]]):
        nonlocal ordered
        if idx == s:
            ordered += 1
            return
        p = seq[idx]
        # Each current class has size cur_sz, must split evenly into p parts of size cur_sz//p
        cur_sz = len(cur_classes[0])
        sub_sz = cur_sz // p
        for lbl in lbls_by_p[p]:
            # Check each class splits evenly across 0..p-1
            ok = True
            next_classes = []
            for cls in cur_classes:
                buckets = [[] for _ in range(p)]
                for x in cls:
                    buckets[lbl[x]].append(x)
                if any(len(b) != sub_sz for b in buckets):
                    ok = False
                    break
                next_classes.extend(buckets)
            if ok:
                dfs(idx + 1, next_classes)

    dfs(0, [list(range(M))])
    div = 1
    for f in pf.values():
        div *= math.factorial(f)
    assert ordered % div == 0
    return ordered // div


def verify_step1_prime_types() -> None:
    # 1. Exact brute-force block count check for small M
    for M in (4, 6, 8, 9, 10):
        bf = brute_blocks_count(M)
        fm = B_formula(M)
        assert bf == fm, (M, bf, fm)
    # 2. Check strict monotonicity B(N/p1) > B(N/p2) for ALL N <= 1000 with Omega(N) >= 3
    checked_pairs = 0
    for N in range(8, 1001):
        pf = prime_factors_dict(N)
        if sum(pf.values()) < 3:
            continue
        ps = sorted(pf.keys())
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                assert B_formula(N // ps[i]) > B_formula(N // ps[j]), (N, ps[i], ps[j])
                checked_pairs += 1
    print(f"[PASS] Step 1 (Lemma 3.1): brute-force B(M) for M=4,6,8,9,10 exact; {checked_pairs} prime-pair inequalities for N<=1000 strict")


def f_q(q: int, d: int) -> int:
    return math.factorial(q * d) // math.factorial(d)


def partitions(n: int, max_val: int | None = None):
    if max_val is None:
        max_val = n
    if n == 0:
        yield ()
        return
    for x in range(min(n, max_val), 0, -1):
        for rest in partitions(n - x, x):
            yield (x,) + rest


def verify_step3_combinatorics_and_fact12() -> None:
    # 1. Verify Lemma 5.1(2) and 5.1(3) across all partitions
    part_checks = 0
    for q in (3, 5, 7, 11):
        for m in range(2, 13):
            M_qm = f_q(q, m - 1)
            # Check Lemma 5.1(2): same-first-spot upper bound
            for pt in partitions(m):
                if len(pt) < 2:
                    continue
                val = 1
                for d in pt:
                    val *= f_q(q, d)
                assert val % math.factorial(q) == 0
                val //= math.factorial(q)
                if pt == (m - 1, 1):
                    assert val == M_qm
                else:
                    assert val < M_qm, (q, m, pt, val, M_qm)
            # Check Lemma 5.1(3): U_full <= H(q, m, ell) < M_qm and strict log-convexity of H
            H_vals = {}
            for ell in range(1, m):
                H_vals[ell] = (f_q(q, ell) * (math.factorial(m - ell + 1) ** (q - 1))) // math.factorial(q)
                assert H_vals[ell] < M_qm, (q, m, ell, H_vals[ell], M_qm)
            for ell in range(2, m - 1):
                assert H_vals[ell] * H_vals[ell] < H_vals[ell - 1] * H_vals[ell + 1]
            for pt in partitions(m):
                if pt == (1,) * m:
                    continue
                counts: dict[int, int] = {}
                for s in pt:
                    counts[s] = counts.get(s, 0) + 1
                num = 1
                for s, ks in counts.items():
                    num *= f_q(q, ks) * (math.factorial(s) ** ((q - 1) * ks))
                assert num % math.factorial(q) == 0
                u_val = num // math.factorial(q)
                assert u_val <= H_vals[len(pt)] < M_qm
                part_checks += 1
    # Negative control: q=2, m=2 (|X|=8) has equality U_full = M_{2,2} = 2
    assert (f_q(2, 1) * (math.factorial(2) ** 1)) // math.factorial(2) == f_q(2, 1) == 2

    # 2. Direct Fact(12) (p=2, q=3, m=2) verification of Proposition 5.2!
    # Fix ONE 2-atomic relation a0 and test all its companions (2^5 = 32) plus sample other a's
    # Actually enumerate ALL 3-atoms on X={0..11} that commute with a0!
    # Better: on X=12, a 2-atom (a, A) has 6 blocks of size 2 and 2 blocks of size 6;
    # a 3-atom (b, B) has 4 blocks of size 3 and 3 blocks of size 4.
    # For fixed a0 = {(0,1),(2,3),(4,5),(6,7),(8,9),(10,11)}, there are 32 companions A.
    # Also take 5 other 2-atomic relations a1..a5 (1-swap, 2-swap, 3-swap, full-grid, random).
    X = tuple(range(12))
    a0 = tuple((2 * i, 2 * i + 1) for i in range(6))

    def to_rel_map(part):
        mp = [0] * 12
        for idx, blk in enumerate(part):
            for x in blk:
                mp[x] = idx
        return tuple(mp)

    def refines(p1, p2_map):
        return all(len({p2_map[x] for x in blk}) == 1 for blk in p1)

    def commutes(p1, p2):
        # Equivalence relations p1, p2 commute iff p1 o p2 is symmetric (equiv. union of grids)
        # Fast exact check: for each x, compute p1(p2(x)) and p2(p1(x))
        b1 = [None] * 12
        for blk in p1:
            s = frozenset(blk)
            for x in blk:
                b1[x] = s
        b2 = [None] * 12
        for blk in p2:
            s = frozenset(blk)
            for x in blk:
                b2[x] = s
        for x in range(12):
            s12 = set()
            for y in b2[x]:
                s12 |= b1[y]
            s21 = set()
            for y in b1[x]:
                s21 |= b2[y]
            if s12 != s21:
                return False
        return True

    def companions_of(part):
        # part has nb blocks of size bs; companions have bs blocks of size nb meeting each block once
        nb = len(part)
        bs = len(part[0])
        # Fix order of block 0 as anchor
        comps = []
        for perms in itertools.product(itertools.permutations(range(bs)), repeat=nb - 1):
            blks = [[] for _ in range(bs)]
            for r in range(bs):
                blks[r].append(part[0][r])
            for c_idx, perm in enumerate(perms, 1):
                for r in range(bs):
                    blks[perm[r]].append(part[c_idx][r])
            comps.append(tuple(tuple(sorted(b)) for b in sorted(blks)))
        return comps

    # All 3-atoms orthogonal to (a0, A0) where A0 = ({0,2,4,6,8,10}, {1,3,5,7,9,11})
    A0 = ((0, 2, 4, 6, 8, 10), (1, 3, 5, 7, 9, 11))
    A0_map = to_rel_map(A0)
    # Build ALL 3-atoms orthogonal to (a0, A0):
    # b partitions the 6 columns into 2 groups of 3 (10 ways), B has 3!=6 companions -> 60 3-atoms!
    orth_3atoms = []
    for grp1 in itertools.combinations(range(1, 6), 2):
        g1 = (0,) + grp1
        g2 = tuple(i for i in range(6) if i not in g1)
        b = (
            tuple(2 * i for i in g1),
            tuple(2 * i + 1 for i in g1),
            tuple(2 * i for i in g2),
            tuple(2 * i + 1 for i in g2),
        )
        # B matches g1 with g2 (3! = 6 ways)
        for perm in itertools.permutations(range(3)):
            B = tuple(
                tuple(sorted([2 * g1[r], 2 * g1[r] + 1, 2 * g2[perm[r]], 2 * g2[perm[r]] + 1]))
                for r in range(3)
            )
            B_map = to_rel_map(B)
            assert refines(a0, B_map) and refines(b, A0_map) and commutes(a0, b)
            orth_3atoms.append((b, B, B_map))
    assert len(orth_3atoms) == 60  # (6!)/(2!*3!) = 60

    # Check N_3((a0, A0), (a0, A)) for ALL 31 other companions A of a0!
    a0_comps = companions_of(a0)
    assert len(a0_comps) == 32
    max_same = 0
    eq6_count = 0
    for A in a0_comps:
        if A == A0:
            continue
        A_map = to_rel_map(A)
        cnt = sum(1 for (b, _, _) in orth_3atoms if refines(b, A_map))
        if cnt > max_same:
            max_same = cnt
        if cnt == 6:
            eq6_count += 1
        # Check exact characterization: cnt == 6 iff A differs from A0 on exactly 3 columns
        diff_cols = sum(1 for i in range(6) if (A_map[2 * i] == A_map[0]) != (A0_map[2 * i] == A0_map[0]))
        assert (cnt == 6) == (diff_cols == 3), (cnt, diff_cols)
    assert max_same == 6 and eq6_count == math.comb(5, 2) == 10  # fixing col 0, choose 2 of 5 (or 3 of 5) -> wait: 3 of 5!
    # Wait: diff_cols == 3 with col 0 fixed to 0 means 3 of {1..5} flipped => C(5,3) = 10! Exact!

    # Check N_3((a0, A0), (a1, A1)) for diverse a1 != a0 (all 60 orth_3atoms tested)!
    test_other_a = [
        # 1-swap (merges 2 cols)
        ((0, 3), (2, 1), (4, 5), (6, 7), (8, 9), (10, 11)),
        # 3 disjoint 2-col swaps (3 classes of size 2 => k_2 = 1 -> achieves U_full = 4!)
        ((0, 3), (2, 1), (4, 7), (6, 5), (8, 11), (10, 9)),
        # 2-atom orthogonal to (a0, A0) (3 classes of size 2 inside A0 rows)
        ((0, 2), (1, 3), (4, 6), (5, 7), (8, 10), (9, 11)),
        # 3-cycle of cols
        ((0, 3), (2, 5), (4, 1), (6, 9), (8, 11), (10, 7)),
        # 6-cycle of cols
        ((0, 3), (2, 5), (4, 7), (6, 9), (8, 11), (10, 1)),
    ]
    max_diff = 0
    for a1 in test_other_a:
        assert a1 != a0
        # Even ignoring A1 (just requiring a1 <= B and a1 commutes with b!)
        cnt_ub = sum(1 for (b, B, B_map) in orth_3atoms if refines(a1, B_map) and commutes(a1, b))
        assert cnt_ub < 6, (a1, cnt_ub)
        if cnt_ub > max_diff:
            max_diff = cnt_ub
    assert max_diff == 4  # sharp match to U_full(3, 2; (2,)) = 4 < 6!

    # Check connectivity of G_2 on all 32 companions of a0 (edges: diff_cols == 3)
    vis = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for mask in range(32):
            if (u ^ mask).bit_count() == 3 and mask not in vis:
                vis.add(mask)
                dq.append(mask)
    assert len(vis) == 32

    # 3. Verify odd-q single-column transposition path construction in (S_p)^{qm-1}
    for p, q, m in [(2, 3, 2), (3, 3, 2), (3, 3, 3), (3, 5, 3), (5, 3, 3)]:
        num_free = q * m - 1
        assert num_free >= q + 1
        # Simulate starting from id on all num_free columns, target col 0 gets transposition (0, 1)
        state = [tuple(range(p)) for _ in range(num_free)]
        def apply_tau(subset):
            assert len(subset) == q and len(set(subset)) == q
            for idx in subset:
                s = list(state[idx])
                s[0], s[1] = s[1], s[0]
                state[idx] = tuple(s)
        apply_tau(list(range(q)))
        for j in range(1, q, 2):
            pair = {j, j + 1}
            T = [c for c in range(num_free) if c not in pair][: q - 1]
            assert len(T) == q - 1
            apply_tau(T + [j])
            apply_tau(T + [j + 1])
        expected = [(1, 0) + tuple(range(2, p))] + [tuple(range(p)) for _ in range(num_free - 1)]
        assert state == expected
    print(f"[PASS] Step 3 (Lemma 5.1 & Prop 5.2): {part_checks} partition bounds strict, Fact(12) exact (6 vs <=4, 32/32 connected), odd-q path verified")


def check_orthogonal(N: int, a: tuple[tuple[int, ...], ...], A: tuple[tuple[int, ...], ...],
                     b: tuple[tuple[int, ...], ...], B: tuple[tuple[int, ...], ...]) -> None:
    """Verify (a, A) and (b, B) are orthogonal factor pairs on {0..N-1}."""
    def check_factor_pair(p1, p2):
        assert sum(len(blk) for blk in p1) == N and sum(len(blk) for blk in p2) == N
        assert len({x for blk in p1 for x in blk}) == N
        assert len({x for blk in p2 for x in blk}) == N
        assert len(p1) * len(p2) == N
        # Every block of p1 meets every block of p2 in a unique element
        s2 = [frozenset(blk) for blk in p2]
        for b1 in p1:
            sb1 = frozenset(b1)
            for sb2 in s2:
                assert len(sb1 & sb2) == 1

    check_factor_pair(a, A)
    check_factor_pair(b, B)
    # a <= B and b <= A
    B_map = [0] * N
    for idx, blk in enumerate(B):
        for x in blk:
            B_map[x] = idx
    A_map = [0] * N
    for idx, blk in enumerate(A):
        for x in blk:
            A_map[x] = idx
    assert all(len({B_map[x] for x in blk}) == 1 for blk in a)
    assert all(len({A_map[x] for x in blk}) == 1 for blk in b)
    # a o b == b o a
    ba = [frozenset()] * N
    for blk in a:
        s = frozenset(blk)
        for x in blk:
            ba[x] = s
    bb = [frozenset()] * N
    for blk in b:
        s = frozenset(blk)
        for x in blk:
            bb[x] = s
    for x in range(N):
        ab = set()
        for y in bb[x]:
            ab |= ba[y]
        ba_set = set()
        for y in ba[x]:
            ba_set |= bb[y]
        assert ab == ba_set


def verify_step4_second_coords() -> None:
    # Verify Proposition 6.1 explicit 3-cycle factor k-tuple witness f_2 (with NON-IDENTITY sigma_i!)
    # and all-coset parity-flipping b-commuting companion (a_eps, A) perp (b, B_eps) on |X|=27, 45, 54, 108
    for p, factor_list in [
        (3, [3, 3]),        # N = 27
        (3, [3, 5]),        # N = 45
        (3, [3, 3, 2]),     # N = 54 (2 | M)
        (3, [3, 3, 2, 2]),  # N = 108 (4 | M!)
    ]:
        M = math.prod(factor_list)
        N = p * M
        q = factor_list[0]
        assert q >= 3 and M >= 9
        coords = list(itertools.product(*(range(d) for d in factor_list)))
        assert len(coords) == M
        idx_of = {c: i for i, c in enumerate(coords)}

        def tau(x: int) -> int:
            return (x + 1) % 3 if x < 3 else x

        def tau_inv(x: int) -> int:
            return (x - 1) % 3 if x < 3 else x

        # mu on [M]: phi(mu(t)) = (tau(t_0), t_1, ...)
        mu = [idx_of[(tau(c[0]),) + c[1:]] for c in coords]
        assert mu != list(range(M))
        # Verify mu in A_M (even parity)
        seen = [False] * M
        parity = 0
        for i in range(M):
            if not seen[i]:
                clen = 0
                cur = i
                while not seen[cur]:
                    seen[cur] = True
                    cur = mu[cur]
                    clen += 1
                parity ^= (clen - 1) & 1
        assert parity == 0

        # Non-identity sigmas on rows 0..p-1 (sigma_0 = id, sigma_1 = non-commuting shift/reversal, etc.)
        sigmas = [list(range(M))]
        for j in range(1, p):
            # Non-trivial permutation that does NOT commute with mu
            sig = [(t * 2 + j) % M if math.gcd(2, M) == 1 else (M - 1 - ((t + j) % M)) for t in range(M)]
            assert sorted(sig) == list(range(M))
            sigmas.append(sig)
        # Ensure sigma_1 does NOT commute with mu so we genuinely test sigma_1 o mu vs mu o sigma_1!
        s1_mu = [sigmas[1][mu[t]] for t in range(M)]
        mu_s1 = [mu[sigmas[1][t]] for t in range(M)]
        assert s1_mu != mu_s1

        # Build f_1 and f_2 on X = [p] x [M] (encoded as j*M + u)
        # f_1(j, sigma_j(t)) = (j, coords[t])
        # f_2(j, sigma_j(t)) = (j, coords[t]) for j != 1; f_2(1, sigma_1(w)) = (1, tau_inv(w_0), w_1, ...)
        f1 = {}
        f2 = {}
        for j in range(p):
            for t, c in enumerate(coords):
                u = sigmas[j][t]
                x = j * M + u
                f1[x] = (j,) + c
                f2[x] = ((1, tau_inv(c[0])) + c[1:]) if j == 1 else ((j,) + c)

        # Check fixing coords 1..k-1 under f_2 recovers a' with sigma'_1 = sigma_1 o mu!
        a_prime_from_f2: dict[tuple[int, ...], set[int]] = {}
        for x, val in f2.items():
            a_prime_from_f2.setdefault(val[1:], set()).add(x)
        expected_a_prime = {
            frozenset(
                (j * M + (s1_mu[t] if j == 1 else sigmas[j][t])) for j in range(p)
            )
            for t in range(M)
        }
        assert {frozenset(v) for v in a_prime_from_f2.values()} == expected_a_prime

        # Check f_1 and f_2 induce the EXACT SAME coordinate-line relations b_2..b_k on X!
        for s in range(len(factor_list)):
            blocks_f1: dict[tuple[int, ...], set[int]] = {}
            blocks_f2: dict[tuple[int, ...], set[int]] = {}
            for x in range(N):
                v1 = f1[x]
                v2 = f2[x]
                k1 = (v1[0],) + v1[1 : s + 1] + v1[s + 2 :]
                k2 = (v2[0],) + v2[1 : s + 1] + v2[s + 2 :]
                blocks_f1.setdefault(k1, set()).add(x)
                blocks_f2.setdefault(k2, set()).add(x)
            assert {frozenset(v) for v in blocks_f1.values()} == {frozenset(v) for v in blocks_f2.values()}

        # Verify parity-flipping b-commuting companion (a_eps, A) perp (b, B_eps) exists in ALL 2^{p-1} cosets
        A_part = tuple(tuple(j * M + u for u in range(M)) for j in range(p))
        b_blocks_row = [
            tuple(idx_of[(x,) + rest] for x in range(q))
            for rest in itertools.product(*(range(d) for d in factor_list[1:]))
        ]
        b_part = tuple(
            tuple(j * M + u for u in blk)
            for j in range(p)
            for blk in b_blocks_row
        )
        flip = list(range(M))
        u0, v0 = b_blocks_row[0][0], b_blocks_row[0][1]
        flip[u0], flip[v0] = flip[v0], flip[u0]
        for eps in itertools.product((0, 1), repeat=p - 1):
            row_maps = [list(range(M))] + [flip if bit else list(range(M)) for bit in eps]
            a_eps = tuple(
                tuple(j * M + row_maps[j][t] for j in range(p))
                for t in range(M)
            )
            # Propagate transversal of b|_{A_1} (coordinate 0 = r) along a_eps to get B_eps
            B_eps = tuple(
                tuple(
                    j * M + row_maps[j][idx_of[(r,) + rest]]
                    for j in range(p)
                    for rest in itertools.product(*(range(d) for d in factor_list[1:]))
                )
                for r in range(q)
            )
            check_orthogonal(N, a_eps, A_part, b_part, B_eps)
    print("[PASS] Step 4 (Prop 6.1): 3-cycle f_2 witness (non-id sigma_i, sigma_i o mu) & all-coset (a_eps,A) perp (b,B_eps) verified for N=27,45,54,108")


def verify_step5_kneser_and_rigidity() -> None:
    # 1. Verify Lemma 7.1 exact formulas U_0, U_{1-merge}, U_{2,2}, U_3 and exact difference identity
    for p in range(3, 13):
        for m in range(3, 13):
            pm = p * m
            U0 = math.factorial(pm) // (math.factorial(p) * (math.factorial(m) ** p))
            U1 = Fraction(m - 1, pm - 1) * U0
            U3 = Fraction((m - 1) * (m - 2), (pm - 1) * (pm - 2)) * U0
            U22 = Fraction(m - 1, (pm - 1) * (pm - 2) * (pm - 3)) * (
                (m - 2) * (m - 3) + (p - 1) * m * (m - 1)
            ) * U0
            assert U1.denominator == 1 and U3.denominator == 1 and U22.denominator == 1
            diff = Fraction((m - 1) * (p - 1) * m, (pm - 1) * (pm - 2) * (pm - 3)) * U0
            assert U22 - U3 == diff > 0
            assert U1 > U22 > U3
            if p == 3 and m == 3:
                assert (U0, int(U1), int(U22), int(U3)) == (280, 70, 20, 10)

    # 2. Verify Lemma 7.2 unique common neighbor v* != b on concrete instances (N=18, 27, 45)
    for p, q, m in [(3, 3, 2), (3, 3, 3), (3, 5, 3)]:
        pm = p * m
        b = [frozenset(range(i * q, (i + 1) * q)) for i in range(pm)]
        # u modifies blocks 0, 1; b' modifies blocks 2, 3
        a0, a1 = sorted(b[0]), sorted(b[1])
        u_mod = [frozenset(a0[:-1] + [a1[0]]), frozenset(a1[1:] + [a0[-1]])]
        u = set(b[2:]) | set(u_mod)
        b2, b3 = sorted(b[2]), sorted(b[3])
        bp_mod = [frozenset(b2[:-1] + [b3[0]]), frozenset(b3[1:] + [b2[-1]])]
        bp = set(b[:2]) | set(b[4:]) | set(bp_mod)
        v_star = set(b[4:]) | set(u_mod) | set(bp_mod)
        assert len(u & v_star) == pm - 2 and len(bp & v_star) == pm - 2
        for x in u_mod:
            assert (x & b[0]) and (x & b[1])
        for x in bp_mod:
            assert (x & b[2]) and (x & b[3])
        common = set()
        u_list = sorted(u, key=lambda s: min(s))
        for i in range(pm):
            for j in range(i + 1, pm):
                union_ij = sorted(u_list[i] | u_list[j])
                fixed = u - {u_list[i], u_list[j]}
                if len(fixed & bp) < pm - 4:
                    continue
                for comb in itertools.combinations(union_ij[1:], q - 1):
                    c1 = frozenset((union_ij[0],) + comb)
                    c2 = frozenset(union_ij) - c1
                    if c1 == u_list[i] or c1 == u_list[j]:
                        continue
                    v = fixed | {c1, c2}
                    if len(v & bp) == pm - 2:
                        common.add(frozenset(v))
        assert common == {frozenset(b), frozenset(v_star)}, (p, q, m, len(common))

    # 3. Verify Lemma 7.3 Katona adjacent-swap uniqueness logic on (N, q) = (7,3), (9,3), (11,5), (27,3)
    for N, q in [(7, 3), (9, 3), (11, 5), (27, 3)]:
        assert N >= 2 * q + 1 and q >= 3
        pi = list(range(N))
        t = 0  # WLOG center element is x_0 = 0
        arcs_of = lambda ord_: [frozenset(ord_[(r + d) % N] for d in range(q)) for r in range(N)]
        pi_arcs = arcs_of(pi)
        F_arcs_pi = {pi_arcs[(t - d) % N] for d in range(q)}
        # Every adjacent swap (i, i+1) not touching x_0 (i not in {N-1, 0}) must force c(pi') == x_0
        for i in range(1, N - 1):
            pi_p = list(pi)
            pi_p[i], pi_p[(i + 1) % N] = pi_p[(i + 1) % N], pi_p[i]
            p_arcs = set(arcs_of(pi_p))
            surviving = F_arcs_pi & p_arcs
            assert len(surviving) >= q - 1 >= 2
            common_elems = set.intersection(*(set(a) for a in surviving))
            assert 0 in common_elems
            if i not in ((t - q) % N, (t + q - 1) % N):
                assert common_elems == {0}
            elif i == (t - q) % N:
                assert common_elems == {0, 1}
                # If c(pi') == 1, the arc {1..q} of pi' must be in F, disjoint from A_{t-q+1} in F_arcs_pi
                bad_arc = frozenset(range(1, q + 1))
                assert bad_arc in p_arcs and bad_arc.isdisjoint(pi_arcs[(t - q + 1) % N])
            else:  # i == (t + q - 1) % N
                assert common_elems == {0, N - 1}
                bad_arc = frozenset((t - q + d) % N for d in range(q))
                assert bad_arc in p_arcs and bad_arc.isdisjoint(pi_arcs[t])

    # 4. Verify Theorem 4.1 (Single-Prime Rigidity) concrete orthogonal factor-pair witnesses for Claims A & B
    for N, ell, ellp in [(12, 2, 3), (12, 3, 2), (18, 3, 3), (27, 3, 3), (30, 3, 5), (45, 3, 5), (54, 3, 2)]:
        m = N // (ell * ellp)
        assert m >= 2
        # Claim A: X = [ellp] x [ell*m] (encoded as r*(ell*m) + c); B = rows, b = cols
        ncols = ell * m
        B_A = tuple(tuple(r * ncols + c for c in range(ncols)) for r in range(ellp))
        b_A = tuple(tuple(r * ncols + c for r in range(ellp)) for c in range(ncols))
        # u = (0, 0), v = (0, 1) in same row of B, different cols -> put cols 0, 1 in group 0
        a_A = tuple(
            tuple(r * ncols + (g * ell + j) for j in range(ell))
            for r in range(ellp)
            for g in range(m)
        )
        A_A = tuple(
            tuple(r * ncols + (g * ell + j) for r in range(ellp) for g in range(m))
            for j in range(ell)
        )
        check_orthogonal(N, a_A, A_A, b_A, B_A)
        # Verify (u, v) = (0, 1) in same block of a_A
        assert any(0 in blk and 1 in blk for blk in a_A)

        # Claim B: X = [ellp] x [ell*m] (ell1=ell, ell2=ellp); B = rows, b = cols; u=(0,0), v=(0,m) in diff cols
        # Group cols into ell groups H_0..H_{ell-1} of size m so col 0 in H_0 and col m in H_1
        A_B = tuple(
            tuple(r * ncols + (i * m + t) for r in range(ellp) for t in range(m))
            for i in range(ell)
        )
        a_B = tuple(
            tuple(r * ncols + (i * m + t) for i in range(ell))
            for r in range(ellp)
            for t in range(m)
        )
        check_orthogonal(N, a_B, A_B, b_A, B_A)
        # Verify u=0 and v=m are in DIFFERENT blocks of A_B
        assert not any(0 in blk and m in blk for blk in A_B)

    print("[PASS] Step 5 (Lemmas 7.1-7.3 & Thm 4.1): exact U_22-U_3 identity (p,m=3..12), unique common neighbor (N=18,27,45), Katona swaps, concrete Claim A/B witnesses verified")


def main() -> None:
    verify_step1_prime_types()
    verify_step3_combinatorics_and_fact12()
    verify_step4_second_coords()
    verify_step5_kneser_and_rigidity()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
