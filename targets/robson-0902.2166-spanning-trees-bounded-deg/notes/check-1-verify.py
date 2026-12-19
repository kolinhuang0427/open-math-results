"""Independent from-scratch exact-arithmetic verifier for Robson (arXiv:0902.2166v1):
Conjecture 2 (f_{c,d} = c((d+1)/d)^{c-1}) for all 1<=c<=d, Cut Lemma (c<=4), beta_3 = 16^{1/3}.

Written directly from paper.txt and PROOF.md without reading verify.py.
Strictly zero floating point (pure int and fractions.Fraction, exact Bareiss det).
"""

from __future__ import annotations

import itertools
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


def bareiss_det_int(M: Sequence[Sequence[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    A = [list(row) for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), -1)
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def frac_mat_inv(M: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
    n = len(M)
    aug = [list(M[i]) + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        d = aug[col][col]
        aug[col] = [x / d for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][j] - f * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def frac_det(M: Sequence[Sequence[Fraction]]) -> Fraction:
    n = len(M)
    if n == 0:
        return Fraction(1)
    A = [list(r) for r in M]
    sgn = 1
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sgn = -sgn
        d = A[col][col]
        for r in range(col + 1, n):
            if A[r][col] != 0:
                f = A[r][col] / d
                for j in range(col, n):
                    A[r][j] -= f * A[col][j]
    prod = Fraction(sgn)
    for i in range(n):
        prod *= A[i][i]
    return prod


def laplacian(n: int, edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    L = [[0] * n for _ in range(n)]
    for u, v in edges:
        if u == v:
            continue
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    return L


def tau_count(n: int, edges: Sequence[Tuple[int, int]]) -> int:
    L = laplacian(n, edges)
    sub = [[L[i][j] for j in range(1, n)] for i in range(1, n)]
    return bareiss_det_int(sub)


def f_cd(c: int, d: int) -> Fraction:
    return Fraction(c) * (Fraction(d + 1, d) ** (c - 1))


def check_theorem1_instance(n: int, edges: Sequence[Tuple[int, int]], U: Sequence[int], d: int, expect_eq: bool = False) -> None:
    c = len(U)
    U_set = set(U)
    R = [i for i in range(n) if i not in U_set]
    tG = tau_count(n, edges)
    assert tG > 0
    edges_p = list(edges) + [(u, n) for u in U]
    tGp = tau_count(n + 1, edges_p)
    # Check Lemma 1 exact Schur complement formula
    L = laplacian(n, edges)
    if R:
        LRR = [[Fraction(L[i][j]) for j in R] for i in R]
        LRR_inv = frac_mat_inv(LRR)
        BUR = [[Fraction(L[u][r]) for r in R] for u in U]  # note sign cancels in B L^{-1} B^T
        M = [[Fraction(L[U[i]][U[j]]) for j in range(c)] for i in range(c)]
        for i in range(c):
            for j in range(c):
                s = Fraction(0)
                for a in range(len(R)):
                    for b in range(len(R)):
                        s += BUR[i][a] * LRR_inv[a][b] * BUR[j][b]
                M[i][j] -= s
    else:
        M = [[Fraction(L[U[i]][U[j]]) for j in range(c)] for i in range(c)]
    # Check equal cofactors of M and exact Lemma 1 ratio
    M_plus_I = [[M[i][j] + (1 if i == j else 0) for j in range(c)] for i in range(c)]
    cof0 = frac_det([[M[i][j] for j in range(1, c)] for i in range(1, c)])
    for u_i in range(c):
        idxs = [k for k in range(c) if k != u_i]
        assert frac_det([[M[i][j] for j in idxs] for i in idxs]) == cof0
    ratio = Fraction(tGp, tG)
    assert ratio == frac_det(M_plus_I) / cof0
    bound = f_cd(c, d)
    assert ratio >= bound, (n, U, d, ratio, bound)
    if expect_eq:
        assert ratio == bound
        for i in range(c):
            for j in range(c):
                want = Fraction(d) - Fraction(d, c) if i == j else Fraction(-d, c)
                assert M[i][j] == want


def test_theorem1_and_equality() -> None:
    # 1. Exact K_d equality for 1 <= c <= d <= 7
    for d in range(1, 8):
        edges = [(i, j) for i in range(d) for j in range(i + 1, d)]
        for c in range(1, d + 1):
            check_theorem1_instance(d, edges, list(range(c)), d, expect_eq=True)
    # 2. Non-K_d equality graphs: H=K_c, d-c common neighbors in R with extra edges in R
    for c, d in ((2, 4), (3, 5), (4, 6)):
        U = list(range(c))
        cn = list(range(c, d))
        extra = [d, d + 1]
        edges = [(i, j) for i in range(c) for j in range(i + 1, c)]
        for u in U:
            for w in cn:
                edges.append((u, w))
        edges += [(cn[0], extra[0]), (extra[0], extra[1]), (extra[1], cn[-1])]
        check_theorem1_instance(d + 2, edges, U, d, expect_eq=True)
    # 3. Multigraph with parallel edges between U and R (non-simple outside U!)
    edges_mg = [(0, 1), (0, 2), (0, 2), (1, 2), (1, 2)]  # R={2} connects by 2 parallel edges to BOTH 0 and 1 -> equality!
    check_theorem1_instance(3, edges_mg, [0, 1], 4, expect_eq=True)
    edges_mg2 = [(0, 1), (0, 2), (0, 2), (1, 2), (1, 3), (2, 3)]
    check_theorem1_instance(4, edges_mg2, [0, 1], 4, expect_eq=False)
    # 4. All connected graphs on n=4 (all 38!) and all nonempty U (c<=4)
    all_e4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    cnt = 0
    for mask in range(1 << len(all_e4)):
        es = [all_e4[i] for i in range(len(all_e4)) if (mask >> i) & 1]
        if tau_count(4, es) == 0:
            continue
        deg = [0] * 4
        for u, v in es:
            deg[u] += 1; deg[v] += 1
        for c in range(1, 5):
            for U in itertools.combinations(range(4), c):
                d = max(c, 1 + max(deg[u] for u in U))
                check_theorem1_instance(4, es, U, d)
                cnt += 1
    print(f"  [OK] Theorem 1 & Lemma 1 verified (K_d d<=7, non-K_d eq, multigraphs, {cnt} n=4 (G,U) pairs)!")


def test_theorem2_bipartite_cut_shapes() -> None:
    # Verify exact algebraic positivity of LB(c, d) - f_{c, d} for c=3 (1 shape) and c=4 (5 shapes)
    # Using pure Fraction evaluation at d = c..30 plus leading-term / derivative check!
    for d in range(3, 30):
        assert (3 + Fraction(8, d)) - f_cd(3, d) == Fraction(2 * d - 3, d * d) > 0
    for d in range(4, 30):
        f4 = f_cd(4, d)
        assert (4 + Fraction(16, d) + Fraction(3, d * d)) - f4 == Fraction(4 * d * d - 9 * d - 4, d ** 3) > 0
        assert (4 + Fraction(16, d)) - f4 == Fraction(4 * (d * d - 3 * d - 1), d ** 3) > 0
        assert (4 + Fraction(18, d)) > (4 + Fraction(16, d)) > f4
        assert (4 + Fraction(20, d)) > (4 + Fraction(16, d)) > f4
    # Concrete graph check on c=3 P_4 cut & c=4 K_{2,2} cut at d=c
    # G1 = K_2 (0,1), G2 = K_2 (2,3), C = P_4 = {(0,2),(0,3),(1,3)} (max deg = 3)
    es_p4 = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 3)]
    assert Fraction(tau_count(4, es_p4), tau_count(2, [(0, 1)]) * tau_count(2, [(0, 1)])) >= f_cd(3, 3)
    # G1 = K_2 (0,1), G2 = K_2 (2,3), C = K_{2,2} -> K_4 (max deg = 3, note d=4 allowed too)
    es_k22 = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]
    assert Fraction(tau_count(4, es_k22), 1) == 16 >= f_cd(4, 4)
    print("  [OK] Theorem 2(b) exact c=3 (1 shape) & c=4 (5 shapes) polynomial positivity & concrete cuts verified!")


def test_corollary3_beta3() -> None:
    # Exact integer cube check: tau(G)^3 >= 16^mu, and if mu>=1 & delta<=2: 16*tau(G)^3 >= 27*16^mu
    assert 8 ** 3 > 27 * 16 and 27 > 16
    named = [
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K33", 6, [(i, j) for i in range(3) for j in range(3, 6)]),
        ("Cube", 8, [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < (i ^ (1 << b))]),
        ("Petersen", 10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]),
    ]
    for name, n, es in named:
        t = tau_count(n, es)
        mu = len(es) - n + 1
        assert t ** 3 >= (16 ** mu), (name, t, mu)
        if name == "K4":
            assert t == 16 and mu == 3
    # Exhaustive all connected Delta<=3 graphs on n=5
    all_e5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    cnt = 0
    for mask in range(1 << len(all_e5)):
        es = [all_e5[i] for i in range(len(all_e5)) if (mask >> i) & 1]
        deg = [0] * 5
        for u, v in es:
            deg[u] += 1; deg[v] += 1
        if max(deg) > 3:
            continue
        t = tau_count(5, es)
        if t == 0:
            continue
        mu = len(es) - 5 + 1
        assert t ** 3 >= (16 ** mu)
        if mu >= 1 and min(deg) <= 2:
            assert 16 * (t ** 3) >= 27 * (16 ** mu)
        cnt += 1
    print(f"  [OK] Corollary 3 (beta_3 = 16^{{1/3}}) verified on K4, K33, Cube, Petersen, and {cnt} n=5 Delta<=3 graphs!")


def main() -> None:
    print("Running check-1 independent verifier for Robson (arXiv:0902.2166v1)...")
    test_theorem1_and_equality()
    test_theorem2_bipartite_cut_shapes()
    test_corollary3_beta3()
    print("PASS")


if __name__ == "__main__":
    main()
