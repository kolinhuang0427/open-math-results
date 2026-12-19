#!/usr/bin/env python3
"""
Exact zero-float verification of the core algebraic identities, quantum linear algebra,
combinatorial counts, and rational inequalities in
targets/aaronson-0402095-szk-bqp-qpoly/PROOF.md.
Uses only exact Python int, Fraction, and sympy rationals/algebraics.
"""
from fractions import Fraction
from itertools import permutations, product
import sympy as sp


def verify_lemma1_alternating_measurements():
    print("=== 1. Lemma 1: Exact alternating-measurement identity (sympy Matrix) ===")
    # Test on K=2 salts, dim(A)=2, arbitrary rational projectors P_0, P_1 with P_H = (P_0+P_1)/2
    # Choose two non-commuting rank-1 projectors in Q^2:
    P0 = sp.Matrix([[1, 0], [0, 0]])
    # P1 onto (3, 4)/5:
    v1 = sp.Matrix([sp.Rational(3, 5), sp.Rational(4, 5)])
    P1 = v1 * v1.T
    assert P0 * P0 == P0 and P1 * P1 == P1
    PH = (P0 + P1) / 2
    # Build Pi_0 and Pi_1 on R \otimes A (dim 2 * 2 = 4)
    Pi0 = sp.diag(P0, P1)
    ket1 = sp.Matrix([1, 1]) / sp.sqrt(2)
    Pi1 = sp.kronecker_product(ket1 * ket1.T, sp.eye(2))
    assert Pi0 * Pi0 == Pi0 and Pi1 * Pi1 == Pi1

    # Eigendecomposition of PH (exact!)
    eig_vecs = PH.eigenvects()
    # Test initial state |psi> = (1, 2)/sqrt(5)
    psi = sp.Matrix([1, 2]) / sp.sqrt(5)
    state0 = sp.kronecker_product(ket1, psi)
    # Check exact probability M_t = ||Pi_... Pi_1 Pi_0 |state0>||^2 == <psi | PH^t | psi> for t=1..7
    Ms = [sp.Integer(1)]
    cur = state0
    for t in range(1, 8):
        cur = (Pi0 * cur) if (t % 2 == 1) else (Pi1 * cur)
        prob = sp.simplify((cur.T * cur)[0])
        exact = sp.simplify((psi.T * (PH ** t) * psi)[0])
        assert prob == exact, f"t={t}: {prob} != {exact}"
        Ms.append(exact)
    # Verify Cauchy-Schwarz monotonicity eps^(t) <= eps^(t+1)
    for t in range(1, 7):
        assert sp.simplify(Ms[t] * Ms[t] - Ms[t - 1] * Ms[t + 1]) <= 0
    # Verify final-round conditional probability after k-1 = 4 (even) rounds matches M_5 / M_4
    k = 5
    state_even = (Pi1 * Pi0) ** 2 * state0
    # Register R must be in exact product state |ket1>
    tau = sp.kronecker_product(ket1.T, sp.eye(2)) * state_even
    norm_sq = sp.simplify((tau.T * tau)[0])
    assert norm_sq == Ms[4]
    cond_win = sp.simplify((tau.T * PH * tau)[0] / norm_sq)
    assert cond_win == sp.simplify(Ms[5] / Ms[4])
    print("  Verified exact M_t = <psi|P_H^t|psi> for t=1..7, monotonicity, and cond_win = M_5/M_4!")

    # Verify Bernoulli inequality 2^{S/k} <= 1 + 1/100 for k > 100*S
    assert Fraction(101, 100) ** 100 > 2
    print(f"  Verified (101/100)^100 > 2 (exact numerator > 2*denom)")


def verify_lemma2_weight_operator():
    print("\n=== 2. Lemma 2: Exact Hamming-weight operator W bound ===")
    # Test K=3 salts, R=2 (Z_2), basis |hat0> = (|0>+|1>)/sqrt(2), |hat1> = (|0>-|1>)/sqrt(2)
    ket0h = sp.Matrix([1, 1]) / sp.sqrt(2)
    Q1d = sp.eye(2) - ket0h * ket0h.T
    I2 = sp.eye(2)
    Q = [
        sp.kronecker_product(Q1d, I2, I2),
        sp.kronecker_product(I2, Q1d, I2),
        sp.kronecker_product(I2, I2, Q1d),
    ]
    W = Q[0] + Q[1] + Q[2]
    # Initial oracle state |hat0>^{otimes 3} has W = 0
    ora0 = sp.kronecker_product(ket0h, ket0h, ket0h)
    assert sp.simplify((ora0.T * W * ora0)[0]) == 0

    # Controlled phase oracle O = sum_s |s><s| x Z_s (on addr in C^3, ora in C^8)
    Z = sp.Matrix([[1, 0], [0, -1]])
    O_blocks = [
        sp.kronecker_product(Z, I2, I2),
        sp.kronecker_product(I2, Z, I2),
        sp.kronecker_product(I2, I2, Z),
    ]
    # Start in superposition over addr: (a0|0> + a1|1> + a2|2>) x |ora0>, apply O, then mix addr, apply O
    a = [sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3)]
    assert sum(x * x for x in a) == 1
    st = [a[s] * (O_blocks[s] * ora0) for s in range(3)]
    # Check each branch has <st[s]|W|st[s]> <= 1 * ||st[s]||^2 (after P=1 query!)
    total_w = sum(sp.simplify((st[s].T * W * st[s])[0]) for s in range(3))
    assert total_w <= 1, f"P=1: total_w={total_w}"
    # Apply a 2nd query after mixing addr via an orthogonal matrix on C^3
    U_mix = sp.Matrix([[2, -1, 2], [2, 2, -1], [-1, 2, 2]]) / 3
    assert U_mix.T * U_mix == sp.eye(3)
    st_mix = [sum((U_mix[s, t] * st[t] for t in range(3)), sp.zeros(8, 1)) for s in range(3)]
    st2 = [O_blocks[s] * st_mix[s] for s in range(3)]
    total_w2 = sum(sp.simplify((st2[s].T * W * st2[s])[0]) for s in range(3))
    assert total_w2 <= 2, f"P=2: total_w2={total_w2}"
    # Also check support strictly inside span{W <= 2}: projector onto W=3 kills st2!
    P_W3 = sp.kronecker_product(Q1d, Q1d, Q1d)
    for s in range(3):
        norm3 = sp.simplify(((P_W3 * st2[s]).T * (P_W3 * st2[s]))[0])
        assert norm3 == 0
    print(f"  Verified W=0 -> P=1 (E[W]={total_w}) -> P=2 (E[W]={total_w2}, W=3 component == 0)!")


