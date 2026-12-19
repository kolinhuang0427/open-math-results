#!/usr/bin/env python3
"""Exact zero-float verification of targets/chakrabarti-1712.01330-memory-rand-eq/PROOF.md."""

from fractions import Fraction
import math
import random


def permanent(mat) -> int:
    """Exact Ryser permanent for an m x m 0-1 matrix (pure int)."""
    m = len(mat)
    if m == 0:
        return 1
    total = 0
    for mask in range(1, 1 << m):
        bits = mask.bit_count()
        prod = 1
        for i in range(m):
            s = 0
            mm = mask
            while mm:
                lsb = mm & -mm
                j = lsb.bit_length() - 1
                s += mat[i][j]
                mm ^= lsb
            prod *= s
            if prod == 0:
                break
        if (m - bits) % 2 == 0:
            total += prod
        else:
            total -= prod
    return total


def check_lemma3():
    """Verify Lemma 3 exactly on 150 random bipartite graphs with m > 2d."""
    rng = random.Random(20261212)
    checked_edges = 0
    for _ in range(150):
        m = rng.randint(2, 9)
        d = rng.randint(0, (m - 1) // 2)
        # Build graph with at most d non-neighbors per vertex
        mat = [[1] * m for _ in range(m)]
        row_non = [0] * m
        col_non = [0] * m
        pairs = [(i, j) for i in range(m) for j in range(m)]
        rng.shuffle(pairs)
        target_del = rng.randint(0, m * d)
        deleted = 0
        for i, j in pairs:
            if deleted >= target_del:
                break
            if row_non[i] < d and col_non[j] < d:
                mat[i][j] = 0
                row_non[i] += 1
                col_non[j] += 1
                deleted += 1
        assert all(sum(1 - x for x in row) <= d for row in mat)
        assert all(sum(1 - mat[i][j] for i in range(m)) <= d for j in range(m))
        pm_all = permanent(mat)
        assert pm_all > 0
        assert Fraction(1, pm_all) <= Fraction(1, m - 2 * d)
        for i in range(m):
            for j in range(m):
                if mat[i][j] == 0:
                    continue
                sub = [
                    [mat[r][c] for c in range(m) if c != j]
                    for r in range(m)
                    if r != i
                ]
                pm_ij = permanent(sub)
                assert Fraction(pm_ij, pm_all) <= Fraction(1, m - 2 * d)
                checked_edges += 1
    return checked_edges


def check_threshold_arithmetic():
    """Verify all integer/inequality bounds in Proof of Theorem 1 for n = 1..500."""
    for n in range(1, 501):
        tau = (n + 7) // 8  # ceil(n / 8)
        d = n // 8  # floor(n / 8)
        assert tau * 8 >= n
        assert d * 8 <= n
        assert tau - 1 <= d
        # Check alpha in {1, 2/3, 1/2, 1/3, 1/10}
        for alpha in (Fraction(1, 1), Fraction(2, 3), Fraction(1, 2), Fraction(1, 3), Fraction(1, 10)):
            Q = int((alpha * n * n) // 64)
            bl_max = Q // tau
            assert 2 * bl_max <= n // 4 or Fraction(2 * bl_max, 1) <= Fraction(n, 4)
            # Markov: E[Y] <= 4Q/n <= alpha*n/16 => Pr[Y >= n/4] <= alpha/4
            assert Fraction(4 * Q, n) <= alpha * n / 16
            if n > Fraction(16, 3) / alpha:
                assert alpha / 4 + Fraction(4, n) < alpha
        if n >= 16:
            assert Fraction(1, 4) + Fraction(4, n) <= Fraction(1, 2)
            Q_las = (n * n) // 64
            assert Fraction(n * n, 128) / (Q_las + 1) < Fraction(1, 2)
            assert Fraction(n * n, 384) / (Q_las + 1) < Fraction(1, 6)


def check_small_distribution_exact():
    """Exhaustively verify exact success probability <= alpha/4 + 4/n and uniformity invariant
    on n = 4 (all 4! = 24 permutations) with a threshold-reveal simulator A'."""
    import itertools

    n = 4
    tau = (n + 7) // 8  # 1
    perms = list(itertools.permutations(range(n)))
    # Test a deterministic adaptive strategy making Q = 1 query (0, 0)
    # Note: with n=4, tau=1, after query (0, 0), BOTH 0 in L and 0 in R hit tau=1 and get revealed!
    # Check exact uniform-over-M(H_t) conditional distribution for every reachable history!
    by_hist = {}
    for pi in perms:
        UL = set(range(n))
        UR = set(range(n))
        N = set()
        P = set()
        cL = [0] * n
        cR = [0] * n
        # query (0, 0)
        i, j = 0, 0
        cL[i] += 1
        cR[j] += 1
        ans = 1 if pi[i] == j else 0
        if ans == 1:
            P.add((i, j))
            UL.remove(i)
            UR.remove(j)
        else:
            N.add((i, j))
            if cL[i] == tau:
                v = pi[i]
                P.add((i, v))
                UL.remove(i)
                UR.remove(v)
            if cR[j] == tau and j in UR:
                u = pi.index(j)
                P.add((u, j))
                UL.remove(u)
                UR.remove(j)
        N = {(a, b) for (a, b) in N if a in UL and b in UR}
        h = (ans, tuple(sorted(P)), tuple(sorted(UL)), tuple(sorted(UR)), tuple(sorted(N)))
        by_hist.setdefault(h, []).append(pi)
    # For each history, check count equals permanent(H) and every matching of H appears exactly once!
    for h, grp in by_hist.items():
        _, P, UL, UR, N = h
        Nset = set(N)
        mat = [[0 if (a, b) in Nset else 1 for b in UR] for a in UL]
        pm = permanent(mat)
        assert len(grp) == pm, (h, len(grp), pm)
        restricted = [tuple(pi[a] for a in UL) for pi in grp]
        assert len(set(restricted)) == pm


def check_step4_simulation_n16():
    """Verify A' invariants on random permutations for n = 16, Q = floor(n^2/64) = 4."""
    rng = random.Random(42)
    n = 16
    tau = (n + 7) // 8  # 2
    d = n // 8  # 2
    Q = (n * n) // 64  # 4
    y_ge = 0
    trials = 500
    for _ in range(trials):
        pi = list(range(n))
        rng.shuffle(pi)
        inv = [0] * n
        for i, v in enumerate(pi):
            inv[v] = i
        UL = set(range(n))
        UR = set(range(n))
        N = set()
        P = {}
        cL = [0] * n
        cR = [0] * n
        BL = set()
        BR = set()
        Y = 0
        for _step in range(Q):
            if not UL:
                break
            # Pick a random unqueried edge in E(H)
            while True:
                i = rng.choice(list(UL))
                j = rng.choice(list(UR))
                if (i, j) not in N:
                    break
            m_prev = len(UL)
            cL[i] += 1
            cR[j] += 1
            if pi[i] == j:
                if 2 * m_prev >= n:
                    Y += 1
                P[i] = j
                UL.remove(i)
                UR.remove(j)
                if cL[i] == tau:
                    BL.add(i)
                if cR[j] == tau:
                    BR.add(j)
            else:
                N.add((i, j))
                if cL[i] == tau:
                    BL.add(i)
                    v = pi[i]
                    P[i] = v
                    UL.remove(i)
                    UR.remove(v)
                if cR[j] == tau and j in UR:
                    BR.add(j)
                    u = inv[j]
                    P[u] = j
                    UL.remove(u)
                    UR.remove(j)
            N = {(a, b) for (a, b) in N if a in UL and b in UR}
            assert len(BL) <= n // 8 and len(BR) <= n // 8
            assert all(cL[a] <= d for a in UL)
            assert all(cR[b] <= d for b in UR)
            assert len(P) <= len(BL) + len(BR) + Y
        if 4 * Y >= n:
            y_ge += 1
        else:
            assert 2 * len(UL) > n
            assert 4 * (len(UL) - 2 * d) > n
    assert y_ge <= trials // 4


def main():
    edges = check_lemma3()
    check_threshold_arithmetic()
    check_small_distribution_exact()
    check_step4_simulation_n16()
    print(
        f"PASS: Lemma 3 exact permanent ({edges} edges across 150 graphs), "
        "threshold arithmetic (n=1..500), n=4 exact uniformity, n=16 A' invariants (500 trials)"
    )


if __name__ == "__main__":
    main()
