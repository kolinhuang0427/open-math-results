"""Exact arithmetic verifier (zero floats) for Question 3 of arXiv:cs/0506082v1:
  1. M_k ((k-1)-out-of-k) witness function: multiplicity <= k and unconditional
     coNP soundness ('1' not in g_k(x, y_1,...,y_{k-1}) => x in A) for all
     valid NP(k-1)V refinements g_k.
  2. Exact Fraction hypergraph covering bound E[Cov] >= (|U|-k+1)/k and exact
     exhaustive verification over F_{2^m} of the BGP00 pairwise-independent
     rejection-sampling conditional distribution (no floats).
  3. Exact integer arithmetic verification of N(m)^alpha < K(m) with
     N(m) = K(m) * (2m + 2) for NPMV <=_c NP(n^alpha)V.
  4. Exact verification of universal single-deletion monotonicity of the
     top-2 / top-1 (3,2)-NP-selector g_top21 on |U| = 8 (Remark §4).
"""

from fractions import Fraction
import itertools


def suite_1_mk_soundness() -> None:
    print("Suite 1: Checking M_k multiplicity & unconditional coNP soundness...")
    # Test k = 3 over U = {0,1,2,3,4} and k = 4 over U = {0,1,2,3,4,5}
    for k, m_size in [(3, 5), (4, 6)]:
        U = list(range(m_size))
        for mask in range(1 << m_size):
            A = {i for i in U if (mask >> i) & 1}

            def M_k(tup: tuple[int, ...]) -> frozenset[int]:
                out = set()
                for i in range(k):
                    if all(tup[j] in A for j in range(k) if j != i):
                        out.add(i + 1)
                return frozenset(out)

            # Check multiplicity <= k everywhere
            for tup in itertools.product(U, repeat=k):
                m_out = M_k(tup)
                assert len(m_out) <= k

            # Check unconditional soundness for ALL (y_1,...,y_{k-1}) in A^{k-1}
            if len(A) >= k - 1:
                for y_tup in itertools.product(sorted(A), repeat=k - 1):
                    for x in U:
                        tup = (x,) + y_tup
                        m_out = M_k(tup)
                        if x not in A:
                            # M_k must equal {1} identically
                            assert m_out == frozenset({1}), f"Expected {{1}}, got {m_out}"
                            # Therefore EVERY valid refinement g subseteq M_k with g != empty
                            # MUST equal {1}, so 1 not in g => x in A!
                        else:
                            # All k inputs are in A => M_k == {1,...,k}
                            assert m_out == frozenset(range(1, k + 1))
    print("  Suite 1 PASS")


def suite_2_covering_and_bgp00() -> None:
    print("Suite 2: Checking exact covering expectation & F_{2^m} BGP00 sampler...")
    # Part 2A: Exact covering expectation over all k-subsets of U
    for k, N in [(3, 12), (3, 15), (4, 10)]:
        U = list(range(N))
        for mode in ("omit_min", "omit_max", "omit_sum_mod"):
            cov = {tup: set() for tup in itertools.combinations(U, k - 1)}
            for tup_k in itertools.combinations(U, k):
                if mode == "omit_min":
                    omit = 0
                elif mode == "omit_max":
                    omit = k - 1
                else:
                    omit = sum(tup_k) % k
                rest = tup_k[:omit] + tup_k[omit + 1 :]
                cov[rest].add(tup_k[omit])
            total_cov = sum(len(v) for v in cov.values())
            num_tuples = len(cov)
            avg_cov = Fraction(total_cov, num_tuples)
            lb = Fraction(N - k + 1, k)
            assert avg_cov >= lb, f"avg_cov {avg_cov} < lb {lb}"

            # Also verify Markov good-pair fraction when N >= 2*k
            if N >= 2 * k:
                threshold = Fraction(N, 4 * k)
                good = sum(1 for v in cov.values() if Fraction(len(v), 1) >= threshold)
                good_frac = Fraction(good, num_tuples)
                # Markov check: E[X] >= N/(2k), X <= N => Pr[X >= N/(4k)] >= 1/(4k)
                assert good_frac >= Fraction(1, 4 * k), f"good_frac {good_frac} < 1/{4*k}"

    # Part 2B: Exhaustive F_{2^m} verification of BGP00 pairwise-independent
    # affine hash + |W|/B rejection sampling (zero floats, exact Fractions).
    # Primitive poly for GF(2^4): x^4 + x + 1 (0b10011 = 19)
    m = 4
    poly = 0b10011
    field_size = 1 << m

    def gf_mul(a: int, b: int) -> int:
        res = 0
        for _ in range(m):
            if b & 1:
                res ^= a
            hi = a & (1 << (m - 1))
            a = (a << 1) & (field_size - 1)
            if hi:
                a ^= poly & (field_size - 1)
            b >>= 1
        return res

    # Test several subsets U_a of F_{2^4} with |U_a| = 9, d = 2 (2^d = 4, mu = 9/4), B = 8
    d = 2
    B = 8
    mask_d = (1 << d) - 1
    test_sets = [
        {0, 1, 2, 3, 4, 5, 6, 7, 8},
        {0, 2, 3, 5, 7, 11, 12, 13, 15},
    ]
    for U_a in test_sets:
        mu = Fraction(len(U_a), 1 << d)
        hit_weight = {x: Fraction(0, 1) for x in U_a}
        total_hashes = (field_size - 1) * field_size
        # Enumerate ALL nonzero alpha and all beta in F_{2^4} (Wait: include alpha=0?
        # Wait: alpha=0 makes h constant (not pairwise independent on F_{2^4});
        # standard pairwise independence includes ALL (alpha, beta) in F_{2^m}^2!
        # Let's test ALL (alpha, beta) in F_{2^m}^2, where Pr[h(x)=h(y)] = 2^{-m}!)
        total_hashes = field_size * field_size
        for alpha in range(field_size):
            for beta in range(field_size):
                W = [x for x in U_a if ((gf_mul(alpha, x) ^ beta) & mask_d) == 0]
                if 1 <= len(W) <= B:
                    # Pick uniformly from W (prob 1/|W|) and accept with prob |W|/B -> 1/B!
                    for x in W:
                        hit_weight[x] += Fraction(1, B * total_hashes)
        total_success = sum(hit_weight.values())
        # Verify exact bounds: for every x in U_a,
        # hit_weight[x] in [2^{-d}/B * (1 - (|U_a|-1)/(2^d * B)), 2^{-d}/B]
        upper = Fraction(1, (1 << d) * B)
        # Note: sum_{z != x} Pr[z in W | x in W] = (|U_a|-1) * 2^{-d},
        # so by Markov Pr[|W \ {x}| >= B | x in W] <= (|U_a|-1)/(2^d * B)
        markov_err = Fraction(len(U_a) - 1, (1 << d) * B)
        lower = upper * (1 - markov_err)
        for x, p in hit_weight.items():
            assert lower <= p <= upper, f"x={x}: {p} not in [{lower}, {upper}]"
            cond_p = p / total_success
            assert cond_p >= (1 - markov_err) * Fraction(1, len(U_a))
    print("  Suite 2 PASS")


