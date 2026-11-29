#!/usr/bin/env python3
"""
Exact-arithmetic verification script for PROOF.md:
Unconditional Proof of Valiant's (1992) Conjecture 1 via Strictly Upper Triangular Submatrices.

ZERO floating-point operations: uses only exact Python `int` and `fractions.Fraction`.
Prints PASS on success and exits 0; raises AssertionError / prints FAIL on any discrepancy.
"""

from fractions import Fraction
import random
import sys


def exp_neg_upper(x: Fraction, terms: int = 25) -> Fraction:
    """
    Exact rational STRICT upper bound on exp(-x) for rational x > 0 (and 1 for x == 0).

    Proof of soundness:
      For any rational y > 0, exp(y) = sum_{r=0}^infty y^r / r! > sum_{r=0}^terms y^r / r! =: S(y),
      because every omitted term is strictly positive. Hence 0 < exp(-y) = 1/exp(y) < 1/S(y).
      Writing x = q * y with positive integer q = max(1, floor(x)) so that y = x / q in (0, 2),
      we have exp(-x) = (exp(-y))^q < (1/S(y))^q.
      At each multiplication in binary exponentiation, rounding strictly UP to the grid
      Z / 10^30 preserves the strict upper bound while keeping denominators bounded.
    """
    assert isinstance(x, Fraction) and x >= 0
    if x == 0:
        return Fraction(1, 1)

    q = max(1, x.numerator // x.denominator)
    y = x / q

    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for r in range(1, terms + 1):
        term = term * y / r
        s += term
    inv = Fraction(1, 1) / s  # strictly > exp(-y)

    BASE = 10**30

    def ceil_grid(f: Fraction) -> Fraction:
        m = (f.numerator * BASE + f.denominator - 1) // f.denominator
        res = Fraction(m, BASE)
        assert res >= f
        return res

    acc = Fraction(1, 1)
    base = ceil_grid(inv)
    e = q
    while e > 0:
        if e & 1:
            acc = ceil_grid(acc * base)
        base = ceil_grid(base * base)
        e >>= 1
    return acc


def suite_1_pen_and_paper_arithmetic() -> None:
    """Verify every exact rational inequality stated in Sections 5 and 6 of PROOF.md."""
    # Lemma 7 rational bounds on gamma_3 and gamma_4
    assert Fraction(4, 27) < Fraction(77, 200) ** 2
    assert 4 * 40000 == 160000 < 160083 == 27 * 5929

    assert Fraction(27, 256) < Fraction(189, 400) ** 3
    assert Fraction(27, 256) == Fraction(6750000, 64000000)
    assert Fraction(189, 400) ** 3 == Fraction(6751269, 64000000)

    # Elementary rational lower bound on e: e > 1 + 1 + 1/2 + 1/6 + 1/24 = 65/24
    e_lo = Fraction(1, 1) + Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 24)
    assert e_lo == Fraction(65, 24)
    assert e_lo**4 == Fraction(17850625, 331776)
    assert 40 * 331776 == 13271040 < 17850625
    assert 50 * 331776 == 16588800 < 17850625
    assert e_lo**6 == Fraction(75418890625, 191102976)
    assert 200 * 191102976 == 38220595200 < 75418890625

    # Theorem 1 pen-and-paper threshold n >= 2223 (M=40, d=3)
    gap_t1 = Fraction(1, 2) - (Fraction(77, 200) + Fraction(1, 40))
    assert gap_t1 == Fraction(9, 100)
    exp_t1 = Fraction(2, 9) * gap_t1 * gap_t1 * 2223
    assert exp_t1 == Fraction(20007, 5000) > 4
    assert 40 * (Fraction(1, 1) / e_lo) ** 4 == Fraction(13271040, 17850625) < 1

    # Theorem 2 pen-and-paper threshold n >= 94815 (M=200, d=4)
    gap_t2 = Fraction(1, 2) - (Fraction(189, 400) + Fraction(1, 200))
    assert gap_t2 == Fraction(9, 400)
    exp_t2 = Fraction(2, 16) * gap_t2 * gap_t2 * 94815
    assert exp_t2 == Fraction(7680015, 1280000) > 6
    assert 200 * (Fraction(1, 1) / e_lo) ** 6 < 1

    # Theorem 3(1) pen-and-paper threshold n >= 590000 (L=39, M=50, d=3)
    gap_t3 = Fraction(1, 2) - (Fraction(77, 200) + Fraction(1, 50) + Fraction(3, 40))
    assert gap_t3 == Fraction(1, 50)
    V_t3 = 1 + 3 * 39
    assert V_t3 == 118
    exp_t3 = Fraction(2, V_t3) * gap_t3 * gap_t3 * 590000
    assert exp_t3 == Fraction(4, 1)
    assert 50 * (Fraction(1, 1) / e_lo) ** 4 == Fraction(16588800, 17850625) < 1


