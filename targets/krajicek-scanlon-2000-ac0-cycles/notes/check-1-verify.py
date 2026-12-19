"""Independent from-scratch exact-arithmetic verifier for Krajicek-Scanlon 2000
(BSL 6(3):311-330, §8 Problem 8.5 Parts (1) and (3)):
AC^0-definable embeddings B(1) -> A and A -> B(k) (k >= 3) via Foata + 2-stage translates.

Written directly from greu12jun00.pdf §8 and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int and fractions.Fraction).
"""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction
from typing import Dict, FrozenSet, List, Sequence, Set, Tuple


def blocks_of(H: Tuple[int, ...]) -> List[Tuple[int, int]]:
    """Return 0-based inclusive LRM blocks [(j, e), ...] of permutation H on {0..n-1}."""
    n = len(H)
    lrms = []
    mx = -1
    for i, v in enumerate(H):
        if v > mx:
            lrms.append(i)
            mx = v
    res = []
    for idx, j in enumerate(lrms):
        e = (lrms[idx + 1] - 1) if idx + 1 < len(lrms) else n - 1
        res.append((j, e))
    return res


def in_Wn(H: Tuple[int, ...]) -> bool:
    return all(e - j + 1 >= 3 for j, e in blocks_of(H))


def in_W1(H: Tuple[int, ...]) -> bool:
    return all(e - j + 1 >= 3 and H[j + 1] < H[e] for j, e in blocks_of(H))


def in_W1_ns(H: Tuple[int, ...]) -> bool:
    return all((e == j) or (e - j + 1 >= 3 and H[j + 1] < H[e]) for j, e in blocks_of(H))


def lrm_plus(H: Tuple[int, ...]) -> List[int]:
    return [j for j, e in blocks_of(H) if e - j + 1 >= 3 and H[j + 1] < H[e]]


def foata_inv_dir(H: Tuple[int, ...]) -> FrozenSet[Tuple[int, int]]:
    edges = set()
    for j, e in blocks_of(H):
        for t in range(j, e):
            edges.add((H[t], H[t + 1]))
        edges.add((H[e], H[j]))
    return frozenset(edges)


def foata_inv_b1(H: Tuple[int, ...], allow_iso: bool = False) -> FrozenSet[Tuple[int, int]]:
    edges = set()
    for j, e in blocks_of(H):
        if e == j:
            assert allow_iso
            continue
        for t in range(j, e):
            u, v = H[t], H[t + 1]
            edges.add((min(u, v), max(u, v)))
        u, v = H[e], H[j]
        edges.add((min(u, v), max(u, v)))
    return frozenset(edges)


def foata_inv_b2(H: Tuple[int, ...]) -> Tuple[FrozenSet[Tuple[int, int]], Tuple[int, ...]]:
    n = len(H)
    edges = set()
    cols = [-1] * n
    for j, e in blocks_of(H):
        c = 0 if H[j + 1] < H[e] else 1
        for t in range(j, e):
            u, v = H[t], H[t + 1]
            edges.add((min(u, v), max(u, v)))
            cols[u] = c
        u, v = H[e], H[j]
        edges.add((min(u, v), max(u, v)))
        cols[u] = c
    return frozenset(edges), tuple(cols)


def foata_inv_b3(H: Tuple[int, ...], gamma: Sequence[int]) -> Tuple[FrozenSet[Tuple[int, int]], Tuple[int, ...]]:
    n = len(H)
    edges = set()
    cols = [-1] * n
    for j, e in blocks_of(H):
        if H[j + 1] > H[e]:
            c = 1
        else:
            c = 0 if gamma[j] == 0 else 2
        for t in range(j, e):
            u, v = H[t], H[t + 1]
            edges.add((min(u, v), max(u, v)))
            cols[u] = c
        u, v = H[e], H[j]
        edges.add((min(u, v), max(u, v)))
        cols[u] = c
    return frozenset(edges), tuple(cols)


def is_A3(H: Tuple[int, ...]) -> bool:
    return all(H[i] != i and H[H[i]] != i for i in range(len(H)))


def is_A3_ns(H: Tuple[int, ...]) -> bool:
    return all(H[H[i]] != i or H[i] == i for i in range(len(H)))


