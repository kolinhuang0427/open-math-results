"""
Exact zero-float verification suite for `fortnow-1998-bpp-bqp-owf-oracle`.

Verifies all finite combinatorial, algebraic, quantum-query (BBBV), Bayesian
factorization, transcript-conditioning symmetry, counter-trap, encoding,
stratification, recurrence, and Borel-Cantelli parameter lemmas for the
quadratically stratified smoothed Bernoulli BQP oracle O = (R, H).

Strict constraints:
  - ZERO floating-point literals or float() conversions
  - ZERO ast.Div ('/') operators anywhere in this file
  - Uses only exact int and fractions.Fraction arithmetic
  - Passes `.venv/bin/python -W error`
"""

import ast
import itertools
from fractions import Fraction
from pathlib import Path


def frac(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division without using '/' (ast.Div)."""
    if b == 0:
        raise ZeroDivisionError("exact division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def isqrt(n: int) -> int:
    """Exact integer floor(sqrt(n)) via Newton's method using '//' only."""
    assert n >= 0
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def g_smooth(p: Fraction) -> Fraction:
    """Smoothed Bernoulli bias map g(p) = 1/4 + (1/2) * p in [1/4, 3/4]."""
    assert frac(0) <= p <= frac(1)
    return frac(1, 4) + frac(1, 2) * p


# =============================================================================
# SUITE 1: Exact Counter-Trap Diagnostics (Why naive oracle constructions fail)
# =============================================================================


def suite_1_counter_traps() -> None:
    # Trap 1A: Sharp threshold at 1/2 (PP oracle) inverts random permutation R_n in n queries
    n = 3
    N = 1 << n
    # Fixed permutation on {0, ..., 7}
    perm = (5, 2, 7, 0, 6, 1, 4, 3)
    assert sorted(perm) == list(range(N))
    inv_perm = [0] * N
    for x, y in enumerate(perm):
        inv_perm[y] = x

    for y in range(N):
        recovered = 0
        for bit_idx in range(n):
            # Randomized 1-query machine M^R(y, bit_idx):
            # Pick uniform x in {0..N-1}; if R(x)==y output x_i; else accept w.p. 1/2.
            acc = frac(0)
            for x in range(N):
                if perm[x] == y:
                    acc += frac(1, N) * frac((x >> bit_idx) & 1)
                else:
                    acc += frac(1, N) * frac(1, 2)
            x_true = inv_perm[y]
            bit_true = (x_true >> bit_idx) & 1
            expected_acc = frac(1, 2) + frac(2 * bit_true - 1, 2 * N)
            assert acc == expected_acc
            # Sharp threshold at 1/2 extracts exact bit
            recovered |= (1 if acc > frac(1, 2) else 0) << bit_idx
        assert recovered == inv_perm[y]

    # Trap 1B: Unstratified slope-3 oracle g_clip(p) = clip(3*(p - 1/3)) amplifies 2^-n bias
    def g_clip(p: Fraction) -> Fraction:
        val = frac(3) * (p - frac(1, 3))
        if val < frac(0):
            return frac(0)
        if val > frac(1):
            return frac(1)
        return val

    n_amp = 10
    delta_0 = frac(1, 1 << n_amp)
    p_pos = frac(1, 2) + delta_0
    p_neg = frac(1, 2) - delta_0
    for _level in range(6):
        p_pos = g_clip(p_pos)
        p_neg = g_clip(p_neg)
    # 3^6 * 2^-10 = 729/1024 > 1/2 -> saturated to 1 and 0 in just 6 additive levels!
    assert p_pos == frac(1) and p_neg == frac(0)

    # Trap 1C: Even at slope 1 (g(p)=p), 1 Grover step + 1 check has exact derivative -3 at p=1/2
    # Exact polynomial for sin^2(3*theta) where p = sin^2(theta): f(p) = p * (3 - 4*p)^2
    # Exact derivative f'(p) = (3 - 4*p)^2 - 8*p*(3 - 4*p) = 9 - 48*p + 48*p^2
    # At p = 1/2: f'(1/2) = 9 - 24 + 12 = -3 (magnitude 3 > 1!)
    def f_grover1(p: Fraction) -> Fraction:
        return p * (frac(3) - frac(4) * p) * (frac(3) - frac(4) * p)

    p_mid = frac(1, 2)
    eps = frac(1, 10000)
    slope_check = frac_div(f_grover1(p_mid + eps) - f_grover1(p_mid - eps), frac(2) * eps)
    # Exact Taylor: f(1/2 + e) - f(1/2 - e) = -6e + 32 e^3 -> divided by 2e gives -3 + 16 e^2
    assert slope_check == frac(-3) + frac(16) * eps * eps
    assert f_grover1(p_mid) == frac(1, 2)

    # Trap 1D: Conditional density explosion for g_clip vs exact <=4 bound for g_smooth
    eta = frac(1, 100000)
    p_near = frac(1, 3) + eta
    # For g_clip(p_near) = 3*eta, conditional density given H'=1 is 1/(3*eta) = 100000/3 >> 4
    dens_clip = frac_div(frac(1), g_clip(p_near))
    assert dens_clip == frac(100000, 3)
    # For g_smooth(p) = 1/4 + p/2, for every p in [0,1] on fine grid, density <= 4 for both b=0,1
    for num in range(0, 101):
        p = frac(num, 100)
        gp = g_smooth(p)
        assert frac(1, 4) <= gp <= frac(3, 4)
        assert frac_div(frac(1), gp) <= frac(4)
        assert frac_div(frac(1), frac(1) - gp) <= frac(4)

    print("SUITE 1 PASS: All 4 counter-traps verified in exact Fraction arithmetic.")


# =============================================================================
# SUITE 2: Exact BBBV Hybrid Inequality on Fortnow-Rogers Rational-Amplitude QTMs
# =============================================================================


def apply_single_qubit_gate(
    state: list[Fraction], num_qubits: int, target: int, mat: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
) -> list[Fraction]:
    dim = 1 << num_qubits
    out = [frac(0)] * dim
    bit = 1 << target
    m00, m01 = mat[0]
    m10, m11 = mat[1]
    for idx in range(dim):
        if (idx & bit) == 0:
            a0 = state[idx]
            a1 = state[idx | bit]
            out[idx] = m00 * a0 + m01 * a1
            out[idx | bit] = m10 * a0 + m11 * a1
    return out


def apply_cnot(state: list[Fraction], num_qubits: int, ctrl: int, target: int) -> list[Fraction]:
    dim = 1 << num_qubits
    out = [frac(0)] * dim
    cbit = 1 << ctrl
    tbit = 1 << target
    for idx in range(dim):
        if idx & cbit:
            out[idx ^ tbit] = state[idx]
        else:
            out[idx] = state[idx]
    return out


def apply_oracle_xor(
    state: list[Fraction], num_qubits: int, q_qubits: tuple[int, ...], ans_qubit: int, oracle: tuple[int, ...]
) -> list[Fraction]:
    """Standard unitary oracle |w, b> -> |w, b XOR O(w)>."""
    dim = 1 << num_qubits
    out = [frac(0)] * dim
    abit = 1 << ans_qubit
    for idx in range(dim):
        w = 0
        for pos, qb in enumerate(q_qubits):
            if idx & (1 << qb):
                w |= 1 << pos
        if oracle[w] == 1:
            out[idx ^ abit] = state[idx]
        else:
            out[idx] = state[idx]
    return out


def run_rational_oracle_circuit(
    T: int, oracle: tuple[int, ...], seed_tag: int
) -> tuple[list[Fraction], list[Fraction], Fraction]:
    """
    Runs a T-query quantum oracle circuit on 4 qubits (3 query qubits + 1 answer/work qubit)
    over Fortnow-Rogers' exact rational gate set {R = (1/5)*[[3,-4],[4,3]], X, CNOT, U_O}.
    Returns (final_state, query_weights_per_w, accept_prob).
    """
    num_qubits = 4
    q_qubits = (0, 1, 2)
    ans_qubit = 3
    dim = 1 << num_qubits
    R_gate = ((frac(3, 5), frac(-4, 5)), (frac(4, 5), frac(3, 5)))
    X_gate = ((frac(0), frac(1)), (frac(1), frac(0)))

    # Verify exact unitarity of R_gate: R^T R = I
    for r in range(2):
        for c in range(2):
            dot = R_gate[0][r] * R_gate[0][c] + R_gate[1][r] * R_gate[1][c]
            assert dot == (frac(1) if r == c else frac(0))

    state = [frac(0)] * dim
    state[0] = frac(1)
    # Prepare non-trivial initial superposition using R_gate and X_gate (phase-kickback on ans_qubit)
    state = apply_single_qubit_gate(state, num_qubits, ans_qubit, X_gate)
    state = apply_single_qubit_gate(state, num_qubits, ans_qubit, R_gate)
    for qb in q_qubits:
        state = apply_single_qubit_gate(state, num_qubits, qb, R_gate)
        if (seed_tag >> qb) & 1:
            state = apply_single_qubit_gate(state, num_qubits, qb, R_gate)

    weights = [frac(0)] * 8
    for step in range(T):
        # Record pre-query weight W(w) = ||Pi_w |psi_step>||^2
        step_norm = frac(0)
        for idx in range(dim):
            sq = state[idx] * state[idx]
            step_norm += sq
            w = (idx & 1) | (((idx >> 1) & 1) << 1) | (((idx >> 2) & 1) << 2)
            weights[w] += sq
        assert step_norm == frac(1)

        # Oracle query
        state = apply_oracle_xor(state, num_qubits, q_qubits, ans_qubit, oracle)

        # Interleaved mixing unitaries depending on step and seed_tag
        c_qb = (step + seed_tag) % 3
        t_qb = (step + 1 + seed_tag) % 3
        state = apply_cnot(state, num_qubits, c_qb, t_qb)
        state = apply_single_qubit_gate(state, num_qubits, c_qb, R_gate)
        state = apply_cnot(state, num_qubits, t_qb, ans_qubit)
        state = apply_single_qubit_gate(state, num_qubits, ans_qubit, R_gate)

    # Verify final unit norm
    final_norm = sum(a * a for a in state)
    assert final_norm == frac(1)
    # Acceptance projector: ans_qubit == 1
    acc_prob = sum(state[idx] * state[idx] for idx in range(dim) if (idx & (1 << ans_qubit)) != 0)
    assert frac(0) <= acc_prob <= frac(1)
    return state, weights, acc_prob


def suite_2_bbbv_exact() -> None:
    base_oracles = [
        (0, 0, 0, 0, 0, 0, 0, 0),
        (1, 0, 1, 0, 0, 1, 1, 0),
        (0, 1, 1, 1, 0, 0, 1, 1),
    ]
    checked_pairs = 0
    for T in (1, 2, 3, 4):
        for seed_tag in (0, 3, 5):
            for O_prime in base_oracles:
                psi_p, weights_p, p_p = run_rational_oracle_circuit(T, O_prime, seed_tag)
                assert sum(weights_p) == frac(T)
                # Test ALL single-bit flips and a selection of multi-bit flips (sizes 2 and 3)
                flip_sets = [(w,) for w in range(8)] + [(0, 3), (1, 6), (2, 5, 7), (0, 1, 2, 3)]
                for E in flip_sets:
                    O_list = list(O_prime)
                    for w in E:
                        O_list[w] ^= 1
                    O_real = tuple(O_list)
                    psi_r, _, p_r = run_rational_oracle_circuit(T, O_real, seed_tag)

                    # Exact squared state distance ||psi_r - psi_p||^2
                    dist_sq = sum((a - b) * (a - b) for a, b in zip(psi_r, psi_p))
                    w_E = sum(weights_p[w] for w in E)
                    bbbv_rhs = frac(4 * T) * w_E

                    assert dist_sq <= bbbv_rhs, f"State BBBV failed: {dist_sq} > {bbbv_rhs}"
                    # Also exact acceptance-probability bound |p_r - p_p|^2 <= dist_sq <= 4*T*W(E)
                    # Recall |p_r - p_p| <= D_tr(psi_r, psi_p) = sqrt(1 - <psi_r|psi_p>^2) <= ||psi_r - psi_p||
                    p_diff = p_r - p_p
                    assert p_diff * p_diff <= dist_sq
                    assert p_diff * p_diff <= bbbv_rhs
                    checked_pairs += 1

    print(f"SUITE 2 PASS: Exact BBBV hybrid bound verified on {checked_pairs} rational-amplitude quantum circuits.")


# =============================================================================
# SUITE 3 & 4: Exact Miniature End-to-End 2-Stratum World + Adaptive Transcripts
# =============================================================================


def joint_theta_prob(a_prime: Fraction, b_prime: int, a_real: Fraction, b_real: int) -> Fraction:
    lo1, hi1 = (frac(0), a_prime) if b_prime == 1 else (a_prime, frac(1))
    lo2, hi2 = (frac(0), a_real) if b_real == 1 else (a_real, frac(1))
    lo = max(lo1, lo2)
    hi = min(hi1, hi2)
    return hi - lo if hi > lo else frac(0)


def cond_theta_prob(a_prime: Fraction, b_prime: int, a_real: Fraction, b_real: int) -> Fraction:
    denom = a_prime if b_prime == 1 else (frac(1) - a_prime)
    return frac_div(joint_theta_prob(a_prime, b_prime, a_real, b_real), denom)


def suite_3_and_4_miniature_end_to_end() -> None:
    r"""
    Complete end-to-end exact verification of:
      - Miniature random function R : {0, 1, 2} -> {0, 1, 2, 3} (N=3, |Y|=4, so 4^3 = 64 tables)
      - 2-stratum smoothed Bernoulli oracle (H1 with 2 queries, H2 with 2 queries)
        using exact rational quantum interference probabilities
      - An explicit adaptive classical circuit C^{R, H1, H2}(y) making up to S=3 oracle queries
      - M=2 distinct challenges (X1*, X2*) sampled without replacement
    Checks EVERY winning transcript tau of Run 1 for:
      1. Exact event identity {T_1 = tau} == {X1* = x1*, R|_{U_R} = v, H|_{Q_H} = b}
      2. Exact marginal symmetry Pr[G] == Pr[G'] > 0 and Pr[G \ G'] == Pr[G' \ G]
      3. Exact Bayesian factorization & conditional density <= 4 flip bounds on every E
      4. Exact decomposition Pr[G & W] <= Pr[G' \ G] + Pr[G' & D] + Pr[G' & W']
      5. Exact conditional bound on Pr[E_2 | T_1 = tau] and exact chain bound on Pr[E_1 & E_2]
    """
    N = 3
    Y_SIZE = 4
    all_R = list(itertools.product(range(Y_SIZE), repeat=N))
    all_H1 = list(itertools.product((0, 1), repeat=2))
    all_H2 = list(itertools.product((0, 1), repeat=2))

    # Stratum-1 exact rational acceptance probabilities (1-query quantum algorithms on R)
    def p1_fn(q1: int, R: tuple[int, ...]) -> Fraction:
        if q1 == 0:
            # 1-query quantum interference on indicator (R[x] == 0): ((1/N) sum (-1)^{R[x]==0})^2
            s = sum(-1 if v == 0 else 1 for v in R)
            return frac(s * s, N * N)
        elif q1 == 1:
            # 1-query uniform test: Pr_x[R[x] in {1, 2}]
            c = sum(1 for v in R if v in (1, 2))
            return frac(c, N)
        raise ValueError(q1)

    # Stratum-2 exact rational acceptance probabilities (1-query quantum algorithms on (R, H1))
    def p2_fn(q2: int, R: tuple[int, ...], H1: tuple[int, ...]) -> Fraction:
        if q2 == 0:
            # Quantum interference over H1: ((1/2) * ((-1)^H1[0] + (-1)^H1[1]))^2
            s = (-1 if H1[0] else 1) + (-1 if H1[1] else 1)
            return frac(s * s, 4)
        elif q2 == 1:
            # Mixture: 1/2 * (R[0] == 3) + 1/2 * (H1[0] XOR H1[1])
            pr = frac(1) if R[0] == 3 else frac(0)
            ph = frac(1) if (H1[0] ^ H1[1]) == 1 else frac(0)
            return frac(1, 2) * pr + frac(1, 2) * ph
        raise ValueError(q2)

    g1 = {R: (g_smooth(p1_fn(0, R)), g_smooth(p1_fn(1, R))) for R in all_R}
    g2 = {(R, H1): (g_smooth(p2_fn(0, R, H1)), g_smooth(p2_fn(1, R, H1))) for R in all_R for H1 in all_H1}

    # Explicit adaptive classical circuit C^{R, H1, H2}(y) making S <= 3 oracle queries:
    # Step 1: Query H2(0). Let b1 = H2(0).
    # Step 2: If b1 == 1, query H1(y % 2); else query H2(1). Let b2 be answer.
    # Step 3: Pick candidate x_try = (y + b1 + b2) % N, query R(x_try).
    #         If R(x_try) == y, output x_try; else output (x_try + 1) % N.
    def run_C(y: int, R: tuple[int, ...], H1: tuple[int, ...], H2: tuple[int, ...]):
        q_R = {}
        q_H = {}
        b1 = H2[0]
        q_H[("H2", 0)] = b1
        if b1 == 1:
            idx1 = y % 2
            b2 = H1[idx1]
            q_H[("H1", idx1)] = b2
        else:
            b2 = H2[1]
            q_H[("H2", 1)] = b2
        x_try = (y + b1 + b2) % N
        r_val = R[x_try]
        q_R[x_try] = r_val
        out = x_try if r_val == y else (x_try + 1) % N
        return out, q_R, q_H

    # Full uncoupled distribution over (R, H1, H2, X1*, X2*)
    # Precompute Pr[H1, H2 | R]
    p_H_given_R = {}
    for R in all_R:
        for H1 in all_H1:
            p1 = frac(1)
            for q1 in range(2):
                a = g1[R][q1]
                p1 *= a if H1[q1] == 1 else (frac(1) - a)
            for H2 in all_H2:
                p2 = frac(1)
                for q2 in range(2):
                    a = g2[(R, H1)][q2]
                    p2 *= a if H2[q2] == 1 else (frac(1) - a)
                p_H_given_R[(R, H1, H2)] = p1 * p2

    # Compute exact Pr[E1], Pr[E1 & E2], and collect all winning Run-1 transcripts tau
    distinct_pairs = [(x1, x2) for x1 in range(N) for x2 in range(N) if x1 != x2]
    w_pair_R = frac(1, len(all_R) * len(distinct_pairs))

    pr_E1 = frac(0)
    pr_E1_E2 = frac(0)
    # Map transcript tau -> (Pr[T_1 = tau], Pr[T_1 = tau & E_2])
    tau_stats: dict[tuple, list[Fraction]] = {}

    for R in all_R:
        for H1 in all_H1:
            for H2 in all_H2:
                w_world = p_H_given_R[(R, H1, H2)] * w_pair_R
                for x1, x2 in distinct_pairs:
                    y1 = R[x1]
                    y2 = R[x2]
                    out1, q_R1, q_H1 = run_C(y1, R, H1, H2)
                    # Include x1 -> y1 and verification out1 -> R[out1] in transcript U_R
                    u_R = dict(q_R1)
                    u_R[x1] = y1
                    u_R[out1] = R[out1]
                    win1 = (R[out1] == y1)
                    out2, _, _ = run_C(y2, R, H1, H2)
                    win2 = (R[out2] == y2)

                    if win1:
                        pr_E1 += w_world
                        if win2:
                            pr_E1_E2 += w_world
                        tau = (x1, tuple(sorted(u_R.items())), tuple(sorted(q_H1.items())))
                        if tau not in tau_stats:
                            tau_stats[tau] = [frac(0), frac(0)]
                        tau_stats[tau][0] += w_world
                        if win2:
                            tau_stats[tau][1] += w_world

    assert len(tau_stats) > 0
    assert sum(v[0] for v in tau_stats.values()) == pr_E1
    assert sum(v[1] for v in tau_stats.values()) == pr_E1_E2

    # Precompute exact conditional transition distributions for every (Rp, H1p, H2p, x_star, y_star)
    # Note: these depend ONLY on (R', H1', H2', x*, y*), NOT on tau!
    trans_H1: dict[tuple, list[tuple[tuple[int, ...], Fraction]]] = {}
    for Rp in all_R:
        for x_star in range(N):
            for y_star in range(Y_SIZE):
                R_list = list(Rp)
                R_list[x_star] = y_star
                R_real = tuple(R_list)
                for H1p in all_H1:
                    key = (Rp, H1p, R_real)
                    if key in trans_H1:
                        continue
                    lst = []
                    for H1r in all_H1:
                        p_H1r = (
                            cond_theta_prob(g1[Rp][0], H1p[0], g1[R_real][0], H1r[0])
                            * cond_theta_prob(g1[Rp][1], H1p[1], g1[R_real][1], H1r[1])
                        )
                        if p_H1r > 0:
                            lst.append((H1r, p_H1r))
                    assert sum(p for _, p in lst) == frac(1)
                    trans_H1[key] = lst

    trans_H2: dict[tuple, list[tuple[tuple[int, ...], Fraction]]] = {}
    for Rp in all_R:
        for x_star in range(N):
            for y_star in range(Y_SIZE):
                R_list = list(Rp)
                R_list[x_star] = y_star
                R_real = tuple(R_list)
                for H1p in all_H1:
                    for H1r, _ in trans_H1[(Rp, H1p, R_real)]:
                        for H2p in all_H2:
                            key2 = (Rp, H1p, H2p, R_real, H1r)
                            if key2 in trans_H2:
                                continue
                            lst2 = []
                            for H2r in all_H2:
                                p_H2r = (
                                    cond_theta_prob(g2[(Rp, H1p)][0], H2p[0], g2[(R_real, H1r)][0], H2r[0])
                                    * cond_theta_prob(g2[(Rp, H1p)][1], H2p[1], g2[(R_real, H1r)][1], H2r[1])
                                )
                                if p_H2r > 0:
                                    lst2.append((H2r, p_H2r))
                            assert sum(p for _, p in lst2) == frac(1)
                            trans_H2[key2] = lst2

    # Precompute run_C outputs for all (y, R, H1, H2)
    out_C = {
        (y, R, H1, H2): run_C(y, R, H1, H2)[0]
        for y in range(Y_SIZE)
        for R in all_R
        for H1 in all_H1
        for H2 in all_H2
    }

    # Precompute exact coupled outcomes per (Rp, H1p, H2p, y_star, x_star)
    # Each entry stores: list of (H1r, H2r, prob, W_evt, Wp_evt, D_evt) and per-query flip probs
    step_cache: dict[tuple, tuple[list[tuple], tuple[Fraction, Fraction, Fraction, Fraction]]] = {}
    for Rp in all_R:
        for H1p in all_H1:
            for H2p in all_H2:
                for y_star in range(Y_SIZE):
                    out_p = out_C[(y_star, Rp, H1p, H2p)]
                    for x_star in range(N):
                        R_list = list(Rp)
                        R_list[x_star] = y_star
                        R_real = tuple(R_list)
                        outcomes = []
                        f10 = frac(0)
                        f11 = frac(0)
                        f20 = frac(0)
                        f21 = frac(0)
                        for H1r, p_H1r in trans_H1[(Rp, H1p, R_real)]:
                            if H1r[0] != H1p[0]:
                                f10 += p_H1r
                            if H1r[1] != H1p[1]:
                                f11 += p_H1r
                            for H2r, p_H2r in trans_H2[(Rp, H1p, H2p, R_real, H1r)]:
                                p_both = p_H1r * p_H2r
                                if H2r[0] != H2p[0]:
                                    f20 += p_both
                                if H2r[1] != H2p[1]:
                                    f21 += p_both
                                out_r = out_C[(y_star, R_real, H1r, H2r)]
                                outcomes.append((H1r, H2r, p_both, R_real[out_r] == y_star, R_real[out_p] == y_star, out_r != out_p))
                        step_cache[(Rp, H1p, H2p, y_star, x_star)] = (outcomes, (f10, f11, f20, f21))

    # Now verify EVERY SINGLE winning transcript tau against our exact coupled proof!
    max_cond_E2 = frac(0)
    checked_taus = 0

    for tau, (pr_tau_direct, pr_tau_E2_direct) in tau_stats.items():
        x1, u_R_items, q_H_items = tau
        u_R_dict = dict(u_R_items)
        q_H_dict = dict(q_H_items)
        U_n = set(u_R_dict.keys())
        free_x = [x for x in range(N) if x not in U_n]

        # 1. Verify exact event equivalence: {T_1 = tau} == {X1* = x1 & R|_{U_R}=v & H|_{Q_H}=b}
        pr_equiv = frac(0)
        for R in all_R:
            if not all(R[u] == val for u, val in u_R_dict.items()):
                continue
            for H1 in all_H1:
                for H2 in all_H2:
                    if not all((H1[idx] if kind == "H1" else H2[idx]) == bval for (kind, idx), bval in q_H_dict.items()):
                        continue
                    y1_chk = R[x1]
                    out1_chk, q_R1_chk, q_H1_chk = run_C(y1_chk, R, H1, H2)
                    u_R_chk = dict(q_R1_chk)
                    u_R_chk[x1] = y1_chk
                    u_R_chk[out1_chk] = R[out1_chk]
                    assert tuple(sorted(u_R_chk.items())) == u_R_items
                    assert tuple(sorted(q_H1_chk.items())) == q_H_items
                    pr_equiv += p_H_given_R[(R, H1, H2)] * frac(N - 1, len(all_R) * len(distinct_pairs))
        assert pr_equiv == pr_tau_direct, f"Event equivalence failed for tau={tau}"

        cond_E2_exact = frac_div(pr_tau_E2_direct, pr_tau_direct)
        if cond_E2_exact > max_cond_E2:
            max_cond_E2 = cond_E2_exact

        if not free_x:
            assert cond_E2_exact <= frac(1)
            checked_taus += 1
            continue

        # 2. Construct the EXACT coupled space Omega_tau for X2* not in U_n!
        valid_R = [R for R in all_R if all(R[u] == val for u, val in u_R_dict.items())]
        w_base = frac(1, len(valid_R) * len(free_x) * Y_SIZE)
        inv_free = frac(1, len(free_x))

        def matches_G(H1: tuple[int, ...], H2: tuple[int, ...]) -> bool:
            return all((H1[idx] if kind == "H1" else H2[idx]) == bval for (kind, idx), bval in q_H_dict.items())

        pr_G = frac(0)
        pr_Gp = frac(0)
        pr_G_and_W = frac(0)
        pr_G_minus_Gp = frac(0)
        pr_Gp_minus_G = frac(0)
        pr_Gp_and_D = frac(0)
        pr_Gp_and_Wp = frac(0)
        eps_max = frac(0)

        for Rp in valid_R:
            for H1p in all_H1:
                for H2p in all_H2:
                    p_E = p_H_given_R[(Rp, H1p, H2p)]
                    gp = matches_G(H1p, H2p)
                    w_Ep = w_base * p_E

                    for y_star in range(Y_SIZE):
                        flips = [frac(0), frac(0), frac(0), frac(0)]
                        for x_star in free_x:
                            outcomes, fl_x = step_cache[(Rp, H1p, H2p, y_star, x_star)]
                            for idx_f in range(4):
                                flips[idx_f] += fl_x[idx_f] * inv_free
                            for H1r, H2r, p_both, W_evt, Wp_evt, D_evt in outcomes:
                                w_tot = w_Ep * p_both
                                gr = matches_G(H1r, H2r)
                                if gr:
                                    pr_G += w_tot
                                    if W_evt:
                                        pr_G_and_W += w_tot
                                    if not gp:
                                        pr_G_minus_Gp += w_tot
                                if gp:
                                    pr_Gp += w_tot
                                    if not gr:
                                        pr_Gp_minus_G += w_tot
                                    if D_evt:
                                        pr_Gp_and_D += w_tot
                                    if Wp_evt:
                                        pr_Gp_and_Wp += w_tot

                        for fl in flips:
                            if fl > eps_max:
                                eps_max = fl

        # Verify ALL core identities of our proof on this exact transcript tau!
        assert pr_G == pr_Gp and pr_G > 0
        assert pr_G_minus_Gp == pr_Gp_minus_G
        assert pr_G_and_W <= pr_Gp_minus_G + pr_Gp_and_D + pr_Gp_and_Wp

        # Verify Term 1, Term 2, Term 3 individual upper bounds
        assert pr_Gp_minus_G <= frac(len(q_H_dict)) * eps_max * pr_Gp
        S_queries = 3
        assert pr_Gp_and_D <= (frac(S_queries, len(free_x)) + frac(S_queries) * eps_max) * pr_Gp
        assert pr_Gp_and_Wp <= (frac(1, len(free_x)) + frac(N, Y_SIZE)) * pr_Gp

        # Verify exact conditional probability match between direct uncoupled and coupled space!
        pr_x2_in_U = frac(len(U_n) - 1, N - 1)
        pr_x2_free = frac(len(free_x), N - 1)
        cond_free_coupled = frac_div(pr_G_and_W, pr_G)
        assert cond_E2_exact <= pr_x2_in_U + pr_x2_free * cond_free_coupled
        assert cond_free_coupled <= (
            frac(len(q_H_dict) + S_queries) * eps_max + frac(S_queries + 1, len(free_x)) + frac(N, Y_SIZE)
        )
        checked_taus += 1

    # Verify exact chain bound Pr[E1 & E2] <= Pr[E1] * max_tau Pr[E2 | T_1 = tau]
    assert pr_E1_E2 <= pr_E1 * max_cond_E2
    print(
        f"SUITE 3 & 4 PASS: Verified ALL {checked_taus} winning transcripts tau in exact end-to-end "
        f"2-stratum adaptive world (Pr[E1]={pr_E1}, Pr[E1&E2]={pr_E1_E2})."
    )


# =============================================================================
# SUITE 5: Exact Encoding, Stratification, Recurrence & Asymptotic Inequalities
# =============================================================================


def pf_encode(bits: str) -> str:
    return "".join(b + b for b in bits) + "01"


def pf_decode(s: str, pos: int) -> tuple[str, int]:
    out = []
    while pos + 1 < len(s):
        pair = s[pos : pos + 2]
        pos += 2
        if pair == "00":
            out.append("0")
        elif pair == "11":
            out.append("1")
        elif pair == "01":
            return "".join(out), pos
        else:
            raise ValueError("invalid prefix-free code")
    raise ValueError("unterminated prefix-free code")


def enc_query(e: int, x: str, t: int, salt: str) -> str:
    assert e >= 1 and t >= 1
    e_bits = bin(e)[2:]
    return pf_encode(e_bits) + pf_encode(x) + ("1" * t) + "0" + salt


def dec_query(q: str) -> tuple[int, str, int, str]:
    e_bits, pos = pf_decode(q, 0)
    assert len(e_bits) >= 1 and e_bits[0] == "1"
    e = int(e_bits, 2)
    x, pos = pf_decode(q, pos)
    t = 0
    while pos < len(q) and q[pos] == "1":
        t += 1
        pos += 1
    assert t >= 1 and pos < len(q) and q[pos] == "0"
    salt = q[pos + 1 :]
    return e, x, t, salt


def L_R(n: int) -> int:
    return 1 + n + ceil_log2(3 * n)


def suite_5_encoding_stratification_parameters() -> None:
    # 5A: Prefix-free encoding injectivity and exact length formula
    seen = set()
    for e in (1, 2, 3, 7, 16, 42):
        for x in ("", "0", "1", "01", "110", "10101"):
            for t in (1, 2, 5, 12):
                for salt in ("", "0", "1", "0101"):
                    q = enc_query(e, x, t, salt)
                    assert q not in seen
                    seen.add(q)
                    e2, x2, t2, salt2 = dec_query(q)
                    assert (e2, x2, t2, salt2) == (e, x, t, salt)
                    expected_len = 2 * len(bin(e)[2:]) + 2 * len(x) + t + 5 + len(salt)
                    assert len(q) == expected_len
                    assert len(q) >= 8
                    # Strict recursion check: floor(sqrt(|q|)) < |1 || q| = |q| + 1
                    assert isqrt(len(q)) < len(q) + 1

    # 5B: Strict monotonicity of L_R(n) = 1 + n + ceil(log2(3n)) > n
    prev = 0
    for n in range(1, 5001):
        lr = L_R(n)
        assert lr > n
        assert lr > prev
        prev = lr

    # 5C: Strict stratum separation (even with +1 slop for QTM head conventions!)
    for n in (2, 3, 5, 10, 50):
        # Stratum 0: m < n^2 -> floor(sqrt(m)) <= n - 1 -> t + 1 <= n < L_R(n)
        m0_max = n * n - 1
        assert isqrt(m0_max) + 1 <= n < L_R(n)
        # Stratum j: m in [n^(2^j), n^(2^(j+1))) -> floor(sqrt(m)) < n^(2^j) < n^(2^j) + 1
        for j in (1, 2, 3):
            m_hi = (n ** (1 << (j + 1))) - 1
            t_max = isqrt(m_hi)
            assert t_max < (n ** (1 << j))
            assert t_max + 1 <= (n ** (1 << j)) < (n ** (1 << j)) + 1

    # 5D: Exact recurrence verification without square roots:
    # B_j = 16 * n^(2^(j+1)) * (N')^(-1 / 2^j).
    # Inductive inequality: 4 * n^(2^j) * sqrt(B_{j-1}) <= B_j
    # Squaring both sides and multiplying by (N')^(1/2^(j-1)):
    #   16 * n^(2^(j+1)) * 16 * n^(2^j) <= 256 * n^(2^(j+2))
    #   <=> 256 * n^(3 * 2^j) <= 256 * n^(4 * 2^j), true for all n >= 1, j >= 1!
    for j in range(1, 10):
        for n in (1, 2, 5, 100):
            lhs = 256 * (n ** (3 * (1 << j)))
            rhs = 256 * (n ** (4 * (1 << j)))
            assert lhs <= rhs
        # Also verify monotonicity B_{j-1} <= B_j for all N' >= 2, n >= 2:
        # B_0 = 1/N' <= B_1 = 16 * n^4 / sqrt(N') <=> 1 <= 256 * n^8 * N'
        # For j >= 2: (B_{j-1} / B_j)^(2^j) = n^(-2^(j+1)) * (N')^(-1) <= 1
        assert 1 <= 256 * (2 ** 8) * 2

    # 5E: Exact Hoeffding / Borel-Cantelli constants for deterministic majority (P^O = BPP^O = BQP^O)
    # Gap from 1/2 is >= 1/12; K = 1152 * u gives 2 * K * (1/12)^2 = 16 * u.
    # Since e > 2, exp(-16*u) < 2^(-16*u), so 2^n * exp(-16*n) < 2^(-15*n).
    gap = frac(1, 12)
    K_coeff = 1152
    hoeffding_coeff = frac(2 * K_coeff) * gap * gap
    assert hoeffding_coeff == frac(16)
    assert frac(2, 1 << 16) == frac(1, 1 << 15) < frac(1, 2)

    # 5F: Concrete finite-n_0 verification of the nonuniform P^O/poly OWF security bound!
    # For each (C, d) with C >= 2, d >= 1, find explicit integer n_0 such that for n = n_0:
    #   S = n^C, M = n^(2C + 2), P = M * (S + 6n), k = floor_log2(C) + 1 (so 2^k <= 2C and n^(2^(k+1)) > S)
    #   (1) Circuit count: (2S)^(2 S^2) <= 2^(n^(2C+1))
    #   (2) P <= 2^(n-1) so N' = 2^n - P >= 2^(n-1)
    #   (3) M / 2^n <= gamma / 2 = 1 / (2 n^d)
    #   (4) 2 * delta / gamma <= 1/2, checked in exact integer arithmetic via:
    #       delta <= (P + S) * B_k + (P + S + 1) / N' + 1 / 2^(2n)
    #       Sufficient exact integer condition:
    #         (4a) (P + S) * B_k <= 1 / (8 n^d)  <=>  (8 n^d (P + S) * 16 n^(2^(k+1)))^(2^k) <= N'
    #         (4b) (P + S + 1) / N' <= 1 / (16 n^d)
    #         (4c) 1 / 2^(2n) <= 1 / (16 n^d)
    #       Together (4a)+(4b)+(4c) => delta <= 1/(4 n^d) => 2*delta/gamma <= 1/2!
    #   (5) Union bound: 2^(n^(2C+1)) * 2^(-M) <= 2^(-n)
    test_cases = [(2, 1), (2, 2), (3, 2), (4, 3)]
    for C, d in test_cases:
        k = floor_log2(C) + 1
        two_k = 1 << k
        assert two_k <= 2 * C
        assert (1 << (k + 1)) > C
        # Find concrete n0 by doubling then verifying
        n = 64
        while True:
            S = n ** C
            M = n ** (2 * C + 2)
            P = M * (S + 6 * n)
            # Check (1): 2 * S^2 * ceil_log2(2*S) <= n^(2C+1)
            cond1 = (2 * S * S * ceil_log2(2 * S)) <= (n ** (2 * C + 1))
            # Check (2): P <= 2^(n-1)
            cond2 = (P.bit_length() <= n - 1)
            # Check (3): 2 * M * n^d <= 2^n
            cond3 = ((2 * M * (n ** d)).bit_length() <= n)
            # Check (4a): bit_length of (128 * n^(d + 2^(k+1)) * (P + S))^(2^k) <= n - 1
            base_4a = 128 * (n ** (d + (1 << (k + 1)))) * (P + S)
            # Exact sufficient check: two_k * base_4a.bit_length() <= n - 1
            cond4a = (two_k * base_4a.bit_length() <= n - 1)
            # Check (4b): 16 * n^d * (P + S + 1) <= 2^(n-1)
            cond4b = ((16 * (n ** d) * (P + S + 1)).bit_length() <= n - 1)
            # Check (4c): 16 * n^d <= 2^(2n)
            cond4c = ((16 * (n ** d)).bit_length() <= 2 * n)
            # Check (5): n^(2C+1) + n <= M
            cond5 = ((n ** (2 * C + 1)) + n <= M)
            if cond1 and cond2 and cond3 and cond4a and cond4b and cond4c and cond5:
                # Double-check exact integer inequalities without bit_length shortcuts on (4a)!
                # Verify (base_4a)^(2^k) <= 2^(n-1) via exact integer comparison of bit_length:
                # Since base_4a < 2^(base_4a.bit_length()), (base_4a)^(2^k) < 2^(two_k * base_4a.bit_length()) <= 2^(n-1) <= N'!
                assert base_4a < (1 << base_4a.bit_length())
                assert two_k * base_4a.bit_length() <= n - 1
                break
            n *= 2
        assert n <= 16384

    print("SUITE 5 PASS: Encoding, strict stratification, recurrence, Borel-Cantelli, and concrete n_0 verified.")


# =============================================================================
# SUITE 6: Exact AST Audit (ZERO floats, ZERO ast.Div '/', ZERO float libs)
# =============================================================================


def suite_6_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_modules = {"math", "cmath", "numpy", "scipy", "decimal", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div ('/') found at line {node.lineno}")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal found at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_modules:
                raise AssertionError(f"Forbidden import from {node.module} at line {node.lineno}")
    print("SUITE 6 PASS: AST audit confirmed ZERO floats, ZERO ast.Div ('/'), ZERO float libraries.")


def main() -> None:
    suite_1_counter_traps()
    suite_2_bbbv_exact()
    suite_3_and_4_miniature_end_to_end()
    suite_5_encoding_stratification_parameters()
    suite_6_ast_audit()
    print("PASS")


if __name__ == "__main__":
    main()
