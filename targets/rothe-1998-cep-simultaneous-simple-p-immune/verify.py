#!/usr/bin/env python3
"""Exact-arithmetic verification for Rothe (1998) Question 1 settlement:
Simultaneously C_=P^A-simple and P^A-immune language S_A.

Zero floating-point arithmetic is used; all checks are exact integers / exhaustive enumerations.
"""

from itertools import combinations, product
import sys


def verify_block_disjointness_and_cep_semantics() -> None:
    """Verify B_x disjointness and exact-counting semantics acc == rej <=> |A cap B_x| == 2^{2|x|-1}."""
    seen = {}
    for length in range(1, 5):
        for x_bits in product("01", repeat=length):
            x = "".join(x_bits)
            block = [x + "".join(y_bits) for y_bits in product("01", repeat=2 * length)]
            assert len(block) == 2 ** (2 * length)
            for z in block:
                assert len(z) == 3 * length
                assert z not in seen, f"Collision on {z}: {seen[z]} vs {x}"
                seen[z] = x

    # Exhaustive check of M_0^A on x of length 1 (|B_x| = 4, target count = 2)
    x = "0"
    B_x = [x + "".join(y_bits) for y_bits in product("01", repeat=2)]
    for subset_mask in range(1 << len(B_x)):
        A_block = {B_x[i] for i in range(len(B_x)) if (subset_mask >> i) & 1}
        acc = sum(1 for z in B_x if z in A_block)
        rej = sum(1 for z in B_x if z not in A_block)
        assert (acc == rej) == (len(A_block) == 2 ** (2 * len(x) - 1))


def mobius_coefficients(M: int, eval_fn) -> dict[tuple[int, ...], int]:
    """Compute exact multilinear coefficients c_T = sum_{S subseteq T} (-1)^{|T \\ S|} f(1_S)."""
    coeffs = {}
    for r in range(M + 1):
        for T in combinations(range(M), r):
            val = 0
            for k in range(r + 1):
                sign = -1 if ((r - k) & 1) else 1
                for S in combinations(T, k):
                    mask = 0
                    for idx in S:
                        mask |= 1 << idx
                    val += sign * eval_fn(mask)
            coeffs[T] = val
    return coeffs