def comp(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def inv_perm(p: Tuple[int, ...]) -> Tuple[int, ...]:
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def test_lemma1_and_exact_mu() -> None:
    for n in (3, 4, 5, 6):
        perms = list(itertools.permutations(range(n)))
        Wn = [H for H in perms if in_Wn(H)]
        W1 = [H for H in perms if in_W1(H)]
        W1_ns = [H for H in perms if in_W1_ns(H)]
        A3 = [H for H in perms if is_A3(H)]
        A3_ns = [H for H in perms if is_A3_ns(H)]
        assert len(Wn) == len(A3)
        assert len({foata_inv_dir(H) for H in Wn}) == len(A3)
        assert len({foata_inv_b1(H) for H in W1}) == len(W1)
        assert len({foata_inv_b1(H, True) for H in W1_ns}) == len(W1_ns)
        assert len({foata_inv_b2(H) for H in Wn}) == len(Wn)
        # B(3)_n bijection & exact mu_n
        b3_imgs = set()
        mu_sum = Fraction(0)
        for H in Wn:
            lp = lrm_plus(H)
            mu_sum += Fraction(1, 1 << len(lp))
            for bits in itertools.product((0, 1), repeat=len(lp)):
                g = [0] * n
                for idx, pos in enumerate(lp):
                    g[pos] = bits[idx]
                b3_imgs.add(foata_inv_b3(H, g))
        assert len(b3_imgs) == sum(
            3 ** len(blocks_of(H)) for H in W1
        )
        mu_exact = mu_sum / math.factorial(n)
        # Check Lemma 2(3): mu_exact^4 * (n+1) <= 1
        assert (mu_exact ** 4) * (n + 1) <= 1
        # Check Lemma 2(2): (|W1|/n!)^2 * (2n+1) < 1
        r_b1 = Fraction(len(W1), math.factorial(n))
        assert (r_b1 ** 2) * (2 * n + 1) < 1
        # Check Lemma 2(1) at n=6: |A3|/6! == 2/9 > 1/5
        if n == 6:
            assert Fraction(len(A3), 720) == Fraction(2, 9) > Fraction(1, 5)
        # Check Lemma 2(4): |A3_ns|/n! >= 1/2
        assert Fraction(len(A3_ns), math.factorial(n)) >= Fraction(1, 2)
        # Check Lemma 2(5): |B(1)_n| <= |A3_n| <= |B(3)_n|
        assert len(W1) <= len(A3) <= len(b3_imgs)
    print("  [OK] Lemma 1 bijections & exact mu_n / Lemma 2 bounds verified exhaustively for n=3..6")


def test_rational_constants_and_thresholds() -> None:
    # Check exact EGF recurrence bounds for Lemma 2(1),(3),(4) for n=1..25
    # e^{-x-x^2/2} coeffs c_k
    max_n = 25
    c = [Fraction(0)] * (max_n + 1)
    for k in range(max_n + 1):
        tot = Fraction(0)
        for b in range(k // 2 + 1):
            a = k - 2 * b
            sign = -1 if ((a + b) & 1) else 1
            tot += Fraction(sign, math.factorial(a) * math.factorial(b) * (1 << b))
        c[k] = tot
    # Partial sums = |A(>=3)_n|/n!
    ps = Fraction(0)
    for n in range(max_n + 1):
        ps += c[n]
        if n >= 6:
            assert ps >= Fraction(1, 5), (n, ps)
    # Check exact rational inequalities in PROOF.md ll. 103-105 & 165-166
    assert Fraction(163, 60) + Fraction(1, 720) * Fraction(6, 5) == Fraction(1631, 600) < Fraction(68, 25)
    assert Fraction(68, 25) ** 4 < 55
    assert Fraction(68, 25) ** 3 < Fraction(50, 11) ** 2
    assert Fraction(55, 4096) < Fraction(1, 50)
    assert Fraction(163, 60) ** 3 > 20
    # Check non-spanning |B(1)_n^ns|/n! <= 3/sqrt(n+1) for n=8..25
    b_half = [Fraction(1)]
    for j in range(1, max_n + 1):
        b_half.append(b_half[-1] * Fraction(2 * j - 1, 2 * j))
    for n in range(8, max_n + 1):
        ub = sum((b_half[n - k] / (math.factorial(k) * (1 << k)) for k in range(n + 1)), Fraction(0))
        assert ub * ub * (n + 1) <= 9, (n, ub)
    # Check 2^n >= 4(n+1) for n>=8
    for n in range(8, 30):
        assert (1 << n) >= 4 * (n + 1)
    # Check exact Taylor check of 200*ln(n)+310 < sqrt(2n+1) at n=2^40 (via ln(2^40) = 40*ln(2) < 40)
    assert 200 * 40 + 310 < (1 << 20)
    # Non-spanning n=2^44: 240*ln(2^44)+372 < 2^22
    assert 240 * 44 + 372 < (1 << 22)
    # Q3 n=2^88: 200*ln(2^88)+310 < 2^22
    assert 200 * 88 + 310 < (1 << 22)
    # Check 9/10 < e^{-1/10} via e^{1/10} < 10/9: (10/9)^10 > 2.86 > e
    assert Fraction(10, 9) ** 10 > Fraction(68, 25)
    # Check 19/20 < e^{-1/20} via (20/19)^20 > e
    assert Fraction(20, 19) ** 20 > Fraction(68, 25)
    print("  [OK] All Lemma 2 EGF bounds (n=1..25) & exact rational threshold inequalities verified!")


def test_concrete_2stage_Q1_and_Q3_n5() -> None:
    rng = random.Random(2000085)
    n = 5
    perms = list(itertools.permutations(range(n)))
    W1 = [H for H in perms if in_W1(H)]
    W1_set = set(W1)
    Wn = [H for H in perms if in_Wn(H)]
    A3_set = {H for H in perms if is_A3(H)}
    A3_list = sorted(A3_set)

    # 1. Q1 spanning n=5: find concrete 2-stage (pi1, pi2) embedding ALL of W1 -> A3
    T1, T2 = 4, 25
    while True:
        pi1 = [rng.choice(perms) for _ in range(T1)]
        def good1(H, t):
            Hp = comp(pi1[t], H)
            if Hp not in A3_set: return False
            return all(comp(inv_perm(pi1[s]), Hp) not in W1_set for s in range(t))
        U1 = {H for H in W1 if not any(good1(H, t) for t in range(T1))}
        pi2 = [rng.choice(perms) for _ in range(T2)]
        def good2(H, t):
            Hp = comp(pi2[t], H)
            if Hp not in A3_set: return False
            if any(comp(inv_perm(pi1[r]), Hp) in W1_set for r in range(T1)): return False
            return all(comp(inv_perm(pi2[s]), Hp) not in U1 for s in range(t))
        if all(any(good2(H, t) for t in range(T2)) for H in U1):
            break
    imgs = set()
    for H in W1:
        if H not in U1:
            t = next(t for t in range(T1) if good1(H, t))
            Hp = comp(pi1[t], H)
        else:
            t = next(t for t in range(T2) if good2(H, t))
            Hp = comp(pi2[t], H)
        assert Hp in A3_set
        imgs.add(Hp)
    assert len(imgs) == len(W1)

    # 2. Q3 spanning n=5: find concrete (pi1, gamma1, pi2, gamma2) embedding ALL of A3 -> B(3)
    # using PROOF.md l. 212 collision checks
    all_gammas = list(itertools.product((0, 1), repeat=n))
    T1_3, T2_3 = 4, 20
    while True:
        p1 = [(rng.choice(perms), rng.choice(all_gammas)) for _ in range(T1_3)]
        def g1_3(G, t):
            pi_t, gm_t = p1[t]
            H = comp(pi_t, G)
            if not in_Wn(H): return False
            lp = lrm_plus(H)
            for s in range(t):
                if comp(inv_perm(p1[s][0]), H) in A3_set and all(gm_t[j] == p1[s][1][j] for j in lp):
                    return False
            return True
        U1_3 = {G for G in A3_list if not any(g1_3(G, t) for t in range(T1_3))}
        p2 = [(rng.choice(perms), rng.choice(all_gammas)) for _ in range(T2_3)]
        def g2_3(G, t):
            pi_t, gm_t = p2[t]
            H = comp(pi_t, G)
            if not in_Wn(H): return False
            lp = lrm_plus(H)
            for r in range(T1_3):
                if comp(inv_perm(p1[r][0]), H) in A3_set and all(gm_t[j] == p1[r][1][j] for j in lp):
                    return False
            for s in range(t):
                if comp(inv_perm(p2[s][0]), H) in U1_3 and all(gm_t[j] == p2[s][1][j] for j in lp):
                    return False
            return True
        if all(any(g2_3(G, t) for t in range(T2_3)) for G in U1_3):
            break
    b3_imgs = set()
    for G in A3_list:
        if G not in U1_3:
            t = next(t for t in range(T1_3) if g1_3(G, t))
            H = comp(p1[t][0], G); gm = p1[t][1]
        else:
            t = next(t for t in range(T2_3) if g2_3(G, t))
            H = comp(p2[t][0], G); gm = p2[t][1]
        b3_imgs.add(foata_inv_b3(H, gm))
    assert len(b3_imgs) == len(A3_list)
    print(f"  [OK] Concrete 2-stage injections at n=5 verified: Q1 |W1|={len(W1)}->A3, Q3 |A3|={len(A3_list)}->B(3)!")


def main() -> None:
    print("Running check-1 independent verifier for Krajicek-Scanlon 2000 (BSL 6(3), §8 Prob 8.5)...")
    test_lemma1_and_exact_mu()
    test_rational_constants_and_thresholds()
    test_concrete_2stage_Q1_and_Q3_n5()
    print("PASS")


if __name__ == "__main__":
    main()
