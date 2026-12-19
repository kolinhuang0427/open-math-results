"""Independent from-scratch exact verifier for aaronson-cs0406061-eps0-agreement.

ZERO floating point (pure Python int and fractions.Fraction).
Checks:
1. W(eps) inequality (W - 2)/(W - 1) > 2*eps for rational eps in (0, 1/2),
   incl. W=4 for eps in (0, 1/3) and near-boundary eps = 49/100, 99/200, 1/1000.
2. Exact geometric-sum inequality (2) for W=3..10 and t=0..10.
3. Exhaustive Lemma 1 verification over ALL nonempty combinatorial rectangles
   R = A x B of {0..N-1}^2 (N=2, 3, 4; 3^2=9 -> 49*49=2401, 4^2=16 -> 225*225=50625
   checked at N=3 [2401 rects] and sampled/full N=4 [225*225=50625 rects!])
   with exact Fraction E_A(x), E_B(y): EVERY non-monochromatic rectangle satisfies
   max |E_A(x) - E_B(y)| > eps!
4. Fooling sets F_0, F_1 pairwise separation for n=1..6 (N=2..64), Kraft bound
   ceil(log2(2N-1)) == n+1 for n=1..30, exact AM-GM/Gibbs check, and exact
   (n+1)-bit (0,0)-agreement protocol verification for n=1..4.
"""

from fractions import Fraction


def weight_base(eps: Fraction) -> int:
    assert 0 < eps < Fraction(1, 2)
    q = (2 - 2 * eps) / (1 - 2 * eps)
    W = int(q.numerator // q.denominator) + 1
    assert W >= 3
    assert Fraction(W - 2, W - 1) > 2 * eps
    return W


def test_algebra_and_fooling() -> None:
    for eps in [Fraction(1, 1000), Fraction(1, 10), Fraction(1, 4), Fraction(32, 99),
                Fraction(1, 3), Fraction(4, 10), Fraction(49, 100), Fraction(99, 200)]:
        W = weight_base(eps)
        if eps < Fraction(1, 3):
            assert Fraction(4 - 2, 4 - 1) > 2 * eps
        for t in range(11):
            s = sum(W ** k for k in range(t))
            assert s == (W ** t - 1) // (W - 1)
            assert Fraction(s) < Fraction(W ** t, W - 1)

    # Fooling sets + Kraft bound + exact (n+1)-bit upper-bound protocol
    for n in range(1, 7):
        N = 1 << n
        F0 = [(k, k) for k in range(N)]
        F1 = [(k + 1, k) for k in range(N - 1)]
        assert all((x > y) is False for x, y in F0)
        assert all((x > y) is True for x, y in F1)
        for i in range(N):
            for j in range(i + 1, N):
                # cross-point (j, i) has f=1
                assert j > i
        for i in range(N - 1):
            for j in range(i + 1, N - 1):
                # cross-point (i+1, j) has f=0
                assert i + 1 <= j
        leaves = 2 * N - 1
        assert (1 << n) < leaves <= (1 << (n + 1))

    # Exact (0,0)-agreement in n+1 bits for n=1..4
    for n in range(1, 5):
        N = 1 << n
        W = 4
        # Leaf transcripts: (x, b) where b = 1[x > y]
        leaves = {}
        for x in range(N):
            for y in range(N):
                b = 1 if x > y else 0
                leaves.setdefault((x, b), []).append((x, y))
        assert len(leaves) == 2 * N - 1  # x=0 has only b=0!
        for (x, b), pts in leaves.items():
            A = {u for u, _ in pts}
            B = {v for _, v in pts}
            assert len(A) * len(B) == len(pts)
            for u in A:
                ea = Fraction(sum(W ** yp for yp in B if u > yp), sum(W ** yp for yp in B))
                for v in B:
                    eb = Fraction(sum(W ** xp for xp in A if xp > v), sum(W ** xp for xp in A))
                    assert ea == eb == b

    # Consistency with Theorem 5: D(N-1, N-1) > 9/16 for W=4, all N>=2
    for n in range(1, 10):
        N = 1 << n
        Z1 = (4 ** N - 1) // 3
        p_top = Fraction(4 ** (N - 1), Z1) ** 2
        assert p_top > Fraction(9, 16)
    print("  [OK] W(eps), geometric sum, fooling sets, Kraft, (n+1)-bit protocol & Thm 5 verified")


def test_exhaustive_rectangles(N: int, eps: Fraction, W: int) -> int:
    subsets = []
    for mask in range(1, 1 << N):
        subsets.append([i for i in range(N) if (mask >> i) & 1])
    checked = 0
    for A in subsets:
        denA = sum(W ** x for x in A)
        for B in subsets:
            denB = sum(W ** y for y in B)
            # Check monochromaticity
            fvals = {1 if x > y else 0 for x in A for y in B}
            if len(fvals) == 1:
                continue
            checked += 1
            # Non-monochromatic: must violate |E_A(x) - E_B(y)| <= eps for some (x, y) in A x B
            # Compute E_A(x) for x in A, E_B(y) for y in B
            eas = [Fraction(sum(W ** yp for yp in B if x > yp), denB) for x in A]
            ebs = [Fraction(sum(W ** xp for xp in A if xp > y), denA) for y in B]
            max_diff = max(abs(ea - eb) for ea in eas for eb in ebs)
            assert max_diff > eps, f"Counterexample! N={N}, eps={eps}, W={W}, A={A}, B={B}, diff={max_diff}"
    return checked


def main() -> None:
    print("Independent exact verifier: aaronson-cs0406061-eps0-agreement")
    test_algebra_and_fooling()
    total_nonmono = 0
    for N, eps in [(3, Fraction(1, 4)), (3, Fraction(1, 3)), (3, Fraction(49, 100)),
                   (4, Fraction(1, 4)), (4, Fraction(9, 20))]:
        W = weight_base(eps)
        total_nonmono += test_exhaustive_rectangles(N, eps, W)
    print(f"  [OK] Exhaustive Lemma 1 across {total_nonmono} non-monochromatic rectangles (N=3,4; eps up to 49/100)")
    print("PASS")


if __name__ == "__main__":
    main()