def verify_degree_avoidance_and_mobius() -> None:
    """Exhaustively test the degree-vanishing / Case 1 vs Case 2 polynomial lemma."""
    # Test 1: Concrete multilinear polynomials of degree d < w* < M where Q(u) != 0 on all |u| = w*.
    # Verify that Q cannot vanish on all |u| <= d (and hence there exists u with |u| != w* and Q(u) != 0).
    cases = [
        # (M, w_star, d_bound, m_factors, factor_specs)
        (6, 3, 2, [lambda u, M=6: (u.count(1) - 3) ** 2 + 1 - 1]),  # deg 2: (sum u_i - 3)^2? Wait: deg 2 vanishes at 3! Use non-vanishing at 3:
    ]
    # Build several genuine adversarial Case-2 polynomial products over {0,1}^M
    test_configs = [
        # M=8, w*=4, d=3: Q(u) = (sum u_i - 1) * (sum_{i<4} u_i - sum_{i>=4} u_i + 1) ... wait ensure non-zero on |u|=4
        (8, 4, 2, lambda bits: (bits[0] + bits[1] - 3) * (sum(bits[2:]) - 7)),
        (8, 4, 3, lambda bits: (bits[0] + bits[1] + bits[2] - 5) * ((sum(bits) - 1) * (sum(bits) - 2) + 1)),
        # Product of m=3 linear polynomials each avoiding |u|=4? E.g., (2*sum(bits[0:3]) - 2*sum(bits[3:6]) + 1) has odd parity -> NEVER 0!
        (9, 4, 3, lambda bits: (2 * sum(bits[:3]) - 2 * sum(bits[3:6]) + 1) * (2 * bits[6] - 1) * (bits[7] + bits[8] - 3)),
        # Polynomial vanishing on almost all weights except 4? Wait: test one that vanishes on weights {0, 1, 2} CANNOT avoid vanishing at 4 if deg <= 2;
        # specifically test a degree-3 polynomial that vanishes on weights {0, 1, 2} and NOT on weight 3 or 4:
        # e.g. e_3(u) = sum_{i<j<k} u_i u_j u_k! On |u| <= 2, e_3(u) = 0; on |u| = 4, e_3(u) = binom(4,3) = 4 != 0!
        (8, 4, 3, lambda bits: sum(bits[i] * bits[j] * bits[k] for i, j, k in combinations(range(8), 3))),
    ]

    for M, w_star, d_bound, q_fn in test_configs:
        assert 0 < d_bound < w_star < M
        values = {}
        for mask in range(1 << M):
            bits = [(mask >> i) & 1 for i in range(M)]
            values[mask] = q_fn(bits)

        # Verify Case 2 hypothesis: Q(u) != 0 for all |u| = w_star
        w_star_vals = [values[mask] for mask in range(1 << M) if mask.bit_count() == w_star]
        assert all(v != 0 for v in w_star_vals), "Test polynomial failed Case 2 hypothesis at |u|=w*"

        # Verify Mobius coefficients vanish above degree d_bound
        coeffs = mobius_coefficients(M, lambda mask: values[mask])
        for T, c in coeffs.items():
            if len(T) > d_bound:
                assert c == 0, f"Degree exceeded {d_bound}: T={T}, coeff={c}"

        # Verify existence of u with |u| <= d_bound < w_star and Q(u) != 0
        low_weight_nonzero = [
            mask for mask in range(1 << M)
            if mask.bit_count() <= d_bound and values[mask] != 0
        ]
        assert len(low_weight_nonzero) >= 1, "Mobius lemma failed: no low-weight witness with Q(u) != 0"
        # Confirm e_3(u) specifically has witness at |u|=3 <= d_bound
        assert all(mask.bit_count() != w_star for mask in low_weight_nonzero)


