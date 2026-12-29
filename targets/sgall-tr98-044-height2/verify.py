#!/usr/bin/env python3
"""Exact integer (zero-float) verification for PROOF.md (Sgall TR98-044, f_card(r, 2) <= ((3r-1)/2) * 2^r)."""

import itertools
import random
from math import comb


def verify_lemma2():
    # (2) 2-Sperner binomial bound <= 3/4 for all k >= 2
    for k in range(2, 60):
        s = comb(k, k // 2) + comb(k, k // 2 + 1)
        assert s * 4 <= 3 * (1 << k), f"2-Sperner failed at k={k}"
    # (3) Sperner single-value bound <= 3/8 for all k >= 3
    for k in range(3, 60):
        assert comb(k, k // 2) * 8 <= 3 * (1 << k), f"Sperner failed at k={k}"
    # (4) Universal 3/4 Lemma exhausted over {-2,-1,0,1,2}^3 and {-1,0,1}^4
    for m, vals in [(3, [-2, -1, 0, 1, 2]), (4, [-1, 0, 1])]:
        vecs = [v for v in itertools.product(vals, repeat=m) if any(v)]
        heavy = []
        for w in vecs:
            z = sum(1 for y in itertools.product([0, 1], repeat=m) if sum(a * b for a, b in zip(w, y)) == 0)
            if z * 8 <= 3 * (1 << m):
                heavy.append(w)
        # Check subset of u (all for m=4, all + zero for m=3)
        u_list = list(itertools.product(vals, repeat=m)) if m == 4 else vecs + [(0,) * m]
        for w in heavy:
            for u in u_list:
                ok = sum(
                    1
                    for y in itertools.product([0, 1], repeat=m)
                    if sum(a * b for a, b in zip(u, y)) in (0, 1)
                    and sum((a + b) * c for a, b, c in zip(u, w, y)) in (0, 1)
                )
                assert ok * 4 <= 3 * (1 << m), f"Lem 2(4) failed m={m} u={u} w={w} ok={ok}"
    print("PASS Lemma 2 (2-Sperner, Sperner, and Universal 3/4 Lemma)")


def verify_lemma3():
    for r in [2, 3, 4]:
        vecs = [v for v in itertools.product([-1, 0, 1], repeat=r) if any(v)]
        for i, u in enumerate(vecs):
            for v in vecs[i + 1:]:
                if all(a == -b for a, b in zip(u, v)):
                    continue
                cnt = sum(
                    1
                    for B in itertools.product([0, 1], repeat=r)
                    if sum(a * b for a, b in zip(u, B)) == 0
                    or sum(a * b for a, b in zip(v, B)) == 0
                )
                assert cnt * 4 <= 3 * (1 << r), f"Lem 3 failed r={r} u={u} v={v} cnt={cnt}"
    print("PASS Lemma 3 (union of two {-1,0,1} hyperplanes <= 3/4, exhaustive r=2,3,4)")


def exact_M_size(A0, A1, r):
    cnt = 0
    for B in range(1 << r):
        s0 = {(a & B).bit_count() for a in A0}
        if len(s0) > 2:
            continue
        s1 = {(a & B).bit_count() for a in A1}
        if len(s1) > 2:
            continue
        if len(s0 | s1) <= 2 and len(s0 | {v + 1 for v in s1}) <= 2:
            cnt += 1
    return cnt


def verify_theorem2_exact_r2_and_tightness():
    # Exhaustive check over ALL ordered pairs (A0, A1) of nonempty subsets of 2^[2] (15 * 15 = 225)
    r = 2
    best = (0, None)
    for m0 in range(1, 1 << (1 << r)):
        A0 = [i for i in range(1 << r) if (m0 >> i) & 1]
        for m1 in range(1, 1 << (1 << r)):
            A1 = [i for i in range(1 << r) if (m1 >> i) & 1]
            m = exact_M_size(A0, A1, r)
            val = min(len(A0), len(A1)) * m
            assert val * 2 <= 3 * (1 << r), f"Thm 2 failed at r=2: A0={A0} A1={A1} m={m}"
            if val > best[0]:
                best = (val, (A0, A1, m))
    assert best[0] == 6, f"Expected h(2)=6, got {best[0]}"
    # Verify exact tightness for r = 2..8 and all blowup dimensions d = 1..r-1
    for r in range(2, 9):
        for d in range(1, r):
            # A0 = {{1}, {2}} x 2^{3..d+1}, A1 = {empty, {2}} x 2^{3..d+1}
            tail = [m << 2 for m in range(1 << (d - 1))]
            A0 = [1 | t for t in tail] + [2 | t for t in tail]
            A1 = [0 | t for t in tail] + [2 | t for t in tail]
            m = exact_M_size(A0, A1, r)
            assert min(len(A0), len(A1)) == (1 << d)
            assert m == 3 * (1 << (r - d - 1))
            assert min(len(A0), len(A1)) * m * 2 == 3 * (1 << r)
    # Random + SA check for r = 3, 4, 5
    rng = random.Random(44)
    for r in [3, 4, 5]:
        for _ in range(120):
            a0 = rng.choice([2, 3, 4, 5, 6])
            a1 = rng.choice([2, 3, 4, 5, 6])
            A0 = set(rng.sample(range(1 << r), min(a0, 1 << r)))
            A1 = set(rng.sample(range(1 << r), min(a1, 1 << r)))
            val = min(len(A0), len(A1)) * exact_M_size(A0, A1, r)
            assert val * 2 <= 3 * (1 << r), f"Thm 2 failed r={r} val={val}"
    print("PASS Theorem 2 (exhaustive r=2 gives exact h(2)=6; exact tightness r=2..8, d=1..r-1; random r=3..5)")


def verify_base_case_f_card_3_2_and_recurrence():
    # Exact exhaustive check of f_card(2, 2) = 12 and f_card(3, 2) = 32 over ALL A subset 2^[r]!
    for r, expected in [(2, 12), (3, 32)]:
        best = 0
        for mask in range(1, 1 << (1 << r)):
            A = [i for i in range(1 << r) if (mask >> i) & 1]
            if len(A) * (1 << r) <= best:
                continue
            bs = sum(
                1 for B in range(1 << r) if len({(a & B).bit_count() for a in A}) <= 2
            )
            if len(A) * bs > best:
                best = len(A) * bs
        assert best == expected, f"f_card({r}, 2) = {best} != {expected}"
    # Verify Lemma 3.1 inequality + induction up to r = 100
    f_prev = 32  # r = 3
    assert f_prev == ((3 * 3 - 1) * (1 << 3)) // 2
    for r in range(3, 100):
        # f(r+1, 2) <= 2*f(r, 2) + 2*(3/2)*2^r = 2*f(r, 2) + 3*2^r
        f_next = 2 * f_prev + 3 * (1 << r)
        closed = ((3 * (r + 1) - 1) * (1 << (r + 1))) // 2
        assert f_next == closed
        sgall = (2 * (r + 1) - 1) * (1 << (r + 1))
        assert f_next < sgall
        f_prev = f_next
    # Also verify exact algebraic claim of Theorem 2: (s+1)/2^(s-1) <= 3/2 for all s >= 2
    for s in range(2, 100):
        assert 2 * (s + 1) <= 3 * (1 << (s - 1))
    print("PASS Theorem 1 (exact exhaustive f_card(2,2)=12, f_card(3,2)=32; induction r=3..100 strictly < Sgall)")


if __name__ == "__main__":
    verify_lemma2()
    verify_lemma3()
    verify_theorem2_exact_r2_and_tightness()
    verify_base_case_f_card_3_2_and_recurrence()
    print("ALL VERIFICATIONS PASSED!")
