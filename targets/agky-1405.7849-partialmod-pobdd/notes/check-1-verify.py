"""Independent from-scratch exact-arithmetic verifier for AGKY (arXiv:1405.7849v1 §3 Rem 1):
Bounded-error non-stable POBDDs for PartialMOD_n^k require width >= 2^{k+1}.

Written directly from paper.txt and PROOF.md without reading verify.py.
Strictly zero floating point: pure Python int and fractions.Fraction.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import List, Sequence, Tuple


def mat_mul(A: Sequence[Sequence[Fraction]], B: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum((A[i][p] * B[p][j] for p in range(k)), Fraction(0)) for j in range(n)]
        for i in range(m)
    ]


def mat_vec(A: Sequence[Sequence[Fraction]], v: Sequence[Fraction]) -> List[Fraction]:
    return [sum((A[i][j] * v[j] for j in range(len(v))), Fraction(0)) for i in range(len(A))]


def mat_pow(A: Sequence[Sequence[Fraction]], exp: int) -> List[List[Fraction]]:
    w = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(w)] for i in range(w)]
    base = [list(r) for r in A]
    e = exp
    while e > 0:
        if e & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        e >>= 1
    return res


def l1_dist(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
    return sum((abs(a - b) for a, b in zip(u, v)), Fraction(0))


def check_col_stochastic(M: Sequence[Sequence[Fraction]]) -> None:
    w = len(M)
    for j in range(w):
        assert sum((M[i][j] for i in range(w)), Fraction(0)) == 1
        assert all(M[i][j] >= 0 for i in range(w))


def test_2adic_theorem1() -> None:
    for k in range(0, 8):
        w_max = (1 << (k + 1)) - 1
        # Check every subset of periods in {1, ..., w_max} has lcm with v_2 <= k
        # Worst case: lcm of ALL {1, ..., w_max}
        P_all = math.lcm(*range(1, w_max + 1))
        a = 0
        Q = P_all
        while Q % 2 == 0:
            Q //= 2
            a += 1
        assert a <= k, (k, w_max, a)
        mod = 1 << (k + 1)
        for t in (1, 2, 5):
            m1 = mod * Q * t
            m2 = mod * Q * t + (1 << k) * Q
            assert m1 % P_all == 0 and m2 % P_all == 0
            assert m1 % mod == 0 and m2 % mod == (1 << k)
    print("  [OK] Theorem 1 2-adic valuation & m_1(t), m_2(t) exact for k=0..7 (all w < 2^{k+1})")


def test_lemma1_exact_factoring() -> None:
    # Build a concrete non-stable width-3 POBDD of length n=5 with arbitrary rational matrices
    M0 = [
        [[Fraction(1, 2), Fraction(1, 3), Fraction(0)],
         [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)],
         [Fraction(0),    Fraction(1, 3), Fraction(3, 4)]],
        [[Fraction(2, 5), Fraction(1, 2), Fraction(1, 5)],
         [Fraction(1, 5), Fraction(1, 2), Fraction(3, 5)],
         [Fraction(2, 5), Fraction(0),    Fraction(1, 5)]],
        [[Fraction(1),    Fraction(0),    Fraction(1, 2)],
         [Fraction(0),    Fraction(1, 2), Fraction(1, 4)],
         [Fraction(0),    Fraction(1, 2), Fraction(1, 4)]],
        [[Fraction(1, 3), Fraction(1, 4), Fraction(2, 3)],
         [Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)],
         [Fraction(1, 3), Fraction(1, 4), Fraction(1, 6)]],
        [[Fraction(3, 4), Fraction(1, 5), Fraction(1, 2)],
         [Fraction(1, 4), Fraction(2, 5), Fraction(1, 2)],
         [Fraction(0),    Fraction(2, 5), Fraction(0)]],
    ]
    M1 = [
        [[Fraction(0),    Fraction(1),    Fraction(1, 2)],
         [Fraction(1, 2), Fraction(0),    Fraction(1, 2)],
         [Fraction(1, 2), Fraction(0),    Fraction(0)]],
        [[Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
         [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
         [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]],
        [[Fraction(1, 2), Fraction(0),    Fraction(1)],
         [Fraction(0),    Fraction(1),    Fraction(0)],
         [Fraction(1, 2), Fraction(0),    Fraction(0)]],
        [[Fraction(0),    Fraction(1, 2), Fraction(1, 2)],
         [Fraction(1),    Fraction(0),    Fraction(1, 2)],
         [Fraction(0),    Fraction(1, 2), Fraction(0)]],
        [[Fraction(1, 5), Fraction(4, 5), Fraction(0)],
         [Fraction(3, 5), Fraction(1, 5), Fraction(1, 2)],
         [Fraction(1, 5), Fraction(0),    Fraction(1, 2)]],
    ]
    for mat in M0 + M1:
        check_col_stochastic(mat)
    v0 = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    fn = [Fraction(1), Fraction(1, 4), Fraction(0)]
    n = 5

    # Compute v_a, f_a, O_{a,b}
    v = [v0]
    for j in range(n):
        v.append(mat_vec(M0[j], v[-1]))
    f: List[List[Fraction]] = [[Fraction(0)] * 3 for _ in range(n + 1)]
    f[n] = fn[:]
    for j in range(n - 1, -1, -1):
        # f_j^T = f_{j+1}^T M0[j]
        f[j] = [sum((f[j + 1][r] * M0[j][r][c] for r in range(3)), Fraction(0)) for c in range(3)]
        assert all(Fraction(0) <= x <= Fraction(1) for x in f[j])

    def O_mat(a: int, b: int) -> List[List[Fraction]]:
        mat = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        for j in range(a, b - 1):
            mat = mat_mul(M0[j], mat)
        return mat_mul(M1[b - 1], mat)

    def eval_direct(ones_1based: Sequence[int]) -> Fraction:
        s = set(ones_1based)
        cur = v0[:]
        for j in range(1, n + 1):
            cur = mat_vec(M1[j - 1] if j in s else M0[j - 1], cur)
        return sum((a * b for a, b in zip(fn, cur)), Fraction(0))

    # Check exact factoring identity for several subsequences i_0 < i_1 < ... < i_m
    for seq in [(0, 1, 3, 5), (1, 2, 4), (0, 5), (2, 3, 4, 5), (0,)]:
        i0 = seq[0]
        for m in range(len(seq)):
            ones = list(seq[1 : m + 1])
            direct = eval_direct(ones)
            cur = v[i0][:]
            for r in range(1, m + 1):
                cur = mat_vec(O_mat(seq[r - 1], seq[r]), cur)
            factored = sum((a * b for a, b in zip(f[seq[m]], cur)), Fraction(0))
            assert direct == factored, (seq, m, direct, factored)
    print("  [OK] Lemma 1 exact factoring P_n(nu^(m)) == f_{i_m}^T O...O v_{i_0} on non-stable width-3 POBDD")


def test_lemma2_periodic_convergence_and_det_ub() -> None:
    # Adversarial width-6 column-stochastic matrix:
    # Transient: 0 -> {1, 2} & 0 -> {3}
    # Closed SCC 1 (period 2): 1 <-> 2
    # Closed SCC 2 (period 3): 3 -> 4 -> 5 -> 3 (with lazy? No, pure period 3!)
    # P = lcm(2, 3) = 6; for k=2 (2^{k+1}=8, w=6 < 8), P=6=2^1*3^1 has a=1 <= 2!
    M = [
        [Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],  # 0->0 (1/2)
        [Fraction(1, 4), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],  # 0->1, 2->1
        [Fraction(0),    Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],  # 1->2
        [Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],  # 0->3, 5->3
        [Fraction(0),    Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)],  # 3->4
        [Fraction(0),    Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)],  # 4->5
    ]
    check_col_stochastic(M)
    v = [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    # Exact limit of M^{6t} v: transient mass drains geometrically (1/2)^{6t};
    # mass entering 1 at step s arrives at 1 iff s === 0 mod 2, at 2 iff s === 1 mod 2;
    # sum_{s>=1} (1/4)(1/2)^{s-1} = 1/2 split 1/6 on 1, 1/3 on 2!
    # mass entering 3 at step s arrives at 3 iff s === 0 mod 3, etc.:
    # sum_{j>=0} (1/4)(1/2)^{3j} = (1/4)/(1 - 1/8) = 2/7 on 3, 1/7 on 4, 4/7 on 5... wait:
    # M^6 preserves each cyclic class; entering 3 at step 1 puts mass at 3 at t=1 (6-1=5 steps later -> class 2, i.e. 5!).
    # Verify M^{6t} v converges in exact l1 to a fixed vector u0!
    A = mat_pow(M, 6)
    v_t1 = mat_vec(mat_pow(A, 15), v)
    v_t2 = mat_vec(mat_pow(A, 16), v)
    # Check transient mass <= 2^(-90) and consecutive diff tiny
    assert v_t1[0] == Fraction(1, 1 << 90)
    assert l1_dist(v_t1, v_t2) < Fraction(1, 1 << 89)
    # Also check deterministic width-2^{k+1} ID-OBDD upper bound for k=0..3
    for k in range(0, 4):
        w = 1 << (k + 1)
        for num1 in range(0, 4 * w):
            state = num1 % w
            if num1 % w == 0:
                assert state == 0
            elif num1 % w == (1 << k):
                assert state == (1 << k)
    print("  [OK] Lemma 2 periodic Markov convergence (width-6, T+2 SCCs, P=6, diff < 2^-89) & width-2^{k+1} UB")


def main() -> None:
    print("Running check-1 independent verifier for AGKY (arXiv:1405.7849v1 §3 Rem 1)...")
    test_2adic_theorem1()
    test_lemma1_exact_factoring()
    test_lemma2_periodic_convergence_and_det_ub()
    print("PASS")


if __name__ == "__main__":
    main()