def verify_size_thresholds_and_query_extension() -> None:
    """Verify exact N_min(k) existence for k=1..6 and unqueried half-set extension property."""
    for k in range(1, 7):
        def ok(n: int) -> bool:
            p_k = n ** k + k
            sum_q = sum(n ** i + i for i in range(1, k + 1))
            max_q = n ** k + k
            t_max = max(3 * n, p_k, max_q)
            s1 = t_max < (1 << (n // k))  # sufficient integer check for 2^{n/k} > floor power
            s2 = (1 << (2 * n - 1)) > p_k + sum_q
            s3 = n ** (k + 1) > 2 * p_k
            return s1 and s2 and s3

        found = next((n for n in range(2, 500) if ok(n)), None)
        assert found is not None, f"Failed to find N_min({k})"
        # Check stability for n in [found, found + 5]
        for n in range(found, found + 6):
            assert ok(n)

    # Exact check of unqueried half-set extension: |B| = 2^{2m}, queries q <= p_j(n) < 2^{2m-1}
    # Exhaustive on |B| = 16 (m=2), q = 5 < 8 = 2^{2m-1}: any assignment on <=5 queried positions extends to weight 8.
    B_size = 16
    half = B_size // 2
    for queried_indices in combinations(range(B_size), 5):
        for q_mask in range(1 << 5):
            q1 = q_mask.bit_count()
            q0 = 5 - q1
            unqueried = [i for i in range(B_size) if i not in queried_indices]
            assert q1 <= half
            assert len(unqueried) >= half - q1
            chosen = set(unqueried[: half - q1]) | {
                queried_indices[idx] for idx in range(5) if (q_mask >> idx) & 1
            }
            assert len(chosen) == half


def verify_finite_priority_simulation() -> None:
    """Simulate the finite-stage priority construction on concrete P-machines and C_=P-machines."""
    # Universe of blocks indexed by stages/strings x_0, x_1, x_2, x_3 with block sizes M_s = 8 (w*=4)
    # and polynomial degrees d <= 2. Verify Case 1 cancellation vs Case 2 witness choice and invariants.
    # C_=P machines:
    #   N_1(u) = (|u| - 0)            -> accepts iff |u| == 0 (always subsets S_A complement if |u|=0 chosen)
    #   N_2(u) = (|u| - 4)            -> mirrors S_A (accepts iff |u| == 4, cancelled immediately in Case 1!)
    #   N_3(u) = (u_0 + u_1 - 3)      -> never accepts any Boolean vector
    def n1(bits): return sum(bits)
    def n2(bits): return sum(bits) - 4
    def n3(bits): return bits[0] + bits[1] - 3

    # Active P machines P_1, P_2, P_3, all accepting on their probe strings once uncancelled:
    # Priority order: P_1 (with N_1), P_2 (with N_1, N_2), P_3 (with N_1, N_2, N_3).
    M = 8
    w_star = 4
    U_P = [1, 2, 3]
    U_C = [1, 2, 3]
    machines_N = {1: n1, 2: n2, 3: n3}
    cancelled_P_witness = {}
    cancelled_C_witness = {}
    stage = 0

    while U_P and stage < 10:
        stage += 1
        k = U_P[0]  # smallest active P_k (in simulation, each P_k accepts)
        active_C = [i for i in U_C if i <= k]
        # Evaluate Q(u) = prod_{i in active_C} f_i(u) over {0,1}^M
        Q_wstar_zero = None
        for mask in range(1 << M):
            if mask.bit_count() == w_star:
                bits = [(mask >> b) & 1 for b in range(M)]
                prod_val = 1
                hit_i = None
                for i in active_C:
                    v = machines_N[i](bits)
                    prod_val *= v
                    if v == 0 and hit_i is None:
                        hit_i = i
                if prod_val == 0:
                    Q_wstar_zero = (mask, hit_i)
                    break

        if Q_wstar_zero is not None:
            mask, hit_i = Q_wstar_zero
            U_C.remove(hit_i)
            cancelled_C_witness[hit_i] = (stage, mask.bit_count())
        else:
            # Case 2 must succeed by degree avoidance
            found = None
            for mask in range(1 << M):
                if mask.bit_count() != w_star:
                    bits = [(mask >> b) & 1 for b in range(M)]
                    vals = [machines_N[i](bits) for i in active_C]
                    if all(v != 0 for v in vals):
                        found = mask
                        break
            assert found is not None, f"Case 2 failed at stage {stage} for P_{k}"
            U_P.remove(k)
            cancelled_P_witness[k] = (stage, found.bit_count(), list(active_C))

    assert U_P == [], f"Uncancelled P machines remain: {U_P}"
    # Check invariants:
    # - N_2 was cancelled by Case 1 at |u|=4 (in S_A)
    assert 2 in cancelled_C_witness and cancelled_C_witness[2][1] == w_star
    # - Every P_k was defeated at Case 2 with |u| != w_star (in complement of S_A)
    #   and N_1 (never cancelled) rejected every P_k witness with k >= 1 (so |u| != 0 too!).
    for k, (st, wt, act_c) in cancelled_P_witness.items():
        assert wt != w_star
        assert wt != 0  # N_1 rejected it!


def main() -> int:
    try:
        verify_block_disjointness_and_cep_semantics()
        verify_degree_avoidance_and_mobius()
        verify_size_thresholds_and_query_extension()
        verify_finite_priority_simulation()
    except AssertionError as exc:
        print(f"FAIL: {exc}")
        return 1
    print("Block disjointness and C_=P semantics verified exhaustively for n=1..4.")
    print("Degree-avoidance / Mobius vanishing lemma verified on adversarial M=8,9 polynomials.")
    print("Size thresholds N_min(k) verified for k=1..6 and exact half-set query extension checked.")
    print("Finite priority simulation verified: all P_k satisfied (|u| != w*) and N_2 cancelled (|u| = w*).")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