def suite_3_ogihara_exponent() -> None:
    print("Suite 3: Checking N^alpha < K(m) for NPMV <=_c NP(n^alpha)V (exact integers)...")
    # Check alpha = p/q < 1 for p/q in {1/2, 2/3, 4/5, 9/10}
    for p, q in [(1, 2), (2, 3), (4, 5), (9, 10)]:
        # Choose integer c > p / (q - p): e.g. c = (p + q - 1) // (q - p) + 1
        c = (p + q) // (q - p) + 1
        assert c * (q - p) > p
        # Find explicit m_0 such that for all m >= m_0, (K(m) * (2m + 2))^p < K(m)^q
        # matching N(m) = K(m) * (2m + 2) in PROOF.md §1
        found_m0 = None
        for m in range(2, 500):
            K = m ** c
            N = K * (2 * m + 2)
            if N ** p < K ** q:
                found_m0 = m
                break
        assert found_m0 is not None
        # Verify holds for m0, m0+1, ..., m0+50
        for m in range(found_m0, found_m0 + 51):
            K = m ** c
            N = K * (2 * m + 2)
            assert N ** p < K ** q
        print(f"  alpha={p}/{q}: c={c}, N^{p} < K^{q} for all tested m >= {found_m0}")
    print("  Suite 3 PASS")


def suite_4_oracle_deletion_monotonicity() -> None:
    print("Suite 4: Checking top-2/top-1 (3,2)-NP-selector deletion monotonicity...")
    # U = {0,...,7}. Take A = U and every single deletion A' = U \ {x*}.
    # Define g_top21(S_in):
    #   S = S_in intersect A_cur
    #   if |S| == 3: top 2 largest elements of S
    #   elif |S| >= 1: top 1 largest element of S
    #   else: empty
    U = list(range(8))

    def g_top21(A_cur: set[int], triple: tuple[int, int, int]) -> frozenset[int]:
        distinct_in = set(triple)
        s = sorted(x for x in distinct_in if x in A_cur)
        if len(distinct_in) <= 2:
            # With <= 2 distinct inputs, returning all members in A_cur has size <= 2
            # and is trivially monotone under deletions.
            return frozenset(s)
        if len(s) == 3:
            return frozenset(s[-2:])
        if len(s) >= 1:
            return frozenset([s[-1]])
        return frozenset()

    A_full = set(U)
    # Verify g_top21 is a valid (3,2)-selector for A_full AND for every A' = A_full \ {x*}
    for A_cur in [A_full] + [A_full - {x} for x in U]:
        for t in itertools.product(U, repeat=3):
            out = g_top21(A_cur, t)
            inter = set(t) & A_cur
            assert out.issubset(inter)
            assert len(out) <= 2
            if inter:
                assert len(out) >= 1

    # Verify W' <= W deletion monotonicity: for EVERY x* in U and EVERY triple t,
    # g_top21(A_full \ {x*}, t) subseteq g_top21(A_full, t)!
    for x_star in U:
        A_del = A_full - {x_star}
        for t in itertools.product(U, repeat=3):
            out_full = g_top21(A_full, t)
            out_del = g_top21(A_del, t)
            assert out_del.issubset(out_full), (
                f"Monotonicity violated at x*={x_star}, t={t}: {out_del} not <= {out_full}"
            )
    print("  Suite 4 PASS")


if __name__ == "__main__":
    suite_1_mk_soundness()
    suite_2_covering_and_bgp00()
    suite_3_ogihara_exponent()
    suite_4_oracle_deletion_monotonicity()
    print("PASS")
