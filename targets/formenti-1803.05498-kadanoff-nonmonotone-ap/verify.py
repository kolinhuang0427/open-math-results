#!/usr/bin/env python3
"""Exact verifier for formenti-1803.05498-kadanoff-nonmonotone-ap.

Verifies:
1. Primary paper worked examples (arXiv:1803.05498v1, ap.tex).
2. Non-monotone separating witness (s_i = -1 vs s_i = 0).
3. Lemma 1/2/3 (at-most-once firing, support in {1..m}, order independence, lfp(F) equality)
   and Bekic NC^1 summary merge exactness across p in {1,2,3,4,5}, small/edge n, and
   exhaustive small configurations (p=1,2,3) plus randomized extreme negative slopes.
4. Associativity of the finite-monoid merge operator.
"""
import itertools
import random
import sys


def simulate_kadanoff(s_init, p, mode="lifo"):
    """Simulate dropping 1 grain on column 1 (index 0) on Z, returning (ap_slope, ap_recv, fired, s_final)."""
    m = len(s_init)
    s = {i: int(s_init[i]) for i in range(m)}
    s[0] = s.get(0, 0) + 1
    s[-1] = -1
    fired = {}
    steps = 0
    while True:
        unstable = [i for i, v in s.items() if v > p]
        if not unstable:
            break
        if mode == "lifo":
            i = unstable[-1]
        elif mode == "fifo":
            i = unstable[0]
        else:
            i = mode.choice(unstable)
        s[i] -= p + 1
        s[i - 1] = s.get(i - 1, 0) + p
        s[i + p] = s.get(i + p, 0) + 1
        fired[i] = fired.get(i, 0) + 1
        steps += 1
        assert fired[i] == 1, f"Column {i} fired twice: p={p}, s={s_init}"
        assert 0 <= i < m, f"Column {i} outside 0..{m-1}: p={p}, s={s_init}"
        assert steps <= m, f"Exceeded m steps: p={p}, s={s_init}"
    # For k = m + kappa (1-based), 0-based index is m - 1 + kappa.
    # Measure slope increase caused by firing (excludes the initial input grain at index 0 when m == 0).
    ap_slope = tuple(
        (s.get(m - 1 + kappa, 0) - (1 if (m == 0 and kappa == 1) else 0)) > 0
        for kappa in range(1, p + 1)
    )
    # Grain received at column k (1-based m + kappa) iff some j in [k-p, k-1] fired
    ap_recv = tuple(
        any(fired.get(m - 1 + kappa - d, 0) > 0 for d in range(1, p + 1))
        for kappa in range(1, p + 1)
    )
    return ap_slope, ap_recv, fired, s


def lfp_operator(s_init, p):
    m = len(s_init)
    z = [0] * m
    while True:
        nz = []
        for i in range(m):
            z_ip1 = z[i + 1] if i + 1 < m else 0
            z_imp = z[i - p] if i - p >= 0 else 0
            s0 = s_init[i] + (1 if i == 0 else 0)
            nz.append(1 if s0 + p * z_ip1 + z_imp > p else 0)
        if nz == z:
            return z
        z = nz


def leaf_summary(s_val, is_first, p):
    delta = 1 if is_first else 0
    size = 1 << p
    L = [[0, 0] for _ in range(size)]
    M = [[0, 0] for _ in range(size)]
    mask = size - 1
    for u in range(size):
        u0 = (u >> (p - 1)) & 1
        for v in (0, 1):
            xi = 1 if (s_val + delta + p * v + u0 > p) else 0
            L[u][v] = xi
            M[u][v] = ((u << 1) | xi) & mask
    return (L, M)


def merge_summary(s1, s2, p):
    L1, M1 = s1
    L2, M2 = s2
    size = 1 << p
    L = [[0, 0] for _ in range(size)]
    M = [[0, 0] for _ in range(size)]
    for u in range(size):
        for v in (0, 1):
            w, z = 0, 0
            for _ in range(p + 1):
                nw = M1[u][z]
                nz = L2[w][v]
                if nw == w and nz == z:
                    break
                w, z = nw, nz
            assert M1[u][z] == w and L2[w][v] == z, "Kleene failed to converge in p+1 steps"
            L[u][v] = L1[u][z]
            M[u][v] = M2[w][v]
    return (L, M)