def verify_seteq_sampler_uniformity():
    print("\n=== 3. Exact Set Equality sampler uniformity check (N=2, 2N=4) ===")
    N = 2
    M = 4
    eq_counts = {}
    disj_counts = {}
    for sigma in permutations(range(M)):
        for pi in permutations(range(N)):
            f = tuple(sigma[z] for z in range(N))
            g0 = tuple(sigma[pi[z]] for z in range(N))
            g1 = tuple(sigma[N + pi[z]] for z in range(N))
            assert set(f) == set(g0) and len(set(f)) == N
            assert set(f).isdisjoint(set(g1)) and len(set(g1)) == N
            eq_counts[(f, g0)] = eq_counts.get((f, g0), 0) + 1
            disj_counts[(f, g1)] = disj_counts.get((f, g1), 0) + 1
    expected_pairs = sp.factorial(M)  # (2N)! = 24
    expected_mult = sp.factorial(N)   # N! = 2
    assert len(eq_counts) == expected_pairs and all(v == expected_mult for v in eq_counts.values())
    assert len(disj_counts) == expected_pairs and all(v == expected_mult for v in disj_counts.values())
    print(f"  N=2, M=4: exactly {expected_pairs} eq pairs & {expected_pairs} disj pairs, each mult {expected_mult}!")


def verify_constants_and_addresses():
    print("\n=== 4. Exact rational constants, Hoeffding/Markov, and tower address bounds ===")
    # Check amplification: R = 54, Hoeffding exp(-2*(1/6)^2 * 54) = exp(-3) < 1/12
    # Exact check: e^3 > 12 (since e > 5/2 => e^3 > 125/8 = 15.625 > 12)
    assert Fraction(5, 2) ** 3 > 12
    assert Fraction(11, 12) - Fraction(1, 100) > Fraction(90, 100)
    assert Fraction(1, 12) + Fraction(1, 100) < Fraction(10, 100)
    # Check Lemma 2 + Markov bound
    exp_x = Fraction(101, 100) * (Fraction(1, 2) + Fraction(1, 100) + Fraction(1, 100))
    assert exp_x == Fraction(5252, 10000)
    assert exp_x / Fraction(90, 100) < Fraction(3, 4)
    print(f"  Amplified YES > 0.90, NO < 0.10, E[X] <= {exp_x}, Markov <= {exp_x / Fraction(9, 10)} < 3/4!")

    # Check tower n_{k+1} > 3 * n_k for k = 1..3 (and induction: 2^n > 3n for all n >= 4)
    def e(k):
        v = 2
        for _ in range(k):
            v = 1 << v
        return v
    for k in range(1, 4):
        nk = e(k)
        ell_k = (nk + 1).bit_length() if (nk + 1) & nk else (nk + 1).bit_length() - 1
        Lk = 2 * nk + 1 + ell_k
        assert 2 * nk < Lk <= 3 * nk, f"k={k}: Lk={Lk}, nk={nk}"
        if k <= 2:
            assert e(k + 1) > 3 * nk
    # For n >= 4: 2^n > 3n check base n=4 (16 > 12) and step 2*3n = 6n > 3(n+1) <=> 3n > 3
    assert (1 << 4) > 3 * 4
    print("  Verified block address lengths in (2n_k, 3n_k] and strictly disjoint across k >= 1!")

    # Check uniqueness of n given L = 2n + 1 + ceil(log_2(n+1))
    Ls = set()
    for n in range(1, 200):
        ell = (n).bit_length()  # ceil(log_2(n+1)) == n.bit_length() for n >= 1!
        assert (1 << ell) >= n + 1 and (1 << (ell - 1)) < n + 1
        L = 2 * n + 1 + ell
        assert L not in Ls
        Ls.add(L)
    print("  Verified L_n = 2n + 1 + ceil(log_2(n+1)) strictly increasing for n=1..199!")


if __name__ == "__main__":
    verify_lemma1_alternating_measurements()
    verify_lemma2_weight_operator()
    verify_seteq_sampler_uniformity()
    verify_constants_and_addresses()
    print("\nALL CHECKS PASSED. PASS")