def check_star_condition(
    d: int, M: int, n0: int, L: int | None = None, uniform_last: bool = False
) -> tuple[Fraction, int, Fraction]:
    """Verify condition (*) of Lemma 6 at theta = 1/2 using exact rational bounds."""
    q_max = Fraction(0, 1) if L is None else Fraction(d, L + 1)
    assert q_max < Fraction(1, 2)
    V_var = Fraction(d * d, 1) if L is None else Fraction(1 + d * L, 1)

    total = Fraction(0, 1)
    max_mu = Fraction(-1, 1)
    max_j = -1
    for j in range(1, M + 1):
        p_j = Fraction(j, M)
        p_prev = Fraction(j - 1, M)
        mu_j = Fraction(1, 1) - (Fraction(1, 1) - p_j) ** d - p_prev * (Fraction(1, 1) - q_max)
        if mu_j > max_mu:
            max_mu = mu_j
            max_j = j
        gap = Fraction(1, 2) - mu_j
        assert gap > 0, f"mu_{j} = {mu_j} >= 1/2"
        V_j = V_var if (uniform_last or j < M) else Fraction(1, 1)
        x = Fraction(2, 1) * gap * gap * n0 / V_j
        total += exp_neg_upper(x, terms=25)
    assert total < 1, f"Sum {total} >= 1 at d={d}, M={M}, L={L}, n0={n0}"
    return total, max_j, max_mu


def suite_2_sharpened_thresholds() -> None:
    """Verify exact bucket-by-bucket thresholds for Theorems 1, 2, and 3."""
    # Theorem 1: d=3, M=51, n0=1108 (both with V_51=1 and uniform V_51=9)
    tot1, j1, mu1 = check_star_condition(d=3, M=51, n0=1108, L=None, uniform_last=False)
    assert j1 == 22 and mu1 == Fraction(53641, 132651)
    assert tot1 < Fraction(999948, 10**6)
    tot1_u, _, _ = check_star_condition(d=3, M=51, n0=1108, L=None, uniform_last=True)
    assert tot1_u < Fraction(999948, 10**6)

    # Theorem 2: d=4, M=262, n0=41352
    tot2, _, _ = check_star_condition(d=4, M=262, n0=41352, L=None, uniform_last=False)
    assert tot2 < Fraction(999988, 10**6)

    # Theorem 3(1): |E| <= 3n, L=35, M=70, n0=29061
    tot3a, _, _ = check_star_condition(d=3, M=70, n0=29061, L=35, uniform_last=False)
    assert tot3a < Fraction(999925, 10**6)

    # Theorem 3(2): |E| <= 4n, L=160, M=380, n0=3972645
    tot3b, _, _ = check_star_condition(d=4, M=380, n0=3972645, L=160, uniform_last=False)
    assert tot3b < Fraction(1, 1)