def nc1_solve(s_init, p):
    if not s_init:
        return (False,) * p, (False,) * p
    nodes = [leaf_summary(s_init[i], i == 0, p) for i in range(len(s_init))]
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                nxt.append(merge_summary(nodes[i], nodes[i + 1], p))
            else:
                nxt.append(nodes[i])
        nodes = nxt
    _, M_all = nodes[0]
    w = M_all[0][0]
    ap_slope = tuple(bool((w >> (p - kappa)) & 1) for kappa in range(1, p + 1))
    ap_recv = tuple(
        any(bool((w >> bit) & 1) for bit in range(p - kappa + 1))
        for kappa in range(1, p + 1)
    )
    return ap_slope, ap_recv


def check_case(s, p, rng):
    assert all(isinstance(v, int) and v <= p for v in s)
    sl1, rv1, f1, _ = simulate_kadanoff(s, p, "lifo")
    sl2, rv2, f2, _ = simulate_kadanoff(s, p, "fifo")
    sl3, rv3, f3, _ = simulate_kadanoff(s, p, rng)
    assert sl1 == sl2 == sl3 and rv1 == rv2 == rv3 and f1 == f2 == f3
    z = lfp_operator(s, p)
    for i in range(len(s)):
        assert f1.get(i, 0) == z[i]
    sl_nc, rv_nc = nc1_solve(s, p)
    assert sl_nc == sl1, f"Slope mismatch p={p} s={s}: {sl_nc} vs {sl1}"
    assert rv_nc == rv1, f"Recv mismatch p={p} s={s}: {rv_nc} vs {rv1}"


def main():
    rng = random.Random(20261227)

    # 1. Worked examples from arXiv:1803.05498v1 ap.tex
    sl, _, _, _ = simulate_kadanoff([2, 0, 2, 1, 1, 2, 1, 0, 2], 2)
    assert sl == (False, False) and nc1_solve([2, 0, 2, 1, 1, 2, 1, 0, 2], 2)[0] == sl

    sl, _, _, _ = simulate_kadanoff([3, 0, 2, 3, 1, 3, 1], 3)
    assert sl == (True, True, False) and nc1_solve([3, 0, 2, 3, 1, 3, 1], 3)[0] == sl

    sl, _, _, _ = simulate_kadanoff([2, 0, 2, 2, 1, 2, 2], 2)
    assert sl == (False, False) and nc1_solve([2, 0, 2, 2, 1, 2, 2], 2)[0] == sl

    # 2. Non-monotone separating witness (s_4 = 0 vs s_4 = -1)
    sl_zero, _, _, _ = simulate_kadanoff([2, 1, 2, 0, 2], 2)
    sl_neg, _, _, _ = simulate_kadanoff([2, 1, 2, -1, 2], 2)
    assert sl_zero == (True, True) and sl_neg == (False, True)
    assert nc1_solve([2, 1, 2, 0, 2], 2)[0] == sl_zero
    assert nc1_solve([2, 1, 2, -1, 2], 2)[0] == sl_neg

    # 3. Edge cases including empty, length < p, s_1 = -1, huge negative slopes
    total = 5
    for p in (1, 2, 3, 4, 5):
        for s in (
            [],
            [p],
            [0],
            [-1],
            [-1] + [p] * (p + 2),
            [p] * (p - 1),
            [p] * (3 * p + 2),
            [p, -(10**50), p, 0, p],
        ):
            check_case(s, p, rng)
            total += 1

    # 4. Exhaustive over s in {-1, 0, ..., p}^m for small (p, m)
    for p, max_m in ((1, 6), (2, 5), (3, 3)):
        alphabet = list(range(-1, p + 1))
        for m in range(1, max_m + 1):
            for s in itertools.product(alphabet, repeat=m):
                check_case(s, p, rng)
                total += 1

    # 5. Randomized stress tests including large negative values and mixed slopes
    for p in (1, 2, 3, 4, 5):
        for m in (1, 2, 3, 7, 15, 25):
            for _ in range(40):
                s = [rng.randint(-2, p) for _ in range(m)]
                check_case(s, p, rng)
                total += 1

    # 6. Explicit associativity check on random triples of summaries
    assoc = 0
    for p in (1, 2, 3, 4):
        for _ in range(50):
            def rand_sum(first):
                ln = rng.randint(1, 6)
                arr = [rng.randint(-2, p) for _ in range(ln)]
                acc = leaf_summary(arr[0], first, p)
                for idx in range(1, ln):
                    acc = merge_summary(acc, leaf_summary(arr[idx], False, p), p)
                return acc
            A, B, C = rand_sum(True), rand_sum(False), rand_sum(False)
            assert merge_summary(merge_summary(A, B, p), C, p) == merge_summary(A, merge_summary(B, C, p), p)
            assoc += 1

    print(f"PASS ({total} configuration checks, {assoc} associativity checks)")


if __name__ == "__main__":
    main()
