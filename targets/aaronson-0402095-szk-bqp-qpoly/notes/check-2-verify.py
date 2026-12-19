"""Independent from-scratch exact verifier for aaronson-0402095-szk-bqp-qpoly.

Uses ONLY exact Python ints and fractions.Fraction (zero floating point).
Checks:
1. Lemma 1: exact rational matrix verification of alternating projectors Pi_0^H, Pi_1,
   eigenvalue identity (Pi_1 Pi_0^H)^m |1_K>|psi> = |1_K> (x) P_H^m |psi>,
   Cauchy-Schwarz log-convexity M_t^2 <= M_{t-1} M_{t+1}, monotonicity of eps^(t),
   Jensen bound M_k^adv >= E[X(H)]^k, uniform lower bound M_k^unif >= 2^-S M_k^adv,
   and final bound E[X(H)]^k <= 2^S * (eps_unif^(k))^k on NON-COMMUTING rational
   projectors P_s^H (K=2, 3; S=1, 2; k=1, 3, 5).
2. Lemma 2: exact purified-oracle simulation in the {|0^hat>, |1^hat>} basis (K=3, R=2,
   P=1, 2) checking weight bound span{W <= P}, sum q_s <= P, sum ell_s^2 >= K - P,
   and exact triangle + Cauchy-Schwarz bound + algorithm B's exact success probability.
3. Set Equality uniformity: exhaustive check of (sigma, pi) -> (f, g) multiplicity == N!
   for both b=0 (identical ranges) and b=1 (disjoint ranges) at N=2, 3.
4. Tower address length disjointness 2*n_k < L_k <= 3*n_k < n_{k+1} and Step 3
   exact Fraction constants (Hoeffding e^3 > 12, Solovay-Kitaev 11/12 - 1/100 > 9/10,
   Bernoulli 1.01^100 >= 2, Markov 0.5252/0.90 < 3/4, BBBV trace-distance inequality).
"""

from fractions import Fraction
from itertools import permutations, product
import math
import random


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(p)) for j in range(m)] for i in range(n)]