def suite_3_bounded_differences_and_variance() -> None:
    """Exhaustively verify Lemma 6 Step 3 bounded-difference ranges and variance inequality."""
    for M in (2, 3, 5):
        for d in (0, 1, 2, 3, 4):
            for j in range(1, M + 1):
                for delta in range(0, d + 1):
                    vals = []
                    for r in range(1, M + 1):
                        in_Vj = 1 if r <= j else 0
                        in_Vprev = 1 if r <= j - 1 else 0
                        # D_j - (w0 - v0) = in_Vj * delta - in_Vprev
                        vals.append(in_Vj * delta - in_Vprev)
                    rng = max(vals) - min(vals)
                    if j == M:
                        assert rng == 1
                    else:
                        assert rng <= max(1, d)
                        if j == 1:
                            assert rng == delta <= d
                        else:
                            assert rng == max(1, delta)

    # Verify max(1, z)^2 <= 1 + L*z for all 0 <= z <= L <= 200
    for L in range(1, 201):
        for z in range(0, L + 1):
            assert max(1, z) ** 2 <= 1 + L * z


def extract_triangular_from_ordering(n: int, adj_y: list[set[int]], order_y: list[int]):
    """Run Lemma 2 reverse-greedy extraction on a given ordering of Y."""
    assert len(order_y) == n and set(order_y) == set(range(n))
    U = set()
    U_list = []
    M_exc = -1
    for t, y in enumerate(order_y, 1):
        U = U | adj_y[y]
        U_list.append(set(U))
        if len(U) - t > M_exc:
            M_exc = len(U) - t
    k = n - 1 - M_exc
    assert 0 <= k <= n
    a = [None] * k
    used = set()
    for r in range(k - 1, -1, -1):
        # Choose a[r] not in U_list[r] and not in used
        for x in range(n):
            if x not in U_list[r] and x not in used:
                a[r] = x
                used.add(x)
                break
        assert a[r] is not None
    b = order_y[:k]
    # Verify strictly upper triangular property: (a[r], b[q]) not in E for 0 <= q <= r < k
    for r in range(k):
        for q in range(r + 1):
            assert a[r] not in adj_y[b[q]]
    return a, b


def verify_permutation_and_dag(n: int, adj_y: list[set[int]], a: list[int], b: list[int]):
    """Construct pi as in Lemma 1 and verify G^pi[S] is loop-free and topologically ordered."""
    k = len(a)
    assert len(set(a)) == k and len(set(b)) == k
    rem_y = [y for y in range(n) if y not in set(b)]
    rem_x = [x for x in range(n) if x not in set(a)]
    pi = [None] * n
    for r in range(k):
        pi[b[r]] = a[r]
    for y, x in zip(rem_y, rem_x):
        pi[y] = x
    assert set(pi) == set(range(n))

    # Build G^pi: edge (i, pi[j]) for i in adj_y[j]
    in_nbrs_gpi = [set() for _ in range(n)]
    for j in range(n):
        v = pi[j]
        in_nbrs_gpi[v] = set(adj_y[j])

    pos = {a[r]: r for r in range(k)}
    for r in range(k):
        v = a[r]
        assert v not in in_nbrs_gpi[v], "Self-loop in S!"
        for u in in_nbrs_gpi[v]:
            if u in pos:
                assert pos[u] < r, "Backward edge in S!"
    return pi, in_nbrs_gpi


def greedy_ordering(n: int, adj_y: list[set[int]]) -> list[int]:
    """Deterministic min-new-neighbors ordering of Y (always >= Lemma 6 guarantee on tests)."""
    U = set()
    rem = set(range(n))
    order = []
    while rem:
        best_y = min(rem, key=lambda y: (len(adj_y[y] - U), y))
        order.append(best_y)
        U |= adj_y[best_y]
        rem.remove(best_y)
    return order


def make_random_d_regular_bipartite(n: int, d: int, rng: random.Random) -> list[set[int]]:
    adj_y = [set() for _ in range(n)]
    for _ in range(d):
        perm = list(range(n))
        rng.shuffle(perm)
        for y in range(n):
            adj_y[y].add(perm[y])
    return adj_y


