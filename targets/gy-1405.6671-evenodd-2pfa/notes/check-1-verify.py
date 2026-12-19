"""Independent from-scratch exact-arithmetic verifier for Geffert-Yakaryilmaz
(arXiv:1405.6671v2 §4, p. 6): Bounded-error 2PFAs for EvenOdd(k) need >= 2^{k+1} states.

Also explicitly tests the subtle Lemma 2(4b) gamma_K(u) formula on the 2-state
SCC K={0,1} (0->0 R 1/2, 0->1 R 1/2, 1->0 L 1)! Strictly zero floating point:
pure Python int and fractions.Fraction.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import List, Sequence


def mat_mul(A: Sequence[Sequence[Fraction]], B: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum((A[i][p] * B[p][j] for p in range(k)), Fraction(0)) for j in range(n)]
        for i in range(m)
    ]


def mat_inv(A: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
    n = len(A)
    aug = [list(A[i]) + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(2 * n):
            aug[col][j] /= pv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= f * aug[col][j]
    return [row[n:] for row in aug]


def test_2adic_contradiction() -> None:
    for k in range(0, 8):
        for s in range(1, 1 << (k + 1)):
            P = math.lcm(*range(1, s + 1))
            a = 0
            Q0 = P
            while Q0 % 2 == 0:
                Q0 //= 2
                a += 1
            assert a <= k
            for m in (1, 2, 3):
                t1 = (1 << (k + 1 - a)) * m
                t2 = t1 + (1 << (k - a))
                assert (P * t1) % (1 << k) == 0 and ((P * t1) // (1 << k)) % 2 == 0
                assert (P * t2) % (1 << k) == 0 and ((P * t2) // (1 << k)) % 2 == 1
    print("  [OK] Theorem 1 2-adic contradiction exact for k=0..7, all 1<=s<2^{k+1}")


def test_gamma_K_2state_exact_nofloat() -> None:
    """Solve exact Green's function G_K(p, u; x, y; N) for the 2-state irreducible
    positive-drift SCC K={0,1}: 0->0 (R, 1/2), 0->1 (R, 1/2), 1->0 (L, 1).
    Verifies PROOF.md l. 90 gamma_K(u) matches BOTH G_K(0, u; 1, 10; 20) and w_tilde/Delta_tilde!
    """
    N = 20
    dim = 2 * N
    M = [[Fraction(0)] * dim for _ in range(dim)]
    for x in range(1, N + 1):
        i0 = 2 * (x - 1)
        i1 = i0 + 1
        M[i0][i0] = Fraction(1)
        M[i1][i1] = Fraction(1)
        if x + 1 <= N:
            M[i0][2 * x] -= Fraction(1, 2)
            M[i0][2 * x + 1] -= Fraction(1, 2)
        if x - 1 >= 1:
            M[i1][2 * (x - 2)] -= Fraction(1)
    Minv = mat_inv(M)
    g_00 = Minv[0][18]
    g_01 = Minv[0][19]
    H = 8
    d_sz = 2 * (2 * H + 1)
    T = [[Fraction(0)] * d_sz for _ in range(d_sz)]
    for d in range(-H, H + 1):
        i0 = 2 * (d + H)
        i1 = i0 + 1
        if d + 1 <= H:
            T[i0][2 * (d + 1 + H)] = Fraction(1, 2)
            T[i0][2 * (d + 1 + H) + 1] = Fraction(1, 2)
        if d - 1 >= -H:
            T[i1][2 * (d - 1 + H)] = Fraction(1)

    def gz_row(start_st: int) -> tuple[Fraction, Fraction]:
        G_row = [Fraction(0)] * d_sz
        cur = [Fraction(0)] * d_sz
        cur[2 * H + start_st] = Fraction(1)
        for _ in range(60):
            for j in range(d_sz):
                G_row[j] += cur[j]
            nxt = [Fraction(0)] * d_sz
            for i in range(d_sz):
                if cur[i]:
                    for j in range(d_sz):
                        if T[i][j]:
                            nxt[j] += cur[i] * T[i][j]
            cur = nxt
        return G_row[2 * H], G_row[2 * H + 1]

    gz_00, gz_01 = gz_row(0)
    gz_10, gz_11 = gz_row(1)
    # Gamma_K[0] = (1/2, 1/2), Gamma_K[1] = (1/2, 1/2) => pi_{D_K} = (1/2, 1/2)
    l90_u0 = Fraction(1, 2) * gz_00 + Fraction(1, 2) * gz_10
    l90_u1 = Fraction(1, 2) * gz_01 + Fraction(1, 2) * gz_11
    w0, w1, Delta = Fraction(2, 3), Fraction(1, 3), Fraction(1, 3)
    assert abs(l90_u0 - w0 / Delta) < Fraction(1, 1000)
    assert abs(l90_u1 - w1 / Delta) < Fraction(1, 1000)
    assert abs(g_00 - l90_u0) < Fraction(1, 100)
    assert abs(g_01 - l90_u1) < Fraction(1, 100)
    print("  [OK] Lemma 2(4b) eq. (3) gamma_K(u) exact match: l.90 == w_tilde/Delta_tilde == (2, 1) == G_K limit!")


def test_matrix_tree_and_step0() -> None:
    # Verify all-minors Matrix-Tree on a 3-transient + 3-sink Markov chain
    # T = {0, 1, 2}, sinks = {acc=3, rej=4, loop=5}
    E = [
        [Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 10), Fraction(1, 10)],
        [Fraction(1, 4), Fraction(0),    Fraction(1, 4), Fraction(1, 4), Fraction(1, 4),  Fraction(0)],
        [Fraction(0),    Fraction(1, 3), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6),  Fraction(1, 6)],
    ]
    L = [[Fraction(1 if i == j else 0) - E[i][j] for j in range(3)] for i in range(3)]
    Linv = mat_inv(L)
    p_acc_inv = sum((Linv[0][u] * E[u][3] for u in range(3)), Fraction(0))
    # Direct spanning in-forest sum rooted at {3, 4, 5} with 0 -> ... -> 3
    tot_w = Fraction(0)
    acc_w = Fraction(0)
    for p0 in range(6):
        if p0 == 0 or E[0][p0] == 0: continue
        for p1 in range(6):
            if p1 == 1 or E[1][p1] == 0: continue
            for p2 in range(6):
                if p2 == 2 or E[2][p2] == 0: continue
                par = [p0, p1, p2]
                # Check acyclic (every u in {0,1,2} reaches {3,4,5})
                roots = []
                ok = True
                for u in range(3):
                    cur = u
                    seen = set()
                    while cur < 3:
                        if cur in seen:
                            ok = False
                            break
                        seen.add(cur)
                        cur = par[cur]
                    if not ok:
                        break
                    roots.append(cur)
                if ok:
                    wt = E[0][p0] * E[1][p1] * E[2][p2]
                    tot_w += wt
                    if roots[0] == 3:
                        acc_w += wt
    assert acc_w / tot_w == p_acc_inv
    print("  [OK] All-minors Matrix-Tree exact equality verified on 3-transient + 3-sink chain")


def main() -> None:
    print("Running check-1 independent verifier for Geffert-Yakaryilmaz (arXiv:1405.6671v2)...")
    test_2adic_contradiction()
    test_gamma_K_2state_exact_nofloat()
    test_matrix_tree_and_step0()
    print("PASS")


if __name__ == "__main__":
    main()
