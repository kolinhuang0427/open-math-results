#!/usr/bin/env python3
"""Exact-arithmetic verifier for targets/hemaspaandra-1997-sdh-ch-up-oracle.

Verifies:
1. For k = 1..8, the explicit topological-interleaving C_m sequence of length 2^k + k - 2
   computes PARITY_k(b_1, ..., b_k) on all 2^k assignments in {0,1}^k.
2. For k = 1..8, the inductive F_2-polynomial for C_k(b_1, ..., b_k) has exact ANF
   sparsity S(k) = (2^(k+1)-1)//3 (k odd) or (2^(k+1)-2)//3 (k even), and agrees
   with the alternating formula C_k on all 2^k assignments in {0,1}^k.
3. For k = 1..4, exhaustive BFS over all alternating monotone-monomial expressions
   confirms the lower bound (no solution of length < 2^k + k - 2 for k=1..4,
   and in particular none of length < 2^k - 1 for odd k or < 2^k for even k).
"""
from __future__ import annotations

from collections import deque
from itertools import combinations


def build_sd_to_ch_sequence(k: int) -> list[int | None]:
    """Explicit topological-sort alternating sequence of length 2^k + k - 2.

    Subsets of {0, ..., k-1} are encoded as bitmasks (0..2^k - 1), and None
    represents the empty set (constant 0) inserted for parity alignment.
    """
    assert k >= 1
    seq: list[int | None] = [1]  # {0} at 1-based position 1 (odd)
    if k == 1:
        return seq
    seq.append(None)  # dummy 0 at 1-based position 2 (even)
    for r in range(1, k):
        if r >= 2:
            # Transition between level r-1 and level r requires one dummy 0
            seq.append(None)
        for comb in combinations(range(1, k), r):
            s_mask = 0
            for x in comb:
                s_mask |= 1 << x
            seq.append(s_mask)
            seq.append(s_mask | 1)
    return seq


def eval_ch_sequence_on_cube(seq: list[int | None], k: int) -> bool:
    """Verify exact equality with PARITY_k on all 2^k inputs in {0,1}^k."""
    n_inputs = 1 << k
    for x in range(n_inputs):
        val = 0
        for idx, s_mask in enumerate(seq):
            bit = 0 if s_mask is None else (1 if (x & s_mask) == s_mask else 0)
            if idx % 2 == 0:  # 1-based odd: union
                val = val | bit
            else:             # 1-based even: intersection with complement
                val = val & (1 - bit)
        expected = x.bit_count() & 1
        if val != expected:
            return False
    return True


def build_ck_anf_masks(k: int) -> set[int]:
    """Build the exact set of F_2-monomials (bitmasks) in the ANF of C_k."""
    # C_1 = b_0
    poly: set[int] = {1}
    for i in range(1, k):
        var_mask = 1 << i
        if i % 2 == 1:
            # C_{2t} = C_{2t-1} & ~b_i = C_{2t-1} XOR (C_{2t-1} * b_i)
            shifted = {m | var_mask for m in poly}
            poly = poly ^ shifted
        else:
            # C_{2t+1} = C_{2t} | b_i = C_{2t} XOR b_i XOR (C_{2t} * b_i)
            shifted = {m | var_mask for m in poly}
            poly = poly ^ {var_mask} ^ shifted
    return poly


def verify_ck_anf(k: int) -> tuple[bool, int]:
    """Verify C_k ANF matches alternating C_k formula on {0,1}^k and return sparsity."""
    poly = build_ck_anf_masks(k)
    n_inputs = 1 << k
    for x in range(n_inputs):
        # Evaluate alternating C_k directly
        val = (x >> 0) & 1
        for i in range(1, k):
            bi = (x >> i) & 1
            if i % 2 == 1:
                val = val & (1 - bi)
            else:
                val = val | bi
        # Evaluate F_2 polynomial
        anf_val = 0
        for m in poly:
            if (x & m) == m:
                anf_val ^= 1
        if val != anf_val:
            return False, len(poly)
    return True, len(poly)


def bfs_min_ch_length(k: int) -> int:
    """Exhaustive BFS for minimum alternating monotone-monomial length of PARITY_k."""
    n_inputs = 1 << k
    all_ones = (1 << n_inputs) - 1
    monos = {0}
    for s_mask in range(n_inputs):
        m = 0
        for x in range(n_inputs):
            if (x & s_mask) == s_mask:
                m |= 1 << x
        monos.add(m)
    mono_list = sorted(monos)
    target = sum((1 << x) for x in range(n_inputs) if (x.bit_count() & 1) == 1)

    dist: dict[tuple[int, int], int] = {}
    q: deque[tuple[int, int]] = deque()
    for m in mono_list:
        if m == target:
            return 1
        st = (m, 1)
        dist[st] = 1
        q.append(st)
    while q:
        s, next_op = q.popleft()
        d = dist[(s, next_op)]
        for m in mono_list:
            ns = (s & (~m & all_ones)) if next_op == 1 else (s | m)
            if ns == target:
                return d + 1
            nxt = (ns, 1 - next_op)
            if nxt not in dist:
                dist[nxt] = d + 1
                q.append(nxt)
    raise RuntimeError(f"No solution found for k={k}")


def main() -> None:
    all_ok = True
    for k in range(1, 9):
        seq = build_sd_to_ch_sequence(k)
        expected_len = (1 << k) + k - 2
        ok_len = len(seq) == expected_len
        ok_eval = eval_ch_sequence_on_cube(seq, k)
        ok_ck, sparsity = verify_ck_anf(k)
        expected_sk = ((1 << (k + 1)) - 1) // 3 if (k % 2 == 1) else ((1 << (k + 1)) - 2) // 3
        ok_sk = sparsity == expected_sk
        print(
            f"k={k}: SD->CH len={len(seq)} (expected {expected_len}, match={ok_len}, valid={ok_eval}); "
            f"CH->SD sparsity={sparsity} (expected {expected_sk}, match={ok_sk}, valid={ok_ck})"
        )
        all_ok = all_ok and ok_len and ok_eval and ok_ck and ok_sk

    for k in range(1, 5):
        opt = bfs_min_ch_length(k)
        expected_opt = (1 << k) + k - 2
        lb = (1 << k) - 1 if (k % 2 == 1) else (1 << k)
        ok_bfs = (opt == expected_opt) and (opt >= lb)
        print(f"k={k}: exhaustive BFS min CH length={opt} (expected {expected_opt}, lower_bound={lb}, match={ok_bfs})")
        all_ok = all_ok and ok_bfs

    if all_ok:
        print("PASS")
    else:
        print("FAIL")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