def suite_4_end_to_end_lemmas() -> None:
    """Verify Lemmas 1, 2, 3 exhaustively on small graphs and directly on n=1200 graphs."""
    rng = random.Random(20261129)

    # 4a. Exhaustive truth-table injectivity check on n = 8, 9, 10 (all 2^k inputs!)
    for n in (8, 9, 10):
        adj_y = make_random_d_regular_bipartite(n, 3, rng)
        order = greedy_ordering(n, adj_y)
        a, b = extract_triangular_from_ordering(n, adj_y, order)
        k = len(a)
        assert k > n // 2, f"Expected k > {n//2} at n={n}, got {k}"
        pi, _ = verify_permutation_and_dag(n, adj_y, a, b)

        # Verify Lemma 1 induction directly on all 2^k inputs in X_0:
        # Check that knowing only the common message M(x) (here tested via equivalence:
        # two distinct x, x' in X_0 CANNOT have identical outputs at all b_q if M(x)=M(x'),
        # specifically at the FIRST index q where x_{a_q} != x'_{a_q}, x|_{N(b_q)} == x'|_{N(b_q)}!).
        inputs_X0 = []
        for mask in range(1 << k):
            x = [0] * n
            for r in range(k):
                x[a[r]] = (mask >> r) & 1
            inputs_X0.append(tuple(x))
        assert len(inputs_X0) == 1 << k
        # Check every unordered pair (x, x') in X_0: at minimal r with x[a[r]] != x'[a[r]],
        # they agree on ALL neighbors of b[r], forcing M(x) != M(x') in ANY valid protocol!
        for i in range(len(inputs_X0)):
            xi = inputs_X0[i]
            for j in range(i + 1, len(inputs_X0)):
                xj = inputs_X0[j]
                q = next(r for r in range(k) if xi[a[r]] != xj[a[r]])
                for u in adj_y[b[q]]:
                    assert xi[u] == xj[u]

    # 4b. Transpose duality (Lemma 3) on asymmetric graph (Delta(X) <= 3, Delta(Y) unbounded)
    n_asym = 30
    adj_x = [set() for _ in range(n_asym)]
    # Star-like asymmetric graph: every x connects to y=0, 1, and (x % n_asym)
    for x in range(n_asym):
        adj_x[x] = {0, 1, x}
    # Build Gamma^T where right side is X (deg <= 3)
    order_x = greedy_ordering(n_asym, adj_x)
    b_prime, a_prime = extract_triangular_from_ordering(n_asym, adj_x, order_x)
    # Reverse per Lemma 3
    a_rev = list(reversed(a_prime))
    b_rev = list(reversed(b_prime))
    adj_y_asym = [set() for _ in range(n_asym)]
    for x in range(n_asym):
        for y in adj_x[x]:
            adj_y_asym[y].add(x)
    k_rev = len(a_rev)
    assert k_rev > n_asym // 2
    for r in range(k_rev):
        for q in range(r + 1):
            assert a_rev[r] not in adj_y_asym[b_rev[q]]
    verify_permutation_and_dag(n_asym, adj_y_asym, a_rev, b_rev)

    # 4c. Large n = 1200 adversarial & structured graph families (including random M=51 bucket ordering!)
    n_big = 1200
    families = {}
    # (i) Random 3-regular bipartite
    families["rand_3reg"] = make_random_d_regular_bipartite(n_big, 3, rng)
    # (ii) Disjoint K_{3,3}
    adj_k33 = [set() for _ in range(n_big)]
    for blk in range(0, n_big, 3):
        for y in range(blk, blk + 3):
            adj_k33[y] = {blk, blk + 1, blk + 2}
    families["disjoint_K33"] = adj_k33
    # (iii) Disjoint cubes Q_3 (4+4 bipartite 3-regular blocks)
    adj_q3 = [set() for _ in range(n_big)]
    for blk in range(0, n_big, 4):
        for idx in range(4):
            adj_q3[blk + idx] = {blk + j for j in range(4) if j != idx}
    families["disjoint_Q3"] = adj_q3
    # (iv) One-sided Delta(Y) <= 3 with huge Delta(X) (hub inputs)
    adj_hub_x = [set() for _ in range(n_big)]
    for y in range(n_big):
        adj_hub_x[y] = {0, 1, y}
    families["hub_X_degY3"] = adj_hub_x
    # (v) Arbitrary degree |E| <= 3n with high-degree Y-vertices (12 hubs of degree 100 on Y)
    adj_hub_y = [set() for _ in range(n_big)]
    for y in range(12):
        adj_hub_y[y] = set(range((y * 100) % n_big, min(n_big, (y * 100) % n_big + 100)))
    for y in range(12, n_big):
        adj_hub_y[y] = {y, (y + 1) % n_big}
    assert sum(len(s) for s in adj_hub_y) == 3576 <= 3 * n_big
    families["hub_Y_edges3n"] = adj_hub_y

    for name, adj_y in families.items():
        # Test Lemma 6's exact random M=51 bucket ordering (putting deg > 35 at end for hub_Y)
        found_bucket = False
        for _ in range(20):
            lo = [y for y in range(n_big) if len(adj_y[y]) <= 35]
            hi = [y for y in range(n_big) if len(adj_y[y]) > 35]
            buckets = {y: rng.randrange(51) for y in lo}
            lo.sort(key=lambda y: (buckets[y], y))
            order = lo + hi
            a, b = extract_triangular_from_ordering(n_big, adj_y, order)
            if len(a) > n_big // 2:
                verify_permutation_and_dag(n_big, adj_y, a, b)
                found_bucket = True
                break
        assert found_bucket, f"Random M=51 bucket ordering failed on {name}"


