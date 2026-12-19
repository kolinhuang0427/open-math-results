"""Exact zero-float verifier for aaronson-cs0406061-eps0-agreement.

Uses pure int / fractions.Fraction arithmetic (zero floats).
Checks:
1. Weight formula W(eps) = floor((2 - 2*eps)/(1 - 2*eps)) + 1 satisfies W >= 3
   and (W - 2)/(W - 1) > 2*eps for a wide range of exact rational eps in (0, 1/2),
   including W = 4 for eps < 1/3.
2. Geometric-sum inequality sum_{k=0}^{t-1} W^k = (W^t - 1)/(W - 1) < W^t/(W - 1)
   for t = 0..12, W = 3..10.
3. Exhaustive check of Lemma 1 (Monochromaticity) on ALL nonempty rectangles
   A x B of {0..N-1}^2:
   - W = 4, eps = 1/4 for N = 1, 2, 3, 4, 5, 6 (up to 63*63 = 3,969 rects);
   - W = 4, eps = 32/99 (< 1/3) for N = 1..5;
   - W = 3, eps = 24/100 (< 1/4) for N = 1..5;
   - W = 52, eps = 49/100 (< 1/2) for N = 1..4.
   In every case asserts: (eps, 0)-agreeing => f = 1[x > y] is constant on A x B.
4. Exact verification of the fooling sets F_0, F_1 (size 2N - 1 = 2^{n+1} - 1)
   and Kraft / leaf-count lower bound ceil(log_2(2^{n+1} - 1)) = n + 1 for n = 1..10.
5. Exact verification of the matching (n + 1)-bit (0, 0)-agreement protocol
   (Alice sends x, Bob sends 1[x > y]) on all states for n = 1, 2, 3, 4.
6. Consistency check with Theorem 5: D(N-1, N-1) > 9/16 for W = 4, N = 2..16.
"""
from fractions import Fraction


def choose_W(eps: Fraction) -> int:
    assert Fraction(0) < eps < Fraction(1, 2)
    num = (2 - 2 * eps).numerator * (1 - 2 * eps).denominator
    den = (2 - 2 * eps).denominator * (1 - 2 * eps).numerator
    W = (num // den) + 1
    assert W >= 3
    assert Fraction(W - 2, W - 1) > 2 * eps
    return W


def rect_agrees_and_mono(A, B, W, eps: Fraction):
    sumA = sum(W**x for x in A)
    sumB = sum(W**y for y in B)
    eA = [Fraction(sum(W**y for y in B if y < x), sumB) for x in A]
    eB = [Fraction(sum(W**x for x in A if x > y), sumA) for y in B]
    agrees = (max(eA) - min(eB) <= eps) and (max(eB) - min(eA) <= eps)
    vals = {1 if x > y else 0 for x in A for y in B}
    mono = len(vals) == 1
    return agrees, mono


def test_W_and_geom():
    for eps in [
        Fraction(1, 10),
        Fraction(1, 4),
        Fraction(32, 99),
        Fraction(1, 3),
        Fraction(2, 5),
        Fraction(49, 100),
    ]:
        W = choose_W(eps)
        if eps == Fraction(1, 4):
            assert W == 4
        if eps == Fraction(1, 3):
            assert W == 5
    # Verify W = 4 works for any eps < 1/3
    assert Fraction(4 - 2, 4 - 1) == Fraction(2, 3) > 2 * Fraction(32, 99)
    # Verify geometric sum inequality
    for W in range(3, 11):
        for t in range(0, 13):
            s = sum(W**k for k in range(t))
            assert (W - 1) * s == W**t - 1
            assert (W - 1) * s < W**t
    print("PASS: Weight formula W(eps) and geometric-sum identity verified.")


def test_lemma1_exhaustive():
    configs = [
        (4, Fraction(1, 4), 6),
        (4, Fraction(32, 99), 5),
        (3, Fraction(24, 100), 5),
        (52, Fraction(49, 100), 4),
    ]
    total_checked = 0
    for W, eps, max_N in configs:
        assert Fraction(W - 2, W - 1) > 2 * eps
        for N in range(1, max_N + 1):
            for ma in range(1, 1 << N):
                A = [i for i in range(N) if (ma >> i) & 1]
                for mb in range(1, 1 << N):
                    B = [j for j in range(N) if (mb >> j) & 1]
                    agrees, mono = rect_agrees_and_mono(A, B, W, eps)
                    if agrees:
                        assert mono, (W, eps, N, A, B)
                    total_checked += 1
    print(f"PASS: Lemma 1 (monochromaticity) verified exhaustively on {total_checked} rectangles.")


def test_fooling_and_kraft():
    for n in range(1, 11):
        N = 1 << n
        F0 = [(k, k) for k in range(N)]
        F1 = [(k + 1, k) for k in range(N - 1)]
        assert len(F0) == N and len(F1) == N - 1
        assert len(F0) + len(F1) == 2 * N - 1 == (1 << (n + 1)) - 1
        # Check exact fooling-set conditions
        assert all((x <= y) for x, y in F0)
        assert all((x > y) for x, y in F1)
        if N <= 32:
            for i in range(N):
                for j in range(i + 1, N):
                    x1, y1 = F0[i]
                    x2, y2 = F0[j]
                    assert (x2 > y1)  # (x2, y1) has f=1 != 0
            for i in range(N - 1):
                for j in range(i + 1, N - 1):
                    x1, y1 = F1[i]
                    x2, y2 = F1[j]
                    assert (x1 <= y2)  # (x1, y2) has f=0 != 1
        # ceil(log_2(2^{n+1} - 1)) == n + 1 since 2^n < 2^{n+1} - 1 <= 2^{n+1}
        assert (1 << n) < 2 * N - 1 <= (1 << (n + 1))
    print("PASS: Fooling sets F_0, F_1 and Kraft bound n + 1 verified for n = 1..10.")


def test_upper_bound_and_thm5_consistency():
    for n in range(1, 5):
        N = 1 << n
        # Protocol: Alice sends x (n bits), Bob sends 1[x > y] (1 bit)
        leaves = {}
        for x in range(N):
            for y in range(N):
                m = (x, 1 if x > y else 0)
                leaves.setdefault(m, []).append((x, y))
        assert len(leaves) == 2 * N - 1  # x=0 has only b=0
        for m, pts in leaves.items():
            A = sorted({x for x, _ in pts})
            B = sorted({y for _, y in pts})
            assert len(A) * len(B) == len(pts)
            agrees, mono = rect_agrees_and_mono(A, B, 4, Fraction(0))
            assert agrees and mono
    # Theorem 5 consistency: D(N-1, N-1) > 9/16 for W = 4
    for N in range(2, 17):
        s = sum(4**k for k in range(N))
        prob = Fraction(4 ** (2 * (N - 1)), s * s)
        assert prob > Fraction(9, 16)
    print("PASS: Matching (n+1)-bit (0,0)-agreement protocol & Theorem 5 consistency verified.")


if __name__ == "__main__":
    test_W_and_geom()
    test_lemma1_exhaustive()
    test_fooling_and_kraft()
    test_upper_bound_and_thm5_consistency()
    print("ALL VERIFICATIONS PASSED.")
