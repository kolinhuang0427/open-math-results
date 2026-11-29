#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for Fortnow-Santhanam (arXiv:1012.2034v1 / ICALP 2011 /
Information and Computation 256:149-159, 2017) Section 8 (`lin.` linear-stretch robust simulations).

Enforces strictly zero floating-point literals and zero true-division (`/`) operations anywhere
in this file via built-in AST self-audit (Suite 7). Every probability, tail bound, and inequality
is computed using exact integers and `fractions.Fraction`.
"""

import ast
from fractions import Fraction
from math import comb
from pathlib import Path


def ceil_log2(n: int) -> int:
    """Exact integer ceiling of log2(n) for n >= 1."""
    assert n >= 1
    if n == 1:
        return 0
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    """Exact integer floor of log2(n) for n >= 1."""
    assert n >= 1
    return n.bit_length() - 1


def isqrt_exact(n: int) -> int:
    """Exact integer square root (floor)."""
    assert n >= 0
    if n < 2:
        return n
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == n:
            return mid
        if sq < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


def suite1_tower_nonclosure_and_complref():
    """Suite 1: Verify Proposition 1.2 (equiv. of infinitely many stretches & ro. => lin.)
    and Theorem 2.1 (sparse tower non-closure + explicit ComplRef counterexample)."""
    # 1A. Proposition 1.2: ro. => lin. (m^k >= c*m for m >= 2 when k = ceil_log2(c) + 1)
    for c in range(1, 33):
        k = ceil_log2(c) + 1
        for m in (2, 3, 5, 17):
            assert (m ** k) >= c * m
        # Infinitely-many stretches equivalence: [M*m, c*M*m] subset [m, (c*M)*m]
        for M in (2, 10, 100):
            C = c * M
            for m in (2, 7):
                m_prime = M * m
                assert m_prime > M
                assert m <= m_prime <= c * m_prime == C * m

    # 1B. Sparse tower S_tower: M_2 = 100, M_{k+1} = (k * M_k)^k + 1
    # Check S_tower cap {n : n^d in S_tower} is empty on all blocks k >= d.
    M_tower = {2: 100}
    for k in range(2, 6):
        M_tower[k + 1] = ((k * M_tower[k]) ** k) + 1
    for d in range(2, 6):
        for k in range(d, 6):
            lo, hi = M_tower[k], k * M_tower[k]
            next_lo = M_tower[k + 1]
            assert lo > k
            assert hi < (lo ** d) <= (hi ** d) < next_lo

    # 1C. Exact ComplRef counterexample tower S_2: M_2 = 100, M_{k+1} = (k * M_k)^2 + 10
    M2 = {2: 100}
    for k in range(2, 7):
        M2[k + 1] = ((k * M2[k]) ** 2) + 10
    blocks = [(M2[k], k * M2[k]) for k in range(2, 8)]

    def in_S2(n: int) -> bool:
        for lo, hi in blocks:
            if lo <= n <= hi:
                return True
        return False

    # Verify S_2 cap {n : n^2 in S_2} == empty across all blocks k=2..6
    for k in range(2, 7):
        lo, hi = M2[k], k * M2[k]
        next_lo = M2[k + 1]
        assert k < lo
        assert hi < lo * lo <= hi * hi < next_lo

    # Simulate the exact reduction f(0x) = 0x, f(1x) = 1x0^{n^2 - n} on n in [2, 2000]
    def K_oracle(x_bits: str) -> int:
        # Arbitrary deterministic non-trivial function K for exact recovery check
        return (sum((idx + 1) * (1 if ch == "1" else 0) for idx, ch in enumerate(x_bits)) + len(x_bits)) % 2

    def L_lang(y: str) -> int:
        m = len(y)
        if in_S2(m) or m < 2:
            return 0
        if y[0] == "0":
            return K_oracle(y[1:])
        n_root = isqrt_exact(m)
        if n_root * n_root == m and n_root >= 2 and y[n_root:] == "0" * (m - n_root):
            return K_oracle(y[1:n_root])
        return 0

    def f_red(w: str) -> str:
        n = len(w)
        if n < 2 or w[0] == "0":
            return w
        return w + ("0" * (n * n - n))

    # Test across lengths below block 2, inside block 2 [100, 200], and above block 2
    test_lengths = list(range(2, 15)) + [99, 100, 150, 200, 201, 400]
    for n in test_lengths:
        assert not (in_S2(n) and in_S2(n * n))
        # Test 4 distinct strings x of length n - 1
        for pat in range(4):
            x = "".join("1" if ((i + pat) % 3 == 0) else "0" for i in range(n - 1))
            w0 = "0" + x
            w1 = "1" + x
            fw0, fw1 = f_red(w0), f_red(w1)
            assert n <= len(fw0) <= n * n and n <= len(fw1) <= n * n
            # Recovery machine M'(x) given L' = {w : f(w) in L}
            recovered = L_lang(fw1) if in_S2(n) else L_lang(fw0)
            assert recovered == K_oracle(x)
            # And on every m in S_2, L_m == empty
            if in_S2(n):
                assert L_lang(w0) == 0 and L_lang(w1) == 0

    print("Suite 1 (Proposition 1.2 + Theorem 2.1 tower non-closure & ComplRef counterexample): PASS")


def suite2_windowed_pullback_and_collapses():
    """Suite 2: Verify Theorem 2.2 (Windowed Bounded-Dilation Pullback Lemma), NEXPro split,
    Theorem 3.1 (KLRobust window arithmetic), and Theorem 3.2 (KLMNro/Nisanro exact padding)."""
    # 2A. Windowed Bounded-Dilation Pullback Lemma on 4 concrete bounded-dilation functions
    funcs = [
        ("c0*n^d", lambda n: 3 * (n ** 3), lambda c: (2 * c) ** 3),
        ("c0*n^d*ceil_log2", lambda n: 2 * (n ** 2) * ceil_log2(n + 2), lambda c: (2 * c) ** 2 * (ceil_log2(2 * c) + 2)),
        ("n + p(n)", lambda n: n + 5 * (n ** 2), lambda c: 6 * ((2 * c) ** 2)),
        ("c0*n^d + 1", lambda n: 4 * (n ** 2) + 1, lambda c: 2 * ((2 * c) ** 2)),
    ]
    for name, f, K_fn in funcs:
        # Check bounded multiplicative dilation f(2*c*n) <= K(2c) * f(n) for n >= 2
        for c in (2, 3, 5):
            K2c = K_fn(c)
            for n in range(2, 40):
                assert f(2 * c * n) <= K2c * f(n), f"dilation failed: {name}, c={c}, n={n}"
            for B in (1, 2, 4):
                K = B * K2c
                M = f(10) + 1000
                hi_S = K * M
                # Find m' = min{n >= 2 : f(n) >= M}
                m_prime = 2
                while f(m_prime) < M:
                    m_prime += 1
                assert m_prime >= 3 and f(m_prime - 1) < M
                for n in range(m_prime, c * m_prime + 1):
                    assert M <= f(n) <= B * f(n) <= hi_S, f"pullback failed: {name}, c={c}, B={B}, n={n}"

    # 2B. NEXPro positive (NE <= io. E): every [m, 2^c * m] contains 2^{c*n}
    for c in (1, 2, 3, 4):
        for m in range(2, 3000):
            # Find smallest n >= 1 with 2^{c*n} >= m
            n = 1
            while (1 << (c * n)) < m:
                n += 1
            val = 1 << (c * n)
            assert m <= val <= (1 << c) * m

    # 2C. NEXPro negative (super-exponential gap g(n) = 2^{n^2} avoided completely by lin. S)
    # S = union_{k >= 2} [2^{k^2 + 1}, k * 2^{k^2 + 1}]
    for k in range(2, 30):
        lo = 1 << (k * k + 1)
        hi = k * lo
        prev_g = 1 << (k * k)
        next_g = 1 << ((k + 1) * (k + 1))
        assert prev_g < lo <= hi < next_g

    # 2D. Theorem 3.2 (Nisanro / BFL91 exact single-length padding):
    # q |-> q 1 0^{c0*n^d - |q|} has exact length c0*n^d + 1 and is uniquely decodable.
    for c0, d in ((2, 2), (3, 3)):
        for n in (2, 5, 10):
            N_target = c0 * (n ** d) + 1
            seen = set()
            for qlen in (0, 1, 3, c0 * (n ** d)):
                q = "10" * (qlen // 2) + ("1" if qlen % 2 else "")
                padded = q + "1" + ("0" * (c0 * (n ** d) - qlen))
                assert len(padded) == N_target
                # Decode by stripping trailing zeros and the final '1'
                idx = len(padded) - 1
                while padded[idx] == "0":
                    idx -= 1
                assert padded[idx] == "1"
                decoded = padded[:idx]
                assert decoded == q
                assert padded not in seen
                seen.add(padded)

    print("Suite 2 (Theorem 2.2 Windowed Pullback, NEXPro split, Theorem 3.1/3.2 padding): PASS")


def suite3_linear_guess_hierarchy():
    """Suite 3: Verify Theorem 4.1 (Unconditional NTIME(T) not<= lin. NTIMEGUESS(t1, O(n)))
    stretch containment AND finite backward-induction diagonalization."""
    # 3A. Exact stretch containment: b = i + m + 2 = m_0, |w| <= k_i * b => |z|, |z0|, |z1| in [m_0, (k_i+1)*m_0]
    for i in (1, 5, 20):
        for k_i in (1, 3, 10):
            for m0 in (i + 2, i + 50, i + 500):
                m = m0 - i - 2
                b = i + m + 2
                assert b == m0
                for wlen in (0, 1, k_i * b - 1, k_i * b):
                    zlen = b + wlen
                    assert m0 <= zlen <= (k_i + 1) * m0 < (k_i + 2) * m0
                    if wlen < k_i * b:
                        assert m0 < zlen + 1 <= (k_i + 1) * m0 < (k_i + 2) * m0

    # 3B. Exact finite backward-induction verification on b = 4, k_i = 2 (depth D = k_i * b = 8, 256 paths)
    D = 8
    num_leaves = 1 << D
    # Test 5 distinct computation trees (all-reject, single-accept, half-accept, all-accept, pseudo-random)
    trees = [
        [0] * num_leaves,
        [1 if p == 173 else 0 for p in range(num_leaves)],
        [1 if (p % 2 == 0) else 0 for p in range(num_leaves)],
        [1] * num_leaves,
        [1 if ((p * 37 + 11) % 29 == 0) else 0 for p in range(num_leaves)],
    ]
    for leaf_accepts in trees:
        # True acceptance of M_i on base input (exists path w of length D that accepts)
        Mi_accepts_base = any(leaf_accepts)
        # If L(M_i) agrees with L(M) on all lengths [b, b + D]:
        # Base layer (|w| = D): M accepts 1^i 0 1^m 0 w iff M_i rejects on path w
        layer = [1 - a for a in leaf_accepts]
        # Propagate upward from depth D-1 down to 0: M(z) = M_i(z0) AND M_i(z1)
        for depth in range(D - 1, -1, -1):
            next_layer = []
            for idx in range(1 << depth):
                next_layer.append(1 if (layer[2 * idx] and layer[2 * idx + 1]) else 0)
            layer = next_layer
        assert len(layer) == 1
        M_accepts_base = (layer[0] == 1)
        # Forced contradiction: M accepts base iff M_i rejects on EVERY path iff NOT Mi_accepts_base!
        assert M_accepts_base == (not Mi_accepts_base)

    print("Suite 3 (Theorem 4.1 witness-chaining stretch & finite backward-induction contradiction): PASS")


def suite4_superlinear_nexp_oracle():
    """Suite 4: Verify Theorem 4.2 (exists A: NE^A <= lin. NTIME(O(t1))^A and NEXP^A <= lin. NP^A):
    Cantor pairing, prefix-free disjointness of W_{k,x}, counting inequality, and full finite
    simulation of the greedy monotone fixed-point block construction."""
    # 4A. Cantor pairing k = ((i + c - 2)*(i + c - 1)) // 2 + i satisfies c <= k and is a bijection
    seen_k = set()
    for i in range(1, 35):
        for c in range(1, 35):
            k = ((i + c - 2) * (i + c - 1)) // 2 + i
            assert k >= c and k >= 1
            assert k not in seen_k
            seen_k.add(k)

    # 4B. Prefix-free encoding 1^k 0 enc(n) x w: exact unique decodability & disjointness of W_{k,x}
    def enc_nat(n: int) -> str:
        assert n >= 1
        bits = bin(n)[2:]
        return ("1" * len(bits)) + "0" + bits

    def encode_witness(k: int, x: str, w: str) -> str:
        return ("1" * k) + "0" + enc_nat(len(x)) + x + w

    def decode_witness(y: str):
        # Recover k
        p = 0
        while y[p] == "1":
            p += 1
        k = p
        p += 1  # skip '0'
        # Recover len(bin(n))
        q = p
        while y[q] == "1":
            q += 1
        ell = q - p
        q += 1  # skip '0'
        n = int(y[q:q + ell], 2)
        q += ell
        x = y[q:q + n]
        w = y[q + n:]
        return k, x, w

    encoded_set = set()
    for k in (1, 2, 5):
        for n in (1, 2, 4, 7):
            x_candidates = sorted(set(["0" * n, "1" * n, ("01" * n)[:n]]))
            for x in x_candidates:
                for w in ("000", "101", "11111"):
                    y = encode_witness(k, x, w)
                    assert (k, x, w) == decode_witness(y)
                    # Check length > n
                    assert len(y) == (k + 1) + (2 * (floor_log2(n) + 1) + 1) + n + len(w) > n
                    assert y not in encoded_set
                    encoded_set.add(y)

    # 4C. Verify counting inequality |F_{s+1}| < 2^{(r^2 + r + 1)*m_r + 1} < 2^{(r^2 + r + 3)*m_r + 1} <= 2^{g(n)}
    for r in range(1, 8):
        # Take t1(n) = n * ceil_log2(n + 2) -> g(n) = (n * ceil_log2(n+2)) // 4
        # Need t1(m_r) >= 4 * (r^2 + r + 3) * m_r + 8, satisfied when ceil_log2(m_r + 2) >= 4*(r^2 + r + 3) + 1
        req_exp = 4 * (r * r + r + 3) + 1
        # Check exact exponent comparison (avoiding huge 2^{2^...} allocations, verify on exponents directly)
        m_r = 1 << req_exp
        assert m_r > r
        g_mr = (m_r * ceil_log2(m_r + 2)) // 4
        # Upper bound on log2(|F_{s+1}|): r < 2^{m_r} => P_r = r*(2^{r*m_r+1}-2^{m_r}) < 2^{(r+1)*m_r+1}
        # Total frozen queries < 2^{(r^2 + r + 1)*m_r + 1}
        assert (r * r + r + 1) * m_r + 1 < (r * r + r + 3) * m_r + 1 <= g_mr

    # 4D. Miniature finite simulation of the greedy monotone fixed-point block construction!
    # 6 pairs (k, x), each with witness pool W_{k, x} of size 32 (pairwise disjoint, indices 0..191).
    # Adversarial oracle NTMs that query BOTH their own W_{k,x} and other machines' W_{k',x'}:
    # Each NTM has a list of nondeterministic paths; each path is a list of (query_id, required_bit).
    # Total frozen queries across all 6 pairs <= 6 * 4 = 24 < 32 = |W_{k, x}|!
    num_pairs = 6
    pool_size = 32
    pools = [list(range(p * pool_size, (p + 1) * pool_size)) for p in range(num_pairs)]

    # Adversarial NTMs (each path makes <= 4 queries):
    # Pair 0: accepts unconditionally if its own first witness 0 is NOT in A (self-referential diagonalizer!)
    # Pair 1: accepts iff some witness in W_0 (say 1, 2, or 3) IS in A (depends on pair 0!)
    # Pair 2: accepts iff BOTH witness 0 is NOT in A AND some witness in W_1 (say 32..35) IS in A (2-hop wakeup!)
    # Pair 3: never accepts (contradictory queries on every path)
    # Pair 4: accepts iff witness 128 (its own!) is NOT in A AND witness 129 is NOT in A
    # Pair 5: accepts iff witness 160 IS in A (self-confirming: stays false since A starts empty!)
    ntm_paths = {
        0: [[(0, 0), (1, 0)]],  # queries 0, 1 expecting 0 -> will freeze {0, 1}, pick witness 2!
        1: [[(q, 1)] for q in range(0, 8)],  # wakes up once pair 0 adds witness 2!
        2: [[(0, 0), (q, 1)] for q in range(32, 40)],  # wakes up after pair 1 adds witness 32!
        3: [[(10, 0), (10, 1)]],  # unsatisfiable
        4: [[(128, 0), (129, 0), (130, 0)]],  # freezes {128, 129, 130}, picks 131!
        5: [[(160, 1)]],  # never satisfied when starting from empty A
    }

    def eval_ntm(p: int, oracle: set):
        for path in ntm_paths[p]:
            if all(((q in oracle) == (bit == 1)) for q, bit in path):
                return path
        return None

    A = set()
    F = set()
    E = set()
    while True:
        found = None
        for p in range(num_pairs):
            if p not in E:
                acc_path = eval_ntm(p, A)
                if acc_path is not None:
                    found = (p, acc_path)
                    break
        if found is None:
            break
        p, acc_path = found
        for q, _ in acc_path:
            F.add(q)
        avail = [y for y in pools[p] if y not in F]
        assert len(avail) >= 1
        A.add(avail[0])
        E.add(p)

    # Verify exact fixed-point equivalence for EVERY pair p: N_p^A accepts iff W_p cap A != empty!
    for p in range(num_pairs):
        accepts = eval_ntm(p, A) is not None
        encoded = any((y in A) for y in pools[p])
        assert accepts == encoded, f"Fixed-point mismatch at pair {p}: accepts={accepts}, encoded={encoded}"
    assert E == {0, 1, 2, 4}

    print("Suite 4 (Theorem 4.2 Cantor pairing, prefix-free W_{k,x}, counting & greedy fixed-point): PASS")


def suite5_exact_adaptive_dnf_coupling():
    """Suite 5: 100% exact Fraction enumeration (NO Monte Carlo!) of the Symmetric (G1, G2)
    Adaptive DNF Coupling Lemma (Lemma 5.2) over all 2^{R*C} = 512 matrices and R = 3 rows."""
    R, C = 3, 3
    total_cells = R * C
    N = 2  # DNF width
    Q = 3  # Adaptive decision tree depth

    # Define 4 distinct width-2 DNFs on R x C matrices (list of terms; each term is list of (u, v, sign))
    DNF_A = [[(0, 0, True), (0, 1, True)], [(1, 1, False), (2, 2, True)], [(2, 0, True), (2, 1, True)]]
    DNF_B = [[(u, 0, False), (u, 2, True)] for u in range(R)]
    DNF_C = [[(0, c, True), (1, c, True)] for c in range(C)] + [[(2, 1, False), (2, 2, False)]]
    DNF_D = [[(0, 0, False), (1, 0, False)], [(1, 2, True), (2, 2, True)], [(0, 1, True), (2, 0, False)]]

    # Adaptive depth-3 decision tree:
    # Step 1: query DNF_A -> bit a1
    # Step 2: if a1 == 1 query DNF_B else query DNF_C -> bit a2
    # Step 3: if (a1, a2) in {(0,0), (1,1)} query DNF_D else query DNF_B -> bit a3
    # Output = (a1, a2, a3)
    def eval_dnf_with_witness(dnf, X):
        for term in dnf:
            if all((X[u][v] == sign) for (u, v, sign) in term):
                return True, term
        return False, None

    def run_adaptive(X):
        a1, t1 = eval_dnf_with_witness(DNF_A, X)
        q2 = DNF_B if a1 else DNF_C
        a2, t2 = eval_dnf_with_witness(q2, X)
        q3 = DNF_D if (a1 == a2) else DNF_B
        a3, t3 = eval_dnf_with_witness(q3, X)
        return (a1, a2, a3), [(DNF_A, a1, t1), (q2, a2, t2), (q3, a3, t3)]

    # Pre-decode all 512 matrices and run the adaptive tree once on each
    matrices = []
    runs = []
    ones_count = []
    for mask in range(1 << total_cells):
        X = [[((mask >> (u * C + v)) & 1) == 1 for v in range(C)] for u in range(R)]
        matrices.append(X)
        runs.append(run_adaptive(X))
        ones_count.append(mask.bit_count())

    def mask_with_row_ones(mask: int, u_star: int) -> int:
        row_bits = ((1 << C) - 1) << (u_star * C)
        return mask | row_bits

    # Verify across 3 exact rational probabilities p = 3/4, 4/5, 7/8
    for p in (Fraction(3, 4), Fraction(4, 5), Fraction(7, 8)):
        q_prob = Fraction(1, 1) - p
        # Exact weights for each matrix under Bernoulli(p)^{R*C}
        p_pows = [p ** k for k in range(total_cells + 1)]
        q_pows = [q_prob ** k for k in range(total_cells + 1)]
        mat_prob = [p_pows[ones_count[m]] * q_pows[total_cells - ones_count[m]] for m in range(1 << total_cells)]
        assert sum(mat_prob) == Fraction(1, 1)

        pr_not_G1 = Fraction(0, 1)
        pr_not_G2 = Fraction(0, 1)
        pr_diff = Fraction(0, 1)
        inv_R = Fraction(1, R)

        for mask0 in range(1 << total_cells):
            X0 = matrices[mask0]
            out0, trace0 = runs[mask0]
            w_base = mat_prob[mask0] * inv_R
            for u_star in range(R):
                mask1 = mask_with_row_ones(mask0, u_star)
                X1 = matrices[mask1]
                out1, trace1 = runs[mask1]

                # G2: for all k in trace0 where a_k == True, q_k(X1) == True
                G2_holds = True
                for (dnf_k, a_k, _) in trace0:
                    if a_k:
                        val1, _ = eval_dnf_with_witness(dnf_k, X1)
                        if not val1:
                            G2_holds = False
                            break

                # G1: for all k in trace1 where a_k == True, q_k(X0) == True
                G1_holds = True
                for (dnf_k, a_k, _) in trace1:
                    if a_k:
                        val0, _ = eval_dnf_with_witness(dnf_k, X0)
                        if not val0:
                            G1_holds = False
                            break

                # Core induction claim: G1 AND G2 => IDENTICAL transcript (and hence out0 == out1)!
                if G1_holds and G2_holds:
                    assert out0 == out1, "Induction claim violated!"

                if not G1_holds:
                    pr_not_G1 += w_base
                if not G2_holds:
                    pr_not_G2 += w_base
                if out0 != out1:
                    pr_diff += w_base

        # Exact theoretical upper bounds from Lemma 5.2:
        bound_G1 = Fraction(1, 1) - (p ** (Q * N))
        bound_G1_lin = Fraction(Q * N, 1) * q_prob
        bound_G2 = Fraction(Q * N, R)

        assert pr_not_G1 <= bound_G1 <= bound_G1_lin, f"p={p}: G1 {pr_not_G1} > {bound_G1}"
        assert pr_not_G2 <= bound_G2, f"p={p}: G2 {pr_not_G2} > {bound_G2}"
        assert pr_diff <= pr_not_G1 + pr_not_G2 <= bound_G1 + bound_G2

    print("Suite 5 (Lemma 5.2 exact 512x3 Fraction verification of adaptive (G1, G2) DNF coupling): PASS")


def suite6_exact_algebraic_bounds_theorem5():
    """Suite 6: Verify all zero-float algebraic, amplification, and Borel-Cantelli bounds in Theorem 5.1."""
    # 6A. AM-GM zero-calculus inequality: 2^{a/b} <= 1 + a/b  <=>  2^a * b^b <= (b + a)^b
    # (which yields 1 - 2^{-a/b} <= a/b without floats or calculus!)
    for b in range(1, 35):
        for a in range(1, b + 1):
            assert (1 << a) * (b ** b) <= ((b + a) ** b)

    # 6B. Single-block isolation inequality: 2^{d + 4} > d * (d + 4) for all d >= 1
    for d in range(1, 60):
        assert (1 << (d + 4)) > d * (d + 4)

    # 6C. Exact rational Markov-on-2^X BPP amplification:
    # Pr[Bin(2u, 1/3) >= u] <= (8/9)^u for all u = 1..15, and (8/9)^6 < 1/2
    p_err = Fraction(1, 3)
    p_ok = Fraction(2, 3)
    for u in range(1, 16):
        s = 2 * u
        exact_tail = sum(Fraction(comb(s, k), 1) * (p_err ** k) * (p_ok ** (s - k)) for k in range(u, s + 1))
        markov_bound = Fraction(8, 9) ** u
        assert exact_tail <= markov_bound
    # Exact integer inequality 2 * 8^6 < 9^6 => (8/9)^6 < 1/2 => m * (8/9)^{6m} < m * 2^{-m} <= 1/2 for m >= 2
    assert 2 * (8 ** 6) == 524288 < 531441 == (9 ** 6)
    for m in range(2, 40):
        assert Fraction(m, 1) * (Fraction(8, 9) ** (6 * m)) <= Fraction(m, 1 << m) <= Fraction(1, 2)

    # 6D. Exact rational Borel-Cantelli decay for Theorem 5.1 (BPP^A):
    # P_m = 2 * (2^{-(m // 4)} + (3 * (2m)^{2d + 3} + m) / 2^m)
    threshold_frac = Fraction(1, 10 ** 6)
    for d in (3, 4, 5):
        m_test = 160 + 40 * d
        p_m = Fraction(2, 1 << (m_test // 4)) + Fraction(2 * (3 * ((2 * m_test) ** (2 * d + 3)) + m_test), 1 << m_test)
        p_next = Fraction(2, 1 << ((m_test + 4) // 4)) + Fraction(
            2 * (3 * ((2 * (m_test + 4)) ** (2 * d + 3)) + (m_test + 4)), 1 << (m_test + 4)
        )
        assert p_m < threshold_frac and p_next < p_m

    print("Suite 6 (Theorem 5.1 AM-GM, block-isolation, exact BPP Markov-2^X & Borel-Cantelli): PASS")


def suite7_scale_collision_map_and_ast_audit():
    """Suite 7: Verify scale-collision obstruction map for composed ro. theorems on sparse lin. towers
    AND run built-in AST self-audit enforcing zero float literals and zero `/` (ast.Div) nodes."""
    # 7A. Scale collisions for TimeSpTrade (n^alpha vs n^2), CktLowerBound (n vs n^{k+2}),
    # NexpHier (n vs n^{2k}), MAEXP (n vs n^{2k}), PolyHier k>=2 (n vs n^{c+1}):
    # On S_tower with M_2 = 100, M_{k+1} = (k * M_k)^{10} + 1, EVERY exponent e in 2..9 has empty intersection!
    M = {2: 100}
    for k in range(2, 6):
        M[k + 1] = ((k * M[k]) ** 10) + 1
    for k in range(2, 6):
        lo, hi = M[k], k * M[k]
        next_lo = M[k + 1]
        for exp in range(2, 10):
            assert hi < (lo ** exp) <= (hi ** exp) < next_lo

    # 7B. Built-in AST zero-float / zero-truediv audit on this file
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_floats = []
    bad_divs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_floats.append((node.lineno, node.value))
        if isinstance(node, ast.Div):
            bad_divs.append(getattr(node, "lineno", -1))
    assert not bad_floats, f"Found float literals: {bad_floats}"
    assert not bad_divs, f"Found true-division `/` nodes: {bad_divs}"

    print("Suite 7 (Composed scale-collision map + AST zero-float / zero-truediv self-audit): PASS")


if __name__ == "__main__":
    suite1_tower_nonclosure_and_complref()
    suite2_windowed_pullback_and_collapses()
    suite3_linear_guess_hierarchy()
    suite4_superlinear_nexp_oracle()
    suite5_exact_adaptive_dnf_coupling()
    suite6_exact_algebraic_bounds_theorem5()
    suite7_scale_collision_map_and_ast_audit()
    print("PASS")