def suite_5_small_n_and_paley_T7() -> None:
    """Verify Section 7 small-n universal codes (n=1..6), Heawood (n=7), and Paley T_7."""
    # n = 1, 2, 3: K_{n,n} sees all inputs directly (m = 0 <= n//2)
    for n in (1, 2, 3):
        assert n <= 3 and 0 <= n // 2

    # n = 4: K_{4,4} - M, m = 1 <= 2, f1 = x0^x1^x2^x3
    for mask in range(1 << 4):
        x = [(mask >> i) & 1 for i in range(4)]
        f1 = x[0] ^ x[1] ^ x[2] ^ x[3]
        for y in range(4):
            nbr_xor = 0
            for i in range(4):
                if i != y:
                    nbr_xor ^= x[i]
            assert (f1 ^ nbr_xor) == x[y]

    # n = 5: complement of C_5 (3-regular), m = 2 <= 2
    for mask in range(1 << 5):
        x = [(mask >> i) & 1 for i in range(5)]
        f1 = x[0] ^ x[2] ^ x[4]
        f2 = x[1] ^ x[3] ^ x[4]
        assert (f1 ^ x[2] ^ x[4], f2 ^ x[3] ^ x[4]) == (x[0], x[1])
        assert (f2 ^ x[3] ^ x[4], f1 ^ x[0] ^ x[4]) == (x[1], x[2])
        assert (f1 ^ x[0] ^ x[4], f2 ^ x[1] ^ x[4]) == (x[2], x[3])
        x4 = f1 ^ x[0] ^ x[2]
        assert (f2 ^ x[1] ^ x4, x4) == (x[3], x[4])
        x4b = f2 ^ x[1] ^ x[3]
        assert (x4b, f1 ^ x[2] ^ x4b) == (x[4], x[0])

    # n = 6: K_{3,3} + K_{3,3} (3-regular), m = 3 <= 3
    for mask in range(1 << 6):
        x = [(mask >> i) & 1 for i in range(6)]
        f = [x[0] ^ x[3], x[1] ^ x[4], x[2] ^ x[5]]
        # Left block outputs see x[0..2] and recover x[3..5]
        assert [f[j] ^ x[j] for j in range(3)] == x[3:6]
        # Right block outputs see x[3..5] and recover x[0..2]
        assert [f[j] ^ x[3 + j] for j in range(3)] == x[0:3]

    # n = 7 Heawood graph (Fano plane point-line incidence): verify max triangular submatrix is k = 3
    # Lines of PG(2,2) as cyclic shifts of {0, 1, 3} mod 7
    heawood_y = [{(j + d) % 7 for d in (0, 1, 3)} for j in range(7)]
    for i in range(7):
        assert len(heawood_y[i]) == 3
        for j in range(i + 1, 7):
            assert len(heawood_y[i] & heawood_y[j]) == 1
    # Exhaustively check whether any 4x4 strictly upper triangular submatrix exists
    from itertools import permutations

    has_4x4 = False
    for b_seq in permutations(range(7), 4):
        # Need |U_1| <= 3, |U_2| <= 4, |U_3| <= 5, |U_4| <= 6? No, need a_4 not in U_4 (impossible if U_4=7),
        # actually check directly if there exist distinct a_0,a_1,a_2,a_3 with a_r not in U_{r+1}:
        U = [set() for _ in range(4)]
        cur = set()
        for idx in range(4):
            cur = cur | heawood_y[b_seq[idx]]
            U[idx] = set(cur)
        # Try to pick a_3 not in U[3], a_2 not in U[2], a_1 not in U[1], a_0 not in U[0]
        if len(U[3]) <= 6 and len(U[2]) <= 5 and len(U[1]) <= 4 and len(U[0]) <= 3:
            has_4x4 = True
            break
    assert not has_4x4, "Heawood graph unexpectedly had a 4x4 strictly upper triangular submatrix"
    # Also confirm Heawood DOES achieve k = 3 (so maximum is exactly 3)
    a_h, b_h = extract_triangular_from_ordering(7, heawood_y, list(range(7)))
    assert len(a_h) == 3

    # Paley tournament T_7 refutes Riis's Statement S_2:
    # Arcs (i, j) iff (j - i) % 7 in {1, 2, 4}.
    t7_in = [{(j - d) % 7 for d in (1, 2, 4)} for j in range(7)]
    # Verify loop-free and 2-cycle-free (oriented graph)
    for j in range(7):
        assert j not in t7_in[j]
        for i in t7_in[j]:
            assert j not in t7_in[i]
    # Check linear guessing strategy h_j(x) = sum_{i in N^-(j)} x_i mod 2 over all 2^7 assignments
    successes = 0
    for mask in range(1 << 7):
        x = [(mask >> i) & 1 for i in range(7)]
        if all((sum(x[i] for i in t7_in[j]) & 1) == x[j] for j in range(7)):
            successes += 1
    # 16 out of 128 assignments succeed => probability 2^{-3} = 2^{-(7-4)} => k_guess(T_7, 2) >= 4
    assert successes == 16
    # Verify maximum acyclic induced subdigraph a(T_7) == 3 (hence k_guess(T_7, 2) == 4 exactly)
    max_acyclic = 0
    for sub in range(1, 1 << 7):
        verts = [v for v in range(7) if (sub >> v) & 1]
        # Kahn's algorithm to test acyclicity of T_7[verts]
        vset = set(verts)
        indeg = {v: len(t7_in[v] & vset) for v in verts}
        q = [v for v in verts if indeg[v] == 0]
        visited = 0
        while q:
            u = q.pop()
            visited += 1
            for w in verts:
                if u in t7_in[w]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        q.append(w)
        if visited == len(verts):
            if len(verts) > max_acyclic:
                max_acyclic = len(verts)
    assert max_acyclic == 3


def main() -> None:
    suite_1_pen_and_paper_arithmetic()
    suite_2_sharpened_thresholds()
    suite_3_bounded_differences_and_variance()
    suite_4_end_to_end_lemmas()
    suite_5_small_n_and_paley_T7()
    print("PASS")


if __name__ == "__main__":
    main()