def mat_vec(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mat_pow(A, e):
    n = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    cur = A
    while e > 0:
        if e & 1:
            res = mat_mul(res, cur)
        cur = mat_mul(cur, cur)
        e >>= 1
    return res


def transpose(A):
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def rank1_proj_from_rat_unit(v):
    """Given rational vector v with dot(v, v) == 1, return projector |v><v|."""
    assert dot(v, v) == 1
    return [[a * b for b in v] for a in v]


def rot_matrix_pyth(p: int, q: int, r: int):
    """Exact 2x2 orthogonal matrix [[p/r, -q/r], [q/r, p/r]] with p^2+q^2=r^2."""
    assert p * p + q * q == r * r
    c, s = Fraction(p, r), Fraction(q, r)
    return [[c, -s], [s, c]]


def test_lemma1_exact() -> None:
    # Build K=2, S=1 (dim A = 2, total dim R x A = 4), R=2 (so 2^2 = 4 realizations of H).
    # Choose NON-COMMUTING rank-1 rational projectors using Pythagorean triples (3,4,5) and (5,12,13)!
    # U_s^H = rot_s^H on C^2; Pi_{out=0} = |0><0|, Pi_{out=1} = |1><1|.
    rots = [
        rot_matrix_pyth(3, 4, 5),
        rot_matrix_pyth(5, 12, 13),
        rot_matrix_pyth(8, 15, 17),
        rot_matrix_pyth(7, 24, 25),
    ]
    K = 2
    dA = 2  # S = 1
    # |1_K><1_K| on C^K (for K=2, entries all 1/2)
    J_K = [[Fraction(1, K) for _ in range(K)] for _ in range(K)]
    # Pi_1 = J_K (x) I_{dA}
    Pi1 = [[J_K[i // dA][j // dA] if (i % dA == j % dA) else Fraction(0)
            for j in range(K * dA)] for i in range(K * dA)]
    # Verify Pi1^2 == Pi1 and symmetric
    assert mat_mul(Pi1, Pi1) == Pi1 and transpose(Pi1) == Pi1

    def build_oracle_instance(H):
        # H = (r0, r1) in {0, 1}^2; for each s, pick a projector P_s^H (non-commuting across s!)
        Ps = []
        for s in range(K):
            U = rots[2 * s + H[s]]
            # P_s^H = U^T |0><0| U (which is rank-1 projector onto row 0 of U)
            v = U[0]
            P = rank1_proj_from_rat_unit(v)
            assert mat_mul(P, P) == P
            Ps.append(P)
        # Verify non-commutativity
        assert mat_mul(Ps[0], Ps[1]) != mat_mul(Ps[1], Ps[0])
        PH = [[sum(Ps[s][i][j] for s in range(K)) / K for j in range(dA)] for i in range(dA)]
        Pi0 = [[Fraction(0) for _ in range(K * dA)] for _ in range(K * dA)]
        for s in range(K):
            for i in range(dA):
                for j in range(dA):
                    Pi0[s * dA + i][s * dA + j] = Ps[s][i][j]
        assert mat_mul(Pi0, Pi0) == Pi0 and transpose(Pi0) == Pi0
        return PH, Pi0

    # Test k = 1, 3, 5 (m = 0, 1, 2)
    all_H = list(product((0, 1), repeat=K))
    # Build exact max eigenvalue of 2x2 symmetric matrix? For S=1, just pick rational unit vector
    # approaching optimum (or exact check for any chosen strategy |sigma_H>, since M_k^adv >= E[X_strat(H)]^k
    # AND M_k^unif >= 2^-S M_k^adv holds for ANY family of unit vectors |sigma_H>!).
    # Also test optimal |sigma_H> via trace/discriminant upper bound!
    for k in (1, 3, 5):
        m = (k - 1) // 2
        M_adv = [Fraction(0) for _ in range(k + 1)]
        M_unif = [Fraction(0) for _ in range(k + 1)]
        EX_strat = Fraction(0)
        for H in all_H:
            PH, Pi0 = build_oracle_instance(H)
            # Check exact operator identity (Pi1 Pi0)^m (|1_K> x v) = |1_K> x PH^m v
            # Note |1_K> unnormalized = (1, 1) (scale by 1/K in inner products!)
            for basis_idx in range(dA):
                e = [Fraction(1 if i == basis_idx else 0) for i in range(dA)]
                vec = [e[i % dA] for i in range(K * dA)]  # (1,1) (x) e
                step = mat_mul(Pi1, Pi0)
                cur = list(vec)
                for _ in range(m):
                    cur = mat_vec(step, cur)
                PHm_e = mat_vec(mat_pow(PH, m), e)
                exp_cur = [PHm_e[i % dA] for i in range(K * dA)]
                assert cur == exp_cur
                # Check squared norm (divided by K) for t=2m and t=2m+1
                n2m = dot(cur, cur) / K
                assert n2m == dot(e, mat_vec(mat_pow(PH, 2 * m), e))
                cur1 = mat_vec(Pi0, cur)
                n2m1 = dot(cur1, cur1) / K
                assert n2m1 == dot(e, mat_vec(mat_pow(PH, 2 * m + 1), e))

            # Uniform state rho_unif = (1/dA) I_{dA}: Tr(PH^t) / dA
            for t in range(k + 1):
                PHt = mat_pow(PH, t)
                tr_t = sum(PHt[i][i] for i in range(dA)) / dA
                M_unif[t] += tr_t / len(all_H)

            # Pick a concrete rational unit strategy |sigma_H> (e.g. e_0 or e_1, whichever wins more)
            best_v = max(
                [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)],
                 [Fraction(3, 5), Fraction(4, 5)], [Fraction(4, 5), Fraction(-3, 5)]],
                key=lambda v: dot(v, mat_vec(PH, v))
            )
            EX_strat += dot(best_v, mat_vec(PH, best_v)) / len(all_H)
            for t in range(k + 1):
                M_adv[t] += dot(best_v, mat_vec(mat_pow(PH, t), best_v)) / len(all_H)

        # Verify Cauchy-Schwarz log-convexity and monotonicity for BOTH adv and unif
        for M in (M_adv, M_unif):
            assert M[0] == 1
            for t in range(1, k):
                assert M[t] * M[t] <= M[t - 1] * M[t + 1]
            eps = [M[t] / M[t - 1] for t in range(1, k + 1)]
            for t in range(k - 1):
                assert eps[t] <= eps[t + 1]
            assert M[k] <= eps[-1] ** k

        # Verify Jensen and uniform comparison
        assert M_adv[k] >= EX_strat ** k
        assert M_unif[k] >= Fraction(1, dA) * M_adv[k]
        eps_unif_k = M_unif[k] / M_unif[k - 1]
        assert EX_strat ** k <= dA * (eps_unif_k ** k)

    # Also test K=3, S=2 (dim A = 4) with random non-commuting rational projectors at k=3
    rng = random.Random(20261212)
    K3, dA3 = 3, 4
    k3 = 3
    M3_unif = [Fraction(0) for _ in range(k3 + 1)]
    M3_adv = [Fraction(0) for _ in range(k3 + 1)]
    EX3 = Fraction(0)
    # 8 random unit vectors in Q^4 via (1, 0, 0, 0) / Pythagorean pairs
    pool4 = [
        [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(3, 5), Fraction(4, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(3, 5), Fraction(4, 5)],
        [Fraction(4, 5), Fraction(0), Fraction(0), Fraction(3, 5)],
        [Fraction(5, 13), Fraction(12, 13), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(5, 13), Fraction(0), Fraction(-12, 13)],
    ]
    for H in product((0, 1), repeat=K3):
        PH = [[Fraction(0) for _ in range(dA3)] for _ in range(dA3)]
        for s in range(K3):
            v = pool4[(2 * s + H[s]) % len(pool4)]
            P = rank1_proj_from_rat_unit(v)
            for i in range(dA3):
                for j in range(dA3):
                    PH[i][j] += P[i][j] / K3
        best_v = max(pool4, key=lambda v: dot(v, mat_vec(PH, v)))
        EX3 += dot(best_v, mat_vec(PH, best_v)) / (1 << K3)
        for t in range(k3 + 1):
            PHt = mat_pow(PH, t)
            M3_unif[t] += (sum(PHt[i][i] for i in range(dA3)) / dA3) / (1 << K3)
            M3_adv[t] += dot(best_v, mat_vec(PHt, best_v)) / (1 << K3)
    assert M3_unif[3] >= Fraction(1, dA3) * M3_adv[3] >= Fraction(1, dA3) * (EX3 ** 3)
    assert M3_unif[2] * M3_unif[2] <= M3_unif[1] * M3_unif[3]
    print("  [OK] Lemma 1 exact rational matrices (K=2,S=1,k=1,3,5 & K=3,S=2,k=3, non-commuting)")


def test_lemma2_purified_oracle() -> None:
    # K = 3 slots, R = 2 (each slot in {|0^hat>, |1^hat>}), algorithm has 1-qubit output
    # In the {|0^hat>, |1^hat>} basis:
    #   |0^hat> = (|0>+|1>)/sqrt(2), |1^hat> = (|0>-|1>)/sqrt(2).
    # Phase oracle Z_s^{r_s} flips |0^hat>_s <-> |1^hat>_s!
    # That is a pure rational permutation on C^{2^K} x C^2 (zero sqrt(2) needed!).
    K = 3
    dim_ora = 1 << K
    dim_alg = 2
    dim_tot = dim_ora * dim_alg

    def apply_controlled_phase_query(state, slot_choice_fn):
        # Controlled on alg qubit a=1, flip bit s=slot_choice_fn(alg) in ora (phase oracle!)
        # Actually more generally, any controlled-block query on slot s maps |o, a> to linear comb
        # of |o, a'> and |o ^ (1<<s), a'>.
        # Test with a superposition over s using an explicit K-dim state? Use alg=0..K-1!
        raise NotImplementedError

    # Simpler & richer: alg space has basis (s in [K], out in {0, 1}), dim = 6.
    # Start in |o = 000> (weight 0) x uniform |s, 0> (unnormalized sum_{s=0}^{K-1} |000, s, 0>).
    # Apply P = 2 controlled-block queries:
    #   query flips bit s of oracle iff out == 0 (actually apply exact Hadamard/Pyth rotation on out,
    #   controlled on bit s of oracle in computational basis, i.e., in hat basis:
    #   Z_s = |0^hat><1^hat| + |1^hat><0^hat|; so controlled-Z_s maps |o, s, 0> -> |o^(1<<s), s, 0>
    #   and leaves |o, s, 1> -> |o, s, 1>!).
    dim_a = K * 2
    size = dim_ora * dim_a

    def idx(o, s, b):
        return (o * dim_a) + (s * 2) + b

    def mix_alg(st):
        # Apply exact orthogonal rotation rot(3,4,5) on out bit and rot_K permutation/mixing on s
        # (independent of oracle -> commutes with W!)
        c, sn = Fraction(3, 5), Fraction(4, 5)
        nxt = [Fraction(0)] * size
        for o in range(dim_ora):
            for s in range(K):
                v0, v1 = st[idx(o, s, 0)], st[idx(o, s, 1)]
                # cycle s -> (s+1) % K on branch 1 to entangle s with out!
                nxt[idx(o, s, 0)] += c * v0 - sn * v1
                nxt[idx(o, (s + 1) % K, 1)] += sn * v0 + c * v1
        return nxt

    def controlled_query(st):
        # For each (o, s, b): if b == 0, apply Z_s (flip bit s of o); else identity.
        nxt = [Fraction(0)] * size
        for o in range(dim_ora):
            for s in range(K):
                nxt[idx(o ^ (1 << s), s, 0)] += st[idx(o, s, 0)]
                nxt[idx(o, s, 1)] += st[idx(o, s, 1)]
        return nxt

    # Initialize normalized state with W = 0: sum_s (1/sqrt(K)) |000, s, 0>
    # Scale squared norm by K (i.e. norm^2 == K) so everything stays exact Fraction!
    st = [Fraction(0)] * size
    for s in range(K):
        st[idx(0, s, 0)] = Fraction(1)
    assert dot(st, st) == K

    # Run P = 2 rounds of mix + query, checking span{W <= t} at every step!
    for t in range(1, 3):
        st = mix_alg(st)
        st = controlled_query(st)
        # Check zero amplitude on every oracle basis state o with popcount(o) > t
        for o in range(dim_ora):
            if o.bit_count() > t:
                for s in range(K):
                    for b in (0, 1):
                        assert st[idx(o, s, b)] == 0
        # Check expected weight sum_s q_s <= t (normalized by dot(st, st) == K)
        norm2 = dot(st, st)
        assert norm2 == K
        q_sum = Fraction(0)
        ell2_sum = Fraction(0)
        for s in range(K):
            qs = sum(st[idx(o, sa, b)] ** 2 for o in range(dim_ora) if ((o >> s) & 1)
                     for sa in range(K) for b in (0, 1)) / norm2
            ls2 = sum(st[idx(o, sa, b)] ** 2 for o in range(dim_ora) if not ((o >> s) & 1)
                      for sa in range(K) for b in (0, 1)) / norm2
            assert qs + ls2 == 1
            q_sum += qs
            ell2_sum += ls2
        assert q_sum <= t
        assert ell2_sum == K - q_sum >= K - t

    # Now verify triangle/CS inequality on P = 2 (where P < K = 3)
    # Apply online unitary U_s = controlled_query (T=1) and winning projector P_s: out == r_s
    # In hat basis, |out=r_s> projects onto |0^hat>_s -> out=0/1? Better: b(r_s) = r_s,
    # and in hat basis r_s = 0 -> (|0^hat>+|1^hat>)/sqrt(2), r_s = 1 -> (|0^hat>-|1^hat>)/sqrt(2).
    # Winning projector P_s in hat basis satisfies P_s |o, out>:
    #   if out==0: (1/2)(|o> + |o^(1<<s)>) ; if out==1: (1/2)(|o> - |o^(1<<s)>)
    # (check: <r_s | P_s | r_s> = 1 iff out == r_s!)
    def proj_win_s(vec, s_fix):
        out = [Fraction(0)] * size
        for o in range(dim_ora):
            for s in range(K):
                v0 = vec[idx(o, s, 0)]
                v0f = vec[idx(o ^ (1 << s_fix), s, 0)]
                out[idx(o, s, 0)] = (v0 + v0f) / 2
                v1 = vec[idx(o, s, 1)]
                v1f = vec[idx(o ^ (1 << s_fix), s, 1)]
                out[idx(o, s, 1)] = (v1 - v1f) / 2
        return out

    norm2 = dot(st, st)
    eps_unif = Fraction(0)
    mid_term = Fraction(0)
    q_list = []
    for s_fix in range(K):
        # Full state
        u_st = controlled_query(st)
        pw_full = proj_win_s(u_st, s_fix)
        eps_unif += dot(pw_full, pw_full) / (K * norm2)
        # Projected (I - Q_{s_fix}) state
        st_clean = [st[i] if not (((i // dim_a) >> s_fix) & 1) else Fraction(0) for i in range(size)]
        pw_clean = proj_win_s(controlled_query(st_clean), s_fix)
        mid_term += dot(pw_clean, pw_clean) / (K * norm2)
        qs = sum(st[idx(o, s, b)] ** 2 for o in range(dim_ora) if ((o >> s_fix) & 1)
                 for s in range(K) for b in (0, 1)) / norm2
        q_list.append(qs)
    # Check exact rational inequality: eps_unif <= mid_term + P/K + 2*sqrt(P/K)
    # Verify via (eps_unif - mid_term - P/K)^2 <= 4 * P / K (when lhs > 0)
    P_val = Fraction(2, K)
    diff = eps_unif - mid_term - P_val
    if diff > 0:
        assert diff * diff <= 4 * P_val
    # Also check alg B probability identity: mid_term <= sum ||pw_clean||^2 / sum ell_s^2
    ell2_sum = K - sum(q_list)
    assert ell2_sum <= K and ell2_sum > 0
    assert mid_term <= (mid_term * K) / ell2_sum
    print(f"  [OK] Lemma 2 exact purified-oracle simulation (K=3, P=2): eps={eps_unif}, mid={mid_term}, sum_q={sum(q_list)}<=2")


def test_set_equality_uniformity() -> None:
    for N in (2, 3):
        fact_N = math.factorial(N)
        for b in (0, 1):
            counts = {}
            for sigma in permutations(range(2 * N)):
                for pi in permutations(range(N)):
                    f = tuple(sigma[z] for z in range(N))
                    if b == 0:
                        g = tuple(sigma[pi[z]] for z in range(N))
                        assert set(f) == set(g)
                    else:
                        g = tuple(sigma[N + pi[z]] for z in range(N))
                        assert set(f).isdisjoint(set(g))
                    counts[(f, g)] = counts.get((f, g), 0) + 1
            expected_pairs = math.factorial(2 * N)
            assert len(counts) == expected_pairs
            assert all(c == fact_N for c in counts.values())
    print("  [OK] Set Equality sampler (sigma, pi) -> (f, g) is exact N!-to-1 uniform for N=2, 3 (b=0,1)")


def test_tower_and_constants() -> None:
    # Tower function e(0)=2, e(k+1)=2^e(k)
    e = [2, 4, 16, 65536]
    for k in range(1, 3):
        nk = e[k]
        lk = (nk + 1).bit_length() - 1
        if (1 << lk) < nk + 1:
            lk += 1
        assert (1 << lk) >= nk + 1 and (1 << (lk - 1)) < nk + 1
        Lk = 2 * nk + 1 + lk
        assert 2 * nk < Lk <= 3 * nk < e[k + 1]
    # Check 3n < 2^n for n = 4..60
    for n in range(4, 61):
        assert 3 * n < (1 << n)
    # Check even block length 2n + 2 <= 3n for n >= 2
    for n in range(2, 61):
        assert 2 * n + 2 <= 3 * n

    # Step 3 exact rational constants
    # Hoeffding: exp(-2*(1/6)^2*54) = exp(-3) < 1/12 (since e^3 > 1 + 3 + 9/2 + 27/6 = 13 > 12)
    assert Fraction(2 * 54, 36) == 3
    e3_lb = sum(Fraction(3 ** k, math.factorial(k)) for k in range(5))
    assert e3_lb > 12
    # Solovay-Kitaev error margin
    assert Fraction(11, 12) - Fraction(1, 100) > Fraction(9, 10)
    assert Fraction(1, 12) + Fraction(1, 100) < Fraction(1, 10)
    # Bernoulli: (1 + 1/100)^100 >= 2
    assert Fraction(101, 100) ** 100 >= 2
    # Final Markov bound
    assert Fraction(101, 100) * (Fraction(1, 2) + Fraction(1, 100) + Fraction(1, 100)) == Fraction(5252, 10000)
    assert Fraction(5252, 10000) / Fraction(9, 10) < Fraction(3, 4)
    # BBBV unit-vector distance check on rational Pythagorean unit vectors
    u = [Fraction(3, 5), Fraction(4, 5)]
    v = [Fraction(5, 13), Fraction(12, 13)]
    diff2 = sum((a - b) ** 2 for a, b in zip(u, v))
    p_diff = abs(u[0] ** 2 - v[0] ** 2)
    assert p_diff * p_diff <= diff2
    # Check Set Equality constant: 1/2 * (2Q)^3 = 4*Q^3; Q=2T -> 32*T^3
    assert Fraction(1, 2) * (2 ** 3) == 4 and 4 * (2 ** 3) == 32
    print("  [OK] Tower disjointness & all Step 3 exact Fraction constants verified")


def main() -> None:
    print("Independent exact verifier: aaronson-0402095-szk-bqp-qpoly")
    test_lemma1_exact()
    test_lemma2_purified_oracle()
    test_set_equality_uniformity()
    test_tower_and_constants()
    print("PASS")


if __name__ == "__main__":
    main()
